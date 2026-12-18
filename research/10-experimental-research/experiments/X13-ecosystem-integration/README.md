# X13 · Integrated Spatial Environment Capability

**Executed · Supported within tested conditions**  
All four · WORLD HOUSING RIGHTS · 005-v1

## Question and prediction

Can independent local components restore shared and private outcomes together? The proposed comparison predicts the following outcome. Exact accepted public and private state on both providers. Zero private-field leak to public projection, denied writes and stale placements withheld, damaged restore isolated.

Parity or a required miss defeats the incremental claim. Any divergence or unintended disclosure rejects integration. No immersive use or real users.

## Controlled comparison

After component checks, combine state, scheduled rule, authority, policy and frame checks. Disconnect, reopen on two storage providers, inject revoked access, stale map and broken record. Baseline availability — Available locally. The intended comparison uses Direct sequential reference state with a saved revision. See [frozen design](../../protocols/X13.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for B10 C37.

## Observations and interpretation

Both stores restored the eight-object arrangement. Object 7 reached 44, the world returned 17 and the owner recovered point [3,1]. Both withheld revoked edits and stale references. No private marker entered either projection.

Five concerns share one process and schema. Recovery medians of 0.092 and 0.151 ms include replay and checks for JSON and SQLite. A corrupt copy failed while the saved revision remained readable. The public projection is allowlisted. No trust boundary was exercised.

## Implication and next test

Keep projection, rule execution, persistence, grants and frame validation separable. Interrupt between grant changes and delivery to test stale caches and durable atomicity.

## Reproduction and dispersion

Run `python3 -B run.py NEW X13` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [integrate.py](../../integrate.py). Raw batches [A.jsonl](A.jsonl).

**Passed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| json_leak_count | 0 | 0 | 0 | 0 |
| json_pass_count | 1 | 1 | 1 | 0 |
| json_recovery_ms | 0.091917 | 0.088083 | 0.096333 | 0.002972686 |
| sqlite_leak_count | 0 | 0 | 0 | 0 |
| sqlite_pass_count | 1 | 1 | 1 | 0 |
| sqlite_recovery_ms | 0.151208 | 0.125417 | 0.173542 | 0.02108988 |
