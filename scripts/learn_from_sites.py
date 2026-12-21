#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Learn design patterns from many professional websites (hundreds to 1,000+).

Usage:
  python3 learn_from_sites.py ../references/pro-sites.txt -o ../references/learned -j 8
  python3 learn_from_sites.py urls.txt --limit 1000 -o learned
  python3 learn_from_sites.py --rebuild -o learned        # re-aggregate cached sites only

Input: a text file with one URL per line (# comments allowed; a category can follow the URL
after a tab or " | ", e.g. "https://linear.app | saas").

For each site it runs extract_design.extract() (no screenshots), caches the result in
<out>/sites/<host>.json (so it can resume and skip done sites), and scores AI-look tells.
Then it aggregates everything into:
  <out>/learned-patterns.md   human-readable pattern library (read by the skill)
  <out>/learned-patterns.json raw statistics
Patterns learned: type scale ratio, base font size, body line height, letter spacing,
font families and pairings, weight usage, radius distribution, shadow usage, spacing base
(4/8 px), accent hue distribution, neutral tint, dark vs light share, gradient/blur/purple
rates, breakpoints, layout (grid vs flex), per category.
Sites that look AI-made (score >= 40) are excluded from the "professional" stats.
"""
import argparse
import colorsys
import json
import math
import os
import re
import statistics as st
import sys
import urllib.parse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_design import extract  # noqa: E402
from design_data import contrast, hls, luminance  # noqa: E402

GENERIC = {"inherit", "initial", "unset", "sans-serif", "serif", "monospace", "system-ui", "-apple-system",
           "blinkmacsystemfont", "helvetica", "arial", "segoe ui", "var", "ui-sans-serif", "ui-monospace"}


def host(u):
    if os.path.exists(u):
        name = os.path.abspath(u)
    else:
        pr = urllib.parse.urlparse(u if "://" in u else "https://" + u)
        name = (pr.netloc.replace("www.", "") + pr.path.rstrip("/")) or u
    return re.sub(r"[^\w.-]+", "_", name).strip("_")


def read_list(path):
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = re.split(r"\t|\s\|\s", line)
        out.append((parts[0].strip(), parts[1].strip().lower() if len(parts) > 1 else "uncategorized"))
    return out


def px(v, base=16):
    m = re.match(r"^\s*(-?\d*\.?\d+)(px|rem|em)?\s*$", str(v))
    if not m:
        return None
    n = float(m.group(1))
    return n * base if m.group(2) in ("rem", "em") else n if m.group(2) == "px" else None


def ai_tells(t):
    score = 0
    cols = [c for c, _ in t["colors"]]
    purple = sum(1 for c in cols[:10] if 0.70 <= hls(c)[0] <= 0.80 and hls(c)[2] > .35)
    score += 15 if purple else 0
    score += 10 if t["gradients"] > 6 else 0
    score += 8 if t["backdrop_blur"] > 2 else 0
    fam = [f.lower() for f, _ in t["font_families"][:2]]
    score += 10 if fam and fam[0] in ("inter", "poppins", "roboto") else 0
    return score, bool(purple)


def summarize(url, cat, t):
    sizes = sorted({round(p) for s, _ in t["font_sizes"] if (p := px(s)) and 10 <= p <= 120})
    ratios = [b / a for a, b in zip(sizes, sizes[1:]) if 1.05 < b / a < 1.8]
    b = t.get("base", {})
    blh = b.get("line-height", "")
    lhs = [float(blh)] if re.fullmatch(r"\d*\.?\d+", blh or "") and 1 <= float(blh) <= 2.4 else \
          [float(v) for v, _ in t["line_heights"] if re.fullmatch(r"\d*\.?\d+", v) and 1.3 <= float(v) <= 2.2]
    radii = [p for v, n in t["border_radius"] for p in [px(v.split()[0])] * n if p is not None and p < 100]
    spaces = [p for v, n in t["spacing"] for p in [px(v)] * n if p and p > 0]
    fams = [f.strip("'\"") for f, _ in t["font_families"] if f.strip("'\"").lower() not in GENERIC][:3]
    cols = [c for c, _ in t["colors"]]
    sat = [c for c in cols if hls(c)[2] > .35 and .2 < hls(c)[1] < .8]
    bg = b.get("background-color") or "#ffffff"
    bg_known = bool(b.get("background-color"))
    txt = b.get("color") or max([c for c, _ in t["text_colors"]] or ["#111111"], key=lambda c: contrast(c, bg))
    score, purple = ai_tells(t)
    return {
        "url": url, "category": cat, "ai_score": score, "purple": purple,
        "fonts": fams, "base_size": next((p for s, _ in t["font_sizes"] if (p := px(s)) and 14 <= p <= 20), None),
        "scale_ratio": round(st.median(ratios), 3) if ratios else None,
        "sizes": sizes, "line_height": round(st.median(lhs), 2) if lhs else None,
        "weights": [w for w, _ in t["font_weights"]][:5],
        "radius_median": st.median(radii) if radii else None, "radii": sorted(set(radii))[:8],
        "shadows": sum(n for _, n in t["box_shadows"]),
        "spacing_base": 8 if spaces and sum(1 for s in spaces if s % 8 == 0) / len(spaces) > .6 else 4 if spaces and sum(1 for s in spaces if s % 4 == 0) / len(spaces) > .7 else None,
        "accent": sat[0] if sat else None, "accent_hue": round(hls(sat[0])[0] * 360) if sat else None,
        "bg": bg, "text": txt, "base_known": bool(b.get("color")), "bg_known": bg_known, "dark": luminance(bg) < .2, "text_contrast": round(contrast(txt, bg), 2),
        "gradients": t["gradients"], "blur": t["backdrop_blur"], "grid": t["uses_grid"], "flex": t["uses_flex"],
        "breakpoints": t["breakpoints"], "n_colors": t.get("n_unique_colors", len(cols)),
    }


def process(url, cat, cache):
    f = os.path.join(cache, host(url) + ".json")
    if os.path.exists(f):
        return json.load(open(f, encoding="utf-8")), "cached"
    _, _, t, _, _ = extract(url, None)
    s = summarize(url, cat, t)
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(s, fh, ensure_ascii=False)
    return s, "new"


def pct(n, d):
    return f"{100 * n / d:.0f}%" if d else "—"


def dist(vals, fmt="{:.0f}"):
    vals = [v for v in vals if v is not None]
    if not vals:
        return "—"
    q = st.quantiles(vals, n=4) if len(vals) > 3 else [min(vals), st.median(vals), max(vals)]
    return f"median {fmt.format(st.median(vals))} (middle half {fmt.format(q[0])}–{fmt.format(q[-1])}, n={len(vals)})"


def hue_name(h):
    names = [(15, "red"), (45, "orange"), (65, "yellow"), (160, "green"), (195, "teal/cyan"),
             (250, "blue"), (290, "purple"), (335, "magenta/pink"), (361, "red")]
    return next(n for lim, n in names if h < lim)


def aggregate(rows, out):
    pro = [r for r in rows if r["ai_score"] < 40]
    n = len(pro)
    cats = defaultdict(list)
    for r in pro:
        cats[r["category"]].append(r)
    fonts = Counter(f for r in pro for f in r["fonts"][:2])
    pairs = Counter(" + ".join(r["fonts"][:2]) for r in pro if len(r["fonts"]) >= 2)
    hues = Counter(hue_name(r["accent_hue"]) for r in pro if r["accent_hue"] is not None)
    radius_buckets = Counter(("0 (sharp)" if r["radius_median"] == 0 else "1–4" if r["radius_median"] <= 4 else
                              "5–8" if r["radius_median"] <= 8 else "9–16" if r["radius_median"] <= 16 else "17+")
                             for r in pro if r["radius_median"] is not None)
    bps = Counter(b for r in pro for b in r["breakpoints"])
    stats = {
        "sites_total": len(rows), "sites_professional": n,
        "fonts": fonts.most_common(30), "pairs": pairs.most_common(20), "accent_hues": hues.most_common(),
        "radius": radius_buckets.most_common(), "breakpoints": bps.most_common(10),
    }
    L = ["# Learned patterns from professional websites", "",
         f"Generated by `learn_from_sites.py` from **{len(rows)} sites**; **{n}** passed the AI-look filter and are used below.",
         "Use these as evidence of what professional sites actually do. They are tendencies, not rules: the chosen direction still decides.", "",
         "## Typography",
         f"- Base body size: {dist([r['base_size'] for r in pro], '{:.0f}px')}",
         f"- Ratio between neighbouring font sizes: {dist([r['scale_ratio'] for r in pro], '{:.2f}')} (all sizes in CSS, so finer than a heading scale)",
         f"- Body line height (body rule, else ≥1.3 values): {dist([r['line_height'] for r in pro], '{:.2f}')}",
         f"- Number of distinct font sizes: {dist([len(r['sizes']) for r in pro])}",
         "- Most used families: " + ", ".join(f"{f} ({c})" for f, c in fonts.most_common(15)),
         "- Common pairings: " + ", ".join(f"{p} ({c})" for p, c in pairs.most_common(10)), "",
         "## Color",
         (lambda k: f"- Dark-background sites (body background set in CSS): {pct(sum(r['dark'] for r in k), len(k))} of {len(k)}")([r for r in pro if r.get('bg_known')]),
         f"- Body text contrast (sites with body colors set in CSS): {dist([r['text_contrast'] for r in pro if r.get('base_known')], '{:.1f}:1')}",
         f"- Distinct colors in CSS: {dist([r['n_colors'] for r in pro])}",
         "- Accent hue families: " + ", ".join(f"{h} {pct(c, sum(hues.values()))}" for h, c in hues.most_common()),
         f"- Sites whose main accent is purple/violet: {pct(sum(r['purple'] for r in pro), n)} (all sites: {pct(sum(r['purple'] for r in rows), len(rows))})",
         f"- Gradients defined in CSS (>6; includes unused framework rules): {pct(sum(r['gradients'] > 6 for r in pro), n)}", "",
         "## Shape, depth, space",
         "- Typical corner radius: " + ", ".join(f"{b} px {pct(c, sum(radius_buckets.values()))}" for b, c in radius_buckets.most_common()),
         f"- Sites with no box-shadow: {pct(sum(r['shadows'] == 0 for r in pro), n)}",
         f"- Backdrop blur defined in CSS (often menus/modals only): {pct(sum(r['blur'] > 0 for r in pro), n)}",
         f"- Spacing on an 8 px grid: {pct(sum(r['spacing_base'] == 8 for r in pro), n)}, 4 px grid: {pct(sum(r['spacing_base'] == 4 for r in pro), n)}",
         f"- CSS grid in use: {pct(sum(r['grid'] > 0 for r in pro), n)}",
         "- Common breakpoints: " + ", ".join(f"{b} ({c})" for b, c in bps.most_common(8)), ""]
    if len(cats) > 1:
        L += ["## By category", "", "| Category | Sites | Scale ratio | Line height | Radius | Dark | Top fonts |", "|---|---|---|---|---|---|---|"]
        for c, rs in sorted(cats.items(), key=lambda x: -len(x[1])):
            def med(k, fmt):
                v = [r[k] for r in rs if r[k] is not None]
                return fmt.format(st.median(v)) if v else "—"
            tf = ", ".join(f for f, _ in Counter(f for r in rs for f in r["fonts"][:1]).most_common(3))
            L.append(f"| {c} | {len(rs)} | {med('scale_ratio', '{:.2f}')} | {med('line_height', '{:.2f}')} | "
                     f"{med('radius_median', '{:.0f}px')} | {pct(sum(r['dark'] for r in rs if r.get('bg_known')), sum(1 for r in rs if r.get('bg_known')))} | {tf} |")
        L.append("")
    L += ["## How the skill uses this",
          "- Step 3 (design system): start from the category's median scale ratio, line height and radius, then push in the chosen direction.",
          "- Step 5 (anti-AI): if a choice is rare among professional sites here (e.g. purple accent, heavy blur), it needs a reason.",
          "- Fonts stay Kanit + Montserrat; the family list shows what pairings look like in professional work."]
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "learned-patterns.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    with open(os.path.join(out, "learned-patterns.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=1, ensure_ascii=False)
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("list", nargs="?")
    ap.add_argument("-o", "--out", default="learned")
    ap.add_argument("-j", "--jobs", type=int, default=6)
    ap.add_argument("--limit", type=int, default=1000)
    ap.add_argument("--rebuild", action="store_true")
    a = ap.parse_args()
    cache = os.path.join(a.out, "sites")
    os.makedirs(cache, exist_ok=True)

    if not a.rebuild:
        if not a.list:
            sys.exit("Give a URL list file (or --rebuild)")
        items = read_list(a.list)[: a.limit]
        print(f"Learning from {len(items)} sites with {a.jobs} workers ...", file=sys.stderr)
        ok = fail = 0
        with ThreadPoolExecutor(a.jobs) as ex:
            futs = {ex.submit(process, u, c, cache): u for u, c in items}
            for i, fu in enumerate(as_completed(futs), 1):
                u = futs[fu]
                try:
                    fu.result()
                    ok += 1
                except Exception as e:
                    fail += 1
                    print(f"  ! {u}: {str(e)[:80]}", file=sys.stderr)
                if i % 25 == 0 or i == len(items):
                    print(f"  {i}/{len(items)} done ({ok} ok, {fail} failed)", file=sys.stderr)

    rows = [json.load(open(os.path.join(cache, f), encoding="utf-8")) for f in os.listdir(cache) if f.endswith(".json")]
    if not rows:
        sys.exit("No sites learned.")
    print(aggregate(rows, a.out))
    print(f"\nWrote {a.out}/learned-patterns.md ({len(rows)} sites)", file=sys.stderr)


if __name__ == "__main__":
    main()
