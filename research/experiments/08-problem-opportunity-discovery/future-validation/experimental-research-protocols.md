# Original comparison designs · before collection

Require separate approval. Before collection, fix versions, baseline expertise, exclusions, tolerances and an answer key. Rotate task order. Keep setup minutes separate and include them in total effort. Define an attempt from task presentation to verified decision. Cap unresolved desktop tasks at 15 minutes and record as failures. Never exclude timeouts from summaries. For paired time gains use the median of (baseline − comparison) / baseline across positive-duration pairs. Report raw counts by target, abstentions and reviewer disagreements. Test that A/A repeats are stable before interpreting differences. Invalid reference or missing permission blocks the experiment. Failure triggers review. Rejection ends the stated direction unless new evidence changes the premise.

## X1 · O6 O1

**Problems** — P081 P101 P111 P151

**Question** — Can checks against authored values catch silent loss earlier than routine target review?

**Hypothesis** — Target assertions increase correct detection of missing properties and animation with bounded review cost.

**Baseline** — Khronos Validator, reference viewer and timed manual player inspection

**Comparison** — Same baseline plus expected property and UV samples. Separately report whether CI success predicted correct playback.

**Setup** — 12 synthetic asset pairs, one clean and one altered per pair. Balance extras, UV channels and animation. Blind reviewers to which has changed. Import each into two pinned targets, sample at 0, 0.5 and 1 second.

**Tools** — Blender, Khronos Validator, three.js and Godot

**Hardware** — Existing desktop

**Software** — Pinned stable builds and local browser

**Infrastructure** — Local files only

**Estimated cost** — USD 0 incremental if available, allow 3–5 person-days

**Privacy** — Original synthetic assets only. Record versions and checksums.

**Variables** — Vary exporter, track type and target. Fix camera and time base.

**Metrics** — Loss recall, clean false alerts, review minutes including expectation setup amortized over ten runs, CI pass despite loss

**Success** — At least two additional distinct confirmed detections across both targets combined, at most one false alert in 24 clean target runs and no increase in median review time

**Failure** — Any threshold missed or drift exceeds agreed tolerance on clean controls

**Reject** — Drop separate tool if ordinary checks catch every consequential loss or value disappears after importer fix

**Reproducibility** — Keep asset seeds, property paths, normalized sample times, build manifests and raw comparisons. Repeat three times.

**Limitations** — Injected cases measure detection only. Synthetic failures cannot prove current importer defects or headset fidelity.

## X2 · O3

**Problems** — P181

**Question** — Can a release export be reviewed faster while preserving diagnostic utility?

**Hypothesis** — A versioned field inventory reduces reviewer effort without missing prohibited fields.

**Baseline** — Manual checklist against the same approved declaration

**Comparison** — Add a local comparison of names, type and documented retention class

**Setup** — 20 fictional releases in matched pairs, ten include one prohibited field each. Two reviewers switch methods on disjoint batches. Ask each to identify the failing release step.

**Tools** — CSV viewer and local schema comparison

**Hardware** — Ordinary desktop

**Software** — Offline text tools

**Infrastructure** — No services

**Estimated cost** — USD 0 incremental with existing tools, allow 2–3 person-days

**Privacy** — Fictional data only, no identifiers or captured motion.

**Variables** — Change nested fields, aliases and approved variations. Fix policy and diagnostic tasks.

**Metrics** — Missed prohibited fields, false alarms on ten clean exports, correct task diagnoses and elapsed minutes

**Success** — Zero misses, at most one clean false alarm, no decline in correct diagnoses and at least 20% lower median time

**Failure** — Any miss or loss of diagnostic accuracy, or insufficient speedup

**Reject** — Reject broad assurance if hidden flows are required. Drop narrow check if a manual checklist ties twice.

**Reproducibility** — Store synthetic schemas, labels, blinded order and timer definition.

**Limitations** — Cannot assess undisclosed network transfers, actual deletion or compliance.

## X3 · O2

**Problems** — P02 P03 P04 P041 P051

**Question** — Can an independent reference prevent silent wrong placement without excessive rescans?

**Hypothesis** — Comparing resolved pose with a separately surveyed point reduces mistaken acceptance.

**Baseline** — Supported native guidance plus operator visual confirmation

**Comparison** — Add object lineage, scope, revision and an independent reference check

**Setup** — Two permitted mock sites, two compatible devices, three conditions and five returns per combination. Pair native and assisted decisions on the same 60 observations. Include correct, deliberately relabeled and unavailable references in balanced order.

**Tools** — Native AR SDK, marker board, calibrated measuring tools

**Hardware** — Two physical AR devices, measured sites

**Software** — Pinned provider build and local ledger

**Infrastructure** — Approved test tenant if hosted. Quota and consent required.

**Estimated cost** — Cash unknown pending device, site and service quotes. Allow 5–8 person-days excluding procurement.

**Privacy** — Empty staged rooms, permission before any upload, short-lived test identifiers and verified cleanup.

**Variables** — Vary light, restart and reference mismatch. Fix object geometry and site coordinate frame.

**Metrics** — Silent acceptance beyond 5 cm or 5 degrees, wrong identity, valid returns rejected, time to recovery and unresolved trials

**Success** — Zero silent wrong accepts, improve on baseline by at least two catches, reject at most 10% of valid returns and add at most 30 seconds median

**Failure** — Any silent wrong placement, excessive rejects or time, or no demonstrated improvement

**Reject** — Stop if physical truth cannot be obtained independently or native procedure matches outcomes

**Reproducibility** — Archive reference calibration error, randomized order, condition counts, SDK versions and per-site results without imagery.

**Limitations** — Illustrative tolerances need site approval. Two sites do not establish broad reliability.

## X4 · O1

**Problems** — P06 P09 P12 P011 P091 P141 P151

**Question** — Do paired action traces reduce diagnosis time beyond native assertions?

**Hypothesis** — A comparison across two device profiles improves first correct attribution.

**Baseline** — Engine logs, runtime events and existing app assertions with simulator replay where supported

**Comparison** — Add paired configuration manifest and expected focus and action records

**Setup** — Ten blinded task pairs spanning focus, mapping, timing and healthy controls. Two reviewers counterbalance methods across two physical profiles. Include expected failures built into a permitted sample only.

**Tools** — Engine debugger, runtime logs and timer

**Hardware** — Two XR devices and compatible host

**Software** — Pinned engine, runtime and sample versions

**Infrastructure** — Local lab. Optional commercial baseline requires separate quote.

**Estimated cost** — Existing equipment could permit USD 0 incremental cash. Otherwise unknown. Allow 4–6 person-days.

**Privacy** — Synthetic actions, approved users, no personal traces retained.

**Variables** — Vary action range, focus and build one at a time. Match task and reviewer experience.

**Metrics** — Time to correct boundary, incorrect attributions, abstentions, missed blocking failures and setup time

**Success** — At least 30% lower median paired time, no missed blockers and no extra incorrect causes

**Failure** — Any missed blocker, rising errors or smaller gain

**Reject** — Reject if native assertions match results or the needed events are unavailable on either profile

**Reproducibility** — Save task key, configuration hashes, event clock offsets and adjudication rules. Rerun with fresh labels.

**Limitations** — No inference about proprietary runtime internals. Lab tasks may favor familiar failure classes.


[Recorded outcomes](../../10-experimental-research/experiment-status.md) · [Sources](../../03-datasets/source-verification-register.csv)
