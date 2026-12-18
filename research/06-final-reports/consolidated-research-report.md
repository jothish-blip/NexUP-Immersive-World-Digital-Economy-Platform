# The cost of keeping a spatial experience working

> **004-R1 · 14 December 2026** — Historical review context follows. Phase 03 was delivered and reviewed. The current decision concerns Phase 04 reconciliation only. [Current interpretation](../09-commercial-validation/strategic-reconciliation/founder-decision-brief.md).

> Historical Phase 01 report. Its file locations, counts, status and authorization boundaries describe that review. The [current status](../00-program/research-status.md) and [consolidation record](../00-program/repository-consolidation.md) supersede earlier file-management instructions.


**NEXUP-RD-001-R1 · Consolidated research report · 13 December 2026**

**Review decision** — Assess the corrected evidence and the readiness of the learning materials. No product choice is requested. The strongest change is that the original incident count cannot be interpreted as a count of unsolved commercial problems.

The infrastructure hypothesis turns on a distinction between a demonstration and a repeatable operation. Imagine that an instructor saves an annotation on a training model. A month later a second headset opens the right lesson but displays the annotation on the wrong part. The application, network and database may all report success. Which supplier is responsible for knowing that the lesson remains usable? This illustrative case connects the industry evidence to the economics of a possible NexUP service.

## Part I · Industry

### The market depends on which task is counted

Interactive drawing brought spatial manipulation to a screen. Head tracking made the viewpoint part of the system. Mobile AR and shared environments added the need to register an object to a changing world (A13 A14 A21 A28). This history explains why advances in displays alone have never settled the infrastructure question. A virtual training room can operate in an authored coordinate system. A label on a real machine must survive local change. A glasses-based audio assistant may require neither.

Apple, Samsung, Meta and XREAL illustrate different combinations of processing, display and input (A01 A04 A05 A06). Enterprise use is documented in Apple’s account of KLM (A17). Google Glass Enterprise and first-generation HoloLens show how support can end even when a deployed workflow has value (A15 A16). Lifecycle risk is relevant to procurement even where consumer adoption is irrelevant.

|Indicator|Observation|Decision implication|
|---|---|---|
|IDC Q2 2026 A22 A23|+5.1% AR/VR shipments and +35.3% broader XR year over year|Segment devices by workload before extrapolating|
|Counterpoint Q3 2026 A19|VR down 5%, AR up 72% year over year|Growth can diverge across form factors|
|Meta Q3 A18 D43|Reality Labs revenue $443m, operating loss $4.129bn|Large suppliers can sustain spending that a startup cannot match|
|Unity FY2025 D23|Subscriptions and support have contractual terms|Budgets exist for tools, with uncertain transfer to a new category|

IDC’s broader Q2 2026 count grew 35.3% year over year. Its units were 70.3% display-less audio glasses, 14.3% display glasses and 15.4% headsets (A23). The separate +5.1% AR/VR series also includes glasses (A22). It is unsafe to use the first series’ headset fraction as the second series’ denominator. AI is a feature across devices. Enterprise is a buyer context. Neither is a mutually exclusive device class. Neither tracker reports how many teams maintain immersive software.

The trackers use different definitions and time intervals. Company results mix product lines. None provide the number of independent teams that maintain the same application on two devices. That is a more useful denominator for this assignment.

### What would change the outlook

A slow market favors specific installations and services. Moderate growth could increase multi-device maintenance work. Rapid adoption might also accelerate bundling by OS suppliers. Treat the three paths in R14 as conditional. Monitor repeat releases, cross-device incidents, rights to export and renewal rates before treating installed base as infrastructure demand. Optical research (A24 A25), telepresence (A20) and robotics simulation (A27) are legitimate long-run signals with distinct deployment economics.

## Part II · Technology

### Follow the annotation

1. **Observe.** Cameras and inertial sensors feed tracking. Depth can help distinguish a visible surface from a hidden one. The application receives a platform-mediated estimate, which may change (A12 A28). Sensor access differs by entitlement (A02 A03).
2. **Interact.** A session grants views, actions and timing. The operating system can mediate gaze and change focus. The engine maps selection to an application intent and updates the scene graph. A compositor presents the result (B17 B32 C01). Provide alternatives to gesture-only control (D29).
3. **Position.** Store the relationship of the annotation to a reference, including units, axis conventions and provenance. A returning client must obtain its own transform to that reference. Agreement on three coordinates is meaningless without a shared origin and orientation (C27 B29).
4. **Share.** Transmit intent with identity and revision. An authority checks membership and conflicting edits. Recent motion can supersede old samples. A durable edit requires an acknowledgment or recoverable pending state (C28 C30 C37). A transport cannot choose the organizational rule for who may overwrite the instructor.
5. **Recover.** Scope database queries to the tenant and compatible coordinate frame. Rebuild the authorized revision, check revocation, resolve the physical location and distinguish uncertainty from success (C24 C25 C37 D11). If the model moved, ask for independent confirmation before rebinding.
6. **Maintain.** Reproduce with the build, platform version, provider, permission state and relevant conditions. Test the old and new configuration separately. ARKit recording can help, while ARCore warns about variation across playback (D41 D45). Include a real device and an accessible alternative in acceptance testing.

[Full stack](../02-architecture/spatial-computing-stack.md) · [Hardware dependencies](../02-architecture/hardware-software-dependencies.md) · [Workflow](../02-architecture/developer-workflows.md) · [Service boundaries](../02-architecture/infrastructure-architecture.md) · [Transfer checks](../02-architecture/interoperability-map.md)

### What belongs on the network

The compelling reason for remote computation is an outcome that cannot be delivered locally at the required quality or coordination level. A session service may arbitrate one durable edit while the headset renders hundreds of views. Streaming those views adds encoding, transport and decoding. In R06’s synthetic 10,000 delivered user-hour comparison, shared state costs $472 for compute and transfer while per-viewer rendering costs $48,000. Different workloads explain the difference. This is a stress test of assumptions, not equivalent quality or a vendor quote.

CloudXR network guidance (C08) describes a specific operating envelope. Test tail latency, jitter, device heat, session startup, occupancy and failure recovery. A nearby data center helps only the path it shortens. Cache large static models, preserve a low-bandwidth task path, reduce idle GPU hours and measure energy per successful task. If local use works, an outage should not erase accepted work.

### Interoperability and supply

OpenXR session APIs, WebXR browser access, glTF delivery and OpenUSD scene composition address different contracts (B17 B20 B22 C06). Unity AR Foundation requires a provider (D42). An SDK release such as 1.1.65 (B25) cannot establish installed extension coverage. Test the actual runtime, controls, licenses and supported export fields. Existing tools include engines, multiplayer rooms, managed databases and industrial simulation (C01 C03 D13 B12 C45). A replacement platform would increase the number of dependencies until it could retire existing ones.

## Part III · Problems

The [15 reassessed records](../03-datasets/developer-problem-register.csv) include **2 active, 1 recurring, 4 partially resolved, 3 resolved, 3 historical and 2 unverified**. P12 is an open issue, P15 an active migration requirement. Neither is a prevalence estimate. The recurring item is the testing workflow in P07, informed by a 2019–20 survey and later expert remarks (D07). P10 was addressed in Netcode 2.13.3 (D10). P11 closed after identifying a secondary-window V-sync setting (D31).

**P01 is resolved.** The [maintainer’s account](https://github.com/google-ar/arcore-unity-extensions/issues/256#issuecomment-4782944410) describes a partial service deployment, a fix rolling out on 22 June and expected recovery by 23 June 2026. GitHub closed the issue on 25 June UTC (D01). Multiple comments on the event establish a shared incident. They cannot establish repeated annual site costs. P02 may involve identifiers or package scope. P03 and P04 have partial remedies. P13 is a different event, the retirement of Azure Spatial Anchors (C33).

**O3 has no direct buyer evidence in the problem register.** P07 concerns testing interaction and P15 the movement of diagnostics between services. Neither reports a request to purchase privacy review. A30 studies identity recognition from motion in a pool of 55,541. D35 studies inference of attributes using survey-linked motion from 1,006 participants. These related studies have different endpoints. Their results do not transfer automatically to a lab that retains only a pass outcome. D24 documents a configuration where audio may be sent before being discarded. This supports reviewing capture and transmission separately. Which organization would pay for that review remains unknown.

### The privacy cost of proving a failure

Motion can identify participants or reveal attributes (A30 D35). Room mapping can capture bystanders and proprietary layouts. D24 shows why an option to discard data at the server must be distinguished from preventing transmission. For EU analysis examine purpose, minimization and retention under GDPR Article 5 and special-category conditions where biometric data are processed to uniquely identify a person under Article 9 (D28). Do not classify every pose identically. Jurisdiction, purpose and proposed collection require qualified review.

Prefer local phase results, expiring pseudonymous IDs and reviewed exports. Authenticate the user, scope tokens to tenant and task, reauthorize every object action, encrypt transport and storage and separate key administration from support access. Record privileged operations without raw room imagery. Reject stale claims after revocation, limit bulk export and abuse, verify package provenance and rehearse deletion from replicas and recovery copies. Evaluate a non-headset interface, keyboard access, remapped input and local-language support before assuming global accessibility.

## Part IV · Opportunity reassessment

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


The original five hypotheses overweight observable support tickets and cloud delivery. They omit much of authoring, access control, simulation, migration and operations. The [22-category discovery backlog](../03-datasets/opportunity-discovery-backlog.csv) records questions, technologies, overlap and possible future methods. These categories have no commercial rank. No discovery activity is authorized here.

## Part V · NexUP

|Concept|Retain for investigation|Delay|Evidence needed|
|---|---|---|---|
|NexNodes|Recoverable evidence and export|Regional execution network|Multiple sites need the same operational history|
|NexEngine|Thin test adapters|New renderer or runtime|A repeated decision improves beyond native tools|
|NexWorld|One controlled shared exercise|Public network and marketplace|External operators repeat and pay for sessions|
|NexHousing|Role, boundary and continuity rules|Standalone personal-space platform|Measured advantage over project folders and saved scenes|

There is no reason yet to fund four organizations. First-party use can conceal integration costs that an external developer would experience. Require a second organization to interpret the evidence independently and a repeat deployment without founder intervention. If these tests fail, the opportunity may be consulting or education. Read the [vision assessment](../05-nexup-assessment/nexup-vision-assessment.md) before interpreting any option as an architecture commitment.

## Part VI · Execution considerations

A founder can start by reviewing authorized records without provisioning infrastructure. The first engineering capabilities would be XR profiling and distributed data reliability, with external privacy and licensing review. A field investigation additionally needs access to a known physical reference. Control support growth by declaring explicit unsupported targets. Do not assume that a local artifact requires hosted storage.

**ASSUMPTIONS · USD, incremental program envelopes.** Person-month rates are planning inputs including benefits or founder opportunity cost. They are unrelated to a particular labor market. Hardware includes accessories and replacement allowance. Services include hosting, software and external review. Apply contingency to the subtotal.

|Phase|Elapsed time and staffing|Labor|Equipment|Services and travel|Reserve|Total|
|---|---|---:|---:|---:|---:|---:|
|Solo evidence screen|1 month × 1 × $3k|3,000|0 borrowed|500|10%|3,850|
|Small comparison|3 months × 3 × $6k|54,000|5,000|6,000|20%|78,000|
|Funded multi-site trial|6 months × 7 × $10k|420,000|25,000|65,000|25%|637,500|
|Operations illustration|12 months × 20 × $12k|2,880,000|120,000|600,000|25%|4,500,000|

These are alternatives, excluding taxes, custom hardware R&D and owned global capacity. The solo envelope includes $3,000 imputed labor. Direct cash before reserve could be $500. A one-month delay at small-team staffing adds $18,000 labor before reserve. Doubling hardware there adds $6,000 after reserve. Without borrowed targets, defer physical testing or reprice. Contract quotes and local payroll must replace all inputs.

### Economic constraint

**ASSUMPTION · USD/month per team.** At a $300 subscription, include $20 base service allocation, $0.05 per test run and $50 per support hour. Contribution = price less those costs. This excludes development, acquisition, tax, overhead and incident reserves.

|Usage|Runs|Support h|Cost|Contribution|Margin|
|---|---:|---:|---:|---:|---:|
|Light|100|0.5|50|250|83%|
|Typical hypothesis|400|2|140|160|53%|
|Support intensive|1,000|6|370|−70|−23%|

At 400 runs support must stay below 5.2 hours to retain positive contribution. At $160 contribution a $2,400 acquisition cost takes 15 months to recover before churn. A $20,000 monthly fixed base requires 125 such teams just to cover it. A buyer saving $200/month in R09 would rationally decline this price. Require observed avoided labor or downtime exceeding price plus change cost.

|Capability boundary|Minimum evidence or skill|Resource consequence and uncertainty|
|---|---|---|
|Solo learning exercise|Explain a trace and compare documentation using synthetic examples|Existing computer. Cannot certify device behavior.|
|Research prototype|XR integration, reference geometry and reliability analysis|Access to two representative targets and a known reference. Godot C03, Nakama D33 and PostGIS D36 are alternatives to custom foundations.|
|Production service|Security operations, lifecycle support, recovery and accessibility|Budget for backup, deletion, support rotation, signing, dependencies and incident response. A funded pilot alone demonstrates none of these.|
|Global platform|Regional operations, compliance, capacity management and partner support|Contractual demand and redundancy per region are unknown. The 20-person cost scenario cannot establish global service readiness.|

Every budget is hypothetical. The staffing envelope changes with scope. A customer-hosted review may avoid central storage while increasing version support. Central hosting reverses that trade and introduces retention duties. No hiring or infrastructure decision follows.

## Part VII · Conclusion

The narrowest defensible conclusion is that cross-device behavior, continuity and privacy are separate engineering responsibilities. Their presence in an application does not establish demand for another supplier. The pump lab might recover by changing a setting, correcting an anchor, waiting for an upstream fix or verifying a new physical reference. Each remedy has different cost, risk and ownership. A study that counts only failures will miss how often the existing remedy is adequate.

Across 148 source records, 123 were directly checked for the scoped claim, two corroborated, 13 historical but valid, nine partially verified and one inaccessible. No record was classified as outdated, contradicted or insufficient after narrowing claims. This is a classification of the retained evidence. It does not count challenged interpretations or obsolete version labels as newly contradicted sources.

The largest remaining uncertainties are the frequency and cost of residual failures, independent buyer budgets, repeat usage and the cost of servicing multiple configurations. Product documentation establishes a published capability within its own scope. It does not verify regional supply, current installed combinations, contract rights, performance or legal compliance. No procurement, interviews, experiments or product work took place. Publication and observation dates remain unknown for many records. Some sources were visible only in extracts. The [audit](../04-evidence/evidence-verification-report.md) records exceptions.

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Revision report](research-revision-report.md) · [Founder review brief](founder-decision-brief.md) · [Source audit](../04-evidence/evidence-verification-report.md)

[Library](../README.md) · [Evidence](../03-datasets/source-verification-register.csv)
