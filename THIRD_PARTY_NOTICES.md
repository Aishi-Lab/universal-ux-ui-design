# Third-party notices

Universal UX/UI Design is released under the MIT License (see `LICENSE`).
It contains **no code or text copied** from the projects below. Their ideas, published guidance and
patterns were studied and the material in this repository was written independently. They are listed
to credit the work that informed this skill and to make the licences of the originals easy to find.

| Project | Licence | What informed this skill |
|---|---|---|
| [anthropics/skills — frontend-design](https://github.com/anthropics/skills) | see repository | Choosing an aesthetic direction; avoiding templated defaults |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | Design system first; styles and palettes by product type |
| [vercel-labs/agent-skills — web-design-guidelines](https://github.com/vercel-labs/agent-skills) | see repository | Accessibility, performance and UI review checks |
| [emilkowalski/skill](https://github.com/emilkowalski/skill) | MIT | Animation frequency gate, easing and duration principles |
| [lottiefiles/motion-design-skill](https://github.com/lottiefiles/motion-design-skill) | MIT | Motion purpose and choreography |
| [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | MIT | UI polish checks |
| [Its Hover](https://itshover.com) ([GitHub](https://github.com/Nani-LM10/itshover)) | Apache-2.0 | Animated icon pattern (control-triggered, imperative start/stop). Icons installed from its registry remain under Apache-2.0; keep its notice when you do. |
| [Prompt Motion](https://www.prompt-motion.com) | all rights reserved by each prompt's creator | Structure of motion-video briefs. No prompts are reproduced; link to the original entries instead. |

## Data

`references/learned/` contains **measurements** (font sizes, line heights, radii, colours, breakpoints)
derived from the public CSS of the websites listed in `references/pro-sites.txt`. No site content, images,
logos or text are stored. Website names and trademarks belong to their owners and are used only to identify
the source of a measurement. If you own one of these sites and want it removed, open an issue.

## Fonts

Kanit and Montserrat are referenced (loaded from Google Fonts), not bundled. Both are licensed under the
[SIL Open Font License 1.1](https://openfontlicense.org).

## Runtime / test dependencies (not bundled)

| Package | Licence | Used for |
|---|---|---|
| [Motion](https://motion.dev) (`motion`) | MIT | React examples in `assets/motion/react/` |
| React, React DOM | MIT | React examples and tests |
| [Playwright](https://playwright.dev) | Apache-2.0 | Screenshots, visual QA, browser tests |
| [axe-core](https://github.com/dequelabs/axe-core) | MPL-2.0 | Accessibility scan in `visual_qa.py` |
| esbuild, TypeScript | MIT, Apache-2.0 | Building and type-checking the React tests |
