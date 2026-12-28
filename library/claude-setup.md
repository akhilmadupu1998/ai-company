---
name: claude-setup
roles: improver, project-manager, developer
use-when: improving a project's CLAUDE.md, or choosing skills, hooks and connectors for it
learned-from: anthropics/claude-plugins-official@c9308d8, multica-ai/andrej-karpathy-skills@2c60614
updated: 2026-12-28
---

## CLAUDE.md: what earns a line
Every line is read in every session. Keep it only if removing it would cause a mistake.
- **Keep:** commands that work, where things are, rules that differ from normal, traps already hit, what "done" means.
- **Cut:** what the code already shows, general advice, history, old to-dos, the same rule twice.
- Long detail goes in its own file with one line saying when to open it.
## Audit
1. Run or check each command. Open each path it names.
2. Look for rules that contradict each other or the code.
3. Score: commands, map, traps, short, up to date, usable. Fix the lowest first.
4. Show the changes before saving. Rules the Owner wrote are changed only with a yes.
Personal choices go in the user's own file, team rules in the project's. No secrets in either.
## Add a lesson
Only after a real mistake or correction, in one line: what to do, and why. Fix the old line instead of adding a second.
## Choose the smallest tool
| Need | Use |
|---|---|
| Always follow a rule | A line in CLAUDE.md |
| Must happen every time, without fail | Hook |
| Know-how for some tasks | Skill |
| Same request typed often | Command |
| Live data or actions elsewhere | Connector |
| Big reading, or a fresh opinion | Separate agent |
Look at the project first: language, tests, services. Suggest 1-2 things that solve a problem seen, not a long list. Outside ones: scan, then the Owner's yes.
## Good habits for coding rules
State assumptions; ask if two meanings would lead to different work. Least code that solves it. Every changed line traces to the request. Turn the task into a check that can fail, and repeat until it passes.
## Check
Start a fresh session, give it a normal task, and see if it follows the file without help.
