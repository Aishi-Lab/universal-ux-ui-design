#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Lint CSS / JSX / TSX / Vue / Svelte / HTML for motion mistakes.

Usage: python3 motion_lint.py <file-or-folder> [...] [--json]
Checks (see references/micro-interactions.md §6):
  transition-all, scale-zero, ease-in-entrance, long-duration, layout-prop-animation,
  no-reduced-motion, ungated-hover-motion, infinite-non-loader, keyframes-on-toast,
  bounce-everywhere, will-change-permanent, motion-old-import
Exit code 1 if any error-level finding (for CI).
Signature/rare-moment files can declare `/* motion-lint: tier=signature */` (duration limit 650ms).
Silence one deliberate finding by putting `/* motion-lint-allow <rule> */` inside that CSS rule.
"""
import json
import os
import re
import sys

EXTS = {".css", ".scss", ".less", ".html", ".htm", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage"}
LAYOUT = r"(?:width|height|top|left|right|bottom|margin(?:-\w+)?|padding(?:-\w+)?)"
OVERLAY_HINT = re.compile(r"modal|dialog|drawer|sheet|toast|overlay|page|route|onboard|hero|marketing|story|intro|reveal|scroll|icon|celebrat|success", re.I)
LOADER_HINT = re.compile(r"spin|load|skeleton|shimmer|pulse|progress|indet|marquee|ticker|caret|blink|typing", re.I)


def ms(v):
    v = v.strip()
    if v.endswith("ms"):
        return float(v[:-2])
    if v.endswith("s"):
        return float(v[:-1]) * 1000
    return None


def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        for root, dirs, fs in os.walk(p) if os.path.isdir(p) else []:
            dirs[:] = [d for d in dirs if d not in SKIP]
            for f in fs:
                if os.path.splitext(f)[1].lower() in EXTS:
                    yield os.path.join(root, f)


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def context(text, pos, span=300):
    start = text.rfind("}", 0, pos)
    sel = text[max(0, start + 1):pos][-span:]
    return sel


def lint(path):
    text = open(path, encoding="utf-8", errors="ignore").read()
    out = []

    tier_sig = "motion-lint: tier=signature" in text
    limit = 650 if tier_sig else 300

    def add(level, rule, pos, msg):
        ctx = context(text, pos, 600) + text[pos:pos + 300].split("}")[0]
        if f"motion-lint-allow {rule}" in ctx:
            return
        out.append({"file": path, "line": line_of(text, pos), "level": level, "rule": rule, "msg": msg})

    for m in re.finditer(r"transition(?:-property)?\s*:\s*all\b|transition-all\b|transition:\s*['\"]?all", text):
        add("error", "transition-all", m.start(), "Name the exact properties instead of `all`.")
    for m in re.finditer(r"scale\(\s*0\s*\)|scale:\s*0(?![.\d])|scale:\s*\[\s*0\s*,", text):
        add("error", "scale-zero", m.start(), "Start entrances from scale(.95–.98) + opacity 0, never 0.")
    for m in re.finditer(r"(?:transition|animation)(?:-timing-function)?\s*:[^;{}]*\bease-in\b(?!-out)|ease:\s*['\"]easeIn['\"]", text):
        ctx = context(text, m.start())
        if not re.search(r"leav|exit|\bout\b|close|hide|remove", ctx + text[m.start():m.start() + 80], re.I):
            add("warn", "ease-in-entrance", m.start(), "`ease-in` delays the moment users watch; use ease-out for entrances.")
    for m in re.finditer(r"(?:transition|animation)(?:-duration)?\s*:([^;{}]+)", text):
        for d in re.findall(r"(\d*\.?\d+m?s)\b", m.group(1)):
            v = ms(d)
            ctx = context(text, m.start()) + m.group(0)
            if v and v > limit and not LOADER_HINT.search(ctx):
                if not OVERLAY_HINT.search(ctx):
                    add("warn", "long-duration", m.start(), f"{d} on UI; keep ≤{limit}ms unless it is a modal/sheet/toast/page.")
                break
    for m in re.finditer(r"duration:\s*(\d*\.?\d+)\b", text):
        v = float(m.group(1))
        v = v * 1000 if v < 10 else v
        ctx = text[max(0, m.start() - 400):m.start()]
        if v > limit and not OVERLAY_HINT.search(ctx) and not LOADER_HINT.search(ctx) and "spring" not in text[m.start() - 60:m.start()] and not re.search(r"confetti|burst|particle", ctx, re.I):
            add("info", "long-duration", m.start(), f"{v:.0f}ms (JS); keep UI ≤{limit}ms unless it is an overlay/page.")
    for m in re.finditer(r"transition(?:-property)?\s*:\s*([^;{}]+)", text):
        props = re.findall(r"(?:^|,)\s*(" + LAYOUT + r")\b", m.group(1))
        if props:
            add("error", "layout-prop-animation", m.start(), f"Animating {', '.join(sorted(set(props)))} causes layout; use transform / grid-template-rows.")
    for m in re.finditer(r"@keyframes\s+[\w-]+\s*{([^@]*?)}\s*}", text):
        if re.search(r"\b" + LAYOUT + r"\s*:", m.group(1)):
            add("error", "layout-prop-animation", m.start(), "Keyframes animate a layout property; use transform.")
    for m in re.finditer(r"animate=\{\{[^}]*\b(width|height|top|left|marginTop|paddingTop)\s*:", text):
        add("warn", "layout-prop-animation", m.start(), f"Motion animates `{m.group(1)}`; prefer transform or the layout prop.")

    has_motion = re.search(r"transition\s*:|animation\s*:|@keyframes|motion\.|animate\(|useAnimate|framer-motion|motion/react|gsap", text)
    has_rm = re.search(r"prefers-reduced-motion|useReducedMotion|reducedMotion|MotionConfig|motion\.css|presets", text)
    if has_motion and not has_rm:
        add("error", "no-reduced-motion", 0, "Motion found but no prefers-reduced-motion / useReducedMotion handling in this file.")

    for m in re.finditer(r"([^{}]*):hover[^{]*{([^}]*)}", text):
        if re.search(r"transform|translate|scale|rotate", m.group(2)) and not re.search(r"transform\s*:\s*none", m.group(2)):
            before = text[max(0, m.start() - 500):m.start()]
            if before.count("(hover: hover)") + before.count("(hover:hover)") == 0 or before.rfind("}\n}") > before.rfind("hover: hover"):
                if "hover: hover" not in before[-500:] and "hover:hover" not in before[-500:]:
                    add("warn", "ungated-hover-motion", m.start(), "Hover motion not inside @media (hover:hover) and (pointer:fine); touch gets sticky hovers.")
    for m in re.finditer(r"whileHover=\{\{[^}]*(scale|y|x|rotate)", text):
        add("info", "ungated-hover-motion", m.start(), "whileHover with movement; fine on pointer devices, check touch behaviour.")

    for m in re.finditer(r"animation\s*:\s*([^;{}]*\binfinite\b[^;{}]*)", text):
        ctx = context(text, m.start()) + m.group(1)
        if not LOADER_HINT.search(ctx):
            add("warn", "infinite-non-loader", m.start(), "Infinite animation on a non-loader distracts; run once or add a pause control.")
    for m in re.finditer(r"repeat:\s*Infinity", text):
        if not LOADER_HINT.search(text[max(0, m.start() - 300):m.start()]):
            add("warn", "infinite-non-loader", m.start(), "repeat: Infinity on a non-loader.")
    for m in re.finditer(r"\.[\w-]*toast[\w-]*\s*{[^}]*animation\s*:", text, re.I):
        add("warn", "keyframes-on-toast", m.start(), "Toasts fire rapidly; use transitions (they retarget) not keyframes.")
    bounces = re.findall(r"bounce:\s*0?\.([3-9])|cubic-bezier\([^)]*,\s*1\.[5-9]", text)
    if len(bounces) > 2:
        add("warn", "bounce-everywhere", 0, f"{len(bounces)} strong bounces; keep bounce ≤0.25 and for playful/drag moments only.")
    for m in re.finditer(r"will-change\s*:\s*(?!auto)[\w-]+", text):
        if "{" in text[max(0, m.start() - 200):m.start()] and ":hover" not in context(text, m.start()):
            add("info", "will-change-permanent", m.start(), "Permanent will-change wastes memory; set it only during the animation.")
    for m in re.finditer(r"from\s+['\"]framer-motion['\"]", text):
        add("info", "motion-old-import", m.start(), "Use `motion/react` (current Motion package) instead of framer-motion.")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    res = []
    n = 0
    for f in files(args):
        n += 1
        res += lint(f)
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1, ensure_ascii=False))
    else:
        order = {"error": 0, "warn": 1, "info": 2}
        for r in sorted(res, key=lambda r: (order[r["level"]], r["file"], r["line"])):
            print(f"{r['level'].upper():5} {r['file']}:{r['line']}  [{r['rule']}]  {r['msg']}")
        e = sum(r["level"] == "error" for r in res)
        w = sum(r["level"] == "warn" for r in res)
        print(f"\nScanned {n} file(s): {e} error(s), {w} warning(s), {len(res) - e - w} info")
    sys.exit(1 if any(r["level"] == "error" for r in res) else 0)


if __name__ == "__main__":
    main()
