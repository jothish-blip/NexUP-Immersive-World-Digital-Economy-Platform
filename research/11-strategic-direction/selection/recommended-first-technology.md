# NexEngine · required property check

**Asset Property Check** is the working name. An optional local check would compare a creator’s required object property with what two applications actually read from the same delivered 3D asset.

## One concrete job

A training studio uses a tag called lessonStep to connect a 3D object to step 4. A technical artist exports the object. The geometry looks right in both previews. If one application receives no tag, the lesson may never advance. This is an illustration. It has not been reported by a participating team.

Today an artist can inspect export settings and the file, run a format validator, open a viewer and ask engineers to inspect each loaded object. A script in each application can perform the exact same check. The potential burden is keeping the expectation, object selection and explanation consistent after repeated changes. Where the scripts already share a configuration, saving effort is less likely.

## What a developer would do

1. Identify one stable, unambiguous object and the exact property name, type and expected value before checking the export.
2. Supply a permitted local glTF file, that declaration and the two supported reader versions. Use synthetic or expressly permitted non-sensitive values.
3. Check the source and the two loaded objects. Return a small local report with match, mismatch, intentional conversion, unsupported or error, the affected stage and a reason. If the source is already missing the tag, report that fact without blaming the importer. If object identity is ambiguous, withhold a pass.
4. Correct the authoring or target configuration outside the check and repeat. Export or remove the report. The application keeps its own data and release decision.

Use existing loaders, the Khronos validator, ordinary scripts and local files. NexUP would need to develop only the shared requirement format, safe mapping to each reader and consistent explanation of differences. No asset repair, visible animation guarantee, remote service, game runtime, device positioning or permanent account is included.

## Why the scope is smaller than the earlier proposal

The prior X01 property, UV and translation cases remain a calibration suite. Only the required object property is proposed for a new developer-facing workflow. A timing gain from unrelated controls cannot qualify the property check. The [revised specification](../phase-07-specification/proof-of-concept-charter.md) also requires real permitted examples, baseline parity and critical error controls.

Existing headless readers can inspect synthetic values on the M5. X01 found all 24 altered imports and zero clean alerts. It did not measure independent diagnosis time, confirm real importer defects or compare with equally informed scripts. Do not budget a service on that evidence. Plan a maximum of 80 founder hours and USD 300 nonlabor for discovery only if separately approved. The later proof estimate of 180 hours plus USD 700 nonlabor is a planning reference requiring a new decision and estimate.

## What must be earned

The user is an artist or tools engineer. A producer or delivery lead may own rework costs. Require recurring residual incidents, independent diagnosis and at least 20% lower ten-delivery labor with equivalent correctness before recommending engineering investment. Reject parity or a problem removed by normal configuration. No buyer, adoption or saving has been validated.

This could inform NexEngine authoring only after two unaided teams reuse the mapping. NexNodes would become relevant only if customers separately need accepted revisions across sessions and existing storage is inadequate. NexWorld might later use reliable interaction labels. NexHousing might use stable references for private arrangements after independent privacy and identity checks. Each first-party experience still needs its own user case. [Original vision](../../09-commercial-validation/strategic-reconciliation/original-website-vision.md) · [Selection evidence](foundational-technology-selection.md).
