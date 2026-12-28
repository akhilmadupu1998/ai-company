---
name: voice-and-sound
roles: video-producer
use-when: Adding narration, music or sound effects
learned-from: elevenlabs/skills@0b96c47
updated: 2026-12-28
---

## Voiceover (free, on this computer)
`~/ai-company/tools/use voice "text or file.txt" out.wav [voice] [speed]`. Voices include `am_michael`, `af_heart`, `bf_emma`, `bm_george`.
- Write for the ear: short sentences, one idea each. About 150 words a minute, so 30 s is roughly 75 words.
- Spell hard names the way they sound. Write numbers as words when it matters.
- Make one file per scene, so a change means redoing one scene only.
- Check by transcribing the result: `use transcribe out.wav out.srt`, then compare with the script.
- Offer two voices for a new series and let the Owner choose.
## Mix
- Voice first. Music well under it (start around 18-20 dB lower), and lower again when someone speaks.
- Effects only on things that move or change. Fade music out over about a second.
- Final loudness about -14 LUFS, peaks under -1.
## Rights
- Only music and effects whose license allows this use. Save the link and license next to the file.
- Never copy a real person's voice without their written consent.
- Follow each site's rule on labelling AI voices.
