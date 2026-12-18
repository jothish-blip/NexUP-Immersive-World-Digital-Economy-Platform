# R09 — Developer Pain Points and Unresolved Technical Problems

**Phase 01 revision** · Evidence checked 13 December 2026 · [Lifecycle register](../03-datasets/developer-problem-register.csv) · [Historical subset](../03-datasets/historical-incident-register.csv)

## 3. Research objectives

Separate recurring maintenance burdens from isolated defects and estimate which justify infrastructure research.

## 4. Executive summary

**High confidence in the official resolution of P01.** The ARCore incident is historical. The 15 records comprise two active items, one recurring workflow difficulty, four partial resolutions, three resolutions, three historical records and two unverified outcomes. The active items are one open ticket and one documented migration requirement. These counts cannot be read as defect counts, market prevalence or potential paying customers.

## 5. Scope and methodology

This is a closed review of the 15 baseline records. Each row needed a documented symptom, lifecycle event or observed task. Opened original URLs, followed the source thread for D03 and retrieved GitHub issue state, timestamps and all comments for D01, D06, D31 and D32. Where dynamic Unity pages returned only navigation, checked indexed tracker text for UUM-131983 and OXRB-656. Queries included “site:issuetracker.unity3d.com UUM-131983 by design Android XR package delay” and “site:issuetracker.unity3d.com OXRB 656 axis inverted controller fix version OpenXR”. Searched D07 for “mouse and keyboard” and checked original data years.

Kept a single unit for the same incident, symptom, version family and trigger, even when several reporters or cross-posts existed. The Android and Unity reports quoted by the same ARCore maintainer represent one event. P10 groups two release-note changes as the original record did. Excluded views, votes, speculative root causes and duplicated summaries from recurrence estimates. The unavailable D38 session is excluded from findings. D05 remains as a single user account. See the [search log](../04-evidence/research-search-log.md).

**Reading the classifications.** Active means open at the tracker or currently documented as a migration requirement. Recurring requires observations across time. Partially resolved indicates a reported improvement, conditional mitigation or inconsistent outcome. Resolved means a specific service, software or configuration case has a documented resolution. Historical covers past events and examples without a current failure claim. Unverified means the outcome is unknown. Confidence applies to the classification. It does not measure the accuracy of users’ technical diagnoses.

## 6. Foundational concepts

An editor preview approximates the headset. A regression means behavior worsened relative to a known baseline. A failed lookup can reflect permissions, an expired record or a room that no longer matches. The symptom alone cannot distinguish them.

## 7. Current technology landscape

A common symptom can originate in different layers. In D01 several applications timed out because of service behavior. D02 involved two app packages and questioned example identifiers. D03 includes a reported local reset and ongoing intermittent errors. D04 describes improvement after using a platform anchor. Counting all four as evidence of a missing map service would hide those differences.

## 8. Detailed technical analysis

### Cloud Anchor timeline · P01

- Around 18 June 2026, resolution failures were observed. The Unity ticket opened on 21 June. Other clients reported related symptoms in the same incident.
- On 22 June a fix began rolling out. The [maintainer update of 23 June](https://github.com/google-ar/arcore-unity-extensions/issues/256#issuecomment-4782944410) attributed the failures to a defect deployed to a subset of service clusters. Monitoring indicated recovery across regions. A separate hosting complaint was distinguished from this issue.
- [Issue #256](https://github.com/google-ar/arcore-unity-extensions/issues/256) was formally closed on 25 June UTC. The closure date differs from the recovery statement. No new evidence here establishes continuing downtime.

The historical lesson is that a correct application can encounter a remote incident. A diagnostic tool might recognize that pattern, but it could not repair the supplier's service. A second supplier may have no way to access the same map.

### Distinguishing failure modes

For an anchor complaint, first ask whether a request reached a terminal response (D01). If it did, retain its class, correlation ID scoped to this test, SDK and auth mode. Next distinguish group eligibility (D02), local tracking quality and application transform errors (D04). Display an unresolved state until confirmed. Avoid logging raw tokens or room imagery. A general failure (D03) must be allowed to remain unknown.

Google documents that even two playbacks can yield different AR results (D45). Compare distributions and final decisions across runs. For frame problems separate CPU, GPU, compositor and network clocks. D31 ties the report to an extra window. D05 alone gives no cause. Compare identical assets with one variable changed, recording missed frames over a sustained run. For P10, changing interpolation can smooth a stream yet increase apparent delay. D10 documents upstream clock and precision fixes. Recheck the fixed package before attributing costs.

## 9. Existing technologies and solutions

|ID|Scope and evidence|Lifecycle|Outcome and boundary|
|---|---|---|---|
|P01|Cloud Anchor timeouts during June 2026 incident (D01)|Resolved|Fix rollout began 22 June 2026. Maintainer confirmed expected recovery on 23 June. Tracker closed on 25 June UTC.|
|P02|Shared group missing after build (D02)|Unverified|Same-app success. June 2025 reply notes different UUID examples. Closure to replies is administrative.|
|P03|Opaque load error (D03)|Partially resolved|May 2025 reply reported recovery after spatial-data reset. June reply describes intermittent residual failures.|
|P04|Placed object shifts (D04)|Partially resolved|Reporter noted improvement on 19 July 2022. Complete resolution unreported.|
|P05|Standalone frame collapse (D05)|Unverified|No outcome found. D38 unavailable and excluded.|
|P06|Body tracking differs across OS builds (D06)|Partially resolved|Open thread. May 27 and June 2 reports indicate recovery with OS 2.4 and Link 85, persistence with Link 83.|
|P07|Desktop input misses complex XR interaction (D07 D19)|Recurring|2019–20 survey and 2024 expert remarks identify iteration and input mismatch. Research published April 2026.|
|P08|Package view delay (D08)|Historical|UUM-131983 disposition by design, no bug fix indicated.|
|P09|Controller axis inverted (D09)|Partially resolved|Tracker proposes targeting API 1.1.53. December 2025 comments diverge on 1.16.1 with different Meta packages.|
|P10|Remote transform jitter (D10)|Resolved|Fix notes v2.13.3 cover interpolation timestamp and half-precision jitter. No blanket fix for networking. Changelog dated 14 September 2026.|
|P11|V-sync on secondary window limited XR output (D31)|Resolved|Closed 15 October 2026. Extra windows can retain monitor V-sync settings even after XR output changes.|
|P12|Runtime startup crash (D32)|Active|Open at review. August 25 reply suggested disabling eye-tracked foveation. No confirming response found.|
|P13|Hosted anchor retirement (C33)|Historical|Retired 21 November 2024. Lifecycle entry does not document migration experience.|
|P14|Synchronized launch load hard to simulate (D27)|Historical|2024 case describes custom headless load tooling developed with AWS and used for launch.|
|P15|Legacy and new reports follow separate migration paths (D21)|Active|Documentation for 6.2+ directs new data to Diagnostics. Legacy reports have 7 or 90 days of retention by plan.|

## 10. Architecture and technology diagrams

```mermaid
flowchart LR
A[Symptom] --> B[Reproduce baseline]
B --> C[Change one dependency]
C --> D{Known upstream fix}
D -->|Yes| E[Verify upgrade]
D -->|No| F[Measure remaining labor]
```

## 11. Industry and developer evidence

D07 appeared on 30 April 2026. Its 117-person survey was conducted in 2019–20. Iteration and mouse/keyboard testing ranked among the more difficult activities. Expert remarks in 2024 describe continued friction. D19 also demonstrates the availability of partial simulation. The P07 record supports the importance of physical interaction testing within this study. It cannot establish today's purchase rate.

D21 gives an actual retention constraint when moving to Unity 6.2 or later. Downloading specific reports before expiry may help. Neither P15 nor P07 shows that a buyer needs or pays for independent telemetry review. Evidence of privacy risk should instead be evaluated separately against A30 and D35.

## 12. Comparative analysis

Nine cases were assessed as high severity at the time of the reported task, using release interruption or continuity loss as the criterion. Medium denotes degraded function or repeated labor and low denotes limited friction. Severity can remain high in the historical record even when a defect is fixed. The [historical subset](../03-datasets/historical-incident-register.csv) contains the three resolved and three historical rows. Partial mitigations remain in the full register to preserve uncertainty.

In P06 a user described a study interruption before replies reported recovery with a specific OS and Link pairing. In P11 the documented V-sync setting explained the observation. P12 remains open with an unconfirmed suggestion. These are three different kinds of evidence. Verify each configuration before extrapolating.

## 13. Existing limitations

Version skew, support forum selection and absence of successful deployments bias the sample. A historical defect can be genuine and already resolved.

## 14. Unresolved technical problems

Can a third party infer a useful next action without privileged telemetry? Can a team tell physical misregistration from stale shared state without a surveyed reference? See R07 and R08.

## 15. Commercial implications

D27 records internal testing effort and D23 covers developer tools broadly. Neither identifies a price a buyer would pay for the proposed service. Estimate eligible events per period × verified hours saved × loaded labor rate, then deduct setup, review and support costs. These inputs are unknown across the sample. An interruption can be serious while carrying no disclosed monetary value.

## 16. Relevance to NexUP

The central unresolved question is whether independently maintained configurations generate a recurring, material burden after supported remedies. Single-target teams and successful releases are necessary comparisons for any future authorized investigation.

## 17. Potential opportunities

O1 may use resolved cases as controls to test whether existing tools already give correct answers. O2 can use P01 as a historical dependency example and P13 as a documented exit. P02 and P03 have uncertain remaining scope. None provides direct purchasing evidence. O3 has no direct demand link to P07 or P15.

Three unverified hypotheses remain outside the 15 records. Reviewers might reject movement collection, installers might need repeated resurveys or teams might switch engines over testing costs. Later evidence would require actual rejection records, work orders or dated migration decisions. See the [Phase 03 investigation categories](../03-datasets/opportunity-discovery-backlog.csv).

## 18. Counterarguments and contradictory evidence

D04 improved with native anchors. D08 is by design. D10 was addressed upstream. D19 already offers simulation. These observations weaken a broad debugging subscription.

## 19. Technical and commercial risks

Misclassification can cause a team to ship a broken build. Support costs may grow with every OS variant. Motion traces themselves create risk (D35).

## 20. Research limitations

This review verifies public issue histories, dated documentation and participant statements. No replication, organizational cost record, full deployment denominator or private vendor response was available. D08 and D09 rely on indexed tracker text. Exact original timestamps remain unknown for D05 and some documentation. The available dates describe a changelog for P10 and a retirement event for P13. Neither is assigned as the date of the first report.

## 21. Key findings

**REPORTED OBSERVATION** applies to contributor reports. **VERIFIED FACT** applies to the existence of a documented change, such as C33. Neither label establishes prevalence.

## 22. Recommendations for further investigation

Blind the evaluator to known fixes. Compare time, wrong decisions and setup hours against current procedures. Include incidents where the tool should abstain. Ask for redacted records only after authorization.

## 23. Confidence assessment

High for official lifecycle events, medium for recurring classes across independent reports, low for incidence and purchasing. Single opaque reports carry less weight than versioned reproductions.

## 24. References

- D03 · [Original dated Meta forum thread](https://communityforums.atmeta.com/discussions/dev-unity/spatial-anchor-loadunboundsharedanchorsasync-error--1006---need-help/1260359)
- D06 · [OS and Link pairing reported by participant](https://github.com/oculus-samples/Unity-Movement/issues/136#issuecomment-4602742044)
- D31 · [V-sync closure explanation](https://github.com/godotengine/godot/issues/120089#issuecomment-6204459813)
- A30 · [Movement identification study](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)

- D01 · [Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #256 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/256)
- D02 · [Issue with Shared Spatial Anchors Between Applications - Failure_GroupNotFound Error | Meta Community Forums - 1310775](https://communityforums.atmeta.com/discussions/dev-unity/issue-with-shared-spatial-anchors-between-applications---failure-groupnotfound-e/1310775)
- D03 · [Spatial Anchor LoadUnboundSharedAnchorsAsync Error -1006 - Need Help | Meta Community Forums - 1260359](https://communityforums.atmeta.com/discussions/dev-unity/spatial-anchor-loadunboundsharedanchorsasync-error--1006---need-help/1260359/replies/1324651)
- D04 · [android - Unity ARCore Object Tracking And Shifting Issue - Stack Overflow](https://stackoverflow.com/questions/72677734/unity-arcore-object-tracking-and-shifting-issue)
- D05 · [Issues with VR Build FPS](https://www.reddit.com/r/Unity3D/comments/1qb612t/issues_with_vr_build_fps/)
- D06 · [Quest Pro body tracking over Link broken on Quest OS v2.3 (works on v2.1.1034) · Issue #136 · oculus-samples/Unity-Movement](https://github.com/oculus-samples/Unity-Movement/issues/136)
- D07 · [XR application development in the 21st century: a survey spanning two decades of XR developers, applications, and challenges](https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2026.1769463/full)
- D08 · [Unity Issue Tracker - Android & Android XR: “Build Profiles &gt; Packages” section loads with several-second delay](https://issuetracker.unity3d.com/issues/android-and-android-xr-build-profiles-packages-section-loads-with-several-second-delay)
- D09 · [Unity Issue Tracker - XR Interaction Toolkit XR Controllers are inverted by Y-axis when using Meta Quest 3 with OpenXR Plugin](https://issuetracker.unity3d.com/issues/xr-interaction-toolkit-xr-controllers-are-inverted-by-y-axis-when-using-meta-quest-3-with-openxr-plugin)
- D10 · [Releases · Unity-Technologies/com.unity.netcode.gameobjects · GitHub](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/releases?after=v12.1.2)
- C33 (D12) · [Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- D19 · [Developer tools in Varjo Base | Varjo for developers](https://developer.varjo.com/docs/get-started/developer-tools-in-varjo-base)
- D21 · [Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D23 · [unity-20251231](https://www.sec.gov/Archives/edgar/data/1810806/000181080626000011/unity-20251231.htm)
- D27 · [Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D31 · [Godot drops frames using OpenXR with Vulkan on Wayland when at least one non embedded subwindow is open at application launch · Issue #120089 · godotengine/godot · GitHub](https://github.com/godotengine/godot/issues/120089)
- D32 · [PICO 4 Ultra: SIGSEGV inside PICO's XRRuntime on the first system query (xrGetSystem / xrGetSystemProperties) · Issue #525 · GodotVR/godot_openxr_vendors · GitHub](https://github.com/GodotVR/godot_openxr_vendors/issues/525)
- D35 · [Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198)
- D37 · [Best Virtual Reality (VR) Software Development Kits: User Reviews from December 2026](https://www.g2.com/categories/vr-sdk)
- D38 · Session inaccessible on review, excluded · [GDC Vault - Game VR/AR: Make Your Game Run on Quest (and Look Pretty Too)](https://www.gdcvault.com/play/1026586/Game-VR-AR-Make-Your)
- D45 · [Record and play back an AR session on Android](https://developers.google.com/ar/develop/java/recording-and-playback/developer-guide)

[Program index](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

---

**Continue** · [R10 · competitor ecosystem](../01-research-reports/R10-competitor-ecosystem.md) · [All reports](../README.md)
