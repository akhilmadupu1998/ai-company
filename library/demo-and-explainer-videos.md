---
name: demo-and-explainer-videos
roles: video-producer
use-when: recorded app demos and animated explainers
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Recorded UI demos (Playwright)
- Follow three phases: Discover, Rehearse (`--rehearse`), then Record; never skip straight to recording.
- In Discover, inspect every page's visible `input`, `select`, `textarea`, `button`, and `[contenteditable]` elements, plus `<select>` option values/texts (skip `"0"` or `"Select..."`) and table column headers.
- In Rehearse, run `ensureVisible` on every selector without recording and fail loudly if any element is missing.
- Record headless at `1280x720` (`recordVideo`), copy the random WebM output to a fixed filename, and capture popup pages explicitly.
- Structure the story as Entry, Context (pan), Action, Variation, and Result, clearing subtitles during long pauses.
- Re-inject the SVG arrow cursor and bottom subtitle bar (`< 60` chars, `Step N - Action`) after every page navigation.
- Pace actions naturally: `4s` after login, `3s` after navigation or final action, `2s` after clicks, `1.5-2s` between major steps, and `25-40ms` per typed character.
- Use `moveAndClick` (smooth mouse move before clicking), `typeSlowly`, smooth scrolling, and `panElements` (up to 6 items) instead of teleporting or instant-filling.
## Animated technical explainers (Manim)
- Use Manim (`manim` CLI, plus `ffmpeg` for post-processing) for graphs, workflows, architecture, or metric progressions where structure matters more than photorealism.
- Define a one-sentence visual thesis, break the story into 3 to 6 scenes where each proves one point, and write the scene outline before coding.
- Default to 16:9 landscape; run a low-quality smoke test first (`manim -ql scene.py SceneName`) before rendering higher quality.
- Use progressive reveal instead of full-screen clutter, and use motion to show state changes rather than busy filler.
- For network graphs, show the current cluttered graph before the optimized one, distinguishing low-signal clutter from high-signal bridges and warm-path nodes.
- Export one clean thumbnail/poster frame that reads well at social size.
## React video compositing (Remotion)
- Use Remotion for React compositing, UI layers, 3D, charts or data-driven video. Free for one person or a company of up to 3; larger companies need a paid licence. HyperFrames is our free default.
- Synchronize assets (`Img`, GIFs, video, audio, local/Google fonts) with the timeline, and measure DOM nodes or text to prevent overflow.
- Import `.srt` subtitles or transcribe audio with `@remotion/captions` for word-highlighted captions, and use Mediabunny to check decodability, dimensions, durations, or extract frames.
- Control pacing with `spring`/easing curves, sequencing (delay, trim, limit), and scene transitions.
## Common mistakes to avoid
- Assuming field types or UI features without running Discover first.
- Swallowing selector failures with silent `catch` blocks instead of logging visible elements.
- Forgetting to re-inject cursor and subtitle overlays after navigation, or letting the cursor teleport.
- Rendering high-quality Manim scenes before composition, spacing, and timing are stable.
## Check before done
- UI demo: Discover and `--rehearse` passed with all selectors visible at `1280x720`.
- UI demo: Cursor and `< 60`-char subtitles re-injected after every navigation, with `moveAndClick` and `typeSlowly`.
- Manim: 3–6 scenes, low-quality smoke test (`manim -ql`) passed, 16:9 MP4 and poster frame exported.
- Remotion: Assets, fonts, captions, and text/DOM measurements verified on the timeline.
- Output saved to a stable filename (WebM/MP4) with no silent errors in logs.
