---
name: product-spec
roles: product-manager
use-when: Writing requirements, user stories or a roadmap
learned-from: addyosmani/agent-skills@702dac3, affaan-m/ECC@2.2.3, phuryn/pm-skills@9af7bfd
updated: 2026-12-28
---

## Requirements (1-2 pages)
Problem and who has it | today's workaround | value in one line | what's in | **what's out** | success measure with a number | assumptions | open questions.
- Missing the problem, the user or the measure? Ask at most 3 questions in one message, then write.
- Turn vague words into tests: "fast" becomes "main content shows within 2.5 seconds".
- Leave out empty sections. Tell the reader what you skipped.
## Stories
"As a [person], I want [action], so that [benefit]" with 4-6 Given/When/Then checks covering the normal, empty, wrong-input and no-permission cases.
## Several features in one request
List them as separate pieces, show which depends on which, and get the order agreed before detailing any.
## Limits to give builders
Always do | ask first | never do.
## Roadmap
Write outcomes: "Help [who] do [what] so that [result]". Use now / next / later or quarters, not exact dates.
## Changes later
Shipped behavior changes get a short "what changes" note, merged into the spec after release. New ideas midway go to **Later**, not into the current version.
## Done when
A builder can start without asking, and a tester can fail it without asking.
## Also
- Look in the code and documents for facts before asking. Never guess a business rule from code.
- Each check also says what must **not** happen and how it will be tested.
- Logins, data moves and breaking changes need a yes before work starts.
- Before writing, question the plan one point at a time, hardest first, with a suggested answer for each. Stop when nothing left would change what gets built.
