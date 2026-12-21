<p align="center">
  <a href="README.md"><img alt="English" src="https://img.shields.io/badge/English-1F6F5C?style=for-the-badge"></a>
  <a href="README.ja.md"><img alt="日本語" src="https://img.shields.io/badge/%E6%97%A5%E6%9C%AC%E8%AA%9E-555555?style=for-the-badge"></a>
  <a href="README.th.md"><img alt="ภาษาไทย" src="https://img.shields.io/badge/%E0%B8%A0%E0%B8%B2%E0%B8%A9%E0%B8%B2%E0%B9%84%E0%B8%97%E0%B8%A2-555555?style=for-the-badge"></a>
</p>

# Universal UX/UI Design

**An agent skill for designing, redesigning and auditing UI/UX and frontend so it looks intentional and human-made, not like generic AI output.**

It works in Claude (app and Claude Code), OpenAI Codex, Google Antigravity (`agy`), Gemini CLI, Cursor, and any agent that reads `SKILL.md` or `AGENTS.md`. Default fonts are **Kanit** (Thai, headings) and **Montserrat** (Latin, UI, numbers).

![tests](https://img.shields.io/badge/tests-315%20passing-1F6F5C) ![agents](https://img.shields.io/badge/agents-Claude%20%C2%B7%20Codex%20%C2%B7%20Antigravity%20%C2%B7%20Gemini%20%C2%B7%20Cursor-555555) ![license](https://img.shields.io/badge/license-MIT-1F6F5C)

---

## What it does

- **New designs**: understand the product → sketch 5 directions and drop the predictable ones → build a design system → design components and layouts.
- **Redesigns**: extract the current site's design → score how "AI-looking" it is → redesign → compare before/after scores.
- **Learn from sites you like**: paste links → get a moodboard → turn it into your own palette (no copying).
- **Learn from professional sites**: patterns already learned from **144 professional websites** (`references/learned/`), extendable to 1,000+. Real medians for type scale, line height, radius and colour by category.
- **20 signature interactions**: 3D tilt · number pop-in · text state swaps · confetti burst · gooey plus reveal · icon swap · success check · avatar group hover · card stack hover · error state shake · input clear with dissolve · skeleton loader and reveal · text reveal · shimmer text · organic shimmer · dropdown menu morph · toast open/close · like button · learn more hover · checkbox check. CSS/JS and React versions, each with a demo and tests.
- **Detailed micro-interactions**: a full motion system with tokens, a catalog of 50 interactions with exact timing and easing, a ready CSS/JS library, React + Motion presets and recipes, animated icons, motion prompts, and a motion linter.
- **Audits**: AI-look score 0–100, WCAG contrast, screenshots at 4 widths, clipped Thai text detection, axe-core accessibility scan.

## Install

The skill uses the open Agent Skills format (`SKILL.md`), so one folder serves every agent.

**Install for every agent on your machine (recommended)**
```bash
git clone https://github.com/Aishi-Lab/universal-ux-ui-design ~/.universal-ux-ui-design
~/.universal-ux-ui-design/install.sh
```
Windows: `powershell -ExecutionPolicy Bypass -File install.ps1`

The installer detects which agents you have and links the skill into each one. All agents share one copy, so `git -C ~/.universal-ux-ui-design pull` updates them all.

**Add to a project** (for a team, or for agents without skill support):
```bash
~/.universal-ux-ui-design/install.sh --project ./my-app
```
This puts the skill in `.agents/skills/` and `.claude/skills/` and adds rules to `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.cursor/rules/`, `.github/copilot-instructions.md` and `.windsurf/rules/`. Other options: `--copy` (copy instead of link), `--uninstall`.

| Agent | Global location | How to invoke |
|---|---|---|
| Claude Code | `~/.claude/skills/` | automatic, or `/universal-ux-ui-design` |
| Claude app | upload a .zip in Customize → Skills | automatic |
| OpenAI Codex (CLI / IDE / app) | `~/.codex/skills/`, `~/.agents/skills/` | automatic, or `$universal-ux-ui-design` |
| Google Antigravity / `agy` (App, IDE, CLI) | `~/.gemini/config/skills/` | automatic, or `/universal-ux-ui-design` |
| Gemini CLI | `~/.gemini/skills/` | automatic |
| Cursor | `~/.cursor/skills/` + `.cursor/rules/` | automatic |
| GitHub Copilot, Windsurf, Zed, Jules and other `AGENTS.md` readers | use `--project` | read from the rule files |

Or: `npx skills add Aishi-Lab/universal-ux-ui-design -g` (the `-g` makes it global; without it the skill lands in a temporary session folder).

**For the scripts**
```bash
# required: Python 3 (standard library only)
# screenshots / moodboard / visual QA:
pip install playwright && playwright install chromium
# accessibility scan (optional; loaded from a CDN otherwise):
npm i -g axe-core
```

## Using it

Just ask your agent, for example:

- `Use Universal UX/UI Design to design a landing page for a coffee shop`
- `Redesign this site so it doesn't look AI-made: https://example.com`
- `Add micro-interactions to the buttons and forms on this page`
- `Build a toast and a drag-to-dismiss bottom sheet with Motion`
- `Make a moodboard from these 3 sites, then a palette of our own`
- `Audit this page for UX and accessibility problems`

## Tools (`scripts/`)

| Script | What it does |
|---|---|
| `extract_design.py` | URL → colours, fonts, sizes, radii, shadows, spacing, breakpoints, CSS variables and page structure, written to DESIGN.md / JSON, with screenshots |
| `moodboard.py` | several URLs → a moodboard page comparing palettes, fonts and desktop/mobile screenshots |
| `remix_design.py` | turns a reference into your own palette: shifts the accent hue, avoids AI purple, re-tints neutrals, switches to Kanit/Montserrat |
| `make_tokens.py` | product type (12) + style (9) → `tokens.css`, `tailwind.config.js`, WordPress `theme.json`, `tokens.json` |
| `contrast_matrix.py` | WCAG contrast for every colour pair, with suggested fixes; HTML matrix |
| `anti_slop_check.py` | scans HTML/CSS/JSX for AI-look patterns (purple gradients, Inter, glassmorphism, emoji icons, hype copy in English and Thai, …), scores 0–100 |
| `compare_designs.py` | before/after report: fixed, still present, newly introduced |
| `visual_qa.py` | screenshots at 360/768/1280/1920; overflow, clipped Thai text, tight Thai line height, small tap targets, missing alt/labels, plus an axe-core scan |
| `learn_from_sites.py` | learns from many professional sites (179-site seed list in `references/pro-sites.txt`, extendable to 1,000+), skips AI-looking sites, resumes if interrupted |
| `motion_lint.py` | lints CSS/JSX/TSX/Vue/Svelte motion: `transition: all`, `scale(0)`, ease-in entrances, durations over 300 ms, layout-property animation, missing reduced motion, ungated hover, endless loops; exits 1 on errors for CI |
| `design_data.py` | shared palettes, styles and colour maths used by the other scripts |

### Chaining them

```bash
cd scripts

# 1) look at sites you like
python3 moodboard.py https://site-a.com https://site-b.com -o moodboard

# 2) make it your own, then generate tokens
python3 remix_design.py moodboard/01.json -o remix.json
python3 make_tokens.py --from-json remix.json -o tokens
python3 contrast_matrix.py --tokens tokens/tokens.json --html contrast.html

# or start from a product type + style
python3 make_tokens.py --list
python3 make_tokens.py --product saas --style swiss -o tokens

# learn from professional sites (needs internet, ~1–3 s per site)
python3 learn_from_sites.py ../references/pro-sites.txt -o ../references/learned -j 8

# micro-interactions: open assets/motion/demo.html to try every one
python3 motion_lint.py ../my-site/src

# 3) audit
python3 anti_slop_check.py ../my-site/
python3 visual_qa.py https://my-site.com -o qa
python3 compare_designs.py old-site/ new-site/ --md compare.md
```

## Micro-interactions (`assets/motion/`)

| File | Use |
|---|---|
| `motion.css` | tokens (easing, duration, distance) + ready classes: button press, loading button, focus, link underline, inputs, checkbox, switch, radio, tabs, tooltip, dropdown, modal, sheet, toast, stagger, card, accordion, like, skeleton, spinner, progress, scroll reveal, View Transitions; all with a reduced-motion mode |
| `motion.js` | zero-dependency helpers: `MI.tabs`, `MI.toast`, `MI.reveal`, `MI.flip`, `MI.countUp`, `MI.copy`, `MI.shake`, `MI.busy`, `MI.navigate` |
| `react/presets.ts` | easing, durations, springs and variants for `motion/react` |
| `react/AnimatedIcon.tsx` | animated icon template (bell, arrow, check) |
| `react/examples.tsx` | button, `layoutId` tabs, dropdown, modal, drag-to-dismiss bottom sheet, toast stack, reorderable list |
| `demo.html` | a clickable page showing every interaction |
| `signature.css` + `signature.js` | the 20 signature interactions (`MI.sig.*`) |
| `react/signature.tsx` | React versions: `TiltCard`, `NumberPop`, `TextSwap`, `IconSwap`, `SuccessCheck`, `TextReveal`, `MorphMenu`, `LikeButton` |
| `signature-demo.html` | all 20, numbered, to try in the browser |

The rules behind them are in `references/micro-interactions.md`: a frequency gate (high-frequency and keyboard actions get no animation), a named purpose, the cheapest tool, tokens, accessibility and a review checklist.

## 20 signature interactions

Open `assets/motion/signature-demo.html` to try them. Specs, when to use each, and which are safe for everyday product UI are in `references/micro-interactions.md` §3b.

| # | Interaction | # | Interaction |
|---|---|---|---|
| 1 | 3D tilt | 11 | Input clear with dissolve |
| 2 | Number pop-in | 12 | Skeleton loader and reveal |
| 3 | Text state swaps | 13 | Text reveal |
| 4 | Confetti burst | 14 | Shimmer text |
| 5 | Gooey plus reveal | 15 | Organic shimmer |
| 6 | Icon swap | 16 | Dropdown menu morph |
| 7 | Success check | 17 | Toast open/close |
| 8 | Avatar group hover | 18 | Like button |
| 9 | Card stack hover | 19 | Learn more hover |
| 10 | Error state shake | 20 | Checkbox check |

```html
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/motion/signature.css">
<script src="assets/motion/motion.js"></script>
<script src="assets/motion/signature.js"></script>
<script>
  MI.sig.number(document.querySelector('#total'), 12899);   // number pop-in
  MI.sig.swap(document.querySelector('#save-label'), 'Saved'); // text state swap
  MI.sig.morph(document.querySelector('.mi-morph'));          // dropdown morph
</script>
```

## References (`references/`)

| File | Contents |
|---|---|
| `typography.md` | Kanit + Montserrat roles, type scale, Thai line height, ready CSS |
| `palettes.md` | 12 palettes by product type, dark mode, colours to avoid |
| `styles.md` | 9 directions (Swiss, Editorial, Brutalist, Organic, Retro-tech, Luxury, Playful, Industrial, Thai cultural) with tokens |
| `ui-components.md` | component specs (buttons, forms, nav, cards, tables, modals, …) and 9 page layouts |
| `ux-checklist.md` | UX and WCAG 2.2 AA checklist |
| `micro-interactions.md` | the motion system: gate, tokens (easing, duration, springs), 50-item catalog with specs, accessibility, performance, checklist |
| `animated-icons.md` | rules and motion vocabulary for icons (Its Hover approach) |
| `motion-prompts.md` | prompt templates for one micro-interaction and for short motion-graphics videos |
| `pro-sites.txt` | professional sites to learn from, in 13 categories (`URL | category`) |
| `learned/` | learning results (written by `learn_from_sites.py`) |

## What 144 professional sites taught us

- Body text 16 px; Latin body line height around 1.5
- Corner radius mostly 4–8 px
- Very high body-text contrast (median about 17:1)
- Blue is the most common accent (44%); purple is uncommon
- Common breakpoints: 640 / 768 / 1024 / 1280 px

Full details by category: [`references/learned/learned-patterns.md`](references/learned/learned-patterns.md)

## Testing

Every component in the skill has an automated test. Run them all with:

```bash
bash tests/run_all.sh
```

| Suite | Checks | What it covers |
|---|---|---|
| `tests/test_scripts.sh` | 40 | every Python tool on fixtures, `install.sh` (global, project, `--copy`, uninstall in a sandbox home), integration files, `SKILL.md` frontmatter, every file the docs mention |
| `tests/test_motion_components.py` | 91 | each CSS/JS micro-interaction driven in Chromium (state, computed style, timing), run twice: normal and reduced motion, plus a mobile overflow check |
| `tests/test_signature_components.py` | 112 | all 20 signature interactions driven in Chromium, normal and reduced motion (movement off, state kept), plus touch checks |
| `tests/test_react_components.py` | 72 | strict TypeScript check, esbuild bundle, then every React + Motion component (including the signature ones) rendered and driven in Chromium, normal and reduced motion |

The React suite installs its own dev dependencies into `tests/react/` on first run (Node 18+).

## Layout

```
universal-ux-ui-design/
├── SKILL.md                  # the workflow agents follow
├── assets/motion/            # micro-interaction library (CSS, JS, React)
├── integrations/             # rule files for AGENTS.md, GEMINI.md, Cursor, Windsurf, Copilot
├── LICENSE · THIRD_PARTY_NOTICES.md
├── install.sh / install.ps1  # install for every agent
├── references/               # design references
├── scripts/                  # 11 Python tools
└── tests/                    # automated tests for every component
```

## Principles

- Learn from reference sites but **never copy** logos, brand names, images or text.
- Every text colour pair must pass WCAG AA (4.5:1).
- Thai must read well: line height 1.7–1.8, no letter-spacing, no justified text.
- Motion needs a purpose; frequent and keyboard actions stay instant.

## Notes

- Sites that block bots or render everything with JavaScript may extract incompletely. Use `--screenshot`, or save the page as HTML and pass the file.
- axe-core finds roughly a third of accessibility problems; still review by hand with `ux-checklist.md`.

## License

[MIT](LICENSE) © 2026 Maythasit (Aishi-Lab). You may use, change and share this skill, including commercially, as long as the copyright notice and licence text stay with it.

Sources that informed the skill, the licences of their originals, font licences and the dependency licences are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). `references/learned/` holds measurements only (sizes, colours, breakpoints), never site content.

## Credits

No code or text was copied directly; ideas were studied and rewritten from:
- [anthropics/skills — frontend-design](https://github.com/anthropics/skills)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (MIT)
- [vercel-labs/agent-skills — web-design-guidelines](https://github.com/vercel-labs/agent-skills)
- [emilkowalski/skill](https://github.com/emilkowalski/skill) — animation principles (MIT)
- [lottiefiles/motion-design-skill](https://github.com/lottiefiles/motion-design-skill) (MIT)
- [ibelick/ui-skills](https://github.com/ibelick/ui-skills) (MIT)
- [Its Hover](https://itshover.com) — animated icon approach (Apache-2.0)
- [Prompt Motion](https://www.prompt-motion.com) — motion video brief structure (prompts belong to their creators)
