# Sources

We read these, kept the ideas that beat ours, and wrote our own version. Only the color and font tables were copied, with their license. Licenses are in `LICENSES/`.

| Repo | Version read | License | Used by | Why included |
|---|---|---|---|---|
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | `9af7bfd` | MIT | product-manager, researcher | Lean PRD, story checks, problem scoring, testing assumptions |
| [github/spec-kit](https://github.com/github/spec-kit) | `571736d` | MIT | product-manager | Independent P1/P2/P3 stories |
| [adr/madr](https://github.com/adr/madr) | `0aeec91` | MIT or CC0 | architect | Short decision records |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `702dac3` | MIT | architect, developer, devops-security, project-manager, improver | Task sizing, interface rules, release and undo thresholds, context upkeep |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `a4351dd` | MIT | developer, project-manager, researcher, qa-tester | Thin slices, blockers, bug method, primary sources |
| [obra/superpowers](https://github.com/obra/superpowers) | `522986d` | MIT | boss, project-manager, qa-tester | Parallel agents, full briefs, proof before "done", don't pause needlessly |
| [anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review) | `a036246` | MIT | devops-security | Report only exploitable findings |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | `3ee2f06` | MIT | designer | Motion numbers, breaking a layout on purpose |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `52e78c7` | MIT | content-creator, video-producer, growth-marketing, publisher | Copy tests, content mix, number checks |
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | `589a1bb` | MIT | boss, project-manager | Decision triage, task size |

## Skill library, 2026-12-28
Gemini summarized the 109 source skills; Claude read the summaries, checked the originals for hidden text and planted orders, and wrote ours. We used no scripts from them. SkillSpector flagged 27 of the 110 scans; two critical flags were opened and were a paid AI service call and a helper script, not attacks. Some sources report usage or fetch and run code, one more reason we don't install them.

| Repo | Version | License | Used in `library/` |
|---|---|---|---|
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | `63e1a59` | MIT | seo |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | `e4e38c1` | MIT | literature-review, paper-writing |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `033b4aa` | MIT | brand-and-design-system, natural-writing |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | `4d40c1f` | MIT | project-planning |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `702dac3` | MIT | accessibility, browser-qa, code-review, debugging, deep-research, frontend-build, operations, product-discovery, product-spec, project-planning, system-design, testing, threat-modeling |
| [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) | `afa8da9` | MIT | accessibility, browser-qa |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `2.2.3` | MIT | accessibility, agreements-and-approvals, ai-agent-security, ai-features, api-design, apple-apps, articles-and-email, backend-build, blender-3d, brand-and-design-system, browser-qa, c-and-dotnet, campaigns-and-voice, competitor-research, data-collection, databases, deep-research, demo-and-explainer-videos, deploy-and-infrastructure, django-apps, footage-editing, freight-and-trade, frontend-build, git-and-releases, go-and-rust, godot-games, hard-decisions, healthcare-apps, investors, java-apps, kotlin-apps, laravel-apps, leads-and-network, legacy-code, literature-review, machine-learning, mobile-apps, motion-design, networks, operations, perl-scripts, product-spec, project-planning, publishing, python-apps, rails-apps, react-and-next, science-and-patents, seo, short-video-publishing, skill-testing, slides, supply-planning, system-design, testing, threat-modeling, translation, typescript-and-node, video-style, vue-and-angular, web-security, web3-safety (all 329: `library/ECC-MAP.md`) |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | `cda82fc` | Apache-2.0 | brand-and-design-system, contract-review, customer-support, data-analysis, hiring-and-events, invoices-and-tax, operations, pricing-and-forecasts, project-planning, system-design, testing |
| [blader/humanizer](https://github.com/blader/humanizer) | `772ddef` | MIT | natural-writing |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `52e78c7` | MIT | analytics-and-experiments, articles-and-email, competitor-research, hiring-and-events, natural-writing, pricing-and-forecasts, publishing, sales, seo |
| [elevenlabs/skills](https://github.com/elevenlabs/skills) | `0b96c47` | MIT | voice-and-sound |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | `83a24ae` | Apache-2.0 | footage-editing, slides |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `a4351dd` | MIT | code-review, debugging, deep-research, skill-testing, system-design, testing |
| [obra/superpowers](https://github.com/obra/superpowers) | `522986d` | MIT | code-review, debugging, project-planning, skill-testing |
| [OSideMedia/higgsfield-ai-prompt-skill](https://github.com/OSideMedia/higgsfield-ai-prompt-skill) | `e90ed07` | MIT | ai-clips |
| [rediumvex/ai-video-generator-claude](https://github.com/rediumvex/ai-video-generator-claude) | `ffdad7d` | MIT | ai-clips |
| [mojomast/open-higgsfield-skills](https://github.com/mojomast/open-higgsfield-skills) | `99697cd` | MIT | ai-clips |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `4216d6b` | Apache-2.0 | brand-and-design-system |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | `9af7bfd` | MIT | analytics-and-experiments, competitor-research, pricing-and-forecasts, product-discovery, product-spec, project-planning |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | `987b526` | MIT | diagrams |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | `40b19f3` | MIT | meetings, privacy-and-compliance |
| [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | `f370a6c` | MIT | automations |
| [anthropics/skills](https://github.com/anthropics/skills) | `719bc4d` | Apache-2.0; doc-coauthoring has no license file, ideas only | long-documents, posters-and-social-images |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `336a501` | MIT | brand-and-design-system, posters-and-social-images. Its data tables are **copied** into `tools/data/style` with the license |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | `d95277f` | MIT | whats-new |
| [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill) | `27dbc71` | MIT | learn-from-experts |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | `c9be0e9` | MIT | supabase-apps |
| [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) | `8da1f03` | MIT | natural-writing |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | `c9308d8` | Apache-2.0 | claude-setup |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | `2c60614` | MIT, stated in the skill | claude-setup |

## Scan, 2026-12-27
32 skills from these repos and two others were checked with NVIDIA SkillSpector (pattern checks only). Most were rated safe; some were flagged, and every one was used as reading material only. We read the agent-teamwork sources in full. Gemini summarized the others, and we chose from its summaries.

## Looked at, not used
| Repo | Why not |
|---|---|
| garrytan/gstack | Rated "do not install"; a whole company of its own that would compete with Boss. Skill list read 2026-12-28 |
| wshobson/agents | Downloaded, not reviewed yet |
| OWASP Cheat Sheets, trailofbits/skills | Share-alike license: read and link only |

## Tools the optional setup downloads
Not part of this folder. `bin/setup-tools` gets them from their makers, only if you run it.
| Tool | License |
|---|---|
| kokoro-onnx 0.7.0 and the Kokoro voice model | See [the project](https://github.com/thewh1teagle/kokoro-onnx) |
| faster-whisper 1.2.1 and its speech model | MIT for the program; the model is downloaded from Hugging Face |
| auto-editor 31.13.0, yt-dlp 2026.12.12 | Unlicense |
| imageio-ffmpeg 0.8.2 | BSD-2-Clause; the ffmpeg program inside has its own license (GPL or LGPL) |
| Pillow 13.0.0, soundfile 0.14.0 | MIT-CMU, BSD-3-Clause |
| Semgrep 1.190.0 | LGPL-2.1 or later; its online rules have their own terms |
| Playwright, Lighthouse, axe-core | Apache-2.0, Apache-2.0, MPL-2.0 |
