---
name: brand-and-design-system
roles: designer
use-when: Making a logo, a brand look, or a consistent set of components
learned-from: affaan-m/ECC@2.2.3, anthropics/knowledge-work-plugins@cda82fc, Leonxlnx/taste-skill@033b4aa, pbakaus/impeccable@4216d6b, nextlevelbuilder/ui-ux-pro-max-skill@336a501
updated: 2026-12-28
---

## Brand first
Write three words it should feel like and three it shouldn't. Collect the existing look before changing it: refining keeps the identity, redesigning replaces it. Ask which one is wanted.
## Logo
- Name alone is fine if a symbol adds no idea.
- Must work in one color, on light and dark, and at 16 px. View it at that size, not zoomed in.
- Few simple shapes. Openings stay open when small. Check it doesn't accidentally look like a face or another brand.
- Pictures or characters: Gemini images, several versions at once. Simple marks: SVG.
- Never use a real person's likeness, or a known brand's shapes, without written permission.
- Deliver SVG, favicon, 1024 px PNG, one-color version.
## Design system
- Audit before building: count the different colors, sizes and spacings in use. Merge near-duplicates.
- Name by job (`text-muted`, `danger`), not by look (`gray-500`).
- Cover most components simply before perfecting a few.
- Each component: normal, hover, focus, active, disabled, loading, error, plus keyboard use.
- Breaking change: say how to move over.
## Pick the mode
Persuade (landing page), operate (tool used daily), read (article), experience (story). A daily tool needs calm and density; a landing page needs one bold idea.
## Also
- Every screen also needs empty, partly filled, success and no-permission states.
- Avoid the AI look: purple gradients, glass panels, blobs, cards inside cards, one color for everything.
- Hover and longer labels never move the layout. Check on a real phone width, not only in code.
- No brand yet? `use style "kind of business"` gives colors, font pairs and mistakes to avoid. Treat them as a first idea, then make them ours.
