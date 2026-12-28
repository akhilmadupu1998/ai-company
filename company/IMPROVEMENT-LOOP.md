# Improvement loop

For anything people will use. Repeat until the test users are satisfied.

| Step | Who | What |
|---|---|---|
| 1. Use it | Test users (separate agents, never the makers) | Do real tasks as named people with different needs. Picture after every tap. Score out of 10, complaints with proof |
| 2. Ask why | Boss | For each complaint, find the cause, not the symptom. Why did our own check miss it? Fix the check too |
| 3. Rank | Boss | Money, lost work and safety first. Then "can't finish the task", then "confusing", then polish and fun |
| 4. Look for help | Each maker, before starting | Open the fitting `library/` skill and `company/TOOLS.md`. Still missing: `skill-scout` checks the radar for a free one, scans it, and we write our own. Name what was used, or "none fits", in the report |
| 5. Remove, then add | Makers | Can the problem go away by deleting or simplifying something? Only then build. One named owner per fix |
| 6. Prove it | Makers, then `qa-tester` | A test or picture per fix. All old tests still pass |
| 7. Use it again | The same test users, plus one new person | "Is YOUR complaint fixed? What got worse?" New score |

## Satisfied means
- Every test user gives 8 or more, and
- nobody has an open complaint about money, lost work, or not finishing a task, and
- the new person can finish the main task without help.

## Keep it honest
- Test users never see the target score, the makers' reports or earlier scores. They get only their own old complaints.
- Report scores as they are, including drops. Never reword a brief to raise a score.
- They are AI playing people. Real people decide in the end: suggest 2-3 real users before a wide release.
- The Owner's own complaint outranks any test user's.

## Keep it affordable
- Retest only what changed, plus the main task. Scripts for anything measurable; agents for judgement.
- After round 3, or if scores stop rising, stop and show the Owner: what is left, why, and the choice. Don't loop for polish nobody asked for.
- Releasing still needs the Owner's yes each time.

## Borrowed habits
Amazon: start from the customer's complaint and work backwards. Apple: look at the real thing in detail, often, and say no to extras. Tesla and SpaceX: question the requirement, delete, simplify, test early, learn from each failure.
