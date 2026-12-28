---
name: machine-learning
roles: data-analyst, developer
use-when: training, checking or running prediction models
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Contracts and Data
- Test a simple rule or heuristic before building ML; define the business metric, decision owner, and mistake budget first.
- Lock a data contract: entity key, label timestamp, label delay, allowed nulls, ranges, and snapshot ID.
- Prevent leakage: join features at prediction time only, use chronological splits for time series, and never tune thresholds on the test set.
- Keep train and serve transforms in one shared module, and strip PII from artifacts, logs, and prompts.
- Common mistake: building on hidden notebook state instead of a versioned, runnable script.
## Training and PyTorch
- Start with a simple baseline (e.g., logistic regression or a single linear layer) before adding model complexity.
- Set all seeds (`torch.manual_seed`, `np.random.seed`, `random.seed`); on NVIDIA also `torch.backends.cudnn.deterministic = True` and `benchmark = False`. Results can still differ between machines.
- Pick the device once (`cuda`, `mps` on a Mac, else `cpu`) and use `.to(device)`; never hardcode `.cuda()`.
- Use `optimizer.zero_grad(set_to_none=True)` and `clip_grad_norm_(..., max_norm=1.0)`; add mixed precision (`torch.amp.autocast`) only where the device supports it.
- Tune `DataLoader` workers by measuring; `pin_memory=True` helps only with NVIDIA, and `drop_last=True` avoids a tiny last batch with BatchNorm.
- Save `model_state_dict`, `optimizer_state_dict`, `epoch`, and `loss`; load with `torch.load(..., map_location="cpu", weights_only=True)`.
- Common mistakes: forgetting `model.eval()` and `torch.no_grad()` in validation, or calling `backward()` on `loss.item()` instead of the loss itself.
## Evaluation and Rollout
- Compare every candidate against both a simple baseline and the current production model using slice metrics and confidence intervals.
- Pick metrics by error cost: precision for costly false positives, recall for missed positives, AUC for ordering, plus p95 latency and cost.
- Enforce automated, fail-closed promotion gates (e.g., min AUC, max calibration error, max p95 latency) in CI.
- Cluster errors by cohort, freshness, and source; turn each bug into a regression test rather than a vague "improve model" task.
- Wrap inference behind an API or service boundary with a feature flag, timeout, rule-based fallback, and artifact-switch rollback.
## Ranking and Serving
- Use the 6-stage ranking order: Source (parallel) -> Hydrator (parallel) -> Filter (cheap first) -> Scorer (chain) -> Selector (top K) -> SideEffect (async).
- Filter before scoring so expensive models never score ineligible items, and run side effects fire-and-forget so they never block responses.
- Choose multi-action prediction (weighted `P(action)` at serve time) when objectives change often, instead of retraining a single relevance score.
- Default to isolated candidate scoring for determinism and caching; target 100-300ms for online request-time pipelines.
- Monitor system health (error rate, p50/p95/p99 latency), feature null/range drift, prediction drift, and delayed labels.
## Check before done
- Data contract locks entity key, point-in-time joins, split policy, and PII exclusion.
- Training runs reproducibly from a script with fixed seeds, shared transforms, and saved checkpoints.
- Promotion gates pass against baseline and production models across key slices and latency budgets.
- Serving validates inputs, logs model version, and has a tested fallback, feature flag, and rollback artifact.
- Monitoring tracks feature drift, prediction drift, and delayed labels, not just uptime.
