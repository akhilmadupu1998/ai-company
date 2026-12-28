---
name: system-design
roles: architect, developer
use-when: Designing a system, API or database, or changing a live one
learned-from: addyosmani/agent-skills@702dac3, affaan-m/ECC@2.2.3, anthropics/knowledge-work-plugins@cda82fc, mattpocock/skills@a4351dd
updated: 2026-12-28
---

## Order
Needs and limits, rough shape, the hardest part in detail, what breaks at 10x, trade-offs, what to revisit as it grows. Draw it: `~/ai-company/tools/use diagram in.d2 out.svg`.
## Structure
- Deletion test: if removing a part makes the complexity vanish, it was only passing things along. Remove it.
- Don't add a plug-in point for one implementation. Two make it real.
- Anything users can observe (order, timing, error text) will be relied on. Decide it on purpose.
## API
- Check outside data at the edge only. Add optional fields; never change the meaning of existing ones.
- Actions that may repeat (pay, send) need a key made from the intent (`charge:order-123`), not from the attempt. Claim it with a unique constraint, not check-then-insert. Same key with different content is an error.
- Keep those keys longer than the longest possible retry.
## Database
- Money as exact decimal or whole cents, never float. Times with a time zone.
- Combined index: equality columns first, range column last. Page by "after this id" for long lists.
- Never mix a structure change and a data change in one migration.
- Rename safely: add new, write both, copy in batches, compare, switch reads, then drop old.
- On a big live table, build indexes without locking and set a short lock timeout.
## Done when
Main flow, failure of each outside part, and the undo path are all written down.
## Also
- Write big choices in numbered notes beside the code: why, what was rejected and why, and status (proposed, accepted, replaced by).
