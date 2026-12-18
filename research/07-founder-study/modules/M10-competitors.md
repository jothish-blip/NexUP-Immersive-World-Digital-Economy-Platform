# M10 · Competitors and Existing Technologies

[Previous module](M09-developer-pain-points.md) · [Study library](../README.md) · [Next module](M11-markets-business-models.md)

## 2. Related research report

[R10 · Competitors and Existing Technologies](../../01-research-reports/R10-competitor-ecosystem.md)

## 3. Prerequisites

Use M04 for developer workflows, M06 for hosting choices, M08 for platform boundaries and M09 for the distinction between a report and a purchase.

## 4. Learning objectives

Map an organization to the job it performs. Compare substitutes and complements, identify which party controls a dependency and interpret supplier evidence without assuming partnership or an unserved market.

## 5. Beginner-friendly introduction

A school asks why its pump label vanished after an update. The technician already has a device console, an engine, a checklist and a support contract. A developer offers a dashboard that gathers the same information. The school asks whether it would have reached a better decision sooner.

The school’s current workflow is a competitor even if nobody sells it. Compare the proposed improvement with the best combination already available. A gap in a feature table calls for checking how a buyer currently performs the task.

## 6. Essential terminology

- A **substitute** can perform the same job. A **complement** helps another tool perform a different part of the task.
- A **supplier** provides a dependency. An **integrator** combines technologies into a working deployment. A **partner** implies an actual relationship requiring evidence.
- An **ecosystem** includes developers, distribution channels, tools, services, examples and support surrounding a technology.
- **Switching costs** include moving data, retraining people, renegotiating rights and retesting behavior. **Vendor dependency** means another party can change a condition on which the workflow relies.

## 7. Foundational concepts

Classify offerings before classifying companies. A headset maker can control a sensor, publish a runtime interface and distribute a diagnostic tool. A cloud provider can sell computing capacity and a higher-level multiplayer service. An application vendor can purchase all these components while retaining responsibility for the teaching experience.

A standards organization occupies another role. Khronos specifies shared interfaces such as OpenXR and glTF [B25 B22]. An implemented runtime must still support the required use. An application cannot buy uptime from a specification. The [competitor comparison](../../03-datasets/competitor-comparison.csv) profiles 23 organizations and projects. Standards bodies supply context beyond those rows.

## 8. Technical mechanisms

### How a developer ecosystem works

An engine lets a team author a scene. A sample and SDK let it add input. A console connects the application to an account and billing plan. The team ships to approved devices, stores operational records, asks support questions and updates dependencies. Each additional integration can lower the effort of starting another project. It can also make changing supplier harder.

Imagine that the school changes its backend. If it controls logical lesson IDs, versions and export records, much application state may travel. If placement depends on a provider-specific map, copying those records alone may not recover the physical lesson. A useful comparison therefore includes an exit exercise on paper, covering identifiers, data format, grants, saved references and deployment rights.

## 9. System architecture

In this conceptual lab, a fleet service installs the signed lesson. A test system checks release behavior. Device traces record whether a delayed frame coincides with a busy system. A mapping provider estimates placement. A shared backend decides which note revision applies. The instructor receives one outcome after those dependencies interact.

A single provider may cover several boxes. Conversely, the same box may be implemented locally, through a cloud contract or with a combination of both. Follow the arrow from the user’s complaint back to the party holding the missing evidence.

## 10. Technology diagrams

```mermaid
flowchart TD
F[Fleet management] --> D[Installed lesson]
Q[Automated checks] --> D
D --> M[Location service]
D --> R[Shared room]
D --> P[System timeline]
M --> I[Instructor support decision]
R --> I
P --> I
```

## 11. Real-world examples

A studio example illustrates three distinct responsibilities. In the nDreams launch account [D27], a studio delivered a multiplayer VR application, AWS supplied managed infrastructure and the team used specialized load testing. The account documents a deployment. It does not establish savings for a school or disclose what a third-party testing subscription could command.

## 12. Existing technologies and providers

### Reading the supplier landscape

|Organization or project|Documented role|Question for the lab|
|---|---|---|
|Google|Android XR interfaces, ARCore shared references and Firestore [B33 B07 T02]|What depends on the map provider rather than the saved document?|
|Apple|Vision Pro hardware, visionOS, RealityKit and entitlements [T01 B06 B05]|Which inputs and data are actually available to the app?|
|Meta|Quest devices, Horizon interfaces and performance tracing [A03 B18 D40]|Can the native trace already explain the delay?|
|Microsoft|PlayFab server allocation and a historical anchor service [C15 C33]|What is still available and what requires migration?|
|Amazon Web Services|GameLift hosting and CloudFront delivery [C12 C40]|Which cost belongs to live rooms and which to downloads?|
|NVIDIA|CloudXR streaming, simulation and digital twin tools [C08 C04 C45]|Does extra visual quality justify link and compute demands?|
|Unity|Interaction tooling, networking and diagnostics [B31 D14 D21]|Does the editor workflow already solve the reported difficulty?|
|Epic Games|Unreal Engine XR rendering and runtime setup [C01 B15]|Which plugins and platform capabilities must be retested?|
|Godot and PostGIS|Engine support and spatial queries respectively [C03 C24 D36]|Who maintains integrations, backups and license review?|
|Photon, Normcore and Heroic Labs|Interest filtering, ownership controls and hostable multiplayer services [C32 B10 D33]|Who resolves contested edits and operates the server?|
|Immersal and Niantic Spatial|Mapping and visual localization [D18 D30]|What data leaves the room and which export terms are known?|
|GameDriver, Varjo and ArborXR|Automated tests, device simulation and fleet management [D39 D19 D20]|Can a release record establish that the physical cue still works?|

A managed multiplayer plan such as Photon [B08] and self-hosted Nakama [D33] can be alternatives for some room duties. The price comparison needs game eligibility, peak use, maintenance labor and reliability requirements. A fleet manager and a mapping service normally solve different jobs. Compare each against a relevant baseline.

## 13. Practical application workflow

1. Write the desired outcome in the instructor’s words. For example, a permitted learner sees the correct inlet after an update.
2. Identify the existing installation path, device version, session authority and mapping provider.
3. Compare automation with the existing technician’s checklist. A recorded session can support repeatable review [D41], although ARCore warns that playback can vary [D45].
4. For each additional supplier, ask which responsibility disappears, which remains, how billing changes and what evidence the school can export.
5. Mark unresolved claims explicitly. A public integration example cannot establish contractual partnership, coverage or support.

## 14. Technical limitations

A supplier’s published price can exclude support, bandwidth, private deployment or another usage category. Self-hosted software can require staff for updates, monitoring and restoration. An open-source license still has terms. Access to API documentation is different from permission to redistribute the underlying data.

## 15. Research evidence and uncertainty

**Research limits.** The comparison records public offerings rather than measured performance or market share. D40 was corroborated through an alternate Meta route. D26 offers partial evidence of collaboration between vendors, without establishing current commercial terms. Treat unknown fields as unknown.

## 16. Relationship to NexUP

NexEngine could depend on engine integrations while competing with test automation. NexNodes could purchase compute while competing with managed infrastructure. NexWorld and NexHousing would face end-user alternatives such as existing shared classrooms or saved project folders. None of these hypothetical relationships is an agreement with a named supplier.

## 17. Practical exercises

Complete **E10** in [module exercises](../practical-exercises/module-exercises.md) on paper. Compare complete workflows without assuming that an advertised feature solves the user’s task.

## 18. Founder reasoning exercises

If two suppliers offer the same test, when could better export rights matter more than a lower monthly price?

## 19. Knowledge assessment

Use the five prompts under **M10** in [module assessments](../assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

Compare jobs, evidence, cost and control. A useful market map shows which task is already covered, what the customer must still do and what could be lost on exit.

## 21. Completion criteria

Complete E10 and the assessment, name the owner of each major lab dependency and explain why a listed API does not establish an agreed partnership.

## 22. References and further reading

[Source verification register](../../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

- A03 · [Meta — Passthrough Camera API Overview | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-pca-overview/)
- B05 · [Apple — Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major)
- B06 · [Apple — Creating your first visionOS app | Apple Developer Documentation](https://developer.apple.com/documentation/visionOS/creating-your-first-visionos-app)
- B07 · [Google — Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- B08 · [Photon — Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing)
- B10 · [Normal — Ownership + Lifetime Flags | Normcore](https://docs.normcore.io/room/ownership-and-lifetime-flags)
- B15 · [Epic Games — OpenXR Prerequisites in Unreal Engine | Unreal Engine 5.9 Documentation | Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/openxr-prerequisites-in-unreal-engine?lang=en-US)
- B18 · [Meta — OpenXR Mobile SDK | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/native/android/mobile-intro/)
- B22 · [Khronos — Khronos glTF Registry - The Khronos Group Inc](https://registry.khronos.org/glTF/)
- B25 · [Khronos — Releases · KhronosGroup/OpenXR-SDK · GitHub](https://github.com/KhronosGroup/OpenXR-SDK/releases)
- B31 · [Unity — Unity - マニュアル: XR Interaction Toolkit](https://docs.unity3d.com/ja/current/Manual/com.unity.xr.interaction.toolkit.html)
- B33 · [Google — Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)
- C01 · [Epic — XR Performance Features in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-performance-features-in-unreal-engine)
- C03 · [Godot — Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)
- C04 · [NVIDIA — Physics Backends | Isaac Lab](https://docs.nvidia.com/isaaclab/concepts/physics-backends)
- C08 · [NVIDIA — Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C12 · [AWS — Generate Amazon GameLift Servers pricing estimates - Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-calculator.html)
- C15 · [Microsoft — Scaling Standby - PlayFab | Microsoft Learn](https://learn.microsoft.com/en-us/xbox/playfab/multiplayer/servers/scaling-standby)
- C24 · [PostGIS — ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html)
- C32 · [Exit Games — Photon Fusion 2 | Area of Interest - Sync What Players Need](https://doc.photonengine.com/fusion/v2/video-tutorials/area-of-interest)
- C33 · [Microsoft — Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- C40 · [AWS — How CloudFront delivers content - Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)
- C45 · [NVIDIA — Omniverse Libraries | NVIDIA Developer](https://developer.nvidia.com/omniverse)
- D14 · [Unity — UGS Pricing](https://unity.com/products/gaming-services/pricing)
- D18 · [Immersal — Pricing - Immersal](https://immersal.com/pricing)
- D19 · [Varjo — Developer tools in Varjo Base | Varjo for developers](https://developer.varjo.com/docs/get-started/developer-tools-in-varjo-base)
- D20 · [ArborXR — ArborXR Pricing: XR Device Management Plans](https://arborxr.com/pricing)
- D21 · [Unity — Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D26 · [SmartBear — BitBar's Collaboration with GameDriver | BitBar Support | SmartBear](https://support.smartbear.com/bitbar/docs/mobile-app-tests/automated-testing/appium-support/running-server-side-appium-tests/automated-game-testing/bitbar-s-collaboration-with-gamedriver/)
- D27 · [AWS — Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D30 · [Niantic Spatial — Visual Positioning System (VPS) | Niantic Spatial Platform](https://www.nianticspatial.com/docs/nsdk/features/lightship_vps/)
- D33 · [Heroic Labs — Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/)
- D36 · [PostGIS project — Will the GPL license used by PostGIS force me to release my source code? | PostGIS](https://postgis.net/documentation/faq/gpl-license/)
- D39 · [GameDriver — Pricing](https://www2.gamedriver.io/en-us/pricing)
- D40 · [Meta — How to Take Perfetto Traces with Meta Quest Developer Hub | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-perfettoguide/)
- D41 · [Apple — Recording and Replaying AR Session Data | Apple Developer Documentation](https://developer.apple.com/documentation/arkit/recording-and-replaying-ar-session-data)
- D45 · [Google — Record and play back an AR session on Android](https://developers.google.com/ar/develop/java/recording-and-playback/developer-guide)
- T01 · [Apple — Apple Vision Pro - Technical Specifications](https://www.apple.com/apple-vision-pro/specs/)
- T02 · [Google — Transactions and batched writes](https://firebase.google.com/docs/firestore/manage-data/transactions)

[Previous module](M09-developer-pain-points.md) · [Study library](../README.md) · [Next module](M11-markets-business-models.md)
