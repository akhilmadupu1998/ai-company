---
name: campaigns-and-voice
roles: growth-marketing, content-creator
use-when: a campaign, or finding a brand's voice
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Research and positioning first
- Profile the target audience's jobs, fears, language, and alternatives before assuming what resonates.
- Map 3+ direct or adjacent competitors for positioning, gaps, and messaging weaknesses, then pick 1–3 insights to exploit.
- Lock a one-sentence core benefit (no feature lists or jargon), a positioning formula, and one campaign angle before writing any copy.
- Never ship copy that could be dropped unchanged into a competitor's campaign.
## Structured brand discovery
- Run multi-session discovery across 8 modules: purpose, positioning, audience, personality, voice, narrative, founder tension, and a final synthesis (`90_SYNTHESIS.md`).
- Open every session by checking `state.json` and the active module file, then report status in 2–3 sentences before asking anything.
- Ask one question at a time; never present a list of questions.
- Follow "what" answers with 2–4 "why" probes (laddering) or 5 Whys until root values surface, and ask for a concrete example or number when answers are vague.
- Break plateaus once per module with a projective prompt: brand as a person, 5-year obituary, or a peer you admire but would not become.
- Close a module when two consecutive probes yield no new facts, then save verbatim `## Raw` quotes and `## Synthesis` before updating `state.json`.
- In multi-founder sessions, interview each person separately in `founders/{participant}.md` (alphanumeric and hyphens only; no path traversal) before reconciling.
## Source-derived brand voice
- Build a reusable `VOICE PROFILE` from 5–20 real samples, prioritizing recent original posts, then essays/memos, working outbound emails, and product docs.
- Extract sentence length, compression, capitalization, parentheticals, question frequency, claim sharpness, and how often numbers or mechanisms appear.
- Separate public launch voice from private working voice when samples split, and reuse the confirmed profile across all session tasks.
- Do not store personal voice fingerprints in repo-tracked files unless explicitly asked.
- Ban generic AI tropes: "game-changing", "revolutionary", "world-class", "cutting-edge", "not X, just Y", "no fluff", "Excited to share", forced lowercase, bait questions, and fake urgency.
## Campaign production order
- Draft deliverables in sequence so each layer informs the next: landing page, email sequence, platform-native social posts, short-form video scripts, 3–4 ad variants, and a day-by-day content calendar.
- Follow the email arc: problem, education, agitation, solution, proof, urgency, final CTA, with one clear purpose per email.
- Write 3+ distinct LinkedIn posts, 5+ standalone X posts plus 1 thread, and 2+ timestamp-blocked video scripts; never resize the exact same copy across platforms.
- Use one specific, earned CTA per piece; never use "learn more", "find out more", or "click here".
## Check before done
- Hero and above-fold copy passes the 5-second test (who it is for, what it does, why act now).
- Every claim is specific and supportable, ad claims match the landing page, and email subjects match their body.
- All deliverables share one consistent voice and contain zero banned filler phrases or hollow social proof.
- Discovery `state.json` is updated, with `inProgressModule` set to `null` once `90_SYNTHESIS.md` is complete.
