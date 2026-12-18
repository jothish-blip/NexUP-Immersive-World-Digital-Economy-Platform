# Q18 · Spatial privacy

## Research date

13 December 2026 · P181

## Research objective

Do buyers require evidence before procurement?

## Key findings

A historical audit establishes a review risk. The Cardiff procurement notice covers a training bundle.

## Technology landscape

OVRseen found inadequate disclosure for approximately 70% of flows in its historical Quest 2 sample. That denominator is flows, not people or apps. A30 and D35 place motion and inferred attributes in scope. Google documents camera upload for shared AR. A device consent prompt alone cannot describe later retention.

## Existing infrastructure

RE23 compares data flows with declarations. RE12 covers server processing, RE08 sensor access and RE19 an adjacent display privacy technique.

## Developer workflow

For a room scan, map images, derivatives and bystander exposure. For hand, gaze, voice and movement streams record purpose, recipient, granularity, retention and deletion owner. Prefer local processing where sufficient. Ask what leaves through analytics after a crash. Review behavioral and biometric inference separately from explicit identifiers. Compare the SDK inventory with the user notice after updates.

## P181 · VR data flows can exceed disclosures

OVRseen measured mismatches between policy and transferred data. Separate research found identifying information in motion. The studies use distinct outcomes and cannot be combined into a prevalence estimate. Reviewers may have to reconcile SDK behavior with declarations after updates. Severity judgment — high for sensitive capture.

## Root cause analysis

Observed disagreement established. Whether caused by policy drift or undocumented SDK behavior is unknown.

## Existing alternatives

Field inventory and SDK controls. Omit raw traces and compare permitted exports with declarations. Current gap unknown. An export review cannot see all processing or establish anonymity.

## Recurring technical requirements

Reconcile collection purpose, recipient and retention with each changed SDK and release.

## Evidence and confidence

EDPS provides context without determining a specific legal duty. Cardiff requested matched training equipment. The notice does not demonstrate demand for independent audits. Raw-data controls can remove the review target entirely. High historical, low current demand. No independent public developer cases counted for this record.

## Research limitations

Empirical studies and capability descriptions are recorded separately. Population incidence and financial impact unknown.

## Counterevidence

OVRseen itself demonstrates an existing audit method.

## Potential infrastructure opportunity

Measure field-level review coverage. Assess recent consented exports and reviewer outcomes.

## NexUP implications

O3 merits a bounded comparison of synthetic exports and release declarations.

## Proposed future experiment

Count missed prohibited fields and lost diagnostic context. No claim about unseen flows, compliance or irreversible de-identification follows.

## Search and selection

Retained public technical cases, provider boundaries and relevant comparative evidence. Excluded speculative harms and duplicate replies. Adjacent mobile and web evidence requires separate XR replication. No live testing.

- `site:edps.europa.eu virtual reality headsets data protection eye tracking privacy immersive`
- `site:usenix.org virtual reality permission privacy developer survey spatial mapping apps data flows VR`
- `site:developers.google.com arcore cloud anchors privacy user disclosure images data retention`
- `site:find-tender.service.gov.uk virtual reality headsets device management software award UK VR licence`
- `site:developer.android.com XR spatial permissions runtime hand tracking eye tracking Android XR`
- `site:patents.google.com virtual reality motion privacy anonymizing telemetry VR users`

## References

- RE23 · [{OVRseen}: Auditing Network Traffic and Privacy Policies in Oculus {VR}](https://www.usenix.org/conference/usenixsecurity22/presentation/trimananda)
- A30 · [Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- D35 · [Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198)
- RE11 · [Extended reality | European Data Protection Supervisor](https://www.edps.europa.eu/data-protection/technology-monitoring/techsonar/extended-reality_en)
- RE12 · [How visual data powers shared AR experiences  |  Google for Developers](https://developers.google.com/ar/data-privacy)
- RE08 · [Get started with OpenXR for Android XR  |  Android XR for OpenXR  |  Android Developers](https://developer.android.com/develop/xr/openxr/get-started)
- RE19 · [Information privacy in virtual reality](https://patents.google.com/patent/US20180107839A1/en)
- RE22 · [RiVR Fusion VR Kit - 2026/S 000-004406 - Find a Tender](https://www.find-tender.service.gov.uk/Notice/004406-2026/PDF)

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
