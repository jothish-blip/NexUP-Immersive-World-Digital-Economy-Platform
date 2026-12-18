# X05 · Persistent Spatial State

**Executed · Supported within tested conditions**  
NexNodes NexWorld NexHousing · LOGIC WORLD TWIN · 005-v1

## Question and prediction

Can conventional stores restore versioned spatial state safely? The proposed comparison predicts the following outcome. Each method must recover all declared intact states exactly, explicitly reject damage or incompatible data, retain previous revision and accept only one conflicting edit. Zero silent errors.

Parity or a required miss defeats the incremental claim. Fail any required check. Reject special storage if ordinary mechanisms suffice. Local file interruption is staged, not power loss.

## Controlled comparison

At 32 and 1024 objects compare full revisions, immutable events and checkpoint plus tail. Restore in a fresh process. Interrupt publication, damage one record, migrate schema, duplicate and contend over a revision. Baseline availability — Available locally. The intended comparison uses Versioned atomic JSON and SQLite transactions. See [frozen design](../../protocols/X05.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for C37 and RB06. P031 is in the [developer problem register](../../../03-datasets/developer-problem-register.csv).

## Observations and interpretation

All eight size and method combinations recovered their intact state and prior revision. At 1,024 objects the hybrid used 96,163 B against 3,165,889 B for JSON. Median fresh restores were 34.88 and 38.96 ms respectively.

The hybrid discards early history and batches the tail. Full stores keep 33 revisions. Startup includes Python. Staged pending files and rollback exercise publication. Damage checks cover a common envelope, leaving tail substitution untested. Competing edits are serialized.

## Implication and next test

Keep ordinary stores for local arrangements. Compare equal durability, retention and repair under process loss, malformed tails and competing writers before evaluating a new log.

## Reproduction and dispersion

Run `python3 -B run.py NEW X05` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [desktop.py](../../desktop.py). Raw batches [A.jsonl](A.jsonl).

**Passed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| correct_paths_count | 8 | 8 | 8 | 0 |
| events_bytes | 96309 | 96309 | 96309 | 0 |
| events_restart_ms | 34.59642 | 34.10625 | 35.50796 | 0.5353115 |
| events_restore_ms | 1.12875 | 1.112417 | 1.158375 | 0.01667529 |
| events_save_ms | 1.397833 | 1.377541 | 1.544 | 0.06894622 |
| hybrid_bytes | 96163 | 96163 | 96163 | 0 |
| hybrid_restart_ms | 34.88271 | 34.68604 | 35.59696 | 0.4385511 |
| hybrid_restore_ms | 1.109125 | 1.089334 | 1.130667 | 0.01690272 |
| hybrid_save_ms | 1.378417 | 1.351625 | 1.447334 | 0.04333442 |
| json_bytes | 3165889 | 3165889 | 3165889 | 0 |
| json_restart_ms | 38.95638 | 34.61892 | 39.74104 | 2.552939 |
| json_restore_ms | 2.21425 | 2.147583 | 2.48575 | 0.1552758 |
| json_save_ms | 40.25937 | 39.52029 | 42.86683 | 1.329652 |
| sqlite_bytes | 3186688 | 3186688 | 3186688 | 0 |
| sqlite_restart_ms | 35.05192 | 34.57683 | 36.81008 | 0.8908938 |
| sqlite_restore_ms | 1.162083 | 1.112167 | 1.190791 | 0.02912676 |
| sqlite_save_ms | 49.03221 | 48.47754 | 52.84579 | 1.813254 |
