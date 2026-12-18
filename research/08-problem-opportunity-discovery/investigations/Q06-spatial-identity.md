# Q06 · Spatial identity

## Research date

13 December 2026 · P061

## Research objective

Which identity changes break ownership?

## Key findings

The vulnerable transition is loss of an unlinked credential during reinstall.

## Technology landscape

A device, a logged-in person, the calling app and an object owner can all differ. OIDC authenticates a subject for an issuer. Pairwise IDs deliberately limit correlation. Preserve the original issuer and scope when moving accounts. Apple describes cloud authentication and wiping for managed shared use. MSAL illustrates the additional app-state responsibility on Android. Neither guarantees transfer of a purchase.

## Existing infrastructure

RE01 and RE05 cover guest linkage and subject scope. RE03 and RE04 concern managed handoffs. RE02 and RE20 are questions about identity choices.

## Developer workflow

At enrollment distinguish organizational membership from a personal account. Issue a guest session with limited rights. Before saving an object, link it to a durable owner and record entitlement provenance separately from its pose. On cross-device return, restore grants only after identity proof. On migration reconcile conflicts explicitly and end local sessions at handoff.

## P061 · Guest progress can lose its recovery path

An anonymous player can accumulate persistent possessions before linking a recoverable credential. Reinstallation can sever the only route back. A separate Meta question concerns the identity scope for purchase lookup. Neither shows that the underlying assets disappeared. Support may need to reconcile a returning account with old objects. Severity judgment — high for unique state.

## Root cause analysis

The unlinked account lacks a second recovery method after local credentials are lost.

## Existing alternatives

Link a supported external identity before durable saving. Warn guests and postpone durable grants. Mitigated by linking. Pairwise identifiers still require a mapping decision during migration.

## Recurring technical requirements

Reconcile account and ownership scope whenever a user returns, switches devices or leaves a tenant.

## Evidence and confidence

The Stack Overflow request and Meta discussion concern distinct design choices. Neither independently reproduces the Unity loss. No measured recovery burden or new spatial federation need emerged. High boundary, low incidence evidence. No independent public developer cases counted for this record.

## Research limitations

Empirical studies and capability descriptions are recorded separately. Population incidence and financial impact unknown.

## Counterevidence

Managed login and provider linking cover most sign-in needs.

## Potential infrastructure opportunity

Separate durable ownership from local guest sessions. Measure unresolved returns after linking.

## NexUP implications

Reject a new identity authority. A shared headset increases the cost of confusing people and devices. Conventional account linking remains the first comparison.

## Proposed future experiment

A future synthetic handoff could compare guest reinstall, linked return and a change of organization.

## Search and selection

Retained public technical cases, provider boundaries and relevant comparative evidence. Excluded speculative harms and duplicate replies. Adjacent mobile and web evidence requires separate XR replication. No live testing.

- `site:docs.unity.com authentication anonymous account recovery link identity lost reinstall unity player`
- `site:communityforums.atmeta.com developer user id app scoped org scoped migration quest IDs different apps`
- `site:learn.microsoft.com shared device mode sign out cached data single sign on shared devices MSAL`
- `site:developer.apple.com visionOS enterprise shared device sign out user API guest mode`
- `site:openid.net OpenID connect core pairwise subjects`
- `site:stackoverflow.com firebase Unity anonymous sign in lost account after reinstall`

## References

- RE01 · [Use anonymous sign-in • Authentication](https://docs.unity.com/en-us/authentication/use-anon-sign-in)
- RE02 · [User Id used for IAP S2S REST Requests | Meta Community Forums - 1021824](https://communityforums.atmeta.com/discussions/dev-general/user-id-used-for-iap-s2s-rest-requests/1021824)
- RE05 · [Final: OpenID Connect Core 1.0 incorporating errata set 2](https://openid.net/specs/openid-connect-core-1_0.html)
- RE20 · [Authentication with firebase on unity: How to identify users with phone id - Stack Overflow](https://stackoverflow.com/questions/65529899/authentication-with-firebase-on-unity-how-to-identify-users-with-phone-id)
- RE03 · [Shared device mode for Android devices | Microsoft Learn](https://learn.microsoft.com/en-us/entra/identity-platform/msal-android-shared-devices)
- RE04 · [What’s new in Apple device management and identity - WWDC25 - Videos - Apple Developer](https://developer.apple.com/videos/play/wwdc2025/258/)

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
