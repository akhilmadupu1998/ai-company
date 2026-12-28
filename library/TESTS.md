# Skill tests

Score out of 5 without the skill -> with it. Same task, Gemini (low), one run each, order hidden from the judge.
A hint, not proof: one run, a small judge, and we wrote the criteria from what good work needs, so they lean toward our skills. Round 2 used harder tasks where round 1 tied or got worse, or where the skill changed.

| Skill | Round 1 | Round 2 | Note |
|---|---|---|---|
| accessibility | 3 -> 5 | - |  |
| agreements-and-approvals | 1 -> 5 | - |  |
| ai-agent-security | 4 -> 5 | - |  |
| ai-clips | 3 -> 5 | 1 -> 4 | Missed "fix small flaws in the edit" once |
| ai-features | 2 -> 3 | 1 -> 5, 3 -> 3*; then 4 -> 5, 2 -> 4* | Added labeled examples, privacy, handover |
| analytics-and-experiments | 4 -> 3 | 3 -> 4, 3 -> 5 | Worse in round 1; reworded, then retested. First round 2 score is the same task as round 1 |
| api-design | 4 -> 5 | - |  |
| apple-apps | 1 -> 5 | - |  |
| articles-and-email | 5 -> 5 | 1 -> 5 |  |
| backend-build | 3 -> 5 | - |  |
| blender-3d | 2 -> 5 | - |  |
| brand-and-design-system | 4 -> 5 | - |  |
| browser-qa | 2 -> 5 | - |  |
| c-and-dotnet | 3 -> 5 | - | C# only; C++, F# and desktop not tested |
| campaigns-and-voice | 0 -> 4 | - | Missed "one call to action per piece" |
| code-review | 5 -> 5 | 4 -> 5 |  |
| competitor-research | 1 -> 5 | - |  |
| contract-review | 3 -> 5 | - |  |
| customer-support | 3 -> 5 | 0 -> 5 | Updated from the first skill-scout trial |
| data-analysis | 5 -> 5 | 2 -> 4 |  |
| data-collection | 2 -> 5 | - |  |
| databases | 4 -> 5 | - |  |
| debugging | 3 -> 5 | - |  |
| deep-research | 3 -> 5 | - |  |
| demo-and-explainer-videos | 1 -> 5 | - |  |
| deploy-and-infrastructure | 1 -> 5 | - |  |
| django-apps | 4 -> 5 | - |  |
| footage-editing | 4 -> 5 | - |  |
| freight-and-trade | 4 -> 5 | - |  |
| frontend-build | 3 -> 5 | - |  |
| git-and-releases | 3 -> 4 | 3 -> 5, 4 -> 4*; then 3 -> 5 | Added leaked keys and shared history. No fresh task scored since |
| go-and-rust | 4 -> 5 | - | Go only; Rust not tested |
| godot-games | 2 -> 5 | - |  |
| hard-decisions | 3 -> 5 | - |  |
| healthcare-apps | 1 -> 5 | - |  |
| hiring-and-events | 1 -> 5 | - |  |
| investors | 2 -> 5 | - |  |
| invoices-and-tax | 3 -> 5 | - |  |
| java-apps | 3 -> 5 | - |  |
| kotlin-apps | 3 -> 4 | 3 -> 3*; then 4 -> 4, 3 -> 5* | Added limits and timeouts |
| laravel-apps | 3 -> 4 | 2 -> 5, 5 -> 5* | Added owner checks on records |
| leads-and-network | 2 -> 5 | - |  |
| legacy-code | 3 -> 4 | 3 -> 5, 5 -> 4*; then 5 -> 5, 3 -> 4* | Added "record behavior first" and old against new |
| literature-review | 2 -> 5 | - |  |
| machine-learning | 4 -> 5 | - |  |
| mobile-apps | 3 -> 5 | - |  |
| motion-design | 3 -> 5 | - |  |
| natural-writing | 3 -> 5 | - |  |
| networks | 4 -> 5 | - |  |
| operations | 2 -> 5 | - |  |
| perl-scripts | 5 -> 5 | 4 -> 4*; then 4 -> 5, 4 -> 3* | Little gain shown. Exit codes and backup check added last, not retested (Gemini quota) |
| pricing-and-forecasts | 0 -> 5 | - |  |
| product-discovery | 3 -> 5 | - |  |
| product-spec | 1 -> 3 | - |  |
| project-planning | 0 -> 5 | - |  |
| publishing | 2 -> 5 | - |  |
| python-apps | 1 -> 4 | 4 -> 3*; then 4 -> 5 | Worse once; added blocking work and timeouts. No fresh task scored since |
| rails-apps | 3 -> 5 | - |  |
| react-and-next | 3 -> 4 | 3 -> 5, 2 -> 5* | Added "measure first" |
| sales | 1 -> 5 | - |  |
| science-and-patents | 3 -> 5 | - |  |
| seo | 5 -> 5 | 3 -> 5 |  |
| short-video-publishing | 0 -> 5 | - |  |
| skill-testing | 1 -> 5 | - |  |
| slides | 0 -> 4 | - |  |
| supply-planning | 1 -> 5 | - |  |
| system-design | 2 -> 5 | - |  |
| testing | 4 -> 5 | - |  |
| threat-modeling | 5 -> 5 | 4 -> 4 | No gain shown: third test (AI refund bot) was 5 -> 4, missing "keep other customers' data out". Rule added, not retested. Kept as a safety checklist |
| translation | 1 -> 5 | - |  |
| typescript-and-node | 0 -> 3 | 3 -> 3*; then 3 -> 5, 3 -> 4* | Added safe bulk jobs after the first retest |
| video-style | 1 -> 4 | - | Missed "don't reuse the reference's footage" |
| voice-and-sound | 3 -> 5 | - |  |
| vue-and-angular | 1 -> 3 | 2 -> 5, 3 -> 4* | Added secrets and server checks |
| web-security | 3 -> 3 | 3 -> 5, 2 -> 4 | No gain in round 1; "Start here" added, then retested. First round 2 score is the same task |
| web3-safety | 2 -> 5 | - |  |

Test again: `bin/skill-test <skill> "<task>" "<criterion>;<criterion>"`

## Reading round 2
`*` is a task the skill hadn't seen. Scores without it repeat the task whose misses we had just fixed, so they flatter the skill. Trust the `*` scores more.

## Still to do
- These 11 skills have no blind test yet: automations, claude-setup, diagrams, learn-from-experts, long-documents, meetings, paper-writing, posters-and-social-images, privacy-and-compliance, supabase-apps, whats-new.
- Retest `perl-scripts`, and give `python-apps` and `git-and-releases` a fresh task.
- The 19 older skills that gained an "Also" section on 2026-12-28 weren't retested after it.
