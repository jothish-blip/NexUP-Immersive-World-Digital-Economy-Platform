# Developer evidence

The [incident register](../03-datasets/developer-problem-register.csv) records source URLs and workarounds. Reports are selected for specificity, including counterexamples. No voting, thread views or search position used as frequency.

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
- D12 · [Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- D21 · [Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D27 · [Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D31 · [Godot drops frames using OpenXR with Vulkan on Wayland when at least one non embedded subwindow is open at application launch · Issue #120089 · godotengine/godot · GitHub](https://github.com/godotengine/godot/issues/120089)
- D32 · [PICO 4 Ultra: SIGSEGV inside PICO's XRRuntime on the first system query (xrGetSystem / xrGetSystemProperties) · Issue #525 · GodotVR/godot_openxr_vendors · GitHub](https://github.com/GodotVR/godot_openxr_vendors/issues/525)
- D37 · [Best Virtual Reality (VR) Software Development Kits: User Reviews from December 2026](https://www.g2.com/categories/vr-sdk)
- D38 · Inaccessible in R1, excluded · [GDC Vault - Game VR/AR: Make Your Game Run on Quest (and Look Pretty Too)](https://www.gdcvault.com/play/1026586/Game-VR-AR-Make-Your)
- D39 · [Pricing](https://www2.gamedriver.io/en-us/pricing)
- D40 · [How to Take Perfetto Traces with Meta Quest Developer Hub | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-perfettoguide/)
- D41 · [Recording and Replaying AR Session Data | Apple Developer Documentation](https://developer.apple.com/documentation/arkit/recording-and-replaying-ar-session-data)

[Program index](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

## Phase 01 review

The [15 reassessed records](../03-datasets/developer-problem-register.csv) include **2 active, 1 recurring, 4 partially resolved, 3 resolved, 3 historical and 2 unverified**. P12 is an open issue, P15 an active migration requirement. Neither is a prevalence estimate. The recurring item is the testing workflow in P07, informed by a 2019–20 survey and later expert remarks (D07). P10 was addressed in Netcode 2.13.3 (D10). P11 closed after identifying a secondary-window V-sync setting (D31).

**P01 is resolved.** The [maintainer’s account](https://github.com/google-ar/arcore-unity-extensions/issues/256#issuecomment-4782944410) describes a partial service deployment, a fix rolling out on 22 June and expected recovery by 23 June 2026. GitHub closed the issue on 25 June UTC (D01). Multiple comments on the event establish a shared incident. They cannot establish repeated annual site costs. P02 may involve identifiers or package scope. P03 and P04 have partial remedies. P13 is a different event, the retirement of Azure Spatial Anchors (C33).
