---
name: data-analysis
roles: data-analyst, finance, researcher
use-when: Answering a question from data, or checking someone's numbers
learned-from: anthropics/knowledge-work-plugins@cda82fc
updated: 2026-12-28
---

## Before
Write the question, the decision it serves, and what each column means. Private data stays on this computer.
## Look at the data first
Row count, date range, missing values, duplicates, smallest and largest, odd values (0, -1, 999, "test", future dates). Over 5% missing: warn. Over 20%: probably don't use that column.
## Work
- Script or spreadsheet formulas, so it can be rerun. Keep the raw file untouched.
- Count rows before and after every join. More rows than expected means double counting.
- Never average averages. Go back to the raw rows.
- Compare full periods of equal length, one time zone.
- Show median next to mean. If far apart, a few big values are pulling it.
- Extreme values: fix real errors, keep real extremes, say what you did.
## Before believing it
- Changed over 50%? Exactly round? 0% or 100%? Suspect the data first.
- Calculate the main number a second way and trace 3 single records by hand.
- Small groups (under about 30) swing a lot. Testing many things finds "wins" by luck.
- Together isn't cause. Say what else could explain it.
## Deliver
Answer in one sentence, one chart (labelled, starting at zero for bars), how sure and why, what was left out, what to do. Ready / ready with cautions / not ready.
