#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Render and drive every React + Motion component in assets/motion/react.

Needs Node 18+, then (first run installs deps):
  python3 tests/test_react_components.py
It type-checks (tsc --strict), bundles tests/react/App.tsx with esbuild, opens it in Chromium,
and checks: button press/loading/icon, tabs indicator + panel, dropdown, modal, bottom sheet
(drag to dismiss), toast stack, animated list remove, bell/arrow/check icons, reduced motion.
"""
import os
import subprocess
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
RX = os.path.join(HERE, "react")
results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))


def sh(cmd):
    r = subprocess.run(cmd, cwd=RX, shell=True, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)[-800:]


def prepare():
    if not os.path.isdir(os.path.join(RX, "node_modules")):
        print("Installing test deps (npm install) ...")
        code, out = sh("npm install --silent")
        if code:
            sys.exit("npm install failed:\n" + out)
    code, out = sh("npx tsc -p .")
    check("TypeScript strict type-check", code == 0, out)
    code, out = sh("npm run -s build")
    check("esbuild bundle", code == 0, out)
    if code:
        report()


def run(pg, reduced):
    tag = " [reduced]" if reduced else ""
    js = pg.evaluate

    try:  # PrimaryButton: press scale, loading spinner, keeps working, icon nudges
        btn = pg.locator("#btn button")
        w0 = btn.bounding_box()["width"]
        pg.hover("#btn button"); pg.wait_for_timeout(400)
        ix = js("getComputedStyle(document.querySelector('#btn svg')).transform")
        check("button icon nudges on hover" + tag, (ix not in ("none", "matrix(1, 0, 0, 1, 0, 0)")) != reduced, ix)
        pg.mouse.down(); pg.wait_for_timeout(120)
        sc = js("getComputedStyle(document.querySelector('#btn button')).transform")
        pg.mouse.up()
        check("button whileTap scale" + tag, sc != "none", sc)
        pg.wait_for_timeout(200)
        check("button shows spinner while busy" + tag, js("!!document.querySelector('#btn .mi-spinner')") and js("document.querySelector('#btn button').getAttribute('aria-busy')") == "true")
        pg.wait_for_timeout(900)
        check("button resolves + label back" + tag, js("document.getElementById('clicks').textContent") == "1" and not js("!!document.querySelector('#btn .mi-spinner')"))
        check("button width stable" + tag, abs(btn.bounding_box()["width"] - w0) < 24, f"{w0}->{btn.bounding_box()['width']}")

    except Exception as e:
        check('PrimaryButton: press scale, loading spinner, keeps working, icon nudges' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # Tabs
        x0 = js("document.querySelector('#tabs [role=tab] span').getBoundingClientRect().left")
        pg.click("#tabs [role=tab] >> nth=1"); pg.wait_for_timeout(500)
        x1 = js("document.querySelector('#tabs [role=tab][aria-selected=true] span').getBoundingClientRect().left")
        check("tabs indicator moves (layoutId)" + tag, x1 > x0 + 5, f"{x0}->{x1}")
        check("tabs panel switches" + tag, js("!!document.getElementById('pb') && !document.getElementById('pa')"))

    except Exception as e:
        check('Tabs' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # Dropdown
        pg.click("#dd button"); pg.wait_for_timeout(350)
        check("dropdown opens" + tag, js("!!document.querySelector('#dd [role=menu]')") and js("document.querySelector('#dd button').getAttribute('aria-expanded')") == "true")
        origin = js("getComputedStyle(document.querySelector('#dd [role=menu]')).transformOrigin")
        check("dropdown origin at trigger" + tag, origin.startswith("0px 0px"), origin)
        pg.click("#dd button"); pg.wait_for_timeout(400)
        check("dropdown exit removes menu" + tag, not js("!!document.querySelector('#dd [role=menu]')"))

    except Exception as e:
        check('Dropdown' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # Modal
        pg.click("#openModal"); pg.wait_for_timeout(400)
        check("modal opens (role=dialog, aria-modal)" + tag, js("document.querySelector('[role=dialog][aria-modal=true] #modalBody') !== null"))
        op = js("getComputedStyle(document.querySelector('#modalBody').closest('[role=dialog]')).opacity")
        check("modal fully visible" + tag, float(op) > 0.95, op)
        pg.click("#closeModal"); pg.wait_for_timeout(400)
        check("modal exit animation then unmount" + tag, not js("!!document.getElementById('modalBody')"))

    except Exception as e:
        check('Modal' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # Bottom sheet + drag to dismiss
        pg.click("#openSheet"); pg.wait_for_timeout(600)
        check("sheet opens" + tag, js("!!document.getElementById('sheetBody')"))
        box = pg.locator("#sheetBody").bounding_box()
        sx, sy = box["x"] + 20, box["y"] + 10
        pg.mouse.move(sx, sy); pg.mouse.down()
        for i in range(1, 11):
            pg.mouse.move(sx, sy + i * 25); pg.wait_for_timeout(16)
        pg.mouse.up(); pg.wait_for_timeout(700)
        check("sheet drag-to-dismiss" + tag, not js("!!document.getElementById('sheetBody')"))

    except Exception as e:
        check('Bottom sheet + drag to dismiss' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # Toast stack
        for _ in range(3):
            pg.click("#addToast"); pg.wait_for_timeout(120)
        pg.wait_for_timeout(400)
        n = js("document.querySelectorAll('[role=status] > div').length")
        check("toast stack adds 3" + tag, n == 3, str(n))
        check("toast container aria-live" + tag, js("document.querySelector('[role=status]').getAttribute('aria-live')") == "polite")
        pg.click("#dismissToast"); pg.wait_for_timeout(500)
        check("toast dismiss + restack" + tag, js("document.querySelectorAll('[role=status] > div').length") == 2)

    except Exception as e:
        check('Toast stack' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # Animated list remove
        pg.click("#list li >> nth=0 >> button"); pg.wait_for_timeout(500)
        titles = js("[...document.querySelectorAll('#list li')].map(l => l.textContent.replace('×','').trim())")
        check("list item removed with exit" + tag, titles == ["รายการ b", "รายการ c", "รายการ d"], str(titles))
        check("list remove button has Thai aria-label" + tag, js("document.querySelector('#list li button').getAttribute('aria-label')").startswith("ลบ"))

    except Exception as e:
        check('Animated list remove' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # Icons
        pg.hover("#bellBtn"); pg.wait_for_timeout(150)
        rot = js("getComputedStyle(document.querySelector('#bellBtn .bell')).transform")
        check("bell rings on hover" + tag, (rot not in ("none", "matrix(1, 0, 0, 1, 0, 0)")) != reduced, rot)
        pg.mouse.move(2, 2); pg.wait_for_timeout(500)
        rot2 = js("getComputedStyle(document.querySelector('#bellBtn .bell')).transform")
        check("bell returns to rest" + tag, rot2 in ("none", "matrix(1, 0, 0, 1, 0, 0)"), rot2)
        pg.click("#checkBtn"); pg.wait_for_timeout(60)
        mid = js("document.querySelector('#checkBtn path').getAttribute('stroke-dasharray') || getComputedStyle(document.querySelector('#checkBtn path')).strokeDasharray")
        pg.wait_for_timeout(400)
        check("check icon draws (pathLength)" + tag, mid not in (None, "", "none"), str(mid))
        check("icons aria-hidden" + tag, js("[...document.querySelectorAll('#icons svg')].every(s => s.getAttribute('aria-hidden') === 'true')"))


    except Exception as e:
        check('Icons' + ' (crashed)' + tag, False, str(e).splitlines()[0][:200])

    try:  # Signature components
        pg.locator("#sig").scroll_into_view_if_needed()
        box = pg.locator(".tiltc").bounding_box()
        pg.mouse.move(box["x"] + box["width"] - 5, box["y"] + 5); pg.wait_for_timeout(400)
        tt = js("getComputedStyle(document.querySelector('.tiltc')).transform")
        check("sig TiltCard rotates toward pointer" + tag, (tt not in ("none", "matrix(1, 0, 0, 1, 0, 0)")) != reduced, tt)
        pg.click("#numBtn"); pg.wait_for_timeout(600)
        check("sig NumberPop value + label" + tag, js("document.querySelector('#num > span').getAttribute('aria-label')") == "12,847")
        check("sig NumberPop renders digits" + tag, js("[...document.querySelectorAll('#num [data-digit]')].map(d => d.textContent).join('')") == "12,847")
        pg.click("#swapBtn"); pg.wait_for_timeout(500)
        check("sig TextSwap swaps label" + tag, js("[...document.querySelectorAll('#swapBtn [data-swap-text]')].map(x => x.textContent).join('|')") == "กำลังบันทึก…")
        pg.click("#iconBtn"); pg.wait_for_timeout(450)
        check("sig IconSwap shows B only" + tag, js("[...document.querySelectorAll('#iconBtn [data-icon]')].map(x => x.dataset.icon).join('')") == "b")
        pg.click("#doneBtn"); pg.wait_for_timeout(900)
        dash = js("getComputedStyle(document.querySelector('[data-testid=success] circle')).strokeDasharray")
        check("sig SuccessCheck draws" + tag, js("document.querySelector('[data-testid=success]').getAttribute('aria-label')") == "สำเร็จ" and dash.startswith("1px"), dash)
        pg.locator("#reveal").scroll_into_view_if_needed(); pg.wait_for_timeout(1000)
        ops = js("[...document.querySelectorAll('#reveal [data-word]')].map(w => getComputedStyle(w).opacity)")
        check("sig TextReveal words visible" + tag, len(ops) == 4 and all(float(o) > 0.95 for o in ops), str(ops))
        pg.click("#morph button"); pg.wait_for_timeout(500)
        check("sig MorphMenu opens as menu" + tag, js("!!document.querySelector('#morph [role=menu]')") and js("document.querySelectorAll('#morph [role=menuitem]').length") == 2)
        pg.click("#morph [role=menuitem] >> nth=1"); pg.wait_for_timeout(500)
        check("sig MorphMenu selects + closes" + tag, js("document.getElementById('picked').textContent") == "ยอดนิยม" and not js("!!document.querySelector('#morph [role=menu]')"))
        pg.click("#like button"); pg.wait_for_timeout(80)
        n = js("document.querySelectorAll('#like [data-particle]').length")
        check("sig LikeButton pressed + particles" + tag, js("document.querySelector('#like button').getAttribute('aria-pressed')") == "true" and ((n == 8) != reduced), str(n))
    except Exception as e:
        check("sig components (crashed)" + tag, False, str(e).splitlines()[0][:200])


def report():
    w = max(len(n) for n, _, _ in results)
    for n, ok, d in results:
        print(f"{'PASS' if ok else 'FAIL'}  {n.ljust(w)}  {'' if ok else d}")
    fails = sum(not ok for _, ok, _ in results)
    print(f"\n{len(results) - fails}/{len(results)} passed")
    sys.exit(1 if fails else 0)


def main():
    prepare()
    url = "file://" + os.path.join(RX, "index.html")
    with sync_playwright() as p:
        b = p.chromium.launch()
        for reduced in (False, True):
            ctx = b.new_context(viewport={"width": 1280, "height": 900}, reduced_motion="reduce" if reduced else "no-preference")
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("console", lambda m: m.type == "error" and errs.append(m.text))
            pg.goto(url); pg.wait_for_timeout(600)
            run(pg, reduced)
            check("no React/JS errors" + (" [reduced]" if reduced else ""), not errs, "; ".join(errs)[:300])
            ctx.close()
        b.close()
    report()


if __name__ == "__main__":
    main()
