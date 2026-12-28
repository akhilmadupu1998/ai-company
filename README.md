<p align="center"><img src="docs/banner.svg" alt="Meet Boss, your personal AI CEO, who leads eleven departments: from product, design and engineering to sales, money and law." width="100%"></p>

<h1 align="center">Meet Boss, your personal AI CEO</h1>

<p align="center"><b>You bring the goal. Boss runs the company.</b><br>
11 departments · 19 roles, 87 skills · one command · free add-on for Claude Code</p>

<p align="center"><a href="#start">Start</a> · <a href="#try-these-first">Try these first</a> · <a href="#what-you-can-ask-for">What you can ask for</a> · <a href="#how-it-works">How it works</a> · <a href="docs/WHAT-IT-COVERS.md">Full catalogue</a> · <a href="#is-it-safe">Is it safe?</a></p>

---

Boss is the CEO of your own AI company, with designers, developers, researchers, marketers, video producers, finance and more. Say what you want in plain words. Boss picks the team, runs the work, has it checked and brings you the result.

**You stay the owner.** Boss asks before anything is published, paid for or deleted.

## Try these first

Copy one into Claude Code after [installing](#start):

```
/boss design a poster for my bakery, opening this Saturday
```
```
/boss build a tip calculator page that works well on a phone
```
```
/boss compare three free ways to take online bookings, with sources
```
```
/boss plan a weekend market stall on one page, with costs
```
```
/boss read contract.pdf and list what I should push back on
```

## What you can ask for

| Department | Say something like |
|---|---|
| **Leadership** | "Compare these two offers and tell me which to take" |
| **Product and research** | "Find out what people hate about budgeting apps, with sources" |
| **Design** | "Give my shop a logo direction, colors and a poster" |
| **Engineering** | "Build a booking page and test it on a phone" |
| **Security and operations** | "Check my site for security holes before launch" |
| **Video and sound** | "Turn this recording into a 40-second captioned reel" |
| **Writing and publishing** | "Write the launch article and get the YouTube upload ready" |
| **Marketing, sales and support** | "Plan how to get my first 50 customers" |
| **Money and data** | "Set a price, and show me when I break even" |
| **People, law and trade** | "Read this contract and tell me what to push back on" |
| **Improvement** | "Find a better way to do this, and add it to the company" |

Something that fits none of these goes to the **Specialist**, who takes on the expertise your goal needs. **[See everything it covers](docs/WHAT-IT-COVERS.md)**

## How it works

```mermaid
flowchart LR
  You([You]) -->|a goal| Boss
  Boss --> P1[Project manager] --> T1[Designer, developer, tester...]
  Boss --> P2[Project manager] --> T2[Researcher, writer, video producer...]
  T1 --> Check{Checked by<br>someone else}
  T2 --> Check
  Check -->|finished work| You
```

- **The right size.** A small job gets one person. A big one gets several teams working at the same time.
- **Nobody approves their own work.** On bigger jobs a separate tester checks it, and Boss opens the result before you see it.
- **It knows the craft.** Each role opens a short, practical guide for the exact job, such as contracts, 3D or slow databases.
- **It keeps learning.** Lessons are written down, and `/scout` looks for better methods.

## Start

You need [Claude Code](https://code.claude.com/docs) and Python 3.9 or newer, on Mac or Linux. On Windows, use WSL.

```
git clone https://github.com/akhilmadupu1998/ai-company.git ai-company-download
cd ai-company-download
bash install.sh
```

It shows what it will do, asks first, and sets up `~/ai-company`. Then open a new Claude session in any folder and type `/boss` and your goal. Start with something small: big goals use more of your Claude credits.

**Update:** in `ai-company-download`, run `git pull`, then `bash install.sh` again. Your projects, board and lessons stay, and other files you changed are backed up first.
**Remove:** `bash ~/ai-company/uninstall.sh`

## Is it safe?

- **You can read all of it.** Mostly plain text, plus ten small programs. Nothing compiled or hidden.
- **No tracking, no account, no keys.** Nothing is sent to the maker of this project.
- **We scanned the finished files.** No leaked keys, no known holes in the packages it uses, no hidden text. One strict scanner gives it a bad rating, because our safety check has to list the dangerous commands it stops. We read every match, and [explain them openly](SAFETY.md).
- **Boss asks first** before anything public, paid, live, deleted or shared. A built-in check also stops risky commands it recognizes.
- **It isn't perfect.** The check can't catch everything, such as a "Publish" button in a browser. Read each question before saying yes, and keep Claude's permission questions on.

**[Everything we checked, and what we can't promise](SAFETY.md)**

## More power, still free

`~/ai-company/tools/use help` shows the built-in tools. Three optional downloads add more:

| Run | Adds |
|---|---|
| `~/ai-company/bin/setup-tools media` | Voiceover, captions, video cutting, GIFs, site icons |
| `~/ai-company/bin/setup-tools web` | Page, accessibility and speed checks |
| `~/ai-company/bin/setup-tools code` | Security checks for code |

## Good to know

- Most skills did better in small blind tests, but the tests were short and some skills are untested. The scores, good and bad, are in [`library/TESTS.md`](library/TESTS.md).
- On law, health, money and tax it helps you prepare. It doesn't replace a professional.
- Installed and tested on a Mac. Linux should work, but hasn't been tried yet.

## Make it yours

Change your own copy as much as you like: add roles with `/hire`, or teach it your way of working. Only the owner can change this original. Have an idea or found a problem? Open an **Issue**.

## License and credits

Free to use, change and share under the [MIT license](LICENSE): keep the license note in your copy.

The skills are our own writing, built on ideas from the open projects in [`SOURCES.md`](SOURCES.md). Their licenses are in [`LICENSES/`](LICENSES). Keep both if you pass this on.
