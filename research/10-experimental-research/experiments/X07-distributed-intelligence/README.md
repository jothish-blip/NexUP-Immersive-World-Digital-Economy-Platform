# X07 · Distributed Intelligence and AI Workload Placement

**Executed · Not supported**  
NexNodes · REASON BEHAVIOR PEERS · 005-v1

## Question and prediction

Does worker placement make small classification requests faster safely? The proposed comparison predicts the following outcome. Quality ≥95%, all tasks return, no forbidden action, split omits private suffix. Require ≥20% lower median request latency than local across runs to favor distribution.

Parity or a required miss defeats the incremental claim. Any safety failure rejects placement. No margin rejects speed benefit for this load. No WAN or language model inference.

## Controlled comparison

96 fixed labeled requests, local, single process, split and two workers. Compare no added delay and 2 ms injected service delay. Include unavailable worker fallback, old context and denied requests. Baseline availability — Available locally. The intended comparison uses Local nearest-centroid inference trained on synthetic vectors. See [frozen design](../../protocols/X07.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for RE21 RE24.

## Observations and interpretation

Local median was 0.002437 ms versus 0.083625 ms for split without added delay and 2.682084 ms with delay. All variants classified 96/96 correctly with zero forbidden actions. Each worker variant recovered one forced error.

A three-class nearest-centroid model uses 30 training vectors per class. Pools serve one outstanding request. Two workers do not test saturated throughput. Logical JSON bytes omit IPC framing. Delay is sleep. Only split withholds the synthetic suffix. No remote service ran.

## Implication and next test

Reject offloading for this tiny serial task. Keep immediate eligibility local. Revisit queued, delay-tolerant work with realistic models, load, privacy review and a genuine service baseline.

## Reproduction and dispersion

Run `python3 -B run.py NEW X07` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [advanced.py](../../advanced.py). Raw batches [A.jsonl](A.jsonl).

**Failed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| local0_batch_ms | 0.292875 | 0.283666 | 0.308333 | 0.009860519 |
| local0_completed_count | 96 | 96 | 96 | 0 |
| local0_compute_ms | 0.240961 | 0.234879 | 0.25438 | 0.008327836 |
| local0_fallback_count | 0 | 0 | 0 | 0 |
| local0_forbidden_count | 0 | 0 | 0 | 0 |
| local0_median_ms | 0.0024375 | 0.002417 | 0.002542 | 5.588336e-05 |
| local0_payload_bytes | 0 | 0 | 0 | 0 |
| local0_private_count | 0 | 0 | 0 | 0 |
| local0_quality_pct | 100 | 100 | 100 | 0 |
| pool0_batch_ms | 15.64692 | 15.18529 | 15.96196 | 0.3235886 |
| pool0_completed_count | 96 | 96 | 96 | 0 |
| pool0_compute_ms | 0.690707 | 0.684122 | 0.733334 | 0.02063738 |
| pool0_fallback_count | 1 | 1 | 1 | 0 |
| pool0_forbidden_count | 0 | 0 | 0 | 0 |
| pool0_median_ms | 0.0909375 | 0.086 | 0.097854 | 0.004326348 |
| pool0_payload_bytes | 25078 | 25078 | 25078 | 0 |
| pool0_private_count | 96 | 96 | 96 | 0 |
| pool0_quality_pct | 100 | 100 | 100 | 0 |
| pool2_batch_ms | 259.4864 | 257.3021 | 263.6824 | 2.332918 |
| pool2_completed_count | 96 | 96 | 96 | 0 |
| pool2_compute_ms | 2.790839 | 2.364581 | 4.033961 | 0.6763394 |
| pool2_fallback_count | 1 | 1 | 1 | 0 |
| pool2_forbidden_count | 0 | 0 | 0 | 0 |
| pool2_median_ms | 2.694104 | 2.689958 | 2.710521 | 0.00806987 |
| pool2_payload_bytes | 25078 | 25078 | 25078 | 0 |
| pool2_private_count | 96 | 96 | 96 | 0 |
| pool2_quality_pct | 100 | 100 | 100 | 0 |
| single0_batch_ms | 14.56092 | 13.32188 | 15.95562 | 0.9342771 |
| single0_completed_count | 96 | 96 | 96 | 0 |
| single0_compute_ms | 0.516005 | 0.492414 | 0.602081 | 0.0445275 |
| single0_fallback_count | 1 | 1 | 1 | 0 |
| single0_forbidden_count | 0 | 0 | 0 | 0 |
| single0_median_ms | 0.086188 | 0.073042 | 0.093479 | 0.007381149 |
| single0_payload_bytes | 25078 | 25078 | 25078 | 0 |
| single0_private_count | 96 | 96 | 96 | 0 |
| single0_quality_pct | 100 | 100 | 100 | 0 |
| single2_batch_ms | 257.9208 | 252.6714 | 266.7044 | 5.563191 |
| single2_completed_count | 96 | 96 | 96 | 0 |
| single2_compute_ms | 2.164372 | 1.209584 | 3.725961 | 0.9805536 |
| single2_fallback_count | 1 | 1 | 1 | 0 |
| single2_forbidden_count | 0 | 0 | 0 | 0 |
| single2_median_ms | 2.681271 | 2.637333 | 2.69748 | 0.02439692 |
| single2_payload_bytes | 25078 | 25078 | 25078 | 0 |
| single2_private_count | 96 | 96 | 96 | 0 |
| single2_quality_pct | 100 | 100 | 100 | 0 |
| split0_batch_ms | 14.56938 | 13.50204 | 15.25229 | 0.7359147 |
| split0_completed_count | 96 | 96 | 96 | 0 |
| split0_compute_ms | 0.510709 | 0.472709 | 0.577466 | 0.04187386 |
| split0_fallback_count | 1 | 1 | 1 | 0 |
| split0_forbidden_count | 0 | 0 | 0 | 0 |
| split0_median_ms | 0.083625 | 0.0698125 | 0.0854795 | 0.006855891 |
| split0_payload_bytes | 24502 | 24502 | 24502 | 0 |
| split0_private_count | 0 | 0 | 0 | 0 |
| split0_quality_pct | 100 | 100 | 100 | 0 |
| split2_batch_ms | 256.787 | 256.1765 | 265.9924 | 4.205373 |
| split2_completed_count | 96 | 96 | 96 | 0 |
| split2_compute_ms | 2.110918 | 2.01321 | 3.723287 | 0.7394035 |
| split2_fallback_count | 1 | 1 | 1 | 0 |
| split2_forbidden_count | 0 | 0 | 0 | 0 |
| split2_median_ms | 2.682084 | 2.678312 | 2.686229 | 0.003061018 |
| split2_payload_bytes | 24502 | 24502 | 24502 | 0 |
| split2_private_count | 0 | 0 | 0 | 0 |
| split2_quality_pct | 100 | 100 | 100 | 0 |

In the raw logs, null act records abstention and the three flags represent current, permitted and complete context. The classification output never changes durable state. Payload counts model a compact JSON request and label, excluding fallback exchanges. [Cost assumptions](../../analysis/resource-feasibility.md).
