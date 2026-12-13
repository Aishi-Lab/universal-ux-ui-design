# Palettes

Each palette: background, surface, text, muted text, accent, accent-text (text on accent). Text colors chosen to meet WCAG AA on their background; still verify with `scripts/anti_slop_check.py` or a contrast checker after changes.

Rule: one accent, used on less than about 10% of the screen. Neutrals are tinted toward the accent hue.

## By product type

| Product type | Suggested direction | bg | surface | text | muted | accent | on-accent |
|---|---|---|---|---|---|---|---|
| SaaS / B2B tool | Industrial, calm | #F6F5F2 | #FFFFFF | #1C1E21 | #5B6168 | #1F6F5C (deep teal) | #FFFFFF |
| Fintech / banking | Refined, trustworthy | #F4F6F8 | #FFFFFF | #13202E | #52606D | #0B5FA5 (steady blue) | #FFFFFF |
| E-commerce fashion | Editorial | #FAF7F2 | #FFFFFF | #1A1714 | #6B635A | #B0412E (brick) | #FFFFFF |
| Food / restaurant | Warm organic | #FBF4EA | #FFFDF8 | #2A1D14 | #7A6455 | #C8551B (chili) | #FFFFFF |
| Health / wellness | Soft organic | #F3F6F1 | #FFFFFF | #1E2A22 | #5C6B60 | #3E7C59 (sage) | #FFFFFF |
| Education / kids | Playful | #FFF9EE | #FFFFFF | #1F2333 | #5A5F73 | #F2A900 (sun) | #1F2333 |
| Portfolio / agency | Brutalist or Swiss | #F2F2EE | #FFFFFF | #0F0F0F | #555555 | #FF4F1F (signal orange) | #0F0F0F |
| Dashboard / analytics | Industrial, dense | #0F1216 | #171B21 | #E6E8EB | #9AA3AD | #4FD1A5 (mint) | #0F1216 |
| Luxury / hotel | Luxury refined | #F7F4EF | #FFFFFF | #1B1916 | #6E675E | #8C6A3C (bronze) | #FFFFFF |
| Thai culture / tourism | Local cultural | #F8F1E4 | #FFFCF5 | #2B1A12 | #6F5A4A | #9E2B25 (lacquer red), secondary #C89B3C (gold) | #FFFFFF |
| Community / social | Playful, bright | #FFFFFF | #F5F5F7 | #16161A | #5F6068 | #2E5BFF (cobalt) | #FFFFFF |
| Tech / dev tool | Retro-tech | #0D0F0C | #151913 | #D8E6D0 | #8FA389 | #B5F23D (phosphor) | #0D0F0C |

## Dark mode

Don't invert. Use a dark tinted background (e.g. #121417, not #000), lift surfaces by lightness steps (+4–6%), lower accent saturation slightly, and re-check contrast. Shadows mostly disappear in dark mode; use borders or lighter surfaces for depth.

## Semantic colors (light mode, AA on white)

- Success #1E7A46 · Warning #8A5A00 (text) with #FFC94D fill · Danger #B3261E · Info #1D5FA8
Always pair color with an icon or text; never color alone.

## Colors to avoid as identity (AI tells)

- #6366F1 / #8B5CF6 / #A855F7 purples, especially as gradients into blue (#3B82F6) or pink (#EC4899)
- Neon cyan-to-magenta gradients on dark backgrounds
- Pure #000000 and #FFFFFF as the main pair
