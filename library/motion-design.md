---
name: motion-design
roles: designer, developer
use-when: interface animation and polish
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Foundations and accessibility
- Import from `motion/react` only; never mix with `framer-motion`, and add `"use client"` to every file that uses it.
- Match `initial` to server-rendered output (for example via a client mount guard) to prevent hydration mismatches.
- Guard `window` and `navigator` with `typeof window !== "undefined"` so module evaluation stays SSR-safe.
- Honor `prefers-reduced-motion: reduce` by removing transforms and keeping opacity-only fades at 0.2s or less.
- Skip non-essential motion on low-end devices (`navigator.hardwareConcurrency <= 4`).
- Animate `transform` and `opacity` only; never animate `width`, `height`, `top`, `left`, `margin`, or `padding`.
- Keep durations, easings, distances, and spring configs in shared token/spring maps instead of inline numbers.
## UI patterns and layout
- Wrap conditional renders in `AnimatePresence` with a stable `key` on the direct child and an `exit` prop alongside `initial` and `animate`.
- Use `mode="wait"` for page transitions, `mode="sync"` for stacked toasts, and `mode="popLayout"` when removing items from reflowing lists.
- Keep list `staggerChildren` intervals between `0.05s` and `0.10s`.
- Avoid `layout` on subtrees with more than ~5 children or deep DOM; use `layout="position"` on text inside expanding containers.
- Set `viewport={{ once: true }}` on `whileInView` scroll reveals so elements do not re-animate on scroll-out.
- Give modals `role="dialog"`, `aria-modal="true"`, a focus trap, Escape-key close, and scroll lock.
## Gestures, SVG, and sequences
- Test `drag` interactions on touch devices, and check both `offset` and `velocity` on `onDragEnd` for swipes or dismiss sheets.
- Use `useMotionValue` and `useTransform` for frame-by-frame updates without re-renders; never call `new MotionValue()` during render.
- Attach `useAnimate` scope refs to a mounted DOM element before calling `animate()`, and return listener/`controls.stop` cleanup from `useEffect`.
- Pause infinite animations (spinners, shimmers, pulse dots) when `document.visibilityState === "hidden"`.
- Ensure SVG paths have equal command counts before morphing `d` attributes, and use `pathLength` (0 to 1) for draw-on effects.
## Interface polish details
- Match nested corner radii with `outer radius = inner radius + padding` when layers sit close together.
- Optically center asymmetric icons (play triangles, arrows, stars) with small offsets rather than relying on geometric centering.
- Apply `text-wrap: balance` on headings, `text-wrap: pretty` on short body copy, and `font-variant-numeric: tabular-nums` on changing numbers.
- Add a 1px neutral black/white alpha inset `outline` (`outline-offset: -1px`) on images so edges do not bleed into backgrounds.
- Never use `transition: all` or `will-change: all`; list exact properties, use CSS transitions for interruptible states, ~150ms exits, and `scale(0.96)` press feedback.
- Keep interactive hit areas at least 40x40px (ideally 44x44px) using non-overlapping pseudo-elements when icons are smaller.
## Check before done
- Reduced-motion mode removes transforms and caps fades at ≤ 0.2s, and SSR renders without hydration warnings.
- Every `AnimatePresence` child has a `key` and `exit` prop, and infinite loops pause on hidden tabs.
- No layout-property animations, `transition: all`, `will-change: all`, or sub-40px touch targets remain.
