# Workflow checks

Historical analytical prompts keyed to Q identifiers in the [register](../00-program-foundation/repository-migration-register.csv). These prompts do not establish demand or priority.

## Q01 · Spatial application runtimes

Record the selected loader, runtime and graphics backend. Enumerate extensions, query system support and check permission before initializing optional features. Create spaces and actions. While running, continue required frame work when visible, gate interaction on focus, invalidate old poses after reference-space changes and record the first valid post-resume input (B17, RA02–03).

## Q02 — Spatial databases

For a room query, select tenant and map revision first. Compose parent transforms into one metric frame, then filter candidates and verify exact distance. Keep source coordinates, units, axis convention, transform revision and object ID so a migration can be checked. Recompute dependent positions when a parent changes.

## Q03 — Spatial state persistence

Load an immutable copy, identify the writer version, convert fields, resolve stable object and parent IDs, then replay changes after the snapshot revision. Recheck current authorization and map validity before revealing content. Record the last acknowledged revision separately from pending local edits.

## Q04 — Spatial anchor recovery

Record logical object ID, provider, app scope, creation and expiry, grant, map revision and last verified pose. On a replacement device, retrieve authorized references, check lifetime, attempt lookup, guide scanning and verify placement. If re-registration is necessary, preserve the superseded binding for audit.

## Q05 — Spatial localization

Capture a reference view and task-specific landmarks. On return, inspect tracking state, guide users toward overlapping views and compare the proposed transform with landmarks withheld from alignment. For shared use, compare both devices against the same room reference.

## Q06 · Spatial identity

At enrollment distinguish organizational membership from a personal account. Issue a guest session with limited rights. Before saving an object, link it to a durable owner and record entitlement provenance separately from its pose. On cross-device return, restore grants only after identity proof. On migration reconcile conflicts explicitly and end local sessions at handoff.

## Q07 · Spatial permissions

A room owner delegates a timed role. Check tenant and object on admission and again when committing an edit. At expiry, hide stale local previews and quarantine pending work until reauthorization. A second device needs a fresh check. For a disconnected client choose explicitly between no sensitive offline copy and bounded stale access.

## Q08 · Spatial data portability

For a shared room, inventory geometry and transforms, coordinate units, origin, anchor identifier and expiry, stable object IDs, metadata types, behaviors, owner, grants and revision. Export a scene and a separate state record. Resolve the anchor in the target context and recheck grants before applying state. A numeric transform alone cannot identify the same physical room.

## Q09 · Cross-device interoperability

Build a supported matrix by headset, host OS, runtime, SDK, firmware, transport, controller and permission state. Classify each action as essential or optional and define a fallback. Test neutral, partial and full squeeze, handedness, rebind and focus return. Check unsupported extensions for graceful degradation before release.

## Q10 · Cross-engine interoperability

Port a training prop in layers. Compare mesh, UVs, transforms and textures first. Map logical action names onto runtime bindings and select the engine plugin and graphics backend (B15, C03). Recreate collision layers, constraints, grab callbacks and authority rules in each engine. Compare observable behavior such as release position and event order. Identical mesh coordinates give no guarantee of identical solver steps.

## Q11 · Spatial asset pipelines

Retain source revision, redistribution terms, attribution and dependency hashes. Export a baseline with known mesh counts and animated material values. Compare optimized variants after simplification, Draco and texture compression. Validate each file, pin decoder and importer versions and deliver content with its dependency manifest. Test cold loading, decoded memory and playback on the target build. Unity editor success can conceal omitted player shader variants (RA11).

## Q12 — Multiplayer networking

Sample head and hands against a shared origin revision. Sequence poses separately from durable grab or release decisions. Predict local grip, interpolate buffered remote poses, then reconcile a rejected claim. After reconnect, restore the current ownership revision before consuming old motion.

## Q13 — Real-time collaboration

Join at a known project or scene revision. Authenticate membership and establish the shared origin. Request edit authority, display pending moves, then record the accepted revision. On reconnect, recheck permissions, reload that revision and reconcile unsent changes before placement.

## Q14 — Spatial application observability

Start with build, runtime and a short-lived incident identifier. Align local monotonic intervals with service spans using explicit uncertainty. Compare tracking validity transitions, frame intervals, network age and crash events. Mark unavailable counters separately from measured zero.

## Q15 · Developer testing infrastructure

Run pure state assertions on commit. Replay gestures and simulated tracking loss against a fixed build. Assert that a grab fires once, release clears ownership and focus recovery restores interaction. Use bounded tolerances for poses. Reserve physical sessions for installation, perceived alignment, tracking under occlusion and sustained frame timing. Keep versioned logs and frame percentiles for release triage.

## Q16 — Application deployment

Build a signed artifact with package identifier and environment reference. Obtain required channel approval. Assign a pilot group, verify actual installed build, launch, content availability and configuration, then expand. On failure stop promotion and check local data compatibility before retargeting.

## Q17 — Infrastructure migration

Inventory supported client versions, identities, grants, scene state, provider bindings and site manifests. Map old identities and verify permissions on the target. Reconcile record counts and world transforms, test representative returns and retain rollback only while the prior service is available.

## Q18 · Spatial privacy

For a room scan, map images, derivatives and bystander exposure. For hand, gaze, voice and movement streams record purpose, recipient, granularity, retention and deletion owner. Prefer local processing where sufficient. Ask what leaves through analytics after a crash. Review behavioral and biometric inference separately from explicit identifiers. Compare the SDK inventory with the user notice after updates.

## Q19 · Spatial security

Review the build dependency inventory and update owner, authenticated transport, secret management, encrypted spatial storage, API roles and tenant boundaries. Log decision IDs with short retention instead of room geometry. Separate moderation and escalation for voice, avatars and shared edits. Request evidence of backup isolation, access review and incident ownership for enterprise use.

## Q20 · Spatial AI

Capture authorized frames and poses with timestamps. Keep device, transform, class vocabulary and model version attached through preprocessing. Compare on-device inference with remote processing only after assessing latency, bandwidth and exposure. Fuse speech with scene context cautiously. Ask the user before acting on ambiguous references or stale object state.

## Q21 — Simulation infrastructure

Pin scene, controller, assets, solver, step, renderer, driver, seed and sensor cadence. Record inputs by simulation tick. Compare state before rendered observations and compare observations before learned actions. Preserve policy and preprocessing versions when deploying a robot controller.

## Q22 — Cloud and edge orchestration

Filter regions by permitted data location and compatible capacity. Compare measured path quality, queue wait and cold start. Allocate a session, check first usable frame, monitor quality and release idle capacity. Reconnecting elsewhere requires recoverable state and new path measurements.
