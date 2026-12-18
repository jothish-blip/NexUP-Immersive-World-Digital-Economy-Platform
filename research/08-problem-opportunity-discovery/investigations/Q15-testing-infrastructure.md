# Q15 · Developer testing infrastructure

## Research date

13 December 2026 • P151 P07

## Key finding

Replay can deliver the right inputs while the application produces the wrong result. Test an assertion against the expected state change before investing in more device capacity.

## Objective

Identify what automated tests can decide and when physical validation still adds evidence.

## Technology landscape

GameDriver advertises Unity and Unreal workflows on Quest and SteamVR (D39). Varjo simulates selected features (D19). ARKit supports recorded input and ARCore warns of variable playback results (D41, D45). Android XR AVD excludes Unity, Godot, Unreal and OpenXR apps (RA22). Android Device Streaming partner labs provide ADB access but the reviewed page did not establish suitable headset coverage (RA23).

## Existing infrastructure

GameDriver, Meta XR Simulator, Varjo Base, mobile replay, device labs.

## Developer workflow

Run pure state assertions on commit. Replay gestures and simulated tracking loss against a fixed build. Assert that a grab fires once, release clears ownership and focus recovery restores interaction. Use bounded tolerances for poses. Reserve physical sessions for installation, perceived alignment, tracking under occlusion and sustained frame timing. Keep versioned logs and frame percentiles for release triage.

## Documented problems

The 117-developer survey dates to 2019–20 with later qualitative support (P07, D07). Meta no-code replay requests exit without judging success (P151, RA19). A process completing while a grab fails could pass a weak harness. This is a hypothetical error, not a reported outage. Runtime conformance tests target another layer (RA21). Meta also identifies physical installation checks for its glasses (RA20).

## Root cause analysis

Replay supplies stimulus while application specifies expected result.

## Existing alternatives

Existing products already automate parts of XR testing.

## Counterevidence

Already supports unattended replay.

## Recurring requirements

Consider portable application assertions and a small failure summary containing build, runtime, input fixture, expected state and measured result. Compare against ordinary CI scripts before investing in a device lab. A replay discrepancy can reflect sensor variability, app timing or a real regression.

## Potential infrastructure opportunity

Shared assertion conventions only.

## Evidence and confidence

Independent historical survey plus vendor scope documents. No replay incident asserted. High for test scope, low for commercial gap. Public records establish neither incidence rates nor willingness to pay.

## Research limitations

No head-to-head tool trial, lab headset inventory or current budget.

## NexUP implications

O1 should be compared with an ordinary assertion script. A successful process exit alone would make the comparison too weak.

## Proposed future experiment

Compare existing CI, replay with assertions and manual headset runs on identical scripted tasks with deliberate missed events and a clean control. Repeat to estimate false failures. Measure diagnosis time, maintenance and failures uniquely found by hardware. Stop if the existing harness covers them economically.

## Search method

Reviewed earlier NexUP evidence alongside public web and issue searches. Selected product-specific descriptions with identifiable boundaries or reproducible steps. Excluded generic roadmaps and unsupported prevalence claims. Counted each issue with replies and linked fixes once. Documentation from one provider counts as a single source family. Indexed passages support only the described features. No product tests were run.

- `site:developers.meta.com Quest automated testing simulator device farm XR testing`
- `site:github.com OpenXR conformance tests automated manual interaction runtime`
- `site:developer.android.com Android XR emulator limitations testing physical hardware OpenXR`
- `site:developer.android.com Android Device Streaming XR devices Galaxy XR test cloud`
- `site:developer.samsung.com XR remote test lab galaxy XR headset support`
- `"OpenXR" "automated testing" in:title,body`

## References

- [RA19 · Meta XR Simulator No-Code Automation Testing](https://developers.meta.com/vr/documentation/native/xrsim-native-automated-testing/)
- [RA20 · Test your app for Meta VR Glasses](https://developers.meta.com/vr/essentials/test-your-app/)
- [RA21 · GitHub - KhronosGroup/OpenXR-CTS: Conformance test suite for OpenXR · GitHub](https://github.com/KhronosGroup/OpenXR-CTS)
- [RA22 · Create virtual devices for XR headsets and XR glasses](https://developer.android.com/develop/xr/jetpack-xr-sdk/run/create-avds/xr-headsets-glasses)
- [RA23 · Android Device Streaming, powered by Firebase  |  Android Studio  |  Android Developers](https://developer.android.com/studio/run/android-device-streaming)
- [D07 · XR application development in the 21st century: a survey spanning two decades of XR developers, applications, and challenges](https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2026.1769463/full)
- [D19 · Developer tools in Varjo Base | Varjo for developers](https://developer.varjo.com/docs/get-started/developer-tools-in-varjo-base)
- [D39 · Pricing](https://www2.gamedriver.io/en-us/pricing)
- [D41 · Recording and Replaying AR Session Data | Apple Developer Documentation](https://developer.apple.com/documentation/arkit/recording-and-replaying-ar-session-data)
- [D45 · Record and play back an AR session on Android](https://developers.google.com/ar/develop/java/recording-and-playback/developer-guide)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
