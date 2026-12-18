# Founder review brief · Phase 01

> **004-R1 · 14 December 2026** — Historical review context follows. Phase 03 was delivered and reviewed. The current decision concerns Phase 04 reconciliation only. [Current interpretation](../09-commercial-validation/strategic-reconciliation/founder-decision-brief.md).

> Historical Phase 01 report. Its file locations, counts, status and authorization boundaries describe that review. The [current status](../00-program/research-status.md) and [consolidation record](../00-program/repository-consolidation.md) supersede earlier file-management instructions.


**Review decision** — Assess the corrected evidence and the readiness of the learning materials. No product choice is requested. The strongest change is that the original incident count cannot be interpreted as a count of unsolved commercial problems.

## What changed

The [15 reassessed records](../03-datasets/developer-problem-register.csv) include **2 active, 1 recurring, 4 partially resolved, 3 resolved, 3 historical and 2 unverified**. P12 is an open issue, P15 an active migration requirement. Neither is a prevalence estimate. The recurring item is the testing workflow in P07, informed by a 2019–20 survey and later expert remarks (D07). P10 was addressed in Netcode 2.13.3 (D10). P11 closed after identifying a secondary-window V-sync setting (D31).

**P01 is resolved.** The [maintainer’s account](https://github.com/google-ar/arcore-unity-extensions/issues/256#issuecomment-4782944410) describes a partial service deployment, a fix rolling out on 22 June and expected recovery by 23 June 2026. GitHub closed the issue on 25 June UTC (D01). Multiple comments on the event establish a shared incident. They cannot establish repeated annual site costs. P02 may involve identifiers or package scope. P03 and P04 have partial remedies. P13 is a different event, the retirement of Azure Spatial Anchors (C33).

**O3 has no direct buyer evidence in the problem register.** P07 concerns testing interaction and P15 the movement of diagnostics between services. Neither reports a request to purchase privacy review. A30 studies identity recognition from motion in a pool of 55,541. D35 studies inference of attributes using survey-linked motion from 1,006 participants. These related studies have different endpoints. Their results do not transfer automatically to a lab that retains only a pass outcome. D24 documents a configuration where audio may be sent before being discarded. This supports reviewing capture and transmission separately. Which organization would pay for that review remains unknown.

IDC’s broader Q2 2026 count grew 35.3% year over year. Its units were 70.3% display-less audio glasses, 14.3% display glasses and 15.4% headsets (A23). The separate +5.1% AR/VR series also includes glasses (A22). It is unsafe to use the first series’ headset fraction as the second series’ denominator. AI is a feature across devices. Enterprise is a buyer context. Neither is a mutually exclusive device class. Neither tracker reports how many teams maintain immersive software.

## What the scores can support

|ID and hypothesis|Old rank → R1|Old → R1 /100|Demand emphasis|Small team emphasis|Evidence confidence|
|---|---|---|---:|---:|---|
|O1 Release regression triage|2 → 1|72 → 63|63|67|Medium problem, low demand|
|O2 Anchor recovery audit|1 → 2|74 → 60|56|59|Medium problem, low demand|
|O3 Privacy review of XR traces|3 → 3|64 → 59|51|62|High risk evidence, insufficient buyer evidence|
|O4 Managed shared state|4 → 4|58 → 53|53|48|High supply, low unmet demand|
|O5 GPU edge fleet|5 → 5|46 → 38|34|32|Low solution fit|


The lead is only three points. One demand step can produce a tie. O3 moves ahead of O2 under founder emphasis and falls behind O4 under demand emphasis. Technical hazard, suitable team size and actual purchasing are independent questions.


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


## Questions for acceptance

1. Can the origin, version, date and limitation of each important claim be traced?
2. Are the remaining partial records acceptable as qualified context, or should specific claims be held back?
3. Does the library distinguish engineering work from paid unmet demand and reserve all later phases for separate approval?

[Revised synthesis](consolidated-research-report.md) · [Module index](../07-founder-study/README.md) · [Audit](../04-evidence/evidence-verification-report.md)

[Library](../README.md) · [Evidence](../03-datasets/source-verification-register.csv)
