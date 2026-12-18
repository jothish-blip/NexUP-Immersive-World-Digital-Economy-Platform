# NEXUP-RD-001-R1 · Research correction and revision report

> Historical Phase 01 report. Its file locations, counts, status and authorization boundaries describe that review. The [current status](../00-program/research-status.md) and [consolidation record](../00-program/repository-consolidation.md) supersede earlier file-management instructions.


The original 58 files remain under research/spatial-computing-rd-program. The Phase 00 ZIP remains separate. A SHA-256 manifest in 00-program records the original file contents. R1 maintains compatibility copies of developer-pain-points.csv, opportunity-scoring.csv and the evidence register. These are duplicates of the canonical revised data and do not increase the sample. The legacy study guide is supplementary. The 14-module index governs study order. T01–T04 supplement the original register. Identifiers are stable even if ordinal rank changes.

## Five corrections

**P01 is resolved.** The [maintainer’s account](https://github.com/google-ar/arcore-unity-extensions/issues/256#issuecomment-4782944410) describes a partial service deployment, a fix rolling out on 22 June and expected recovery by 23 June 2026. GitHub closed the issue on 25 June UTC (D01). Multiple comments on the event establish a shared incident. They cannot establish repeated annual site costs. P02 may involve identifiers or package scope. P03 and P04 have partial remedies. P13 is a different event, the retirement of Azure Spatial Anchors (C33).

The [15 reassessed records](../03-datasets/developer-problem-register.csv) include **2 active, 1 recurring, 4 partially resolved, 3 resolved, 3 historical and 2 unverified**. P12 is an open issue, P15 an active migration requirement. Neither is a prevalence estimate. The recurring item is the testing workflow in P07, informed by a 2019–20 survey and later expert remarks (D07). P10 was addressed in Netcode 2.13.3 (D10). P11 closed after identifying a secondary-window V-sync setting (D31).

| Record | Problem | Lifecycle |
| --- | --- | --- |
| P01 | Cloud Anchor timeouts during June 2026 incident | Resolved |
| P02 | Shared group missing after build | Unverified |
| P03 | Opaque load error | Partially resolved |
| P04 | Placed object shifts | Partially resolved |
| P05 | Standalone frame collapse | Unverified |
| P06 | Body tracking differs across OS builds | Partially resolved |
| P07 | Desktop input misses complex XR interaction | Recurring |
| P08 | Package view delay | Historical |
| P09 | Controller axis inverted | Partially resolved |
| P10 | Remote transform jitter | Resolved |
| P11 | V-sync on secondary window limited XR output | Resolved |
| P12 | Runtime startup crash | Active |
| P13 | Hosted anchor retirement | Historical |
| P14 | Synchronized launch load hard to simulate | Historical |
| P15 | Legacy and new reports follow separate migration paths | Active |

**O3 has no direct buyer evidence in the problem register.** P07 concerns testing interaction and P15 the movement of diagnostics between services. Neither reports a request to purchase privacy review. A30 studies identity recognition from motion in a pool of 55,541. D35 studies inference of attributes using survey-linked motion from 1,006 participants. These related studies have different endpoints. Their results do not transfer automatically to a lab that retains only a pass outcome. D24 documents a configuration where audio may be sent before being discarded. This supports reviewing capture and transmission separately. Which organization would pay for that review remains unknown.

IDC’s broader Q2 2026 count grew 35.3% year over year. Its units were 70.3% display-less audio glasses, 14.3% display glasses and 15.4% headsets (A23). The separate +5.1% AR/VR series also includes glasses (A22). It is unsafe to use the first series’ headset fraction as the second series’ denominator. AI is a feature across devices. Enterprise is a buyer context. Neither is a mutually exclusive device class. Neither tracker reports how many teams maintain immersive software.

| Verification status | Records |
| --- | --- |
| Directly verified | 123 |
| Verified through corroborating sources | 2 |
| Historical but valid | 13 |
| Partially verified | 9 |
| Inaccessible | 1 |
| Outdated | 0 |
| Contradicted | 0 |
| Insufficient evidence | 0 |

The immutable baseline has 144 rows. Case-insensitive matching of “undated” or “unconfirmed” in publication_date found 102 (35 undated, 29 date unconfirmed, 25 undated or date unconfirmed, 13 undated or date not established). Searching limitations for “index” found 23. Twenty matched both filters, so 105 matched at least one. These are metadata tests, not judgments of reliability.

R1 adds four references. T01 overlaps the Apple regional specification A01. T02–T04 document transactions, listeners and storage rules. Both CSV copies carry the full audit schema, preserving original claims, dates, IDs and aliases. Dates in verification_date refer to the 13 December 2026 desk review, including failed retrieval attempts. Observation dates are separate from report dates. The new publication field has 104 unknowns. A last update, branch, build or entry date alone no longer fills this field. Other dates can have only year or quarter precision. Unknown values carry no freshness guarantee.

Direct verification means the relevant passage, table, discussion or metadata was inspected. It does not mean every page was read or a claim independently replicated. A forum can directly establish that a user reported a symptom. Its cause remains a separate question. A vendor price is an advertised term. Historical status is reserved for records used solely as prior evidence, including retirements. Current issue resolutions can be directly verified even when the underlying defect is historical. Corroboration here concerns alternative documentation from the same issuer. Independence requires a separate evidentiary origin. A18 and D43 cover one Meta quarter. A30 and D35 share researchers. A22 and A23 share an analyst organization.

## Exceptions and high-impact checks

- D38 redirected to maintenance. It is excluded from conclusions. D08 and D09 depend partly on indexed Unity tracker passages. D26 and D42 rely on indexed or localized materials. D22 and D28 support limited patent or regulatory context only. A24, A25 and C48 do not establish full implementation behavior.
- A01 was checked against T01. D40 was checked against the Meta native route. Both alternative URLs are recorded. B29’s moving PDF now reports 1.1.65, with persistence scopes on PDF page 913. The inherited 1.1.53 citation is retained as provenance only. A historical Unity workaround referencing 1.1.53 is a separate observation.
- P01 is a resolved event. The historical record, current status and commercial interpretation are distinct. P07 and P15 do not supply O3 buyer evidence. The technical studies support risk only.
- A23’s category mix and A22’s separate denominator were checked from public summaries. D23 identifies subscription revenue, D27 describes operational adoption, and neither supplies a NexUP sales forecast.

[Full verification register](../03-datasets/source-verification-register.csv) · [Search procedure](../04-evidence/research-search-log.md)

## Recalculation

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


## Report changes

| Area | Revision |
| --- | --- |
| [R01](../01-research-reports/R01-history-current-state.md) | Separate hardware categories, category composition, sustained use and spending. |
| [R02](../01-research-reports/R02-hardware-ecosystem.md) | Distinguish documented capability from inventory, host, entitlement and tests. |
| [R03](../01-research-reports/R03-operating-systems-architecture.md) | Trace focus, tracking, compositor and OS boundaries. |
| [R04](../01-research-reports/R04-developer-infrastructure.md) | Compare offline and hosted workflows including partial writes and recovery. |
| [R05](../01-research-reports/R05-engines-rendering-simulation.md) | Separate simulation, drawing and integration responsibilities. |
| [R06](../01-research-reports/R06-cloud-edge-distributed-computing.md) | Differentiate network timing, regional capacity and cost assumptions. |
| [R07](../01-research-reports/R07-databases-networking-persistence.md) | Separate object, application, anchor, alignment, synchronization and identity. |
| [R08](../01-research-reports/R08-standards-interoperability.md) | Check release versions, actual runtime support and export limits. |
| [R09](../01-research-reports/R09-developer-pain-points.md) | Classify 15 lifecycles with resolution timelines, residual questions and limits. |
| [R10](../01-research-reports/R10-competitor-ecosystem.md) | Add comparison fields and distinguish integration from partnership. |
| [R11](../01-research-reports/R11-market-business-models.md) | Separate invoice evidence, published prices and normalization scenarios. |
| [R12](../01-research-reports/R12-technological-differentiation.md) | Recalculate all eleven inputs per case and remove unsupported demand mappings. |
| [R13](../01-research-reports/R13-technical-feasibility-resources.md) | Distinguish learning, prototype, operational service and global capability. |
| [R14](../01-research-reports/R14-long-term-industry-evolution.md) | Add counter-indicators and conditional interpretation of future demand. |

The largest remaining uncertainties are the frequency and cost of residual failures, independent buyer budgets, repeat usage and the cost of servicing multiple configurations. Product documentation establishes a published capability within its own scope. It does not verify regional supply, current installed combinations, contract rights, performance or legal compliance. No procurement, interviews, experiments or product work took place. Publication and observation dates remain unknown for many records. Some sources were visible only in extracts. The [audit](../04-evidence/evidence-verification-report.md) records exceptions.

[Library](../README.md) · [Evidence](../03-datasets/source-verification-register.csv)
