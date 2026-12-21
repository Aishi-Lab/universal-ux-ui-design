# Micro-interactions: the detailed system

Motion that feels designed is decided, not decorated. Work through the gate, then pick from the catalog. Ready code: `assets/motion/motion.css`, `assets/motion/motion.js`, `assets/motion/react/`. Lint: `python3 scripts/motion_lint.py <path>`.

Synthesised from and credited to: Emil Kowalski's animation skills (MIT), LottieFiles motion-design skill (MIT), Its Hover animated icons (Apache-2.0), Apple HIG and Material motion guidance. Wording and values here are this skill's own.

---

## 1. The gate (decide before writing any motion)

### 1a. How often will the user see it?
| Frequency | Rule |
|---|---|
| Hundreds of times a day, or keyboard-triggered (shortcuts, command palette, list arrow keys) | **No animation.** Instant state change. |
| Tens of times a day (hover, row focus, tab switch) | Barely noticeable: ≤150 ms, opacity/colour or ≤2 px movement |
| Occasional (menus, modals, drawers, toasts) | Standard motion from the catalog |
| Rare or first time (onboarding, success, empty → first item) | This is where personality and delight are allowed |

### 1b. Name the purpose in one word
**Feedback** (I heard you) · **Orientation** (where it came from / went) · **State** (it changed) · **Continuity** (avoid a jump) · **Explanation** (marketing/onboarding) · **Delight** (rare tier only).
No word fits → don't animate. Data people read or act on (tables, charts, prices, forms) must not move for style.

### 1c. Cheapest tool that works
1. CSS `transition` — hover, press, colour, class/attribute toggles
2. CSS `@starting-style` + `transition-behavior: allow-discrete` — enter/exit of popovers, dialogs, `display:none` elements without JS
3. CSS `@keyframes` — looping or predetermined (spinner, shimmer, check draw)
4. View Transitions API — page/route changes and shared-element morphs
5. WAAPI `element.animate()` — programmatic, still compositor-friendly, no library
6. Motion (`motion/react`) — springs, exit animations (`AnimatePresence`), layout/shared layout (`layout`, `layoutId`), gestures, drag
7. GSAP / Lottie / Rive — timelines, illustration, marketing scenes only

Don't install a library to fade something.

---

## 2. The physics (tokens)

All values live in `assets/motion/motion.css` as CSS variables; generated projects should import them rather than invent new ones.

### Easing
| Token | Value | Use |
|---|---|---|
| `--ease-out` | `cubic-bezier(.22, 1, .36, 1)` | Default. Anything entering, responding, settling |
| `--ease-in-out` | `cubic-bezier(.65, 0, .35, 1)` | Something moving from A to B while visible (tab indicator, reorder) |
| `--ease-in` | `cubic-bezier(.55, 0, 1, .45)` | **Exits only**, and only when the exit is ≤150 ms |
| `--ease-sheet` | `cubic-bezier(.32, .72, 0, 1)` | Drawers, bottom sheets (iOS-like) |
| `--ease-spring-soft` | `linear(0, .5 7%, .86 16%, 1.01 27%, 1.02 35%, 1 53%)` | CSS approximation of a light spring (no bounce visible) |
| `linear` | — | Progress bars, marquees, hold-to-confirm fill |

Never `ease-in` on an entrance: it delays the exact moment the user is looking.

### Duration
| Token | ms | Use |
|---|---|---|
| `--dur-instant` | 80 | Press-down, checkbox tick start |
| `--dur-fast` | 140 | Hover, focus ring, colour, tooltips out |
| `--dur-base` | 200 | Dropdowns, popovers, tooltips in, toggles, tab indicator |
| `--dur-slow` | 280 | Modals, toasts in, accordions |
| `--dur-sheet` | 380 | Drawers, bottom sheets, full-screen transitions |
| `--dur-story` | 500–1200 | Onboarding, success celebration, marketing only |

UI stays ≤300 ms. Exit = about 70% of enter. Bigger distance → slightly longer, never linear scaling.

### Springs (Motion)
| Preset | Config | Use |
|---|---|---|
| `snappy` | `{ type:"spring", duration:.3, bounce:0 }` | Default UI spring, layout changes |
| `smooth` | `{ type:"spring", duration:.45, bounce:.1 }` | Sheets, shared-element morphs |
| `bouncy` | `{ type:"spring", duration:.5, bounce:.25 }` | Playful/delight only, drag release |
| `gesture` | `{ type:"spring", stiffness:500, damping:40 }` | Drag follow, swipe, pull |

Springs carry velocity through interruptions, so prefer them for anything the user can grab or reverse.

### Distance & scale
- Enter offsets: 4–8 px for small UI, 12–16 px for panels, 100% of own size for sheets.
- Never start from `scale(0)`; start from `.95–.98` + `opacity:0`.
- Press: `scale(.97)` (buttons), `.98` (cards). Hover lift: `translateY(-1px…-2px)`, not more.
- Anchor `transform-origin` to the trigger for menus/popovers/tooltips; modals stay centred.

### Properties
Animate `transform`, `opacity`, `filter` (light), `clip-path`, `background-color/color/border-color`. Avoid `width/height/top/left/margin/padding/box-shadow size` — use `grid-template-rows: 0fr→1fr` for height, `transform` for position, a pseudo-element's opacity for shadow changes.

### Stagger & choreography
- Stagger 30–60 ms per item, cap the total at ~300 ms (after ~8 items, the rest appear together).
- Order: container first, then content, then the primary action last.
- Only one thing should be the focus of motion at a time.

---

## 3. Catalog

Each entry: **trigger → what moves → timing → notes**. Class names refer to `assets/motion/motion.css`.

### Buttons & links
| Interaction | Spec | Class |
|---|---|---|
| Press | `:active` → `scale(.97)`, 80 ms ease-out; release 140 ms | `.mi-press` |
| Hover (pointer only) | background/colour shift, 140 ms `ease`; optional 1 px lift | `.mi-hover-lift` |
| Focus | 2 px ring, offset 2 px, appears 140 ms; never removed, only restyled | `.mi-focus` |
| Link underline | underline grows from left (`scaleX 0→1`, origin left), out to right | `.mi-underline` |
| Loading button | label fades to 0, spinner fades in at same width; width locked (no jump) | `.mi-btn-loading` |
| Success morph | spinner → check draw (stroke-dashoffset 240 ms), then back after 1.2 s | `.mi-check-draw` |
| Disabled | no motion; reduced opacity + cursor; explain why via tooltip | — |

### Forms & inputs
| Interaction | Spec | Class |
|---|---|---|
| Focus | border colour + ring 140 ms; label colour change | `.mi-input` |
| Floating label | label `translateY(-100%) scale(.85)`, 160 ms ease-out | `.mi-float-label` |
| Error | 3-step horizontal shake ±4 px, 260 ms, **once**; message fades in under field | `.mi-shake` |
| Valid | small check fades/scales in at the end of field (`.9→1`) | `.mi-pop-in` |
| Character counter | number swaps with 4 px slide, colour turns warning at 90% | — |
| Password reveal | icon cross-fade 120 ms; never animate the text | — |
| Checkbox | box fill 120 ms + check path draw 160 ms ease-out | `.mi-checkbox` |
| Switch | thumb `translateX` 200 ms `--ease-out`, track colour 200 ms; press stretches thumb 2 px | `.mi-switch` |
| Radio | inner dot `scale(.5→1)` 160 ms | `.mi-radio` |
| Slider | thumb scales 1.15 on grab, value tooltip appears above | — |
| Copy to clipboard | icon cross-fades copy → check 120 ms, label "คัดลอกแล้ว / Copied" for 1.5 s | `MI.copy()` |

### Navigation
| Interaction | Spec | Class |
|---|---|---|
| Tab indicator | indicator moves with `transform` 200 ms `--ease-in-out` (or Motion `layoutId`) | `.mi-tabs` / `MI.tabs()` |
| Tab content | cross-fade 140 ms, no slide (prevents seasick switching) | — |
| Sticky header | shrinks/adds border after scroll > 8 px, 200 ms | `MI.stickyHeader()` |
| Mobile menu | sheet from edge, `--ease-sheet` 380 ms; items stagger 40 ms | `.mi-sheet` |
| Breadcrumb / back | none | — |
| Command palette | **no open animation** (keyboard, high frequency) | — |

### Overlays
| Interaction | Spec | Class |
|---|---|---|
| Tooltip | delay 400 ms first time, 0 ms when moving between tooltips; in 140 ms opacity + 4 px; out 100 ms | `.mi-tooltip` |
| Dropdown / popover | from trigger origin: `scale(.96)` + `translateY(-4px)` + opacity, 180 ms in / 120 ms out | `.mi-popover` |
| Modal | backdrop fade 200 ms; panel `scale(.96)` + opacity 240 ms; exit 160 ms | `.mi-dialog` |
| Drawer / sheet | `translateX/Y(100%)`, 380 ms `--ease-sheet`; drag to dismiss with spring | `.mi-sheet` |
| Toast | in: `translateY(100%)` + opacity 280 ms; stack offset; out the same way 180 ms; pause on hover; swipe to dismiss | `.mi-toast` |
| Context menu | appears instantly at cursor (high frequency), items no stagger | — |

### Lists, cards, content
| Interaction | Spec | Class |
|---|---|---|
| List enter | 6–8 px rise + fade, stagger 40 ms, cap 300 ms | `.mi-stagger` |
| Item add | height via grid rows 0fr→1fr 200 ms, then content fade | `.mi-collapse` |
| Item remove | fade + `scale(.98)` 140 ms, then collapse height 160 ms | `.mi-collapse` |
| Reorder | FLIP / Motion `layout`, 250 ms `snappy` | `MI.flip()` |
| Card hover | 1–2 px lift + shadow via pseudo-element opacity, 200 ms (pointer only) | `.mi-card` |
| Accordion | chevron rotates 180° 200 ms; body grid-rows 0fr→1fr 240 ms | `.mi-accordion` |
| Like / favourite | heart `scale(1→1.25→1)` 300 ms + colour; optional 6-dot burst (rare tier) | `.mi-like` |
| Number change | count up 400–800 ms ease-out (stats, not prices); tabular numbers | `MI.countUp()` |
| Image load | blur-up or fade 200 ms; reserve aspect ratio (no layout shift) | `.mi-img` |

### System states
| Interaction | Spec | Class |
|---|---|---|
| Skeleton | shimmer 1.4 s linear infinite, low contrast; same shapes as final layout | `.mi-skeleton` |
| Spinner | 0.8 s linear rotation; only after 300 ms of waiting | `.mi-spinner` |
| Progress | width via `scaleX`, linear for determinate, indeterminate bar 1.2 s | `.mi-progress` |
| Optimistic update | apply instantly; on failure revert with shake + toast | — |
| Success | check draw 240 ms + short scale pop on container (`1→1.02→1`) | `.mi-check-draw` |
| Empty state | illustration fades in 300 ms; no loop | — |
| Pull to refresh | follows finger with resistance (0.5×), spinner rotates by distance, spring back | — |

### Scroll & page
| Interaction | Spec | Class |
|---|---|---|
| Scroll reveal | once only, 12 px rise + fade 400 ms, threshold 15%; never on app screens | `.mi-reveal` + `MI.reveal()` |
| Scroll-linked | CSS `animation-timeline: view()` for progress bars / parallax ≤ 20 px | `.mi-scroll-progress` |
| Page transition | View Transitions API cross-fade 200 ms; shared element morph for hero image/title | `MI.navigate()` |
| Anchor jump | `scroll-behavior: smooth` only if no reduced motion | — |

### Animated icons (Its Hover pattern)
Icons move **on hover/focus of their control**, once, 300–600 ms, and return on leave. See `references/animated-icons.md` and `assets/motion/react/AnimatedIcon.tsx`.

## 3b. Signature interactions (the 20)

Twenty well-known "moment" interactions, built in `assets/motion/signature.css` + `signature.js` (`MI.sig.*`), React versions in `assets/motion/react/signature.tsx`, live in `assets/motion/signature-demo.html`. They belong to the **occasional** and **rare** tiers: use them where a moment deserves attention, never on controls used hundreds of times a day. Each keeps state changes under reduced motion and drops movement, blur and particles.

| # | Interaction | Use it for | Spec | Code |
|---|---|---|---|---|
| 1 | 3D tilt | Feature/product cards, credit cards, hero media | ±8° from pointer position, glare follows, 80 ms tracking / 400 ms settle; fine pointers only, off on touch | `.mi-tilt` · `MI.sig.tilt()` · `<TiltCard>` |
| 2 | Number pop-in | Counters, balances, stats that update | Only the changed digits roll up from 70% + blur 4 px → 0, 380 ms, 30 ms right-to-left; `aria-label` holds the value | `MI.sig.number()` · `<NumberPop>` |
| 3 | Text state swaps | Button labels (Save → Saving… → Saved), status chips | Old text up −80% + blur, 200 ms ease-in; new text up from 80%, 260 ms ease-out; width eases to the new text | `.mi-swap` · `MI.sig.swap()` · `<TextSwap>` |
| 4 | Confetti burst | First purchase, milestone, completed onboarding | 28 pieces, upward arc then gravity, 1.1–1.6 s, cleaned up after; rare tier only, none when reduced | `MI.sig.confetti()` |
| 5 | Gooey plus reveal | Floating "create" button with 2–4 actions | SVG goo filter, items rise 56 px apart, 420 ms with 40 ms stagger, + turns 45°; items focusable only when open | `.mi-goo` · `MI.sig.goo()` |
| 6 | Icon swap | Copy → check, play → pause, menu → close | Cross-fade + scale .5→1 + rotate −45°→0 + blur 2 px, 260 ms | `.mi-icon-swap` · `MI.sig.iconSwap()` · `<IconSwap>` |
| 7 | Success check | Payment done, form sent | Circle draws 380 ms → tick draws 240 ms → settle scale 1.06 | `.mi-success` · `MI.sig.success()` · `<SuccessCheck>` |
| 8 | Avatar group hover | Collaborators, "who's here" | Stack spreads 8 px per avatar, hovered one lifts 4 px, name tooltip 140 ms | `.mi-avatars` · `MI.sig.index()` |
| 9 | Card stack hover | Receipts, files, saved items, "3 more" | Cards fan out 18 px / −14 px / 4° each, 320 ms; also on keyboard focus | `.mi-stack` · `MI.sig.index()` |
| 10 | Error state shake | Invalid code, wrong password | ±4 px shake once 260 ms, red ring, message, `aria-invalid`; clears on next input | `MI.sig.error()` |
| 11 | Input clear with dissolve | Search fields, chat composer | Field empties at once; letters drift up 10 px + blur 4 px, 420 ms, 18 ms per letter | `MI.sig.clearDissolve()` |
| 12 | Skeleton loader and reveal | Feeds, cards, profile blocks | Skeleton fades 200 ms; content unblurs 6 px → 0 and rises 4 px, 360 ms, 50 ms stagger; `aria-busy` false | `.mi-load` · `MI.sig.loaded()` |
| 13 | Text reveal | Hero headlines, section intros (marketing) | Words rise 35% out of blur 8 px, 520 ms, 35 ms stagger (cap 24 words), once in view; full sentence kept for screen readers | `.mi-text-reveal` · `MI.sig.textReveal()` · `<TextReveal>` |
| 14 | Shimmer text | "Thinking…", "Analysing…" while work is in progress | Light sweep across the text, 1.6 s linear loop; static readable text when reduced; only while working | `.mi-shimmer-text` |
| 15 | Organic shimmer | Skeletons for image/media areas | Two soft radial lights drifting 3.2 s / 4.4 s alternate, instead of a mechanical stripe | `.mi-skeleton-organic` |
| 16 | Dropdown menu morph | Sort/filter menus, account menu | The button itself grows into the menu (clip-path 320 ms), items fade in 30 ms apart; Esc and outside click close, focus returns | `.mi-morph` · `MI.sig.morph()` · `<MorphMenu>` |
| 17 | Toast open/close | Saved, undo, sent | In from bottom 280 ms, out 180 ms, pause on hover, swipe to dismiss | `.mi-toast` · `MI.toast()` |
| 18 | Like button | Like, favourite, save | Heart pops 1.25 in 300 ms + 8-dot ring 420 ms + colour | `.mi-like` · `MI.sig.likeBurst()` · `<LikeButton>` |
| 19 | Learn more hover | "Learn more", "See details" links | Arrow shaft grows (scaleX 0→1) and head slides 4 px, 220 ms; also on keyboard focus | `.mi-learn` |
| 20 | Checkbox check | Terms, to-do items, settings | Fill 120 ms + tick draws 160 ms + press .92 | `.mi-checkbox` |

Choosing: one signature moment per screen is plenty. 2, 3, 6, 10, 12, 16, 17, 19, 20 are safe in product UI; 1, 8, 9, 13, 18 suit marketing or social surfaces; 4 and 5 are rare-tier and need a reason.

---

## 4. Accessibility & input rules (ship with the animation)

- `@media (prefers-reduced-motion: reduce)`: remove movement/scale/parallax; keep opacity and colour changes (they help comprehension). Never remove focus indication.
- Gate hover motion: `@media (hover: hover) and (pointer: fine)` — touch devices fire sticky hovers.
- Nothing flashes more than 3 times per second.
- Motion never carries meaning alone: pair with text/icon change.
- Autoplaying loops > 5 s need a pause control (WCAG 2.2.2).
- Keep focus where the user expects after an overlay closes (return to trigger).
- Respect `inert` / `aria-hidden` during exit animations so screen readers don't read leaving content.

## 5. Performance rules

- Only `transform`/`opacity` in hot paths; check in DevTools → Rendering → Paint flashing.
- `will-change` only during the animation, then remove.
- Don't animate many `box-shadow`s or `filter: blur()` on large areas, especially on mobile.
- Use transitions (they retarget) for things that can be triggered repeatedly; keyframes restart from zero.
- Under heavy main-thread load, CSS/WAAPI beats rAF-driven JS.
- Motion for React: use `motion/react`, `LazyMotion` + `domAnimation` to keep bundle small.

## 6. Review checklist (use in audits; `scripts/motion_lint.py` checks the starred ones)

- [ ] Every motion has a named purpose and passes the frequency gate
- [ ] ★ No `transition: all`
- [ ] ★ No `scale(0)` entrances
- [ ] ★ No `ease-in` on entrances; durations from tokens
- [ ] ★ UI durations ≤300 ms (overlays/sheets excepted)
- [ ] ★ No animated `width/height/top/left/margin/padding`
- [ ] ★ `prefers-reduced-motion` handled
- [ ] ★ Hover motion gated to fine pointers
- [ ] ★ Infinite animations only on loaders/indicators
- [ ] Popovers scale from the trigger; modals from centre
- [ ] Exits mirror entrances, faster
- [ ] Lists stagger with a cap
- [ ] Buttons keep their width during loading
- [ ] Tested by triggering rapidly (interruptible, no restart glitches)
- [ ] Tested at 4× CPU slowdown and with reduced motion on

## 7. Writing a motion spec (for handoff or for another agent)

```
Component: <name>          Purpose: <feedback|orientation|state|continuity|explanation|delight>
Trigger: <hover|press|focus|mount|unmount|scroll|state change>
Frequency tier: <high|medium|occasional|rare>
From → To: opacity 0→1, translateY 6px→0, scale .97→1
Duration / easing: 200ms --ease-out (exit 140ms --ease-in)
Origin: <trigger|center>        Stagger: <40ms, cap 300ms | none>
Interruptible: <yes, transition|spring>
Reduced motion: <opacity only|none>
Tool: <CSS|@starting-style|WAAPI|Motion|View Transitions>
```
