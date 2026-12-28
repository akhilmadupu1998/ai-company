# Tools

`improver` keeps this current. Check that a tool is really there before planning around it. Missing: say so early, and use the next best way.

## Works right away
`~/ai-company/tools/use help` lists these. Free, no account.
| Tool | For | How |
|---|---|---|
| style | Colors, fonts and look for a kind of product | `use style "bakery website"` |
| papers | Academic papers (Crossref, arXiv) | `use papers "topic" 10` |
| recent | What was said about a topic lately | `use recent "topic" 30`. The topic leaves this computer |
| up | Is a site up, how fast | `use up <url>` |
| codemap | How a code project hangs together | `use codemap <folder> [out.d2]` |
| Skill radar | New and changed public skills, no AI | `bin/radar`, result in `library/RADAR.md` |

## After a one-time free setup
Needs the Owner's yes: these are downloads.
| Setup | Adds |
|---|---|
| `bin/setup-tools media` | `use voice "text" out.wav`, `use transcribe in.mp4 out.srt`, `use cut in.mp4 -o out.mp4`, `use ffmpeg`, `use gif in.mp4 out.gif`, `use icons logo.png <folder> "Name"` |
| `bin/setup-tools web` | `use page <url> <folder>` (screenshots, errors, accessibility, SEO basics), `use speed <url>` |
| `bin/setup-tools code` | `use code <folder>`: unsafe patterns. Package and key checks also need osv-scanner and gitleaks. Package names are checked against osv.dev |
| Owner installs the app | `use diagram in.d2 out.svg` (D2), `use blender`, `use gh` |

## Only if the Owner has it
| Tool | For | Know first |
|---|---|---|
| Gemini command line (`agy`) | Heavy reading, web research, drafts | `agy -p "<task>. Answer directly in N lines; do not create a plan or modify files." --mode plan`. Not there: do it yourself. Never private data |
| Picture and clip makers (Gemini, Google Flow and others) | Pictures, AI video clips | Often limited or paid. Check the price and get a yes first |
| Connectors (Gmail, Drive, Canva and others) | Mail, files, designs | Owner adds them with `/mcp`; sending needs approval |
| Claude in Chrome | Sites without a connector | Owner signs in; Boss acts after approval |

## Optional extras
Made by other people, free, and not included. Boss works without them. Installing needs the Owner's yes; read each project's page first.
| Extra | What it does | How to add it |
|---|---|---|
| [Ponytail](https://github.com/DietrichGebert/ponytail) (MIT) | Keeps code small: Claude writes only what the task needs | In Claude Code: `/plugin marketplace add DietrichGebert/ponytail`, then `/plugin install ponytail@ponytail` |
| [Graphify](https://github.com/Graphify-Labs/graphify) (Apache-2.0) | Lists what a code file holds and what uses a function, so big files needn't be read whole | `uv tool install graphifyy==0.9.137` (two y's) |

Using Graphify, from the project's root:
- Refresh first with `graphify update .`, then `graphify outline <file>`, `graphify callers <name>` or `graphify def <name>`. This runs on this computer, without AI.
- It writes a `graphify-out/` folder. Add that to `.gitignore`.
- It can miss some uses. Search the text too before renaming or deleting.
- Install it without add-ons. `svg` and `all` bring in Pillow, which had a known security problem with no fix on 2026-12-28.
- `graphify install` is not needed. It also edits Claude's own instruction files.

## Missing something?
`/equip <need>`: check this page, look for something built in, then search. Prefer no install, then a small own script or skill, then an outside tool.
