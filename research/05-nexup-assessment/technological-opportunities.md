# Reassessment · five inherited hypotheses

|ID and hypothesis|Old rank → R1|Old → R1 /100|Demand emphasis|Small team emphasis|Evidence confidence|
|---|---|---|---:|---:|---|
|O1 Release regression triage|2 → 1|72 → 63|63|67|Medium problem, low demand|
|O2 Anchor recovery audit|1 → 2|74 → 60|56|59|Medium problem, low demand|
|O3 Privacy review of XR traces|3 → 3|64 → 59|51|62|High risk evidence, insufficient buyer evidence|
|O4 Managed shared state|4 → 4|58 → 53|53|48|High supply, low unmet demand|
|O5 GPU edge fleet|5 → 5|46 → 38|34|32|Low solution fit|

Unchanged weights in order — severity 15, demand 15, incumbent gap 10, differentiation 10, commercial potential 10, feasibility 10, small team suitability 10, scale 5, portability 5, defense 5, vision fit 5. Multiply 1–5 ratings by weights, sum and divide by five. Demand sensitivity uses 15/30/10/5/10/10/5/5/5/5/0. Small team sensitivity uses 10/10/10/5/10/15/25/5/5/5/0. Both sum to 100. Demand measures evidence for this job. One means no direct purchase signal, two isolated adjacent needs, three repeated effort or adoption of substitutes, four observed payment for comparable work and five repeated purchases of the specific service. The evidence threshold is now applied more conservatively. Unchanged ratings retain the original judgments, including speculative defensibility and strategic fit. The [audit table](../03-datasets/opportunity-scoring-revised.csv) preserves every input. Confidence is qualitative and independent of rank. Scores measure judgment, never the probability of success.

O1 and O2 identifiers follow the baseline CSV even when rank changes. One rating step on severity or demand changes the result by three points. Adding field staffing requirements or stronger proof of purchase can change the order. No score selects a product.

### O1 · Release regression triage

**Evidence** — P06 P07 P09 P12. D06 D07 D09 D32 D39 D40 D41 D45. Demand 4→3. Independent reports and repeated testing effort survive, but P11 was configuration-specific and P06 has improvement reports. No paid triage engagement. Gap 3→2 and differentiation 3→2. GameDriver automates XR tests, system tracing and recording already exist. Small team 5→4. A comparison is feasible but representative device coverage requires access.

**Feasibility and competition** — Local export and test lab, medium complexity. Alternatives include Engine logs, Varjo tools, BitBar with GameDriver. Vendor bundles equivalent checks. Proposed differentiation remains untested. Separate changes that predict a failure from benign version churn.

**Open question** — Would a release owner pay for diagnosis beyond native tools, and how often?

### O2 · Anchor recovery audit

**Evidence** — P02 P03 P04. D02 D03 D04 B07 B29 D22. Severity 5→4. Failed lookup can block a session, but no documented loss of a site or harmful misplacement. Demand 3→2. P01 is resolved, P13 a retirement, P02 uncertain and other reports have partial remedies. Gap 4→3 and differentiation 4→3. Provider features and configuration checks address parts of recovery. Commercial 4→2. No verified repeat visit cost, paid demand or transferable solution.

**Feasibility and competition** — Two sites, physical references and durable store, high complexity. Alternatives include Cloud Anchors, native groups and manual placement. Vendor closes access or failure is rare. Proposed differentiation remains untested. Prove no silent misplacement while preserving edit provenance.

**Open question** — How many attempted returns require a paid revisit after supported recovery steps?

### O3 · Privacy review of XR traces

**Evidence** — None directly. A30 D35 D24 B32 D28. Demand 2→1. Neither P07 testing nor P15 migration establishes privacy procurement. Motion studies establish a risk. Commercial 3→2. No buyer evidence for a separate review service above existing policies and controls.

**Feasibility and competition** — Synthetic traces and schema scanner, medium complexity. Alternatives include Vendor toggles and manual data inventory. Procurement accepts vendor controls. Proposed differentiation remains untested. Demonstrate forbidden fields absent in authorized test exports without losing diagnostic utility.

**Open question** — Do purchases depend on trace disclosure, and what assurance is already accepted?

### O4 · Managed shared state

**Evidence** — P10 historical, P14 historical. D10 D27 D33 B08 D14 B10. Demand 4→3. Existing production adoption is real but P10 was fixed and P14 describes a historical studio workflow. Commercial 3→2. A managed replacement must beat existing room and authoritative services after support costs.

**Feasibility and competition** — Regional state workers, on-call, high complexity. Alternatives include Photon, Normcore, Nakama and UGS. Existing middleware sufficient. Proposed differentiation remains untested. Demonstrate better reconnect semantics under concurrent edits.

**Open question** — Which unresolved ownership rules repeat across studios after native features are used?

### O5 · GPU edge fleet

**Evidence** — P05 unverified, P11 resolved. D05 D31 C08 C13 C19 C41. Severity 4→3. Performance issues can be serious but neither case isolates a shortage of remote capacity. Demand 2→1. P11 concerns configuration and P05 does not request remote rendering. Commercial 3→2. Occupancy and paid minimums remain unknown.

**Feasibility and competition** — GPU reservations, carriers and regional support, very high complexity. Alternatives include CloudXR plus rented GPUs or local workstations. Poor occupancy and link variance. Proposed differentiation remains untested. Sustain latency and utilization together.

**Open question** — What sustained utilization and tail latency would actual contracted sessions permit?

[Library](../README.md) · [Evidence](../03-datasets/source-verification-register.csv)
