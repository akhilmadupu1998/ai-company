---
name: testing
roles: developer, qa-tester
use-when: Writing tests or deciding what to test
learned-from: addyosmani/agent-skills@702dac3, affaan-m/ECC@2.2.3, anthropics/knowledge-work-plugins@cda82fc, mattpocock/skills@a4351dd
updated: 2026-12-28
---

## What to test
Money, permissions, data loss, error paths and the main user flow first. Skip trivial getters, the framework itself and one-off scripts.
## How
- Find the project's own test command before assuming one.
- One slice at a time: failing test, least code, pass. Tidy up afterwards.
- Expected values come from somewhere independent: a worked example, the spec, a hand calculation. A test that repeats the code's own formula proves nothing.
- Each test readable alone: set up, act, check one idea.
- Prefer the real thing, then a simple in-memory version, then canned data, then a mock. Base canned data on a real recorded reply.
- A mocked database can't prove a rollback. Use a real one.
- Mostly fast small tests, some with real parts joined, a few through the screen.
## Is the test any good?
Break the code on purpose (flip a condition). If everything still passes, a test is missing.
## Finish
Run the focused test while working and the full suite before "done". Rerunning unchanged code adds nothing. Say which tests ran and which didn't.
## Also
- When a bug is fixed, keep its test. The same mistake often returns, above all in code written by AI.
- Making something faster: measure, change one thing, measure again. Keep it only if it is clearly better and all tests pass.
