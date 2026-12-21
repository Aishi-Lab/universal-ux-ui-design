---
name: universal-ux-ui-design
description: Design, redesign or audit any UI/UX and frontend (web, app, landing page, dashboard) so it looks intentional and human-made, not generic AI, with a detailed micro-interaction and animation system. Use for new designs, redesigns, design reviews, frontend components and motion.
license: MIT (see LICENSE)
---

# Universal UX/UI Design

One workflow for designing new interfaces, redesigning existing ones, and auditing them. Goal: work that a good human designer would sign, with a clear point of view, solid UX, and none of the tells of AI-generated UI.

## Files in this skill

- `references/typography.md` — the house fonts (Kanit + Montserrat), how to pair and size them, ready-made CSS.
- `references/palettes.md` — palettes by product type and aesthetic direction, with contrast-safe text colors.
- `references/styles.md` — aesthetic directions with concrete token values.
- `references/ux-checklist.md` — full UX, accessibility and state checklist for reviews.
- `references/ui-components.md` — how to design each component (buttons, forms, nav, cards, tables, modals, states) and page layouts (landing, pricing, dashboard, app, auth, product, article, portfolio), plus grid defaults.
- `scripts/extract_design.py` — give it a URL (or saved HTML file) and it pulls the site's design system: colors, fonts, sizes, radii, shadows, spacing, breakpoints, CSS variables, page structure; writes DESIGN.md. Optional full-page screenshots with Playwright.
- `scripts/anti_slop_check.py` — automatic scan of HTML/CSS/JSX for AI-look patterns and contrast problems; gives an AI-look score.

- `scripts/make_tokens.py` — generate tokens.css, tailwind.config.js, WordPress theme.json and tokens.json from a product type + style (or your own colors, or a remix).
- `scripts/contrast_matrix.py` — WCAG check of every text/background pair in a palette, with suggested fixes; optional HTML matrix.
- `scripts/compare_designs.py` — before/after AI-look report for a redesign.
- `scripts/moodboard.py` — several reference URLs → moodboard/index.html with palettes, fonts, sizes and desktop/mobile screenshots side by side.
- `scripts/remix_design.py` — turn extracted references into your own palette (new accent hue, re-tinted neutrals, Kanit + Montserrat) → feed to make_tokens.py.
- `scripts/visual_qa.py` — screenshots at 360/768/1280/1920 and checks overflow, clipped (incl. Thai) text, tight Thai line-height, small tap targets, tiny text, missing alt/labels, plus an axe-core WCAG scan.
- `scripts/learn_from_sites.py` — learns patterns from many professional sites (seed list in `references/pro-sites.txt`, extend to 1,000+) and writes `references/learned/learned-patterns.md`: real medians for type scale, line height, radius, spacing, accent hues, dark share, and how rare AI tells are, per category.
- `references/micro-interactions.md` — the motion system: frequency gate, purpose, tool choice, easing/duration/spring tokens, a catalog of 50 micro-interactions with exact specs, accessibility, performance, review checklist, motion-spec template.
- `references/animated-icons.md` — animated icon rules and motion vocabulary (Its Hover pattern).
- `references/motion-prompts.md` — prompt templates for one micro-interaction (for any coding agent) and for short motion-graphics videos (Remotion / HyperFrames / HTML).
- `assets/motion/motion.css` + `motion.js` — drop-in, framework-free micro-interaction library (tokens, buttons, inputs, checkbox/switch/radio, tabs, popover/tooltip/dialog/sheet via @starting-style, toasts, stagger, FLIP, accordion, skeleton, progress, scroll reveal, View Transitions). `assets/motion/demo.html` shows every one.
- `assets/motion/signature.css` + `signature.js` — 20 signature interactions (3D tilt, number pop-in, text swap, confetti, gooey plus, icon swap, success check, avatar group, card stack, error shake, input dissolve, skeleton reveal, text reveal, shimmer text, organic shimmer, dropdown morph, toast, like burst, learn-more arrow, checkbox); catalog in `references/micro-interactions.md` §3b, demo in `assets/motion/signature-demo.html`.
- `assets/motion/react/` — Motion (`motion/react`) presets, animated icon template, recipes (button, tabs with layoutId, dropdown, modal, bottom sheet with drag, toast stack, animated list) and `signature.tsx` (TiltCard, NumberPop, TextSwap, IconSwap, SuccessCheck, TextReveal, MorphMenu, LikeButton).
- `scripts/motion_lint.py` — lints CSS/JSX/TSX/Vue/Svelte for motion mistakes (transition: all, scale(0), ease-in entrances, long durations, layout-property animation, missing reduced motion, ungated hover, endless loops); exit code 1 on errors for CI.
- `tests/run_all.sh` — the skill's own test suite (scripts, installer, every CSS/JS and React component in Chromium). Run it after changing anything in this folder.
- `scripts/design_data.py` — shared palettes, styles and color math used by the scripts.

Scripts need Python 3; screenshots, moodboard shots and visual_qa need `pip install playwright && playwright install chromium`; axe uses `npm i -g axe-core` or loads from CDN.

Read the reference files when you reach the step that needs them, not all at once.

## Works in any agent

This folder follows the open Agent Skills format, so the same files work in Claude (app and Claude Code), OpenAI Codex, Google Antigravity (`agy`) and Gemini CLI, Cursor, and other agents that read `SKILL.md`. Paths in this file are relative to the skill folder. When an agent can't run scripts, follow the references by hand. `install.sh` / `install.ps1` install it for every agent found on the machine; `integrations/` holds rule files for tools without skill support.

## House fonts (default)

Unless the person asks otherwise, use:
- **Kanit** for Thai text and for display/headlines (Thai or mixed).
- **Montserrat** for Latin text, UI labels, numbers and English headlines.

Load both from Google Fonts or self-host. Put them in one font stack so mixed Thai/English lines render correctly. See `references/typography.md` for weights, scale, line-height and the CSS. Do not swap in Inter, Roboto, Poppins or Arial as a default.

## 0. Pick the mode

If the person gives a link to a site they like (or want redesigned), start with:
`python3 scripts/extract_design.py <url> -o DESIGN.md --json ref.json --screenshot shot.png`
With several reference links, use `python3 scripts/moodboard.py <url1> <url2> ... -o moodboard` instead and show the person moodboard/index.html.
To base the palette on references without copying them: `python3 scripts/remix_design.py ref.json -o remix.json`, then `make_tokens.py --from-json remix.json`.
(drop `--screenshot` if Playwright isn't installed). Read DESIGN.md and the screenshots, note what makes the reference work, then continue below. Learn from references; never copy logos, brand names, images or text. If fetching fails (blocked site or no network), ask the person to save the page as HTML or send a screenshot.


- **New design**: steps 1 to 6, then 8.
- **Redesign**: run the Audit (step 7) on the existing design first, including the script. List what to keep (brand assets, content, working flows), then steps 1 to 6, then 8.
- **Audit only**: step 7, report findings ranked by impact.

## 1. Understand before drawing

Write down briefly:
- **Product and audience**: who uses it, in what context, what they want to get done.
- **Product type**: SaaS, e-commerce, portfolio, editorial, dashboard, booking, community, restaurant, education, internal tool, etc. It sets defaults for structure and density (see `references/palettes.md`).
- **Constraints**: stack, brand assets, languages, accessibility, performance.
- **The memorability question**: what one thing should a user remember?

If missing details would change the result a lot, ask up to 3 short questions. Otherwise state assumptions and go.

## 2. Generate directions, then escape the obvious

Sketch 5 directions in one line each, ordered from most expected to most unexpected. The first one or two are the "AI default zone": don't choose them unless plain and safe truly fits (then make it plain on purpose, with excellent craft).

Pick from or combine the families in `references/styles.md`. Write a 2 to 3 sentence design statement: mood, references, why it fits this audience.

## 3. Build the design system first

Evidence from 144 professional sites (`references/learned/learned-patterns.md`): body text 16 px, Latin body line-height about 1.5, corner radius mostly 4–8 px, body text contrast very high (median about 17:1), blue is the most common accent and purple is uncommon, CSS grid is standard, breakpoints 640/768/1024/1280. Treat a choice far outside these as deliberate and justify it.

If `references/learned/learned-patterns.md` exists, read it first and start from the medians for this product category (scale ratio, line height, radius, spacing), then push toward the chosen direction. If it doesn't exist and the person wants evidence-based choices, offer to run `python3 scripts/learn_from_sites.py references/pro-sites.txt -o references/learned -j 8` (needs internet; about 1–3 s per site).


Define tokens before any screen, as CSS variables or theme tokens:
- **Type**: Kanit + Montserrat per `references/typography.md`. Modular scale, max 3 to 4 sizes per screen, tabular numbers for data.
- **Color**: tinted neutral ramp (never pure #000 on #fff), one accent used sparingly, semantic colors. WCAG AA: 4.5:1 body text, 3:1 large text and UI parts.
- **Space**: 4 or 8 px base scale. Group with space before borders or cards.
- **Shape**: one radius scale and one shadow scale matching the direction; shadows tinted, not pure black.
- **Motion**: 150 to 250 ms UI feedback, ease-out entering, ease-in leaving, respect prefers-reduced-motion.

Generate them with `python3 scripts/make_tokens.py --product <type> --style <style> -o tokens` (`--list` shows options), then check with `python3 scripts/contrast_matrix.py --tokens tokens/tokens.json` and fix any text pair below AA.

## 4. Structure, components and UX rules

Use `references/ui-components.md` for component specs and the layout pattern of the page type.


- One primary action per screen, visually dominant.
- Hierarchy readable in under 3 seconds.
- Layout follows content: no marketing hero in dashboards, no automatic three-card feature row.
- Design every state: empty, loading (skeletons matching final layout), error (what happened and what to do), success, partial data, long and short text.
- Forms: labels above fields, validate after blur, clear error text, correct input types and autocomplete.
- Touch targets ≥ 44×44 px, visible focus, keyboard navigation, semantic HTML.
- Mobile first; check 360, 768, 1280, 1920 px.
- Performance: font-display: swap, only load the font weights used, responsive images, animate transform/opacity only.

Full list: `references/ux-checklist.md`.

## 4b. Micro-interactions and motion

Read `references/micro-interactions.md` before adding any motion. In order:
1. **Gate:** how often is it seen? High-frequency or keyboard actions get no animation.
2. **Purpose:** name it (feedback, orientation, state, continuity, explanation, delight). No purpose → no motion.
3. **Tool:** cheapest that works: CSS transition → `@starting-style` → keyframes → View Transitions → WAAPI → Motion → GSAP/Lottie (marketing only).
4. **Spec from tokens:** use `assets/motion/motion.css` variables (or `react/presets.ts`): ease-out for entrances, ≤300 ms UI, exits ~70% of entrances, start scale ≥ .95, transform/opacity only, popovers from their trigger, stagger 40 ms capped at 300 ms.
5. **Ship with it:** reduced-motion variant (opacity only), hover gated to fine pointers, interruptible (transitions/springs), keyboard parity.
6. **Every interactive element needs its states designed:** hover, press, focus-visible, disabled, loading, success, error. Use the catalog's spec for each.
7. **Signature moments:** when a screen deserves one memorable interaction, pick from the 20 in `references/micro-interactions.md` §3b (one per screen; confetti and gooey reveal only for rare moments).
8. **Icons:** animate only inside controls, once, mimicking the action (`references/animated-icons.md`).
9. **Check:** `python3 scripts/motion_lint.py <files>` must report 0 errors; trigger each interaction rapidly and with reduced motion on.

For a motion video or marketing animation, write the brief with `references/motion-prompts.md` §2.

## 5. Anti-AI-look rules (must pass)

Avoid unless there is a specific stated reason:
- Purple-to-blue / purple-to-pink gradients as identity
- Inter, Roboto, Arial, Poppins as unconsidered defaults
- Glassmorphism everywhere, blurry blobs, glowing orbs
- Every container a rounded card with the same big radius and soft shadow
- Three equal centered feature cards with icons on top
- Emoji as icons; mixed icon sets
- Gradient text on headlines
- Hype copy: Unlock, Seamless, Elevate, Revolutionize, Supercharge, Effortlessly, Empower, Next-level, Game-changer
- Placeholder names (John Doe, Acme, Lorem ipsum) in final output
- Fake stats or testimonials presented as real
- Bounce/elastic easing everywhere, animations on every scroll
- Pure black shadows, pure #000 on #fff
- Em dashes scattered through UI copy

Add at least two signature details from the chosen direction: a distinctive grid break, a meaningful texture or pattern, a custom illustration style, a precise micro-interaction, Kanit set very large and tight as a graphic element, real content-driven imagery.

## 6. Copy that sounds human

- Specific beats clever: concrete nouns, real numbers the person supplied.
- Buttons name the action ("จองโต๊ะ", "Book a table"), not "Submit" everywhere.
- Short sentences, active voice, no hype words.
- Thai copy: use the thai-natural-writing skill if available; avoid translated-English phrasing.

## 7. Audit

1. If the design is code (HTML/CSS/JSX/TSX/Vue/Svelte), also run `python3 scripts/motion_lint.py <file-or-folder>` (motion review), then:
   `python3 scripts/anti_slop_check.py <file-or-folder>`
   It prints each finding with file and line, contrast failures, and an AI-look score 0 to 100 (lower is better: 0–29 distinctive, 30–59 some generic patterns, 60+ reads as AI-made). If the design is an image or description, score it by hand with the step 5 list.
2. If the page can be opened (URL or HTML file), run `python3 scripts/visual_qa.py <url-or-file> -o qa` and look at the screenshots and report.
3. Review with `references/ux-checklist.md`: hierarchy, consistency with tokens, accessibility, states, responsiveness, copy, performance.
4. Report issues ranked by user impact: what is wrong, why it matters, the concrete fix.

## 8. Deliver

- Show the design statement and tokens briefly, then the design.
- For redesigns, list what changed and why (before → after), plus `python3 scripts/compare_designs.py <old> <new> --md compare.md` for the before/after AI-look report.
- Code: tokens in one place, semantic markup, renders without console errors. Re-run the script; it should score under 30.
- Offer 1 to 2 bolder alternatives only if the person seems unsure.
