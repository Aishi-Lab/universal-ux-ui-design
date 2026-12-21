#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Browser tests for the 20 signature micro-interactions (assets/motion/signature.css + signature.js).

Run: python3 tests/test_signature_components.py      (needs Playwright + Chromium)
Each of the 20 is driven in Chromium and checked for state, computed style or created elements,
in normal mode and with reduced motion (where movement must disappear but state must still change).
"""
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = "file://" + os.path.join(ROOT, "assets", "motion", "signature-demo.html")
results = []
IDENT = ("none", "matrix(1, 0, 0, 1, 0, 0)")


def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))


def run(pg, reduced):
    tag = " [reduced]" if reduced else ""
    js = pg.evaluate

    try:  # 1 tilt
        pg.hover("#tilt", position={"x": 200, "y": 15}); pg.wait_for_timeout(200)
        t = js("getComputedStyle(document.getElementById('tilt')).transform")
        check("01 3D tilt follows pointer" + tag, (t not in IDENT) != reduced, t)
        pg.mouse.move(5, 5); pg.wait_for_timeout(500)
        t2 = js("document.getElementById('tilt').style.getPropertyValue('--ry')")
        check("01 3D tilt resets on leave" + tag, t2 in ("", "0deg"), t2)
    except Exception as e:
        check("01 3D tilt (crashed)" + tag, False, str(e)[:160])

    try:  # 2 number pop-in
        js("MI.sig.number(document.getElementById('num'), 12840)")
        js("MI.sig.number(document.getElementById('num'), 12899)")
        new = js("[...document.querySelectorAll('#num span.is-new')].map(s => s.textContent).join('')")
        check("02 number pop-in: only changed digits animate" + tag, new == "99", new)
        check("02 number pop-in: aria-label is the value" + tag, js("document.getElementById('num').getAttribute('aria-label')") == "12,899")
        anim = js("getComputedStyle(document.querySelector('#num span.is-new')).animationName")
        check("02 number pop-in: motion (fade only when reduced)" + tag, anim == ("mi-fade-only" if reduced else "mi-digit-in"), anim)
    except Exception as e:
        check("02 number pop-in (crashed)" + tag, False, str(e)[:160])

    try:  # 3 text swap
        w0 = js("document.getElementById('swap').getBoundingClientRect().width")
        pg.click("#swapBtn"); pg.wait_for_timeout(450)
        txt = js("document.querySelector('#swap span:not(.is-out)').textContent")
        w1 = js("document.getElementById('swap').getBoundingClientRect().width")
        check("03 text swap changes label" + tag, txt == "กำลังบันทึก…", txt)
        check("03 text swap width follows text" + tag, w1 > w0 + 10, f"{w0}->{w1}")
        check("03 text swap removes old label" + tag, js("document.querySelectorAll('#swap .is-out').length") == 0)
        check("03 text swap aria-label" + tag, js("document.getElementById('swap').getAttribute('aria-label')") == "กำลังบันทึก…")
    except Exception as e:
        check("03 text swap (crashed)" + tag, False, str(e)[:160])

    try:  # 4 confetti
        pg.click("#confBtn"); pg.wait_for_timeout(120)
        n = js("document.querySelectorAll('.mi-confetti-piece').length")
        check("04 confetti creates pieces (none when reduced)" + tag, (n == 28) if not reduced else n == 0, str(n))
        pg.wait_for_timeout(1800)
        check("04 confetti cleans up" + tag, js("document.querySelectorAll('.mi-confetti-piece').length") == 0)
    except Exception as e:
        check("04 confetti (crashed)" + tag, False, str(e)[:160])

    try:  # 5 gooey
        check("05 goo filter injected" + tag, js("!!document.querySelector('filter#mi-goo')"))
        pg.click("#goo .mi-goo__toggle"); pg.wait_for_timeout(700)
        ys = js("[...document.querySelectorAll('#goo .mi-goo__item')].map(i => Math.round(i.getBoundingClientRect().top))")
        tg = js("document.querySelector('#goo .mi-goo__toggle').getBoundingClientRect().top")
        check("05 goo items rise above + in order" + tag, all(y < tg for y in ys) and ys == sorted(ys, reverse=True), f"{ys} toggle={tg}")
        check("05 goo aria-expanded + focusable" + tag, js("document.querySelector('#goo .mi-goo__toggle').getAttribute('aria-expanded')") == "true" and js("document.querySelector('#goo .mi-goo__item').tabIndex") == 0)
        pg.click("#goo .mi-goo__toggle"); pg.wait_for_timeout(600)
        check("05 goo closes" + tag, js("document.querySelector('#goo .mi-goo__item').tabIndex") == -1 and float(js("getComputedStyle(document.querySelector('#goo .mi-goo__item')).opacity")) < 0.05)
    except Exception as e:
        check("05 gooey plus (crashed)" + tag, False, str(e)[:160])

    try:  # 6 icon swap
        js("MI.sig.iconSwap(document.getElementById('iconSwap'), 'b')"); pg.wait_for_timeout(350)
        o = js("[...document.querySelectorAll('#iconSwap > svg')].map(s => getComputedStyle(s).opacity)")
        check("06 icon swap shows second icon" + tag, float(o[0]) < 0.05 and float(o[1]) > 0.95, str(o))
        js("MI.sig.iconSwap(document.getElementById('iconSwap'), 'a')"); pg.wait_for_timeout(350)
        check("06 icon swap back" + tag, float(js("getComputedStyle(document.querySelector('#iconSwap > svg')).opacity")) > 0.95)
    except Exception as e:
        check("06 icon swap (crashed)" + tag, False, str(e)[:160])

    try:  # 7 success
        pg.click("#succBtn"); pg.wait_for_timeout(700)
        c = js("getComputedStyle(document.querySelector('#success circle')).strokeDashoffset")
        p = js("getComputedStyle(document.querySelector('#success path')).strokeDashoffset")
        check("07 success check draws circle + tick" + tag, c in ("0", "0px") and p in ("0", "0px"), f"{c} {p}")
    except Exception as e:
        check("07 success check (crashed)" + tag, False, str(e)[:160])

    try:  # 8 avatars
        pg.hover("#avatars span:nth-child(3)"); pg.wait_for_timeout(400)
        t = js("getComputedStyle(document.querySelector('#avatars span:nth-child(3)')).transform")
        tip = js("getComputedStyle(document.querySelector('#avatars span:nth-child(3)'), '::after').opacity")
        check("08 avatar group spreads + lifts" + tag, (t not in IDENT) or reduced, t)
        check("08 avatar name tooltip" + tag, float(tip) > 0.9 and js("getComputedStyle(document.querySelector('#avatars span:nth-child(3)'), '::after').content") == '"Kenji"', tip)
        pg.mouse.move(5, 5)
    except Exception as e:
        check("08 avatar group (crashed)" + tag, False, str(e)[:160])

    try:  # 9 stack
        before = js("[...document.querySelectorAll('#stack > *')].map(c => Math.round(c.getBoundingClientRect().left))")
        pg.hover("#stack"); pg.wait_for_timeout(500)
        after = js("[...document.querySelectorAll('#stack > *')].map(c => Math.round(c.getBoundingClientRect().left))")
        check("09 card stack fans out" + tag, after[2] > before[2] + 20, f"{before}->{after}")
        pg.mouse.move(5, 5); pg.focus("#stack"); pg.wait_for_timeout(500)
        fx = js("Math.round(document.querySelector('#stack > :nth-child(3)').getBoundingClientRect().left)")
        check("09 card stack fans on keyboard focus" + tag, fx > before[2] + 20, str(fx))
        pg.evaluate("document.activeElement.blur()")
    except Exception as e:
        check("09 card stack (crashed)" + tag, False, str(e)[:160])

    try:  # 10 error
        pg.click("#errBtn"); pg.wait_for_timeout(60)
        check("10 error: aria-invalid + message" + tag, js("document.getElementById('errInput').getAttribute('aria-invalid')") == "true" and js("document.getElementById('errMsg').hidden") is False)
        check("10 error: shake (not when reduced)" + tag, js("document.getElementById('errInput').classList.contains('mi-shake')") != reduced)
        pg.fill("#errInput", "NEW"); pg.wait_for_timeout(60)
        check("10 error clears on input" + tag, js("document.getElementById('errInput').getAttribute('aria-invalid')") is None and js("document.getElementById('errMsg').hidden"))
    except Exception as e:
        check("10 error shake (crashed)" + tag, False, str(e)[:160])

    try:  # 11 dissolve
        pg.fill("#dissolveInput", "ร้านกาแฟ")
        pg.click("#clearBtn"); pg.wait_for_timeout(80)
        n = js("document.querySelectorAll('.mi-dissolve span').length")
        check("11 input clears immediately" + tag, js("document.getElementById('dissolveInput').value") == "")
        check("11 letters dissolve (none when reduced)" + tag, (n == len("ร้านกาแฟ")) if not reduced else n == 0, str(n))
        pg.wait_for_timeout(800)
        check("11 dissolve overlay removed" + tag, js("document.querySelectorAll('.mi-dissolve').length") == 0)
    except Exception as e:
        check("11 input dissolve (crashed)" + tag, False, str(e)[:160])

    try:  # 12 skeleton reveal
        js("document.getElementById('load').classList.remove('is-loaded')"); pg.wait_for_timeout(250)
        so = js("getComputedStyle(document.querySelector('#load .mi-load__skeleton')).opacity")
        js("MI.sig.loaded(document.getElementById('load'))"); pg.wait_for_timeout(800)
        so2 = js("getComputedStyle(document.querySelector('#load .mi-load__skeleton')).opacity")
        co = js("[...document.querySelectorAll('#load .mi-load__content > *')].map(c => getComputedStyle(c).opacity)")
        check("12 skeleton visible while loading" + tag, float(so) > 0.95, so)
        check("12 skeleton hides + content reveals" + tag, float(so2) < 0.05 and all(float(x) > 0.95 for x in co), f"{so2} {co}")
        check("12 aria-busy false after load" + tag, js("document.getElementById('load').getAttribute('aria-busy')") == "false")
    except Exception as e:
        check("12 skeleton reveal (crashed)" + tag, False, str(e)[:160])

    try:  # 13 text reveal
        pg.locator("#reveal").scroll_into_view_if_needed(); pg.wait_for_timeout(1100)
        words = js("document.querySelectorAll('#reveal .w').length")
        op = js("[...document.querySelectorAll('#reveal .w')].map(w => getComputedStyle(w).opacity)")
        check("13 text reveal splits words" + tag, words == 6, str(words))
        check("13 text reveal all visible" + tag, all(float(x) > 0.95 for x in op), str(op))
        check("13 screen readers get full sentence" + tag, js("document.getElementById('reveal').getAttribute('aria-label')") == "Design that feels considered, not generated.")
    except Exception as e:
        check("13 text reveal (crashed)" + tag, False, str(e)[:160])

    try:  # 14 shimmer text
        a = js("getComputedStyle(document.querySelector('.mi-shimmer-text')).animationName")
        col = js("getComputedStyle(document.querySelector('.mi-shimmer-text')).color")
        check("14 shimmer text animates (static when reduced)" + tag, (a == "mi-shimmer-text") != reduced, a)
        check("14 shimmer text readable when reduced" + tag, (not reduced) or col != "rgba(0, 0, 0, 0)", col)
    except Exception as e:
        check("14 shimmer text (crashed)" + tag, False, str(e)[:160])

    try:  # 15 organic shimmer
        a = js("getComputedStyle(document.querySelector('.mi-skeleton-organic'), '::before').animationName")
        check("15 organic shimmer drifts (off when reduced)" + tag, (a == "mi-drift") != reduced, a)
    except Exception as e:
        check("15 organic shimmer (crashed)" + tag, False, str(e)[:160])

    try:  # 16 morph
        cp0 = js("getComputedStyle(document.querySelector('#morph .mi-morph__panel')).clipPath")
        pg.click("#morph > button"); pg.wait_for_timeout(500)
        cp1 = js("getComputedStyle(document.querySelector('#morph .mi-morph__panel')).clipPath")
        check("16 morph: closed panel clipped to button" + tag, "inset(0px" in cp0 and cp0 != cp1, cp0)
        check("16 morph: opens to full panel" + tag, cp1.startswith("inset(0px round"), cp1)
        check("16 morph: aria-expanded + focus moves in" + tag, js("document.querySelector('#morph > button').getAttribute('aria-expanded')") == "true" and js("document.activeElement.getAttribute('role')") == "menuitem")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(400)
        check("16 morph: Esc closes, focus returns" + tag, js("!document.getElementById('morph').classList.contains('is-open')") and js("document.activeElement === document.querySelector('#morph > button')"))
        pg.click("#morph > button"); pg.wait_for_timeout(300); pg.mouse.click(5, 5); pg.wait_for_timeout(300)
        check("16 morph: click outside closes" + tag, js("!document.getElementById('morph').classList.contains('is-open')"))
    except Exception as e:
        check("16 morph (crashed)" + tag, False, str(e)[:160])

    try:  # 17 toast
        pg.click("#toastBtn"); pg.wait_for_timeout(400)
        check("17 toast opens with action" + tag, js("document.querySelector('.mi-toast button') && document.querySelector('.mi-toast button').textContent") == "เลิกทำ")
        pg.click(".mi-toast button"); pg.wait_for_timeout(500)
        check("17 toast closes via action" + tag, js("document.querySelectorAll('.mi-toast').length") == 0)
    except Exception as e:
        check("17 toast (crashed)" + tag, False, str(e)[:160])

    try:  # 18 like
        pg.click("#like"); pg.wait_for_timeout(60)
        n = js("document.querySelectorAll('#like .mi-like-burst').length")
        check("18 like toggles aria-pressed" + tag, js("document.getElementById('like').getAttribute('aria-pressed')") == "true")
        check("18 like particles (none when reduced)" + tag, (n == 8) if not reduced else n == 0, str(n))
        pg.wait_for_timeout(600)
        check("18 like particles cleaned up" + tag, js("document.querySelectorAll('#like .mi-like-burst').length") == 0)
        pg.click("#like")
        check("18 unlike" + tag, js("document.getElementById('like').getAttribute('aria-pressed')") == "false")
    except Exception as e:
        check("18 like (crashed)" + tag, False, str(e)[:160])

    try:  # 19 learn more
        pg.hover("#learn"); pg.wait_for_timeout(350)
        sh = js("getComputedStyle(document.querySelector('#learn .shaft')).transform")
        check("19 learn more arrow grows" + tag, sh in IDENT, sh)
        pg.mouse.move(5, 5); pg.wait_for_timeout(350)
        sh2 = js("getComputedStyle(document.querySelector('#learn .shaft')).transform")
        check("19 learn more resets" + tag, sh2.startswith("matrix(0,"), sh2)
        pg.focus("#like"); pg.keyboard.press("Tab"); pg.wait_for_timeout(300)
        check("19 Tab reaches the link" + tag, js("document.activeElement.id") == "learn", js("document.activeElement.id"))
        check("19 learn more on keyboard focus" + tag, js("getComputedStyle(document.querySelector('#learn .shaft')).transform") in IDENT)
    except Exception as e:
        check("19 learn more (crashed)" + tag, False, str(e)[:160])

    try:  # 20 checkbox
        pg.click("label.mi-checkbox"); pg.wait_for_timeout(350)
        off = js("getComputedStyle(document.querySelector('.mi-checkbox path')).strokeDashoffset")
        check("20 checkbox checks + draws tick" + tag, js("document.getElementById('chk').checked") and off in ("0", "0px"), off)
        pg.keyboard.press("Space"); pg.wait_for_timeout(50)
        check("20 checkbox keyboard toggle" + tag, js("!document.getElementById('chk').checked"))
    except Exception as e:
        check("20 checkbox (crashed)" + tag, False, str(e)[:160])


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        for reduced in (False, True):
            ctx = b.new_context(viewport={"width": 1300, "height": 900}, reduced_motion="reduce" if reduced else "no-preference")
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(DEMO); pg.wait_for_timeout(1700)
            run(pg, reduced)
            check("no JS errors" + (" [reduced]" if reduced else ""), not errs, "; ".join(errs)[:300])
            ctx.close()
        ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.goto(DEMO); pg.wait_for_timeout(600)
        check("mobile: no horizontal overflow", pg.evaluate("document.documentElement.scrollWidth") <= 390, str(pg.evaluate("document.documentElement.scrollWidth")))
        pg.tap("#tilt"); pg.wait_for_timeout(200)
        check("mobile: tilt disabled on touch", pg.evaluate("document.getElementById('tilt').style.getPropertyValue('--ry')") in ("", "0deg"))
        ctx.close(); b.close()
    w = max(len(n) for n, _, _ in results)
    for n, ok, d in results:
        print(f"{'PASS' if ok else 'FAIL'}  {n.ljust(w)}  {'' if ok else d}")
    fails = sum(not ok for _, ok, _ in results)
    print(f"\n{len(results) - fails}/{len(results)} passed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
