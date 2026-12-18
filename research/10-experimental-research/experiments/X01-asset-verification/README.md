# X01 · Spatial Asset Transfer Verification

**Partially executed · Inconclusive**  
NexEngine · AUTHOR · X1

## Question and prediction

Can authored assertions find silent asset loss beyond ordinary review? The proposed comparison predicts the following outcome. X1 applies in full. Machine slice R1-M requires ≥2 distinct additional detections vs validator alone, ≤1 false alert per 24 clean imports and sample tolerance 0.00001. At least two additional distinct confirmed detections across both targets combined, at most one false alert in 24 clean target runs and no increase in median review time

Parity or a required miss defeats the incremental claim. No reviewers or visual reference adjudication. Reject full claim if routine methods suffice. Drop separate tool if ordinary checks catch every consequential loss or value disappears after importer fix

## Controlled comparison

12 paired glTF triangles, four each metadata, second UV and translation track. Compare both pinned loaders at 0, 0.5 and 1 s.  Baseline availability — Validator only. The intended comparison uses Khronos Validator, reference viewer and timed manual inspection. See [frozen design](../../protocols/X01.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for RA17 RA15 RA07.

## Observations and interpretation

Authored checks caught 24/24 altered imports across three classes with 0/24 clean alerts. Validator errors and warnings were zero across 24 assets.

Validation addresses format. The added oracle knows intended values. Four variants per class share geometry and change the input before loading. No importer defect was discovered. Babylon evaluates keys, Three samples its mixer. Neither tests displayed pixels.

## Implication and next test

Compare against a reference viewer and blinded reviewers on representative licensed exports with pinned exporters. Retain assertions only if routine review misses consequential losses.

## Reproduction and dispersion

Run `python3 -B run.py NEW X01` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [hosts.mjs](../../hosts.mjs). Raw batches [A.jsonl](A.jsonl).

**Passed · R1-M only.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| extra_classes_count | 3 | 3 | 3 | 0 |
| false_count | 0 | 0 | 0 | 0 |
| miss_count | 0 | 0 | 0 | 0 |
| validator_errors_count | 0 | 0 | 0 | 0 |
| validator_warnings_count | 0 | 0 | 0 | 0 |
