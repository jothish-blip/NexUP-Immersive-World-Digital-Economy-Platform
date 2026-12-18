# X02 · Spatial Telemetry Privacy Review

**Partially executed · Inconclusive**  
All four · RIGHTS BEHAVIOR · X2

## Question and prediction

Can a field inventory preserve diagnostic utility and shorten review? The proposed comparison predicts the following outcome. X2 applies. Machine gate zero misses and ≤1 false alarm in ten clean exports, intact diagnostic code. Zero misses, at most one clean false alarm, no decline in correct diagnoses and at least 20% lower median time

Parity or a required miss defeats the incremental claim. Manual timing and correctness unavailable. Reject assurance beyond the export. Reject broad assurance if hidden flows are required. Drop narrow check if a manual checklist ties twice.

## Controlled comparison

10 paired JSON exports with one violation per altered case. Compare nested names, types and retention to a typed policy. R1-M uses a names-only check as a secondary ablation. Baseline availability — Names only substitute. The intended comparison uses Counterbalanced two-reviewer manual declaration checklist. See [frozen design](../../protocols/X02.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for RE23 D24.

## Observations and interpretation

The inventory detected 10/10 seeded changes with zero clean alerts. Names alone missed six. All 20 codes remained readable.

Four extra fields, three type errors and three retention changes exhaust the policy. The same author defined both checks and cases. Preserving a code measures a narrow utility proxy. No masking, live collection, legal compliance or reviewer time was tested.

## Implication and next test

Counterbalance two independent reviewers against a declaration checklist. Add unseen nested and missing fields and assess diagnostic tasks.

## Reproduction and dispersion

Run `python3 -B run.py NEW X02` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [desktop.py](../../desktop.py). Raw batches [A.jsonl](A.jsonl) · [S1.jsonl](S1.jsonl).

**Passed · R1-M only.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| clean_alerts_count | 0 | 0 | 0 | 0 |
| codes_intact_count | 20 | 20 | 20 | 0 |
| inventory_missed_count | 0 | 0 | 0 | 0 |
| names_missed_count | 6 | 6 | 6 | 0 |

## Supplemental coverage · S1

[Scope](../../protocols/supplement.md) · [Generator](../../supplement.mjs) · `python3 -B run.py S1NEW X02`. Five measured repetitions after warm-up, separate from the primary distribution. Ten new nested keys across ten pairs. Both names and typed checks caught all ten, no clean alerts, 20 intact codes. The added value in batch A depends on type and retention changes.
