#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Build a moodboard from several reference sites.

Usage:
  python3 moodboard.py https://site-a.com https://site-b.com https://site-c.com -o moodboard
  python3 moodboard.py a.html b.html --no-shots

For each site: extracts tokens (via extract_design.py) and, if Playwright is installed,
takes desktop + mobile screenshots. Writes moodboard/index.html (palettes, fonts, type
sizes, radii, shadows, screenshots side by side) and moodboard/<n>.json for each site.
Open index.html in a browser. Feed the JSON files to remix_design.py.
"""
import argparse
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_design import extract  # noqa: E402


def esc(x):
    return html.escape(str(x))


def card(i, src, page, d, shot):
    sw = "".join(f"<div class='sw' style='background:{c}' title='{c} ×{n}'><span>{c}</span></div>" for c, n in d["colors"][:12])
    fams = ", ".join(f"{esc(f)}" for f, _ in d["font_families"][:4]) or "—"
    sizes = " · ".join(esc(s) for s, _ in d["font_sizes"][:8]) or "—"
    rad = " · ".join(esc(s) for s, _ in d["border_radius"][:5]) or "—"
    shadows = "<br>".join(esc(s) for s, _ in d["box_shadows"][:3]) or "—"
    heads = "".join(f"<li><b>{t.upper()}</b> {esc(x)}</li>" for t, x in page.headings[:6])
    imgs = ""
    if shot:
        root, ext = os.path.splitext(shot)
        imgs = (f"<div class='shots'><img src='{os.path.basename(shot)}' alt='desktop screenshot of {esc(src)}'>"
                f"<img class='m' src='{os.path.basename(root)}-mobile{ext}' alt='mobile screenshot'></div>")
    flags = []
    if d["gradients"]:
        flags.append(f"{d['gradients']} gradients")
    if d["backdrop_blur"]:
        flags.append(f"{d['backdrop_blur']} backdrop blur")
    return f"""<section class="site">
<header><span class="n">{i:02d}</span><h2>{esc(page.title or src)}</h2><a href="{esc(src)}">{esc(src)}</a></header>
{imgs}
<div class="sws">{sw}</div>
<dl>
<dt>Fonts</dt><dd>{fams}<br><small>Google: {esc(', '.join(d['google_fonts']) or '—')}</small></dd>
<dt>Type sizes</dt><dd>{sizes}</dd>
<dt>Radius</dt><dd>{rad}</dd>
<dt>Shadows</dt><dd><small>{shadows}</small></dd>
<dt>Breakpoints</dt><dd>{esc(', '.join(d['breakpoints']) or '—')}</dd>
<dt>Notes</dt><dd>{esc(', '.join(flags) or 'no gradients/blur')}; grid ×{d['uses_grid']}, flex ×{d['uses_flex']}</dd>
<dt>Headings</dt><dd><ul>{heads or '<li>—</li>'}</ul></dd>
</dl></section>"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sources", nargs="+")
    ap.add_argument("-o", "--out", default="moodboard")
    ap.add_argument("--no-shots", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    cards, all_colors = [], {}
    for i, s in enumerate(a.sources, 1):
        shot = None if a.no_shots else os.path.join(a.out, f"{i:02d}.png")
        try:
            src, page, d, comp, _ = extract(s, shot)
        except Exception as e:
            print(f"! skipped {s}: {e}", file=sys.stderr)
            continue
        if shot and not os.path.exists(shot):
            shot = None
        with open(os.path.join(a.out, f"{i:02d}.json"), "w", encoding="utf-8") as f:
            json.dump({"source": src, "title": page.title, "tokens": d, "computed": comp}, f, indent=1, ensure_ascii=False)
        for c, n in d["colors"][:8]:
            all_colors[c] = all_colors.get(c, 0) + n
        cards.append(card(i, src, page, d, shot))

    if not cards:
        sys.exit("Nothing extracted.")
    common = sorted(all_colors.items(), key=lambda x: -x[1])[:16]
    common_sw = "".join(f"<div class='sw' style='background:{c}'><span>{c}</span></div>" for c, _ in common)
    page = f"""<!doctype html><html lang="th"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Moodboard</title>
<link href="https://fonts.googleapis.com/css2?family=Kanit:wght@300;400;600;700&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">
<style>
:root{{--bg:#F2F0EA;--ink:#1A1A18;--muted:#5E5C56;--line:#D6D3CA}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:400 15px/1.7 Montserrat,Kanit,sans-serif}}
.top{{padding:48px 40px 24px;border-bottom:2px solid var(--ink)}}
.top h1{{font:700 clamp(40px,7vw,96px)/1 Kanit,sans-serif;margin:0;letter-spacing:0}}
.top p{{color:var(--muted);margin:12px 0 0}}
.label{{font:600 11px Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}}
.common{{padding:24px 40px;border-bottom:1px solid var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:0}}
.site{{padding:32px 40px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}}
.site header{{display:grid;grid-template-columns:auto 1fr;column-gap:12px}}
.site .n{{font:700 40px/1 Kanit,sans-serif;grid-row:span 2}}
.site h2{{font:600 20px/1.3 Kanit,sans-serif;margin:0}}.site a{{color:var(--muted);font-size:12px;word-break:break-all}}
.shots{{display:flex;gap:12px;margin:20px 0;align-items:flex-start}}
.shots img{{width:75%;max-height:420px;object-fit:cover;object-position:top;border:1px solid var(--line)}}
.shots img.m{{width:22%}}
.sws{{display:flex;flex-wrap:wrap;margin:16px 0}}
.sw{{width:56px;height:56px;position:relative;border:1px solid #0001}}
.sw span{{position:absolute;bottom:-18px;left:0;font:500 9px Montserrat,sans-serif;color:var(--muted)}}
dl{{display:grid;grid-template-columns:110px 1fr;gap:6px 12px;margin:32px 0 0}}
dt{{font:600 11px Montserrat,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding-top:3px}}
dd{{margin:0}}ul{{margin:0;padding-left:16px}}
</style>
<div class="top"><span class="label">Reference moodboard · {len(cards)} sites</span><h1>Moodboard</h1>
<p>Learn what works here, then re-express it in your own direction. Don't copy logos, names, images or text.</p></div>
<div class="common"><span class="label">Colors across all sites</span><div class="sws">{common_sw}</div></div>
<div class="grid">{''.join(cards)}</div></html>"""
    with open(os.path.join(a.out, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Wrote {a.out}/index.html ({len(cards)} sites)")


if __name__ == "__main__":
    main()
