# X12 · Digital Ownership, Identity and Permissions

**Executed · Supported within tested conditions**  
NexHousing NexNodes NexWorld · RIGHTS · 005-v1

## Question and prediction

Can a central versioned policy preserve digital entitlement decisions? The proposed comparison predicts the following outcome. Every versioned decision matches the fixed oracle, zero unauthorized actions, all decisions accounted for and exact state round-trip.

Parity or a required miss defeats the incremental claim. Reject any variant with unsafe acceptance. All comparison writes are dry-run. No real access or title claim.

## Controlled comparison

Compare current grants, role scope, attribute checks and versioned writes on synthetic identities, tenant, expiry, transfer, recovery, offline and stale updates. Export and reload policy. Baseline availability — Available locally. The intended comparison uses Central ACL and role membership. See [frozen design](../../protocols/X12.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for RE07 C25.

## Observations and interpretation

Versioned checks matched 13/13 and preserved exported policy. Role, ACL, attribute and version variants allowed 7, 2, 1 and 0 unauthorized requests respectively.

The ordered oracle covers expiry, transfer, stale revision, recovery and tenant boundaries. Roles are deliberately coarse. Revocation state is current and decisions are dry runs. No identity proof, legal title or disconnected enforcement was measured.

## Implication and next test

Retain centralized checks as a control. Test concurrent transfers, cache invalidation, recovery disputes and audit integrity before stronger claims.

## Reproduction and dispersion

Run `python3 -B run.py NEW X12` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [desktop.py](../../desktop.py). Raw batches [A.jsonl](A.jsonl).

**Passed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| acl_correct_count | 11 | 11 | 11 | 0 |
| acl_export_exact_count | 1 | 1 | 1 | 0 |
| acl_median_us | 0.125 | 0.125 | 0.166 | 0.01833576 |
| acl_unauthorized_count | 2 | 2 | 2 | 0 |
| attributes_correct_count | 12 | 12 | 12 | 0 |
| attributes_export_exact_count | 1 | 1 | 1 | 0 |
| attributes_median_us | 0.084 | 0.083 | 0.125 | 0.02264288 |
| attributes_unauthorized_count | 1 | 1 | 1 | 0 |
| role_correct_count | 4 | 4 | 4 | 0 |
| role_export_exact_count | 1 | 1 | 1 | 0 |
| role_median_us | 0.125 | 0.125 | 0.125 | 0 |
| role_unauthorized_count | 7 | 7 | 7 | 0 |
| version_correct_count | 13 | 13 | 13 | 0 |
| version_export_exact_count | 1 | 1 | 1 | 0 |
| version_median_us | 0.125 | 0.125 | 0.166 | 0.01833576 |
| version_unauthorized_count | 0 | 0 | 0 | 0 |
