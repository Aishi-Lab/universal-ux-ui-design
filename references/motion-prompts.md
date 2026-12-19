# Motion prompts

Two kinds of prompt this skill writes or accepts:
1. **UI micro-interaction prompts** — ask a coding agent for one precise interaction in a real component.
2. **Motion-graphics briefs** — ask a model to make a short motion video (product demo, kinetic type, UI showcase) rendered from code with Remotion, HyperFrames or plain HTML/CSS/JS.

The brief structure in part 2 is modelled on how **Prompt Motion** (prompt-motion.com, curated by @p4nthera_) organises its library: each entry pairs a video with the prompt that made it and states the model and tool; briefs cover scenes, words, colours, timing and style. Prompts on that site belong to their creators — link to the original entry instead of copying it. The templates below are this skill's own.

---

## 1. UI micro-interaction prompt (for Claude Code, Codex, Gemini/Antigravity, Cursor)

Ask for **one** interaction with a clear purpose and a spec, never "make it feel alive".

```
Add a micro-interaction to <component/file>.
Purpose: <feedback | orientation | state | continuity | delight>  (frequency: <high|medium|occasional|rare>)
Trigger: <hover on pointer devices | press | focus | mount/unmount | state change | scroll into view>
Motion: <from → to>, e.g. opacity 0→1, translateY 6px→0, scale .97→1
Timing: <ms> using <--ease-out | --ease-in-out | spring snappy>; exit <ms> <easing>
Origin: <trigger | center>; Stagger: <40ms, cap 300ms | none>
Tool: cheapest that works (CSS transition → @starting-style → WAAPI → Motion)
Constraints:
- transform/opacity only; no transition: all; no scale(0); no layout shift
- gate hover with @media (hover:hover) and (pointer:fine)
- prefers-reduced-motion: opacity only
- must stay correct when triggered rapidly (interruptible)
- reuse tokens from assets/motion/motion.css (or presets.ts)
Deliver: the code, then one line per decision. Run scripts/motion_lint.py on the result.
```

Quick variants:
- **Button:** "Press scales to .97 in 80ms, releases in 140ms --ease-out; loading state keeps width; success draws a check in 240ms."
- **Dropdown:** "Scale .96→1 + y −4→0 + fade from the trigger corner, 180ms in / 120ms out."
- **Toast:** "Enter from bottom 280ms --ease-out, exit the same way 180ms, pause timer on hover, swipe to dismiss, re-stack with layout."
- **List:** "Rise 6px + fade, stagger 40ms capped at 300ms; removal fades/scales .98 then collapses height."
- **Tabs:** "Indicator follows with layoutId spring snappy; panel cross-fades 140ms; no animation on keyboard arrow navigation beyond the indicator."

## 2. Motion-graphics brief (short video made with code)

```
Format: <16:9 | 9:16 | 1:1>, <1920×1080 | 1080×1920>, <30|60> fps, length <8–30 s>
Tool: <Remotion | HyperFrames | single HTML file with CSS/JS> ; model: <Claude | other>
Purpose: <launch teaser | feature demo | social post | onboarding>
Audience & feeling: <who> ; <calm/confident/playful/urgent>
Palette: bg <hex>, text <hex>, accent <hex> (from tokens.json if available)
Type: Kanit (Thai) + Montserrat (Latin); sizes <display / body>
Music: <BPM>, beat points at <s> (cuts and big moves land on beats)

Scenes:
1. <0.0–2.0s> <what's on screen> — motion: <enter/move/exit>, easing <ease-out/spring>, words on screen: "<text>"
2. <2.0–5.0s> ...
3. ...
End card: <logo/wordmark you own>, <CTA>, hold <1.5s>

Style rules:
- one focal movement at a time; hold each readable text ≥ 1.2 s per 5 words (Thai: per 8–10 syllables)
- UI shown must be your own product UI or an invented one; no real brands' logos
- motion grammar: enter decelerate, exit accelerate, moves ease-in-out, ≤ 3 easing curves total
- no purple gradients, no glowing blobs, no lens flares (see anti-AI rules)
Output: the full project/file, then how to render it.
```

Scene ideas that work well: cursor clicks through a real flow; kinetic type that builds the value proposition word by word; a chart that draws while the number counts up; device frame turning to reveal a feature; particles forming a logo only if particles are part of the brand.

## 3. Turning a reference into a prompt

When the person shares a motion they like (video, site or Prompt Motion entry):
1. Describe it in the spec format above (trigger, from → to, timing, easing, origin, stagger).
2. Measure with the browser if it's a website: `python3 scripts/extract_design.py <url>` (transitions and easing are listed), or `visual_qa.py` screenshots.
3. Re-express it with this project's tokens and purpose; never copy the brand's assets or text.
