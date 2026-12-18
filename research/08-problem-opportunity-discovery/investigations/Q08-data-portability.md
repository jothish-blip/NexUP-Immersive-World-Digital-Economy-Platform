# Q08 · Spatial data portability

## Research date

13 December 2026 • P081

## Key finding

Two independent reports show loss of custom fields on different transfer steps. The strongest next question is whether a small check on required fields saves more time than an application-specific conversion script.

## Objective

Identify which information survives a move between applications and which requires a provider or an application-specific reader.

## Technology landscape

OpenUSD composes layers, subject to target coverage (C06, C48). A glTF scene can carry object properties through configured hooks (RA08). ARKit saves mapping state for later relocalization (RA09). Cloud Anchors return service IDs (C44, B07). OpenXR persistence scopes and Android XR export permission describe additional boundaries (B29, B33).

## Existing infrastructure

OpenUSD layers, glTF extras, local maps and hosted IDs.

## Developer workflow

For a shared room, inventory geometry and transforms, coordinate units, origin, anchor identifier and expiry, stable object IDs, metadata types, behaviors, owner, grants and revision. Export a scene and a separate state record. Resolve the anchor in the target context and recheck grants before applying state. A numeric transform alone cannot identify the same physical room.

## Documented problems

Godot proposal #6751 describes omitted level properties during export. Blender #2581 reports that exported animation extras disappeared on import in 4.4.3. One animation could historically become several actions, complicating where the properties belonged (RA06–07). These independent cases support P081 at the field level. Neither demonstrates ownership or anchor loss. The Godot import option operates in the opposite direction.

## Root cause analysis

Blender action multiplicity per maintainer. Godot cause unknown.

## Existing alternatives

Hosted visual resolution already crosses Android and iOS within one service.

## Counterevidence

Godot supports custom properties on a configured import route.

## Recurring requirements

Provide a comparison of fields known to be copied, transformed, omitted or inaccessible. Require explicit handling of one-to-many mappings. Treat unsupported access rules as a reason to withhold publication. App-specific sidecars may already suffice. A universal map converter lacks evidence.

## Potential infrastructure opportunity

Compare mandatory fields across hops.

## Evidence and confidence

Two tool-specific field losses. Anchor paths documented separately. Medium for historical loss, low for market need. Public records establish neither incidence rates nor willingness to pay.

## Research limitations

No observed cross-provider map migration or rights-loss incident.

## NexUP implications

O6 can start with named, authorized fields. A lost field does not demonstrate lost legal ownership.

## Proposed future experiment

Round-trip an authored room with typed animation extras, two objects sharing a mesh and a revoked edit grant. Compare fields by ID and world pose only after independent alignment. Score omissions, accidental grants and manual corrections against a sidecar script. Reject generic tooling if only application-specific policies remain.

## Search method

Reviewed earlier NexUP evidence alongside public web and issue searches. Selected product-specific descriptions with identifiable boundaries or reproducible steps. Excluded generic roadmaps and unsupported prevalence claims. Counted each issue with replies and linked fixes once. Documentation from one provider counts as a single source family. Indexed passages support only the described features. No product tests were run.

- `site:developer.apple.com ARWorldMap save relocalization mapping status`
- `site:developers.google.com cloud anchors cross platform resolve id project`
- `site:github.com glTF extras missing on export Godot blender metadata properties issue`

## References

- [RA06 · Preserve properties when using gltf exporter](https://github.com/godotengine/godot-proposals/issues/6751)
- [RA07 · Extras not imported for animations through gltf2](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2581)
- [RA08 · Import configuration — Godot Engine (latest) documentation in English](https://docs.godotengine.org/en/latest/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html)
- [RA09 · Saving and loading world data](https://developer.apple.com/documentation/arkit/saving-and-loading-world-data)
- [C44 · Cloud Anchors allow different users to share AR experiences  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/cloud-anchors)
- [B07 · Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- [B29 · The OpenXR 1.1.65 Specification (with all ratified extensions)](https://registry.khronos.org/OpenXR/specs/1.1-khr/pdf/xrspec.pdf#page=742)
- [B33 · Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)
- [C06 · Introduction to USD — Universal Scene Description 26.11 documentation](https://openusd.org/release/intro.html)
- [C48 · Universal Scene Description - Blender 5.0 Manual](https://docs.blender.org/manual/en/5.0/files/import_export/usd.html)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
