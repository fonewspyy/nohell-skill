---
name: kubernetes
description: >
  วิธีวางงานบน Kubernetes ให้ครบค่าที่ต้องตั้ง เริ่มจากถามว่าต้องใช้จริงไหม แล้วไล่ตามลำดับ:
  สัญญาที่แอปต้องทำได้ก่อน ค่าพื้นฐานของ manifest (requests/limits, probe สามชนิด, replicas กับ PodDisruptionBudget,
  rolling update และการถอย, label, image, securityContext) config กับ Secret เครือข่ายและ NetworkPolicy
  งานที่มีสถานะ รั้วของ cluster (RBAC, Pod Security Admission, ResourceQuota) และสิทธิ์ของ agent
  ใช้เมื่อเขียนหรือรีวิว manifest, Helm chart, Kustomize เมื่อจะย้ายระบบขึ้น Kubernetes
  หรือเมื่อมีคนเสนอให้ใช้ Kubernetes กับระบบที่ยังไม่ได้ใช้
license: MIT
---

# kubernetes — ค่าที่ต้องตั้ง และคำถามว่าต้องใช้ไหม

Kubernetes แก้ปัญหาการจัดวางงานหลายตัวบนเครื่องหลายเครื่อง แลกกับระบบอีกชั้นที่ต้องมีคนดูแล
ไฟล์นี้มีสองหน้าที่: ช่วยตัดสินว่าระบบนี้ต้องใช้ไหม และถ้าใช้ ให้ manifest ทุกตัวมีค่าที่ต้องมีครบตั้งแต่ตัวแรก

ข้อเท็จจริงของ Kubernetes ในไฟล์นี้ตรวจกับเอกสารทางการที่ kubernetes.io เมื่อ 2026-12-08 ลิงก์อยู่ใน [`docs/industry-practices.md`](../../docs/industry-practices.md)
ค่าตั้งต้นและพฤติกรรมเปลี่ยนตามรุ่น ก่อนใช้ให้เปิดเอกสารของรุ่นที่ cluster รันอยู่ ข้อที่ยังไม่ได้ทำหรือยังไม่ได้ตรวจอยู่ท้ายไฟล์

---

## กฎเหล็กสามข้อ

1. **สิ่งที่อยู่บน cluster ต้องตรงกับไฟล์ใน repo** ทุกการเปลี่ยนเข้าทางไฟล์และ pipeline การแก้ด้วยมือบน cluster คือ config ที่ไม่มีใครรู้ว่าต่างจาก repo (`CFG-10`, `SHIP-01`)
2. **Pod ถูกปิดได้ทุกเมื่อ** ตอนขึ้นรุ่นใหม่ ตอนเครื่องถูกถอดออก หรือตอนเครื่องตาย แอปที่ทนเรื่องนี้ไม่ได้ ยังไม่พร้อมขึ้น Kubernetes
3. **agent ไม่ถือสิทธิ์ของ production** ตามตารางของ `delivery` งานของ agent คือเขียนไฟล์ ลองในเครื่อง และอ่านผล

---

## ขั้นที่ 0 — ต้องใช้ไหม

ตอบก่อนเขียน manifest ตัวแรก ข้อนี้คือแถว "ตัวจัดการ container หลายเครื่อง" ในตารางหลักฐานของ `system-design`

| ใช้เมื่อมีข้อใดข้อหนึ่ง พร้อมหลักฐาน | ยังไม่ต้อง เมื่อ |
|---|---|
| งานหลายตัวที่ต้องกระจายบนหลายเครื่อง และต้องย้ายเองเมื่อเครื่องตาย | แอปเดียวกับฐานข้อมูลเดียว ที่เครื่องเดียวรับได้ |
| หลายทีมที่ขึ้นระบบแยกรอบ บนโครงสร้างร่วมกัน | ทีมเดียว ขึ้นระบบสัปดาห์ละไม่กี่ครั้ง |
| องค์กรมี cluster และทีมแพลตฟอร์มดูแลอยู่แล้ว | ต้องตั้ง cluster เองโดยไม่มีคนดูแลประจำ |
| โหลดที่วัดแล้วว่าต้องเพิ่มลดจำนวนตัวรันตามช่วงเวลา | โหลดคงที่ที่เครื่องขนาดเดียวรับได้ทั้งวัน |

- ทางที่เล็กกว่า: เครื่องเดียวหรือสองเครื่องที่รัน container ด้วย pipeline เดิม หรือบริการรัน container ที่ผู้ให้บริการดูแลให้
- เหตุผลที่ไม่นับ: "เผื่ออนาคต" "เป็นมาตรฐาน" "ใส่ไว้ในประวัติการทำงาน" (`AI-04`, `ARCH-11`)
- ตัดสินแล้วว่ายังไม่ใช้ ให้จดสัญญาณที่จะทำให้กลับมาคิดใหม่ลง ADR แล้วทำข้อ 1 ต่อไปอยู่ดี เพราะสัญญาของแอปมีประโยชน์กับทุกแพลตฟอร์ม และทำให้วันที่ต้องย้ายเป็นงานของ manifest อย่างเดียว

---

## ขั้นตอน — แปดขั้น

### 1. สัญญาที่แอปต้องทำได้ก่อน

Kubernetes จัดการได้เฉพาะแอปที่ทำตามสัญญานี้ แอปที่ยังไม่ผ่าน ให้แก้แอปก่อน อย่าใช้ manifest กลบ

```
□ config มาจาก environment หรือไฟล์ที่ mount เข้ามา image เดียวใช้ได้ทุก environment      SHIP-14 CFG-02
□ ตรวจ config ตอนเริ่ม ค่าผิดให้ตายทันทีพร้อมข้อความที่บอกว่าผิดตรงไหน                    CFG-07
□ log ออก stdout เป็นโครงสร้าง ไม่เขียนไฟล์ในตัว container                            OBS-10 OBS-04
□ ไม่เก็บสถานะในหน่วยความจำหรือดิสก์ของตัวเอง ที่ Pod อื่นต้องใช้ (session, ไฟล์อัปโหลด, คิวงาน)
□ ได้สัญญาณ TERM แล้วหยุดรับงานใหม่ ทำงานที่ค้างให้จบ แล้วออกเองภายในช่วงผ่อนผัน
□ มีทางตรวจสุขภาพที่ตอบตามจริง แยกคำถาม "เริ่มเสร็จหรือยัง" "ยังมีชีวิตไหม" "พร้อมรับงานไหม"    OBS-09
□ งานที่ถูกตัดกลางทางแล้วรันใหม่ ให้ผลเท่าเดิม                                        TXN-06 JOB-05
□ สองรุ่นทำงานพร้อมกันได้ ระหว่างที่กำลังขึ้นรุ่นใหม่                                   SHIP-07
```

ข้อสุดท้ายมาจากวิธีขึ้นรุ่นตั้งต้นของ Deployment ซึ่งเปลี่ยน Pod ทีละส่วน ช่วงนั้นรุ่นเก่ากับรุ่นใหม่อ่านเขียนฐานข้อมูลเดียวกัน
การเปลี่ยน schema จึงต้องเป็นแบบ expand-contract ตาม `data-migration`

### 2. ค่าพื้นฐานของ manifest

งานที่รันยาวใช้ Deployment หรือ StatefulSet เสมอ Pod ที่สร้างเดี่ยว ๆ จะไม่ถูกสร้างใหม่เมื่อเครื่องที่มันอยู่ตาย

| ค่า | ตั้งอย่างไร | ถ้าไม่ตั้ง |
|---|---|---|
| `resources.requests` | CPU และหน่วยความจำ จากค่าที่วัดตอนรันจริง ตัวจัดวางใช้ค่านี้เลือกเครื่อง | Pod อยู่ระดับ BestEffort ซึ่งถูกไล่ออกเป็นกลุ่มแรกเมื่อเครื่องขาดทรัพยากร |
| `resources.limits.memory` | ตั้งเสมอ ค่าตั้งต้นของไฟล์นี้คือเท่ากับ request | แอปที่รั่วกินหน่วยความจำของเครื่องจนงานอื่นถูกไล่ |
| `resources.limits.cpu` | เลือกโดยรู้ผล: เกินแล้วถูกหน่วง ไม่ถูกฆ่า เอกสารความปลอดภัยทางการให้ตั้งกับงานที่อ่อนไหว | (ทางเลือก) |
| `startupProbe` | สำหรับแอปที่เริ่มช้า probe อีกสองตัวรอจนตัวนี้ผ่าน | แอปถูกรีสตาร์ทระหว่างที่ยังเริ่มไม่เสร็จ |
| `livenessProbe` | ตรวจเฉพาะตัวกระบวนการเอง ไม่ผูกกับฐานข้อมูลหรือระบบอื่น | ถ้าผูก: ระบบปลายทางช้าทีเดียว kubelet รีสตาร์ททุก Pod พร้อมกัน เอกสารทางการเตือนว่า liveness ที่ตั้งผิดทำให้ล้มต่อเนื่องได้ |
| `readinessProbe` | ตอบว่ารับงานได้ไหมตอนนี้ ไม่ผ่านแล้ว Pod ถูกถอดจากปลายทางของ Service โดยไม่ถูกรีสตาร์ท | คำขอถูกส่งให้ Pod ที่ยังไม่พร้อม |
| `replicas` | สองขึ้นไปสำหรับงานที่ล่มไม่ได้ | เครื่องเดียวถูกถอด บริการหาย |
| PodDisruptionBudget | จำกัดว่าการรบกวนที่ตั้งใจ (เช่นถอดเครื่องเพื่ออัปเกรด) ทำให้ Pod หายพร้อมกันได้กี่ตัว | การอัปเกรด cluster ถอด Pod ทุกตัวพร้อมกันได้ |
| `strategy` | ค่าตั้งต้นคือ RollingUpdate ที่ `maxSurge` และ `maxUnavailable` อย่างละ 25% | (ใช้ค่าตั้งต้นได้) |
| `terminationGracePeriodSeconds` | ยาวกว่างานที่ค้างนานที่สุดที่วัดได้ บวกเวลาของ `preStop` ถ้ามี ค่าตั้งต้นคือ 30 วินาที | งานที่ค้างนานกว่า 30 วินาทีถูกตัดกลางทาง |
| image | อ้างด้วย digest แบบ sha256 หรืออย่างน้อย tag ที่ไม่ถูกเขียนทับ ห้าม `latest` | ไม่รู้ว่ารุ่นไหนรันอยู่ และถอยไปรุ่นก่อนไม่ได้ (`SHIP-15`, `SHIP-04`) |
| label | ชุด `app.kubernetes.io/name` `instance` `version` `component` `part-of` `managed-by` | เครื่องมือและคนเลือกของไม่ได้ |
| `automountServiceAccountToken` | `false` ถ้าแอปไม่เรียก API ของ Kubernetes | ทุก Pod ถือ token ที่ไม่ได้ใช้ |
| `securityContext` | ตามระดับ Restricted ในตัวอย่างข้างล่าง | container รันด้วย root และขอสิทธิ์เพิ่มได้ |

PodDisruptionBudget กันได้เฉพาะการรบกวนที่ตั้งใจ เครื่องตายเองกันไม่ได้ แต่ยังถูกนับรวมในงบ

Pod ที่ทุก container ตั้ง request เท่ากับ limit ทั้ง CPU และหน่วยความจำ ได้ระดับ Guaranteed ซึ่งถูกไล่เป็นกลุ่มสุดท้าย
ตั้งไม่ครบได้ Burstable ไม่ตั้งเลยได้ BestEffort

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: goods-receipt-api
  labels:
    app.kubernetes.io/name: goods-receipt-api
    app.kubernetes.io/part-of: wms
    app.kubernetes.io/managed-by: kustomize
spec:
  replicas: 2
  selector:
    matchLabels:
      app.kubernetes.io/name: goods-receipt-api
  template:
    metadata:
      labels:
        app.kubernetes.io/name: goods-receipt-api
        app.kubernetes.io/part-of: wms
    spec:
      automountServiceAccountToken: false
      terminationGracePeriodSeconds: 45        # มากกว่างานที่ค้างนานสุดที่วัดได้
      securityContext:
        runAsNonRoot: true
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: api
          image: registry.example.com/wms/goods-receipt-api@sha256:<digest>
          ports:
            - name: http
              containerPort: 8080
          resources:
            requests: { cpu: 250m, memory: 512Mi }   # จากค่าที่วัด ไม่ใช่ค่าที่ลอกมา
            limits:   { memory: 512Mi }
          startupProbe:
            httpGet: { path: /health/started, port: http }
            periodSeconds: 5
            failureThreshold: 24
          livenessProbe:
            httpGet: { path: /health/live, port: http }
          readinessProbe:
            httpGet: { path: /health/ready, port: http }
          securityContext:
            allowPrivilegeEscalation: false
            capabilities:
              drop: ["ALL"]
---
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: goods-receipt-api
spec:
  maxUnavailable: 1
  selector:
    matchLabels:
      app.kubernetes.io/name: goods-receipt-api
```

ตัวเลขในตัวอย่างเป็นที่วางค่า ทุกตัวต้องมาจากการวัดของระบบจริง ตัวอย่างนี้ยังไม่ได้ลองกับ cluster จริงโดยผู้เขียน
`readOnlyRootFilesystem` ไม่อยู่ในระดับใดของ Pod Security Standards เพิ่มได้เป็นการกันอีกชั้นเมื่อแอปไม่เขียนดิสก์ของตัวเอง

**ลำดับตอน Pod ถูกปิด** ตามหน้า Pod Termination ของเอกสารทางการ

1. Pod ถูกสั่งลบ ช่วงผ่อนผันเริ่มนับ ค่าตั้งต้นคือ 30 วินาที
2. container ที่มี hook `preStop` kubelet รัน hook ก่อน และ hook ต้องจบก่อนจึงจะส่งสัญญาณ TERM ได้
   ช่วงผ่อนผันเริ่มนับก่อน hook ทำงาน เวลาของ hook จึงกินช่วงผ่อนผันไปด้วย ถ้า hook ยังไม่จบเมื่อครบช่วง kubelet ขอต่อเวลาครั้งเดียว 2 วินาที
3. kubelet ส่ง TERM ให้ process หมายเลข 1 ของทุก container หลาย container ได้สัญญาณต่างเวลากันและไม่มีลำดับ
4. ในเวลาเดียวกับที่ kubelet เริ่มปิด control plane ประเมินการถอด Pod ออกจาก EndpointSlice ของ Service
   ปลายทางที่กำลังปิดไม่ถูกลบทันที แต่ค่า `ready` เป็น `false` เสมอ ตัวกระจายงานจึงไม่ส่งงานปกติมาให้ ส่วนค่า `serving` บอกว่ายังรับงานได้จริงไหม ไว้ใช้ระบายการเชื่อมต่อ
5. ครบช่วงผ่อนผันแล้วยังมี container รันอยู่ จะได้ KILL

ข้อ 2 ถึง 4 เกิดคู่ขนานกัน คำขอใหม่จึงยังมาถึง Pod ได้ชั่วครู่หลังได้ TERM แอปต้องรับคำขอเหล่านั้นต่อจนจบตามสัญญาข้อ TERM ในข้อ 1
ถ้าวัดแล้วยังเห็นคำขอล้มตอนขึ้นรุ่น ให้เพิ่มการหน่วงใน `preStop` และยืด `terminationGracePeriodSeconds` ให้ครอบ ค่าที่หน่วงเป็นข้อเสนอของผู้เขียน เอกสารที่อ่านไม่ได้กำหนดตัวเลข

**ขยายจำนวน Pod อัตโนมัติและการกระจาย**

- HorizontalPodAutoscaler คำนวณจำนวนที่ต้องการจากจำนวนปัจจุบัน คูณ ค่าที่วัดได้ หาร ค่าเป้า แล้วปัดขึ้น ตรวจทุก 15 วินาทีเป็นค่าตั้งต้น
  ไม่ขยับเมื่ออัตราส่วนห่างจาก 1 ไม่เกิน 0.1 และรอ 5 นาทีก่อนลดจำนวน
- เป้าแบบร้อยละของ CPU คิดจาก `resources.requests` container ที่ไม่ตั้ง request ทำให้ตัวเลขของ Pod นั้นไม่ถูกนิยาม และตัวขยายไม่ทำอะไรกับตัวเลขนั้น
- เมื่อเปิด HorizontalPodAutoscaler ให้เอา `spec.replicas` ออกจาก manifest ไม่อย่างนั้นทุกครั้งที่ apply จำนวน Pod ถูกดึงกลับไปค่าในไฟล์
  เอกสารเตือนว่าการเอาออกอาจทำให้จำนวน Pod ลดลงครั้งหนึ่ง เพราะค่าตั้งต้นของ `replicas` คือ 1 และให้วิธีเอาออกที่เลี่ยงเรื่องนี้ไว้
- การกระจายข้ามเครื่องหรือโซนใช้ `topologySpreadConstraints` ซึ่งมี `maxSkew` `topologyKey` และ `whenUnsatisfiable`
  ค่าตั้งต้นของตัวหลังคือ `DoNotSchedule` อีกค่าคือ `ScheduleAnyway` เอกสารระบุว่าไม่รับประกันว่ายังกระจายตามเงื่อนไขหลัง Pod ถูกเอาออก การลดจำนวนจึงทำให้เอียงได้

**งานที่รันแล้วจบ**

- Job: `restartPolicy` ใช้ได้เฉพาะ `Never` หรือ `OnFailure` · `backoffLimit` ตั้งต้นที่ 6 · `activeDeadlineSeconds` มีผลเหนือ `backoffLimit` ·
  เอกสารแนะนำให้ตั้ง `ttlSecondsAfterFinished` เพื่อให้ Job ที่จบแล้วถูกเก็บกวาด
- CronJob สร้าง Job ประมาณหนึ่งครั้งต่อรอบ เอกสารระบุว่าบางสถานการณ์สร้างสองครั้งหรือไม่สร้างเลย งานจึงต้องรันซ้ำแล้วได้ผลเท่าเดิมตามสัญญาในข้อ 1
- `concurrencyPolicy` มี `Allow` ซึ่งเป็นค่าตั้งต้น `Forbid` และ `Replace` งานที่ห้ามซ้อนกันต้องตั้งเอง
- เขตเวลาตั้งที่ `.spec.timeZone` ถ้าไม่ตั้ง ตารางเวลาถูกตีความตามเขตเวลาของ kube-controller-manager การใส่ `TZ` หรือ `CRON_TZ` ในตารางเวลาไม่รองรับ
- พลาดเกิน 100 รอบ ตัวควบคุมบันทึกคำเตือนแล้วเริ่มเฉพาะรอบล่าสุด รอบก่อนหน้าไม่ถูกรันย้อนหลัง
- ประวัติที่เก็บตั้งต้นคือ Job ที่สำเร็จ 3 ตัวและที่ล้มเหลว 1 ตัว

### 3. config และความลับ

- ค่าที่ไม่ลับอยู่ใน ConfigMap ค่าที่ลับอยู่ใน Secret ห้ามสลับ
- Secret ถูกเก็บแบบ base64 และไม่ถูกเข้ารหัสใน etcd เป็นค่าตั้งต้น cluster ต้องเปิดการเข้ารหัสตอนเก็บ และจำกัดว่าใครอ่าน Secret ได้
- ไฟล์ manifest ของ Secret ที่มีค่าจริง ห้ามเข้า repo (`SEC-02`) ทางที่เอกสารทางการแนะนำคือที่เก็บความลับภายนอก ต่อเข้ามาผ่าน Secrets Store CSI driver หรือเครื่องมือของทีมแพลตฟอร์ม
- ห้ามพิมพ์ค่า config ที่มีความลับตอนเริ่ม (`CFG-06`)
- เปลี่ยน config แล้วต้องรู้ว่า Pod ที่รันอยู่ได้ค่าใหม่เมื่อไหร่ ทางที่ตรวจได้คือให้การเปลี่ยน config เป็นการขึ้นรุ่นใหม่ผ่าน pipeline เหมือนโค้ด

### 4. เครือข่าย

- Pod คุยกันผ่าน Service ที่เลือก Pod ด้วย label ห้ามผูกกับ IP ของ Pod (`CFG-03`)
- ทางเข้าจากนอก cluster: Gateway API (GatewayClass, Gateway, HTTPRoute) ซึ่งเอกสารทางการเรียกว่าเป็นตัวต่อจาก Ingress cluster ที่ใช้ Ingress อยู่แล้วให้ตามของเดิม
- Pod ทุกตัวรับการเชื่อมต่อจากทุกที่เป็นค่าตั้งต้น ให้ทุก namespace มี NetworkPolicy ที่ปิดทั้งหมดก่อน แล้วเปิดเฉพาะเส้นที่ต้องใช้

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-ingress
spec:
  podSelector: {}
  policyTypes: ["Ingress"]
```

- NetworkPolicy มีผลเมื่อ cluster ใช้ network plugin ที่รองรับเท่านั้น ถ้าไม่รองรับ ไฟล์ถูกรับเข้าไปโดยไม่กันอะไรเลย ต้องทดสอบว่าเส้นที่ควรถูกปิดถูกปิดจริง (`AI-19`)
- หน้าดูแลระบบและทางตรวจสุขภาพไม่เปิดสู่ภายนอก (`SEC-16`)

### 5. งานที่มีสถานะ

- ฐานข้อมูลของระบบงาน: ค่าตั้งต้นของไฟล์นี้คือใช้บริการฐานข้อมูลที่มีคนดูแล หรือเครื่องฐานข้อมูลเดิมที่อยู่นอก cluster การรันฐานข้อมูลใน cluster ต้องมีคนที่กู้ได้จริงและซ้อมแล้ว
- ไฟล์ที่ผู้ใช้อัปโหลดไปอยู่ที่เก็บไฟล์ภายนอก ไม่อยู่ในดิสก์ของ Pod
- งานที่มีสถานะซึ่งต้องรันใน cluster จริง ๆ ใช้ StatefulSet และต้องตอบได้ว่า backup อยู่ไหน กู้ครั้งล่าสุดเมื่อไหร่ (`SHIP-06`)
- StatefulSet ต้องมี headless Service ที่ทีมสร้างเอง Pod ถูกสร้างตามลำดับจากตัวที่ 0 และถูกปิดย้อนลำดับ
  การลบ StatefulSet ไม่รับประกันลำดับการปิด เอกสารให้ลดจำนวนเป็น 0 ก่อนลบ
- volume ของ StatefulSet ไม่ถูกลบเมื่อ Pod หรือ StatefulSet ถูกลบ ต้องลบเอง พฤติกรรมนี้ปรับได้ที่ `persistentVolumeClaimRetentionPolicy` ซึ่งมี `whenDeleted` กับ `whenScaled`
- volume ที่ถูกจัดสรรอัตโนมัติรับนโยบายคืนพื้นที่จาก StorageClass ซึ่งตั้งต้นเป็น `Delete` การลบ PersistentVolumeClaim จึงลบที่เก็บจริงไปด้วย
  ข้อมูลที่หายไม่ได้ให้ใช้ StorageClass ที่ตั้งเป็น `Retain` นโยบาย `Recycle` ถูกเลิกใช้แล้ว
- โหมดเข้าถึงของ volume มี `ReadWriteOnce` `ReadOnlyMany` `ReadWriteMany` และ `ReadWriteOncePod` เลือกตามจำนวนเครื่องและ Pod ที่ต้องเขียนพร้อมกัน

### 6. ขึ้นระบบและถอย

ลำดับการขึ้นเป็นของ `delivery` ส่วนที่เฉพาะกับ Kubernetes มีเท่านี้

```
□ manifest อยู่ใน repo ก่อนถูก apply และ pipeline เป็นทางเดียวที่ apply
□ ดูผลต่างก่อน apply ด้วย  kubectl diff -f <ไฟล์>  รหัสออก 0 คือไม่ต่าง 1 คือมีผลต่าง มากกว่า 1 คือคำสั่งล้ม
□ ให้ API server ตรวจโดยไม่บันทึกด้วย  kubectl apply --dry-run=server -f <ไฟล์>
□ แยก environment ด้วย namespace หรือ cluster และ image ตัวเดียวกันวิ่งผ่านทุก environment     SHIP-14 SHIP-11
□ รอผลด้วย  kubectl rollout status deployment/<ชื่อ>  คำสั่งนี้ออกด้วยรหัสไม่เป็นศูนย์เมื่อเกินเวลาที่กำหนด
□ smoke test หลัง rollout ผ่าน และมีคนหรือการแจ้งเตือนเฝ้าช่วงแรก                         SHIP-13 SHIP-12
□ ถอยด้วย  kubectl rollout undo deployment/<ชื่อ>  (เลือกรุ่นด้วย --to-revision=N) ซ้อมบน staging แล้ว   SHIP-04
□ หลังถอยฉุกเฉิน แก้ไฟล์ใน repo ให้ตรงกับที่รันอยู่ทันที                                 SHIP-10
```

- Deployment เก็บประวัติรุ่นไว้ตาม `revisionHistoryLimit` ซึ่งค่าตั้งต้นคือ 10
- pipeline ที่ใช้ `kubectl diff` เป็นด่าน ต้องแยกรหัสออก 1 ออกจากรหัสที่มากกว่า 1 รหัส 1 แปลว่ามีของจะเปลี่ยน ซึ่งเป็นผลปกติของการขึ้นรุ่น
- kubectl รองรับไฟล์ kustomization ตั้งแต่รุ่น 1.14 ดูผลที่ประกอบแล้วด้วย `kubectl kustomize <โฟลเดอร์>` และ apply ด้วย `kubectl apply -k <โฟลเดอร์>`
- `rollout undo` ถอยได้เฉพาะ Pod ข้อมูลที่ migration เปลี่ยนไปแล้วไม่ถอยตาม (`SHIP-17`)

### 7. มองเห็น

- log ออก stdout และถูกเก็บออกนอกเครื่อง Pod ที่ถูกแทนแล้ว log ในตัวหายไปด้วย (`OBS-10`)
- ตัวเลขที่ต้องมีอย่างน้อย: จำนวนครั้งที่ container ถูกรีสตาร์ท การถูกฆ่าเพราะหน่วยความจำเกิน การถูกหน่วง CPU จำนวน Pod ที่พร้อมเทียบกับที่ขอ และตัวเลขทางธุรกิจของแอปเอง (`OBS-07`, `OBS-08`)
- รหัสตามรอยของคำขอวิ่งผ่านทุก service (`OBS-06`)
- container ที่ถูกรีสตาร์ทซ้ำเป็นสัญญาณให้สืบ ห้ามแก้ด้วยการเพิ่ม limit หรือยืดเวลา probe จนกว่าจะรู้เหตุ (`AI-14`)

### 8. รั้วของ cluster

ส่วนนี้เป็นงานของคนดูแล cluster ทีมแอปต้องรู้ว่ามีอะไรบ้าง เพราะรั้วเหล่านี้ทำให้ manifest ที่ตั้งไม่ครบถูกปฏิเสธ

| รั้ว | ตั้งอย่างไร |
|---|---|
| RBAC | สิทธิ์น้อยที่สุด ผูกในระดับ namespace ก่อนระดับ cluster ไม่ใช้ wildcard ไม่แจก `cluster-admin` และไม่เพิ่มใครเข้ากลุ่ม `system:masters` |
| Pod Security Admission | ติด label `pod-security.kubernetes.io/<โหมด>: <ระดับ>` ที่ namespace โหมดมี `enforce` `audit` `warn` ระดับมี Privileged, Baseline, Restricted |
| ResourceQuota และ LimitRange | โควตาต่อ namespace เมื่อมีโควตาของ CPU หรือหน่วยความจำ Pod ที่ไม่ระบุ requests/limits อาจถูกปฏิเสธ LimitRange ใส่ค่าตั้งต้นให้ได้ |
| NetworkPolicy ปิดทั้งหมด | ทุก namespace ตามข้อ 4 |
| การเข้ารหัส Secret ตอนเก็บ | เปิดที่ระดับ cluster ตามข้อ 3 |

ระดับ Restricted บังคับ `runAsNonRoot` · `allowPrivilegeEscalation: false` · ทิ้ง capability ทั้งหมด (เพิ่มกลับได้เฉพาะ `NET_BIND_SERVICE`) · seccomp แบบ `RuntimeDefault` หรือ `Localhost`
ทางเริ่มที่ผู้เขียนแนะนำ: เปิด `warn` กับ `audit` ที่ระดับ Restricted ก่อน แก้ manifest จนไม่มีคำเตือน แล้วจึงเปิด `enforce`

---

## agent ทำเองได้แค่ไหน

ตารางนี้ขยายตารางของ `delivery` สำหรับ Kubernetes ทีมปรับได้ แต่ต้องเขียนฉบับที่ใช้ไว้ใน `AGENTS.md` และบังคับด้วย RBAC

| ทำเองได้ | ต้องมีคนอนุมัติก่อน | ห้าม |
|---|---|---|
| เขียนและแก้ manifest, chart, pipeline | apply เข้า staging นอก pipeline | ถือ kubeconfig หรือ token ของ production |
| ตรวจ manifest กับ schema และกติกาของทีม | ทุกการเปลี่ยนที่ไปถึง production | `kubectl edit` `patch` `delete` `scale` บน production โดยตรง |
| apply และลองบน cluster ในเครื่อง | เพิ่ม operator, CRD หรือ chart ของคนอื่น (`AI-17`) | เข้าไปแก้ของใน Pod ที่รันอยู่ |
| อ่านสถานะ log และ event ของ dev กับ staging ด้วยสิทธิ์อ่านอย่างเดียว | เปลี่ยน RBAC, NetworkPolicy, โควตา | ลด limit ปิด probe หรือลดระดับ Pod Security เพื่อให้ขึ้นผ่าน |
| เสนอค่า requests/limits จากตัวเลขที่วัด | เปลี่ยน requests/limits ของ production | ลบ namespace, PersistentVolumeClaim หรือ Secret |

---

## ยังไม่ได้ทำ หรือยังไม่ได้ตรวจ

- **manifest ในไฟล์นี้ยังไม่เคยถูก apply กับ cluster จริง** เครื่องที่ใช้เขียนไม่มี kubectl และไม่มี cluster ในเครื่อง
  สิ่งที่ตรวจแล้วมีแค่ว่า YAML อ่านได้และมีค่าครบตามตารางของข้อ 2 ก่อนใช้ให้รัน `kubectl apply --dry-run=server` กับ cluster ของทีม
- ข้อเท็จจริงที่เพิ่มเมื่อ 2026-12-08 เทียบคำต่อคำกับไฟล์ Markdown ต้นฉบับของเอกสารทางการสาย `main` ซึ่งตามรุ่นล่าสุด
  cluster ที่รันรุ่นเก่ากว่าอาจต่างออกไป ให้เปิดเอกสารของรุ่นที่ใช้
- เอกสารที่อ่านไม่ได้กำหนดว่าต้องหน่วงใน `preStop` นานเท่าไร ค่าที่ใช้ต้องมาจากการวัดของระบบเอง
- Helm ยังไม่ได้ตรวจ ไฟล์นี้ไม่เลือกระหว่าง Helm กับ Kustomize ให้ ใช้ตัวที่ทีมแพลตฟอร์มใช้อยู่
- รายละเอียดของ HorizontalPodAutoscaler ที่ใช้ตัวเลขนอกเหนือจาก CPU และหน่วยความจำ และการขยายจำนวนเครื่อง ไม่อยู่ในชุดที่ตรวจ

---

## ปรับตามขนาด

| สถานการณ์ | อย่างน้อยต้องมี |
|---|---|
| ยังไม่ใช้ Kubernetes | ขั้นที่ 0 และข้อ 1 |
| ลองบน cluster ในเครื่องหรือ dev | ข้อ 1 ข้อ 2 และ manifest อยู่ใน repo |
| ขึ้น cluster ที่ทีมแพลตฟอร์มดูแล | ข้อ 1 ถึง 7 และรู้ว่ารั้วในข้อ 8 ตั้งไว้อย่างไร |
| ดูแล cluster เอง | ครบแปดข้อ และมีคนรับผิดชอบการอัปเกรด cluster |

---

## ผลลัพธ์ที่ต้องส่ง

```
ต้องใช้ไหม:      <ใช้ เพราะ <หลักฐาน>>   หรือ   <ยังไม่ใช้ · สัญญาณที่จะกลับมาคิดใหม่>
สัญญาของแอป:     <ผ่านกี่ข้อจากแปด> · ข้อที่ยังไม่ผ่าน: <รายการ>
manifest:        <ไฟล์> · requests/limits มาจาก <การวัดไหน> · QoS <ระดับ>
probe:           startup <มี/ไม่มี> · liveness ตรวจ <อะไร> · readiness ตรวจ <อะไร>
ความปลอดภัย:      Pod Security <ระดับ + โหมด> · NetworkPolicy <มี + ทดสอบแล้วว่ากันจริง / ยังไม่ทดสอบ>
ถอย:            <คำสั่ง> · ซ้อมเมื่อ <วันที่> → <ผล>
ลองแล้วที่:        <cluster ในเครื่อง | dev | staging | ยังไม่ได้ลอง>
ข้อที่เปิดเอกสารรุ่นจริงแล้ว: <รายการ>
```

---

## เกี่ยวข้องกับอะไรบ้าง

| เรื่อง | ไปดูที่ |
|---|---|
| ต้องมี Kubernetes ไหม เทียบกับความซับซ้อนชนิดอื่น | `system-design` ตารางหลักฐาน |
| ลำดับการขึ้นระบบ การอนุมัติ และ runbook | `delivery` |
| ตัวตน ความลับ และ supply chain นอกเหนือจากรั้วของ cluster | `security` |
| เปลี่ยน schema ระหว่างที่สองรุ่นรันพร้อมกัน | `data-migration` |
| หลักฐานว่าสิ่งที่ตั้งทำงานจริง | `proof` |
| ลิงก์เอกสารทางการที่ใช้ตรวจ | [`docs/industry-practices.md`](../../docs/industry-practices.md) |
