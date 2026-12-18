# Q19 · Spatial security

## Research date

13 December 2026 · P191

## Research objective

Where do responsibility gaps arise across providers?

## Key findings

Trust in a device leaves object ownership undecided.

## Technology landscape

App provenance, device trust, account authentication and object authorization answer different questions. Play verdicts provide input to backend decisions. A sensor permission governs collection. Vivox muting addresses one communication channel. PostgreSQL row policies address persisted records. No single signal covers them all.

## Existing infrastructure

RE09, RE08, RE10, RE07 and C25 describe distinct checks. RE04 adds an example of managed session reset.

## Developer workflow

Review the build dependency inventory and update owner, authenticated transport, secret management, encrypted spatial storage, API roles and tenant boundaries. Log decision IDs with short retention instead of room geometry. Separate moderation and escalation for voice, avatars and shared edits. Request evidence of backup isolation, access review and incident ownership for enterprise use.

## P191 · Device integrity does not establish room membership

A recognized build, OS sensor grant, moderator action and object write permission address different subjects. A valid client can still lack a current role. No new exploit or customer incident is asserted. Separate evidence is needed for each authorization decision. Severity judgment — high for cross-tenant writes.

## Root cause analysis

Signal scope differs from resource policy.

## Existing alternatives

Tenant-scoped rules and app policy. Restrict mutable actions to connected, authorized sessions. Conventional controls available. Trust and voice choices vary by provider.

## Recurring technical requirements

Maintain a separate decision record for each actor, resource and action as devices and participants change.

## Evidence and confidence

The Firestore thread concerns session handling and is counted only under Q07. No independent spatial security failure series or procurement control gap was verified. Shared physical context increases consequences, but ordinary identity and storage safeguards still apply. High scope, low unmet need. No independent public developer cases counted for this record.

## Research limitations

Empirical studies and capability descriptions are recorded separately. Population incidence and financial impact unknown.

## Counterevidence

Role engines, row policies and moderation controls exist.

## Potential infrastructure opportunity

A shared checklist could expose missing decisions. Ask for examples that survive standard controls.

## NexUP implications

Do not pursue a proprietary trust service.

## Proposed future experiment

A future paper exercise could map synthetic user changes and revoked roles to expected audit records. No live system testing is proposed.

## Search and selection

Retained public technical cases, provider boundaries and relevant comparative evidence. Excluded speculative harms and duplicate replies. Adjacent mobile and web evidence requires separate XR replication. No live testing.

- `site:developer.android.com play integrity overview backend signals app integrity limitations`
- `site:developer.android.com XR spatial permissions runtime hand tracking eye tracking Android XR`
- `site:docs.unity.com vivox moderation evidence mute block voice safety`
- `site:developer.apple.com visionOS enterprise shared device sign out user API guest mode`
- `site:github.com firebase firestore cached data logout persistence user question`

## References

- RE09 · [Overview of the Play Integrity API  |  Android Developers](https://developer.android.com/google/play/integrity/overview)
- RE08 · [Get started with OpenXR for Android XR  |  Android XR for OpenXR  |  Android Developers](https://developer.android.com/develop/xr/openxr/get-started)
- RE10 · [Muting • Vivox Core SDK • Unity Docs](https://docs.unity.com/en-us/vivox-core/developer-guide/muting)
- RE07 · [Conditional Relationship Tuples for OpenFGA | OpenFGA](https://openfga.dev/blog/conditional-tuples-announcement)
- C25 · [PostgreSQL: Documentation: 19: 5.10. Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- RE04 · [What’s new in Apple device management and identity - WWDC25 - Videos - Apple Developer](https://developer.apple.com/videos/play/wwdc2025/258/)
- RE25 · [How to make clearIndexedDbPersistence more secure across user sessions? · firebase firebase-js-sdk · Discussion #6411 · GitHub](https://github.com/firebase/firebase-js-sdk/discussions/6411)

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
