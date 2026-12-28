---
name: code-review
roles: developer, qa-tester, devops-security
use-when: Reviewing a change before it is merged or released
learned-from: addyosmani/agent-skills@702dac3, mattpocock/skills@a4351dd, obra/superpowers@522986d
updated: 2026-12-28
---

## Before reading
Confirm which version you are reviewing and that the diff isn't empty. Find what was asked for.
## Two separate passes
1. **Does it do what was asked?** Missing, extra, or misunderstood.
2. **Is it sound?** Correctness, security, then structure, then style.
Read the tests first. Then flip one new condition and run them: still green means a gap.
## Report
| Label | Meaning |
|---|---|
| Critical | Breaks, leaks or loses something. Blocks |
| Required | Must change before merge |
| Optional | Better, not needed |
| Nit | Taste |
Each finding: file and line, input that triggers it, what goes wrong. Check callers and guards first so it is real. Mark problems that were already there separately. No findings is a fine result.
## Size
About 100 changed lines reviews well; over 300, ask for a split. Keep clean-ups apart from new behavior. Share code on the third repeat, not the first.
## Receiving a review
Check each point against the code before agreeing. Clarify unclear points first. Push back with a reason when it is wrong or nobody uses the feature. Fix one at a time and retest.
