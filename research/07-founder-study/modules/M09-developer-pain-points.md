# M09 · Developer Pain Points

[Previous module](M08-standards-interoperability.md) · [Study library](../README.md) · [Next module](M10-competitors.md)

## 2. Related research report

[R09 · Developer Pain Points](../../01-research-reports/R09-developer-pain-points.md)

## 3. Prerequisites

Review the release workflow in M04, placement dependencies in M07 and compatibility claims in M08. Keep the [revised 15-record problem register](../../03-datasets/developer-problem-register.csv) open alongside this lesson.

## 4. Learning objectives

Read a complaint as a limited observation. Distinguish a technical symptom from its cause, establish lifecycle status, compare the best remedy and describe what evidence would support a reusable service. Preserve uncertainty even when the issue sounds expensive.

## 5. Beginner-friendly introduction

Three instructors say their labels disappeared on Monday. Were there three outages? Perhaps all classes depended on the same service during one interruption. Perhaps one instructor lost permission, another used the wrong group and the third moved the pump. The same sentence could describe one cause or several. A count of messages answers only how many reports were received.

The founder’s first useful question is “What task failed, for whom, on which installation, and what happened next?” A missing label on an exam day and a small delay in a configuration panel differ in consequence even if both appear in the same tracker.

## 6. Essential terminology

- A **symptom** is what someone observed. A **defect** is a particular failure of expected software behavior.
- An **incident** is an event or interruption. **Recurrence** needs evidence of repeated burden beyond duplicated accounts.
- An **architectural limitation** follows from how a system works, such as needing new evidence to locate an object in a changed room.
- **Fragmentation** means equivalent tasks require different integrations across systems. **Residual effort** is the burden remaining after a reasonable remedy.
- A **commercial hypothesis** identifies a possible payer for a specific improvement. Actual demand needs evidence of purchase behavior at relevant terms.

## 7. Foundational concepts

A ticket can be closed after a fix, a configuration explanation, a duplicate report or an administrative decision. An open ticket can contain a useful workaround. Preserve both the status and the reasons for assigning it.

The research uses six lifecycle categories. Active describes an open report or ongoing documented requirement. Recurring describes repeated workflow difficulty. Partially resolved means improvement with limitations. Resolved names a specific outcome. Historical denotes a past event or case. Unverified keeps the unresolved inference visible. Commercial importance is a separate judgment.

## 8. Technical mechanisms

### Trace the fictional lab before interpreting a complaint

Start with the exact version of the device OS, engine, provider SDK and deployed package. Compare a known working combination. The editor may supply simulated input while the headset depends on permissions and a different runtime. A successful network connection may still deliver a stale scene. A fast database reply can accompany a lost spatial reference.

A short diagnostic record might contain the phase reached, build IDs, coarse time, result category and whether access was available. Avoid raw names, room images, credentials and trajectories when a coarser signal answers the question. Collection itself can carry risk [A30 D35]. A missing explanation in documentation might be addressed through a better example or support response at much lower cost than another permanent service.

## 9. System architecture

Separate the event timeline from the release timeline. Establish whether the affected version is still used, whether the fix applies to it and whether the same failure appears after the fix. Only then consider engineering repetition across independent teams. A classroom losing connection during a shared outage may need better degraded behavior, yet the broadest solution could be a local message and retry procedure.

## 10. Technology diagrams

```mermaid
flowchart TD
S[Reported symptom] --> V[Check version and timeline]
V --> D{Known remedy}
D -->|Yes| R[Assess remaining labor]
D -->|Unclear| U[Identify missing evidence]
R --> T{Repeated on independent cases}
T -->|Unknown| U
T -->|Supported| B[Check cost and budget owner]
B --> Q[Demand still needs separate proof]
```

## 11. Real-world examples

### Fifteen records, fifteen bounded conclusions

The following cases use the corrected snapshot. Each row explains why it belongs in the register and what the evidence leaves open.

|ID and source|Lifecycle|Observation and interpretation|
|---|---|---|
|P01 D01|Resolved|Cloud Anchor lookups timed out after a partial service deployment. The June correction is covered below. A shared interruption cannot establish a continuing defect.|
|P02 D02|Unverified|A group worked within one app but failed across deployed packages. A reply flagged inconsistent identifiers. The thread cannot establish the root cause.|
|P03 D03|Partially resolved|A shared-anchor load returned a generic error. Reset reportedly helped some users while intermittent failures remained. There is no universal remedy here.|
|P04 D04|Partially resolved|A mobile developer reported less shifting after adopting anchors. Accurate use of an existing feature may reduce a complaint. Remaining error was unmeasured.|
|P05 D05|Unverified|One Quest 2 developer reported about 15 frames per second. A scene-specific report cannot isolate the GPU, code or network as cause.|
|P06 D06|Partially resolved|Body tracking over Link varied across versions. Reports describe improvement with OS 2.4 and Link 85 and continued trouble with Link 83. Record both versions.|
|P07 D07 D19|Recurring|Desktop simulation leaves interaction-testing gaps. Older survey data and later expert remarks support repeated iteration, without measuring current commercial demand.|
|P08 D08|Historical|A package-view delay was classified as by design. A frustrating task can have a low-cost process workaround and limited standalone value.|
|P09 D09|Partially resolved|Controller-axis inversion drew advice about targeting API 1.1.53. Reports on plugin 1.16.1 differ. Avoid generalizing across package sets.|
|P10 D10|Resolved|Netcode 2.13.3 documented fixes for interpolation timing and reduced-precision jitter. Other apparent motion faults need their own diagnoses.|
|P11 D31|Resolved|An additional window retained monitor synchronization behavior. Configuration explained the frame limit. The ticket closed in October 2026.|
|P12 D32|Active|A PICO 4 Ultra runtime startup crash remained open. Disabling a rendering feature was suggested without a confirmed outcome. An open ticket gives no incidence rate.|
|P13 C33|Historical|Azure Spatial Anchors retired in November 2024. A documented exit supports continuity planning. No migration cost was established.|
|P14 D27|Historical|nDreams used custom simulated clients and cloud resources to test a multiplayer launch. This shows engineering effort and an existing solution within one studio.|
|P15 D21|Active|Unity 6.2 and later direct fresh reports to Diagnostics. Legacy retention depends on plan. Migration work does not establish a market for privacy review.|

### One timeline, several dates

P01 reportedly began around 18 June 2026. The issue opened on 21 June. The maintainer described a rollout starting 22 June, believed the problem resolved by 23 June, and the tracker closed on 25 June UTC. Keep those dates separate. The infrastructure dependency survived the incident. The defect was resolved.

## 12. Existing technologies and providers

Existing remedies span package updates [D10], configuration review [D31], runtime comparison [D06], simulator checks [D19] and migration guidance [D21]. Measure the work left after these alternatives. An internal checklist belongs in the comparison even when it is free.

## 13. Practical application workflow

1. Describe one user action and the expected result.
2. Record source, date, version and what was directly observed.
3. Identify duplicates, fixes, remaining uncertainty and contrary examples.
4. Measure failures against attempted tasks, including successful returns. Separate visits from incidents and paid hours from elapsed interruption.
5. Identify the payer, existing remedy and repeated work a third party could remove. If any is unknown, keep it unknown.

## 14. Technical limitations

The register has two active, one recurring, four partially resolved, three resolved, three historical and two unverified records. It is a selected collection. Two active rows out of fifteen cannot estimate how many developers have active difficulties. The [six-row historical subset](../../03-datasets/historical-incident-register.csv) combines resolved and historical entries and adds no new cases.

## 15. Research evidence and uncertainty

D08 and D09 were only partially verifiable. D07’s 117-person survey took place in 2019–20, followed by expert remarks in 2024 and publication in 2026. No current population frequency, verified monetary loss or independent proof of willingness to pay follows from this sample.

## 16. Relationship to NexUP

Removing P01 as an active defect weakens O2 anchor recovery demand. P07 covers testing and P15 covers migration. Neither directly supports O3 privacy procurement. M12 examines revised scores. No new opportunity is selected in this lesson.

## 17. Practical exercises

Complete **E09** in [module exercises](../practical-exercises/module-exercises.md) on paper. Distinguish lifecycle evidence from the evidence needed for an infrastructure purchase.

## 18. Founder reasoning exercises

Which conclusion would change if all reports came from one institution using the same obsolete build?

## 19. Knowledge assessment

Use the five prompts under **M09** in [module assessments](../assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

Read the original complaint, the latest disposition and the alternative explanation together. A specific fix can remove part of a commercial argument while preserving a useful lesson about dependencies.

## 21. Completion criteria

Complete E09 and the assessment. Explain all six status classes, reconstruct the four dated milestones from opening through closure for P01, and state why neither P07 nor P15 validates O3.

## 22. References and further reading

[Source verification register](../../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

- A30 · [Nair et al. — Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- C33 · [Microsoft — Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- D01 · [JamJarCreative — Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #256 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/256)
- D02 · [Meta forum contributors — Issue with Shared Spatial Anchors Between Applications - Failure_GroupNotFound Error | Meta Community Forums - 1310775](https://communityforums.atmeta.com/discussions/dev-unity/issue-with-shared-spatial-anchors-between-applications---failure-groupnotfound-e/1310775)
- D03 · [Meta forum contributors — Spatial Anchor LoadUnboundSharedAnchorsAsync Error -1006 - Need Help | Meta Community Forums - 1260359](https://communityforums.atmeta.com/discussions/dev-unity/spatial-anchor-loadunboundsharedanchorsasync-error--1006---need-help/1260359/replies/1324651)
- D04 · [Stack Overflow contributors — android - Unity ARCore Object Tracking And Shifting Issue - Stack Overflow](https://stackoverflow.com/questions/72677734/unity-arcore-object-tracking-and-shifting-issue)
- D05 · [r/Unity3D contributors — Issues with VR Build FPS](https://www.reddit.com/r/Unity3D/comments/1qb612t/issues_with_vr_build_fps/)
- D06 · [Unity Movement contributors — Quest Pro body tracking over Link broken on Quest OS v2.3 (works on v2.1.1034) · Issue #136 · oculus-samples/Unity-Movement](https://github.com/oculus-samples/Unity-Movement/issues/136)
- D07 · [Frontiers in Virtual Reality — XR application development in the 21st century: a survey spanning two decades of XR developers, applications, and challenges](https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2026.1769463/full)
- D08 · [Unity — Unity Issue Tracker - Android & Android XR: “Build Profiles &gt; Packages” section loads with several-second delay](https://issuetracker.unity3d.com/issues/android-and-android-xr-build-profiles-packages-section-loads-with-several-second-delay)
- D09 · [Unity — Unity Issue Tracker - XR Interaction Toolkit XR Controllers are inverted by Y-axis when using Meta Quest 3 with OpenXR Plugin](https://issuetracker.unity3d.com/issues/xr-interaction-toolkit-xr-controllers-are-inverted-by-y-axis-when-using-meta-quest-3-with-openxr-plugin)
- D10 · [Unity — Releases · Unity-Technologies/com.unity.netcode.gameobjects · GitHub](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/releases?after=v12.1.2)
- D19 · [Varjo — Developer tools in Varjo Base | Varjo for developers](https://developer.varjo.com/docs/get-started/developer-tools-in-varjo-base)
- D21 · [Unity — Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D27 · [AWS — Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D31 · [Godot contributors — Godot drops frames using OpenXR with Vulkan on Wayland when at least one non embedded subwindow is open at application launch · Issue #120089 · godotengine/godot · GitHub](https://github.com/godotengine/godot/issues/120089)
- D32 · [GodotVR contributors — PICO 4 Ultra: SIGSEGV inside PICO's XRRuntime on the first system query (xrGetSystem / xrGetSystemProperties) · Issue #525 · GodotVR/godot_openxr_vendors · GitHub](https://github.com/GodotVR/godot_openxr_vendors/issues/525)
- D35 · [Vivek Nair et al. — Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198)

[Previous module](M08-standards-interoperability.md) · [Study library](../README.md) · [Next module](M10-competitors.md)
