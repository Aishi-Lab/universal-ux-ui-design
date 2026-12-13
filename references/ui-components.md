# UI components and page layouts

How to design each piece so it's usable and doesn't look templated. Sizes assume 16 px base, 8 px spacing scale, Kanit + Montserrat.

## Components

### Buttons
- Variants: primary (filled accent), secondary (outline or tinted), tertiary (text), destructive. One primary per view.
- Height: 40 px default, 48 px for main CTA / mobile, 32 px compact (dashboards). Padding x: 16–24 px.
- Label: Montserrat 600 (English) / Kanit 500 (Thai), 15–16 px, verb first ("จองเลย", "Download report").
- States: hover (darken 6–8% or shift), active (pressed 1 px or scale .98), focus (2 px ring offset 2 px, 3:1 contrast), disabled (keep readable, add reason via tooltip), loading (spinner replaces icon, width fixed).
- Icon + text: 8 px gap, icon 18–20 px, same stroke as icon set.
- Anti-AI: no gradient fill, no glow shadow, no pill shape unless the direction is soft/playful.

### Inputs and forms
- Label above (Kanit 500 14 px), field 44–48 px tall, 1 px border from neutral ramp, radius from tokens.
- Helper text below in muted color; error text replaces it in danger color with icon.
- Group related fields; one column on mobile, max two on desktop. Field width hints the expected length.
- Checkbox/radio targets 24 px with 44 px clickable row. Toggle only for instant on/off settings.
- Select with < 6 options → radio group or segmented control.

### Navigation
- Top nav: logo left, 4–6 links, one CTA right. Height 64–72 px; sticky only if pages are long, then shrink to 56 px.
- Mobile: bottom tab bar (3–5 items, icon + label) for apps; full-screen menu for sites. Hamburger only when > 5 items.
- Current page clearly marked (weight + indicator, not color alone).
- Sidebar (apps/dashboards): 240–280 px, collapsible to 64 px icons, group with small uppercase Montserrat labels.
- Breadcrumbs for depth ≥ 3.

### Cards
- Use cards only when items are independent and actionable. Lists or plain sections are often better.
- Content order: media → eyebrow → title → meta → action. Whole card clickable if one action.
- Vary card sizes in a grid (featured + regular) rather than identical tiles.
- Depth: border OR shadow, not both. Radius from tokens.

### Tables and data
- Left-align text, right-align numbers (Montserrat tabular-nums), consistent decimals.
- Row height 44–52 px (comfortable) / 36 px (compact). Zebra or hairline dividers, not both.
- Sticky header, sortable columns marked, row hover, bulk actions bar appears on selection.
- Mobile: convert to stacked cards or allow horizontal scroll with the first column frozen.
- Empty table: message + action; loading: skeleton rows.

### Modals, drawers, toasts
- Modal for short focused decisions; drawer for editing details with context; full page for long tasks.
- Modal width 480–640 px, title + body + actions bottom-right (primary right). Esc and backdrop close unless data loss; focus trapped and returned.
- Toast: bottom center (mobile) / bottom-right (desktop), 4–6 s, undo when possible, never for errors that need action.

### Tabs, segmented controls, chips
- Tabs switch views of the same object; max 5–6; underline or filled indicator.
- Chips for filters: removable, show count, "clear all".

### Badges, status, avatars
- Status: dot + text ("กำลังดำเนินการ"), semantic color tinted background.
- Avatars: initials fallback with tinted backgrounds derived from name, not random neon.

### Icons and imagery
- One icon set (Lucide, Phosphor, Tabler, Heroicons) with one stroke width (1.5 or 2). Size 16/20/24.
- Images: real photography or a consistent illustration style; set aspect ratios (16:9, 4:3, 1:1, 3:4); object-fit: cover; meaningful alt.
- No stock "people pointing at laptops", no 3D blob illustrations unless the direction calls for it.

### Empty, loading, error
- Empty: short illustration or icon, one sentence why it's empty, one action.
- Loading < 1 s: nothing; 1–3 s: skeleton; > 3 s: progress with text.
- Error page: what happened, what to do, way back home, support contact.

## Page layouts

### Landing page
1. Hero: one clear claim (Kanit display), one supporting line, one primary CTA + optional secondary, real product visual. Avoid centered-everything; try left text + right visual or full-bleed type.
2. Proof: real logos/numbers/quotes only if real.
3. How it works / key benefits: vary layout (alternating rows, numbered steps, bento with different sizes) instead of three identical cards.
4. Detail section: screenshots, specifics, FAQ.
5. Final CTA + footer.

### Pricing
- 2–4 plans, recommended one highlighted by placement and border, not by a gradient.
- Monthly/yearly toggle shows savings in real numbers. Feature comparison table below cards.

### Dashboard
- Top: page title, date range, primary action. Then 3–5 KPI tiles (label, value, change vs period, sparkline).
- Main chart full width, then tables. Density over decoration; no hero, no illustrations.
- Filters persistent and visible; last updated time shown.

### App screens (mobile)
- Thumb zone: primary actions bottom. Large title header that collapses on scroll.
- Lists with 56–72 px rows, swipe actions only as shortcuts.
- Bottom sheet for secondary choices.

### Settings
- Grouped sections with headings, left nav on desktop. Save per section or auto-save with confirmation toast.

### Auth (login/sign-up)
- One column, max 400 px wide. Social sign-in first if offered, then email. Show password toggle. Clear error messages.

### E-commerce product page
- Gallery left (desktop) / swipe (mobile), title, price (Montserrat 600), variants as visible buttons, add-to-cart sticky on mobile, delivery info near CTA, reviews below.

### Blog / article
- 65–75 ch body width (45–60 Thai chars), Kanit 300/400 18 px body with 1.8 line-height, generous headings, table of contents for long posts, reading time.

### Portfolio
- Work first: large images, short case text (problem, role, result). Let one bold typographic gesture carry the identity.

## Responsive grid defaults
- Mobile 4 columns / 16 px margin / 16 px gutter
- Tablet 8 columns / 24 px / 24 px
- Desktop 12 columns / max-width 1200–1320 px / 24–32 px gutter
- Breakpoints: 640, 768, 1024, 1280, 1536
