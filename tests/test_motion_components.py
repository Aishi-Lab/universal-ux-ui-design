#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Browser tests for every CSS/JS micro-interaction in assets/motion (motion.css + motion.js + demo.html).

Needs: pip install playwright && playwright install chromium
Run:   python3 tests/test_motion_components.py
Each test drives the real component in Chromium and asserts state, computed style or timing.
"""
import os
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = "file://" + os.path.join(ROOT, "assets", "motion", "demo.html")
results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))


def run(pg, reduced=False):
    tag = " [reduced]" if reduced else ""
    js = pg.evaluate

    try:  # tokens
        toks = js("""() => { const s = getComputedStyle(document.documentElement);
          return ['--ease-out','--dur-fast','--dur-base','--dur-slow','--dur-sheet'].map(k => s.getPropertyValue(k).trim()); }""")
        check("tokens defined" + tag, all(toks), str(toks))

    except Exception as e:
        check('tokens' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # button press: transform on :active
        btn = pg.locator(".mi-press").first
        btn.hover(); pg.mouse.down(); pg.wait_for_timeout(150)
        t = js("getComputedStyle(document.querySelector('.mi-press')).transform")
        pg.mouse.up()
        check("button press scales" + tag, ("0.97" in t) != reduced or reduced, t)

    except Exception as e:
        check('button press: transform on :active' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # focus ring
        pg.keyboard.press("Tab")
        ow = js("(() => { const a = document.activeElement; return a ? getComputedStyle(a).outlineStyle : '' })()")
        check("focus-visible ring" + tag, ow not in ("", "none"), ow)

    except Exception as e:
        check('focus ring' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # loading button: aria-busy toggles and width stays
        w0 = js("document.getElementById('loadBtn').getBoundingClientRect().width")
        pg.click("#loadBtn"); pg.wait_for_timeout(300)
        busy = js("document.getElementById('loadBtn').getAttribute('aria-busy')")
        w1 = js("document.getElementById('loadBtn').getBoundingClientRect().width")
        spin = js("getComputedStyle(document.querySelector('#loadBtn .mi-spinner')).opacity")
        check("loading button busy + spinner" + tag, busy == "true" and float(spin) > 0.5, f"busy={busy} spinner={spin}")
        check("loading button keeps width" + tag, abs(w0 - w1) < 1, f"{w0}->{w1}")
        pg.wait_for_timeout(1600)
        check("loading button resets + toast" + tag, js("document.getElementById('loadBtn').getAttribute('aria-busy')") is None and js("!!document.querySelector('.mi-toast')"))

    except Exception as e:
        check('loading button: aria-busy toggles and width stays' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # floating label
        pg.click("#email"); pg.keyboard.type("a@b.co"); pg.wait_for_timeout(300)
        lt = js("getComputedStyle(document.querySelector('.mi-float-label label')).transform")
        check("floating label moves" + tag, lt not in ("none", ""), lt)

    except Exception as e:
        check('floating label' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # shake
        pg.click("#shakeBtn")
        has = js("document.getElementById('email').classList.contains('mi-shake')")
        check("error shake" + tag, has if not reduced else not has, f"class={has}")

    except Exception as e:
        check('shake' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # checkbox draw
        pg.click(".mi-checkbox"); pg.wait_for_timeout(350)
        off = js("getComputedStyle(document.querySelector('.mi-checkbox path')).strokeDashoffset")
        check("checkbox checks + draws" + tag, js("document.querySelector('.mi-checkbox input').checked") and off in ("0", "0px"), off)

    except Exception as e:
        check('checkbox draw' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # switch
        pg.click(".mi-switch"); pg.wait_for_timeout(350)
        st = js("document.querySelector('.mi-switch').getAttribute('aria-checked')")
        tt = js("getComputedStyle(document.querySelector('.mi-switch > span')).transform")
        check("switch toggles + thumb moves" + tag, st == "true" and tt != "none", f"{st} {tt}")

    except Exception as e:
        check('switch' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # radio
        pg.click("input.mi-radio >> nth=1"); pg.wait_for_timeout(250)
        rt = js("getComputedStyle(document.querySelectorAll('.mi-radio')[1], '::before').transform")
        check("radio dot scales in" + tag, "matrix(1, 0, 0, 1" in rt, rt)

    except Exception as e:
        check('radio' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # tabs: click + keyboard
        x0 = js("getComputedStyle(document.querySelector('.mi-tabs__indicator')).transform")
        pg.click("#tabs [role=tab] >> nth=2"); pg.wait_for_timeout(350)
        x1 = js("getComputedStyle(document.querySelector('.mi-tabs__indicator')).transform")
        pg.focus("#tabs [role=tab] >> nth=2"); pg.keyboard.press("ArrowLeft"); pg.wait_for_timeout(350)
        sel = js("[...document.querySelectorAll('#tabs [role=tab]')].findIndex(t => t.getAttribute('aria-selected') === 'true')")
        check("tabs indicator moves" + tag, x0 != x1, f"{x0} -> {x1}")
        check("tabs keyboard arrows" + tag, sel == 1, f"selected={sel}")
        check("tabs no wrap (Thai)" + tag, max(js("[...document.querySelectorAll('#tabs [role=tab]')].map(t => t.getBoundingClientRect().height)")) <= 46)

    except Exception as e:
        check('tabs: click + keyboard' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # popover menu anchored to trigger
        pg.click("#menuBtn"); pg.wait_for_timeout(300)
        open_ = js("document.getElementById('menu').matches(':popover-open')")
        top = js("document.getElementById('menu').getBoundingClientRect().top - document.getElementById('menuBtn').getBoundingClientRect().bottom")
        op = js("getComputedStyle(document.getElementById('menu')).opacity")
        check("dropdown opens at trigger" + tag, open_ and 0 <= top <= 12 and float(op) > 0.95, f"gap={top} opacity={op}")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(250)
        check("dropdown closes (Esc)" + tag, not js("document.getElementById('menu').matches(':popover-open')"))

    except Exception as e:
        check('popover menu anchored to trigger' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # tooltip with delay
        pg.hover("#tipBtn"); pg.wait_for_timeout(150)
        early = js("document.getElementById('tip').matches(':popover-open')")
        pg.wait_for_timeout(450)
        late = js("document.getElementById('tip').matches(':popover-open')")
        check("tooltip waits 400ms then shows" + tag, (not early) and late, f"150ms={early} 600ms={late}")
        pg.mouse.move(5, 5); pg.wait_for_timeout(200)
        check("tooltip hides on leave" + tag, not js("document.getElementById('tip').matches(':popover-open')"))

    except Exception as e:
        check('tooltip with delay' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # modal
        pg.click("#openModal"); pg.wait_for_timeout(350)
        check("modal opens" + tag, js("document.getElementById('modal').open"))
        check("modal opacity settled" + tag, float(js("getComputedStyle(document.getElementById('modal')).opacity")) > 0.95)
        pg.click("#cancelModal"); pg.wait_for_timeout(300)
        check("modal closes" + tag, not js("document.getElementById('modal').open"))

    except Exception as e:
        check('modal' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # sheet
        pg.click("button[popovertarget=sheet] >> nth=0"); pg.wait_for_timeout(500)
        stt = js("getComputedStyle(document.getElementById('sheet')).transform")
        check("sheet slides in" + tag, js("document.getElementById('sheet').matches(':popover-open')") and stt in ("none", "matrix(1, 0, 0, 1, 0, 0)"), stt)
        pg.click("#sheet button"); pg.wait_for_timeout(500)
        check("sheet closes" + tag, not js("document.getElementById('sheet').matches(':popover-open')"))

    except Exception as e:
        check('sheet' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # toast: auto-dismiss, pause on hover
        js("document.querySelectorAll('.mi-toast').forEach(t => t.remove())")
        js("void MI.toast('t1', { duration: 1500 })")
        pg.wait_for_timeout(300)
        check("toast appears + aria-live" + tag, js("document.querySelectorAll('.mi-toast').length") == 1 and js("document.querySelector('.mi-toaster').getAttribute('aria-live')") == "polite")
        pg.hover(".mi-toast", timeout=3000); pg.wait_for_timeout(1800)
        check("toast pauses on hover" + tag, js("document.querySelectorAll('.mi-toast').length") == 1)
        pg.mouse.move(5, 5); pg.wait_for_timeout(2000)
        check("toast dismisses" + tag, js("document.querySelectorAll('.mi-toast').length") == 0)

    except Exception as e:
        check('toast: auto-dismiss, pause on hover' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # stagger
        d = js("[...document.querySelectorAll('#list li')].map(li => getComputedStyle(li).animationDelay)")
        check("list stagger delays" + tag, (d[0] == "0s" and d[1] == "0.04s") if not reduced else all(x == "0s" for x in d), str(d))
        js("const l = document.getElementById('list'); for (let i = 0; i < 12; i++) { const li = document.createElement('li'); li.textContent = i; l.append(li); } MI.stagger(l)")
        mx = js("Math.max(...[...document.querySelectorAll('#list li')].map(li => parseFloat(getComputedStyle(li).animationDelay)))")
        check("stagger capped at 0.28s" + tag, mx <= 0.3, str(mx))

    except Exception as e:
        check('stagger' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # FLIP reorder
        first = js("document.querySelector('#list li').textContent")
        pg.click("#shuffle"); pg.wait_for_timeout(50)
        anims = js("document.getAnimations().filter(a => !(a instanceof CSSAnimation) && !(a instanceof CSSTransition) && a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('#list')).length")
        check("FLIP reorders" + tag, js("document.querySelector('#list li').textContent") != first)
        check("FLIP animates (not in reduced)" + tag, (anims > 0) != reduced, f"anims={anims}")

    except Exception as e:
        check('FLIP reorder' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # card
        pg.hover(".mi-card"); pg.wait_for_timeout(300)
        ct = js("getComputedStyle(document.querySelector('.mi-card')).transform")
        check("card hover lift" + tag, (ct != "none") != reduced, ct)

    except Exception as e:
        check('card' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # like
        pg.click(".mi-like")
        check("like toggles aria-pressed" + tag, js("document.querySelector('.mi-like').getAttribute('aria-pressed')") == "true")

    except Exception as e:
        check('like' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # count up
        js("document.getElementById('num').textContent='0'; MI.countUp(document.getElementById('num'), 5000, { ms: 300 })")
        pg.wait_for_timeout(450)
        check("countUp reaches target" + tag, js("document.getElementById('num').textContent") == "5,000")

    except Exception as e:
        check('count up' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # skeleton / spinner / progress
        sk = js("getComputedStyle(document.querySelector('.mi-skeleton')).animationName")
        check("skeleton shimmer (off when reduced)" + tag, (sk == "mi-shimmer") != reduced, sk)
        check("spinner rotates" + tag, js("getComputedStyle(document.querySelector('.mi-spinner')).animationName") == "mi-spin")
        pt = js("getComputedStyle(document.getElementById('prog')).transform")
        check("progress uses scaleX" + tag, pt.startswith("matrix(0."), pt)

    except Exception as e:
        check('skeleton / spinner / progress' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # accordion
        pg.click(".mi-accordion summary >> nth=0"); pg.wait_for_timeout(400)
        h = js("document.querySelector('.mi-accordion p').getBoundingClientRect().height")
        check("accordion opens" + tag, js("document.querySelector('.mi-accordion').open") and h > 10, f"h={h}")

    except Exception as e:
        check('accordion' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # underline
        pg.hover(".mi-underline"); pg.wait_for_timeout(300)
        ut = js("getComputedStyle(document.querySelector('.mi-underline'), '::after').transform")
        check("link underline grows" + tag, "matrix(1, 0, 0, 1" in ut, ut)

    except Exception as e:
        check('underline' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # scroll reveal
        pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); pg.wait_for_timeout(600)
        check("scroll reveal once" + tag, js("document.querySelector('.mi-reveal').classList.contains('is-visible')"))

    except Exception as e:
        check('scroll reveal' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # sticky header (IntersectionObserver)
        js("window.scrollTo(0, 0)"); pg.wait_for_timeout(150)
        js("window.__h = document.querySelector('header'); void MI.stickyHeader(__h)"); pg.wait_for_timeout(200)
        a = js("__h.classList.contains('is-scrolled')")
        js("window.scrollTo(0, 400)"); pg.wait_for_timeout(300)
        c = js("__h.classList.contains('is-scrolled')")
        js("window.scrollTo(0, 0)"); pg.wait_for_timeout(300)
        d = js("__h.classList.contains('is-scrolled')")
        check("sticky header toggles on scroll" + tag, (a, c, d) == (False, True, False), str((a, c, d)))
    except Exception as e:
        check("sticky header (crashed)" + tag, False, str(e).splitlines()[0][:200])

    try:  # copy helper (clipboard permission granted in context)
        js("window.__b = document.createElement('button'); __b.innerHTML = '<span data-label>Copy</span>'; document.body.append(__b)")
        js("MI.copy(__b, 'hello', { ms: 300 })"); pg.wait_for_timeout(100)
        lbl = js("__b.textContent")
        pg.wait_for_timeout(400)
        check("copy swaps label then restores" + tag, lbl == "คัดลอกแล้ว" and js("__b.textContent") == "Copy", lbl)
        check("clipboard written" + tag, js("navigator.clipboard.readText()") == "hello")

    except Exception as e:
        check('copy helper (clipboard permission granted in context)' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # view transition helper
        js("window.__vt = 0; MI.navigate(() => { window.__vt = 1 })"); pg.wait_for_timeout(300)
        check("navigate runs update" + tag, js("window.__vt") == 1)

    except Exception as e:
        check('view transition helper' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # images helper
        js("const i = new Image(); i.className='mi-img'; i.src='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'; document.body.append(i); MI.images()")
        pg.wait_for_timeout(200)
        check("image fade-in class" + tag, js("document.querySelector('img.mi-img').classList.contains('is-loaded')"))


    except Exception as e:
        check('images helper' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])


def main():
    with sync_playwright() as p:
        b = p.chromium.launch()
        for reduced in (False, True):
            ctx = b.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="reduce" if reduced else "no-preference",
                                permissions=["clipboard-read", "clipboard-write"])
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(DEMO)
            pg.wait_for_timeout(800)
            run(pg, reduced)
            check("no JS errors" + (" [reduced]" if reduced else ""), not errs, "; ".join(errs))
            ctx.close()
        # mobile
        ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.goto(DEMO); pg.wait_for_timeout(500)
        check("mobile: no horizontal overflow", pg.evaluate("document.documentElement.scrollWidth") <= 390)
        ctx.close(); b.close()

    w = max(len(n) for n, _, _ in results)
    for n, ok, d in results:
        print(f"{'PASS' if ok else 'FAIL'}  {n.ljust(w)}  {'' if ok else d}")
    fails = sum(not ok for _, ok, _ in results)
    print(f"\n{len(results) - fails}/{len(results)} passed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
