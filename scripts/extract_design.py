#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Pull the design system out of a live website (or a local HTML file).

Usage:
  python3 extract_design.py <url-or-file> [-o design.md] [--json tokens.json] [--screenshot shot.png]

What it does:
  1. Downloads the page HTML and every linked stylesheet (+ @import) and inline <style>.
  2. Extracts: CSS variables, color palette ranked by use, font families and Google Fonts,
     font sizes, font weights, line heights, letter spacing, border radii, shadows,
     spacing values, transitions/easing, breakpoints, page structure (landmarks, headings,
     buttons, forms, images) and the page title/meta.
  3. Writes a DESIGN.md (tokens + structure summary) and optional JSON.
  4. --screenshot uses Playwright if installed (pip install playwright && playwright install chromium);
     it also reads computed styles of key elements (body, h1-h3, a, button) for accuracy.

Use the result as a reference to learn from, not to clone: re-express it in your own
direction and keep the house fonts (Kanit + Montserrat) unless the person asks otherwise.
Standard library only (Playwright optional).
"""
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter
from html.parser import HTMLParser

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"


def _ssl_context():
    import ssl
    try:
        import certifi  # pip install certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


_CTX = None


def fetch(url, timeout=20):
    """Download text. Uses certifi if installed; on macOS certificate errors falls back to the
    system curl (which uses the Mac keychain), so python.org installs work without extra setup."""
    global _CTX
    if os.path.exists(url):
        return open(url, encoding="utf-8", errors="ignore").read()
    if _CTX is None:
        _CTX = _ssl_context()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=_CTX) as r:
            raw = r.read()
            cs = r.headers.get_content_charset() or "utf-8"
        return raw.decode(cs, errors="ignore")
    except Exception as e:
        if "CERTIFICATE_VERIFY_FAILED" not in str(e) and "SSL" not in str(e):
            raise
        import shutil
        import subprocess
        curl = shutil.which("curl")
        if not curl:
            raise
        r = subprocess.run([curl, "-sSL", "--compressed", "-m", str(timeout), "-A", UA, url],
                           capture_output=True)
        if r.returncode != 0:
            raise RuntimeError(f"curl failed: {r.stderr.decode(errors='ignore')[:120]}")
        return r.stdout.decode("utf-8", errors="ignore")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.css_links, self.styles, self.inline = [], [], []
        self.tags = Counter()
        self.headings = []
        self.buttons = []
        self.title = ""
        self.meta = {}
        self._in = None
        self._buf = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags[tag] += 1
        if tag == "link" and "stylesheet" in (a.get("rel") or "") and a.get("href"):
            self.css_links.append(a["href"])
        if a.get("style"):
            self.inline.append(a["style"])
        if tag == "meta" and a.get("name") in ("description", "theme-color"):
            self.meta[a["name"]] = a.get("content", "")
        if tag in ("style", "title", "h1", "h2", "h3", "button"):
            self._in, self._buf = tag, ""

    def handle_data(self, data):
        if self._in:
            self._buf += data

    def handle_endtag(self, tag):
        if tag == self._in:
            t = " ".join(self._buf.split())
            if tag == "style":
                self.styles.append(self._buf)
            elif tag == "title":
                self.title = t
            elif tag == "button":
                if t:
                    self.buttons.append(t[:40])
            elif t:
                self.headings.append((tag, t[:90]))
            self._in = None


def gather_css(base, parser, depth=0):
    css = list(parser.styles) + [f"x{{{s}}}" for s in parser.inline]
    seen = set()

    def load(href, d):
        url = urllib.parse.urljoin(base, href)
        if url in seen or d > 2:
            return
        seen.add(url)
        try:
            text = fetch(url)
        except Exception as e:
            print(f"  ! could not load {url}: {e}", file=sys.stderr)
            return
        css.append(text)
        for imp in re.findall(r"@import\s+(?:url\()?['\"]?([^'\")\s;]+)", text):
            load(urllib.parse.urljoin(url, imp), d + 1)

    for href in parser.css_links:
        load(href, 0)
    for s in parser.styles:
        for imp in re.findall(r"@import\s+(?:url\()?['\"]?([^'\")\s;]+)", s):
            load(imp, 1)
    return "\n".join(css), sorted(seen)


def norm_color(c):
    c = c.strip().lower()
    m = re.fullmatch(r"#([0-9a-f]{3})", c)
    if m:
        return "#" + "".join(ch * 2 for ch in m.group(1))
    m = re.fullmatch(r"#([0-9a-f]{6})([0-9a-f]{2})?", c)
    if m:
        return "#" + m.group(1)
    m = re.fullmatch(r"rgba?\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)(?:[\s,/]+([\d.]+%?))?\s*\)", c)
    if m:
        a = m.group(4)
        if a and a.endswith("%"):
            a = float(a[:-1]) / 100
        if a is not None and float(a) < 0.15:
            return None
        return "#%02x%02x%02x" % tuple(min(255, int(x)) for x in m.group(1, 2, 3))
    return None


def analyze(css):
    out = {}
    # CSS variables
    vars_ = {}
    for name, val in re.findall(r"(--[\w-]+)\s*:\s*([^;}{]+)", css):
        vars_.setdefault(name.strip(), val.strip()[:80])
    out["css_variables"] = dict(list(vars_.items())[:150])

    colors = Counter()
    for raw in re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)", css):
        c = norm_color(raw)
        if c:
            colors[c] += 1
    out["colors"] = colors.most_common(24)
    out["n_unique_colors"] = len(colors)
    # base styles from body/html/:root rules (what most text actually uses)
    base = {}
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        sels = [x.strip() for x in sel.split(",")]
        if not any(x in ("body", "html", ":root", "html body") for x in sels):
            continue
        for prop in ("color", "background-color", "background", "font-family", "font-size", "line-height"):
            m = re.search(r"(?:^|;|\s)" + prop + r"\s*:\s*([^;]+)", body)
            if m and prop not in base:
                v = m.group(1).strip()
                if prop in ("color", "background-color", "background"):
                    c = re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)", v)
                    v = norm_color(c.group(0)) if c else None
                    if not v:
                        continue
                    prop = "background-color" if prop == "background" else prop
                    if prop in base:
                        continue
                base[prop] = v
    out["base"] = base

    bg = Counter(norm_color(c) for c in re.findall(r"background(?:-color)?\s*:\s*(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\))", css))
    fg = Counter(norm_color(c) for c in re.findall(r"(?<![\w-])color\s*:\s*(#[0-9a-fA-F]{3,8}|rgba?\([^)]*\))", css))
    bg.pop(None, None)
    fg.pop(None, None)
    out["background_colors"] = bg.most_common(8)
    out["text_colors"] = fg.most_common(8)

    fams = Counter()
    for v in re.findall(r"font-family\s*:\s*([^;}{]+)", css):
        first = v.split(",")[0].strip().strip("'\"")
        if not first.startswith("var(") and ":" not in first and len(first) < 60:
            fams[first] += 1
    out["font_families"] = fams.most_common(10)
    gf = set()
    for m in re.findall(r"fonts\.googleapis\.com/css2?\?([^'\")\s]+)", css):
        for fam in re.findall(r"family=([^&:;]+)", m):
            gf.add(urllib.parse.unquote_plus(fam))
    out["google_fonts"] = sorted(gf)
    out["font_faces"] = sorted(set(f.strip("'\" ") for f in re.findall(r"@font-face\s*{[^}]*font-family\s*:\s*([^;]+)", css)))[:15]

    def top(prop, n=12, pat=r"[^;}{]+"):
        c = Counter(v.strip() for v in re.findall(prop + r"\s*:\s*(" + pat + ")", css))
        return c.most_common(n)

    out["font_sizes"] = top(r"font-size", 14)
    out["font_weights"] = top(r"font-weight", 8)
    out["line_heights"] = top(r"line-height", 8)
    out["letter_spacing"] = top(r"letter-spacing", 8)
    out["border_radius"] = top(r"border-radius", 10)
    out["box_shadows"] = top(r"box-shadow", 8)
    sp = Counter()
    for v in re.findall(r"(?:margin|padding|gap)(?:-[a-z]+)?\s*:\s*([^;}{]+)", css):
        for tok in v.split():
            if re.fullmatch(r"-?\d*\.?\d+(px|rem|em)", tok):
                sp[tok] += 1
    out["spacing"] = sp.most_common(16)
    out["transitions"] = top(r"transition", 6)
    eas = Counter(re.findall(r"cubic-bezier\([^)]*\)|ease-in-out|ease-out|ease-in|linear", css))
    out["easing"] = eas.most_common(6)
    bps = Counter(re.findall(r"@media[^{]*?(?:min|max)-width\s*:\s*(\d+(?:\.\d+)?(?:px|em|rem))", css))
    out["breakpoints"] = sorted(bps, key=lambda x: float(re.sub(r"[a-z]+", "", x)))
    out["uses_grid"] = css.count("display:grid") + css.count("display: grid")
    out["uses_flex"] = css.count("display:flex") + css.count("display: flex")
    out["backdrop_blur"] = len(re.findall(r"backdrop-filter", css))
    out["gradients"] = len(re.findall(r"(?:linear|radial|conic)-gradient", css))
    return out


def computed_styles(url, shot):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("  (Playwright not installed: skipping screenshot/computed styles)", file=sys.stderr)
        return None
    target = url if re.match(r"https?://", url) else "file://" + os.path.abspath(url)
    js = """() => {
      const pick = s => { const e = document.querySelector(s); if (!e) return null;
        const c = getComputedStyle(e);
        return {font: c.fontFamily, size: c.fontSize, weight: c.fontWeight, lh: c.lineHeight,
                ls: c.letterSpacing, color: c.color, bg: c.backgroundColor, radius: c.borderRadius,
                pad: c.padding, shadow: c.boxShadow}; };
      const o = {}; for (const s of ['body','h1','h2','h3','p','a','button','input','nav','header','footer'])
        o[s] = pick(s); return o; }"""
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1440, "height": 900})
        pg.goto(target, wait_until="networkidle", timeout=45000)
        data = pg.evaluate(js)
        if shot:
            pg.screenshot(path=shot, full_page=True)
            pg.set_viewport_size({"width": 390, "height": 844})
            root, ext = os.path.splitext(shot)
            pg.screenshot(path=f"{root}-mobile{ext}", full_page=True)
        b.close()
    return data


def fmt(pairs):
    return ", ".join(f"`{k}` ×{v}" for k, v in pairs) or "—"


def write_md(src, page, d, comp, css_files):
    L = [f"# DESIGN.md — extracted from {src}", ""]
    L += [f"Title: {page.title or '—'}", f"Description: {page.meta.get('description', '—')}",
          f"Theme color: {page.meta.get('theme-color', '—')}", f"Stylesheets read: {len(css_files)}", ""]
    L += ["## Color", f"- Palette by frequency: {fmt(d['colors'][:16])}",
          f"- Backgrounds: {fmt(d['background_colors'])}", f"- Text: {fmt(d['text_colors'])}",
          f"- Gradients used: {d['gradients']} · backdrop blur: {d['backdrop_blur']}", ""]
    L += ["## Typography", f"- Families: {fmt(d['font_families'])}",
          f"- Google Fonts: {', '.join(d['google_fonts']) or '—'}",
          f"- @font-face: {', '.join(d['font_faces']) or '—'}",
          f"- Sizes: {fmt(d['font_sizes'])}", f"- Weights: {fmt(d['font_weights'])}",
          f"- Line heights: {fmt(d['line_heights'])}", f"- Letter spacing: {fmt(d['letter_spacing'])}", ""]
    L += ["## Shape, depth, space, motion", f"- Radius: {fmt(d['border_radius'])}",
          f"- Shadows: {fmt(d['box_shadows'])}", f"- Spacing: {fmt(d['spacing'])}",
          f"- Transitions: {fmt(d['transitions'])}", f"- Easing: {fmt(d['easing'])}",
          f"- Breakpoints: {', '.join(d['breakpoints']) or '—'}",
          f"- Layout: grid ×{d['uses_grid']}, flex ×{d['uses_flex']}", ""]
    if d["css_variables"]:
        L += ["## CSS variables (first 60)", "```css", ":root {"]
        L += [f"  {k}: {v};" for k, v in list(d["css_variables"].items())[:60]]
        L += ["}", "```", ""]
    L += ["## Structure",
          "- Landmarks: " + ", ".join(f"{t}×{page.tags[t]}" for t in ("header", "nav", "main", "section", "article", "aside", "footer", "form", "img", "svg", "button", "input") if page.tags[t]),
          "- Headings:"]
    L += [f"  - {t.upper()}: {x}" for t, x in page.headings[:25]]
    L += [f"- Buttons: {', '.join(dict.fromkeys(page.buttons)) or '—'}", ""]
    if comp:
        L += ["## Computed styles (rendered, 1440 px)", "```json", json.dumps(comp, indent=1, ensure_ascii=False), "```", ""]
    L += ["## How to use this",
          "Read it as a reference: note what makes it work (hierarchy, rhythm, palette ratio, signature details).",
          "Then re-express it in your own direction with the house fonts and run anti_slop_check.py on the result.",
          "Do not copy logos, brand names, images or text."]
    return "\n".join(L)


def extract(source, screenshot=None):
    """Return (src, page, tokens, computed, css_files). Raises on fetch failure."""
    src = source
    if not os.path.exists(src) and not re.match(r"https?://", src):
        src = "https://" + src
    print(f"Fetching {src} ...", file=sys.stderr)
    html = fetch(src)
    page = PageParser()
    page.feed(html)
    base = src if re.match(r"https?://", src) else "file://" + os.path.abspath(src)
    css, files = gather_css(base, page)
    d = analyze(css + "\n" + "\n".join(page.css_links))
    comp = computed_styles(src, screenshot) if screenshot is not None or os.environ.get("EXTRACT_COMPUTED") else None
    return src, page, d, comp, files


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("-o", "--out", default="DESIGN.md")
    ap.add_argument("--json")
    ap.add_argument("--screenshot")
    a = ap.parse_args()

    try:
        src, page, d, comp, files = extract(a.source, a.screenshot)
    except Exception as e:
        sys.exit(f"Could not fetch page: {e}\n(If the site blocks scripts or the network is restricted, save the page as HTML and pass the file.)")
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(write_md(src, page, d, comp, files))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"source": src, "tokens": d, "computed": comp}, f, indent=1, ensure_ascii=False)
    print(f"Wrote {a.out}" + (f" and {a.json}" if a.json else ""), file=sys.stderr)


if __name__ == "__main__":
    main()
