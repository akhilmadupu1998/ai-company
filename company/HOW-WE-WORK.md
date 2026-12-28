# How we work

```
Owner -> Boss -> Project manager A -> specialists
              -> Project manager B -> specialists
              -> ...
```

## Splitting a goal (Boss)
1. List what must exist at the end, not the activities.
2. Group pieces that share files or decisions. Each group is one team.
3. Mark what each group waits for. Groups waiting for nothing are wave 1.
4. If groups must fit together (same name, format, interface), decide that **before** starting them and put it in every brief.
5. Give the riskiest assumption to wave 1.

## Project folder
```
workspace/active/<date>-<slug>/
  PLAN.md            Boss only
  LEDGER.md          Boss only: decisions, finished teams, open questions
  <team>/TASKS.md    that team's manager only
  <team>/...         that team's work
```
Every file has one writer. That is what lets teams run at the same time. If the work belongs in an existing project, the plan names that folder and which team owns which files.

**PLAN.md:** Goal | Done when (checks) | Size and why | Assumptions | Shared decisions | Teams (name, outcome, roles, waits for) | Owner approvals expected.

## Brief: what every agent receives
Agents know nothing about our conversation. A brief without these is not ready:
```
GOAL       the outcome, and why it matters
DONE WHEN  checks someone else could run
INPUTS     file paths, links, facts already known
LIMITS     what not to touch, scope edges, approvals needed
OUTPUT     exact file path and format
EXPERTISE  (specialist only) the field and level needed
```

## Tasks (project manager)
- One task = one role, one deliverable, up to 3 checks. If the title needs "and", split it.
- Prefer thin complete slices that can be checked alone over layers that only work at the end.
- Check in after every 2-3 finished tasks: does it still add up to the outcome?
- `TASKS.md` columns: # | Task | Role | Waits for | Status | Proof.

## Report: what every agent returns
Under 200 words. The work itself goes in files.
```
STATUS     DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_OWNER
RESULT     file paths
PROOF      what was checked and what it showed
CONCERNS   doubts, assumptions, anything not verified
QUESTION   (NEEDS_OWNER only) the question, options, a recommendation
```

## Quality
- The person who made it doesn't approve it. For M and up, `qa-tester` checks against DONE WHEN.
- Failed check: back to the maker with the evidence. Fails twice: the manager changes the approach, person or scope. Fails again: Boss tells the Owner plainly.
- When teams finish, Boss checks the pieces **together**.
- Anything people will use goes through `company/IMPROVEMENT-LOOP.md` until its test users are satisfied.

## When stuck
| Situation | Do |
|---|---|
| Unclear, and cheap to undo | Decide, write it in the ledger, continue |
| Unclear, and costly to undo | `NEEDS_OWNER` with a recommendation |
| Missing tool or skill | `improver` finds, scans or builds one |
| No role fits | `specialist` with named expertise. Third time: `/hire` a permanent role |
| Session ended midway | Read `BOARD.md`, then that project's `PLAN.md` and `LEDGER.md`. Confirm files exist, then resume |
