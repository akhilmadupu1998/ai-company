---
name: accessibility
roles: designer, qa-tester, developer
use-when: Checking or fixing a screen so everyone can use it
learned-from: addyosmani/agent-skills@702dac3, addyosmani/web-quality-skills@afa8da9, affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Order
Fix the plain HTML first, add ARIA only where HTML can't do it, then retest.
## Checks
- [ ] Everything works by keyboard: Tab order makes sense, focus is visible and not hidden behind sticky bars
- [ ] Contrast 4.5:1 for text; 3:1 for large text, icons and field borders, including placeholder and hover
- [ ] 200% zoom and 320 px wide: nothing cut off
- [ ] Touch targets at least 24 px, 44 px for main actions
- [ ] Images described, or marked decorative with empty alt text
- [ ] Never color alone: errors have text, linked to the field, and focus goes to the first one
- [ ] Anything dragged also works with buttons
- [ ] Reduced-motion setting respected
- [ ] Paste and password managers work at login; no re-typing the same information
- [ ] Page language set
## Traps
- Real `<button>`s already handle Enter and Space. Adding key handlers fires twice.
- Removing the focus outline without a replacement.
## Tools and honesty
`~/ai-company/tools/use page <url> <folder>` finds common problems. It can't find most barriers, so a clean result is **not** "accessible". Say which checks were by hand, and list screen reader tests as not done unless someone did them.
## Also
- Open windows keep focus inside, close with Escape and give focus back to the button that opened them.
- Changes without a page reload (saved, failed, loading) are announced to screen readers.
- Every field has a real label, not only a placeholder. Every icon-only button has a text name.
- Never put `aria-hidden` on something that can take focus.
