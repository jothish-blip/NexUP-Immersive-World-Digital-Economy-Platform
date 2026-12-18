# Q09 · Cross-device interoperability

## Research date

13 December 2026 • P091 P06 P09

## Key finding

Two historical reports show that a recognized controller profile can still leave an essential action unusable. Check action reachability and range on supported devices before considering a common input layer.

## Objective

Distinguish control errors a release check could catch from unavailable hardware features.

## Technology landscape

OpenXR actions express intent and suggested bindings target interaction profiles (RA03). Host choice still matters. PS VR2 on PC lacks eye tracking on the documented route (A07). Android XR permissions add a separate eligibility check (B33). Runtime CTS and a mobile emulator have narrower scopes than application release testing (RA21–22).

## Existing infrastructure

OpenXR profiles, corrected engine defaults, vendor feature gates.

## Developer workflow

Build a supported matrix by headset, host OS, runtime, SDK, firmware, transport, controller and permission state. Classify each action as essential or optional and define a fallback. Test neutral, partial and full squeeze, handedness, rebind and focus return. Check unsupported extensions for graceful degradation before release.

## Documented problems

Godot mapped Vive Focus 3 squeeze to click, losing partial pressure. A maintainer identified the value path. A separate Odyssey WMR user reported missing actions in LCVR and profile work followed (RA04–05). Both P091 threads closed. The first case concerns type and range, the second reachability. Inverted controllers after updates (P09, D09) and linked body tracking (P06, D06) justify version capture but are different failures.

## Root cause analysis

Incorrect squeeze path confirmed in discussion. Other report cites missing bindings.

## Existing alternatives

Profile corrections exist and device restrictions cannot be fixed by remapping.

## Counterevidence

Existing profile updates target issue.

## Recurring requirements

Check whether declared mandatory actions are actually reachable and have the intended value range. A static binding check can find missing paths. It cannot establish pose orientation or runtime overrides. Test changed combinations on hardware and keep unsupported features out of the defect count.

## Potential infrastructure opportunity

Regression tests per action and profile.

## Evidence and confidence

Separate Vive and WMR user reports plus distinct vendor issues. Medium for repeated mapping risk. Public records establish neither incidence rates nor willingness to pay.

## Research limitations

No denominator or support cost, historical WMR platform.

## NexUP implications

O1 should include one control with a physically unavailable action so a compatibility gate can distinguish unsupported from broken.

## Proposed future experiment

Compare built-in action maps and a profile audit on two supported controllers with one intentionally missing binding and one incorrect type. Measure catches before device testing, false positives and upkeep across an upgrade. Stop if default tooling catches both.

## Search method

Reviewed earlier NexUP evidence alongside public web and issue searches. Selected product-specific descriptions with identifiable boundaries or reproducible steps. Excluded generic roadmaps and unsupported prevalence claims. Counted each issue with replies and linked fixes once. Documentation from one provider counts as a single source family. Indexed passages support only the described features. No product tests were run.

- `site:github.com KhronosGroup openxr input interaction profiles binding differences runtime controller issue`
- `site:developer.android.com Android XR emulator limitations testing physical hardware OpenXR`
- `site:github.com OpenXR conformance tests automated manual interaction runtime`
- `"OpenXR" "binding" "controller" in:title created:>2024-01-01`

## References

- [RA03 · OpenXR-Docs/specification/sources/chapters/input.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/input.adoc)
- [RA04 · OpenXR Action Map does not have correct bindings for Vive Focus 3 controller](https://github.com/godotengine/godot/issues/109506)
- [RA05 · Lack of Thumbstick Deadzones in WMR OpenXR, lack of proper WMR Controller bindings](https://github.com/DaXcess/LCVR/issues/39)
- [RA21 · GitHub - KhronosGroup/OpenXR-CTS: Conformance test suite for OpenXR · GitHub](https://github.com/KhronosGroup/OpenXR-CTS)
- [RA22 · Create virtual devices for XR headsets and XR glasses](https://developer.android.com/develop/xr/jetpack-xr-sdk/run/create-avds/xr-headsets-glasses)
- [D06 · Quest Pro body tracking over Link broken on Quest OS v2.3 (works on v2.1.1034) · Issue #136 · oculus-samples/Unity-Movement](https://github.com/oculus-samples/Unity-Movement/issues/136)
- [D09 · Unity Issue Tracker - XR Interaction Toolkit XR Controllers are inverted by Y-axis when using Meta Quest 3 with OpenXR Plugin](https://issuetracker.unity3d.com/issues/xr-interaction-toolkit-xr-controllers-are-inverted-by-y-axis-when-using-meta-quest-3-with-openxr-plugin)
- [A07 · Differences between PS VR2 on PC and on PS5 console](https://www.playstation.com/en-us/support/hardware/ps-vr2-console-pc-difference/)
- [B33 · Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
