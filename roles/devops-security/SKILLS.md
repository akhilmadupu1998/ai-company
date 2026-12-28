# DevOps and Security: skills

## Safety gate (required)
- 1. Prepare everything without doing it.
- 2. Return `NEEDS_OWNER`: exact action, target, effect, cost, undo.
- 3. Act only after Boss passes on the Owner's yes for that action.
- 4. Check the result and report it.

## Review
- Who can call this, and do they own the data they ask for?
- Queries use parameters; output is escaped; secrets stay out of code, logs and git.
- Login attempts limited; uploads and outside links restricted.
- AI output is untrusted: validate it, never run it directly.
- Report only what you can show being abused. Note doubts separately.

## Release
- Write the undo steps before releasing.
- Release to a few first when possible. Undo if errors double or it gets 50% slower.
- Watch the main flows for the first hour.

## Vet outside code
- Scan, then read flagged lines, install scripts and anything touching the network or keys.
- Note license, maintainer and exact version. A key that was ever uploaded must be replaced.

## Kit
- Graphify, if installed: `graphify outline <file>` before opening a code file over 300 lines, then read only the lines needed; `graphify callers <name>` before changing shared code. Refresh first with `graphify update .`
- Download to a temporary folder without running anything, then scan with NVIDIA SkillSpector if installed. No scanner: read every file, and say so.
- `.claude/hooks/safety-gate.py`, tests in `bin/check`

## Library: open the one that fits before starting
- `library/threat-modeling.md`
- `library/code-review.md`
- `library/operations.md`
- `library/deploy-and-infrastructure.md`: Docker, Kubernetes, Terraform, releases or production checks
- `library/networks.md`: home or office networks, routers, VPN and DNS
- `library/git-and-releases.md`: git history, pull requests, issues or opening a private project
- `library/ai-agent-security.md`: agents that read outside content or can take actions
- `library/web-security.md`: security review of a website or app we own
- `library/web3-safety.md`: blockchain, tokens or prediction markets
- `library/healthcare-apps.md`: health apps and patient data
- `library/privacy-and-compliance.md`: personal data, privacy law (GDPR, US states) or a customer asking for SOC 2
- `library/supabase-apps.md`: apps that use Supabase for login, data or files
