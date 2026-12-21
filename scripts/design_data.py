# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Shared design data and color helpers for the Universal UX/UI Design scripts."""
import colorsys
import re

FONTS = {
    "thai": "'Kanit', 'Montserrat', system-ui, sans-serif",
    "sans": "'Montserrat', 'Kanit', system-ui, sans-serif",
    "google": "https://fonts.googleapis.com/css2?family=Kanit:wght@300;400;500;600;700&family=Montserrat:wght@400;500;600;700;800&display=swap",
}

# bg, surface, text, muted, accent, on_accent
PALETTES = {
    "saas":       ("#F6F5F2", "#FFFFFF", "#1C1E21", "#5B6168", "#1F6F5C", "#FFFFFF"),
    "fintech":    ("#F4F6F8", "#FFFFFF", "#13202E", "#52606D", "#0B5FA5", "#FFFFFF"),
    "fashion":    ("#FAF7F2", "#FFFFFF", "#1A1714", "#6B635A", "#B0412E", "#FFFFFF"),
    "food":       ("#FBF4EA", "#FFFDF8", "#2A1D14", "#7A6455", "#B8481A", "#FFFFFF"),
    "wellness":   ("#F3F6F1", "#FFFFFF", "#1E2A22", "#5C6B60", "#3E7C59", "#FFFFFF"),
    "education":  ("#FFF9EE", "#FFFFFF", "#1F2333", "#5A5F73", "#F2A900", "#1F2333"),
    "portfolio":  ("#F2F2EE", "#FFFFFF", "#0F0F0F", "#555555", "#FF4F1F", "#0F0F0F"),
    "dashboard":  ("#0F1216", "#171B21", "#E6E8EB", "#9AA3AD", "#4FD1A5", "#0F1216"),
    "luxury":     ("#F7F4EF", "#FFFFFF", "#1B1916", "#6E675E", "#8C6A3C", "#FFFFFF"),
    "thai":       ("#F8F1E4", "#FFFCF5", "#2B1A12", "#6F5A4A", "#9E2B25", "#FFFFFF"),
    "community":  ("#FFFFFF", "#F5F5F7", "#16161A", "#5F6068", "#2E5BFF", "#FFFFFF"),
    "devtool":    ("#0D0F0C", "#151913", "#D8E6D0", "#8FA389", "#B5F23D", "#0D0F0C"),
}

# radius (sm, md, lg), shadow, border width, type scale ratio, motion ms, easing
STYLES = {
    "swiss":      ((0, 2, 2), "none", 1, 1.5, 180, "cubic-bezier(.2,0,0,1)"),
    "editorial":  ((0, 0, 0), "none", 1, 1.414, 200, "cubic-bezier(.2,0,0,1)"),
    "brutalist":  ((0, 0, 0), "4px 4px 0 {text}", 2, 1.5, 120, "steps(2)"),
    "organic":    ((12, 20, 28), "0 8px 24px {shadow}", 1, 1.25, 240, "cubic-bezier(.3,.7,.4,1)"),
    "retro-tech": ((0, 2, 4), "none", 1, 1.25, 120, "linear"),
    "luxury":     ((0, 2, 4), "0 1px 2px {shadow}", 1, 1.333, 360, "cubic-bezier(.4,0,.2,1)"),
    "playful":    ((12, 16, 20), "3px 3px 0 {accent}", 2, 1.333, 220, "cubic-bezier(.34,1.3,.64,1)"),
    "industrial": ((4, 6, 8), "0 1px 2px {shadow}", 1, 1.2, 150, "cubic-bezier(.2,0,0,1)"),
    "cultural":   ((0, 4, 8), "0 2px 8px {shadow}", 1, 1.333, 220, "cubic-bezier(.2,0,0,1)"),
}

SEMANTIC = {"success": "#1E7A46", "warning": "#8A5A00", "danger": "#B3261E", "info": "#1D5FA8"}


def hex_norm(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"bad color: {h}")
    return "#" + h.upper()


def rgb(h):
    h = hex_norm(h)[1:]
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def to_hex(r, g, b):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(x * 255))) for x in (r, g, b))


def luminance(h):
    def ch(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def hls(h):
    return colorsys.rgb_to_hls(*rgb(h))


def from_hls(hh, l, s):
    return to_hex(*colorsys.hls_to_rgb(hh % 1, max(0, min(1, l)), max(0, min(1, s))))


def fix_contrast(fg, bg, target=4.5):
    """Move fg lightness away from bg until contrast >= target. Returns new hex or None."""
    if contrast(fg, bg) >= target:
        return hex_norm(fg)
    h, l, s = hls(fg)
    darker = luminance(bg) > 0.18
    for i in range(1, 101):
        nl = l - i / 100 if darker else l + i / 100
        if not 0 <= nl <= 1:
            break
        c = from_hls(h, nl, s)
        if contrast(c, bg) >= target:
            return c
    return None


def mix(a, b, t):
    ra, rb = rgb(a), rgb(b)
    return to_hex(*(x + (y - x) * t for x, y in zip(ra, rb)))


def neutral_ramp(bg, text):
    """10-step ramp from bg to text."""
    return {str(k): mix(bg, text, t) for k, t in zip(
        (50, 100, 200, 300, 400, 500, 600, 700, 800, 900),
        (0.03, 0.07, 0.14, 0.25, 0.38, 0.52, 0.64, 0.76, 0.87, 0.95))}


def accent_ramp(accent):
    h, l, s = hls(accent)
    out = {}
    for k, nl in zip((50, 100, 200, 300, 400, 500, 600, 700, 800, 900),
                     (0.96, 0.91, 0.82, 0.70, 0.58, l, l * 0.85, l * 0.7, l * 0.55, l * 0.4)):
        out[str(k)] = hex_norm(accent) if k == 500 else from_hls(h, nl, s)
    return out


def build_tokens(palette, style, base=16):
    bg, surface, text, muted, accent, on_accent = palette
    radius, shadow, bw, ratio, ms, ease = STYLES[style]
    shadow_col = "rgba(%d,%d,%d,.10)" % tuple(round(x * 255) for x in rgb(mix(bg, text, .8)))
    shadow = shadow.format(text=text, accent=accent, shadow=shadow_col)
    sizes = {}
    names = ["xs", "sm", "base", "md", "lg", "xl", "2xl", "3xl", "4xl"]
    for i, n in enumerate(names):
        sizes[n] = round(base * ratio ** (i - 2) / 16, 3)
    muted_fixed = fix_contrast(muted, bg) or muted
    t = {
        "color": {
            "bg": bg, "surface": surface, "text": text, "muted": muted_fixed,
            "accent": accent, "on-accent": on_accent,
            "border": mix(bg, text, 0.16),
            **SEMANTIC,
            "neutral": neutral_ramp(bg, text),
            "accent-scale": accent_ramp(accent),
        },
        "font": {"thai": FONTS["thai"], "sans": FONTS["sans"]},
        "font-size": {k: f"{v}rem" for k, v in sizes.items()},
        "line-height": {"thai-body": 1.75, "latin-body": 1.6, "thai-heading": 1.25, "latin-heading": 1.1},
        "space": {str(i): f"{i * 4}px" for i in (0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24)},
        "radius": {"sm": f"{radius[0]}px", "md": f"{radius[1]}px", "lg": f"{radius[2]}px", "full": "9999px"},
        "shadow": {"md": shadow},
        "border-width": f"{bw}px",
        "motion": {"fast": f"{ms}ms", "slow": f"{int(ms * 1.6)}ms", "ease": ease},
        "breakpoint": {"sm": "640px", "md": "768px", "lg": "1024px", "xl": "1280px", "2xl": "1536px"},
    }
    return t
