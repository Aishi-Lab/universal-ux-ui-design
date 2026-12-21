#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Check every text/background pair in a palette against WCAG and suggest fixes.

Usage:
  python3 contrast_matrix.py "#1C1E21" "#F6F5F2" "#1F6F5C" "#5B6168" "#FFFFFF"
  python3 contrast_matrix.py --tokens tokens/tokens.json
  python3 contrast_matrix.py ... --html contrast.html     # visual matrix

Ratings: AAA >= 7, AA >= 4.5 (body text), AA-large >= 3 (>= 24px or >= 19px bold, UI parts), fail < 3.
"""
import argparse
import html
import json
import os
import signal
import sys

if hasattr(signal, 'SIGPIPE'):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design_data import contrast, fix_contrast, hex_norm  # noqa: E402


def rating(r):
    return "AAA" if r >= 7 else "AA" if r >= 4.5 else "AA-large" if r >= 3 else "FAIL"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colors", nargs="*")
    ap.add_argument("--tokens")
    ap.add_argument("--html")
    a = ap.parse_args()

    named = {}
    if a.tokens:
        c = json.load(open(a.tokens, encoding="utf-8"))["color"]
        for k, v in c.items():
            if isinstance(v, str) and v.startswith("#"):
                named[k] = hex_norm(v)
    for i, c in enumerate(a.colors):
        named[hex_norm(c)] = hex_norm(c)
    if len(named) < 2:
        sys.exit("Give at least two colors or --tokens")

    names = list(named)
    rows = []
    print(f"{'text on background':38} ratio   rating    fix (AA 4.5)")
    for fg in names:
        for bg in names:
            if fg == bg:
                continue
            r = contrast(named[fg], named[bg])
            fx = "" if r >= 4.5 else (fix_contrast(named[fg], named[bg]) or "no fix by lightness")
            rows.append((fg, bg, r, fx))
            label = f"{fg} ({named[fg]}) on {bg}" if fg != named[fg] else f"{fg} on {bg}"
            print(f"{label[:38]:38} {r:5.2f}  {rating(r):9} {fx}")

    if a.html:
        cells = []
        head = "".join(f"<th>{html.escape(b)}<br><span style='background:{named[b]}'></span></th>" for b in names)
        for fg in names:
            tds = []
            for bg in names:
                if fg == bg:
                    tds.append("<td class='x'>—</td>")
                    continue
                r = contrast(named[fg], named[bg])
                tds.append(f"<td style='background:{named[bg]};color:{named[fg]}'><b>Aa ก</b><small>{r:.2f} {rating(r)}</small></td>")
            cells.append(f"<tr><th>{html.escape(fg)}</th>{''.join(tds)}</tr>")
        page = f"""<!doctype html><html lang="th"><meta charset="utf-8"><title>Contrast matrix</title>
<link href="https://fonts.googleapis.com/css2?family=Kanit:wght@400;600&family=Montserrat:wght@500;700&display=swap" rel="stylesheet">
<style>body{{font-family:Montserrat,Kanit,sans-serif;background:#F6F5F2;color:#1C1E21;padding:32px}}
table{{border-collapse:collapse}}th,td{{border:1px solid #D9D7D1;padding:10px 12px;font-size:13px;text-align:left}}
th span{{display:inline-block;width:40px;height:10px;border:1px solid #0002}}
td b{{display:block;font:600 20px Kanit,sans-serif}}td small{{font-size:11px}}td.x{{background:#EEE}}</style>
<h1 style="font:600 28px Kanit">Contrast matrix</h1><p>Rows = text color, columns = background. AA ≥ 4.5, AA-large ≥ 3, AAA ≥ 7.</p>
<table><tr><th>text \\ bg</th>{head}</tr>{''.join(cells)}</table></html>"""
        with open(a.html, "w", encoding="utf-8") as f:
            f.write(page)
        print(f"\nWrote {a.html}")


if __name__ == "__main__":
    main()
