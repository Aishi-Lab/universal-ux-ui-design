# Typography: Kanit + Montserrat

## Roles

| Role | Font | Weights | Notes |
|---|---|---|---|
| Display / H1–H2 (Thai or mixed) | Kanit | 500, 600, 700 | Kanit is geometric with loopless Thai forms; strong at large sizes |
| H1–H2 English-only | Montserrat | 600, 700, 800 | Or Kanit for one unified voice |
| Body Thai | Kanit | 300, 400 | Use 300 only at ≥ 16 px and on high contrast |
| Body English | Montserrat | 400, 500 | |
| UI labels, buttons, nav | Montserrat (Latin) / Kanit (Thai) | 500, 600 | Uppercase Montserrat with letter-spacing 0.04–0.08em for small labels |
| Numbers, prices, data | Montserrat | 500, 600 | `font-variant-numeric: tabular-nums` in tables |

Load only the weights used. A typical set: Kanit 300/400/500/600, Montserrat 400/500/600/700.

## Font stack (mixed Thai + English)

Put Montserrat first so Latin characters use it; Thai characters fall through to Kanit automatically because Montserrat has no Thai glyphs.

```css
@import url('https://fonts.googleapis.com/css2?family=Kanit:wght@300;400;500;600;700&family=Montserrat:wght@400;500;600;700;800&display=swap');

:root {
  --font-sans: 'Montserrat', 'Kanit', system-ui, sans-serif;   /* UI, English-led text */
  --font-thai: 'Kanit', 'Montserrat', system-ui, sans-serif;   /* Thai-led text, display */
}
html[lang="th"] body { font-family: var(--font-thai); }
html[lang="en"] body { font-family: var(--font-sans); }
.num, td, .price { font-family: 'Montserrat', sans-serif; font-variant-numeric: tabular-nums; }
```

Kanit's Latin glyphs are fine too; if a mixed line looks uneven, set the whole element in Kanit.

## Scale (1.25, base 16 px)

```css
:root {
  --fs-xs: 0.8rem;    /* 12.8 */
  --fs-sm: 0.875rem;  /* 14 */
  --fs-base: 1rem;    /* 16 */
  --fs-md: 1.25rem;   /* 20 */
  --fs-lg: 1.563rem;  /* 25 */
  --fs-xl: 1.953rem;  /* 31 */
  --fs-2xl: 2.441rem; /* 39 */
  --fs-3xl: 3.052rem; /* 49 */
  --fs-display: clamp(2.75rem, 6vw + 1rem, 6rem);
}
```

For editorial or bold directions use a 1.333 or 1.5 scale instead.

## Line height and spacing

- Thai body (Kanit): line-height 1.7–1.8. Thai has stacked vowels and tone marks above and below; tighter clips them.
- English body (Montserrat): 1.5–1.65 (1.5 is the median across 144 professional sites).
- Headlines: Kanit 1.2–1.3 (never below 1.15 for Thai: marks collide), Montserrat 1.05–1.15.
- Letter-spacing: Montserrat headlines −0.01 to −0.02em; Kanit headlines 0 (negative spacing hurts Thai). Do not letter-space Thai body.
- Line length: 60–75 characters for English, about 45–60 Thai characters per line (Thai has no spaces between words, so long lines tire faster).
- Thai line breaking: browsers break Thai by dictionary; add `word-break: normal; line-break: auto;` and avoid `text-align: justify` for Thai (it produces uneven gaps).

## Making Kanit + Montserrat look designed, not default

Both are popular, so the character comes from how you set them:
- Big contrast in size and weight: Kanit 700 at display size next to Kanit 300 body.
- Use Kanit display as a graphic element: very large, cropped by the edge, or set on a color block.
- Small uppercase Montserrat labels (600, tracking 0.08em) as section markers or eyebrow text.
- Keep weights few: one heavy, one regular, one light at most per screen.
- Avoid centering everything; left-align body, let headlines break the grid on purpose.

## Optional accent fonts (only when the direction needs it)

- Editorial / luxury headline in serif: Noto Serif Thai or Trirong (Thai), Playfair Display or Fraunces (Latin).
- Code / terminal accents: JetBrains Mono or IBM Plex Mono.
Kanit + Montserrat stay as the base.
