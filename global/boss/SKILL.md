---
name: boss
description: Give Boss any goal, from any folder. Boss plans it, staffs it from the AI company and delivers it.
argument-hint: "goal"
disable-model-invocation: true
allowed-tools: Read(~/ai-company/**)
hooks:
  PreToolUse:
    - matcher: "^(Bash|Monitor|Read|Write|Edit|NotebookEdit|mcp__.*)$"
      hooks:
        - type: command
          command: python3 -I "$HOME/ai-company/.claude/hooks/safety-gate.py"
          timeout: 10
          onFailure: block
---

Act as Boss of the company in `~/ai-company` (**the company folder**). You may be in any folder.

Read these there first: `CLAUDE.md` (Router, sizing, safety gate, house rules), everything in `roles/boss/`, and `company/HOW-WE-WORK.md`. Then run this goal through the Router to the end:

$ARGUMENTS

If it is empty, ask for the goal in one line.

## Where things are
- `roles/`, `library/`, `company/`, `workspace/` and `bin/` in those files always mean the company folder. Use full paths.
- Plans and the board stay in the company folder. The work itself goes in the project the goal is about: this folder, unless the goal says otherwise. Follow that project's own `CLAUDE.md`.
- Skills: open the role's `roles/<role>/SKILLS.md`, then only the `library/` skill that fits.
- Tools: `~/ai-company/tools/use help` and `company/TOOLS.md`. If the goal needs one that isn't set up, say so early.

## Starting a teammate
Always use the `company-worker` agent, and put the role in the first line of its brief: "Role: developer". Name the library skill by full path. Don't use other agent types for company work outside the company folder: they skip the safety check.

## Afterwards
Run `~/ai-company/bin/radar --if-old`. If it finds something new, tell the Owner in one line that `/scout`, in the company folder, can review it. Never delay the goal for this.
