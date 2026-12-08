# แผนที่มาตรฐาน — ISO ข้อไหนตรงกับอะไรในชุดนี้

เอกสารนี้ตอบคำถามเดียว: ถ้ามีคนถามว่า "ทำตามมาตรฐานข้อนี้อย่างไร" ให้ชี้ไปที่ skill หรือหมวดไหน
เป็นของที่คนและผู้ตรวจอ่าน agent ไม่ต้องโหลดระหว่างทำงาน

## ข้อจำกัดที่ต้องรู้ก่อนอ้างเอกสารนี้

1. **การทำตามชุดนี้ไม่ทำให้ได้ใบรับรอง** ISO 9001 และ ISO/IEC 27001 รับรอง *องค์กร* ผ่านการตรวจโดยหน่วยรับรอง
   ชุดนี้ช่วยให้งานวิศวกรรมมีหลักฐานที่การตรวจต้องการ ส่วนนโยบาย การตรวจติดตามภายใน และการทบทวนโดยฝ่ายบริหาร อยู่นอกขอบเขต
2. **ข้อความในตารางเป็นการสรุปความ ไม่ใช่ตัวบท** ตัวบทมีลิขสิทธิ์และต้องซื้อ ก่อนอ้างในเอกสารทางการให้เปิดฉบับจริงเทียบ
3. **แต่ละแถวบอกสถานะการยืนยัน** ✔ คือเลขข้อและชื่อข้อถูกเทียบกับหน้าทางการหรือสารบัญที่เผยแพร่ เมื่อ 2026-12-08
   ○ คือเขียนจากความรู้ทั่วไปของผู้เขียน ยังไม่ได้เทียบกับตัวบท

---

## 1. คุณภาพของตัวผลิตภัณฑ์ — ISO/IEC 25010:2023

รุ่นปี 2023 มีคุณลักษณะคุณภาพเก้าด้าน (รุ่น 2011 มีแปด) `proof` ใช้ทั้งเก้าเป็นคำถามกันลืมก่อนปิดงาน

| ด้าน | skill ที่เป็นกระบวนการ | หมวดในแคตตาล็อก | ยืนยัน |
|---|---|---|---|
| Functional suitability | `business-rules` · `test-integrity` | `TEST` · `AGG` · `TYPE` · `TIME` · `DATA` | ✔ |
| Performance efficiency | | `PERF` · `SQL` · `CACHE` · `MEAS` | ✔ |
| Compatibility | `architecture` (สัญญาที่รอยต่อ) | `API` · `INT` · `REG` | ✔ |
| Interaction capability (เดิมชื่อ Usability) | `ui-composition` · `document-craft` | `FE` · `FILE` · `MOBILE` | ✔ |
| Reliability | `data-migration` | `TXN` · `ERR` · `JOB` · `OBS` | ✔ |
| Security | | `SEC` · `CFG` · `PDPA` | ✔ |
| Maintainability | `architecture` · `conventions` · `archaeology` | `ARCH` · `CODE` · `SSOT` · `LEG` · `AI` | ✔ |
| Flexibility (เดิมชื่อ Portability) | | `CFG` · `SHIP` · `TOOL` | ✔ |
| Safety (เพิ่มในรุ่น 2023) | | `ERR` · `ML` | ✔ |

ด้าน Safety ครอบคลุมบางที่สุด ชุดนี้เขียนจากระบบงานธุรกิจ ซึ่งความเสียหายหลักคือข้อมูลและเงิน
ระบบที่ความผิดพลาดกระทบชีวิตหรือทรัพย์สินทางกายภาพต้องใช้มาตรฐานเฉพาะทางเพิ่ม

คุณสมบัติย่อยห้าตัวของ Maintainability (modularity, reusability, analysability, modifiability, testability) ถูกใช้เป็นคำถามปิดท้ายใน `architecture` ○

## 2. คุณภาพของซอร์สโค้ดที่เครื่องวัดได้ — ISO/IEC 5055:2021

มาตรฐานนี้นับจุดอ่อนในซอร์สโค้ดตามรายการ CWE ในสี่ด้าน ซึ่งเป็นงานชนิดเดียวกับชั้นกฎอัตโนมัติของชุดนี้

| ด้านที่ 5055 วัด | สิ่งที่ชุดนี้มี | ยืนยัน |
|---|---|---|
| Maintainability | กฎ regex ของหมวด `CODE` `SQL` ใน `hell-rules.yaml` · ตัวชี้วัด ratchet ตาม `LEG-15` | ✔ |
| Performance efficiency | กฎของหมวด `SQL` `PERF` · `detect-sqlserver.sql` | ✔ |
| Reliability | กฎของหมวด `ERR` `TXN` | ✔ |
| Security | กฎของหมวด `SEC` `CFG` | ✔ |

ชุดนี้ **ไม่ได้** คำนวณค่าตามสูตรของ 5055 และรายการกฎไม่ได้เทียบกับรายการ CWE ของมาตรฐานทีละข้อ
ถ้าสัญญาจ้างกำหนดให้รายงานตาม 5055 ต้องใช้เครื่องมือวิเคราะห์โค้ดที่ประกาศรองรับมาตรฐานนี้

## 3. กระบวนการและหลักฐาน — ISO 9001:2015

| ข้อ | สาระโดยย่อ | สิ่งที่ชุดนี้ทำ | ยืนยัน |
|---|---|---|---|
| 7.5 Documented information | เอกสารต้องระบุตัวตนได้ มีรูปแบบ ผ่านการทบทวน และคุมรุ่น | Impact Map ใน `docs/impact/` · ADR ใน `docs/adr/` · ขั้นที่ 7 ของ `document-craft` · กฎแกนข้อ 9 (ทุกอย่างผ่าน repo) | ✔ |
| 8.3.3 Design and development inputs | ความต้องการต้องครบและไม่ขัดกันก่อนออกแบบ | Impact Map 13 ช่อง · Ask Gate · `kickoff` เฟส 0-1 | ✔ |
| 8.3.4 Design and development controls | มีการทบทวน การทวนสอบ และการรับรองผล | `proof` (ระดับหลักฐาน) · `test-integrity` | ✔ |
| 8.3.5 Design and development outputs | ผลลัพธ์ตรงกับ input และระบุเกณฑ์ยอมรับ | รายงานปิดงานของ `principal-engineer` · บล็อกผลลัพธ์ของ `proof` | ✔ |
| 8.3.6 Design and development changes | การเปลี่ยนแปลงถูกระบุ ทบทวน และบันทึก | "ต่องานเดียว ห้ามทำเกินขอบเขต" · การแก้ Impact Map ต้องเขียนลงไฟล์เดิม · `LEG-06` | ✔ |
| 8.5.2 Identification and traceability | สอบย้อนจากผลลัพธ์กลับไปหาที่มาได้ | ตารางสอบย้อนในขั้นที่ 1 ของ `proof` · รหัสกฎในชื่อเทส (`TEST-16`) · ID ในแคตตาล็อกห้าม renumber | ✔ |
| 8.7 Control of nonconforming outputs | ของที่ไม่ผ่านต้องถูกระบุและไม่ถูกส่งต่อโดยไม่ตั้งใจ | "เมื่อการตรวจไม่ผ่าน" ใน `proof` · เงื่อนไขหยุดของ `principal-engineer` · `nohell-debt` สำหรับของที่ยอมปล่อย | ✔ |
| 9.1 Monitoring, measurement, analysis and evaluation | วัดผล และรู้ว่าตัววัดเชื่อได้แค่ไหน | หมวด `OBS` `MEAS` · `eval/` ของ repo นี้ | ○ |
| 10.2 Nonconformity and corrective action | แก้ที่สาเหตุ และกันไม่ให้เกิดซ้ำ | เทสหนึ่งตัวต่อบั๊กที่แก้ (`TEST-14`) · `/nohell-dig` · กฎการทบทวนระดับใน CONTRIBUTING · `AI-12` | ✔ |

## 4. การทดสอบ — ISO/IEC/IEEE 29119

| ส่วน | สาระโดยย่อ | สิ่งที่ชุดนี้ทำ | ยืนยัน |
|---|---|---|---|
| 29119-4 Test techniques | เทคนิคออกแบบเคสจากข้อกำหนด: equivalence partitioning, boundary value analysis, decision table testing, state transition testing | ขั้นที่ 3 ของ `test-integrity` เลือกเทคนิคตามรูปร่างของกฎ | ✔ |
| 29119-3 Test documentation | เอกสารของงานทดสอบ | บล็อก "ผลลัพธ์ที่ต้องส่ง" ของ `test-integrity` (ย่อกว่าที่มาตรฐานกำหนดมาก) | ○ |
| 29119-2 Test processes | กระบวนการทดสอบระดับองค์กรและโครงการ | ไม่ครอบคลุม | ○ |

ฉบับที่ใช้ยืนยันคือ 29119-4:2021 ซึ่งมี equivalence partitioning, boundary value analysis และ decision table testing ในสารบัญ
ส่วน state transition testing พบชื่อเทคนิคในสารบัญของฉบับปี 2015 และพบเกณฑ์ coverage ของมันในฉบับปี 2021

## 5. วงจรชีวิตซอฟต์แวร์ — ISO/IEC/IEEE 12207:2017

| กระบวนการ | สาระโดยย่อ | สิ่งที่ชุดนี้ทำ | ยืนยัน |
|---|---|---|---|
| Verification | สร้างถูกตามที่กำหนดไหม | ระดับ `BUILT` และ `TESTED` ของ `proof` | ○ |
| Validation | สิ่งที่สร้างตรงกับที่ผู้ใช้ต้องการจริงไหม | ระดับ `USED` ของ `proof` · Ask Gate · "เทสผ่านไม่เท่ากับธุรกิจถูก" ใน `principal-engineer` | ○ |
| Configuration management | คุมรุ่นของทุกสิ่งที่ประกอบเป็นระบบ | กฎแกนข้อ 9 · `SHIP` · การปักหมุด tag ตอนติดตั้ง | ○ |

## 6. ความมั่นคงปลอดภัย — ISO/IEC 27001:2022 ภาคผนวก A

| การควบคุม | สิ่งที่ชุดนี้ทำ | ยืนยัน |
|---|---|---|
| 8.25 Secure development life cycle | Impact Map ช่อง CONTRACT, RACE, ROLLBACK · router ที่พาเข้าหมวด `SEC` | ✔ |
| 8.28 Secure coding | หมวด `SEC` · กฎแกนข้อ 3 (ตรวจ input ที่ขอบ) · กฎ regex ของ `SEC` | ✔ |
| 8.31 Separation of development, test and production environments | หมวด `CFG` · `AI-02` · `AI-18` | ✔ |
| 8.32 Change management | กฎแกนข้อ 9 · หมวด `SHIP` · `data-migration` | ✔ |
| 8.33 Test information | `SEC-20` (ข้อมูลจริงใน dev) · `TEST-04` · หมวด `PDPA` | ✔ |

การควบคุมด้านองค์กร บุคคล และกายภาพในภาคผนวก A อยู่นอกขอบเขตของชุดนี้ทั้งหมด

## 7. หน้าจอและเอกสาร

| มาตรฐาน | ใช้ที่ไหน | ยืนยัน |
|---|---|---|
| ISO 9241-110:2020 หลักการของปฏิสัมพันธ์ระหว่างคนกับระบบ | ตารางสถานะและฟอร์มใน `ui-composition` สอดคล้องกับแนวคิด แต่ไม่ได้ไล่ตามรายหลักการ | ○ |
| WCAG 2.2 ระดับ AA (ของ W3C) | ขั้นที่ 7 ของ `ui-composition` | ○ |
| ISO 216 ขนาดกระดาษ A4 | ขั้นที่ 3 ของ `document-craft` | ○ |
| ISO 8601 รูปแบบวันที่ | ขั้นที่ 4 และ 7 ของ `document-craft` · หมวด `TIME` | ○ |
| ISO 32000 รูปแบบ PDF · ISO 19005 PDF/A · ISO 14289 PDF/UA | ตารางเลือกรูปแบบไฟล์ใน `document-craft` | ○ |

## 8. สิ่งที่ชุดนี้ไม่ครอบคลุม

ถ้าเป้าหมายคือการรับรองจริง ส่วนเหล่านี้ต้องทำแยก

- ระบบบริหารขององค์กร: นโยบายคุณภาพ วัตถุประสงค์ การตรวจติดตามภายใน การทบทวนโดยฝ่ายบริหาร
- ความสามารถและการอบรมของบุคลากร การควบคุมผู้ส่งมอบภายนอก
- การบริหารความเสี่ยงระดับองค์กร และความต่อเนื่องทางธุรกิจ
- โครงสร้างพื้นฐานและเครือข่าย (README ระบุไว้แล้วว่าหมวด `INFRA` และ `NET` ยังไม่มี)
- ระบบที่ความผิดพลาดกระทบความปลอดภัยของคน

## แหล่งที่ใช้ยืนยัน

- ISO/IEC 25010:2023 — <https://www.iso.org/standard/78176.html>
- ISO/IEC 5055:2021 — <https://www.iso.org/standard/80623.html>
- ISO/IEC/IEEE 29119-4:2021 สารบัญตัวอย่าง — <https://cdn.standards.iteh.ai/samples/79430/6c93dfe4a05b46a8895e04dfd74ddd24/ISO-IEC-IEEE-29119-4-2021.pdf>
- ISO 9001:2015 โครงสร้างข้อ จากคู่มือของ TÜV SÜD — <https://www.tuvsud.com/en-id/-/media/regions/id/pdf-files/whitepaper-report-e-books/iso-9001-quality-management-system-guidance-tuv-sud-indonesia.pdf>
- ISO/IEC 27001:2022 ภาคผนวก A ข้อ 8.25 และ 8.31 จากคู่มือของ ISMS.online — <https://www.isms.online/iso-27001/annex-a-2022/8-25-secure-development-life-cycle-2022/> · <https://www.isms.online/iso-27001/annex-a-2022/8-31-separation-of-development-test-production-environments-2022/>
- ISO 9241-110:2020 — <https://www.iso.org/standard/75258.html> (ยืนยันได้เฉพาะขอบเขตและสถานะของมาตรฐาน รายชื่อหลักการไม่ได้เปิดดู)

แหล่งของ 9001 และ 27001 เป็นคู่มือของบริษัทที่ปรึกษาและหน่วยรับรอง ไม่ใช่ตัวมาตรฐาน
