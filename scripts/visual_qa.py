#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Visual + accessibility QA of a page at 4 screen widths (needs Playwright).

Usage:
  python3 visual_qa.py <url-or-html-file> [-o qa] [--widths 360,768,1280,1920] [--no-axe]

Setup once:
  pip install playwright && playwright install chromium
  npm i -g axe-core          # optional; else loaded from CDN

For each width: full-page screenshot, then checks:
  - horizontal overflow (page wider than screen) and the elements causing it
  - clipped text (text cut off by overflow:hidden / fixed height; catches Thai vowel/tone marks cut)
  - Thai line-height too tight (< 1.4 for Thai text)
  - tap targets smaller than 44x44 (24x24 hard minimum) on touch widths
  - text smaller than 12px, images without alt, inputs without labels
  - axe-core WCAG 2.x A/AA scan (once, at 1280)
Writes qa/report.md, qa/report.json and screenshots.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

CHECK_JS = r"""(touch) => {
 const out = {overflow: [], clipped: [], thaiTight: [], smallTargets: [], tinyText: [], noAlt: [], noLabel: []};
 const W = document.documentElement.clientWidth;
 out.pageWidth = document.documentElement.scrollWidth; out.viewport = W;
 const desc = e => { let s = e.tagName.toLowerCase(); if (e.id) s += '#' + e.id;
   if (e.className && typeof e.className === 'string') s += '.' + e.className.trim().split(/\s+/).slice(0,2).join('.');
   const t = (e.innerText || e.getAttribute('aria-label') || e.alt || '').trim().slice(0, 40); return t ? s + ' "' + t + '"' : s; };
 const thai = /[฀-๿]/;
 for (const e of document.querySelectorAll('body *')) {
   const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
   const r = e.getBoundingClientRect(); if (r.width === 0 && r.height === 0) continue;
   if (r.right > W + 1 && out.overflow.length < 15 && cs.position !== 'fixed') out.overflow.push({el: desc(e), right: Math.round(r.right)});
   const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
   if (own) {
     const fs = parseFloat(cs.fontSize);
     if (fs < 12 && out.tinyText.length < 15) out.tinyText.push({el: desc(e), size: fs});
     const clipY = ['hidden','clip'].includes(cs.overflowY) || ['hidden','clip'].includes(cs.overflow);
     const clipX = ['hidden','clip'].includes(cs.overflowX) || ['hidden','clip'].includes(cs.overflow);
     if (((clipY && e.scrollHeight > e.clientHeight + 2) || (clipX && e.scrollWidth > e.clientWidth + 2 && cs.textOverflow !== 'ellipsis')) && out.clipped.length < 15)
       out.clipped.push({el: desc(e)});
     if (thai.test(e.textContent)) {
       const lh = cs.lineHeight === 'normal' ? 1.2 : parseFloat(cs.lineHeight) / fs;
       if (lh < 1.4 && out.thaiTight.length < 15) out.thaiTight.push({el: desc(e), lineHeight: +lh.toFixed(2)});
     }
   }
   if (touch && e.matches('a,button,input,select,textarea,[role=button],[onclick]') && out.smallTargets.length < 20) {
     if (r.width < 44 || r.height < 44) out.smallTargets.push({el: desc(e), w: Math.round(r.width), h: Math.round(r.height), hard: r.width < 24 || r.height < 24});
   }
 }
 for (const i of document.querySelectorAll('img')) if (!i.hasAttribute('alt')) out.noAlt.push(desc(i));
 for (const i of document.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]),select,textarea')) {
   const ok = i.labels?.length || i.getAttribute('aria-label') || i.getAttribute('aria-labelledby') || i.title;
   if (!ok) out.noLabel.push(desc(i));
 }
 return out; }"""


def axe_source():
    try:
        root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        p = os.path.join(root, "axe-core", "axe.min.js")
        if os.path.exists(p):
            return {"path": p}
    except Exception:
        pass
    return {"url": "https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("-o", "--out", default="qa")
    ap.add_argument("--widths", default="360,768,1280,1920")
    ap.add_argument("--no-axe", action="store_true")
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Needs Playwright: pip install playwright && playwright install chromium")

    src = a.source
    target = src if src.startswith(("http://", "https://")) else (
        "file://" + os.path.abspath(src) if os.path.exists(src) else "https://" + src)
    os.makedirs(a.out, exist_ok=True)
    widths = [int(w) for w in a.widths.split(",")]
    results, axe = {}, None
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in widths:
            touch = w < 1024
            ctx = b.new_context(viewport={"width": w, "height": 900}, has_touch=touch, is_mobile=w < 768,
                                device_scale_factor=1)
            pg = ctx.new_page()
            pg.goto(target, wait_until="networkidle", timeout=60000)
            pg.wait_for_timeout(500)
            shot = os.path.join(a.out, f"{w}.png")
            pg.screenshot(path=shot, full_page=True)
            results[w] = pg.evaluate(CHECK_JS, touch)
            if w == 1280 and not a.no_axe:
                try:
                    pg.add_script_tag(**axe_source())
                    axe = pg.evaluate("""async () => { const r = await axe.run(document,
                      {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
                      return r.violations.map(v => ({id: v.id, impact: v.impact, help: v.help, url: v.helpUrl,
                        nodes: v.nodes.slice(0,5).map(n => n.target.join(' ')), count: v.nodes.length})); }""")
                except Exception as e:
                    axe = [{"id": "axe-not-run", "impact": "n/a", "help": str(e)[:200], "nodes": [], "count": 0}]
            ctx.close()
        b.close()

    L = [f"# Visual QA: {src}", ""]
    total = 0
    order = {"critical": 0, "serious": 1, "moderate": 2, "minor": 3}
    if axe is not None:
        L += ["## Accessibility (axe-core, WCAG 2.x A/AA, at 1280px)", ""]
        if not axe:
            L.append("No violations found by axe. (Automated checks find about a third of issues; still review manually.)")
        for v in sorted(axe, key=lambda v: order.get(v["impact"], 9)):
            total += v["count"]
            L.append(f"- **{v['impact']}** `{v['id']}`: {v['help']} (×{v['count']}) {v.get('url', '')}")
            L += [f"  - `{n}`" for n in v["nodes"]]
        L.append("")
    labels = [("overflow", "Horizontal overflow (wider than screen)"), ("clipped", "Clipped text"),
              ("thaiTight", "Thai line-height < 1.4 (marks may collide)"), ("smallTargets", "Tap targets < 44px"),
              ("tinyText", "Text < 12px"), ("noAlt", "Images without alt"), ("noLabel", "Form fields without label")]
    for w in widths:
        r = results[w]
        L += [f"## {w}px  ![{w}]({w}.png)", ""]
        if r["pageWidth"] > r["viewport"] + 1:
            L.append(f"- ⚠ page is {r['pageWidth']}px wide on a {r['viewport']}px screen")
        any_ = False
        for k, title in labels:
            items = r[k]
            if not items:
                continue
            any_ = True
            total += len(items)
            L.append(f"- **{title}** ({len(items)})")
            for it in items[:8]:
                L.append(f"  - {json.dumps(it, ensure_ascii=False)}" if isinstance(it, dict) else f"  - {it}")
        if not any_:
            L.append("- no layout issues found")
        L.append("")
    L.insert(1, f"Total issues: **{total}** across {len(widths)} widths" + (" + axe" if axe is not None else ""))
    with open(os.path.join(a.out, "report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    with open(os.path.join(a.out, "report.json"), "w", encoding="utf-8") as f:
        json.dump({"source": src, "widths": results, "axe": axe}, f, indent=1, ensure_ascii=False)
    print("\n".join(L))
    print(f"\nWrote {a.out}/report.md and screenshots")


if __name__ == "__main__":
    main()
