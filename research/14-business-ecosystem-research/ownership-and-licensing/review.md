# Ownership and licence review · decision aid

This is issue spotting for counsel. No rights, registration, commercial release, invention claim or legal clearance follows. [Dependency review](../../03-datasets/phase09-licensing.csv) uses [previously recorded versions](../../03-datasets/environment-and-dependency-register.csv). A package manifest is an inventory lead. Inspect the actual artifact, included notices, transitive dependencies, alternatives and exceptions before distribution.

## Separate five kinds of control

[WIPO’s overview](https://www.wipo.int/en/web/about-ip) distinguishes rights in creative expression, inventions, distinguishing signs and confidential business information. Copyright questions concern code, assets and documents. A patent concerns a granted invention right in a particular jurisdiction. A trademark concerns a distinguishing brand. A trade secret depends on protecting confidential information. A licence gives permission on specified terms. Permission to use a file does not demonstrate ownership of that file.

Trace authorship, prior employment and contractor terms, assignments, third-party contributions and authority to relicense. Decide with counsel whether an inbound licence, contributor agreement or contribution attestation fits the project. Preserve contribution history and review rights before accepting patches. Avoid publishing confidential material during review. No patentability, trademark availability or freedom to operate conclusion has been reached.

## Six specific licence texts

| Text | Practical question before delivery |
|---|---|
| [MIT](https://opensource.org/license/mit) | Are copyright and permission notices retained in copies or substantial portions? |
| [BSD 3-Clause](https://opensource.org/license/bsd-3-clause) | Are source and binary notice conditions met, including disclaimer and restrictions on implied endorsement? Do not substitute two-clause rules. |
| [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) | Include the licence, preserve applicable notices, mark changed files and handle relevant NOTICE attributions. Review contributor patent scope, termination and trademark limits. |
| [GPL v3 only](https://spdx.org/licenses/GPL-3.0-only.html) | For conveyed covered object code, identify a valid corresponding-source route under §6 and check applicable installation information. Determine the covered work before drawing conclusions about adjacent components. |
| [LGPL v3 only](https://spdx.org/licenses/LGPL-3.0-only.html) | For a combined work, evaluate §4 notices, modification and debugging permissions, and the applicable relinking materials or suitable shared-library mechanism. Dynamic linking alone does not complete this review. |
| [AGPL v3 only](https://spdx.org/licenses/AGPL-3.0-only.html) | For a modified program supporting network interaction, §13 addresses an offer of corresponding source to remote interacting users. Examine service boundaries and the actual modification. |

Permissive licences still impose conditions. Copyleft preserves specified downstream freedoms for covered material under defined triggers. Source-available means the code is visible and may still carry use restrictions. The [Open Source Definition](https://opensource.org/osd) includes redistribution and nondiscrimination requirements. Commercial use and open source can coexist. Proprietary distribution depends on the rights actually held. A dual licence requires authority over all relevant contributions.

## Follow the artifact

- **Internal run.** Record versions, licence, people and legal entities involved. Confirm that contractors, affiliates, customer devices and test copies do not change the analysis.
- **Modification.** Track patches and attribution. Review changed-file duties and any network conditions before inviting remote use.
- **Distribution.** Inventory executables, dependencies, samples and installation media. Resolve notices, applicable source delivery and downstream rights before release.
- **Hosting.** Identify who interacts remotely, what is modified, what client code is downloaded and what the provider permits. A hosted backend does not answer browser bundle obligations.
- **Commercial embedding.** Review linking, generated files, SDK redistribution, per-seat terms, engine plugins, export templates and compatibility across the combined work. Separate processes do not automatically settle scope.

For example, prior Three.js 0.185.1 and Babylon packages 8.0.0 have different recorded terms. A possible checker shipping both would need both reviews. [Godot’s licence page](https://godotengine.org/license/) illustrates why an engine binary and a creator’s project must be considered separately. Check rendering and physics components independently. A spatial standard does not license every codec, texture or model. For AI, distinguish weights, training inputs, inference terms and generated output. For user worlds, specify permitted display, modification, storage, removal, export, sublicensing and dispute handling. An access token cannot settle authorship.

## India and international review

For an India-based operation, start with the [MeitY commencement listing](https://www.meity.gov.in/documents/act-and-policies/enforcement-timeline-for-the-dpdp-act-2025-gDOxUjMtQWa?pageTitle=Enforcement-Timeline-for-the-DPDP-Act-2025.pdf) and [RBI export regulations listing](https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13277). Confirm operative dates, data roles, notices, consent, retention, deletion, grievance handling, export classification, payment reporting and authorized dealer procedures before any transaction. Seek Indian counsel and tax advice on contracts, GST treatment, invoicing, foreign receipts and entity responsibilities. The listings alone establish no exemption or classification.

The [European Commission](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/application-gdpr_en) describes circumstances where targeting or monitoring people in the EU can bring an outside provider into scope. Check each region’s transfer mechanisms, subprocessors, residency, support access, backups, children’s data, consumer terms and accessible cancellation. Local hosting alone cannot determine compliance. Do not accept a region, collect spatial data or promise deletion timing until professional review resolves applicable obligations.
