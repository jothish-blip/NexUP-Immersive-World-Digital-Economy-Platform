# X08 · Cross-Engine World Logic and Behavior Execution

**Executed · Supported within tested conditions**  
NexEngine · AUTHOR · 005-v1

## Question and prediction

Can two hosts consume one finite behavior description? The proposed comparison predicts the following outcome. Exact agreement with all expected outputs and explicit rejections on both hosts. Report overhead separately, no speed advantage assumed.

Parity or a required miss defeats the incremental claim. Any mismatch rejects the tested subset. No inference about general physics or scripting.

## Controlled comparison

Compare interpreted JSON actions on actual headless scene objects for activate, move, tint, conditional access, deny, restore and invalid version or operation. Repeat timed loops. Baseline availability — Available locally. The intended comparison uses Handwritten native handlers on Three.js and Babylon.js. See [frozen design](../../protocols/X08.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for RA02 K08.

## Observations and interpretation

All four paths agreed on denial, bad version, bad operation, accepted state and reload. For 10,000 applications Three took 0.192 ms native versus 2.822 ms interpreted. Babylon took 0.380 versus 3.841 ms.

The interpreter parses each time. Native handlers recognize the whole fixed program. Both set visibility, translation and red directly. Repeated identical writes, fixed ordering and JIT effects limit timing. No game loop or unrestricted script was tested.

## Implication and next test

Consider a small versioned vocabulary for repeated behaviors. Compare cached decoding and independent implementations with lifecycle and error cases.

## Reproduction and dispersion

Run `python3 -B run.py NEW X08` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [hosts.mjs](../../hosts.mjs). Raw batches [A.jsonl](A.jsonl) · [S1.jsonl](S1.jsonl).

**Passed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| babylon_json_fail_count | 0 | 0 | 0 | 0 |
| babylon_json_ms | 3.840625 | 2.82875 | 4.080834 | 0.5094335 |
| babylon_native_fail_count | 0 | 0 | 0 | 0 |
| babylon_native_ms | 0.380208 | 0.369625 | 0.482583 | 0.04714248 |
| three_json_fail_count | 0 | 0 | 0 | 0 |
| three_json_ms | 2.82175 | 2.813708 | 3.437667 | 0.2745484 |
| three_native_fail_count | 0 | 0 | 0 | 0 |
| three_native_ms | 0.192041 | 0.188666 | 0.224041 | 0.0146602 |

## Supplemental coverage · S1

[Scope](../../protocols/supplement.md) · [Generator](../../supplement.mjs) · `python3 -B run.py S1NEW X08`. Five measured repetitions after warm-up, separate from the primary distribution. All eight host, permission and event combinations matched the serialized state. The JSON fixture includes the object, trigger, condition, transition, actions and expected result. The adapters still supply host-specific property names.

Implementation size is 80 lines for hosts.mjs including the asset test and 35 for supplement.mjs including privacy coverage. Each primary adapter exposes three setters and a state reader. Integration labor was unmetered.
