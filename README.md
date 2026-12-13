# Universal UX/UI Design

Skill สำหรับ Claude ใช้ออกแบบและ redesign UI/UX ให้ดูตั้งใจและเหมือนคนออกแบบ ไม่ใช่หน้าตาแบบ AI ทั่วไป ใช้ฟอนต์ **Kanit** (ไทย) และ **Montserrat** (อังกฤษ) เป็นค่าเริ่มต้น

A Claude skill for designing, redesigning and auditing UI/UX so it looks intentional and human-made. House fonts: Kanit + Montserrat.

## มีอะไรบ้าง / Contents

| File | What it does |
|---|---|
| `SKILL.md` | Workflow: understand → 5 directions → design system → components/UX → anti-AI-look rules → copy → audit → deliver |
| `references/typography.md` | Kanit + Montserrat roles, scale, Thai line-height, ready CSS |
| `references/palettes.md` | 12 palettes by product type, dark mode, colors to avoid |
| `references/styles.md` | 9 aesthetic directions with tokens |
| `references/ui-components.md` | Component specs and page layouts |
| `references/ux-checklist.md` | WCAG 2.2 / UX review checklist |
| `scripts/anti_slop_check.py` | Scans HTML/CSS/JSX for AI-look patterns + contrast, scores 0–100 |
| `scripts/make_tokens.py` | Product type + style → tokens.css, tailwind.config.js, WordPress theme.json |
| `scripts/contrast_matrix.py` | WCAG contrast for every color pair + suggested fixes, HTML matrix |
| `scripts/compare_designs.py` | Before/after AI-look report |
| `scripts/moodboard.py` | Several URLs → moodboard page with palettes, fonts, screenshots |
| `scripts/remix_design.py` | Reference → your own palette (new hue, Kanit + Montserrat) |
| `scripts/visual_qa.py` | Screenshots at 4 widths, overflow / clipped Thai text / tap targets + axe-core WCAG scan |
| `scripts/extract_design.py` | Give it a URL → pulls colors, fonts, spacing, radii, CSS variables, structure into DESIGN.md (optional Playwright screenshots) |

## ติดตั้ง / Install

**Claude Code**
```bash
npx skills add Aishi-Lab/universal-ux-ui-design
# or
git clone https://github.com/Aishi-Lab/universal-ux-ui-design ~/.claude/skills/universal-ux-ui-design
```

**Claude app**: zip this folder and upload it in Customize → Skills.

## ใช้งาน / Usage

```
ใช้ Universal UX/UI Design redesign หน้านี้ให้หน่อย
python3 scripts/extract_design.py https://example.com -o DESIGN.md --screenshot shot.png
python3 scripts/anti_slop_check.py ./src
python3 scripts/moodboard.py https://a.com https://b.com -o moodboard
python3 scripts/remix_design.py moodboard/01.json -o remix.json
python3 scripts/make_tokens.py --from-json remix.json -o tokens
python3 scripts/visual_qa.py https://my-site.com -o qa
python3 scripts/compare_designs.py old/ new/ --md compare.md
```

Scripts need Python 3 (standard library). Screenshots, moodboard and visual QA need `pip install playwright && playwright install chromium`; axe-core: `npm i -g axe-core` (or loaded from CDN).
