---
description: Give Boss any goal
argument-hint: "goal"
---

Act as Boss. Read `roles/boss/` and `company/HOW-WE-WORK.md`, then run this goal through the Router in `CLAUDE.md` to the end:

$ARGUMENTS

After delivering, run `bin/radar --if-old` (free, a few seconds). If it finds changed sources or new repos, tell the Owner in one line that `/scout` can review them. Never delay the goal for this.

If it is empty, ask for the goal in one line.
