# Q07 · Spatial permissions

## Research date

13 December 2026 · P071

## Research objective

When does revocation propagate offline?

## Key findings

Cached content can survive beyond a valid online role.

## Technology landscape

Use separate decisions for device sensing, tenant entry, room roles and individual resources. A grant inherited from a room could be conditional on membership and time. Physical presence is an uncertain attribute, especially after relocalization. A zone boundary alone cannot establish ownership.

## Existing infrastructure

RE07 handles conditional access. RE06 describes the cache boundary queried in RE25. RE03 and RE08 cover account change and runtime permissions.

## Developer workflow

A room owner delegates a timed role. Check tenant and object on admission and again when committing an edit. At expiry, hide stale local previews and quarantine pending work until reauthorization. A second device needs a fresh check. For a disconnected client choose explicitly between no sensitive offline copy and bounded stale access.

## P071 · Revocation and local copies advance separately

A web developer asks how to separate users of a persistent Firestore cache. A permission change at the server does not establish erasure of previously synchronized content. No headset disclosure was reported. Must reconcile queued edits, local previews and account changes. Severity judgment — high if sensitive.

## Root cause analysis

A local copy has a different lifecycle from an online authorization check.

## Existing alternatives

Disable disk persistence for sensitive sessions. Restrict offline access to expendable content. Configuration mitigates exposure. Offline work becomes limited.

## Recurring technical requirements

Compare the authorized revision with each local copy and pending write on reconnect.

## Evidence and confidence

One web question and official guidance support a cache concern. MSAL covers session changes in another stack. There is no measured multi-device revocation failure across XR deployments. High boundary, low XR transfer. One independent public developer case counted for this record.

## Research limitations

Empirical studies and capability descriptions are recorded separately. Population incidence and financial impact unknown.

## Counterevidence

Firestore already documents trusted-device behavior.

## Potential infrastructure opportunity

Test handoff invariants across cache and identity providers. Compare native defaults and explicit session reset.

## NexUP implications

Favor standard authorization plus application tests.

## Proposed future experiment

Compare a synthetic offline edit before and after revocation with online-only access and a reset session. Count accepted stale writes and retained previews separately.

## Search and selection

Retained public technical cases, provider boundaries and relevant comparative evidence. Excluded speculative harms and duplicate replies. Adjacent mobile and web evidence requires separate XR replication. No live testing.

- `site:firebase.google.com firestore offline cache sensitive data sign out persisted`
- `site:openfga.dev parent child access object inheritance conditions time expiration authorization`
- `site:developer.android.com XR spatial permissions runtime hand tracking eye tracking Android XR`
- `site:github.com firebase firestore cached data logout persistence user question`
- `site:learn.microsoft.com shared device mode sign out cached data single sign on shared devices MSAL`

## References

- RE25 · [How to make clearIndexedDbPersistence more secure across user sessions? · firebase firebase-js-sdk · Discussion #6411 · GitHub](https://github.com/firebase/firebase-js-sdk/discussions/6411)
- RE06 · [Access data offline  |  Firestore  |  Firebase](https://firebase.google.com/docs/firestore/manage-data/enable-offline)
- RE07 · [Conditional Relationship Tuples for OpenFGA | OpenFGA](https://openfga.dev/blog/conditional-tuples-announcement)
- RE03 · [Shared device mode for Android devices | Microsoft Learn](https://learn.microsoft.com/en-us/entra/identity-platform/msal-android-shared-devices)
- RE08 · [Get started with OpenXR for Android XR  |  Android XR for OpenXR  |  Android Developers](https://developer.android.com/develop/xr/openxr/get-started)

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
