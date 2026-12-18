# R12 — NexUP's Potential Technological Differentiation

**Research date** · 13 December 2026

## 3. Research objectives

Identify a repeatable capability that could survive changes in engines, hardware and suppliers.

## 4. Executive summary

Under the inherited weights O1 scores 63 and O2 scores 60. One demand rating can erase that difference. None has verified NexUP purchase demand.

## 5. Scope and methodology

Unchanged weights in order — severity 15, demand 15, incumbent gap 10, differentiation 10, commercial potential 10, feasibility 10, small team suitability 10, scale 5, portability 5, defense 5, vision fit 5. Multiply 1–5 ratings by weights, sum and divide by five. Demand sensitivity uses 15/30/10/5/10/10/5/5/5/5/0. Small team sensitivity uses 10/10/10/5/10/15/25/5/5/5/0. Both sum to 100. Demand measures evidence for this job. One means no direct purchase signal, two isolated adjacent needs, three repeated effort or adoption of substitutes, four observed payment for comparable work and five repeated purchases of the specific service. The evidence threshold is now applied more conservatively. Unchanged ratings retain the original judgments, including speculative defensibility and strategic fit. The [audit table](../03-datasets/opportunity-scoring-revised.csv) preserves every input. Confidence is qualitative and independent of rank. Scores measure judgment, never the probability of success.

O1 and O2 identifiers follow the baseline CSV even when rank changes. One rating step on severity or demand changes the result by three points. Adding field staffing requirements or stronger proof of purchase can change the order. No score selects a product.

## 6. Foundational concepts

An infrastructure primitive is a small function other programs can depend on. Here the candidates include recording evidence of a release change and distinguishing an unresolved physical reference from lost application data. A dashboard alone would be easy to replace.

## 7. Current technology landscape

R01–02 show heterogeneous devices and adoption (A05 A06 A22 A23). R03–04 establish platform constraints and services (B05 B12). R05–07 separate latency-sensitive drawing from retained state (C08 C27 C37). R08 bounds portability (B26 B29). R09–11 show reported faults and strong substitutes (D01 D09 D13 D21).

## 8. Detailed technical analysis

**Option A, local review.** Compare two app-supplied manifests keyed by build, runtime, permissions and environment class. Compute a phase difference and confidence, allow abstention and export only a human-reviewed summary. This requires no live call in the rendering loop. Risk — everything useful may already be in a build log.

**Option B, continuity audit.** Maintain a customer-controlled mapping between a logical object, site revision, reference provider, last verified transform and authorization epoch. Never infer that a reused identifier proves physical position. Require a new physical check after a reference change. Use explicit outcomes such as unavailable, forbidden, unverified and confirmed. Concurrent confirmations need a version precondition. Revocation takes priority over old cached grants. If audit evidence cannot be stored, surface the gap.

**Option C, managed service.** Retain approved results for comparison across sites. Require a measured reason for central retention, bounded queues and deletion propagation. If clients need offline or private review, processing can remain entirely local.

## 9. Existing technologies and solutions

D45 warns that identical playback input can produce different observations. Generic recording, replay and automation already have direct examples (D39 D40 D41). AR Foundation exposes a common interface backed by providers (D42). Khronos spatial extensions and ARCore sharing already address parts of the workflow (B26 B29 D11). Microsoft’s sparse SLAM disclosure CN114201050B describes linked anchor data (D22). US20220398844A1 describes shared AR recording and playback (D25). Adjacent art also includes session analytics D24, automation D26 and event sourcing C37. This targeted screen covers neither claim construction nor family history, enforceability or freedom to operate. Obtain jurisdiction-specific review before design commitments.

## 10. Architecture and technology diagrams

```mermaid
flowchart LR
A[Customer approved event] --> B[Local comparison]
B --> C{Physical reference involved}
C -->|Yes| D[Independent site verification]
C -->|No| E[Review result]
D --> E
E -.Optional consent.-> F[Shared audit history]
```

## 11. Industry and developer evidence

**P01 is resolved.** The [maintainer’s account](https://github.com/google-ar/arcore-unity-extensions/issues/256#issuecomment-4782944410) describes a partial service deployment, a fix rolling out on 22 June and expected recovery by 23 June 2026. GitHub closed the issue on 25 June UTC (D01). Multiple comments on the event establish a shared incident. They cannot establish repeated annual site costs. P02 may involve identifiers or package scope. P03 and P04 have partial remedies. P13 is a different event, the retirement of Azure Spatial Anchors (C33).

**O3 has no direct buyer evidence in the problem register.** P07 concerns testing interaction and P15 the movement of diagnostics between services. Neither reports a request to purchase privacy review. A30 studies identity recognition from motion in a pool of 55,541. D35 studies inference of attributes using survey-linked motion from 1,006 participants. These related studies have different endpoints. Their results do not transfer automatically to a lab that retains only a pass outcome. D24 documents a configuration where audio may be sent before being discarded. This supports reviewing capture and transmission separately. Which organization would pay for that review remains unknown.

## 12. Comparative analysis

|ID and hypothesis|Old rank → R1|Old → R1 /100|Demand emphasis|Small team emphasis|Evidence confidence|
|---|---|---|---:|---:|---|
|O1 Release regression triage|2 → 1|72 → 63|63|67|Medium problem, low demand|
|O2 Anchor recovery audit|1 → 2|74 → 60|56|59|Medium problem, low demand|
|O3 Privacy review of XR traces|3 → 3|64 → 59|51|62|High risk evidence, insufficient buyer evidence|
|O4 Managed shared state|4 → 4|58 → 53|53|48|High supply, low unmet demand|
|O5 GPU edge fleet|5 → 5|46 → 38|34|32|Low solution fit|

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

## 13. Existing limitations

No raw sensor entitlement assumed. Combining opaque error codes cannot produce a reliable cause in every case. Cross-engine means comparable outcomes with explicit unknowns.

## 14. Unresolved technical problems

Can a consistent test predict a failure outside the original site? Can fixture coverage improve without retaining identifiable room or movement data?

## 15. Commercial implications

Repeated release decisions could support subscription revenue. Physical recovery may remain consulting unless checklists reproduce across sites. See R11 for support sensitivity.

## 16. Relevance to NexUP

NexEngine could house test adapters. NexNodes could hold optional evidence under customer control. NexWorld could become a reference exercise and NexHousing a permission model. Neither end-user concept earns a separate commercial recommendation.

## 17. Potential opportunities

The original five hypotheses overweight observable support tickets and cloud delivery. They omit much of authoring, access control, simulation, migration and operations. The [22-category discovery backlog](../03-datasets/opportunity-discovery-backlog.csv) records questions, technologies, overlap and possible future methods. These categories have no commercial rank. No discovery activity is authorized here.

## 18. Counterarguments and contradictory evidence

Vendors can expose clearer errors or extend standards. Even a valuable test may belong upstream. Compare against a two-page internal runbook, then against vendor tools, before testing a managed layer.

## 19. Technical and commercial risks

False assurance, privacy review failure, specialist field support and weak budget authority are independent reasons to stop. A high score cannot offset a missing legal right.

## 20. Research limitations

Five bounded candidates, conditional ordinal ratings, two patent documents and no exhaustive prior-art search. Research options outside the five remain unscored concepts.

## 21. Key findings

**RESEARCH HYPOTHESIS · Low commercial confidence.** Proving when a site or release is unsafe to trust may be more valuable than adding another storage API. This survives only if customers can act on the distinction.

## 22. Recommendations for further investigation

Retain alternatives across all lifecycle stages. Review the assumptions and the evidence gaps before any separately authorized comparison.

## 23. Confidence assessment

High confidence in competitive alternatives from primary documentation. Medium in technical separability, low in sustainable differentiation given limited incidents and no direct buyer validation.

## 24. References

- A05 · [Introducing Galaxy XR: Opening New Worlds](https://news.samsung.com/us/introducing-galaxy-xr-opening-new-worlds/)
- A06 · [XREAL AURA launches as first Android XR glasses](https://blog.google/products-and-platforms/platforms/android/xreal-aura/)
- A22 · [IDC - Augmented and Virtual Reality Headsets Market Insights: Q2 2026](https://www.idc.com/promo/arvr/)
- A23 · [IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/)
- B05 · [Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major)
- B10 · [Ownership + Lifetime Flags | Normcore](https://docs.normcore.io/room/ownership-and-lifetime-flags)
- B12 · [Realtime Pricing | Supabase Docs](https://supabase.com/docs/guides/realtime/pricing)
- B26 · [OpenXR Spatial Entities Extensions Released for Developer Feedback](https://www.khronos.org/news/permalink/openxr-spatial-entities-extensions-released-for-developer-feedback)
- B29 · [The OpenXR™ 1.1.65 Specification (with all ratified extensions)](https://registry.khronos.org/OpenXR/specs/1.1-khr/pdf/xrspec.pdf#page=913)
- B32 · [Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy/)
- C08 · [Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C13 · [Available Wavelength Zones - AWS Wavelength](https://docs.aws.amazon.com/wavelength/latest/developerguide/available-wavelength-zones.html)
- C19 · [GPU pricing | Google Cloud](https://cloud.google.com/products/compute/gpus-pricing?hl=en)
- C27 · [Working with Anchors  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/anchors)
- C35 · [Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- C37 · [Event Sourcing Pattern - Azure Architecture Center | Microsoft Learn](https://learn.microsoft.com/azure/architecture/patterns/event-sourcing?WT.mc_id=DT-MVP-10953)
- C41 · [Azure Remote Rendering - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-remote-rendering)
- D01 · [Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #256 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/256)
- D02 · [Issue with Shared Spatial Anchors Between Applications - Failure_GroupNotFound Error | Meta Community Forums - 1310775](https://communityforums.atmeta.com/discussions/dev-unity/issue-with-shared-spatial-anchors-between-applications---failure-groupnotfound-e/1310775)
- D03 · [Spatial Anchor LoadUnboundSharedAnchorsAsync Error -1006 - Need Help | Meta Community Forums - 1260359](https://communityforums.atmeta.com/discussions/dev-unity/spatial-anchor-loadunboundsharedanchorsasync-error--1006---need-help/1260359/replies/1324651)
- D04 · [android - Unity ARCore Object Tracking And Shifting Issue - Stack Overflow](https://stackoverflow.com/questions/72677734/unity-arcore-object-tracking-and-shifting-issue)
- D05 · [Issues with VR Build FPS](https://www.reddit.com/r/Unity3D/comments/1qb612t/issues_with_vr_build_fps/)
- D06 · [Quest Pro body tracking over Link broken on Quest OS v2.3 (works on v2.1.1034) · Issue #136 · oculus-samples/Unity-Movement](https://github.com/oculus-samples/Unity-Movement/issues/136)
- D07 · [XR application development in the 21st century: a survey spanning two decades of XR developers, applications, and challenges](https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2026.1769463/full)
- D09 · [Unity Issue Tracker - XR Interaction Toolkit XR Controllers are inverted by Y-axis when using Meta Quest 3 with OpenXR Plugin](https://issuetracker.unity3d.com/issues/xr-interaction-toolkit-xr-controllers-are-inverted-by-y-axis-when-using-meta-quest-3-with-openxr-plugin)
- D10 · [Releases · Unity-Technologies/com.unity.netcode.gameobjects · GitHub](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/releases?after=v12.1.2)
- D11 · [Cloud Anchors developer guide for iOS  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide)
- D12 · [Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- D13 · [Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing)
- D14 · [UGS Pricing](https://unity.com/products/gaming-services/pricing)
- D17 · [Credit cost & pricing | coherence Documentation](https://docs.coherence.io/support/credit-cost-and-pricing)
- D19 · [Developer tools in Varjo Base | Varjo for developers](https://developer.varjo.com/docs/get-started/developer-tools-in-varjo-base)
- D21 · [Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D22 · [Sharing of sparse SLAM coordinate systems](https://patents.google.com/patent/CN114201050B/en)
- D24 · [Session Details - Cognitive3D - Documentation](https://docs.cognitive3d.com/dashboard/session-details/)
- D25 · [Shared Augmented Reality Session Recording and Playback](https://patents.google.com/patent/US20220398844A1/en)
- D26 · [BitBar's Collaboration with GameDriver | BitBar Support | SmartBear](https://support.smartbear.com/bitbar/docs/mobile-app-tests/automated-testing/appium-support/running-server-side-appium-tests/automated-game-testing/bitbar-s-collaboration-with-gamedriver/)
- D27 · [Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D28 · [Regulation - 2016/679 - EN - gdpr - EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1526560528451&uri=CELEX%3A32016R0679)
- D31 · [Godot drops frames using OpenXR with Vulkan on Wayland when at least one non embedded subwindow is open at application launch · Issue #120089 · godotengine/godot · GitHub](https://github.com/godotengine/godot/issues/120089)
- D32 · [PICO 4 Ultra: SIGSEGV inside PICO's XRRuntime on the first system query (xrGetSystem / xrGetSystemProperties) · Issue #525 · GodotVR/godot_openxr_vendors · GitHub](https://github.com/GodotVR/godot_openxr_vendors/issues/525)
- D33 · [Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/)
- D35 · [Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198)
- D39 · [Pricing](https://www2.gamedriver.io/en-us/pricing)
- D40 · [How to Take Perfetto Traces with Meta Quest Developer Hub | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-perfettoguide/)
- D41 · [Recording and Replaying AR Session Data | Apple Developer Documentation](https://developer.apple.com/documentation/arkit/recording-and-replaying-ar-session-data)
- D42 · [Getting started with AR development in Unity - Unity Manual](https://docs.unity3d.com/es/current/Manual/AROverview.html)
- D45 · [Record and play back an AR session on Android](https://developers.google.com/ar/develop/java/recording-and-playback/developer-guide)

[Program index](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

---

**Continue** · [R13 · technical feasibility resources](../01-research-reports/R13-technical-feasibility-resources.md) · [All reports](../README.md)
