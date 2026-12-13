# Universal UX/UI Design

**Skill สำหรับ Claude ที่ช่วยออกแบบ, redesign และตรวจงาน UI/UX ให้ออกมาดูตั้งใจ มีเอกลักษณ์ และเหมือนนักออกแบบทำ ไม่ใช่หน้าตาแบบ AI ทั่วไป**

ใช้ฟอนต์ **Kanit** (ภาษาไทย / หัวเรื่อง) และ **Montserrat** (ภาษาอังกฤษ / ตัวเลข / UI) เป็นค่าเริ่มต้น

> English summary: a Claude skill for designing, redesigning and auditing UI/UX so it looks intentional and human-made. It ships a 9-step workflow, design references, and 10 Python tools: learning patterns from 1,000+ professional sites, design extraction from a URL, moodboards, palette remixing, token generation (CSS / Tailwind / WordPress), WCAG contrast checks, an AI-look scanner, before/after reports, and visual QA with axe-core.

---

## ทำอะไรได้บ้าง

- **ออกแบบใหม่**: วิเคราะห์โปรดักต์ → คิด 5 ทิศทางแล้วตัดแบบที่เดาได้ทิ้ง → วาง design system → ออกแบบคอมโพเนนต์และเลย์เอาต์
- **Redesign**: ดึงดีไซน์จากเว็บเดิม → ตรวจหาจุดที่ดูเป็น AI → ออกแบบใหม่ → เทียบคะแนนก่อน/หลัง
- **ใช้เว็บที่ชอบเป็นแรงบันดาลใจ**: ใส่ลิงก์ → ได้ moodboard → แปลงเป็นชุดสีของตัวเอง (ไม่ลอก)
- **เรียนรู้จากเว็บมืออาชีพ**: เรียนรู้มาแล้วจาก **144 เว็บ** (ผลอยู่ใน `references/learned/`) และขยายได้ถึง 1,000+ เว็บ แล้วสรุปเป็นค่ากลางจริง (สเกลตัวอักษร ระยะบรรทัด มุมโค้ง สี) แยกตามประเภท ใช้เป็นจุดเริ่มต้นของ design system
- **ตรวจงาน**: ให้คะแนน AI-look 0–100, ตรวจ contrast, ถ่ายจอ 4 ขนาด, ตรวจตัวอักษรไทยโดนตัด, สแกน WCAG

## ติดตั้ง

**Claude Code**
```bash
npx skills add Aishi-Lab/universal-ux-ui-design -g
```
> ต้องใส่ `-g` เพื่อติดตั้งแบบ global (ลงใน `~/.claude/skills/`) ถ้าไม่ใส่ skill จะไปอยู่ในโฟลเดอร์ของโปรเจกต์หรือเซสชันปัจจุบัน และอาจหายไปเมื่อลบเซสชัน
หรือ
```bash
git clone https://github.com/Aishi-Lab/universal-ux-ui-design ~/.claude/skills/universal-ux-ui-design
```

**แอป Claude (เว็บ / เดสก์ท็อป)**: บีบอัดโฟลเดอร์นี้เป็น .zip แล้วอัปโหลดที่ **Customize → Skills**

**สำหรับสคริปต์**
```bash
# จำเป็น: Python 3 (ใช้ standard library)
# ถ่ายจอ / moodboard / visual QA:
pip install playwright && playwright install chromium
# สแกน accessibility (ไม่บังคับ ถ้าไม่มีจะโหลดจาก CDN):
npm i -g axe-core
```

## วิธีใช้กับ Claude

พิมพ์ได้เลย เช่น

- `ใช้ Universal UX/UI Design ออกแบบหน้า landing ร้านกาแฟ`
- `redesign เว็บนี้ให้ไม่ดูเป็น AI https://example.com`
- `ทำ moodboard จาก 3 เว็บนี้ แล้วทำชุดสีของเราเอง`
- `ตรวจหน้านี้หน่อยว่ามีปัญหา UX หรือ accessibility อะไรบ้าง`

## เครื่องมือ (scripts/)

| สคริปต์ | ทำอะไร |
|---|---|
| `extract_design.py` | ใส่ลิงก์ → ดึงสี ฟอนต์ ขนาด มุมโค้ง เงา ระยะห่าง breakpoint CSS variables และโครงหน้า ออกมาเป็น DESIGN.md / JSON พร้อมภาพหน้าจอ |
| `moodboard.py` | ใส่หลายลิงก์ → หน้า moodboard เทียบชุดสี ฟอนต์ และภาพหน้าจอเดสก์ท็อป/มือถือ |
| `remix_design.py` | แปลงดีไซน์ต้นแบบเป็นชุดสีของเราเอง: หมุนสีหลัก, เลี่ยงโทนม่วงแบบ AI, ปรับโทนสีกลาง, ใช้ Kanit/Montserrat |
| `make_tokens.py` | เลือกประเภทโปรดักต์ (12) + สไตล์ (9) → `tokens.css`, `tailwind.config.js`, `theme.json` (WordPress), `tokens.json` |
| `contrast_matrix.py` | ตรวจ contrast ทุกคู่สีตาม WCAG และเสนอสีที่แก้แล้วผ่าน ออกเป็นตาราง HTML ได้ |
| `anti_slop_check.py` | สแกน HTML/CSS/JSX หาลักษณะแบบ AI (ไล่สีม่วง, Inter, glassmorphism, อีโมจิ, คำโฆษณาเกินจริงทั้งไทยและอังกฤษ ฯลฯ) ให้คะแนน 0–100 |
| `compare_designs.py` | รายงานเทียบก่อน/หลัง redesign: แก้อะไรแล้ว อะไรยังเหลือ อะไรเพิ่มมาใหม่ |
| `visual_qa.py` | ถ่ายจอ 360/768/1280/1920 ตรวจเนื้อหาล้นจอ ตัวอักษรไทยโดนตัด ระยะบรรทัดไทยแน่นเกิน ปุ่มเล็กเกิน รูปไม่มี alt ช่องกรอกไม่มี label + สแกน axe-core |
| `learn_from_sites.py` | วิเคราะห์เว็บมืออาชีพจำนวนมาก (มีรายชื่อเริ่มต้น 179 เว็บใน `references/pro-sites.txt` เพิ่มเองได้ถึง 1,000+) แล้วสรุปเป็น `learned-patterns.md` คัดเว็บที่ดูเป็น AI ออก ทำต่อจากเดิมได้ถ้าหยุดกลางคัน |
| `design_data.py` | ข้อมูลชุดสี สไตล์ และฟังก์ชันคำนวณสีที่สคริปต์อื่นใช้ร่วมกัน |

### ตัวอย่างการใช้งานต่อกัน

```bash
cd scripts

# 1) ดูเว็บที่ชอบ
python3 moodboard.py https://site-a.com https://site-b.com -o moodboard

# 2) แปลงเป็นชุดสีของเรา แล้วสร้าง tokens
python3 remix_design.py moodboard/01.json -o remix.json
python3 make_tokens.py --from-json remix.json -o tokens
python3 contrast_matrix.py --tokens tokens/tokens.json --html contrast.html

# หรือเริ่มจากประเภทโปรดักต์ + สไตล์
python3 make_tokens.py --list
python3 make_tokens.py --product thai --style cultural -o tokens

# เรียนรู้จากเว็บมืออาชีพ (ต้องต่อเน็ต ประมาณ 1–3 วินาทีต่อเว็บ)
python3 learn_from_sites.py ../references/pro-sites.txt -o ../references/learned -j 8

# 3) ตรวจงาน
python3 anti_slop_check.py ../my-site/
python3 visual_qa.py https://my-site.com -o qa
python3 compare_designs.py old-site/ new-site/ --md compare.md
```

## เอกสารอ้างอิง (references/)

| ไฟล์ | เนื้อหา |
|---|---|
| `typography.md` | บทบาทของ Kanit + Montserrat, สเกลขนาด, ระยะบรรทัดภาษาไทย, CSS พร้อมใช้ |
| `palettes.md` | ชุดสี 12 แบบตามประเภทโปรดักต์, dark mode, สีที่ควรเลี่ยง |
| `styles.md` | 9 สไตล์ (Swiss, Editorial, Brutalist, Organic, Retro-tech, Luxury, Playful, Industrial, Thai cultural) พร้อมค่า token |
| `ui-components.md` | สเปกคอมโพเนนต์ (ปุ่ม ฟอร์ม เมนู การ์ด ตาราง modal ฯลฯ) และเลย์เอาต์ 9 ประเภทหน้า |
| `ux-checklist.md` | เช็กลิสต์ UX และ WCAG 2.2 AA |
| `pro-sites.txt` | รายชื่อเว็บมืออาชีพสำหรับให้ skill เรียนรู้ แยก 13 หมวด (`URL | หมวด`) |
| `learned/` | ผลการเรียนรู้ (สร้างหลังรัน `learn_from_sites.py`) |

## โครงสร้าง

```
universal-ux-ui-design/
├── SKILL.md            # ขั้นตอนทำงาน 9 ขั้นที่ Claude ทำตาม
├── references/         # คู่มืออ้างอิง 5 ไฟล์
└── scripts/            # เครื่องมือ Python 10 ตัว
```

## สิ่งที่เรียนรู้จาก 144 เว็บมืออาชีพ

- ตัวอักษรเนื้อหา 16 px, ระยะบรรทัดภาษาอังกฤษประมาณ 1.5
- มุมโค้งส่วนใหญ่ 4–8 px
- contrast ตัวอักษรเนื้อหาสูงมาก (ค่ากลางประมาณ 17:1)
- สีหลักที่นิยมที่สุดคือน้ำเงิน (44%) สีม่วงพบน้อย
- breakpoint ที่นิยม: 640 / 768 / 1024 / 1280 px

รายละเอียดทั้งหมดและแยกตามหมวดอยู่ใน [`references/learned/learned-patterns.md`](references/learned/learned-patterns.md)

## หลักการ

- เรียนรู้จากเว็บต้นแบบ แต่**ไม่ลอก**โลโก้ ชื่อแบรนด์ รูปภาพ หรือข้อความ
- ทุกคู่สีข้อความต้องผ่าน WCAG AA (4.5:1)
- ภาษาไทยต้องอ่านง่าย: ระยะบรรทัด 1.7–1.8, ห้ามบีบระยะตัวอักษร, ห้ามจัดชิดขอบสองด้าน

## หมายเหตุ

- เว็บที่บล็อกบอต หรือสร้างหน้าด้วย JavaScript ทั้งหมด อาจดึงข้อมูลได้ไม่ครบ ให้ใช้ `--screenshot` หรือเซฟหน้าเว็บเป็น HTML แล้วส่งไฟล์เข้าไปแทน
- axe-core ตรวจได้ประมาณหนึ่งในสามของปัญหา accessibility ทั้งหมด ยังควรตรวจด้วยตาตาม `ux-checklist.md`
