<p align="center">
  <a href="README.md"><img alt="English" src="https://img.shields.io/badge/English-555555?style=for-the-badge"></a>
  <a href="README.ja.md"><img alt="日本語" src="https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-555555?style=for-the-badge"></a>
  <a href="README.th.md"><img alt="ภาษาไทย" src="https://img.shields.io/badge/%E0%B8%A0%E0%B8%B2%E0%B8%A9%E0%B8%B2%E0%B9%84%E0%B8%97%E0%B8%A2-1F6F5C?style=for-the-badge"></a>
</p>

# Universal UX/UI Design

**Skill สำหรับ agent ที่ช่วยออกแบบ, redesign และตรวจงาน UI/UX และ frontend ให้ออกมาดูตั้งใจ มีเอกลักษณ์ และเหมือนนักออกแบบทำ ไม่ใช่หน้าตาแบบ AI ทั่วไป**

ใช้ได้กับ Claude (แอปและ Claude Code), OpenAI Codex, Google Antigravity (`agy`), Gemini CLI, Cursor และ agent อื่นที่อ่าน `SKILL.md` หรือ `AGENTS.md` ฟอนต์เริ่มต้นคือ **Kanit** (ภาษาไทย / หัวเรื่อง) และ **Montserrat** (ภาษาอังกฤษ / ตัวเลข / UI)

![tests](https://img.shields.io/badge/tests-315%20passing-1F6F5C) ![agents](https://img.shields.io/badge/agents-Claude%20%C2%B7%20Codex%20%C2%B7%20Antigravity%20%C2%B7%20Gemini%20%C2%B7%20Cursor-555555) ![license](https://img.shields.io/badge/license-MIT-1F6F5C)

---

## ทำอะไรได้บ้าง

- **ออกแบบใหม่**: วิเคราะห์โปรดักต์ → คิด 5 ทิศทางแล้วตัดแบบที่เดาได้ทิ้ง → วาง design system → ออกแบบคอมโพเนนต์และเลย์เอาต์
- **Redesign**: ดึงดีไซน์จากเว็บเดิม → ตรวจหาจุดที่ดูเป็น AI → ออกแบบใหม่ → เทียบคะแนนก่อน/หลัง
- **ใช้เว็บที่ชอบเป็นแรงบันดาลใจ**: ใส่ลิงก์ → ได้ moodboard → แปลงเป็นชุดสีของตัวเอง (ไม่ลอก)
- **เรียนรู้จากเว็บมืออาชีพ**: เรียนรู้มาแล้วจาก **144 เว็บ** (ผลอยู่ใน `references/learned/`) และขยายได้ถึง 1,000+ เว็บ แล้วสรุปเป็นค่ากลางจริง (สเกลตัวอักษร ระยะบรรทัด มุมโค้ง สี) แยกตามประเภท ใช้เป็นจุดเริ่มต้นของ design system
- **20 micro-interaction เด่น**: 3D tilt, ตัวเลขเด้งเปลี่ยน, สลับข้อความตามสถานะ, พลุกระดาษ, ปุ่มบวกแบบ gooey, สลับไอคอน, เครื่องหมายสำเร็จ, กลุ่มอวาตาร์, กองการ์ด, สั่นเมื่อผิด, ล้างช่องกรอกแบบสลาย, skeleton แล้วเผยเนื้อหา, เผยข้อความทีละคำ, ข้อความเรืองแสงตอนโหลด, shimmer แบบธรรมชาติ, ปุ่มขยายเป็นเมนู, toast, ปุ่มถูกใจ, ลิงก์ดูเพิ่มเติม, checkbox มีทั้งแบบ CSS/JS และ React พร้อม demo และการทดสอบ
- **Micro-interaction ละเอียด**: ระบบ motion ครบชุด มี token, catalog 50 แบบพร้อมสเปกเวลาและ easing, ไลบรารี CSS/JS พร้อมใช้, preset และตัวอย่างสำหรับ React + Motion, ไอคอนเคลื่อนไหว, prompt สำหรับงาน motion และ linter ตรวจ animation
- **ตรวจงาน**: ให้คะแนน AI-look 0–100, ตรวจ contrast, ถ่ายจอ 4 ขนาด, ตรวจตัวอักษรไทยโดนตัด, สแกน WCAG

## ติดตั้ง

skill นี้ใช้รูปแบบมาตรฐาน Agent Skills (`SKILL.md`) จึงใช้ได้กับหลาย agent

**ติดตั้งให้ทุก agent ในเครื่องทีเดียว (แนะนำ)**
```bash
git clone https://github.com/Aishi-Lab/universal-ux-ui-design ~/.universal-ux-ui-design
~/.universal-ux-ui-design/install.sh
```
Windows: `powershell -ExecutionPolicy Bypass -File install.ps1`

สคริปต์จะตรวจว่าเครื่องมี agent ตัวไหนบ้าง แล้วลิงก์ skill ไปให้ทุกตัว ทุก agent ใช้สำเนาเดียวกัน อัปเดตครั้งเดียวด้วย `git -C ~/.universal-ux-ui-design pull`

เพิ่มเข้าโปรเจกต์ (สำหรับทีม หรือ agent ที่ไม่รองรับ skill):
```bash
~/.universal-ux-ui-design/install.sh --project ./my-app
```
จะใส่ skill ไว้ใน `.agents/skills/` และ `.claude/skills/` แล้วเพิ่มกฎใน `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.cursor/rules/`, `.github/copilot-instructions.md`, `.windsurf/rules/`

| Agent | ที่ติดตั้ง (global) | เรียกใช้ |
|---|---|---|
| Claude Code | `~/.claude/skills/` | อัตโนมัติ หรือ `/universal-ux-ui-design` |
| แอป Claude | อัปโหลด .zip ที่ Customize → Skills | อัตโนมัติ |
| OpenAI Codex (CLI / IDE / app) | `~/.codex/skills/`, `~/.agents/skills/` | อัตโนมัติ หรือ `$universal-ux-ui-design` |
| Google Antigravity / `agy` (App, IDE, CLI) | `~/.gemini/config/skills/` | อัตโนมัติ หรือ `/universal-ux-ui-design` |
| Gemini CLI | `~/.gemini/skills/` | อัตโนมัติ |
| Cursor | `~/.cursor/skills/` + `.cursor/rules/` | อัตโนมัติ |
| GitHub Copilot, Windsurf, Zed, Jules และ agent อื่นที่อ่าน `AGENTS.md` | ใช้ `--project` | อ่านจากไฟล์กฎ |

หรือใช้ `npx skills add Aishi-Lab/universal-ux-ui-design -g` (ต้องใส่ `-g` เพื่อติดตั้งแบบ global)

**สำหรับสคริปต์**
```bash
# จำเป็น: Python 3 (ใช้ standard library)
# ถ่ายจอ / moodboard / visual QA:
pip install playwright && playwright install chromium
# สแกน accessibility (ไม่บังคับ ถ้าไม่มีจะโหลดจาก CDN):
npm i -g axe-core
```

## วิธีใช้

สั่ง agent ได้เลย เช่น

- `ใช้ Universal UX/UI Design ออกแบบหน้า landing ร้านกาแฟ`
- `redesign เว็บนี้ให้ไม่ดูเป็น AI https://example.com`
- `เพิ่ม micro-interaction ให้ปุ่มและฟอร์มในหน้านี้`
- `ทำ toast กับ bottom sheet แบบลากปิดได้ด้วย Motion`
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
| `motion_lint.py` | ตรวจ animation ใน CSS/JSX/TSX/Vue/Svelte: `transition: all`, `scale(0)`, ease-in ตอนเข้า, นานเกิน 300ms, animate ค่า layout, ไม่มี reduced motion, hover ที่ไม่ได้กันไว้สำหรับจอสัมผัส, loop ไม่รู้จบ (คืนค่า exit 1 เมื่อพบ error เหมาะกับ CI) |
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

# Micro-interaction: เปิด assets/motion/demo.html ในเบราว์เซอร์เพื่อดูทุกแบบ
python3 motion_lint.py ../my-site/src

# 3) ตรวจงาน
python3 anti_slop_check.py ../my-site/
python3 visual_qa.py https://my-site.com -o qa
python3 compare_designs.py old-site/ new-site/ --md compare.md
```

## Micro-interaction เด่น 20 แบบ

เปิด `assets/motion/signature-demo.html` เพื่อลองเล่นได้ สเปก, ควรใช้ตอนไหน และตัวไหนใช้ใน UI ทั่วไปได้อย่างปลอดภัย อยู่ใน `references/micro-interactions.md` หัวข้อ §3b

| # | Interaction | # | Interaction |
|---|---|---|---|
| 1 | 3D tilt | 11 | ล้างช่องกรอกแบบสลาย |
| 2 | ตัวเลขเด้งเปลี่ยน | 12 | Skeleton แล้วเผยเนื้อหา |
| 3 | สลับข้อความตามสถานะ | 13 | เผยข้อความทีละคำ |
| 4 | พลุกระดาษ | 14 | ข้อความเรืองแสงตอนโหลด |
| 5 | ปุ่มบวกแบบ gooey | 15 | Shimmer แบบธรรมชาติ |
| 6 | สลับไอคอน | 16 | ปุ่มขยายเป็นเมนู |
| 7 | เครื่องหมายสำเร็จ | 17 | Toast เปิด/ปิด |
| 8 | กลุ่มอวาตาร์ | 18 | ปุ่มถูกใจ |
| 9 | กองการ์ด | 19 | ลิงก์ดูเพิ่มเติม |
| 10 | สั่นเมื่อผิด | 20 | Checkbox |

```html
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/motion/signature.css">
<script src="assets/motion/motion.js"></script>
<script src="assets/motion/signature.js"></script>
<script>
  MI.sig.number(document.querySelector('#total'), 12899);  // ตัวเลขเด้งเปลี่ยน
  MI.sig.swap(document.querySelector('#save-label'), 'บันทึกแล้ว'); // สลับข้อความ
  MI.sig.morph(document.querySelector('.mi-morph'));         // ปุ่มขยายเป็นเมนู
</script>
```

## เอกสารอ้างอิง (references/)

| ไฟล์ | เนื้อหา |
|---|---|
| `typography.md` | บทบาทของ Kanit + Montserrat, สเกลขนาด, ระยะบรรทัดภาษาไทย, CSS พร้อมใช้ |
| `palettes.md` | ชุดสี 12 แบบตามประเภทโปรดักต์, dark mode, สีที่ควรเลี่ยง |
| `styles.md` | 9 สไตล์ (Swiss, Editorial, Brutalist, Organic, Retro-tech, Luxury, Playful, Industrial, Thai cultural) พร้อมค่า token |
| `ui-components.md` | สเปกคอมโพเนนต์ (ปุ่ม ฟอร์ม เมนู การ์ด ตาราง modal ฯลฯ) และเลย์เอาต์ 9 ประเภทหน้า |
| `ux-checklist.md` | เช็กลิสต์ UX และ WCAG 2.2 AA |
| `micro-interactions.md` | ระบบ motion: ด่านคัดกรอง, token (easing, เวลา, spring), catalog 50 แบบพร้อมสเปก, accessibility, performance, เช็กลิสต์ |
| `animated-icons.md` | กฎและคำศัพท์การเคลื่อนไหวของไอคอน (แนวทาง Its Hover) |
| `motion-prompts.md` | template prompt สำหรับ micro-interaction และวิดีโอ motion graphics |
| `pro-sites.txt` | รายชื่อเว็บมืออาชีพสำหรับให้ skill เรียนรู้ แยก 13 หมวด (`URL | หมวด`) |
| `learned/` | ผลการเรียนรู้ (สร้างหลังรัน `learn_from_sites.py`) |

## Micro-interaction (assets/motion/)

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| `motion.css` | token (easing, เวลา, ระยะ) + คลาสพร้อมใช้: ปุ่มกด, ปุ่มโหลด, focus, ลิงก์, ช่องกรอก, checkbox, switch, radio, แท็บ, tooltip, dropdown, modal, sheet, toast, stagger, การ์ด, accordion, ถูกใจ, skeleton, spinner, progress, scroll reveal, View Transitions พร้อมโหมด reduced motion |
| `motion.js` | ตัวช่วยไม่ต้องติดตั้งอะไร: `MI.tabs`, `MI.toast`, `MI.reveal`, `MI.flip`, `MI.countUp`, `MI.copy`, `MI.shake`, `MI.busy`, `MI.navigate` |
| `react/presets.ts` | easing, เวลา, spring และ variants สำหรับ `motion/react` |
| `react/AnimatedIcon.tsx` | template ไอคอนเคลื่อนไหว (กระดิ่ง ลูกศร เครื่องหมายถูก) |
| `react/examples.tsx` | ปุ่ม, แท็บแบบ `layoutId`, dropdown, modal, bottom sheet ลากปิดได้, toast, รายการที่สลับลำดับได้ |
| `demo.html` | หน้าตัวอย่างที่กดลองได้ทุกแบบ |
| `signature.css` + `signature.js` | micro-interaction เด่น 20 แบบ (`MI.sig.*`) |
| `react/signature.tsx` | เวอร์ชัน React: `TiltCard`, `NumberPop`, `TextSwap`, `IconSwap`, `SuccessCheck`, `TextReveal`, `MorphMenu`, `LikeButton` |
| `signature-demo.html` | หน้ารวมทั้ง 20 แบบ มีเลขกำกับ กดลองได้ |

## การทดสอบ

ทุกคอมโพเนนต์ใน skill มีการทดสอบอัตโนมัติ รันทั้งหมดด้วย:

```bash
bash tests/run_all.sh
```

| ชุดทดสอบ | จำนวน | ครอบคลุม |
|---|---|---|
| `tests/test_scripts.sh` | 40 | สคริปต์ Python ทุกตัว (ใช้ไฟล์ตัวอย่าง), `install.sh` (global, project, `--copy`, ถอนการติดตั้ง ใน home จำลอง), ไฟล์ integrations, frontmatter ของ `SKILL.md`, ไฟล์ทุกตัวที่เอกสารอ้างถึง |
| `tests/test_motion_components.py` | 91 | micro-interaction แบบ CSS/JS ทุกตัว กดทดสอบจริงใน Chromium (สถานะ, ค่า style, จังหวะเวลา) รัน 2 รอบ: ปกติ และ reduced motion พร้อมเช็กล้นจอบนมือถือ |
| `tests/test_signature_components.py` | 112 | micro-interaction เด่นทั้ง 20 แบบ กดทดสอบใน Chromium ทั้งแบบปกติและ reduced motion (การเคลื่อนไหวหยุด แต่สถานะยังเปลี่ยน) และเช็กบนจอสัมผัส |
| `tests/test_react_components.py` | 72 | ตรวจ TypeScript แบบ strict, bundle ด้วย esbuild แล้วเรนเดอร์และกดทดสอบคอมโพเนนต์ React + Motion ทุกตัว (รวมตัวเด่น) ใน Chromium ทั้งแบบปกติและ reduced motion |

ชุดทดสอบ React จะติดตั้ง dependency สำหรับทดสอบลงใน `tests/react/` เองในการรันครั้งแรก (ต้องใช้ Node 18 ขึ้นไป)

## โครงสร้าง

```
universal-ux-ui-design/
├── SKILL.md            # ขั้นตอนทำงานที่ agent ทำตาม
├── assets/motion/      # ไลบรารี micro-interaction (CSS, JS, React)
├── integrations/       # ไฟล์กฎสำหรับ AGENTS.md, GEMINI.md, Cursor, Windsurf, Copilot
├── LICENSE · THIRD_PARTY_NOTICES.md
├── install.sh / install.ps1  # ติดตั้งให้ทุก agent
├── references/         # คู่มืออ้างอิงการออกแบบ
├── scripts/            # เครื่องมือ Python 11 ตัว
└── tests/              # การทดสอบอัตโนมัติทุกคอมโพเนนต์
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

## ลิขสิทธิ์

[MIT](LICENSE) © 2026 Maythasit (Aishi-Lab) ใช้ แก้ไข และแจกจ่ายต่อได้ รวมถึงใช้เชิงพาณิชย์ โดยต้องคงข้อความลิขสิทธิ์และข้อความสัญญาอนุญาตไว้

แหล่งที่ใช้เป็นแนวคิดพร้อมสัญญาอนุญาตของต้นฉบับ, สัญญาอนุญาตของฟอนต์ และของ dependency อยู่ใน [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) ส่วน `references/learned/` เก็บเฉพาะค่าที่วัดได้ (ขนาด สี breakpoint) ไม่มีเนื้อหาของเว็บใดๆ

## เครดิต

ไม่ได้คัดลอกโค้ดหรือข้อความจากที่ไหนมาตรงๆ แต่เรียนรู้แนวคิดแล้วเขียนขึ้นใหม่จากแหล่งเหล่านี้:
- [anthropics/skills — frontend-design](https://github.com/anthropics/skills)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (MIT)
- [vercel-labs/agent-skills — web-design-guidelines](https://github.com/vercel-labs/agent-skills)
- [emilkowalski/skill](https://github.com/emilkowalski/skill) — หลักการ animation (MIT)
- [lottiefiles/motion-design-skill](https://github.com/lottiefiles/motion-design-skill) (MIT)
- [ibelick/ui-skills](https://github.com/ibelick/ui-skills) (MIT)
- [Its Hover](https://itshover.com) — แนวทางไอคอนเคลื่อนไหว (Apache-2.0)
- [Prompt Motion](https://www.prompt-motion.com) — โครงสร้าง brief สำหรับวิดีโอ motion (prompt เป็นของผู้สร้างแต่ละคน)
