---
name: hard-decisions
roles: boss, product-manager
use-when: unclear choices, conflicting numbers or a second opinion
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## When to use this
- Facing an unclear choice, go/no-go call, or competing feature ideas.
- Two reports or dashboards show different totals for the same metric.
- High-stakes output needs a second opinion, or an automated loop risks spinning or gaming its checks.
## Decide unclear choices
- Write your own initial position, three reasons, and main risk before reading other voices.
- Launch three fresh subagents in parallel (Skeptic, Pragmatist, Critic) with only the question and compact context, never the full chat transcript, and cap each reply at 300 words.
- Treat two voices aligning against you as a real signal, and always keep the strongest dissent visible in the verdict.
- For product choices, answer who it is for, the quantified pain, why now, the MVP, the anti-goal, and the success metric before building.
- Rank competing features with ICE: `(impact 1-5 * confidence 1-5) / effort 1-5`, then apply team and runway limits.
- Never let repeated rollouts auto-approve live deploys, trading, or destructive actions; log trials in an append-only JSONL ledger and default to dry-run until replay and freshness gates pass.
## Reconcile conflicting numbers
- Fix six fields on both sides before pulling data: exact metric label, entity level, period with timezone, population filters, unit (currency, gross/net), and snapshot time.
- Name the system that created the record as the owner; dashboards only copy numbers.
- Build a signed waterfall bridge from A to B where every line cites its query or record, ordered consistently (e.g., gross-to-net, then date cuts, then duplicates).
- Add the bridge up with a small script, not in your head: A plus every line must equal B within 0.01.
- Never hide an unexplained gap in "other" or "rounding," and compare raw counts before percentages.
- Avoid comparing a still-loading current day as if it were complete.
## Get an independent second opinion
- Send the spec, output, and an objective pass/fail rubric to two fresh reviewers in parallel with no shared context.
- Ship only when both pass; if either flags a blocker, fix only the flagged issues and re-run both with fresh agents so prior rounds do not anchor them.
- Cap fix-and-re-review cycles at 3 iterations, then escalate to a human; for 100+ items, sample 10-15% (minimum 5) first.
- Build an automated loop only if the task repeats weekly or more, verification is automated, budget allows, and the agent can run and see results.
- Pair every machine-decidable yes/no done-criterion with explicit "must NOT do" boundaries (such as never deleting or weakening tests) to stop Goodhart gaming.
- Use an independent deterministic judge, cap retries at 3, and keep final approval or merge with a human.
## Check before done
- Every choice names the strongest dissent and any unverified assumptions.
- Every metric bridge sums to the gap within tolerance with zero "other" or "rounding" bucket.
- Both independent reviewers passed, or the 3-round cap triggered human escalation.
- Recursive rollouts remain in dry-run/staged mode unless replay, freshness, and human approval gates are met.
- Automated loops have machine-checkable exit criteria, anti-gaming boundaries, and human sign-off.
