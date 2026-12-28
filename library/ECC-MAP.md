# Where ECC's 329 skills went

Source: [affaan-m/ECC](https://github.com/affaan-m/ECC) 2.2.3, MIT. 189 were merged into 41 new skills, 48 were compared with skills we already had, and 92 were left out.
Many of theirs cover one topic in pieces, so ours has fewer, fuller skills. Gemini drafted from their text; Claude read and corrected every draft. Long code samples were left out.

## Merged into new skills
| Ours | From ECC |
|---|---|
| react-and-next | react-patterns, react-performance, react-testing, nextjs-turbopack, vite-patterns, frontend-patterns |
| vue-and-angular | vue-patterns, nuxt4-patterns, angular-developer, ui-to-vue |
| typescript-and-node | typescript-patterns, nestjs-patterns, prisma-patterns, bun-runtime |
| python-apps | python-patterns, python-testing, fastapi-patterns |
| django-apps | django-patterns, django-security, django-tdd, django-celery, django-verification |
| mobile-apps | react-native-patterns, dart-flutter-patterns, flutter-dart-code-review, android-clean-architecture, compose-multiplatform-patterns |
| apple-apps | swiftui-patterns, swift-concurrency-6-2, swift-actor-persistence, swift-protocol-di-testing, liquid-glass-design, foundation-models-on-device, ios-icon-gen |
| kotlin-apps | kotlin-patterns, kotlin-coroutines-flows, kotlin-exposed-patterns, kotlin-ktor-patterns, kotlin-testing |
| java-apps | java-coding-standards, springboot-patterns, springboot-security, springboot-tdd, jpa-patterns, mybatis-patterns, quarkus-patterns, quarkus-security |
| laravel-apps | laravel-patterns, laravel-security, laravel-tdd, laravel-verification |
| rails-apps | rails-patterns, rails-security |
| go-and-rust | golang-patterns, golang-testing, rust-patterns, rust-testing |
| c-and-dotnet | cpp-coding-standards, cpp-testing, dotnet-patterns, csharp-testing, fsharp-testing, windows-desktop-e2e |
| perl-scripts | perl-patterns, perl-security, perl-testing |
| godot-games | godot-patterns, godot-testing |
| databases | postgres-patterns, mysql-patterns, redis-patterns, clickhouse-io, database-migrations, data-throughput-accelerator |
| deploy-and-infrastructure | docker-patterns, kubernetes-patterns, terraform-patterns, deployment-patterns, production-audit, canary-watch, platform-factory |
| networks | homelab-network-setup, homelab-network-readiness, homelab-vlan-segmentation, homelab-pihole-dns, homelab-wireguard-vpn, network-config-validation, network-interface-health, network-bgp-diagnostics, netmiko-ssh-automation, cisco-ios-patterns |
| git-and-releases | git-workflow, github-ops, conventional-commit-review, issue-review, opensource-pipeline |
| api-design | api-design, contract-first, api-connector-builder, error-handling, hexagonal-architecture |
| legacy-code | inherit-legacy-style, codebase-onboarding, change-impact, brownfield-retrospective, module-regression, code-tour |
| ai-features | cost-aware-llm-pipeline, prompt-caching-strategy, mcp-server-patterns, regex-vs-llm-structured-text, agent-architecture-audit, agent-harness-construction, eval-harness, agent-eval |
| ai-agent-security | agent-security-hardening, mcp-dependency-review, security-scan, llm-trading-agent-security, counterparty-channel-discipline |
| machine-learning | mle-workflow, pytorch-patterns, ml-adoption-playbook, recsys-pipeline-architect |
| web-security | security-review, web-perimeter-owasp-2025-audit, security-bounty-hunter |
| web3-safety | defi-amm-security, evm-token-decimals, nodejs-keccak256, prediction-market-oracle-research, prediction-market-risk-review |
| data-collection | data-scraper-agent, content-hash-cache-pattern, exa-search |
| motion-design | motion-foundations, motion-patterns, motion-advanced, make-interfaces-feel-better |
| demo-and-explainer-videos | ui-demo, manim-video, remotion-video-creation |
| short-video-publishing | short-video-distribution, content-engine, crosspost, social-publisher |
| video-style | taste, taste-application, taste-distillation, tasteforge-video |
| campaigns-and-voice | marketing-campaign, brand-discovery, brand-voice |
| investors | investor-materials, investor-outreach |
| leads-and-network | lead-intelligence, social-graph-ranker, connections-optimizer |
| supply-planning | inventory-demand-planning, production-scheduling, quality-nonconformance, energy-procurement |
| freight-and-trade | carrier-relationship-management, logistics-exception-management, returns-reverse-logistics, customs-trade-compliance |
| healthcare-apps | healthcare-cdss-patterns, healthcare-emr-patterns, healthcare-eval-harness, healthcare-phi-compliance, hipaa-compliance |
| translation | i18n-sync, bengali-nlp, yoruba-localization-testing, visa-doc-translate |
| hard-decisions | council, santa-method, recursive-decision-ledger, product-lens, metric-reconciliation, loop-design-check |
| agreements-and-approvals | master-agreement-generator, esign-field-placement, operator-approval-loop |
| science-and-patents | scientific-db-openalex-database, scientific-db-pubmed-database, scientific-db-uspto-database, scientific-pkg-gget, scientific-thinking-scholar-evaluation |

## Compared with skills we already had
Missing points were added. `invoices-and-tax` needed none.
| Ours | From ECC |
|---|---|
| accessibility | accessibility, frontend-a11y |
| articles-and-email | article-writing, email-ops |
| backend-build | backend-patterns, coding-standards |
| blender-3d | blender-motion-state-inspection |
| brand-and-design-system | design-system, frontend-design-direction |
| browser-qa | browser-qa, benchmark, click-path-audit, e2e-testing |
| competitor-research | benchmark-methodology, competitive-platform-analysis, competitive-report-structure, market-research |
| deep-research | deep-research, research-ops, documentation-lookup, search-first, iterative-retrieval |
| literature-review | scientific-thinking-literature-review |
| footage-editing | video-editing |
| frontend-build | ui-canvas |
| invoices-and-tax | customer-billing-ops |
| operations | living-docs-governance, docs-governance, growth-log, context-and-decisions, latency-critical-systems, dashboard-builder |
| product-spec | product-capability, intent-driven-development |
| project-planning | blueprint, project-flow-ops, story-lifecycle, parallel-execution-optimizer |
| seo | seo |
| slides | frontend-slides |
| skill-testing | skill-comply, skill-stocktake |
| system-design | architecture-decision-records |
| testing | tdd-workflow, ai-regression-testing, test-collaboration, verification-loop, benchmark-optimization-loop |

## Left out
- **Runs or sells ECC itself** (18): agent-sort, automation-audit-ops, configure-ecc, deepseek-harness-setup, ecc-contribution-review, ecc-guide, ecc-recipes, ecc-tools-cost-audit, finance-billing-ops, hermes-imports, messages-ops, nanoclaw-repl, repo-scan, skill-host-compat, terminal-ops, unified-notifications-ops, workspace-surface-audit, cost-tracking
- **The company already works this way (Boss, managers, teams, board, safety gate, scout)** (37): agent-introspection-debugging, agent-self-evaluation, agentic-engineering, agentic-os, ai-first-engineering, autonomous-agent-harness, autonomous-loops, continuous-agent-loop, continuous-learning, continuous-learning-v2, council-multi-model, delivery-gate, dev-team, devfleet, dmux-workflows, dynamic-workflow-mode, enterprise-agent-ops, gan-style-harness, gateguard, knowledge-ops, module-governance, orch-add-feature, orch-build-mvp, orch-change-feature, orch-fix-defect, orch-pipeline, orch-refine-code, plan-canvas, plan-orchestrate, prompt-optimizer, ralphinho-rfc-pipeline, rules-distill, safety-guard, skill-scout, team-agent-orchestration, team-builder, unified-memory
- **Claude Code settings and token upkeep, already built in** (11): ck, config-gc, config-health, context-budget, hookify-rules, strategic-compact, terminal-opener, token-budget-advisor, token-card, plankton-code-quality, google-workspace-ops
- **Needs a paid service or an account we don't have** (14): agent-payment-x402, roundhouse-x402, fal-ai-media, ito-baskets, ito-compute, ito-inference, ito-training, mailtrap-email-integration, nutrient-document-processing, videodb, codehealth-mcp, jira-integration, x-api, laravel-plugin-discovery
- **One specific product** (6): agent-runtime-gateway-smoke-test, nasiko-control-plane, openclaw-persona-forge, tinystruct-patterns, uncloud, flox-environments
- **Risky for people's privacy or for software rights** (2): osint-investigation, leanrea
- **Too narrow for now** (1): generating-python-installer
- **Quarkus and Spring test detail; the rules are in java-apps** (3): quarkus-tdd, quarkus-verification, springboot-verification
