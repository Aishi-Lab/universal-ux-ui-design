// SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
// Universal UX/UI Design — micro-interaction recipes for React + Motion.
// Each recipe follows references/micro-interactions.md (gate → purpose → tokens → reduced motion).
"use client";
import { useId, useRef, useState } from "react";
import { AnimatePresence, LayoutGroup, motion, useReducedMotion } from "motion/react";
import { backdrop, dur, ease, fadeOnly, list, listItem, modal, popover, press, sheet, spring, toast } from "./presets";
import { ArrowRightIcon, type AnimatedIconHandle } from "./AnimatedIcon";

/** 1. Primary button: press scale, icon nudge on hover/focus, loading keeps width. */
export function PrimaryButton({ children, onClick }: { children: React.ReactNode; onClick: () => Promise<void> }) {
  const icon = useRef<AnimatedIconHandle>(null);
  const [busy, setBusy] = useState(false);
  return (
    <motion.button
      {...press}
      aria-busy={busy}
      disabled={busy}
      onClick={async () => { setBusy(true); try { await onClick(); } finally { setBusy(false); } }}
      onPointerEnter={() => icon.current?.start()}
      onPointerLeave={() => icon.current?.stop()}
      onFocus={() => icon.current?.start()}
      onBlur={() => icon.current?.stop()}
      className="inline-grid place-items-center rounded-md bg-accent px-5 h-11 font-semibold text-on-accent"
    >
      <AnimatePresence mode="popLayout" initial={false}>
        {busy ? (
          <motion.span key="spin" className="mi-spinner" initial={{ opacity: 0, scale: 0.8 }} animate={{ opacity: 1, scale: 1 }} exit={{ opacity: 0 }} transition={{ duration: dur.fast }} />
        ) : (
          <motion.span key="label" className="flex items-center gap-2" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={{ duration: dur.fast }}>
            {children} <ArrowRightIcon ref={icon} size={18} />
          </motion.span>
        )}
      </AnimatePresence>
    </motion.button>
  );
}

/** 2. Tabs with a shared-layout indicator (layoutId). Content cross-fades, never slides. */
export function Tabs({ tabs }: { tabs: { id: string; label: string; content: React.ReactNode }[] }) {
  const [active, setActive] = useState(tabs[0].id);
  const group = useId();
  const reduce = useReducedMotion();
  return (
    <LayoutGroup id={group}>
      <div role="tablist" className="relative flex gap-1 border-b border-border">
        {tabs.map((t) => (
          <button key={t.id} role="tab" aria-selected={active === t.id} onClick={() => setActive(t.id)} className="relative h-11 px-4">
            {t.label}
            {active === t.id && (
              <motion.span layoutId="tab-indicator" className="absolute inset-x-0 -bottom-px h-0.5 bg-accent" transition={reduce ? { duration: 0 } : spring.snappy} />
            )}
          </button>
        ))}
      </div>
      <AnimatePresence mode="wait" initial={false}>
        <motion.div key={active} role="tabpanel" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={{ duration: dur.fast }}>
          {tabs.find((t) => t.id === active)?.content}
        </motion.div>
      </AnimatePresence>
    </LayoutGroup>
  );
}

/** 3. Dropdown anchored to its trigger. */
export function Dropdown({ label, items }: { label: string; items: string[] }) {
  const [open, setOpen] = useState(false);
  const reduce = useReducedMotion();
  return (
    <div className="relative inline-block">
      <button aria-expanded={open} onClick={() => setOpen((o) => !o)} className="h-11 px-4">{label}</button>
      <AnimatePresence>
        {open && (
          <motion.ul role="menu" variants={fadeOnly(reduce, popover)} initial="hidden" animate="visible" exit="hidden"
            style={{ transformOrigin: "top left" }} className="absolute left-0 mt-2 min-w-48 rounded-md border border-border bg-surface p-1 shadow-md">
            {items.map((i) => <li key={i} role="menuitem" className="rounded px-3 py-2 hover:bg-neutral-100">{i}</li>)}
          </motion.ul>
        )}
      </AnimatePresence>
    </div>
  );
}

/** 4. Modal (centered) and 5. Bottom sheet with drag-to-dismiss. */
export function Modal({ open, onClose, children }: { open: boolean; onClose: () => void; children: React.ReactNode }) {
  const reduce = useReducedMotion();
  return (
    <AnimatePresence>
      {open && (
        <motion.div className="fixed inset-0 z-50 grid place-items-center" initial="hidden" animate="visible" exit="hidden">
          <motion.div variants={backdrop} className="absolute inset-0 bg-black/45" onClick={onClose} />
          <motion.div role="dialog" aria-modal="true" variants={fadeOnly(reduce, modal)} className="relative w-[min(560px,92vw)] rounded-lg bg-surface p-6">
            {children}
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}

export function BottomSheet({ open, onClose, children }: { open: boolean; onClose: () => void; children: React.ReactNode }) {
  return (
    <AnimatePresence>
      {open && (
        <motion.div className="fixed inset-0 z-50" initial="hidden" animate="visible" exit="hidden">
          <motion.div variants={backdrop} className="absolute inset-0 bg-black/40" onClick={onClose} />
          <motion.div
            role="dialog" aria-modal="true" variants={sheet("bottom")}
            drag="y" dragConstraints={{ top: 0, bottom: 0 }} dragElastic={{ top: 0, bottom: 0.6 }}
            onDragEnd={(_, i) => { if (i.offset.y > 120 || i.velocity.y > 600) onClose(); }}
            className="absolute inset-x-0 bottom-0 rounded-t-2xl bg-surface p-6 pb-10"
          >
            <div className="mx-auto mb-4 h-1 w-10 rounded-full bg-neutral-300" aria-hidden />
            {children}
          </motion.div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}

/** 6. Toast stack: layout animation re-stacks remaining toasts smoothly. */
export function ToastStack({ toasts, dismiss }: { toasts: { id: number; text: string }[]; dismiss: (id: number) => void }) {
  return (
    <div className="fixed bottom-4 right-4 z-50 grid gap-2" role="status" aria-live="polite">
      <AnimatePresence initial={false}>
        {toasts.map((t) => (
          <motion.div key={t.id} layout variants={toast} initial="hidden" animate="visible" exit="hidden"
            drag="x" dragConstraints={{ left: 0, right: 0 }} onDragEnd={(_, i) => Math.abs(i.offset.x) > 80 && dismiss(t.id)}
            className="rounded-md bg-neutral-900 px-4 py-3 text-white">
            {t.text}
          </motion.div>
        ))}
      </AnimatePresence>
    </div>
  );
}

/** 7. List with capped stagger + animated reorder/remove (layout). */
export function AnimatedList({ items, onRemove }: { items: { id: string; title: string }[]; onRemove: (id: string) => void }) {
  return (
    <motion.ul variants={list} initial="hidden" animate="visible" className="grid gap-2">
      <AnimatePresence initial={false}>
        {items.map((it, i) => (
          <motion.li key={it.id} layout variants={listItem} custom={Math.min(i, 7)}
            exit={{ opacity: 0, scale: 0.98, transition: { duration: dur.fast, ease: ease.in } }}
            transition={spring.snappy} className="flex items-center justify-between rounded-md border border-border p-3">
            {it.title}
            <button onClick={() => onRemove(it.id)} aria-label={`ลบ ${it.title}`}>×</button>
          </motion.li>
        ))}
      </AnimatePresence>
    </motion.ul>
  );
}
