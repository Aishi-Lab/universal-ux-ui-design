# Animated icons

Pattern learned from **Its Hover** (itshover.com, github.com/Nani-LM10/itshover, Apache-2.0): icons built with React + Motion that move *with intent* when the user interacts, not as decoration. Starter code: `assets/motion/react/AnimatedIcon.tsx`.

## When to use
- Icon inside an interactive control (button, nav item, card CTA) where the motion hints what will happen: bell rings → notifications, arrow nudges → go forward, trash lid lifts → delete, refresh spins once → reload, download arrow drops → download.
- Confirmation after an action (check draws, heart pops) — triggered imperatively via the ref, not on hover.
- Not for: icons in dense tables, toolbars used hundreds of times a day, decorative icons, or anything keyboard-repeated.

## Rules
1. **Trigger on the control, not the glyph.** Start on `pointerenter`/`focus` of the button; stop on `pointerleave`/`blur`. Keyboard users must get the same motion.
2. **Once, then settle.** 300–600 ms, no infinite loops. Return to rest on leave in ≤200 ms.
3. **Motion matches meaning.** The movement should mime the action (ring, nudge, drop, spin, draw). If you can't say what it mimes, don't animate.
4. **Small amplitude.** Translate ≤3 px, rotate ≤15° (except a single 360° refresh), scale ≤1.15.
5. **Transform origin at the physical pivot** (bell at its top, lid at its hinge, gear at centre).
6. **One family.** Same stroke width, corner style and timing language across all icons (match Lucide-style 24 px / 2 px stroke unless the brand differs).
7. **Reduced motion:** skip movement; keep instant state changes (e.g. filled heart).
8. **Accessible:** icon `aria-hidden="true"`; the control carries the label.
9. **Bundle:** import icons individually; motion requires client-side JS (mark components `"use client"` in Next.js). Use `LazyMotion` if many icons ship.

## Motion vocabulary for icons
| Meaning | Motion | Duration |
|---|---|---|
| Notify / alert | rotate −14° → 12° → −8° → 5° → 0 around top | 600 ms |
| Next / go | translateX 0 → 3 px spring, back on leave | 300 ms |
| Back | translateX 0 → −3 px | 300 ms |
| Download | arrow translateY 0 → 3 px → 0, tray stays | 400 ms |
| Upload | arrow translateY 0 → −3 px → 0 | 400 ms |
| Refresh / sync | rotate 0 → 360° once, `--ease-in-out` | 600 ms |
| Delete | lid rotate −15° around hinge, can stays | 300 ms |
| Copy | front sheet offsets 2 px, then check replaces it on success | 200 + 240 ms |
| Search | lens scale 1 → 1.1 → 1 | 300 ms |
| Settings | gear rotate 0 → 90° | 500 ms |
| Like | scale 1 → 1.25 → 1 + fill | 300 ms |
| Success | path draw (`pathLength` 0 → 1) | 240 ms |
| Menu → close | lines morph into × (rotate ±45°, middle fades) | 200 ms |
| Send | plane translate (3, −3) px with slight fade | 350 ms |

## Getting real icons
- Its Hover registry (shadcn CLI): `npx shadcn@latest add https://itshover.com/r/<icon-name>.json` — copies the component into your project and installs `motion`. Check the license (Apache-2.0) and keep the notice.
- Or take a static icon set (Lucide, Phosphor, Tabler — MIT) and add motion with the template.
- Thai UI: keep labels next to icons; icon-only buttons need `aria-label` in Thai.
