# Safety

What this is, what we checked, and what no check can promise. Checked 2026-12-28 on the finished files you download.

## What's inside
- Mostly plain text: guides and role descriptions you can read. Ten small programs, all readable, none compiled.
- No account, no keys, no ads, no usage tracking. Nothing is sent to the maker of this project.
- The installer doesn't go online or need an admin password. It copies files to `~/ai-company`, adds two links in Claude's settings folder, and asks first. `uninstall.sh` removes the links.

## What we checked
| Check | Result |
|---|---|
| Leaked keys and passwords (Gitleaks) | None found |
| Known holes in the packages the web setup uses (OSV-Scanner) | None found in 71 packages |
| Risky code patterns (Semgrep) | 3 warnings, all about opening web addresses and reading replies. Our tools accept only web addresses and refuse replies that contain XML tricks |
| Hidden characters that could carry secret orders to an AI | None found |
| Malicious skill patterns (NVIDIA SkillSpector) | **Gives its worst rating**, from about 110 matches. We read them all and found nothing harmful. See below |
| The safety check itself (`bin/check`) | 61 tests pass |

### Why SkillSpector gives a bad rating
It looks for risky words and can't tell a warning from an attack. The 19 serious matches are:
- the list of dangerous commands our safety check is tested against, such as `rm` and reading `.env`,
- the safety check itself, because it runs a program before each step,
- guides that explain a risky command or tell you to block a private file,
- the line that tells Boss **not** to use helpers that skip the safety check, and this page repeating it,
- the word "keychain" in a table of product types, and the line that starts a tool you asked for.

About half of all matches are the words "not limited to" in standard license texts. Scan it yourself and compare.

## Where the skills came from
We learned from the public projects in [`SOURCES.md`](SOURCES.md), which says how they were checked, then wrote our own versions. We didn't copy their programs. The one thing copied is a set of color and font tables, with its license.

## What protects you while Boss works
- Boss is told to ask before anything public, paid, live, deleted or shared.
- `.claude/hooks/safety-gate.py` stops risky commands it recognizes and asks you, for Boss and his helpers.
- Claude Code's own permission questions. Keep them on.

## What goes online
- Claude Code, as usual, under your own account.
- `bin/radar`, at most once a week after a goal: looks up public skills on GitHub and skills.sh. Nothing about you or your work.
- Tools you or Boss use: search words go to sites such as Crossref, arXiv, Google News, YouTube and GitHub.
- `bin/setup-tools`, only if you run it: downloads other people's free programs. Those have their own makers and licenses, and we haven't read all their code.

## What we can't promise
- No scan proves that something is safe. No independent expert has reviewed this.
- The safety check misses commands it doesn't know, and can't see a click on "Publish" in a browser. **Read each question before saying yes.**
- AI makes mistakes. Keep backups, and check important work yourself.
- Never type passwords or keys into the chat.

## Found a problem?
Open an **Issue**. If it could be used to harm people, leave out the details and ask for a private way to send them.
