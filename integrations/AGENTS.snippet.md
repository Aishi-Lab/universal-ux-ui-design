<!-- universal-ux-ui-design:start -->
## UI / UX design and frontend work

For any UI design, redesign, design review, frontend component, animation or micro-interaction, follow the **Universal UX/UI Design** skill.
- Skill location (first that exists): `.agents/skills/universal-ux-ui-design/`, `.claude/skills/universal-ux-ui-design/`, `~/.agents/skills/universal-ux-ui-design/`.
- Read its `SKILL.md` first, then only the reference files the current step needs.
- House fonts: Kanit (Thai, headings) + Montserrat (Latin, UI, numbers).
- Motion: use `assets/motion/motion.css` / `motion.js` / `react/presets.ts` tokens; follow `references/micro-interactions.md`.
- Before finishing UI work run: `python3 <skill>/scripts/anti_slop_check.py <files>` and `python3 <skill>/scripts/motion_lint.py <files>`; fix errors.
<!-- universal-ux-ui-design:end -->
