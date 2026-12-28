---
name: skill-testing
roles: skill-scout, improver
use-when: Adding, improving or removing a skill in this library
learned-from: affaan-m/ECC@2.2.3, mattpocock/skills@a4351dd, obra/superpowers@522986d
updated: 2026-12-28
---

## Is it needed?
Try the task **without** the skill first. If the result is already good, don't add one.
## Write
- One job. Under 60 lines. "Use when" says the situation, not the content.
- Only lines that change behavior: numbers, order, traps, our tools. Delete a line if removing it changes nothing.
- Say what to do. Keep "never" for real harm.
- Checks someone can fail: "every link opened", not "links reviewed".
- Unproven statistics, paid tools and self-promotion stay out. Anything that changes yearly says where to look it up.
## Test
1. Make a small real task with 3-6 things a good result must contain, written down beforehand.
2. Run it with and without the skill: `bin/skill-test` does both and scores them blind. Repeat a few times if results vary.
3. Read the outputs yourself; word counting misleads.
4. Keep it only if it is clearly better. Record the result in `library/TESTS.md`.
## Retire
- Merge two skills people confuse. Remove one that names a dead tool, repeats another, or lost its test.
- No usage record means "unknown", not "unused".
- Move it to `workspace/trash/`, and note why in the changelog.
## Also
- Also test with a neutral prompt and one that pulls the other way.
- Check that steps happen in the right order.
- Before retiring a skill, find what depends on it and ask.
