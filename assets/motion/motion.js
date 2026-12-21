/* SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design */
/* Universal UX/UI Design — micro-interaction helpers (motion.js)
   No dependencies. Pair with motion.css. Every helper respects prefers-reduced-motion.
   Usage: <script src="motion.js"></script> then MI.reveal(), MI.tabs(el), MI.toast("Saved") ... */
(function (global) {
  "use strict";
  const reduce = () => global.matchMedia && global.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const EASE_OUT = "cubic-bezier(.22, 1, .36, 1)";

  const MI = {
    /** Number each child with --i so .mi-stagger can delay it (cap handled in CSS). */
    stagger(container) {
      [...container.children].forEach((el, i) => el.style.setProperty("--i", i));
    },

    /** Reveal .mi-reveal elements once when 15% visible. */
    reveal(selector = ".mi-reveal", { threshold = 0.15 } = {}) {
      const els = document.querySelectorAll(selector);
      if (!("IntersectionObserver" in global) || reduce()) { els.forEach((e) => e.classList.add("is-visible")); return; }
      const io = new IntersectionObserver((entries) => {
        entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); } });
      }, { threshold });
      els.forEach((e) => io.observe(e));
    },

    /** Tabs with sliding indicator. Markup: .mi-tabs > [role=tab]* + .mi-tabs__indicator */
    tabs(root) {
      const ind = root.querySelector(".mi-tabs__indicator");
      const tabs = [...root.querySelectorAll('[role="tab"]')];
      const move = (t) => {
        ind.style.setProperty("--x", t.offsetLeft + "px");
        ind.style.setProperty("--w", t.offsetWidth);
      };
      const select = (t) => {
        tabs.forEach((x) => x.setAttribute("aria-selected", String(x === t)));
        move(t);
        root.dispatchEvent(new CustomEvent("mi:tab", { detail: t }));
      };
      tabs.forEach((t, i) => {
        t.addEventListener("click", () => select(t));
        t.addEventListener("keydown", (e) => {
          const d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
          if (d) { const n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); select(n); }
        });
      });
      const cur = tabs.find((t) => t.getAttribute("aria-selected") === "true") || tabs[0];
      ind.style.transition = "none"; move(cur); ind.offsetWidth; ind.style.transition = "";
      new ResizeObserver(() => move(tabs.find((t) => t.getAttribute("aria-selected") === "true") || cur)).observe(root);
    },

    /** Toast with stacking, pause on hover, auto-dismiss, exit animation. */
    toast(message, { duration = 4000, action } = {}) {
      let host = document.querySelector(".mi-toaster");
      if (!host) { host = document.createElement("div"); host.className = "mi-toaster"; host.setAttribute("role", "status"); host.setAttribute("aria-live", "polite"); document.body.append(host); }
      const t = document.createElement("div");
      t.className = "mi-toast";
      t.textContent = message;
      if (action) { const b = document.createElement("button"); b.textContent = action.label; b.onclick = () => { action.onClick(); close(); }; t.append(b); }
      host.append(t);
      let timer, left = duration, started = Date.now();
      const close = () => {
        clearTimeout(timer);
        t.classList.add("is-leaving");
        const done = () => t.remove();
        if (reduce()) done(); else { t.addEventListener("transitionend", done, { once: true }); setTimeout(done, 400); }
      };
      const run = () => { started = Date.now(); timer = setTimeout(close, left); };
      t.addEventListener("pointerenter", () => { clearTimeout(timer); left -= Date.now() - started; });
      t.addEventListener("pointerleave", run);
      run();
      return close;
    },

    /** Copy text and swap the button's label/icon briefly. */
    async copy(button, text, { done = "คัดลอกแล้ว", ms = 1500 } = {}) {
      await navigator.clipboard.writeText(text);
      const label = button.querySelector("[data-label]") || button;
      const prev = label.textContent;
      button.dataset.state = "copied";
      label.textContent = done;
      setTimeout(() => { label.textContent = prev; delete button.dataset.state; }, ms);
    },

    /** Count a number up (stats, not prices). */
    countUp(el, to, { from = 0, ms = 700, format = (n) => Math.round(n).toLocaleString() } = {}) {
      if (reduce()) { el.textContent = format(to); return; }
      const t0 = performance.now();
      const ease = (x) => 1 - Math.pow(1 - x, 3);
      const step = (t) => {
        const p = Math.min(1, (t - t0) / ms);
        el.textContent = format(from + (to - from) * ease(p));
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    },

    /** One-shot error shake on a field. */
    shake(el) {
      if (reduce()) return;
      el.classList.remove("mi-shake"); el.offsetWidth; el.classList.add("mi-shake");
      el.addEventListener("animationend", () => el.classList.remove("mi-shake"), { once: true });
    },

    /** FLIP: call before a DOM change, run the returned fn after it. Animates reorder/moves. */
    flip(elements, { ms = 250, easing = EASE_OUT } = {}) {
      const first = new Map([...elements].map((el) => [el, el.getBoundingClientRect()]));
      return () => {
        if (reduce()) return;
        first.forEach((r, el) => {
          const l = el.getBoundingClientRect();
          const dx = r.left - l.left, dy = r.top - l.top;
          if (dx || dy) el.animate([{ transform: `translate(${dx}px, ${dy}px)` }, { transform: "none" }], { duration: ms, easing });
        });
      };
    },

    /** Same-document page/view change with View Transitions (falls back to instant). */
    navigate(update) {
      if (!document.startViewTransition || reduce()) { update(); return; }
      document.startViewTransition(update);
    },

    /** Header gets .is-scrolled after `offset` px (IntersectionObserver on a sentinel, no scroll listener). */
    stickyHeader(header, offset = 8) {
      const s = document.createElement("div");
      s.setAttribute("aria-hidden", "true");
      s.style.cssText = `position:absolute;top:${offset}px;left:0;width:1px;height:1px;pointer-events:none`;
      document.body.prepend(s);
      const io = new IntersectionObserver(([e]) => header.classList.toggle("is-scrolled", !e.isIntersecting));
      io.observe(s);
      return () => { io.disconnect(); s.remove(); };
    },

    /** Switch role=switch toggle (keyboard + click). */
    switches(selector = ".mi-switch") {
      document.querySelectorAll(selector).forEach((s) => s.addEventListener("click", () => {
        s.setAttribute("aria-checked", String(s.getAttribute("aria-checked") !== "true"));
        s.dispatchEvent(new Event("change", { bubbles: true }));
      }));
    },

    /** Like button toggles aria-pressed (CSS does the pop). */
    likes(selector = ".mi-like") {
      document.querySelectorAll(selector).forEach((b) => b.addEventListener("click", () => b.setAttribute("aria-pressed", String(b.getAttribute("aria-pressed") !== "true"))));
    },

    /** Fade images in when loaded; aspect ratio must be reserved in CSS. */
    images(selector = "img.mi-img") {
      document.querySelectorAll(selector).forEach((img) => {
        const on = () => img.classList.add("is-loaded");
        if (img.complete) on(); else img.addEventListener("load", on, { once: true });
      });
    },

    /** Loading button: sets aria-busy while promise runs, keeps width. */
    async busy(button, promise) {
      button.setAttribute("aria-busy", "true"); button.disabled = true;
      try { return await promise; } finally { button.removeAttribute("aria-busy"); button.disabled = false; }
    },
  };

  global.MI = MI;
})(typeof window !== "undefined" ? window : globalThis);
