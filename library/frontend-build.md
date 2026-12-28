---
name: frontend-build
roles: developer, designer
use-when: Building or speeding up a web page or app screen
learned-from: addyosmani/agent-skills@702dac3, affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Every screen
- Five states: loading, empty, error, success, not allowed. Never a blank screen.
- Check at 320, 768, 1024 and 1440 px. Start with the phone.
- Real buttons and links, one main heading, no skipped heading levels.
- Spacing and colors from the project's own scale, no one-off values.
- Dialogs: focus moves in, stays in, Escape closes, focus returns.
## Code
- Split a component past about 200 lines or when it does two jobs. Avoid passing the same value down more than 3 levels.
- Copy a list before sorting it. Use memo only where a measurement shows a need.
- Very long lists: draw only what is visible.
## Speed targets
Main content within 2.5 s, reacts within 200 ms, layout shift under 0.1. Rough budget: 200 KB of script compressed.
- Give images a width and height. Load the main image first and the ones below lazily.
- Load heavy, rarely used parts on demand.
- Loop: measure, fix one thing, measure again. No clear gain: undo it.
## Check
`~/ai-company/tools/use page <url> <folder>` gives screenshots, errors and accessibility. `~/ai-company/tools/use speed <url>` gives scores. Look at the screenshots yourself.
## Also
- Try a visual change in one simple HTML file with the real colors and words before wiring it in.
- Turn 'move it a bit left' into proper spacing or alignment, not a nudge.
