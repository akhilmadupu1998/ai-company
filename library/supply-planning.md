---
name: supply-planning
roles: specialist, data-analyst
use-when: stock, demand, factory schedules, quality or energy buying
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

The numbers are common starting points, not rules. Replace them with the company's own data and contract terms.
## Demand and inventory
- Use weighted moving averages (4-8 weeks) for stable items, Holt-Winters for seasonal cycles, and Croston's method when >30% of periods have zero demand.
- Strip promotional spikes before fitting baselines; model promo lift separately and include a 1-3 week post-promo dip of 30-50% of incremental lift.
- Track WMAPE (<25% target) and bias (±5% healthy; >±10% for 4 weeks means structural error), not MAPE on items under 50 units/week.
- Reorder using Inventory Position (`On-Hand + On-Order - Backorders - Committed`), never on-hand alone, and round EOQ to vendor case packs.
- Set safety stock Z-scores by margin-based ABC/XYZ class (97.5% / Z=1.96 for AX; 85% / Z=1.04 for CZ) and include lead-time variance when CV >0.3.
- Commit 60-70% of seasonal buys upfront, hold 30-40% back, and start 20-25% markdowns if mid-season sales fall below 80% of plan.
## Factory schedules
- Run finite-capacity scheduling over MRP output; MRP assumes infinite capacity and fixed lead times.
- Identify the true bottleneck by highest load-to-available-hours ratio (>85%), not where WIP piles up, and protect it with a time buffer (50% of constraint lead time).
- Sequence jobs by Earliest Due Date (EDD) for high-variety short runs, Shortest Processing Time (SPT) for long runs, or setup-aware EDD when swaps save >30 minutes.
- Cut changeover time 40-60% using SMED by moving internal setup steps (pre-staging tools, pre-heating) to external time while the machine still runs.
- Lock a 24-48 hour stabilization window; on disruptions, freeze jobs within 2 hours of start, re-sequence unfrozen work within 30 minutes, and lock for 4+ hours.
- Track OEE (`Availability × Performance × Quality`, world-class 85%+); fix yield and downtime at the constraint first, as non-constraint gains add zero plant throughput.
## Quality and non-conformance
- Quarantine non-conforming material immediately with physical tags and electronic holds before starting root cause analysis.
- Never approve Use-As-Is without documented engineering justification (and customer approval in aerospace/automotive); scrap instead of reworking if rework exceeds 60% of replacement cost.
- Stop at symptoms? Red flags: blaming "human error", prescribing "retrain operator", or restating the problem; use 5-Whys with data, Ishikawa (6M), 8D, or Fault Tree Analysis.
- Do not close a CAPA at implementation; verify effectiveness with zero recurrences over at least 90 days of production or 3 consecutive lots.
- React only to control-chart signals (Nelson rules: 1 point beyond 3 sigma, 9 in a row on one side, 6 trending, 14 alternating); adjusting for normal noise adds variation.
- Tighten incoming AQL inspection after 2 of 5 consecutive lots fail; revert to normal from reduced/skip-lot immediately on 1 rejection.
## Energy buying
- Audit 15-minute interval data for the top 10 monthly demand peaks; a single coincident startup spike can trigger an 11-month ratchet locking billing demand at 60-80% of that peak.
- Cut capacity tags by shedding load during the 1-5 annual system peak hours, which can reduce next year's capacity charges by 15-30%.
- Avoid timing the market: layer fixed-price tranches over 12-24 months, or use block-and-index (60-80% fixed baseload blocks, 20-40% index) matched to load factor.
- Never leave index exposure uncapped in extreme weather (e.g., ERCOT winter spikes); pair index volume with price caps or financial hedges.
- Before signing a 10-25 year PPA, demand 5+ years of node-to-hub basis data, model grid curtailment (3-12% in wind/solar zones), and price in letter-of-credit costs.
## Check before done
- Confirm forecast bias is within ±5%, tracking signal is inside ±4, and promo baselines exclude historical lift.
- Verify the bottleneck schedule has a protected time buffer and no union, certification, or 2-hour frozen-window violations.
- Confirm every open NCR has physical/electronic containment and every closing CAPA has 90-day or 3-lot effectiveness proof.
- Check energy contracts for ratchet clauses, unhedged index exposure, and supplier credit ratings before execution.
