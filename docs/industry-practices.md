# แนวปฏิบัติของบริษัทอื่นที่ชุดนี้หยิบมาใช้

ไฟล์นี้ตอบว่า: ขั้นตอนใน skill แต่ละตัวมาจากแนวปฏิบัติของใคร และอ่านต้นฉบับได้ที่ไหน
อ่านเมื่อ: ต้องการรู้ที่มาของกฎก่อนจะปรับให้เข้ากับทีม หรือมีคนถามว่า "ทำไมต้องทำแบบนี้"
ไม่ครอบคลุม: มาตรฐาน ISO (อยู่ที่ [iso-map.md](iso-map.md)) และข้อเท็จจริงเรื่อง LLM (อยู่ที่ [llm-reality.md](llm-reality.md))

## ข้อควรรู้ก่อนอ่าน

- ทุกแถวเป็นการสรุปความ ไม่ใช่ข้อความของต้นฉบับ และเปิดอ่านต้นฉบับจริงเมื่อ 2026-12-08
- ใส่เฉพาะสิ่งที่เปิดเจอในหน้าที่ลิงก์ไว้ แนวปฏิบัติที่เล่าต่อกันมาแต่หาต้นฉบับไม่เจอไม่ได้อยู่ในไฟล์นี้
- สิ่งที่บริษัทหนึ่งทำได้ผล เป็นหลักฐานจากบริบทของเขา ชุดนี้หยิบมาเป็นจุดตั้งต้น และยังไม่ได้วัดผลกับ agent ด้วยตัวเอง
- หน้าเว็บเปลี่ยนได้ ถ้าลิงก์ตายหรือเนื้อหาไม่ตรงกับแถว ให้แก้แถวหรือลบแถว

---

## OpenAI — Harness engineering

ที่มา: "Harness engineering: leveraging Codex in an agent-first world" โดย Ryan Lopopolo เผยแพร่ 2026-02-11
<https://openai.com/index/harness-engineering/>

| สิ่งที่บทความเล่า | อยู่ตรงไหนในชุดนี้ |
|---|---|
| `AGENTS.md` ยาวราวหนึ่งร้อยบรรทัด ทำหน้าที่เป็นสารบัญ ไฟล์ใหญ่ไฟล์เดียวเคยลองแล้วไม่ได้ผล เพราะแย่ง context คำแนะนำมากจนไม่มีข้อไหนเด่น เน่าเร็ว และตรวจยาก | `repo-blueprint` ขั้นที่ 3 |
| ความรู้ใน repo เป็นแหล่งหลัก สิ่งที่ agent เข้าไม่ถึงเท่ากับไม่มีอยู่ | `repo-blueprint` กฎเหล็กข้อ 1 |
| โครง `docs/` ที่แยก design docs, แผนงานที่กำลังทำกับที่เสร็จแล้ว, เอกสารที่สร้างอัตโนมัติ, spec ของผลิตภัณฑ์ และเอกสารอ้างอิงของไลบรารี | `repo-blueprint` ขั้นที่ 2 (ปรับชื่อโฟลเดอร์ให้ตรงกับ skill ในชุดนี้) |
| linter และ CI ตรวจว่าเอกสารยังสดและลิงก์ข้ามกันถูก และมี agent กวาดเอกสารเป็นรอบ | `repo-blueprint` ขั้นที่ 5 |
| ชั้นของโค้ดในแต่ละโดเมนถูกกำหนดตายตัว และบังคับด้วย linter ที่เขียนเองกับเทสเชิงโครงสร้าง | `architecture` ขั้นที่ 6 |
| ข้อความ error ของ linter เขียนวิธีแก้ไว้ด้วย เพื่อให้ agent รอบถัดไปแก้ได้เอง | `delivery` ขั้นที่ 2 |
| หลักที่ทีมยึดถูกเขียนเป็นกฎ และมีรอบเก็บกวาดโค้ดคุณภาพต่ำที่ agent สร้างอย่างต่อเนื่อง จากเดิมที่ทีมใช้วันศุกร์ราวหนึ่งในห้าของสัปดาห์เก็บด้วยมือ | `proof` ขั้นกวาด repo · `nohell` วง C |
| เลือกเทคโนโลยีที่เรียบและ agent รู้จักดี และบางครั้งเขียน helper เล็ก ๆ เองแทนการดึงไลบรารีที่มองข้างในไม่เห็น | `kickoff` เฟส 2 หัวข้อของที่มีอยู่แล้ว |

## Anthropic — Claude Code best practices

ที่มา: <https://code.claude.com/docs/en/best-practices>

| สิ่งที่เอกสารแนะนำ | อยู่ตรงไหนในชุดนี้ |
|---|---|
| ให้ agent มีตัวตรวจที่ตอบผ่านหรือตกและรันเองได้ แล้วขอหลักฐานเป็นคำสั่งกับผลลัพธ์ | `proof` กฎเหล็ก · `test-integrity` |
| ไฟล์คำสั่งประจำ repo ต้องสั้น ใส่คำสั่งที่รันได้จริงกับสิ่งที่ต้องเตือนซ้ำ ตัดสิ่งที่อ่านจากโค้ดแล้วรู้เอง (คู่มือเรื่อง memory ที่หน้านั้นลิงก์ไปให้เพดานไว้ที่ไม่เกินสองร้อยบรรทัด) | `repo-blueprint` ขั้นที่ 3 |
| กฎที่ห้ามพลาดให้อยู่ใน hook ซึ่งเครื่องบังคับ | `repo-blueprint` ขั้นที่ 3 และ 6 · `delivery` กฎเหล็ก |
| ให้ agent สัมภาษณ์จนเขียน spec ได้ เขียน spec ลงไฟล์ แล้วเริ่มสร้างใน session ใหม่ | `kickoff` เฟส 0 |
| ล้าง context ระหว่างงานที่ไม่เกี่ยวกัน และใช้ subagent กับงานค้นที่กิน context | `repo-blueprint` ขั้นที่ 4 (หลักเดียวกัน: โหลดเท่าที่งานใช้) |

## AGENTS.md

ที่มา: <https://agents.md/>

| สิ่งที่หน้าเว็บระบุ | อยู่ตรงไหนในชุดนี้ |
|---|---|
| เป็น README สำหรับ agent แยกจาก README ที่เขียนให้คน | `repo-blueprint` ขั้นที่ 2 และ 3 |
| ใน repo ที่มีหลายไฟล์ ไฟล์ที่ใกล้ไฟล์ที่กำลังแก้ที่สุดมีผล และคำสั่งตรงจากผู้ใช้อยู่เหนือไฟล์ | `repo-blueprint` ขั้นที่ 3 |
| รูปแบบนี้ดูแลโดย Agentic AI Foundation ภายใต้ Linux Foundation | เหตุที่ชุดนี้ใช้ชื่อ `AGENTS.md` เป็นหลัก แล้วให้ไฟล์ชื่ออื่นชี้มา |

## Google — Engineering Practices

ที่มา: <https://google.github.io/eng-practices/review/developer/small-cls.html> และ
<https://google.github.io/eng-practices/review/reviewer/standard.html>

| สิ่งที่เอกสารระบุ | อยู่ตรงไหนในชุดนี้ |
|---|---|
| การเปลี่ยนแปลงหนึ่งก้อนควรเล็กและทำเรื่องเดียว ราวหนึ่งร้อยบรรทัดถือว่าพอเหมาะ ราวหนึ่งพันบรรทัดมักใหญ่เกิน | `repo-blueprint` ขั้นที่ 6 · `SHIP-09` |
| แยกการจัดโครงออกจากการเพิ่มฟีเจอร์ | `LEG-06` |
| ผู้รีวิวควรอนุมัติเมื่อการเปลี่ยนแปลงทำให้สุขภาพโดยรวมของโค้ดดีขึ้นแน่ ๆ แม้ยังไม่สมบูรณ์ | `proof` ขั้นอ่าน diff ของตัวเองในฐานะผู้รีวิว |

## Microsoft

ที่มา: Engineering Fundamentals Playbook <https://playbook.microsoft.com/code-with-engineering/> และบทความเรื่อง ADR ใน Azure Architecture Blog
<https://techcommunity.microsoft.com/blog/azurearchitectureblog/-/4463013>

| สิ่งที่เอกสารระบุ | อยู่ตรงไหนในชุดนี้ |
|---|---|
| รายการตรวจพื้นฐานทางวิศวกรรมของโปรเจกต์ และนิยามของ "เสร็จ" ที่ทีมตกลงกันแล้วเขียนไว้ในโปรเจกต์ | `proof` บล็อกผลลัพธ์ · `repo-blueprint` ขั้นที่ 3 (วิธีพิสูจน์ว่างานเสร็จ อยู่ใน `AGENTS.md`) |
| ADR หนึ่งฉบับต่อการตัดสินใจสำคัญหนึ่งเรื่อง เก็บในโฟลเดอร์ ADR ของ repo เมื่อเปลี่ยนใจให้เขียนฉบับใหม่มาแทน ไม่แก้ฉบับเดิม | `architecture` ขั้นที่ 7 · `repo-blueprint` ขั้นที่ 1 (บันทึก) |

## Scrum Guide

ที่มา: The 2020 Scrum Guide โดย Ken Schwaber และ Jeff Sutherland <https://scrumguides.org/scrum-guide.html>

| สิ่งที่คู่มือระบุ | อยู่ตรงไหนในชุดนี้ |
|---|---|
| Product Owner เป็นผู้รับผิดชอบการจัดลำดับ Product Backlog | `product-context` กฎเหล็กข้อ 2 |
| Sprint ยาวไม่เกินหนึ่งเดือน | `product-context` ขั้นที่ 6 |
| แต่ละ artifact มีข้อผูกพันหนึ่งอย่าง: Product Goal, Sprint Goal และ Definition of Done | `product-context` ขั้นที่ 6 (เป้าของรอบ · นิยามของเสร็จ) |
| รายการที่ไม่ผ่าน Definition of Done นำไปปล่อยหรือแสดงใน Sprint Review ไม่ได้ และกลับเข้า Product Backlog | `product-context` ขั้นที่ 6 |
| ระหว่าง Sprint ห้ามเปลี่ยนสิ่งที่ทำให้ Sprint Goal เสี่ยง คุณภาพห้ามลด และขอบเขตต่อรองใหม่กับ Product Owner ได้ | `product-context` ขั้นที่ 6 แถวเรื่องแทรก |
| Sprint Review ตรวจผลของรอบและกำหนดการปรับต่อไป ส่วน Sprint Retrospective หาทางเพิ่มคุณภาพและประสิทธิผลของวิธีทำงาน | `product-context` ขั้นที่ 6 แถวทบทวนผลและมองย้อน |
| รายการที่ทำเสร็จได้ภายในหนึ่ง Sprint ถือว่าพร้อมให้เลือก และมักถึงจุดนั้นหลังการแตกรายการให้เล็กลง | `product-context` ขั้นที่ 5 รายการตรวจ "พร้อมทำ" |

คู่มือไม่ได้พูดถึง persona, user story, Definition of Ready หรือ INVEST ส่วนของ `product-context` ที่ใช้สิ่งเหล่านี้
เป็นแนวปฏิบัติที่ใช้กันทั่วไปในวงการ และไม่มีต้นฉบับที่ไฟล์นี้ตรวจแล้วรองรับ

---

## Kubernetes — เอกสารทางการ

ที่มา: หน้าเอกสารที่ <https://kubernetes.io/docs/> ตามลิงก์ในแต่ละแถว เปิดอ่านเมื่อ 2026-12-08
ตารางแรกอ่านผ่านตัวอ่านหน้าเว็บที่สรุปเนื้อหากลับมา ไม่ได้เทียบคำต่อคำ ตารางที่สองเทียบคำต่อคำกับไฟล์ Markdown ต้นฉบับของหน้าเดียวกัน
ใน repo `kubernetes/website` สาย `main` (<https://github.com/kubernetes/website/tree/main/content/en/docs>)
ค่าตั้งต้นเปลี่ยนตามรุ่น ก่อนใช้ให้เปิดเอกสารของรุ่นที่ cluster รันอยู่ ทุกแถวถูกใช้ใน `kubernetes`

| สิ่งที่เอกสารระบุ | หน้า |
|---|---|
| เก็บไฟล์ config ในระบบควบคุมรุ่นก่อน apply · Pod ที่สร้างเดี่ยว ๆ จะไม่ถูกจัดวางใหม่เมื่อเครื่องตาย ให้ใช้ Deployment หรือ StatefulSet | <https://kubernetes.io/docs/concepts/configuration/overview/> |
| probe สามชนิด: startup (อีกสองตัวรอจนผ่าน) · liveness (ไม่ผ่านแล้ว kubelet รีสตาร์ท container) · readiness (ไม่ผ่านแล้วถูกถอดจากปลายทางของ Service โดยไม่รีสตาร์ท) · liveness ที่ตั้งผิดทำให้ล้มต่อเนื่องได้ | <https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/> |
| request คือค่าที่ตัวจัดวางใช้และถูกจองไว้ · limit คือเพดาน · เกินเพดานหน่วยความจำถูกฆ่า · เกินเพดาน CPU ถูกหน่วง | <https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/> |
| ระดับ QoS สามระดับ Guaranteed, Burstable, BestEffort และลำดับการถูกไล่ออกเริ่มจาก BestEffort | <https://kubernetes.io/docs/concepts/workloads/pods/pod-qos/> |
| PodDisruptionBudget จำกัดจำนวน Pod ที่หายพร้อมกันจากการรบกวนที่ตั้งใจ กันการรบกวนที่ไม่ตั้งใจไม่ได้ แต่ยังนับรวมในงบ | <https://kubernetes.io/docs/concepts/workloads/pods/disruptions/> |
| ชุด label ที่แนะนำ ขึ้นต้นด้วย `app.kubernetes.io/` | <https://kubernetes.io/docs/concepts/overview/working-with-objects/common-labels/> |
| Deployment ใช้ RollingUpdate เป็นค่าตั้งต้น โดย `maxSurge` และ `maxUnavailable` อย่างละ 25% · `kubectl rollout status` และ `kubectl rollout undo` · ค่าตั้งต้นของ `revisionHistoryLimit` คือสิบ | <https://kubernetes.io/docs/concepts/workloads/controllers/deployment/> |
| ตอนปิด Pod kubelet ส่ง TERM รอช่วงผ่อนผัน แล้วส่ง KILL | <https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/> |
| Pod Security Standards สามระดับ และสิ่งที่ระดับ Restricted บังคับ | <https://kubernetes.io/docs/concepts/security/pod-security-standards/> |
| Pod Security Admission ใช้ label ที่ namespace มีโหมด enforce, audit, warn | <https://kubernetes.io/docs/concepts/security/pod-security-admission/> |
| รายการตรวจความปลอดภัย: สิทธิ์น้อยที่สุด · ปิดการ mount token ที่ไม่ใช้ · NetworkPolicy ปิดทั้งหมดต่อ namespace · อ้าง image ด้วย digest และเลี่ยง `latest` · ตั้งเพดานหน่วยความจำ | <https://kubernetes.io/docs/concepts/security/security-checklist/> |
| Secret ถูกเก็บแบบ base64 ไม่เข้ารหัสใน etcd เป็นค่าตั้งต้น · เปิดการเข้ารหัสตอนเก็บ · ใช้ที่เก็บความลับภายนอก · ไม่ commit ไฟล์ Secret | <https://kubernetes.io/docs/concepts/security/secrets-good-practices/> |
| Pod ไม่ถูกแยกเป็นค่าตั้งต้น · NetworkPolicy ต้องมี network plugin ที่รองรับ ไม่อย่างนั้นไม่มีผล | <https://kubernetes.io/docs/concepts/services-networking/network-policies/> |
| RBAC: สิทธิ์น้อยที่สุด ผูกระดับ namespace ก่อน ไม่ใช้ wildcard เลี่ยง `cluster-admin` และ `system:masters` | <https://kubernetes.io/docs/concepts/security/rbac-good-practices/> |
| ResourceQuota ต่อ namespace · เมื่อมีโควตา CPU หรือหน่วยความจำ Pod ต้องระบุ requests/limits · LimitRange ใส่ค่าตั้งต้นได้ | <https://kubernetes.io/docs/concepts/policy/resource-quotas/> |
| Gateway API (GatewayClass, Gateway, HTTPRoute) ถูกอธิบายว่าเป็นตัวต่อจาก Ingress | <https://kubernetes.io/docs/concepts/services-networking/gateway/> |

เทียบคำต่อคำกับไฟล์ต้นฉบับเมื่อ 2026-12-08

| สิ่งที่เอกสารระบุ | หน้า |
|---|---|
| ช่วงผ่อนผันตอนปิด Pod ตั้งต้น 30 วินาที · kubelet รัน `preStop` ก่อนส่ง TERM · hook ยังไม่จบเมื่อครบช่วง ได้ต่อเวลาครั้งเดียว 2 วินาที · ในเวลาเดียวกับที่ kubelet เริ่มปิด control plane ประเมินการถอด Pod จาก EndpointSlice · ปลายทางที่กำลังปิดมี `ready` เป็น `false` เสมอ และมีเงื่อนไข `serving` | <https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/> |
| `preStop` ต้องจบก่อนจึงส่ง TERM ได้ และช่วงผ่อนผันเริ่มนับก่อน hook ทำงาน | <https://kubernetes.io/docs/concepts/containers/container-lifecycle-hooks/> |
| ตัวอย่างสถานะ `ready` `serving` `terminating` ของปลายทางระหว่างปิด | <https://kubernetes.io/docs/tutorials/services/pods-and-endpoint-termination-flow/> |
| HorizontalPodAutoscaler: สูตรจำนวนที่ต้องการ รอบตรวจตั้งต้น 15 วินาที ค่าเผื่อ 0.1 รอ 5 นาทีก่อนลด container ที่ไม่มี request ทำให้ตัวเลข CPU ไม่ถูกนิยาม และคำแนะนำให้เอา `spec.replicas` ออกจาก manifest | <https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/> |
| `topologySpreadConstraints`: `maxSkew` `topologyKey` `whenUnsatisfiable` (ตั้งต้น `DoNotSchedule`) และไม่รับประกันหลัง Pod ถูกเอาออก | <https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/> |
| CronJob: `concurrencyPolicy` สามค่า เขตเวลา กรณีสร้างสองครั้งหรือไม่สร้าง กติกาเมื่อพลาดเกิน 100 รอบ และจำนวนประวัติตั้งต้น 3 กับ 1 | <https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/> |
| Job: `restartPolicy` ที่ใช้ได้ `backoffLimit` ตั้งต้น 6 `activeDeadlineSeconds` มีผลเหนือกว่า และคำแนะนำเรื่อง `ttlSecondsAfterFinished` | <https://kubernetes.io/docs/concepts/workloads/controllers/job/> |
| StatefulSet: ต้องมี headless Service ลำดับการสร้างและปิด volume ไม่ถูกลบตาม และให้ลดเป็น 0 ก่อนลบ | <https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/> |
| PersistentVolume: นโยบายคืนพื้นที่ ค่าตั้งต้น `Delete` ของ volume ที่จัดสรรอัตโนมัติ `Recycle` ถูกเลิกใช้ และโหมดเข้าถึงสี่แบบ | <https://kubernetes.io/docs/concepts/storage/persistent-volumes/> |
| `kubectl diff` และความหมายของรหัสออก 0 1 และมากกว่า 1 | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_diff/> |
| `kubectl apply --dry-run` รับค่า `none` `server` `client` | <https://kubernetes.io/docs/reference/kubectl/generated/kubectl_apply/> |
| kubectl รองรับไฟล์ kustomization ตั้งแต่ 1.14 ด้วย `kubectl kustomize` และ `kubectl apply -k` | <https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/> |

**ที่ยังไม่ได้ทำ:** manifest ตัวอย่างใน `kubernetes` ยังไม่เคยถูก apply กับ cluster จริง ตรวจแค่ว่า YAML อ่านได้และมีค่าครบตามตารางของ skill ·
เอกสารที่อ่านไม่ได้กำหนดระยะหน่วงใน `preStop` · Helm ยังไม่ได้ตรวจ
ค่าตั้งต้นที่ `kubernetes` ระบุว่าเป็นของไฟล์เอง (เช่นตั้งเพดานหน่วยความจำเท่ากับ request หรือให้ฐานข้อมูลอยู่นอก cluster) เป็นข้อเสนอของผู้เขียน ไม่ได้มาจากหน้าเหล่านี้

## ความปลอดภัย — แหล่งที่ใช้ตรวจ

ที่มา: หน้าเว็บตามลิงก์ในแต่ละแถว เปิดอ่านเมื่อ 2026-12-08 รอบแรกอ่านผ่านตัวอ่านหน้าเว็บที่สรุปเนื้อหาให้ ซึ่งตัดหน้าที่ยาว
รอบที่สองในวันเดียวกันเทียบคำต่อคำกับไฟล์ต้นทาง: ไฟล์ Markdown ใน repo `OWASP/CheatSheetSeries` และไฟล์ PDF ของ NIST CISA Verizon กับกระทรวงดิจิทัลฯ
แถวที่ผ่านรอบที่สองมีคำว่า "เทียบคำต่อคำ" กำกับ สิ่งที่เหลืออยู่ท้ายหัวข้อนี้และในรายการท้ายไฟล์ของ `security` ทุกแถวถูกใช้ใน `skills/security/`

| สิ่งที่แหล่งระบุ | หน้า |
|---|---|
| OWASP Top 10 ฉบับ 2025 สิบข้อตั้งแต่ Broken Access Control ถึง Mishandling of Exceptional Conditions และรายการป้องกันของข้อ Software Supply Chain Failures | <https://top10.owasp.org/2025/> |
| OWASP API Security Top 10 ฉบับ 2023 สิบข้อ | <https://api-security.owasp.org/editions/2023/en/0x11-t10/> |
| OWASP ASVS 5.0.0 เผยแพร่ 30 พ.ค. 2025 มีสิบเจ็ดบทและสามระดับ ระดับ 2 คือระดับที่แอปส่วนใหญ่ควรไปให้ถึง | <https://asvs.owasp.org/> · <https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en> |
| OWASP Top 10 for LLM Applications ฉบับ 2025 รวมแนวทางลดความเสี่ยงของ Prompt Injection และ Excessive Agency | <https://genai.owasp.org/llm-top-10/> |
| OWASP Top 10 for Agentic Applications ฉบับ 2026 เผยแพร่ 9 ธ.ค. 2025 | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> |
| OWASP Top 10 CI/CD Security Risks สิบข้อ | <https://owasp.org/www-project-top-10-ci-cd-security-risks/> |
| Threat Modeling: คำถามสี่ข้อ STRIDE และทางตอบสี่ทาง | <https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html> |
| Password Storage: Argon2id scrypt bcrypt PBKDF2 พร้อมค่าขั้นต่ำ salt และ pepper | <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html> |
| Authentication: ความยาวรหัสผ่าน ข้อความผิดพลาดแบบเดียว การยืนยันตัวตนซ้ำ และตัวนับการ login ล้มเหลวที่ผูกกับบัญชี (ส่วนหลังเทียบคำต่อคำ หน้าต้นทางไม่กำหนดตัวเลข) | <https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html> |
| Multifactor Authentication: เมื่อไหร่ต้องบังคับ SMS และโทรศัพท์เป็นปัจจัยแบบ restricted สถานะของอีเมล passkey กับ TOTP และการเปลี่ยนกับการกู้ปัจจัย (เทียบคำต่อคำ) | <https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html> |
| Forgot Password: กติกาของ token รีเซ็ตและคำตอบ | <https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html> |
| Session Management: ธงของ cookie คำนำหน้า `__Host-` ความสุ่ม 64 บิต การออกรหัสใหม่ ช่วงหมดอายุ 2 ถึง 5 นาทีและ 15 ถึง 30 นาที อายุรวมตัวอย่าง 4 ถึง 8 ชั่วโมง และการบังคับฝั่ง server (เทียบคำต่อคำ) | <https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html> |
| Authorization: ปฏิเสธเป็นค่าตั้งต้น ตรวจทุกคำขอ และเทสของตรรกะสิทธิ์ | <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html> |
| Input Validation: รูปกับความหมาย รายการอนุญาต เพดานขนาด และการตรวจฝั่ง server | <https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html> |
| Cross Site Scripting Prevention: การเข้ารหัสตามบริบท sink ที่ปลอดภัย และทางหนีของ framework | <https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html> |
| Cross-Site Request Forgery Prevention: token cookie คู่แบบมีลายเซ็น Fetch Metadata พร้อมทางสำรอง header ที่กำหนดเอง ขอบเขตของ SameSite และ CSRF ของหน้า login (เทียบคำต่อคำทั้งหน้า) | <https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html> |
| Server Side Request Forgery Prevention: สองกรณี รายการอนุญาต และช่วงที่อยู่ที่ต้องปฏิเสธ | <https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html> |
| File Upload: นามสกุล ชนิดจริง ชื่อไฟล์ ขนาด และที่เก็บ | <https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html> |
| HTTP Headers: ค่าที่แนะนำของ header แต่ละตัว และ header ที่ควรลบ | <https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html> |
| Cryptographic Storage: อัลกอริทึม โหมด ตัวสุ่ม และการจัดการกุญแจ | <https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html> |
| Transport Layer Security: รุ่นที่เปิดได้ ใบรับรอง และการจัดการ HTTP ธรรมดา | <https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html> |
| REST Security: กติกาของ JWT รหัสสถานะ และ API key | <https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html> |
| OAuth 2.0 Protocol: Authorization Code คู่กับ PKCE ทุกชนิดของ client การเลิกใช้ Implicit Grant และ Password Grant การจำกัดผู้รับของ token และการหมุน refresh token (เทียบคำต่อคำ) | <https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html> |
| Secrets Management: ที่เก็บกลาง การหมุน สิทธิ์อายุสั้นใน CI/CD และลำดับเมื่อหลุด | <https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html> |
| Logging: เหตุการณ์ที่ต้องเขียน และข้อมูลที่ไม่ควรเขียนตรง ๆ | <https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html> |
| NIST SP 800-63B-4: ความยาวรหัสผ่าน ไม่บังคับกฎผสมตัวอักษรและการเปลี่ยนตามรอบ รายการต้องห้าม และตัวเลือกที่กัน phishing | <https://pages.nist.gov/800-63-4/sp800-63b.html> |
| NIST SP 800-63B-4 เป็นฉบับสมบูรณ์ ลงวันที่ 31 ก.ค. 2025 และใช้แทน SP 800-63B | <https://csrc.nist.gov/pubs/sp/800/63/b/4/final> |
| NIST SSDF รุ่น 1.1 (SP 800-218) สี่กลุ่มแนวปฏิบัติ: เตรียมองค์กร ปกป้องซอฟต์แวร์ ผลิตซอฟต์แวร์ที่ปลอดภัย และตอบสนองต่อช่องโหว่ | <https://csrc.nist.gov/Projects/ssdf> |
| NIST SP 800-61 ฉบับปรับปรุงครั้งที่ 3 เผยแพร่ เม.ย. 2025 แทนฉบับปี 2012 · วงจรรับเหตุที่วางบนหน้าที่หกอย่างของ CSF 2.0 บทบาทของคนที่เกี่ยวข้อง องค์ประกอบของนโยบาย และข้อแนะนำส่วน Detect Respond Recover (เทียบคำต่อคำกับ PDF บทที่ 2 และตารางส่วนรับเหตุ) | <https://csrc.nist.gov/pubs/sp/800/61/r3/final> · <https://doi.org/10.6028/NIST.SP.800-61r3> |
| NIST CSF 2.0 ลงวันที่ 26 ก.พ. 2024 หน้าที่หกอย่าง: Govern Identify Protect Detect Respond Recover (เทียบคำต่อคำกับ PDF) | <https://doi.org/10.6028/NIST.CSWP.29> |
| SLSA รุ่น 1.2 สถานะ Approved มีสาย Build สี่ระดับ (L0 ถึง L3) และสาย Source สี่ระดับ (L1 ถึง L4) | <https://slsa.dev/spec/v1.2/> |
| CISA KEV: ใช้เป็นข้อมูลนำเข้าของการจัดลำดับแก้ช่องโหว่ | <https://www.cisa.gov/known-exploited-vulnerabilities-catalog> |
| คู่มือ #StopRansomware: backup ออฟไลน์ที่เข้ารหัสและทดสอบแล้ว การอัปเดตของที่หันออกอินเทอร์เน็ต MFA แบบกัน phishing และการไม่เปิดบริการอย่าง RDP สู่อินเทอร์เน็ต | <https://www.cisa.gov/stopransomware/ransomware-guide> |
| คู่มือเดียวกัน ไฟล์ PDF ที่ระบุวันเผยแพร่ ต.ค. 2023 ส่วนที่ 2: รายการตรวจการรับเหตุยี่สิบเอ็ดข้อ ลำดับแยกเครื่องก่อนปิดเครื่อง และข้อความว่าไม่แนะนำให้จ่ายค่าไถ่ (เทียบคำต่อคำ) | <https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf> |
| ประกาศของ CISA เรื่องหนอน Shai-Hulud บน npm ลงวันที่ 23 ก.ย. 2025 และสิ่งที่แนะนำให้ทำ | <https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem> |
| แผนของ GitHub สำหรับ npm ลงวันที่ 22 ก.ย. 2025: trusted publishing token อายุสั้น และ 2FA แบบ FIDO | <https://github.blog/security/supply-chain-security/our-plan-for-a-more-secure-npm-supply-chain/> |
| `npm ci` (เทียบคำต่อคำ) และ `ignore-scripts` ซึ่งลองรันบน npm 11.7.0 ด้วย package ทดลองแล้ว | <https://docs.npmjs.com/cli/v11/commands/npm-ci> · <https://docs.npmjs.com/cli/v11/using-npm/config> |
| NuGet: `RestorePackagesWithLockFile` `packages.lock.json` และ `dotnet restore --locked-mode` (เทียบคำต่อคำ) | <https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files> |
| pnpm: การติดตั้งใน CI ล้มเมื่อ lockfile ต้องอัปเดต `strictDepBuilds` `allowBuilds` และ `minimumReleaseAge` (เทียบคำต่อคำ) | <https://pnpm.io/cli/install> · <https://pnpm.io/settings> |
| Yarn: `yarn install --immutable` และการตั้งค่า `enableScripts` (อ่านจากซอร์สของ repo `yarnpkg/berry` สายหลัก) | <https://yarnpkg.com/cli/install> · <https://yarnpkg.com/configuration/yarnrc> |
| pip: โหมดตรวจ hash `--require-hashes` `--only-binary` และ `--no-deps` (เทียบคำต่อคำ) | <https://pip.pypa.io/en/stable/topics/secure-installs/> |
| หน้าสรุปรายงาน DBIR ปี 2026 ของ Verizon: 31% ของเหตุข้อมูลรั่วเริ่มจากช่องโหว่ของซอฟต์แวร์ และ 48% มี ransomware เกี่ยวข้อง | <https://www.verizon.com/business/resources/reports/dbir/> |
| บทสรุปผู้บริหารของรายงานเดียวกัน: การใช้ credential ที่ถูกขโมยลดเหลือ 13% · แก้ช่องโหว่ในรายการ KEV ครบ 26% ค่ากลาง 43 วัน · ransomware เพิ่มจาก 44% และ 69% ของผู้ถูกโจมตีไม่จ่าย · บุคคลที่สามเกี่ยวข้อง 48% · คนมีส่วน 62% · phishing 16% (เทียบคำต่อคำกับ PDF) | <https://www.verizon.com/business/resources/executivebriefs/2026-dbir-executive-summary.pdf> |
| พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 มาตรา 37(4) จากคำแปลภาษาอังกฤษอย่างไม่เป็นทางการ: แจ้งสำนักงานภายใน 72 ชั่วโมงนับแต่ทราบเหตุเท่าที่ทำได้ ข้อยกเว้น และการแจ้งเจ้าของข้อมูลเมื่อความเสี่ยงสูง (เทียบคำต่อคำ) | <https://www.mdes.go.th/law/detail/3577> |
| หน้าโครงการ OWASP Top 10 ระบุว่าฉบับ 2025 เป็นฉบับล่าสุดที่เผยแพร่แล้ว | <https://owasp.org/www-project-top-ten/> |
| GitHub: ลำดับเมื่อ push ความลับเข้า repo และสิ่งที่ยังเหลือหลังเขียนประวัติใหม่ | <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository> |
| GitHub: ตัวเลือกของ protected branch | <https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches> |
| GitHub: push protection กันการ push ที่มีความลับก่อนถึง repo | <https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection> |
| GitHub: pull request อัปเดตความปลอดภัยของ Dependabot | <https://docs.github.com/en/code-security/dependabot/dependabot-security-updates/about-dependabot-security-updates> |
| GitHub Actions: การใช้อย่างปลอดภัย (ตรึง action ด้วย SHA เต็ม สิทธิ์ของ token OIDC และการกันการแทรกสคริปต์) | <https://docs.github.com/en/actions/reference/security/secure-use> |
| Claude Code: โหมดสิทธิ์ การกัน prompt injection และข้อจำกัดของขอบเขตโฟลเดอร์ทำงาน | <https://code.claude.com/docs/en/security> |
| Claude Code: กฎ allow ask deny ลำดับของกฎ และตัวอย่างกฎ deny ของไฟล์ความลับ | <https://code.claude.com/docs/en/permissions> |
| Claude Code: sandbox จำกัดอะไร และไม่ทำงานบน Windows โดยตรง | <https://code.claude.com/docs/en/sandboxing> |

**ยังอ่านผ่านบทสรุปเท่านั้น:** แถวของ OWASP ที่ไม่มีคำว่า "เทียบคำต่อคำ" กำกับ เอกสารของ GitHub และเอกสารของ Claude Code

**ที่ยังไม่ได้เปิดอ่าน:** ตัวบทภาษาไทยของ พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคลในราชกิจจานุเบกษา และประกาศหลักเกณฑ์การแจ้งเหตุ พ.ศ. 2565 (เว็บไซต์ราชกิจจานุเบกษาตอบ 403) ·
รายงาน DBIR ปี 2026 ฉบับเต็ม · ตารางส่วนเตรียมพร้อมของ NIST SP 800-61 ฉบับปรับปรุงครั้งที่ 3 · วันเผยแพร่ของ OWASP Top 10 ฉบับ 2025

**แหล่งรองที่อ่านเพื่อดูความครอบคลุม ไม่ได้ใช้เป็นแหล่งของข้อเท็จจริง:** <https://github.com/pitimon/claude-cybersecurity-skill>
เป็นชุดเอกสารอ้างอิงด้านความปลอดภัยยี่สิบสองโดเมน เขียนให้ทีมเฝ้าระวัง ทีมกำกับดูแล และที่ปรึกษา repo นั้นไม่มีไฟล์ LICENSE จึงไม่ได้คัดลอกเนื้อหา
หัวข้อที่การอ่านครั้งนี้ทำให้เพิ่มเข้า `security` คือการให้ตัวสแกนล้มเฉพาะข้อที่พบใหม่ วงจรชีวิตของบัญชีของเครื่อง วันหมดอายุของการยอมรับความเสี่ยง
การค้นหาช่องโหว่แบบเดียวกันหลังเหตุ และการบันทึกการเรียกเครื่องมือของ agent
ทะเบียนมาตรฐานของ repo นั้นทบทวนล่าสุดเมื่อ 2026-02-22 บางรายการจึงเก่ากว่าที่ตรวจในรอบนี้ เช่น OWASP Top 10 ที่ยังเป็นฉบับ 2021
ทีมที่ต้องการความลึกรายโดเมนเกินขอบเขตของ `security` ใช้ชุดนั้นคู่กันได้ โดยตรวจตัวเลขทางกฎหมายกับตัวบทก่อนอ้าง

---

## สิ่งที่ชุดนี้ทำต่างจากต้นทาง

| ต้นทาง | ชุดนี้ | เพราะ |
|---|---|---|
| OpenAI แยก `docs/` ตามชนิดของเอกสารผลิตภัณฑ์ | แยกตามทะเบียนกับบันทึกก่อน | บทเรียนของ repo นี้เอง: ตัวสร้างสรุปเคยเขียนทับบันทึกหลักฐานที่ลงวันที่ เพราะถือว่าไฟล์เอกสารทุกไฟล์เป็นทะเบียน (BACKLOG ข้อ B29) |
| บทความของ OpenAI เล่าถึงทีมที่ให้ agent เขียนโค้ดเกือบทั้งหมด | คนอนุมัติทุกการกระทำที่ย้อนไม่ได้บนของจริง | ระบบเป้าหมายของชุดนี้แตะเงิน สต็อก และข้อมูลที่ผิดแล้วเงียบ (`AI-02`, `AI-18`) |
| Scrum Guide กำหนดทีมที่มี Product Owner, Scrum Master และ Developers พร้อมเหตุการณ์ห้าอย่าง | หยิบมาเฉพาะข้อผูกพันและจังหวะ ไม่มี Scrum Master และใช้ไฟล์ของรอบแทน Daily Scrum | ผู้ใช้เป้าหมายคือคนทำงานคนเดียวหรือทีมเล็กที่ทำงานกับ agent ชุดนี้จึงไม่ได้เป็น Scrum ตามคู่มือ |
| แนวทางของ Google เขียนสำหรับการรีวิวโดยคน | ใช้กับ agent ที่รีวิวงานตัวเองก่อนส่ง และยังต้องมีคนรีวิว | คำรายงานของ agent ว่าตรวจแล้ว ยังไม่ใช่หลักฐานว่าตรวจจริง ([llm-reality.md](llm-reality.md) ข้อ F1) |
