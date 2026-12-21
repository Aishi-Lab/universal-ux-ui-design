// SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
// Animated icon template — the "Its Hover" pattern (itshover.com, Apache-2.0), rewritten as a generic starter.
// Idea: the icon is a normal SVG; motion runs only when its *control* is hovered/focused, once, then returns.
// The parent can also trigger it imperatively (e.g. after "Saved") through the ref handle.
//
// Usage:
//   const ref = useRef<AnimatedIconHandle>(null);
//   <button onPointerEnter={() => ref.current?.start()} onPointerLeave={() => ref.current?.stop()}
//           onFocus={() => ref.current?.start()} onBlur={() => ref.current?.stop()}>
//     <BellIcon ref={ref} size={20} /> แจ้งเตือน
//   </button>
"use client";
import { forwardRef, useCallback, useImperativeHandle } from "react";
import { motion, useAnimate, useReducedMotion } from "motion/react";

export type AnimatedIconHandle = { start: () => void; stop: () => void };
export type AnimatedIconProps = {
  size?: number;
  color?: string;
  strokeWidth?: number;
  className?: string;
  /** Animate on the icon's own hover too (when it isn't inside a button). */
  selfHover?: boolean;
};

/** Example 1: bell — rings (rotate around top) on hover. */
export const BellIcon = forwardRef<AnimatedIconHandle, AnimatedIconProps>(function BellIcon(
  { size = 24, color = "currentColor", strokeWidth = 2, className = "", selfHover = false },
  ref,
) {
  const [scope, animate] = useAnimate();
  const reduce = useReducedMotion();

  const start = useCallback(() => {
    if (reduce) return;
    animate(".bell", { rotate: [0, -14, 12, -8, 5, 0] }, { duration: 0.6, ease: "easeOut" });
    animate(".clapper", { x: [0, -1.5, 1.5, -1, 0] }, { duration: 0.6, ease: "easeOut", delay: 0.04 });
  }, [animate, reduce]);

  const stop = useCallback(() => {
    animate(".bell", { rotate: 0 }, { duration: 0.2 });
    animate(".clapper", { x: 0 }, { duration: 0.2 });
  }, [animate]);

  useImperativeHandle(ref, () => ({ start, stop }), [start, stop]);

  return (
    <motion.svg
      ref={scope}
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke={color}
      strokeWidth={strokeWidth}
      strokeLinecap="round"
      strokeLinejoin="round"
      className={className}
      aria-hidden="true"
      onHoverStart={selfHover ? start : undefined}
      onHoverEnd={selfHover ? stop : undefined}
    >
      <motion.g className="bell" style={{ originX: "50%", originY: "10%" }}>
        <path d="M6 8a6 6 0 1 1 12 0c0 7 3 9 3 9H3s3-2 3-9" />
      </motion.g>
      <motion.path className="clapper" d="M10.3 21a1.94 1.94 0 0 0 3.4 0" />
    </motion.svg>
  );
});

/** Example 2: arrow — nudges toward its direction (for "Next", "Continue"). */
export const ArrowRightIcon = forwardRef<AnimatedIconHandle, AnimatedIconProps>(function ArrowRightIcon(
  { size = 24, color = "currentColor", strokeWidth = 2, className = "" },
  ref,
) {
  const [scope, animate] = useAnimate();
  const reduce = useReducedMotion();
  const start = useCallback(() => { if (!reduce) animate(scope.current, { x: 3 }, { type: "spring", duration: 0.3, bounce: 0 }); }, [animate, reduce, scope]);
  const stop = useCallback(() => { animate(scope.current, { x: 0 }, { type: "spring", duration: 0.3, bounce: 0 }); }, [animate, scope]);
  useImperativeHandle(ref, () => ({ start, stop }), [start, stop]);
  return (
    <motion.svg ref={scope} width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color}
      strokeWidth={strokeWidth} strokeLinecap="round" strokeLinejoin="round" className={className} aria-hidden="true">
      <path d="M5 12h14" /><path d="m13 6 6 6-6 6" />
    </motion.svg>
  );
});

/** Example 3: check — draws its path (success feedback, trigger via ref after an action). */
export const CheckIcon = forwardRef<AnimatedIconHandle, AnimatedIconProps>(function CheckIcon(
  { size = 24, color = "currentColor", strokeWidth = 2, className = "" },
  ref,
) {
  const [scope, animate] = useAnimate();
  const start = useCallback(() => { animate("path", { pathLength: [0, 1] }, { duration: 0.24, ease: [0.22, 1, 0.36, 1] }); }, [animate]);
  const stop = useCallback(() => {}, []);
  useImperativeHandle(ref, () => ({ start, stop }), [start, stop]);
  return (
    <motion.svg ref={scope} width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={color}
      strokeWidth={strokeWidth} strokeLinecap="round" strokeLinejoin="round" className={className} aria-hidden="true">
      <motion.path d="M20 6 9 17l-5-5" initial={{ pathLength: 1 }} />
    </motion.svg>
  );
});
