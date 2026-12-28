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

## Missing something?
`/equip <need>`: check this page, look for something built in, then search. Prefer no install, then a small own script or skill, then an outside tool.
