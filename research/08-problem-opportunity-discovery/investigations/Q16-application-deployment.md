# Q16 — Application deployment

## Research objectives

Separate ordinary release engineering from the last steps required to make a shared headset usable.

## Research date

13 December 2026

## Search methodology

Checked APK rules and troubleshooting against a solved upload thread, release notes, a university lending program and a public contract listing. Excluded unrelated procurement search results. Exact queries appear in the discovery coverage register.

## Current technology landscape

An engine export produces a package [B16]. Publishing, enterprise assignment, installation and readiness are separate states. Store review can delay publication independently of device connectivity. Managed devices add enrollment and kiosk constraints.

## Existing infrastructure

ArborXR documents key continuity and increasing versionCode [RC08]. A named channel can target a version by group [RC09]. The prior Starter listing of USD 7 per device per month billed annually [D20] is an offer. MSU terms are unknown.

## Developer workflow

Build a signed artifact with package identifier and environment reference. Obtain required channel approval. Assign a pilot group, verify actual installed build, launch, content availability and configuration, then expand. On failure stop promotion and check local data compatibility before retargeting.

## Documented developer problems

**P161 · Uploader utility failed to install** (A B C). MQDH CLI setup stalled before upload. Reporter restored utility. No wider fix confirmed. [RC07]

**P162 · Stale headset deployment status** (B C). Portal missing or delayed status. Verify status freshness. No independent rate. [RC10]

The upload failure occurred before version validation [RC07]. The separate vendor report concerns delayed device status under memory pressure [RC10]. Treat these as different stages even when the dashboard symptom is an incomplete release.

## Existing alternatives

Use platform distribution for public builds and managed channels for curated fleets. MSU describes preloaded content with no borrower phone pairing on the managed units [RC12]. That operational outcome already has an incumbent.

## Recurring technical requirements

Record intended version, installed version, last check-in, environment, kiosk launch outcome and offline content revision. Distinguish pending devices from failed ones and restore prior content independently of the APK.

## Root cause analysis

A stale portal observation cannot establish a failed installation. A successful downgrade can still encounter newer data. The latter is a compatibility risk to test, with no observed data-loss case here.

## Potential infrastructure opportunities

Assess release verification spanning application, content and tracking readiness only where operators still perform repeated manual checks after fleet management.

## Evidence and confidence

MSU describes eight managed Quest 2 loan devices [RC12]. Texas lists ArborXR under DIR-CPO-6126 [RC11]. Neither establishes spend for an added service. High confidence in named deployment and documented controls, low in residual demand.

## Counterevidence

ArborXR already supports per-group targeting and downgrade [RC09]. The vendor records fixes for late status and stuck migration [RC10]. Both weaken a replacement case.

## Research limitations

No invoice, contract drawdown, rollout failure rate or comparable visionOS estate. Provider changelog entries lack independent verification.

## Relevant NexUP implications

Avoid a second distribution service. Examine the boundary with Q14 and ask whether headset-specific launch checks change a release decision.

## Proposed future experiment

Proposed only. Stage a pilot with one offline unit, one stale content pack and one incompatible configuration. Compare portal-only triage with a launch receipt. Measure false-ready rate, operator minutes and recovery after retargeting. Stop if existing checks suffice.

## Key findings

Deployment has evidence of adoption. The incremental value of another verification layer remains unknown.

## References

- RC07 [Error uploading app via MQDH ("Installing CLI...") | Meta Community Forums - 1180449](https://communityforums.atmeta.com/discussions/dev-quest/error-uploading-app-via-mqdh-installing-cli-/1180449)
- RC08 [Version Management | ArborXR Help Center](https://help.arborxr.com/en/articles/9523013-version-management)
- RC09 [Release Channels | ArborXR Help Center](https://help.arborxr.com/en/articles/8562905-release-channels)
- RC10 [Client App Changelog | ArborXR Help Center](https://help.arborxr.com/en/articles/6333250-client-app-changelog)
- RC11 [DIR-CPO-6126 | Texas Department of Information Resources](https://dir.texas.gov/contracts/dir-cpo-6126)
- RC12 [Lending Technology | Digital Scholarship Lab | MSU Libraries](https://lib.msu.edu/dsl/lending-technology)
- D20 [ArborXR Pricing: XR Device Management Plans](https://arborxr.com/pricing)
- B16 [Deploying to Android — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
