#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Turn an extracted reference design into your own palette and tokens.

Usage:
  python3 remix_design.py ref.json [ref2.json ...] [--style editorial] [--hue-shift 150] -o remix.json
  python3 make_tokens.py --from-json remix.json -o tokens

Input: JSON from extract_design.py --json or moodboard.py.
Keeps what makes the reference work (light/dark base, contrast level, how saturated
the accent is, type scale ratio, radius and spacing feel) and changes what makes it
recognisable: fonts become Kanit + Montserrat, the accent hue is moved away from the
reference (default 150°; never into the AI-purple range), neutrals are re-tinted.
Also writes remix.md explaining what was kept and what changed.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design_data import (STYLES, contrast, fix_contrast, from_hls, hex_norm, hls,  # noqa: E402
                         luminance, mix)

AI_PURPLE = (0.66, 0.92)  # purple through magenta  # hue range (as 0-1) to avoid


def pick_roles(tok):
    bgs = [c for c, _ in tok.get("background_colors", [])]
    fgs = [c for c, _ in tok.get("text_colors", [])]
    allc = [c for c, _ in tok.get("colors", [])]
    bg = bgs[0] if bgs else (next((c for c in allc if luminance(c) > .85), None) or "#FFFFFF")
    text = fgs[0] if fgs else max(allc or ["#111111"], key=lambda c: contrast(c, bg))
    sat = [c for c in allc if hls(c)[2] > .35 and .2 < hls(c)[1] < .8]
    accent = sat[0] if sat else "#1F6F5C"
    return hex_norm(bg), hex_norm(text), hex_norm(accent)


def guess_style(tok):
    radii = []
    for v, n in tok.get("border_radius", []):
        m = re.match(r"([\d.]+)px", v)
        if m and float(m.group(1)) < 200:
            radii += [float(m.group(1))] * n
    r = sorted(radii)[len(radii) // 2] if radii else 6
    shadows = sum(n for _, n in tok.get("box_shadows", []))
    if r <= 1:
        return "editorial" if shadows < 3 else "brutalist"
    if r <= 4:
        return "swiss"
    if r <= 8:
        return "industrial"
    return "organic"


def remix(refs, style=None, shift=150):
    bg, text, accent = pick_roles(refs[0]["tokens"])
    style = style or guess_style(refs[0]["tokens"])
    ah, al, as_ = hls(accent)
    nh = (ah + shift / 360) % 1
    if AI_PURPLE[0] <= nh <= AI_PURPLE[1]:
        nh = (nh + 0.3) % 1
    new_accent = from_hls(nh, min(max(al, .32), .55), min(max(as_, .45), .85))
    dark = luminance(bg) < .2
    # re-tint neutrals toward new hue
    tint = from_hls(nh, .5, .35)
    new_bg = mix(bg, tint, .05)
    new_text = fix_contrast(mix(text, tint, .08), new_bg, 7) or text
    surface = mix(new_bg, "#FFFFFF" if not dark else "#2A2F36", .5)
    muted = fix_contrast(mix(new_text, new_bg, .45), new_bg, 4.5) or mix(new_text, new_bg, .3)
    if contrast(new_accent, new_bg) < 4.5:
        new_accent = fix_contrast(new_accent, new_bg, 4.5) or new_accent
    on_accent = "#FFFFFF" if contrast("#FFFFFF", new_accent) >= contrast(new_text, new_accent) else new_text
    return {
        "style": style,
        "palette": {"bg": new_bg, "surface": surface, "text": new_text, "muted": muted,
                    "accent": new_accent, "on_accent": on_accent},
        "reference": {"bg": bg, "text": text, "accent": accent,
                      "fonts": [f for f, _ in refs[0]["tokens"].get("font_families", [])[:3]],
                      "sources": [r.get("source") for r in refs]},
        "fonts": {"thai": "Kanit", "latin": "Montserrat"},
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("refs", nargs="+")
    ap.add_argument("--style", choices=sorted(STYLES))
    ap.add_argument("--hue-shift", type=float, default=150)
    ap.add_argument("-o", "--out", default="remix.json")
    a = ap.parse_args()
    refs = [json.load(open(p, encoding="utf-8")) for p in a.refs]
    r = remix(refs, a.style, a.hue_shift)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(r, f, indent=2, ensure_ascii=False)
    p, ref = r["palette"], r["reference"]
    md = f"""# Remix
Sources: {', '.join(map(str, ref['sources']))}

| Role | Reference | Yours | Contrast on bg |
|---|---|---|---|
| Background | {ref['bg']} | {p['bg']} | |
| Text | {ref['text']} | {p['text']} | {contrast(p['text'], p['bg']):.2f}:1 |
| Muted | | {p['muted']} | {contrast(p['muted'], p['bg']):.2f}:1 |
| Accent | {ref['accent']} | {p['accent']} | {contrast(p['accent'], p['bg']):.2f}:1 |
| Fonts | {', '.join(ref['fonts']) or '—'} | Kanit + Montserrat | |

Style: **{r['style']}** (kept the reference's shape/depth feel; override with --style).

Kept: light/dark base, contrast level, accent strength, shape feel.
Changed: accent hue (+{a.hue_shift:.0f}°, AI-purple avoided), neutral tint, fonts.
Next: `python3 make_tokens.py --from-json {a.out} -o tokens`
"""
    md_path = os.path.splitext(a.out)[0] + ".md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(md)


if __name__ == "__main__":
    main()
