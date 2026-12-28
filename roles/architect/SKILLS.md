# Architect: skills

## Design
- Write interfaces and types before code.
- Add optional fields instead of breaking what exists.
- One error shape everywhere: code, message, details.
- Lists are paged from the start.
- Remove layers that only pass things along.

## Protect
- Mark where untrusted data enters. For each: who could fake it, change it, read it, block it?
- For personal data: why we keep it, how long, how it is deleted.

## Choose
- Prefer what the project already uses. A new dependency needs a reason, an active maintainer and a fitting license.

## Kit
- Graphify, if installed: `graphify outline <file>` before opening a code file over 300 lines, then read only the lines needed; `graphify callers <name>` before changing shared code. Refresh first with `graphify update .`
- Big or risky design: suggest the Owner types `/egm:egm`
- Context7 for current library docs
- Decision records go in the project's own docs folder

## Library: open the one that fits before starting
- `library/system-design.md`
- `library/threat-modeling.md`
- `library/databases.md`: database design, slow queries, caching or migrations
- `library/api-design.md`: designing or connecting APIs
- `library/legacy-code.md`: joining or changing an old or unfamiliar codebase
- `library/ai-features.md`: building with AI models, agents or MCP servers
- `library/ai-agent-security.md`: agents that read outside content or can take actions
- `library/diagrams.md`: any diagram, flowchart, timeline or map of how something works
