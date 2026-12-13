# UX / accessibility review checklist

Mark each: pass / fail / n.a. Report fails ranked by user impact.

## Hierarchy and clarity
- [ ] Primary action obvious within 3 seconds
- [ ] One primary action per screen; secondary looks secondary
- [ ] Headings describe content; scanning headings alone tells the story
- [ ] No more than 3–4 font sizes on one screen

## Consistency
- [ ] All colors, sizes, radii, shadows come from tokens
- [ ] Same component looks and behaves the same everywhere
- [ ] One icon set, one stroke width

## Accessibility (WCAG 2.2 AA)
- [ ] Text contrast ≥ 4.5:1 (≥ 3:1 for ≥ 24 px or ≥ 19 px bold)
- [ ] UI component and focus indicator contrast ≥ 3:1
- [ ] Visible focus on every interactive element
- [ ] Full keyboard use, logical tab order, no traps
- [ ] Touch targets ≥ 44×44 px (min 24×24 with spacing)
- [ ] Images have alt text; decorative images alt=""
- [ ] Form fields have real labels; errors linked with aria-describedby
- [ ] Color is never the only signal
- [ ] prefers-reduced-motion respected
- [ ] lang attribute set (th / en) for correct Thai rendering and screen readers

## States
- [ ] Empty state explains and offers next step
- [ ] Loading uses skeletons matching layout; no layout jump
- [ ] Error says what happened and how to fix it, in plain words
- [ ] Success confirms clearly
- [ ] Long text, short text, missing image, many items, zero items tested

## Forms
- [ ] Labels above fields; placeholder is not the label
- [ ] Correct input types and autocomplete attributes
- [ ] Validate after blur, not on every keystroke
- [ ] Required/optional marked consistently
- [ ] Submit button names the action

## Responsive
- [ ] Works at 360, 768, 1280, 1920 px
- [ ] No horizontal scroll on mobile
- [ ] Thai headlines don't break awkwardly (check line breaks at each width)
- [ ] Navigation usable one-handed on mobile

## Copy
- [ ] No hype words or filler
- [ ] Buttons and links describe destination/action
- [ ] Thai reads natural, not translated
- [ ] No placeholder names or lorem ipsum

## Performance
- [ ] Only used font weights loaded, font-display: swap
- [ ] Images sized and lazy-loaded below the fold
- [ ] Animations use transform/opacity only
- [ ] No scroll-jacking or heavy scroll listeners
