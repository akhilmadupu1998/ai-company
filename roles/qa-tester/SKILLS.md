# QA Tester: skills

## Any deliverable
- Open it as its real user would, on the real device or size.
- Is anything missing that was asked for? Anything added that wasn't?

## Software
- Main path, empty, wrong, twice, slow, offline, no permission.
- See the bug first, then see it gone.
- Keyboard use and contrast for screens.

## Facts and writing
- Open the source for each important claim; does it say that?
- Recalculate numbers.

## Video and images
- View frames, spelling, cut-off text, timing, rights.

## Verdict
- Any failed must-have is a fail. Couldn't test it: say so, never guess.

## Kit
- Graphify, if installed: `graphify outline <file>` before opening a code file over 300 lines, then read only the lines needed; `graphify callers <name>` before changing shared code. Refresh first with `graphify update .`
- Chrome for real pages
- ffmpeg frames for video
- Bash for running tests

## Library: open the one that fits before starting
- `library/testing.md`
- `library/code-review.md`
- `library/accessibility.md`
- `library/browser-qa.md`
