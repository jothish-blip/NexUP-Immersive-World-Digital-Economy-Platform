# X14 · Independent Developer Infrastructure Integration

**Executed · Supported within tested conditions**  
NexNodes NexEngine · DUAL · 005-v1

## Question and prediction

Can two isolated clients use one narrow contract across providers? The proposed comparison predicts the following outcome. All four combinations match their own reference, no client code changes across providers, clean removal and explicit refusal of unknown versions.

Parity or a required miss defeats the incremental claim. Reject reuse on client-specific service branches or any mismatch. No independent adoption measure.

## Controlled comparison

Two separate processes for lesson notes and moving-object history. Swap JSON and SQLite via a local command contract. Test missing data, restore, export, erase and version rejection. Baseline availability — Available locally. The intended comparison uses Client-owned direct JSON export. See [frozen design](../../protocols/X14.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for D33 RB14.

## Observations and interpretation

Both clients passed with both providers after the failed warm-up. Canonical exports were 297 B for notes and 1,010 B for motion. No client edits were required to switch.

Three provider processes per client cycle cover empty read, version refusal, write, reopen, export, erase and missing read. Direct JSON round-trip supplies the value oracle. Single-write files and shared authorship understate lifecycle and adoption cost.

## Implication and next test

Test schema upgrade, partial writes and a third application built from the contract by an independent developer. Require a real integration decision before inferring platform value.

## Reproduction and dispersion

Run `python3 -B run.py NEW X14` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [integrate.py](../../integrate.py). Raw batches [A.jsonl](A.jsonl) · [B.jsonl](B.jsonl).

**Passed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| lesson_json_bytes | 297 | 297 | 297 | 0 |
| lesson_json_ms | 127.6315 | 121.9525 | 135.201 | 5.782716 |
| lesson_json_pass_count | 1 | 1 | 1 | 0 |
| lesson_sqlite_bytes | 297 | 297 | 297 | 0 |
| lesson_sqlite_ms | 130.7612 | 123.1838 | 139.9315 | 5.980022 |
| lesson_sqlite_pass_count | 1 | 1 | 1 | 0 |
| motion_json_bytes | 1010 | 1010 | 1010 | 0 |
| motion_json_ms | 131.0311 | 125.0102 | 156.2063 | 12.19779 |
| motion_json_pass_count | 1 | 1 | 1 | 0 |
| motion_sqlite_bytes | 1010 | 1010 | 1010 | 0 |
| motion_sqlite_ms | 133.9311 | 129.9076 | 180.845 | 21.52108 |
| motion_sqlite_pass_count | 1 | 1 | 1 | 0 |
