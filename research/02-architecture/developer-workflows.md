# Five release paths

[R04](../01-research-reports/R04-developer-infrastructure.md) · [Sources](../03-datasets/source-verification-register.csv) · 13 December 2026

**TECHNICAL INFERENCE · Medium.** These are reviewable walkthroughs assembled from documented interfaces. They have not been executed. Complexity ranks integration boundaries and failure modes. Costs omit staffing, hardware, taxes and licensing unless explicit.

```mermaid
flowchart LR
  A[Select device and permissions] --> B[Package and profile]
  B --> C{Workload}
  C --> D[Local input and save]
  C --> E[Class roster and room authority]
  C --> F[Physical alignment and object revision]
  C --> G[Design layers and review proxy]
  C --> H[Managed device and offline lesson]
  D --> I[Physical acceptance and staged release]
  E --> I
  F --> I
  G --> I
  H --> I
  I --> J[Measure and roll back if needed]
```

## 1 · Standalone VR exhibit — lower complexity

Select a supported OpenXR headset and Godot Android export preset. Configure the loader, Gradle build, interaction actions, seated mode and local save. Package a signed test build, deploy to a physical headset, lose focus mid-interaction and verify recovery. Profile sustained frame time on the slowest target. Submit through the selected distribution channel after checking its rules. Loader mismatches can prevent launch [B16, B17]. Assume no backend, hence zero hosted session cost. Device tests and release work remain.

## 2 · Multiplayer VR classroom — high complexity

Use a spatial client with Unity interactors [B31], school identity, class enrollment, a room service such as Normcore [B10], a separate voice provider if required and durable lesson checkpoints. Provision expiring class membership and enforce instructor actions independently of who owns an object. Sync temporary hands separately from graded outcomes. Test simultaneous grabs, teacher departure, muted audio, captions and late join. Deploy compatible client and room versions to a pilot group, then a school cohort. Keep a rollback path for both. Measure peak simultaneous attendance, voice minutes and reconnect load. Obtain education terms. Photon’s advertised free 100-user Fusion game plan is an unsafe budget assumption for a school [B08].

## 3 · Persistent shared AR annotation — high complexity

Choose compatible iOS and Android phones. Enable ARCore, configure credentials and request consent. Host a reference, send its ID through an authorized backend and store annotation transforms relative to it. Resolve on a second phone, compare a known physical point, revoke access, then retest after room changes and expiry. Publish matching schema versions through both mobile release channels. Ensure old clients refuse incompatible revisions. A school or office behind one public IP may encounter the documented 30 host or 300 resolve requests per minute per IP and project [B07]. Stagger retries. No price inferred from quota. Charge estimates need database, media delivery and support usage.

## 4 · Collaborative 3D design review — very high complexity

Keep an authoritative OpenUSD layer set, controlled asset storage and an immutable review revision [B23]. Generate a simplified glTF review asset [B22] plus a source-object lookup. Attach comments to source revision and object ID, check permission on every change and queue conflicting edits for review. Deploy the converter privately, publish approved artifacts to controlled distribution and release a client that checks hashes. Test variant changes, missing materials, units, large scenes and confidential downloads. Budget storage, conversion and egress. For remote rendering add GPU hours and qualify each network with CloudXR [B13]. Reject streaming where site connectivity fails.

## 5 · Enterprise procedural training — very high complexity

Pair a managed device cohort with organization sign-in, versioned lesson packages, a local attempt queue and an authorized learning-record endpoint. Verify required sensor entitlements before commissioning content [B05, B32]. Rehearse offline completion, duplicate uploads and account turnover. Use stable attempt IDs so retries cannot award double credit. Ship a signed pilot via the organization’s approved channel. Expand only after a rollback and device wipe exercise. Include non-immersive review for accessibility. Quote devices, management, support and record retention separately. A headset simulator cannot demonstrate physical reset or tracking accuracy [B14].

Across all five, run a release checklist for content rights, secrets, observability consent, minimum supported versions and rollback. Compare first successful deployment time with and without assistance. Separate waiting for vendor approval from engineering time.


[Unified map and provider examples](unified-spatial-computing-technology-map.md)

See [R04](../01-research-reports/R04-developer-infrastructure.md) for complete onboarding, collaboration, repair and migration comparisons. A Firestore transaction can retry and fails offline [T02]. A provider anchor and an application document therefore require reconciliation on separate failure paths.
