# X06 · Continuous World Logic Execution

**Executed · Supported within tested conditions**  
NexEngine NexNodes · LOGIC BEHAVIOR WORLD · 005-v1

## Question and prediction

Can event execution reproduce continuous deterministic changes with fewer evaluations? The proposed comparison predicts the following outcome. Exact resource, version and event totals for active models with no duplicates. At least 90% fewer scheduled evaluations than ticks for sparse events.

Parity or a required miss defeats the incremental claim. Reject equivalence on any drift. Pause is a distinct policy. No claim about missed real-time external effects.

## Controlled comparison

Compare ticks, scheduled batches, lazy reconstruction and pause. Two rate versions, ordered actions, delayed duplicate and checkpoint restart. Count wakeups and compare state at return. Baseline availability — Available locally. The intended comparison uses Fixed 3600 one-second logical ticks and paused save. See [frozen design](../../protocols/X06.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for C37 RB13.

## Observations and interpretation

All active modes reached 5,420 units and four distinct events. Scheduling took six evaluations against 3,600 ticks. Lazy reconstruction took five. Pause missed all four.

A constant rate between changes permits arithmetic skipping. The checkpoint adds an evaluation. A threshold flag can be late even when the return matches. Two different actions at one timestamp could collide in the slot map.

## Implication and next test

Pause static scenes, reconstruct return-only balances and schedule deadlines. Test same-time ordering and observable mid-session actions before continuous use.

## Reproduction and dispersion

Run `python3 -B run.py NEW X06` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [desktop.py](../../desktop.py). Raw batches [A.jsonl](A.jsonl).

**Passed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| lazy_evaluations_count | 5 | 5 | 5 | 0 |
| lazy_matches_count | 1 | 1 | 1 | 0 |
| lazy_ms | 0.00375 | 0.003708 | 0.003917 | 8.66591e-05 |
| pause_evaluations_count | 0 | 0 | 0 | 0 |
| pause_matches_count | 0 | 0 | 0 | 0 |
| pause_ms | 0.000375 | 0.000292 | 0.000417 | 4.753735e-05 |
| scheduled_evaluations_count | 6 | 6 | 6 | 0 |
| scheduled_matches_count | 1 | 1 | 1 | 0 |
| scheduled_ms | 0.015375 | 0.01525 | 0.01675 | 0.0007104136 |
| tick_evaluations_count | 3600 | 3600 | 3600 | 0 |
| tick_matches_count | 1 | 1 | 1 | 0 |
| tick_ms | 0.216875 | 0.213875 | 0.218708 | 0.00182053 |
