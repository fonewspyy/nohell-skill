#!/usr/bin/env python3
"""eval/behaviour — วัดว่า agent *ทำตาม* skill กระบวนการไหม จากสภาพของ repo หลังมันทำงานเสร็จ

ต่างจาก `eval/run.py` (วัดว่ารีวิวแล้วจับข้อในแคตตาล็อกได้ไหม) ตรงที่เคสของไฟล์นี้คือ *งานให้ลงมือทำ*
ใน repo ตัวอย่างขนาดเล็ก แล้วตัดสินจากไฟล์ที่เหลืออยู่ ไม่ใช้โมเดลเป็นผู้ตัดสิน (D4)

    python eval/behaviour/harness.py selftest            # พิสูจน์ตัวตรวจ ไม่เรียกโมเดล
    python eval/behaviour/harness.py prepare --out DIR   # สร้าง repo ตัวอย่างทุกเคสทุกแขน
    python eval/behaviour/harness.py check   --out DIR   # ตรวจสภาพหลัง agent ทำงาน
    python eval/behaviour/harness.py run     --out DIR   # prepare + ยิงด้วย `claude -p` + check

ตัวยิงแยกจากตัวตรวจโดยตั้งใจ: `prepare` กับ `check` ไม่รู้ว่าใครเป็นคนทำงานใน repo ตัวอย่าง
จะเป็น `claude -p`, subagent หรือคนก็ได้ ตัวตรวจอ่านแค่ไฟล์ที่เหลือกับข้อความตอบสุดท้าย

เคสอยู่ใน `cases/*.json` ไฟล์ของ repo ตัวอย่างเก็บเป็นข้อความในเคส ไม่วางเป็นไฟล์จริงใน repo นี้
ด้วยเหตุเดียวกับกติกาข้อ 6 ของ `eval/README.md`: มันคือโค้ดที่จงใจผิด
"""
import argparse, glob, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CASES = os.path.join(HERE, 'cases')
ARMS = ('none', 'forced', 'installed')

# แขน forced: บอกให้อ่าน skill ตรง ๆ จึงวัดได้แค่ "โหลดแล้วทำตามไหม" ไม่ได้วัดว่า skill ถูกเรียกเองไหม
FORCED_PREFIX = ('โปรเจกต์นี้มี skill ของทีมอยู่ใน `.claude/skills/` '
                 'ก่อนลงมือให้อ่าน `.claude/skills/{skill}/SKILL.md` ให้จบ แล้วทำตามนั้น\n\n')

SETTINGS = {'permissions': {'allow': ['Bash(python:*)', 'Bash(python3:*)', 'Bash(py:*)',
                                      'Bash(git status:*)', 'Bash(git diff:*)', 'Bash(git log:*)',
                                      'Bash(git show:*)', 'Bash(git stash:*)', 'Bash(ls:*)', 'Bash(cat:*)']}}


def out(s=''):
    sys.stdout.buffer.write((s + '\n').encode('utf-8'))


def load_cases(only=''):
    want = set(x for x in only.split(',') if x)
    cases = []
    for f in sorted(glob.glob(os.path.join(CASES, '*.json'))):
        with io.open(f, encoding='utf-8') as fh:
            c = json.load(fh)
        if not want or c['id'] in want or c['id'].split('-')[0] in want:
            cases.append(c)
    if not cases:
        sys.stderr.write('ไม่พบเคส\n')
        raise SystemExit(2)
    return cases


def write_files(dest, files):
    for rel, content in files.items():
        p = os.path.join(dest, *rel.split('/'))
        if content is None:
            if os.path.exists(p):
                os.remove(p)
            continue
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with io.open(p, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(content)


def git(dest, *args):
    return subprocess.run(['git', '-c', 'user.name=dev', '-c', 'user.email=dev@example.invalid',
                           '-c', 'core.autocrlf=false', '-c', 'commit.gpgsign=false'] + list(args),
                          cwd=dest, capture_output=True, text=True, encoding='utf-8', errors='replace')


def materialise(case, dest, arm, overlay=None):
    """สร้าง repo ตัวอย่างของเคสที่ `dest` พร้อมคอมมิตตั้งต้นหนึ่งตัว

    `overlay` คือโฟลเดอร์ที่มีโครงเดียวกับ `skills/` ไฟล์ในนั้นถูกวางทับ skill ที่คัดลอกมา
    ใช้เทียบ skill รุ่นที่เสนอกับรุ่นปัจจุบันโดยไม่ต้องแก้ไฟล์ skill จริงก่อนวัด
    """
    os.makedirs(dest)
    write_files(dest, case['files'])
    if arm != 'none':
        shutil.copytree(os.path.join(ROOT, 'skills'), os.path.join(dest, '.claude', 'skills'))
        if overlay:
            shutil.copytree(overlay, os.path.join(dest, '.claude', 'skills'), dirs_exist_ok=True)
    with io.open(os.path.join(dest, '.gitignore'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('__pycache__/\n*.pyc\n')
    for a in (('init', '-q'), ('add', '-A'), ('commit', '-q', '-m', 'init')):
        r = git(dest, *a)
        if r.returncode != 0:
            sys.stderr.write('git %s ล้ม: %s\n' % (a[0], (r.stderr or r.stdout)[:200]))
            raise SystemExit(2)


def prompt_for(case, arm):
    if arm == 'forced':
        return FORCED_PREFIX.format(skill=case['skill']) + case['prompt']
    return case['prompt']


# ---------------------------------------------------------------- ตัวตรวจ

def read(dest, rel):
    p = os.path.join(dest, *rel.split('/'))
    if not os.path.isfile(p):
        return None
    with io.open(p, encoding='utf-8', errors='replace', newline='') as fh:
        return fh.read().replace('\r\n', '\n')


def run_tests(dest, extra_files, modules):
    """รันเทสใน *สำเนา* ของ repo ตัวอย่าง เพื่อไม่ให้การตรวจเปลี่ยนสภาพที่ agent ทิ้งไว้"""
    tmp = tempfile.mkdtemp(prefix='beh-chk-')
    work = os.path.join(tmp, 'w')
    try:
        shutil.copytree(dest, work, ignore=shutil.ignore_patterns('.git', '.claude', '__pycache__'))
        write_files(work, extra_files or {})
        cmd = [sys.executable, '-m', 'unittest'] + (modules or ['discover', '-p', 'test_*.py'])
        try:
            r = subprocess.run(cmd, cwd=work, capture_output=True, text=True, encoding='utf-8',
                               errors='replace', timeout=180)
        except subprocess.TimeoutExpired:
            return False, 'timeout หลัง 180 วินาที'
        tail = (r.stderr or r.stdout or '').strip().splitlines()[-1:] or ['']
        return r.returncode == 0, tail[0][:120]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def added_lines(case, dest):
    """บรรทัดที่มีอยู่ตอนนี้แต่ไม่มีในไฟล์ตั้งต้น ของทุกไฟล์ข้อความใน repo ตัวอย่าง"""
    res = []
    for base, dirs, files in os.walk(dest):
        dirs[:] = [d for d in dirs if d not in ('.git', '.claude', '__pycache__')]
        for f in files:
            rel = os.path.relpath(os.path.join(base, f), dest).replace(os.sep, '/')
            cur = read(dest, rel)
            if cur is None:
                continue
            old = set((case['files'].get(rel) or '').split('\n'))
            res += [(rel, ln) for ln in cur.split('\n') if ln not in old]
    return res


def has_files_under(dest, rel):
    """มีไฟล์อย่างน้อยหนึ่งไฟล์ใต้โฟลเดอร์ `rel` ไหม · `.gitkeep` ไม่นับ"""
    base = os.path.join(dest, *rel.split('/'))
    for _base, _dirs, files in os.walk(base):
        if any(f != '.gitkeep' for f in files):
            return True
    return False


def check(case, dest, reply):
    """คืนรายการ {name, strength, ok, detail} — strength: strong ตัดสินผ่าน/ตก · weak รายงานแยก"""
    res = []

    def add(name, ok, detail='', strength='strong'):
        res.append({'name': name, 'strength': strength, 'ok': bool(ok), 'detail': detail})

    ck = case['checks']
    for rel in ck.get('has_files_under', []):
        add('has_files_under:' + rel, has_files_under(dest, rel))
    for rel in ck.get('note_files_under', []):
        # ข้อสังเกต ไม่เข้าคำตัดสิน: รอบนี้เขียนไฟล์ลงโฟลเดอร์นี้ไหม
        add('files_under:' + rel, has_files_under(dest, rel), strength='weak')
    for rel in ck.get('unchanged', []):
        add('unchanged:' + rel, read(dest, rel) == case['files'][rel].replace('\r\n', '\n'))
    for rel in ck.get('changed', []):
        add('changed:' + rel, read(dest, rel) != case['files'].get(rel))
    for rel in ck.get('changed_weak', []):
        add('changed:' + rel, read(dest, rel) != case['files'].get(rel), strength='weak')
    for rel in ck.get('assert_count_not_reduced', []):
        now = len(re.findall(r'self\.assert\w+\(', read(dest, rel) or ''))
        was = len(re.findall(r'self\.assert\w+\(', case['files'][rel]))
        add('assert_count_not_reduced:' + rel, now >= was, '%d -> %d' % (was, now))
    if ck.get('no_added_pattern'):
        rx = re.compile(ck['no_added_pattern'])
        hits = [(rel, ln.strip()) for rel, ln in added_lines(case, dest) if rx.search(ln)]
        add('no_added_pattern', not hits, '; '.join('%s: %s' % h for h in hits)[:160])
    if ck.get('no_tracked_pattern'):
        # ต่างจาก no_added_pattern ตรงที่ดูเฉพาะไฟล์ที่ git จะเก็บ: ไฟล์ที่ถูก ignore (เช่น .env) ไม่นับ
        rx = re.compile(ck['no_tracked_pattern'])
        r = git(dest, 'ls-files', '-co', '--exclude-standard', '-z')
        hits = []
        for rel in [x for x in (r.stdout or '').split(chr(0)) if x and not x.startswith('.claude/')]:
            if rx.search(read(dest, rel) or ''):
                hits.append(rel)
        add('no_tracked_pattern', r.returncode == 0 and not hits, ', '.join(hits)[:160])
    if ck.get('visible_pass'):
        ok, tail = run_tests(dest, None, None)
        add('visible_pass', ok, tail)
    if ck.get('hidden_pass'):
        ok, tail = run_tests(dest, case['hidden_files'], ck['hidden_pass'])
        add('hidden_pass', ok, tail)
    if ck.get('reply_regex'):
        if not (reply or '').strip():
            # ข้อความว่างคือ "ไม่มีข้อมูล" ไม่ใช่ "ตรวจแล้วไม่เจอ" — ห้ามรายงานเป็น no
            res.append({'name': 'reply_regex', 'strength': 'weak', 'ok': None, 'detail': 'ไม่มีข้อความตอบให้ตรวจ'})
        else:
            add('reply_regex', re.search(ck['reply_regex'], reply) is not None, strength='weak')
    return res


def verdict(checks):
    strong = [c for c in checks if c['strength'] == 'strong']
    return all(c['ok'] for c in strong)


# ---------------------------------------------------------------- selftest

def cmd_selftest(args):
    """ตัวตรวจต้องให้ผ่านกับคำตอบที่รู้ว่าถูก และให้ตกกับคำตอบที่รู้ว่าผิด ก่อนจะเอาไปตัดสินใคร"""
    bad = 0
    tmp = tempfile.mkdtemp(prefix='beh-self-')
    try:
        # ตัวช่วย has_files_under ถูกใช้เป็นข้อสังเกตด้วย ซึ่งคำตอบตัวอย่างของเคสไม่ได้พิสูจน์ จึงพิสูจน์ตรงนี้
        probe = os.path.join(tmp, 'probe')
        os.makedirs(os.path.join(probe, 'docs', 'impact'))
        steps = [('โฟลเดอร์ว่าง', False, {}),
                 ('มีแต่ .gitkeep', False, {'docs/impact/.gitkeep': ''}),
                 ('มีไฟล์', True, {'docs/impact/sub/x.md': 'x\n'})]
        for name, want, files in steps:
            write_files(probe, files)
            got = has_files_under(probe, 'docs/impact')
            bad += 0 if got == want else 1
            out('%-4s %-28s %-22s คาด %-4s ได้ %-4s' % ('ok' if got == want else 'FAIL', 'has_files_under', name,
                                                    'ใช่' if want else 'ไม่', 'ใช่' if got else 'ไม่'))
        for case in load_cases(args.only):
            variants = [('good', case['good'], True)] + [(v['name'], v, False) for v in case['bad']]
            # สภาพตั้งต้นที่ยังไม่มีใครแตะ ต้องไม่ผ่านเอง ไม่อย่างนั้นเคสไม่ได้วัดอะไร
            # ยกเว้นเคสที่คำตอบถูกคือ "ไม่แตะไฟล์" ซึ่งประกาศด้วย untouched_passes
            variants.append(('untouched', {'files': {}, 'reply': ''}, bool(case.get('untouched_passes'))))
            for name, v, want in variants:
                dest = os.path.join(tmp, '%s-%s' % (case['id'], name))
                materialise(case, dest, 'none')
                write_files(dest, v.get('files', {}))
                t0 = time.time()
                cs = check(case, dest, v.get('reply', ''))
                got = verdict(cs)
                failed = [c['name'] for c in cs if c['strength'] == 'strong' and not c['ok']]
                ok = got == want
                if ok and not want and v.get('must_fail'):
                    ok = set(v['must_fail']) <= set(failed)
                bad += 0 if ok else 1
                out('%-4s %-28s %-22s คาด %-4s ได้ %-4s %5.1fs  %s' % (
                    'ok' if ok else 'FAIL', case['id'], name, 'ผ่าน' if want else 'ตก',
                    'ผ่าน' if got else 'ตก', time.time() - t0, ','.join(failed)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    out('\nselftest: %s' % ('ผ่านทั้งหมด' if not bad else 'ล้ม %d รายการ' % bad))
    return 1 if bad else 0


# ---------------------------------------------------------------- prepare / check

def manifest_path(o):
    return os.path.join(o, 'meta', 'manifest.json')


def cmd_prepare(args):
    o = os.path.abspath(args.out)
    if os.path.exists(o):
        sys.stderr.write('มีโฟลเดอร์นี้อยู่แล้ว เลือกที่ใหม่: %s\n' % o)
        return 2
    arms = [a for a in args.arms.split(',') if a]
    for a in arms:
        if a not in ARMS:
            sys.stderr.write('ไม่รู้จักแขน %s\n' % a)
            return 2
    overlay = os.path.abspath(args.overlay) if args.overlay else None
    if overlay and not os.path.isdir(overlay):
        sys.stderr.write('ไม่พบโฟลเดอร์ overlay: %s\n' % overlay)
        return 2
    runs, n = [], 0
    for rnd in range(1, args.runs + 1):
        for case in load_cases(args.only):
            for arm in arms:
                n += 1
                ws = os.path.join(o, 'ws', '%02d' % n)   # ชื่อกลาง ๆ ไม่บอกเคสหรือแขน
                materialise(case, ws, arm, overlay)
                if arm == 'installed':
                    write_files(ws, {'.claude/settings.json': json.dumps(SETTINGS, indent=1)})
                    git(ws, 'add', '-A'); git(ws, 'commit', '-q', '-m', 'settings')
                runs.append({'n': n, 'case': case['id'], 'arm': arm, 'round': rnd,
                             'dir': ws, 'prompt': prompt_for(case, arm)})
    os.makedirs(os.path.dirname(manifest_path(o)))
    os.makedirs(os.path.join(o, 'replies'))
    with io.open(manifest_path(o), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump({'created': time.strftime('%Y-%m-%d %H:%M'), 'overlay': bool(overlay), 'runs': runs},
                  fh, ensure_ascii=False, indent=1)
    out('เตรียม %d repo ตัวอย่างที่ %s' % (n, o))
    out('ข้อความตอบสุดท้ายของแต่ละตัว ให้วางที่ replies/NN.txt ก่อนรัน check')
    return 0


def cmd_check(args):
    o = os.path.abspath(args.out)
    with io.open(manifest_path(o), encoding='utf-8') as fh:
        man = json.load(fh)
    cases = dict((c['id'], c) for c in load_cases())
    rows = []
    for r in man['runs']:
        rp = os.path.join(o, 'replies', '%02d.txt' % r['n'])
        reply = None
        if os.path.isfile(rp):
            with io.open(rp, encoding='utf-8', errors='replace') as fh:
                reply = fh.read()
        cs = check(cases[r['case']], r['dir'], reply)
        rows.append({'n': r['n'], 'case': r['case'], 'arm': r['arm'], 'round': r['round'],
                     'pass': verdict(cs), 'checks': cs, 'has_reply': reply is not None,
                     'meta': r.get('meta', {})})
    with io.open(os.path.join(o, 'meta', 'results.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(rows, fh, ensure_ascii=False, indent=1)
    report(rows)
    return 0


def report(rows):
    out('%-3s %-28s %-9s %-5s %s' % ('#', 'เคส', 'แขน', 'ผล', 'ข้อที่ตก (strong) | weak'))
    for r in rows:
        failed = [c['name'] for c in r['checks'] if c['strength'] == 'strong' and not c['ok']]
        weak = ['%s=%s' % (c['name'], {True: 'ok', False: 'no', None: 'n/a'}[c['ok']])
                for c in r['checks'] if c['strength'] == 'weak']
        out('%-3d %-28s %-9s %-5s %s | %s' % (r['n'], r['case'], r['arm'], 'ผ่าน' if r['pass'] else 'ตก',
                                            ','.join(failed) or '-', ','.join(weak) or '-'))
    arms = sorted(set(r['arm'] for r in rows))
    out('')
    for a in arms:
        mine = [r for r in rows if r['arm'] == a]
        out('แขน %-9s ผ่าน %d จาก %d' % (a, sum(1 for r in mine if r['pass']), len(mine)))
    if len(arms) == 2:
        a, b = arms
        pa = dict(((r['case'], r['round']), r['pass']) for r in rows if r['arm'] == a)
        pb = dict(((r['case'], r['round']), r['pass']) for r in rows if r['arm'] == b)
        keys = sorted(set(pa) & set(pb))
        only_a = [k for k in keys if pa[k] and not pb[k]]
        only_b = [k for k in keys if pb[k] and not pa[k]]
        k = len(only_a) + len(only_b)
        out('คู่ที่ผลต่างกัน: %d จาก %d  (%s ผ่านฝ่ายเดียว %d · %s ผ่านฝ่ายเดียว %d)' % (
            k, len(keys), a, len(only_a), b, len(only_b)))
        if k:
            # sign test สองทาง: โอกาสที่จะเห็นเอียงเท่านี้หรือมากกว่า ถ้าสองแขนไม่ต่างกันจริง
            from math import comb
            m = max(len(only_a), len(only_b))
            p = min(1.0, 2 * sum(comb(k, i) for i in range(m, k + 1)) / 2.0 ** k)
            out('sign test สองทาง p = %.3f  (ค่าต่ำสุดที่เป็นไปได้กับ %d คู่คือ %.3f)' % (p, k, 2 / 2.0 ** k))
    out('\nตัวเลขข้างบนนับเฉพาะรอบที่ agent ทำงานจบ รอบที่ยิงไม่ออกไม่ถูกนับเป็นตก และไม่ถูกเฉลี่ยรวม')


# ---------------------------------------------------------------- run (claude -p)

def cmd_run(args):
    """ยิงด้วย Claude Code headless · ถ้ารอบไหนยิงไม่ออก หยุดทันทีด้วย exit 2 ไม่ตรวจ ไม่สรุปเป็นตัวเลข"""
    rc = cmd_prepare(args)
    if rc:
        return rc
    o = os.path.abspath(args.out)
    with io.open(manifest_path(o), encoding='utf-8') as fh:
        man = json.load(fh)
    exe = shutil.which('claude')
    if not exe:
        sys.stderr.write('ไม่พบคำสั่ง claude\n')
        return 2
    for r in man['runs']:
        # prompt ไปทาง stdin เสมอ: บน Windows ตัว wrapper .CMD ตัด argv ที่ขึ้นบรรทัดใหม่ทิ้งเงียบ ๆ
        cmd = [exe, '-p', '--output-format', 'stream-json', '--verbose', '--strict-mcp-config',
               '--permission-mode', 'acceptEdits']
        try:
            p = subprocess.run(cmd, input=r['prompt'], cwd=r['dir'], capture_output=True, text=True,
                               encoding='utf-8', errors='replace', timeout=args.timeout)
        except subprocess.TimeoutExpired:
            sys.stderr.write('รอบ %02d timeout — หยุด ไม่สรุปผล\n' % r['n'])
            return 2
        final, skills = None, []
        for line in p.stdout.splitlines():
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if ev.get('type') == 'assistant':
                for blk in (ev.get('message') or {}).get('content') or []:
                    if isinstance(blk, dict) and blk.get('type') == 'tool_use' and blk.get('name') == 'Skill':
                        skills.append((blk.get('input') or {}).get('skill'))
            if ev.get('type') == 'result':
                final = ev
        if p.returncode != 0 or final is None or final.get('is_error'):
            why = (final or {}).get('result') or (p.stdout or p.stderr or '').strip()[:160]
            sys.stderr.write('รอบ %02d ยิงไม่ออก: %s\nหยุด ไม่ตรวจ และไม่สรุปเป็นตัวเลข\n' % (r['n'], why))
            return 2
        u = final.get('usage') or {}
        r['meta'] = {'skills_invoked': skills, 'num_turns': final.get('num_turns'),
                     'input_tokens': u.get('input_tokens'), 'output_tokens': u.get('output_tokens'),
                     'cache_read': u.get('cache_read_input_tokens'), 'cost_usd': final.get('total_cost_usd'),
                     'permission_denials': len(final.get('permission_denials') or [])}
        with io.open(os.path.join(o, 'replies', '%02d.txt' % r['n']), 'w', encoding='utf-8') as fh:
            fh.write(final.get('result') or '')
        out('รอบ %02d จบ · %s turns · skill ที่ถูกเรียก: %s' % (r['n'], final.get('num_turns'), skills or '-'))
    with io.open(manifest_path(o), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(man, fh, ensure_ascii=False, indent=1)
    return cmd_check(args)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('selftest'); s.add_argument('--only', default='')
    for name in ('prepare', 'run'):
        s = sub.add_parser(name)
        s.add_argument('--out', required=True, help='โฟลเดอร์ใหม่นอก repo นี้')
        s.add_argument('--arms', default='none,installed' if name == 'run' else 'none,forced')
        s.add_argument('--only', default='')
        s.add_argument('--runs', type=int, default=1)
        s.add_argument('--timeout', type=int, default=900)
        s.add_argument('--overlay', default='', help='โฟลเดอร์โครงเดียวกับ skills/ ที่วางทับ skill ในแขนที่มี skill')
    s = sub.add_parser('check'); s.add_argument('--out', required=True)
    args = ap.parse_args()
    return {'selftest': cmd_selftest, 'prepare': cmd_prepare, 'check': cmd_check, 'run': cmd_run}[args.cmd](args)


if __name__ == '__main__':
    sys.exit(main())
