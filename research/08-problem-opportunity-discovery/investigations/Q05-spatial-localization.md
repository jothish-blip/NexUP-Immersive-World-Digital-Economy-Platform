# Q05 — Spatial localization

## Research objectives

Separate device and environment constraints from opportunities to recognize a bad return. Determine whether a single false-alignment tolerance can be justified.

## Research date

13 December 2026

## Search methodology

Public desk review. Compared the reported outcome with documentation and looked for successful alternatives. The searches below are reproducible starting points. No runtime tests or interviews were conducted.

- `site:developer.apple.com forums arworldmap relocalization fail room ARKit next day`
- `augmented reality relocalization ARKit ARCore persistent measurement drift environments smartphone comparative study`
- `site:stackoverflow.com ARWorldMap ARKit relocalization never completes room`
- `site:github.com google-ar arcore resolve cloud anchors incorrect position anchors not tracking issue`

## Current technology landscape

Visual and inertial measurements estimate motion (A28). Simultaneous localization and mapping updates the device pose and map together. A visual positioning service can compare camera observations with a previously mapped place (D30).

## Existing infrastructure

Apple describes relocalization against earlier observations and feature loss under poor light (RB08). ARCore explains that independently anchored objects can shift relative to one another (C27). ARKit collaboration also needs visual overlap (B28).

## Developer workflow

Capture a reference view and task-specific landmarks. On return, inspect tracking state, guide users toward overlapping views and compare the proposed transform with landmarks withheld from alignment. For shared use, compare both devices against the same room reference.

## Documented developer problems

P051 · Apple documents the possibility of indefinite relocalization. P041 · One Android developer reported a pose change after moving during suspension, even with tracking indicated in the log (RB10). Neither provides an incidence estimate.

## Existing alternatives

Use native relocalization guidance, nearby related anchors, mapped VPS locations or a deliberate marker check where the site permits. If there is insufficient evidence, show an unplaced list and request a new observation.

## Recurring technical requirements

Record translation, rotation, time to recover, tracking state and task outcome. A false acceptance means declaring success outside the task tolerance. A denied return and a slow correct return have different consequences.

## Root cause analysis

Dim lighting and blank surfaces reduce useful features. A changed room can remove overlap. Similar-looking regions could permit a wrong match. This last mechanism is a hypothesis here. Software cannot recreate missing sensor information.

## Potential infrastructure opportunities

A diagnostic comparison of tracking transitions and independent placement checks might reveal when guidance helps. Keep an unknown outcome for cases with no independent reference.

## Evidence and confidence

Scargill et al. report mean walk-away-and-return drift of 3.4 cm on a Nokia 7.1 with ARCore 1.23 and 25.1 cm on an iPhone 11 with ARKit 4 (RB07). High confidence for those combinations. The independent Android report concerns a different task.

## Counterevidence

Performance depended on action and device. The smaller reported mean might already suffice for coarse placement. The study does not justify ranking current platforms.

## Research limitations

Historical phone results cannot isolate sensor from software contributions. Drift is distinct from wrong-room acceptance. No general task threshold or commercial loss follows.

## Relevant NexUP implications

Have Q04 record a verified placement separately from successful resolution. Shared sessions should expose a peer whose frame is uncertain even when state versions agree.

## Proposed future experiments

Later specify tolerances with task owners before trials. Compare unchanged, dimmed and rearranged rooms across devices. Include a similar but incorrect room. Measure false acceptance against surveyed landmarks, rejection rate and time with and without guidance. Reject guidance that improves speed by admitting more wrong poses.

## Key findings

Independent measurement establishes variable drift. The value of additional software depends on task-specific error and recovery outcomes.

## References

- [A28 · Fundamental concepts  ·  ARCore  ·  Google for Developers](https://developers.google.com/ar/develop/fundamentals)
- [C27 · Working with Anchors  ·  ARCore  ·  Google for Developers](https://developers.google.com/ar/develop/anchors)
- [D30 · Visual Positioning System (VPS) · Niantic Spatial Platform](https://www.nianticspatial.com/docs/nsdk/features/lightship_vps/)
- [RB07 · Here To Stay: A Quantitative Comparison of Virtual Object Stability in Markerless Mobile AR](https://conferences.computer.org/cpsiot/pdfs/CPHS2022-44yrtRTQlxFcDUCAjHpyYb/820300a024/820300a024.pdf#page=5)
- [RB08 · Managing Session Life Cycle and Tracking Quality · Apple Developer Documentation](https://developer.apple.com/documentation/ARKit/managing-session-life-cycle-and-tracking-quality)
- [RB10 · anchor created with ResolveAnchorOnTerrainAsync loses tracking after app in background · Issue #142 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/142)
- [B28 · Creating a collaborative session · Apple Developer Documentation](https://developer.apple.com/documentation/ARKit/creating-a-collaborative-session)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
