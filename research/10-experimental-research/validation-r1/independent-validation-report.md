# Independent experimental validation · Phase 05

**NEXUP-RD-005-R1 · 14 December 2026 · Submitted for founder review**

All five reported defects were reproduced and corrected locally. The paired checks rose from 51/105 to 105/105. The original machine decisions stayed unchanged because the historical workloads did not exercise these failures. The [independent register](../../03-datasets/independent-finding-register.csv) identifies the actual examples. This review implements the founder-supplied cases and separate synthetic oracles. No new independent human reviewer participated.

## Method and original evidence

The incoming ZIP matched all 302 files byte for byte, with SHA-256 2b1cfb759d4a81f997060e56f9e92e2e136be8d2d02fa64c8207506169a0fe8a. The parent had 43 CSV datasets, 257 evidence records, 14 primary protocols, ten code files, 70 measured runs and 1,640 benchmark values. [Original verification](../verify.py) and [R1 audit](audit.py) check frozen designs, run identity, source digests, machine outcomes and raw metric lineage. The historical X14 failure remains. No source register or opportunity score was changed.

The parent, R1a and R1b each ran twelve primary workloads plus two S1 supplements. Each batch used one warm-up and five measured processes with the parent seed and dependencies. That gives 252 fresh workload attempts, 210 measured runs and 4,920 metric values. The [execution ledger](../../03-datasets/r1-executions.csv) and [values](../../03-datasets/r1-benchmark-values.csv) exclude separate regression invocations from these counts. Fixed cases test repeatability on one machine. They cannot estimate frequencies in production.

## Independent findings and regression evidence

| ID | Workload | Parent observation | Final observation | Cause | Correction |
| --- | --- | --- | --- | --- | --- |
| V01 | X06 | [12,["B"],1] | [17,["A","B"],1] | Single slot per time overwrote earlier actions | Group events and sort identifiers within each timestamp |
| V02 | X06 | [20,["A","A"],1] | [15,["A"],1] | Deduplication ended with each call | Persist ID, operation and argument with state and time cursor |
| V03 | X05 | 999 | "rejected" | Snapshot checksum excluded raw event bytes | Bind raw tail digest, count, end revision and final state digest to checkpoint |
| V04 | X11 | [3.0,1.0] | null | NaN evaded minimum comparison | Enforce finite typed confidence in [0,1] before acceptance threshold |
| V05 | X11 | ["nan",1.0] | null | Nonfinite offset propagated into the output | Require finite inputs and output, exact shape and known reference metadata |

[Detailed root causes and recovery semantics](root-cause-report.md) · [Original challenges](pre/cases.jsonl) · [First correction](trial/cases.jsonl) · [Isolated parent](pre/isolated.jsonl) · [R1a](post/isolated.jsonl) · [Final R1b](final/isolated.jsonl)

Commit 0ec5e5a preserved the 105 checks and original failures before changes. The first correction passed 104. X05-snapshot-True reused a path left with a mismatched checkpoint by X05-snapshot-False. The immutable writer refused that fixture before restoration. The [isolation change](isolate.py) assigned distinct paths and preserved all inputs, actions and expected results. The parent again passed 51. Both corrected versions passed 105. The count includes three sets of six equal-retention trials and a negative control that expects divergence after a lost repair.

[Separate probes before](post/boundaries.jsonl) and [after hardening](final/boundaries.jsonl) document public identifier exposure, sequential JSON overwrites and persistent limits. A valid replacement of both history files still passes. Equal-revision peers still require a newer authoritative repair. Retaining these counterexamples limits the conclusions below.

## Workload decisions

Pass and Fail refer to machine criteria only. A dash means no separate challenge group. R1a is the post directory. R1b is final. The [workload register](../../03-datasets/r1-workload-reassessment.csv) links every version to its evidence.

| Trial | Parent | Fresh parent | R1a | R1b | Checks before → after | Hypothesis | Remaining limit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| X01 | Pass | Pass | Pass | Pass | — → — | Inconclusive | Real consequential failures, viewer and reviewers missing |
| X02 | Pass | Pass | Pass | Pass | — → — | Inconclusive | No timed diagnoses by independent people |
| X03 | Blocked | Blocked | Blocked | Blocked | — → — | Not evaluated | No calibrated physical returns |
| X04 | Blocked | Blocked | Blocked | Blocked | — → — | Not evaluated | No independent headset diagnosis |
| X05 | Pass | Pass | Pass | Pass | 28/33 → 33/33 | Supported within tested conditions | Single writer, atomic publication assumptions |
| X06 | Pass | Pass | Pass | Pass | 2/13 → 13/13 | Supported within tested conditions | Replay requires retained ledger and ordered intervals |
| X07 | Fail | Fail | Fail | Fail | — → — | Not supported | Serial tiny classifier only |
| X08 | Pass | Pass | Pass | Pass | — → — | Supported within tested conditions | Finite headless adapters only |
| X09 | Fail | Fail | Fail | Fail | — → — | Rejected | One flight and impact model |
| X10 | Pass | Pass | Pass | Pass | 6/10 → 10/10 | Supported within tested conditions | Equal revision split unresolved without newer authority |
| X11 | Pass | Pass | Pass | Pass | 7/35 → 35/35 | Supported within tested conditions | No physical truth |
| X12 | Pass | Pass | Pass | Pass | 5/10 → 10/10 | Supported within tested conditions | No concurrent file writer guarantee |
| X13 | Pass | Pass | Pass | Pass | 1/2 → 2/2 | Supported within tested conditions | Synthetic public IDs only |
| X14 | Pass | Pass | Pass | Pass | 2/2 → 2/2 | Supported within tested conditions | Single-write client contract, no external adoption |

## Benchmark comparison

| Metric · unit suffix | Original | Fresh parent | R1a | Final | Final range |
| --- | --- | --- | --- | --- | --- |
| X05-events_bytes | 96309 | 96309 | 96503 | 96503 | 96503–96503 |
| X05-events_restart_ms | 34.5964 | 35.1175 | 40.4697 | 38.6371 | 37.812416–39.307125 |
| X05-events_restore_ms | 1.12875 | 1.1175 | 3.43196 | 3.35562 | 3.3035–3.50275 |
| X05-json_restart_ms | 38.9564 | 35.2256 | 37.5486 | 36.293 | 36.177709–36.996584 |
| X05-sqlite_restart_ms | 35.0519 | 35.1298 | 37.3591 | 36.8923 | 36.067333–37.272667 |
| X06-scheduled_evaluations_count | 6 | 6 | 6 | 6 | 6–6 |
| X07-local0_median_ms | 0.0024375 | 0.002417 | 0.0025 | 0.002458 | 0.002416–0.0025 |
| X07-split0_median_ms | 0.083625 | 0.081146 | 0.0828125 | 0.084771 | 0.0764165–0.086667 |
| X09-failed_count | 12 | 12 | 12 | 12 | 12–12 |
| X10-repaired_16_bytes | 26279 | 26279 | 26279 | 26279 | 26279–26279 |
| X11-record_bytes | 120 | 120 | 143 | 143 | 143–143 |
| X13-json_recovery_ms | 0.091917 | 0.0795 | 0.111667 | 0.114167 | 0.110959–0.146958 |
| X13-sqlite_recovery_ms | 0.151208 | 0.141125 | 0.1685 | 0.168584 | 0.137875–0.183417 |

Values are medians of five measured processes, with observed extrema. [All 328 comparisons](../../03-datasets/r1-benchmark-comparison.csv) include standard deviations and raw paths. At 1,024 objects the extra integrity checks increased event restore time and storage. The differences include implementation and import overhead. No significance or end-to-end service claim follows. The local classifier remained faster and half the simulation configurations still missed tolerance.

### Equal history retention

For 32 objects and all 33 revisions, every retained state matched the direct oracle. These are medians excluding trial zero from each provider in the [parent](pre/isolated.jsonl) and [final](final/isolated.jsonl) logs.

| Provider | Parent bytes | Final bytes | Final save ms | Final read all ms |
|---|---:|---:|---:|---:|
| Checkpoint and events | 3,457 | 3,556 | 0.477 | 1.579 |
| Versioned JSON | 98,638 | 98,638 | 4.738 | 2.317 |
| SQLite revisions | 143,360 | 143,360 | 10.590 | 3.564 |

The log publishes one batch, JSON replaces individual files and SQLite commits individual rows. Equal history does not imply equal flush, concurrency or failure guarantees. The original hybrid benchmark retains a shorter history and cannot establish an equivalent savings claim.

## Four technology reassessment

### NexNodes

X05 rejects edited event tails and missing revisions. The checked log took 3.356 ms to restore versus 1.118 ms in the fresh parent at 1,024 objects. Both ordinary stores remain viable controls. X10 can require a higher authoritative revision to resolve conflicting peers. X14 retained two client models on both providers, with no independent developer trial. Do not infer multiwriter durability or independent node control.

### NexEngine

X06 now retains simultaneous actions and accepted identifiers across restarts. The order convention passed 24 permutations per execution model, but its behavior for a late unseen action is refusal. A real author must specify whether to replay or compensate. X09 still rejected solver interchangeability. X01 still needs human adjudication.

### NexWorld

X06 restores the tested balance and identifiers under both checkpoint providers. X13 recovered both views after stricter checks. A separate probe exposed a private event ID, so the final projection restricts visible identifiers. X10 still needs successful repair and a sufficiently recent authority. No always-on service or user return behavior was tested.

### NexHousing

X11 improved from 7/35 to 35/35 synthetic checks. Valid-looking stale physical information can still pass. X12 rejected malformed policy metadata and a sequential equal-revision overwrite. X13 no longer exposed the private test identifier. Actual relocalization, concurrent entitlement changes and physical identity remain unverified.

These conclusions use the [paired challenges](../../03-datasets/r1-regression-results.csv), [benchmark comparisons](../../03-datasets/r1-benchmark-comparison.csv) and [boundary observations](final/boundaries.jsonl). No permanent technology or architecture was selected.

## Outstanding physical and human validation

* [X01](../protocols/X01.md) remains inconclusive. Secure permission for consequential importer failures. Pin the exporter, validator, reference viewer and targets. Blind and counterbalance independent reviewers on 12 matched pairs. Record additional confirmed detections, clean alerts and median review time including setup.
* [X02](../protocols/X02.md) remains inconclusive. Use two reviewers, randomized matched exports, the declaration checklist and typed review. Score timed diagnoses against an independent key. Require zero misses, at most one clean alert, no loss in diagnostic accuracy and at least 20% lower median time.
* [X03](../protocols/X03.md) is blocked. Obtain two compatible devices, two approved sites and independently calibrated reference points. Balance three conditions and five returns per combination for 60 paired observations. Record pose errors, incorrect identities, unresolved trials and recovery time.
* [X04](../protocols/X04.md) is blocked. Obtain two approved headset profiles and independent reviewers. Blind ten task pairs, synchronize clocks and compare native diagnostics with paired traces. Require 30% lower median time without added attribution errors or missed blockers.

No participants were contacted and no hardware was purchased.

## Completion and readiness

Submit the local correction for founder review. Keep Phase 02B paused. Phase 06 has not started. The [handoff](../final-reports/phase-06-handoff.md) identifies decisions on conflict authority, visibility, late actions and acceptable physical error. Independent developer uptake, primary commercial evidence and separate founder approval remain outstanding. The [existing opportunity assessment](../final-reports/opportunity-reassessment.md) remains unchanged.
