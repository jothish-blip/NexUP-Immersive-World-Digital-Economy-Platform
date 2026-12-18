# X10 · Multi-User Spatial Environment Synchronization

**Executed · Supported within tested conditions**  
NexNodes NexWorld · WORLD PEERS · 005-v1

## Question and prediction

Can versioned updates converge after delivery faults with less transfer than full snapshots? The proposed comparison predicts the following outcome. All repaired clients exactly match canonical revisions, zero stale overwrites or double application, ≥20% fewer payload bytes for repaired events than periodic snapshots at both scales.

Parity or a required miss defeats the incremental claim. Reject savings if either scale misses. Unrepaired events are a negative control. Logical delay only.

## Controlled comparison

4 and 16 local replicas, 120 edit slots on eight objects. Compare snapshots to per-object versioned updates with and without repair. Drop, delay, duplicate, reorder, reconnect and restart authority. Baseline availability — Available locally. The intended comparison uses Serialized authority with periodic full snapshots and final repair. See [frozen design](../../protocols/X10.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for RC01 RC02.

## Observations and interpretation

Repaired updates sent 6,160 versus 8,778 B at four replicas and 26,279 versus 37,316 B at sixteen. Both repaired methods converged. Unrepaired updates left 4 and 12 divergent clients respectively.

Absolute per-object revisions suppress duplicates. One final full repair assumes successful delivery. The baseline sends all objects every fifth edit. Counts include attempted drops and duplicates, excluding framing. Delayed packets use logical ticks. Only authority state reloads.

## Implication and next test

Retain explicit repair. Compare adaptive checkpoints and sparse repair on variable object sizes with real reconnects and competing authorities.

## Reproduction and dispersion

Run `python3 -B run.py NEW X10` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [desktop.py](../../desktop.py). Raw batches [A.jsonl](A.jsonl).

**Passed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| delta_16_before_repair_count | 12 | 12 | 12 | 0 |
| delta_16_bytes | 24727 | 24727 | 24727 | 0 |
| delta_16_divergent_count | 12 | 12 | 12 | 0 |
| delta_16_repair_ms | 0.000166 | 8.3e-05 | 0.000167 | 4.53729e-05 |
| delta_16_stale_accepted_count | 0 | 0 | 0 | 0 |
| delta_4_before_repair_count | 4 | 4 | 4 | 0 |
| delta_4_bytes | 5772 | 5772 | 5772 | 0 |
| delta_4_divergent_count | 4 | 4 | 4 | 0 |
| delta_4_repair_ms | 0.000167 | 0.000167 | 0.000167 | 0 |
| delta_4_stale_accepted_count | 0 | 0 | 0 | 0 |
| repaired_16_before_repair_count | 12 | 12 | 12 | 0 |
| repaired_16_bytes | 26279 | 26279 | 26279 | 0 |
| repaired_16_divergent_count | 0 | 0 | 0 | 0 |
| repaired_16_repair_ms | 0.03275 | 0.030333 | 0.03325 | 0.001158806 |
| repaired_16_stale_accepted_count | 0 | 0 | 0 | 0 |
| repaired_4_before_repair_count | 4 | 4 | 4 | 0 |
| repaired_4_bytes | 6160 | 6160 | 6160 | 0 |
| repaired_4_divergent_count | 0 | 0 | 0 | 0 |
| repaired_4_repair_ms | 0.009667 | 0.009458 | 0.009834 | 0.0001546328 |
| repaired_4_stale_accepted_count | 0 | 0 | 0 | 0 |
| snapshot_16_before_repair_count | 2 | 2 | 2 | 0 |
| snapshot_16_bytes | 37316 | 37316 | 37316 | 0 |
| snapshot_16_divergent_count | 0 | 0 | 0 | 0 |
| snapshot_16_repair_ms | 0.03075 | 0.030042 | 0.03125 | 0.0004754049 |
| snapshot_16_stale_accepted_count | 0 | 0 | 0 | 0 |
| snapshot_4_before_repair_count | 1 | 1 | 1 | 0 |
| snapshot_4_bytes | 8778 | 8778 | 8778 | 0 |
| snapshot_4_divergent_count | 0 | 0 | 0 | 0 |
| snapshot_4_repair_ms | 0.010417 | 0.010208 | 0.010583 | 0.0001394686 |
| snapshot_4_stale_accepted_count | 0 | 0 | 0 | 0 |
