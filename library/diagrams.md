---
name: diagrams
roles: architect, designer, content-creator
use-when: any diagram, flowchart, timeline or map of how something works
learned-from: cathrynlavery/diagram-design@987b526
updated: 2026-12-28
---

## Should it be a diagram?
Only if it teaches more than a good paragraph. A list is a list; comparing features is a table.
## Pick one kind
| The reader asks | Use |
|---|---|
| What are the parts and how do they connect? | Architecture |
| What happens next, and what if? | Flowchart |
| Who says what to whom, in order? | Sequence |
| Who does which step? | Swimlane |
| What states can it be in? | State |
| What data exists and how is it linked? | Data model |
| When? | Timeline |
| Which to choose, on two scales? | Quadrant |
Two questions in one picture means two diagrams.
## Rules
1. At most 9 boxes and 12 arrows. More: an overview plus a detail picture.
2. Delete until it breaks. Two boxes that always go together are one. A link that is obvious from the layout goes.
3. One accent color on the 1-2 things that matter most. Everything else is quiet.
4. Arrows are straight or right-angled, never pass behind another box and don't share a line. Avoid crossings.
5. Arrow words: 1-3, beside the line. An arrow without words must be obvious.
6. Same shape means same kind of thing. Add a legend if there are more than 2 kinds.
7. Time and flow run left to right or top to bottom, not both.
8. Title says the point: "Orders wait in one queue", not "Architecture".
## Make it
- Quick and exact: write D2, then `use diagram in.d2 out.svg`. A code project's links: `use codemap <folder> out.d2` first.
- For a post, slide or page: HTML with inline SVG on a 4 px grid, in the brand's fonts and colors.
- Facts come from the code or the Owner, not from what is usual. Mark anything guessed.
## Check
Open it as an image at the size it will be seen. Read every label. Follow every arrow. Ask: what would someone new get wrong?
