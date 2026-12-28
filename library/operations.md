---
name: operations
roles: devops-security
use-when: Releasing, monitoring, backing up, or something is down
learned-from: addyosmani/agent-skills@702dac3, affaan-m/ECC@2.2.3, anthropics/knowledge-work-plugins@cda82fc
updated: 2026-12-28
---

## Release
1. Undo steps written and tried. 2. `~/ai-company/tools/use code <folder>` reviewed. 3. Owner's yes. 4. Small group first where possible. 5. Watch the main flows for an hour.
- **Undo at once** if errors double, it gets 50% slower, or a main flow fails. Look into smaller changes before going wider.
- Feature switches get an owner and an end date.
## Something is down
1. **Size it:** everyone / many / some / cosmetic.
2. **Tell** the Owner early: what is affected, what we know, next update time. No guessing.
3. **Stop the harm** first (undo, switch off), find the cause second.
4. **Afterwards:** timeline, why five times, one or two fixes with owners. No blame. Correct the runbook.
## Runbook step
Exact command | what you should see | if not, do this. Have someone new follow it once.
## Monitoring
- Write the 2-4 questions you would ask at 3 a.m. Log only what answers them.
- Alert on what users feel (errors, slowness), not on busy processors. Every alert says what to do.
- Simple check: `~/ai-company/tools/use up <url>`. Trigger each alert once on purpose.
## Backups
- Three copies, two places, one away from the main system.
- A backup counts only after a test restore. Note the date and how long it took.
- Decide how much data loss and downtime is acceptable, then set the schedule.
## Also
- Watch the slowest 5% of requests, not only the average, and how old the data is.
- Keep passwords and private data out of logs.
- After a problem, look for older ones with the same cause, and name the sign that it is coming back.
