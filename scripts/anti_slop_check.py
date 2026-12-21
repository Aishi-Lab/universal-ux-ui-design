#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Scan HTML/CSS/JSX/TSX/Vue/Svelte files for AI-look patterns and contrast issues.

Usage: python3 anti_slop_check.py <file-or-folder> [more paths...]
Prints findings with file:line and an AI-look score 0-100 (lower is better).
Standard library only.
"""
import os
import re
import sys

EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".md"}

# (id, weight, regex, message)
RULES = [
    ("ai-purple", 10, r"#(6366f1|8b5cf6|a855f7|7c3aed|9333ea|a78bfa|818cf8)\b|\b(purple|violet|indigo)-(400|500|600|700)\b",
     "Default AI purple/indigo; choose a deliberate accent from references/palettes.md"),
    ("purple-gradient", 12, r"(linear|radial)-gradient\([^)]*(#(6366f1|8b5cf6|a855f7|7c3aed|ec4899|3b82f6)|purple|violet|indigo|pink)|from-(purple|violet|indigo)-\d+",
     "Purple/blue/pink gradient as identity"),
    ("gradient-text", 8, r"background-clip:\s*text|bg-clip-text",
     "Gradient text on headings"),
    ("default-font", 8, r"font-family:[^;]*\b(Inter|Roboto|Arial|Poppins)\b|font-(inter|roboto|poppins)\b|['\"](Inter|Roboto|Poppins)['\"]",
     "Default AI font; use Kanit + Montserrat (references/typography.md)"),
    ("glassmorphism", 6, r"backdrop-filter:\s*blur|backdrop-blur",
     "Glassmorphism; use only with a clear reason"),
    ("blob-blur", 5, r"filter:\s*blur\(\s*([4-9]\d|\d{3,})px|blur-3xl|blur-\[\d{2,}px\]",
     "Big blurred blobs/orbs in background"),
    ("black-shadow", 4, r"box-shadow:[^;]*rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.[3-9]",
     "Heavy pure-black shadow; tint shadows with the background hue"),
    ("pure-bw", 4, r"color:\s*(#000000|#000)\b|background(-color)?:\s*(#ffffff|#fff)\b[^;]*;[^}]*color:\s*#000",
     "Pure #000 on #fff; use tinted neutrals"),
    ("bounce-easing", 4, r"cubic-bezier\([^)]*-\d|animate-bounce|\bbounce\b(?!\s*:)|\belastic\b",
     "Bouncy/elastic easing"),
    ("emoji-icon", 5, "[\U0001F300-\U0001FAFF☀-➿]",
     "Emoji used as icon/decoration"),
    ("hype-copy", 6, r"\b(unlock|seamless(ly)?|elevate|revolutioni[sz]e|supercharge|effortless(ly)?|empower|next-level|game[- ]chang(er|ing)|cutting-edge|unleash)\b",
     "Hype/filler copy; say something specific"),
    ("hype-copy-th", 6, r"ปลดล็อก|ยกระดับ|ไร้รอยต่อ|ปฏิวัติวงการ|เหนือระดับ|ครบจบในที่เดียว|ขับเคลื่อนด้วย ?AI|ล้ำสมัย|ทรงพลัง",
     "Thai hype/filler copy; say something specific"),
    ("placeholder", 6, r"\b(john doe|jane doe|acme( inc| corp)?|lorem ipsum)\b",
     "Placeholder name/text in output"),
    ("em-dash", 2, "—",
     "Em dash in UI copy; prefer colon, comma or a new sentence"),
    ("huge-radius", 3, r"border-radius:\s*(2[4-9]|[3-9]\d)px|rounded-(3xl|\[\d{2}px\])",
     "Oversized radius on everything; check it fits the direction"),
    ("scroll-listener", 3, r"addEventListener\(\s*['\"]scroll['\"]",
     "Scroll listener; prefer IntersectionObserver / CSS"),
]

HEX = re.compile(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def hex_to_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def lum(rgb):
    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = lum(hex_to_rgb(a)), lum(hex_to_rgb(b))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def css_blocks(text):
    # crude: each {...} block containing both color and background
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", text):
        body = m.group(2)
        fg = re.search(r"(?<!-)color:\s*(#[0-9a-fA-F]{3,6})\b", body)
        bg = re.search(r"background(?:-color)?:\s*(#[0-9a-fA-F]{3,6})\b", body)
        if fg and bg:
            line = text.count("\n", 0, m.start()) + 1
            yield m.group(1).strip()[-60:], fg.group(1), bg.group(1), line


def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        else:
            for root, dirs, fs in os.walk(p):
                dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build", ".next"}]
                for f in fs:
                    if os.path.splitext(f)[1].lower() in EXTS:
                        yield os.path.join(root, f)


def strip_comments(text):
    """Blank out CSS/JS/HTML comments (keep newlines so line numbers stay right)."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"/\*.*?\*/", blank, text, flags=re.S)
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    text = re.sub(r"(?m)(^|[^:\\'\"])//[^\n]*", lambda m: m.group(1) + " " * (len(m.group(0)) - len(m.group(1))), text)
    return text


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    hits = {}
    findings = []
    contrast_fails = []
    n = 0
    for path in files(sys.argv[1:]):
        n += 1
        try:
            text = strip_comments(open(path, encoding="utf-8", errors="ignore").read())
        except OSError:
            continue
        for rid, w, pat, msg in RULES:
            for m in re.finditer(pat, text, re.IGNORECASE):
                if rid == "gradient-text" and re.search(r"shimmer|loading|skeleton", text[max(0, m.start() - 300):m.start()], re.I):
                    continue
                line = text.count("\n", 0, m.start()) + 1
                hits[rid] = hits.get(rid, 0) + 1
                findings.append((path, line, rid, msg, m.group(0)[:50]))
        for sel, fg, bg, line in css_blocks(text):
            r = contrast(fg, bg)
            if r < 4.5:
                contrast_fails.append((path, line, sel, fg, bg, r))

    weights = {r[0]: r[1] for r in RULES}
    # each rule counts fully once, extra hits add a little, capped
    score = 0.0
    for rid, c in hits.items():
        score += weights[rid] * min(1 + 0.25 * (c - 1), 2)
    score += min(len(contrast_fails) * 3, 15)
    score = min(round(score), 100)

    print(f"Scanned {n} file(s)\n")
    if findings:
        print("== AI-look findings ==")
        for path, line, rid, msg, snip in findings[:200]:
            print(f"{path}:{line}  [{rid}]  {msg}  -> {snip!r}")
        if len(findings) > 200:
            print(f"... {len(findings) - 200} more")
        print()
    if contrast_fails:
        print("== Contrast below 4.5:1 (check if large text, 3:1 is allowed) ==")
        for path, line, sel, fg, bg, r in contrast_fails:
            print(f"{path}:{line}  {sel}  {fg} on {bg} = {r:.2f}:1")
        print()
    verdict = "distinctive" if score < 30 else "some generic patterns" if score < 60 else "reads as AI-generated"
    print(f"AI-look score: {score}/100 ({verdict})")
    sys.exit(0)


if __name__ == "__main__":
    main()
