---
name: legacy-code
roles: developer, architect
use-when: joining or changing an old or unfamiliar codebase
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Recon and slice sizing
- Run fast recon first: check manifests, framework configs, entry points, CI/test setups, and top 2 directory levels without reading every file.
- Count source files (`git ls-files | grep -cE '\.(js|ts|py|go|rs|java|rb|php|cs|c|cpp|h)$'`): <=50 read all; 50-500 read infra + sample 2-3 per area; >500 use `--stat` first.
- Trace one request end-to-end from entry to database to confirm how the code actually runs.
- Check git history (`git log --oneline -- <path>`) for churn hotspots, reverts, and commit style; skip if the clone is shallow.
- For deep audits or changes, cap each slice at ~15 files or ~2,000 lines.
- Snapshot test counts, lint/CI status, and TODOs before making any edits.
## Style rules and conventions
- Scan 4 dimensions: file declaration order, state/async/pagination naming, shared infra location, and error/null handling.
- Auto-suppress weak style splits (<5% and <10 occurrences); in <=50-file repos, treat even 3-vs-2 splits as conflicts.
- Resolve style conflicts one question at a time; never stack multiple questions.
- Save consensus in `.ai-style-rules.md` (Golden Files, Naming Rules, DONTs); reuse exemplar structure, but flag bugs instead of copying them.
- Keep starter repo instructions under 100 lines, and enhance existing instruction files rather than replacing them.
## Walkthroughs and retro notes
- For `.tours/<persona>-<focus>.tour` walkthroughs, anchor step 1 to a real file or directory (never content-only) and verify every line number.
- Avoid the `ref` trap in tours: point PR tours at the PR branch (or omit `ref` to read disk), never the base branch where new files are missing.
- Log legacy gaps across 4 axes (thinking, coding practice, missing features, tech fit) with `file:line` evidence.
- Triage each gap as fix-forward, rewrite, or wont-fix with a written reason.
- Mark backfilled architecture decisions as reconstructed so they are not mistaken for original intent.
## Impact and regression checks
- Replacing a calculation: run old and new side by side on real past data, explain every difference, then switch over behind a setting you can turn back.
- Before changing behavior, write tests that record what the code does today, odd cases included. Ask the Owner which odd cases are bugs; change those on purpose, never by accident.
- Before editing, map callers, schemas, APIs, tests, docs, and rollback steps using real imports and `git grep`, never guess from folder names.
- Mark any unverified dependency or effect as `unverified`, and treat missing rollback or recovery steps as blockers on high-risk changes.
- In repos with >=3 interdependent modules (or after "A broke B"), keep `REGRESSION.md` with downstream consumers, scan command, and executable acceptance command.
- Prefer reconciliation checks over loose assertions; run the changed module plus affected downstream commands.
- Treat observed exit codes as the verdict; never deliver while any required command or unverified edge is red.
## Check before done
- Recon stayed scoped to the slice/tier and any unknowns are marked `unverified`, not guessed.
- Style conflicts were resolved one at a time and recorded without copying bugs from exemplars.
- Tour anchors and `ref` values were verified against real files on the target branch or disk.
- Actual `git diff` matches planned impact, with docs, tests, and any `wont-fix` reasons updated.
- Every required module and downstream acceptance command exited 0.
## Also
- Start with `use codemap <folder>`: most used, most changed and longest files, and what nothing imports. It reads imports only, so check dynamic loading by hand.
