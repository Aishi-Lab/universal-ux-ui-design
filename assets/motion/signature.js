/* SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design */
/* Universal UX/UI Design — 20 signature micro-interactions, behaviour (signature.js)
   motion-lint: tier=signature
   Load after motion.js. Exposes MI.sig.*. Every helper respects prefers-reduced-motion. */
(function (global) {
  "use strict";
  const MI = global.MI || (global.MI = {});
  const reduce = () => global.matchMedia && global.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = () => global.matchMedia && global.matchMedia("(hover: hover) and (pointer: fine)").matches;
  const EASE_OUT = "cubic-bezier(.22, 1, .36, 1)";

  const sig = {
    /** 1. 3D tilt. max = degrees. Disabled on touch and reduced motion. */
    tilt(el, { max = 8 } = {}) {
      if (!finePointer() || reduce()) return () => {};
      const move = (e) => {
        const r = el.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
        el.classList.add("is-tilting");
        el.style.setProperty("--ry", ((px - 0.5) * 2 * max).toFixed(2) + "deg");
        el.style.setProperty("--rx", ((0.5 - py) * 2 * max).toFixed(2) + "deg");
        el.style.setProperty("--gx", (px * 100).toFixed(1) + "%");
        el.style.setProperty("--gy", (py * 100).toFixed(1) + "%");
      };
      const leave = () => { el.classList.remove("is-tilting"); el.style.setProperty("--rx", "0deg"); el.style.setProperty("--ry", "0deg"); };
      el.addEventListener("pointermove", move); el.addEventListener("pointerleave", leave);
      return () => { el.removeEventListener("pointermove", move); el.removeEventListener("pointerleave", leave); };
    },

    /** 2. Number pop-in: set a new value; only changed digits animate (right to left). */
    number(el, value, { format = (n) => Number(n).toLocaleString() } = {}) {
      el.classList.add("mi-num");
      const next = String(format(value));
      const prev = el.dataset.value || "";
      el.setAttribute("aria-label", next);
      el.textContent = "";
      const offset = next.length - prev.length;
      [...next].forEach((ch, i) => {
        const s = document.createElement("span");
        s.textContent = ch; s.setAttribute("aria-hidden", "true");
        if (prev[i - offset] !== ch) { s.className = "is-new"; s.style.setProperty("--d", next.length - 1 - i); }
        el.append(s);
      });
      el.dataset.value = next;
    },

    /** 3. Text state swap: "Save" → "Saving…" → "Saved". Width eases, old text leaves up. */
    swap(el, text) {
      el.classList.add("mi-swap");
      const cur = el.querySelector(".is-in, span:not(.is-out)");
      if (cur && cur.textContent === text) return;
      const from = el.getBoundingClientRect().width;
      el.querySelectorAll(".is-out").forEach((n) => n.remove());
      if (cur) { cur.className = "is-out"; cur.setAttribute("aria-hidden", "true"); cur.addEventListener("animationend", () => cur.remove(), { once: true }); setTimeout(() => cur.remove(), 400); }
      const n = document.createElement("span"); n.className = "is-in"; n.textContent = text; el.append(n);
      el.setAttribute("aria-label", text);
      if (reduce()) return;
      const prevW = el.style.width; el.style.width = "auto";
      const to = n.getBoundingClientRect().width;
      el.style.width = from + "px"; el.offsetWidth; el.style.width = to + "px";
      setTimeout(() => { el.style.width = prevW; }, 300);
    },

    /** 4. Confetti burst from an element (rare tier: first purchase, milestone). */
    confetti(origin, { count = 28, colors = ["#1F6F5C", "#F2A900", "#B0412E", "#2E5BFF", "#3E7C59"], spread = 70 } = {}) {
      if (reduce()) return [];
      const r = origin.getBoundingClientRect();
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const pieces = [];
      for (let i = 0; i < count; i++) {
        const p = document.createElement("span");
        p.className = "mi-confetti-piece";
        p.style.left = cx + "px"; p.style.top = cy + "px";
        p.style.background = colors[i % colors.length];
        document.body.append(p);
        const angle = (-90 + (Math.random() - 0.5) * spread * 2) * Math.PI / 180;
        const v = 140 + Math.random() * 160;
        const dx = Math.cos(angle) * v, dy = Math.sin(angle) * v;
        const rot = (Math.random() - 0.5) * 720;
        const a = p.animate([ // confetti particle
          { transform: "translate(-50%, -50%) rotate(0)", opacity: 1 },
          { transform: `translate(${dx}px, ${dy}px) rotate(${rot / 2}deg)`, opacity: 1, offset: 0.45 },
          { transform: `translate(${dx * 1.2}px, ${dy + 260}px) rotate(${rot}deg)`, opacity: 0 },
        ], { duration: 1100 + Math.random() * 500, easing: "cubic-bezier(.2, .6, .4, 1)", fill: "forwards" });
        a.onfinish = () => p.remove();
        pieces.push(p);
      }
      return pieces;
    },

    /** 5. Gooey plus: injects the SVG goo filter once and wires the toggle. */
    goo(root) {
      if (!document.getElementById("mi-goo")) {
        const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
        svg.setAttribute("width", "0"); svg.setAttribute("height", "0"); svg.style.position = "absolute";
        svg.innerHTML = '<defs><filter id="mi-goo"><feGaussianBlur in="SourceGraphic" stdDeviation="8" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -9" result="g"/><feComposite in="SourceGraphic" in2="g" operator="atop"/></filter></defs>';
        document.body.append(svg);
      }
      const t = root.querySelector(".mi-goo__toggle");
      [...root.querySelectorAll(".mi-goo__item")].forEach((it, i) => { it.style.setProperty("--i", i); it.tabIndex = -1; });
      t.setAttribute("aria-expanded", "false");
      t.addEventListener("click", () => {
        const open = root.classList.toggle("is-open");
        t.setAttribute("aria-expanded", String(open));
        root.querySelectorAll(".mi-goo__item").forEach((it) => (it.tabIndex = open ? 0 : -1));
      });
    },

    /** 6. Icon swap: toggles data-state a/b (e.g. copy → check, play → pause). */
    iconSwap(el, state) {
      const next = state || (el.dataset.state === "b" ? "a" : "b");
      el.dataset.state = next;
      return next;
    },

    /** 7. Success check. */
    success(el) { el.classList.remove("is-on"); el.getBoundingClientRect(); el.classList.add("is-on"); },

    /** 8/9. Avatar group & card stack: number children with --i. */
    index(container) { [...container.children].forEach((c, i) => c.style.setProperty("--i", i)); },

    /** 10. Error state: shake once + invalid style + message. */
    error(input, message, msgEl) {
      input.classList.add("is-invalid");
      input.setAttribute("aria-invalid", "true");
      if (msgEl) { msgEl.textContent = message; msgEl.hidden = false; }
      if (MI.shake) MI.shake(input);
      input.addEventListener("input", () => { input.classList.remove("is-invalid"); input.removeAttribute("aria-invalid"); if (msgEl) msgEl.hidden = true; }, { once: true });
    },

    /** 11. Clear an input with a dissolve of its letters, then empty it. */
    clearDissolve(input) {
      const text = input.value;
      if (!text) return Promise.resolve();
      if (reduce()) { input.value = ""; input.dispatchEvent(new Event("input", { bubbles: true })); return Promise.resolve(); }
      const cs = getComputedStyle(input), r = input.getBoundingClientRect(), pr = input.offsetParent ? input.offsetParent.getBoundingClientRect() : { left: 0, top: 0 };
      const ov = document.createElement("div");
      ov.className = "mi-dissolve"; ov.setAttribute("aria-hidden", "true");
      Object.assign(ov.style, { left: (r.left - pr.left) + "px", top: (r.top - pr.top) + "px", height: r.height + "px", paddingLeft: cs.paddingLeft, paddingTop: cs.paddingTop, font: cs.font, color: cs.color, letterSpacing: cs.letterSpacing });
      [...text].forEach((ch, i) => { const s = document.createElement("span"); s.textContent = ch; s.style.setProperty("--d", i); s.style.setProperty("--dx", ((Math.random() - 0.5) * 12).toFixed(1) + "px"); ov.append(s); });
      (input.offsetParent || document.body).append(ov);
      input.value = ""; input.dispatchEvent(new Event("input", { bubbles: true }));
      return new Promise((res) => setTimeout(() => { ov.remove(); res(); }, 420 + text.length * 18));
    },

    /** 12. Skeleton → content reveal. */
    loaded(wrap) {
      const c = wrap.querySelector(".mi-load__content");
      if (c) [...c.children].forEach((ch, i) => ch.style.setProperty("--i", i));
      wrap.classList.add("is-loaded");
      wrap.setAttribute("aria-busy", "false");
    },

    /** 13. Split text into words for .mi-text-reveal and reveal when visible (once). */
    textReveal(el, { onView = true } = {}) {
      if (!el.dataset.split) {
        const words = el.textContent.trim().split(/(\s+)/);
        el.setAttribute("aria-label", el.textContent.trim());
        el.textContent = "";
        let i = 0;
        words.forEach((w) => {
          if (/^\s+$/.test(w)) { el.append(document.createTextNode(w)); return; }
          const s = document.createElement("span"); s.className = "w"; s.textContent = w; s.setAttribute("aria-hidden", "true"); s.style.setProperty("--i", i++); el.append(s);
        });
        el.dataset.split = "1";
      }
      el.classList.add("mi-text-reveal");
      if (!onView || !("IntersectionObserver" in global)) { el.classList.add("is-visible"); return; }
      const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { el.classList.add("is-visible"); io.disconnect(); } }), { threshold: 0.2 });
      io.observe(el);
    },

    /** 16. Dropdown morph: the button grows into the menu. */
    morph(root) {
      const btn = root.querySelector(":scope > button"), panel = root.querySelector(".mi-morph__panel");
      const size = () => { panel.style.setProperty("--bw", btn.offsetWidth + "px"); panel.style.setProperty("--bh", btn.offsetHeight + "px"); };
      [...panel.children].forEach((c, i) => c.style.setProperty("--i", i));
      size(); btn.setAttribute("aria-expanded", "false"); btn.setAttribute("aria-haspopup", "menu");
      const set = (open) => { size(); root.classList.toggle("is-open", open); btn.setAttribute("aria-expanded", String(open)); if (open) setTimeout(() => panel.querySelector("button, a, [tabindex]")?.focus(), 120); };
      btn.addEventListener("click", () => set(!root.classList.contains("is-open")));
      root.addEventListener("keydown", (e) => { if (e.key === "Escape" && root.classList.contains("is-open")) { set(false); btn.focus(); } });
      document.addEventListener("pointerdown", (e) => { if (!root.contains(e.target)) set(false); });
      return { open: () => set(true), close: () => set(false) };
    },

    /** 18. Like burst: ring of particles around a liked button (use with .mi-like). */
    likeBurst(btn, { count = 8, color = "var(--mi-danger)" } = {}) {
      if (reduce()) return;
      const host = btn; host.style.position = host.style.position || "relative";
      const r = btn.querySelector("svg") || btn;
      const br = btn.getBoundingClientRect(), ir = r.getBoundingClientRect();
      const cx = ir.left - br.left + ir.width / 2 - 3, cy = ir.top - br.top + ir.height / 2 - 3;
      for (let i = 0; i < count; i++) {
        const d = document.createElement("span"); d.className = "mi-like-burst"; d.style.left = cx + "px"; d.style.top = cy + "px"; d.style.background = color;
        host.append(d);
        const a = (i / count) * Math.PI * 2, dist = 16 + (i % 2) * 6;
        d.animate([{ transform: "translate(0,0) scale(1)", opacity: 1 }, { transform: `translate(${Math.cos(a) * dist}px, ${Math.sin(a) * dist}px) scale(.2)`, opacity: 0 }], { duration: 420, easing: EASE_OUT, fill: "forwards" }).onfinish = () => d.remove();
      }
    },
  };

  MI.sig = sig;
})(typeof window !== "undefined" ? window : globalThis);
