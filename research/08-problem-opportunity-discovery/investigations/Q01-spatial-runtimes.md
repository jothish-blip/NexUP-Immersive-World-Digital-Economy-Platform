# Q01 · Spatial application runtimes

## Research date

13 December 2026 • P011 P06 P11 P12

## Key finding

Timing matters for diagnosis. A failure before a session starts, a loss of controller focus and a frame cap demand different evidence even if a user reports a frozen headset.

## Objective

Determine which execution failures require more than engine callbacks and provider logs.

## Technology landscape

OpenXR exposes actions and session states. Unreal plugin selection can change the active route (B15). Android XR restricts specific export features by permission (B33). Proprietary features such as body tracking on a linked headset introduce another version pair (D06).

## Existing infrastructure

Godot session signals, Unreal plugin selection and vendor logs.

## Developer workflow

Record the selected loader, runtime and graphics backend. Enumerate extensions, query system support and check permission before initializing optional features. Create spaces and actions. While running, continue required frame work when visible, gate interaction on focus, invalidate old poses after reference-space changes and record the first valid post-resume input (B17, RA02–03).

## Documented problems

P011 on Quest 3 kept head tracking while both controllers froze after sleep or a switch. The maintainer suspected focus and closed without confirmation (RA01). A similar symptom cannot establish that Link body tracking version differences (P06) share this cause. P12 instead failed during system query before usable input. Disabling eye-tracked foveation was a suggestion only (D32). P11 illustrates a different confounder, secondary-window V-sync (D31).

## Root cause analysis

Unknown. Focus suspected.

## Existing alternatives

Existing lifecycle events already distinguish lost focus from a running frame loop.

## Counterevidence

Maintainer reported no similar cases.

## Recurring requirements

Capture the last successful stage, process holding focus, state transitions, extension decisions and validity flags without raw pose streams. This would separate initialization, application scheduling and input eligibility. A wrapper cannot grant permission or repair a runtime.

## Potential infrastructure opportunity

Trace lifecycle before blaming runtime.

## Evidence and confidence

Standalone editor, vendor stack and startup reports have different triggers. Medium for symptoms, low for a shared cause. Public records establish neither incidence rates nor willingness to pay.

## Research limitations

No cross-runtime reproduction or measured diagnosis time.

## NexUP implications

O1 must permit an unknown cause. A timestamp is useful even if a vendor event cannot be observed.

## Proposed future experiment

Compare native logs with a time-ordered event summary for sleep, denied optional feature, editor focus and a second window. Blind maintainers to the trigger and score layer attribution, false alarms and time. Drop if native logs perform equally well.

## Search method

Reviewed earlier NexUP evidence alongside public web and issue searches. Selected product-specific descriptions with identifiable boundaries or reproducible steps. Excluded generic roadmaps and unsupported prevalence claims. Counted each issue with replies and linked fixes once. Documentation from one provider counts as a single source family. Indexed passages support only the described features. No product tests were run.

- `site:github.com/godotengine/godot/issues OpenXR resume headset focus crash`
- `site:issuetracker.unity3d.com OpenXR resume Quest application after pause crash`
- `site:github.com KhronosGroup openxr input interaction profiles binding differences runtime controller issue`
- `site:docs.godotengine.org openxr session focused visible stopping recenter`
- `repo:godotengine/godot "openxr" "resume"`

## References

- [RA01 · Godot XR tools XRcontroller3D issue](https://github.com/godotengine/godot/issues/121600)
- [RA02 · OpenXRInterface — Godot Engine (4.7) documentation in English](https://docs.godotengine.org/en/4.7/classes/class_openxrinterface.html)
- [RA03 · OpenXR-Docs/specification/sources/chapters/input.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/input.adoc)
- [B15 · OpenXR Prerequisites in Unreal Engine | Unreal Engine 5.9 Documentation | Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/openxr-prerequisites-in-unreal-engine?lang=en-US)
- [B17 · OpenXR-Docs/specification/sources/chapters/session.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/session.adoc)
- [B33 · Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)
- [D06 · Quest Pro body tracking over Link broken on Quest OS v2.3 (works on v2.1.1034) · Issue #136 · oculus-samples/Unity-Movement](https://github.com/oculus-samples/Unity-Movement/issues/136)
- [D31 · Godot drops frames using OpenXR with Vulkan on Wayland when at least one non embedded subwindow is open at application launch · Issue #120089 · godotengine/godot · GitHub](https://github.com/godotengine/godot/issues/120089)
- [D32 · PICO 4 Ultra: SIGSEGV inside PICO's XRRuntime on the first system query (xrGetSystem / xrGetSystemProperties) · Issue #525 · GodotVR/godot_openxr_vendors · GitHub](https://github.com/GodotVR/godot_openxr_vendors/issues/525)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
