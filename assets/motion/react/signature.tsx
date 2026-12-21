// SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
// Universal UX/UI Design — signature micro-interactions for React + Motion (motion/react).
// Same specs as assets/motion/signature.css (references/micro-interactions.md §3b). All respect reduced motion.
"use client";
import { useEffect, useRef, useState } from "react";
import { AnimatePresence, motion, useMotionValue, useReducedMotion, useSpring, useTransform } from "motion/react";
import { ease, spring } from "./presets";

/** 1. 3D tilt card. */
export function TiltCard({ children, max = 8, className = "" }: { children: React.ReactNode; max?: number; className?: string }) {
  const reduce = useReducedMotion();
  const px = useMotionValue(0.5), py = useMotionValue(0.5);
  const rx = useSpring(useTransform(py, [0, 1], [max, -max]), { stiffness: 300, damping: 30 });
  const ry = useSpring(useTransform(px, [0, 1], [-max, max]), { stiffness: 300, damping: 30 });
  return (
    <motion.div
      className={className}
      style={reduce ? undefined : { rotateX: rx, rotateY: ry, transformPerspective: 800 }}
      onPointerMove={(e) => {
        if (e.pointerType !== "mouse") return;
        const r = e.currentTarget.getBoundingClientRect();
        px.set((e.clientX - r.left) / r.width); py.set((e.clientY - r.top) / r.height);
      }}
      onPointerLeave={() => { px.set(0.5); py.set(0.5); }}
      data-testid="tilt"
    >
      {children}
    </motion.div>
  );
}

/** 2. Number pop-in: only changed digits roll in (keyed by position from the right). */
export function NumberPop({ value, format = (n: number) => n.toLocaleString() }: { value: number; format?: (n: number) => string }) {
  const reduce = useReducedMotion();
  const chars = [...format(value)];
  return (
    <span aria-label={format(value)} style={{ display: "inline-flex", overflow: "hidden", fontVariantNumeric: "tabular-nums" }}>
      {chars.map((ch, i) => {
        const fromRight = chars.length - 1 - i;
        return (
          <AnimatePresence key={fromRight} mode="popLayout" initial={false}>
            <motion.span
              key={ch + "-" + fromRight}
              aria-hidden
              data-digit
              initial={reduce ? { opacity: 0 } : { y: "70%", opacity: 0, filter: "blur(4px)" }}
              animate={{ y: 0, opacity: 1, filter: "blur(0px)" }}
              exit={reduce ? { opacity: 0 } : { y: "-70%", opacity: 0, filter: "blur(4px)" }}
              transition={{ duration: 0.38, ease: ease.out, delay: fromRight * 0.03 }}
              style={{ display: "inline-block" }}
            >
              {ch}
            </motion.span>
          </AnimatePresence>
        );
      })}
    </span>
  );
}

/** 3. Text state swap (button labels: บันทึก → กำลังบันทึก… → บันทึกแล้ว). */
export function TextSwap({ text }: { text: string }) {
  const reduce = useReducedMotion();
  return (
    <motion.span layout={!reduce} transition={spring.snappy} style={{ display: "inline-grid", overflow: "hidden", verticalAlign: "bottom" }} aria-live="polite">
      <AnimatePresence mode="popLayout" initial={false}>
        <motion.span
          key={text}
          data-swap-text
          initial={reduce ? { opacity: 0 } : { y: "80%", opacity: 0, filter: "blur(3px)" }}
          animate={{ y: 0, opacity: 1, filter: "blur(0px)" }}
          exit={reduce ? { opacity: 0 } : { y: "-80%", opacity: 0, filter: "blur(3px)", transition: { duration: 0.2, ease: ease.in } }}
          transition={{ duration: 0.26, ease: ease.out }}
          style={{ gridArea: "1 / 1", whiteSpace: "nowrap" }}
        >
          {text}
        </motion.span>
      </AnimatePresence>
    </motion.span>
  );
}

/** 6. Icon swap (e.g. copy → check). */
export function IconSwap({ show, a, b }: { show: "a" | "b"; a: React.ReactNode; b: React.ReactNode }) {
  const reduce = useReducedMotion();
  const v = reduce
    ? { initial: { opacity: 0 }, animate: { opacity: 1 }, exit: { opacity: 0 } }
    : { initial: { opacity: 0, scale: 0.5, rotate: -45, filter: "blur(2px)" }, animate: { opacity: 1, scale: 1, rotate: 0, filter: "blur(0px)" }, exit: { opacity: 0, scale: 0.5, rotate: 45, filter: "blur(2px)" } };
  return (
    <span style={{ display: "inline-grid", placeItems: "center" }}>
      <AnimatePresence mode="popLayout" initial={false}>
        <motion.span key={show} data-icon={show} {...v} transition={{ duration: 0.26, ease: ease.out }} style={{ gridArea: "1 / 1", display: "inline-flex" }}>
          {show === "a" ? a : b}
        </motion.span>
      </AnimatePresence>
    </span>
  );
}

/** 7. Success check: circle draws, tick draws, settle. */
export function SuccessCheck({ done, size = 56 }: { done: boolean; size?: number }) {
  return (
    <motion.svg width={size} height={size} viewBox="0 0 56 56" fill="none" stroke="currentColor" strokeWidth={3} strokeLinecap="round" strokeLinejoin="round"
      animate={done ? { scale: [1, 1.06, 1] } : { scale: 1 }} transition={{ delay: 0.52, duration: 0.3 }} role="img" aria-label={done ? "สำเร็จ" : undefined} data-testid="success">
      <motion.circle cx={28} cy={28} r={24} initial={{ pathLength: 0 }} animate={{ pathLength: done ? 1 : 0 }} transition={{ duration: 0.38, ease: ease.out }} />
      <motion.path d="M17 29l7 7 15-16" initial={{ pathLength: 0 }} animate={{ pathLength: done ? 1 : 0 }} transition={{ duration: 0.24, ease: ease.out, delay: done ? 0.3 : 0 }} />
    </motion.svg>
  );
}

/** 13. Text reveal: words rise out of blur, once, when in view. */
export function TextReveal({ text, as: Tag = "p" }: { text: string; as?: "p" | "h1" | "h2" | "h3" }) {
  const reduce = useReducedMotion();
  const words = text.split(" ");
  return (
    <Tag aria-label={text}>
      {words.map((w, i) => (
        <motion.span key={i} aria-hidden data-word style={{ display: "inline-block", whiteSpace: "pre" }}
          initial={reduce ? { opacity: 0 } : { opacity: 0, y: "35%", filter: "blur(8px)" }}
          whileInView={{ opacity: 1, y: 0, filter: "blur(0px)" }} viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.52, ease: ease.out, delay: Math.min(i, 24) * 0.035 }}>
          {w + (i < words.length - 1 ? " " : "")}
        </motion.span>
      ))}
    </Tag>
  );
}

/** 16. Dropdown that morphs out of its own button (shared layout). */
export function MorphMenu({ label, items, onSelect }: { label: string; items: string[]; onSelect?: (i: string) => void }) {
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const close = (e: PointerEvent) => { if (ref.current && !ref.current.contains(e.target as Node)) setOpen(false); };
    document.addEventListener("pointerdown", close);
    return () => document.removeEventListener("pointerdown", close);
  }, []);
  return (
    <div ref={ref} style={{ position: "relative", display: "inline-block" }} onKeyDown={(e) => e.key === "Escape" && setOpen(false)}>
      <AnimatePresence initial={false} mode="popLayout">
        {!open ? (
          <motion.button key="btn" layoutId="morph" aria-haspopup="menu" aria-expanded={false} onClick={() => setOpen(true)} transition={spring.snappy}
            style={{ height: 44, padding: "0 16px", borderRadius: 8, border: "1px solid #D9D6CC", background: "#fff" }}>
            <motion.span layout="position">{label} ▾</motion.span>
          </motion.button>
        ) : (
          <motion.div key="menu" layoutId="morph" role="menu" transition={spring.snappy}
            style={{ minWidth: 220, padding: 6, borderRadius: 12, border: "1px solid #D9D6CC", background: "#fff", boxShadow: "0 16px 40px -16px rgb(20 20 20 / .3)" }}>
            {items.map((it, i) => (
              <motion.button key={it} role="menuitem" initial={{ opacity: 0, y: -4 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.08 + i * 0.03, duration: 0.16 }}
                onClick={() => { onSelect?.(it); setOpen(false); }}
                style={{ display: "block", width: "100%", textAlign: "left", padding: "8px 12px", border: 0, background: "none", borderRadius: 6 }}>
                {it}
              </motion.button>
            ))}
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}

/** 18. Like button with pop and a particle ring. */
export function LikeButton({ initial = false, label = "ถูกใจ" }: { initial?: boolean; label?: string }) {
  const [liked, setLiked] = useState(initial);
  const [burst, setBurst] = useState(0);
  const reduce = useReducedMotion();
  return (
    <button aria-pressed={liked} onClick={() => { setLiked((l) => !l); if (!liked) setBurst((b) => b + 1); }}
      style={{ position: "relative", display: "inline-flex", gap: 8, alignItems: "center", height: 44, padding: "0 16px", borderRadius: 999, border: "1px solid #D9D6CC", background: "#fff", color: liked ? "#B3261E" : "inherit" }}>
      <span style={{ position: "relative", display: "inline-flex" }}>
        <motion.svg width={20} height={20} viewBox="0 0 24 24" fill="currentColor" animate={liked && !reduce ? { scale: [1, 1.25, 1] } : { scale: 1 }} transition={{ duration: 0.3, ease: ease.out }} aria-hidden>
          <path d="M12 21s-7-4.4-9.3-9A5.4 5.4 0 0 1 12 6a5.4 5.4 0 0 1 9.3 6c-2.3 4.6-9.3 9-9.3 9z" />
        </motion.svg>
        {!reduce && burst > 0 && liked && (
          <span key={burst} aria-hidden>
            {Array.from({ length: 8 }).map((_, i) => {
              const a = (i / 8) * Math.PI * 2, d = 16 + (i % 2) * 6;
              return <motion.span key={i} data-particle initial={{ x: 0, y: 0, opacity: 1, scale: 1 }} animate={{ x: Math.cos(a) * d, y: Math.sin(a) * d, opacity: 0, scale: 0.2 }} transition={{ duration: 0.42, ease: ease.out }}
                style={{ position: "absolute", left: 7, top: 7, width: 6, height: 6, borderRadius: 3, background: "currentColor" }} />;
            })}
          </span>
        )}
      </span>
      {label}
    </button>
  );
}
