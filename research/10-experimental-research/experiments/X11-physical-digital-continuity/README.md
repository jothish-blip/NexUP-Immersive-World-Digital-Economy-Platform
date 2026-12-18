# X11 · Physical-Digital Environment Continuity

**Executed · Supported within tested conditions**  
NexHousing NexNodes · HOUSING TWIN · 005-v1

## Question and prediction

Can metadata distinguish safe from stale synthetic placement? The proposed comparison predicts the following outcome. All labels correct, no unsafe acceptance and valid transformed points within 0.000001 m. Confirm explicit return after reference refresh.

Parity or a required miss defeats the incremental claim. Any false accept rejects. No physical tracking claims.

## Controlled comparison

Two simulated device frames, ten labeled returns each. Compare a revision, confidence, presence, site, object and reference guard to direct transform. Include moved and rebound cases. Baseline availability — Available locally. The intended comparison uses Matrix transform and ID lookup alone. See [frozen design](../../protocols/X11.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for RB08 RB10.

## Observations and interpretation

The guard matched 20/20 labels. Bare lookup accepted 12 unsafe returns. Guarded valid error was zero against constructed points in two planar frames.

The six valid cases include updated points and offsets. The remaining labels encode known invalid metadata. Rounding and right-angle rotations simplify the test. A physically moved object with plausible current metadata could still pass.

## Implication and next test

Require site, map and reference freshness before placement. Obtain X03 evidence on confident but wrong references and physical displacement.

## Reproduction and dispersion

Run `python3 -B run.py NEW X11` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [desktop.py](../../desktop.py). Raw batches [A.jsonl](A.jsonl).

**Passed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| bare_wrong_accepts_count | 12 | 12 | 12 | 0 |
| guard_correct_count | 20 | 20 | 20 | 0 |
| guard_wrong_accepts_count | 0 | 0 | 0 | 0 |
| max_valid_m | 0 | 0 | 0 | 0 |
| record_bytes | 120 | 120 | 120 | 0 |
