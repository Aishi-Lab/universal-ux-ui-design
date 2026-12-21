// SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
// Universal UX/UI Design — Motion (motion/react) presets
// npm i motion   ·   import { motion, AnimatePresence } from "motion/react"
// Values mirror references/micro-interactions.md and motion.css tokens.
import type { Transition, Variants } from "motion/react";

export const ease = {
  out: [0.22, 1, 0.36, 1],
  inOut: [0.65, 0, 0.35, 1],
  in: [0.55, 0, 1, 0.45],
  sheet: [0.32, 0.72, 0, 1],
} as const;

export const dur = { instant: 0.08, fast: 0.14, base: 0.2, slow: 0.28, sheet: 0.38 } as const;

export const spring = {
  snappy: { type: "spring", duration: 0.3, bounce: 0 },
  smooth: { type: "spring", duration: 0.45, bounce: 0.1 },
  bouncy: { type: "spring", duration: 0.5, bounce: 0.25 },
  gesture: { type: "spring", stiffness: 500, damping: 40 },
} satisfies Record<string, Transition>;

/** Button / card press. <motion.button {...press}> */
export const press = {
  whileTap: { scale: 0.97 },
  transition: { duration: dur.fast, ease: ease.out },
};

/** Popover / dropdown anchored to its trigger (set style={{ transformOrigin }}). */
export const popover: Variants = {
  hidden: { opacity: 0, y: -4, scale: 0.96, transition: { duration: 0.12, ease: ease.in } },
  visible: { opacity: 1, y: 0, scale: 1, transition: { duration: 0.18, ease: ease.out } },
};

/** Modal panel (centered). Backdrop: fade only. */
export const modal: Variants = {
  hidden: { opacity: 0, scale: 0.96, transition: { duration: 0.16, ease: ease.in } },
  visible: { opacity: 1, scale: 1, transition: { duration: 0.24, ease: ease.out } },
};
export const backdrop: Variants = {
  hidden: { opacity: 0, transition: { duration: 0.16 } },
  visible: { opacity: 1, transition: { duration: 0.2 } },
};

/** Bottom sheet / drawer. */
export const sheet = (side: "bottom" | "right" | "left" = "bottom"): Variants => {
  const off = side === "bottom" ? { y: "100%" } : { x: side === "right" ? "100%" : "-100%" };
  return {
    hidden: { ...off, transition: { duration: 0.24, ease: ease.in } },
    visible: { x: 0, y: 0, transition: { duration: dur.sheet, ease: ease.sheet } },
  };
};

/** Toast in from the bottom, out the same way, faster. */
export const toast: Variants = {
  hidden: { opacity: 0, y: "100%", transition: { duration: 0.18, ease: ease.in } },
  visible: { opacity: 1, y: 0, transition: { duration: dur.slow, ease: ease.out } },
};

/** List with capped stagger: parent variants + item variants. */
export const list: Variants = {
  hidden: {},
  visible: { transition: { staggerChildren: 0.04, delayChildren: 0, staggerDirection: 1 } },
};
export const listItem: Variants = {
  hidden: { opacity: 0, y: 6 },
  visible: { opacity: 1, y: 0, transition: { duration: dur.slow, ease: ease.out } },
};

/** Reduced-motion aware variant: pass useReducedMotion() result. */
export const fadeOnly = (reduce: boolean | null, v: Variants): Variants =>
  reduce
    ? Object.fromEntries(Object.entries(v).map(([k, val]) => [k, { opacity: (val as { opacity?: number }).opacity ?? 1, transition: { duration: dur.fast } }]))
    : v;
