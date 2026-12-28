---
name: project-planning
roles: boss, project-manager
use-when: Planning work of size M or bigger, or resuming it later
learned-from: addyosmani/agent-skills@702dac3, affaan-m/ECC@2.2.3, anthropics/knowledge-work-plugins@cda82fc, obra/superpowers@522986d, OthmanAdi/planning-with-files@4d40c1f, phuryn/pm-skills@9af7bfd
updated: 2026-12-28
---

## Plan
- Work backward from what must exist at the end. Put the riskiest piece early; if it fails, everything else was wasted.
- Cut by complete results (one flow that works end to end), not by layer (all design, then all code).
- Split a task if it needs more than 3 checks, touches 5+ files, takes over 2 hours, or has "and" in its title.
- For pieces built separately, write what each one takes in and gives out, with exact names and formats.
- No "TBD" or "handle edge cases". Name the case or drop the line.
## Pre-mortem (M and up, 5 minutes)
Imagine it failed two weeks after delivery. List why, then sort:
| Kind | Do |
|---|---|
| Real, blocks delivery | Fix or test before starting the rest |
| Real, can follow | Owner and date |
| Sounds scary, isn't | One line on why not |
| Nobody wants to say it | Say it to the Owner now |
Score what remains by likelihood x impact (low, medium, high). High x high needs a plan B before work starts.
## Make it resumable
- `PLAN.md` always has one **Next step** a stranger could do safely. Update it whenever status changes.
- Record what was tried, with what input, and what happened. An interrupted result counts as unverified.
- Never overwrite a plan that still has open tasks.
## Done when
Every goal check maps to a task, every task has a check, and the next step is written down.
## Also
- Run steps side by side only if they don't touch the same files or services.
- Each step carries its own short brief and a way to undo it, so a new person can take it over.
- When picking work up again, recheck what may have changed. Don't redo finished steps.
