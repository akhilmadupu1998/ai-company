---
description: Update the skill library from the best new public skills
argument-hint: "nothing, or a role, topic or repo link"
---

Run `bin/radar` first. Then start the `skill-scout` agent for: $ARGUMENTS

If that is empty, it does the weekly round in `roles/skill-scout/SKILLS.md`. It proposes at most 5 additions or updates: skill, role, what we gain, source, license, scan result. Show me the list and wait for my yes. Then have it write and test them, run `bin/check`, update `CHANGELOG.md`, commit if this folder uses git, and run `bin/radar --reviewed`. No upload without my yes.
