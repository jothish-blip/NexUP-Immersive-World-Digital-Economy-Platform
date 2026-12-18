# Q04 — Spatial anchor recovery

## Research objectives

Identify where return visits break and which stages an application can recover without provider access.

## Research date

13 December 2026

## Search methodology

Public desk review. Compared the reported outcome with documentation and looked for successful alternatives. The searches below are reproducible starting points. No runtime tests or interviews were conducted.

- `site:communityforums.atmeta.com anchors not loading after reboot same room Unity Quest saved anchors`
- `site:developer.apple.com forums arworldmap relocalization fail room ARKit next day`
- `site:github.com google-ar arcore resolve cloud anchors incorrect position anchors not tracking issue`
- `site:developers.meta.com spatial anchors save local device cloud limits Unity`
- `site:developers.google.com ARCore Cloud Anchor migration endpoint backward compatible 1.33 upgrade`

## Current technology landscape

Hosting records a reference with a service. Resolution finds that reference and attempts to connect it to present observations. Tracking must then keep the representation useful as the device moves.

## Existing infrastructure

Google documents lifetime and authorization conditions for iOS Cloud Anchors (B07). Meta separates group and user sharing, local storage and alignment (RB11). Apple world maps depend on revisiting visible features (RB08).

## Developer workflow

Record logical object ID, provider, app scope, creation and expiry, grant, map revision and last verified pose. On a replacement device, retrieve authorized references, check lifetime, attempt lookup, guide scanning and verify placement. If re-registration is necessary, preserve the superseded binding for audit.

## Documented developer problems

P01 · Developers reported symptoms from around 18 June 2026. Google confirmed a partial deployment. The fix began rolling out on 22 June, Google indicated likely recovery on 23 June and the issue closed on 25 June (D01, RB09). P02 and P03 concern different Meta group and load symptoms (D02, D03). P041 concerns terrain pose after movement during app suspension (RB10).

## Existing alternatives

Provider samples cover supported sharing. A saved view may help a user return to a known viewpoint. An explicit new placement can restore usability where visual evidence is gone, but loses the original precision unless checked.

## Recurring technical requirements

Distinguish expiration, missing entitlement, service timeout, insufficient observations and wrong placement. Bound retries and explain when a user needs to rescan. A successful lookup alone cannot certify the pose.

## Root cause analysis

Google confirmed the service cause for P01. The Meta reports lack a common confirmed cause. A changed terrain pose after resume does not establish a cloud lookup failure. The separate hosting concern mentioned in RB09 remained unconfirmed there.

## Potential infrastructure opportunities

An independent tool could correlate binding history, SDK outcomes and retry decisions. Only providers can repair private localization services or expose unavailable maps. A local reference alone offers no demonstrated replacement-device guarantee.

## Evidence and confidence

High confidence in the historical Google resolution. The Android and Unity reports cover one incident. Meta threads and a separate Android developer supply heterogeneous observations, with weak evidence for a common recurring defect.

## Counterevidence

Same-app sharing worked in D02. D03 includes reported recovery after a reset. Google preserved existing data through one API transition (RB14). Resetting spatial data can compromise continuity.

## Research limitations

No denominator of successful returns, repeat site visits, replacement-device trials or verified cross-provider map transfer. An old open issue does not establish a present defect.

## Relevant NexUP implications

Q05 must distinguish alignment from lookup. For an exit like Azure Spatial Anchors (C33), plan for re-registration whenever interchange cannot be demonstrated.

## Proposed future experiments

Later compare same-device, fresh-device and changed-room returns with native guidance as control. Record each stage outcome, time to verified placement, necessary revisits and accepted wrong poses. Reject extra orchestration if it adds no verified recoveries.

## Key findings

The June outage was resolved. Evidence supports separating recovery stages, while recurring unmet demand for independent recovery remains unproven.

## References

- [B07 · Cloud Anchors developer guide for iOS · ARCore · Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- [D01 · Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #256 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/256)
- [RB09 · Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #1770 · google-ar/arcore-android-sdk · GitHub](https://github.com/google-ar/arcore-android-sdk/issues/1770)
- [D02 · Issue with Shared Spatial Anchors Between Applications - Failure_GroupNotFound Error · Meta Community Forums - 1310775](https://communityforums.atmeta.com/discussions/dev-unity/issue-with-shared-spatial-anchors-between-applications---failure-groupnotfound-e/1310775)
- [D03 · Spatial Anchor LoadUnboundSharedAnchorsAsync Error -1006 - Need Help · Meta Community Forums - 1260359](https://communityforums.atmeta.com/discussions/dev-unity/spatial-anchor-loadunboundsharedanchorsasync-error--1006---need-help/1260359/replies/1324651)
- [RB10 · anchor created with ResolveAnchorOnTerrainAsync loses tracking after app in background · Issue #142 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/142)
- [RB08 · Managing Session Life Cycle and Tracking Quality · Apple Developer Documentation](https://developer.apple.com/documentation/ARKit/managing-session-life-cycle-and-tracking-quality)
- [RB11 · Shared Spatial Anchors Sample · Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-ssa-sf/)
- [RB14 · ARCore 1.33 Cloud Anchor endpoint changes  ·  Google for Developers](https://developers.google.com/ar/develop/cloud-anchors/endpoint-changes)
- [C33 · Azure Spatial Anchors - Microsoft Lifecycle · Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
