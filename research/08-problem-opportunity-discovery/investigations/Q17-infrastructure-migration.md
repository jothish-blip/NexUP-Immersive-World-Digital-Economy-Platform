# Q17 — Infrastructure migration

## Research objectives

What transition work remains after export, and do completed migrations support a recurring independent service?

## Research date

13 December 2026

## Search methodology

Public desk review. Compared the reported outcome with documentation and looked for successful alternatives. The searches below are reproducible starting points. No runtime tests or interviews were conducted.

- `"Azure Spatial Anchors" "migrated" Unity replacement AR cloud team experience`
- `site:developers.google.com ARCore Cloud Anchor migration endpoint backward compatible 1.33 upgrade`
- `site:github.com azure spatial anchors replacement migrating ASA alternatives marker world locking tools`
- `site:aws.amazon.com migration game multiplayer migrated servers zero downtime GameLift customer`
- `game "migrated" "Multiplay" Unity migration developer servers hosting Reddit cost easy`
- `"migrated" "hours" site:edgegap.com "Multiplay" migration case study Unity customer game`
- `site:edgegap.com "Ghosts of Tabor" migration "days" Multiplay SDK time customer`
- `Unity Game hosting migration "hours" case migration "Multiplay" servers developer days VR migration customer hours edgegap`

## Current technology landscape

An endpoint update can preserve provider data. A server move may replace deployment and allocation interfaces. A discontinued localization service raises a separate question about retaining usable environmental references.

## Existing infrastructure

Microsoft records retirement of Azure Spatial Anchors on 21 November 2024 (C33) and a separate Remote Rendering lifecycle boundary in 2025 (C41). Google documented a within-provider Cloud Anchor transition (RB14). Edgegap offers a Multiplay migration path (RB18).

## Developer workflow

Inventory supported client versions, identities, grants, scene state, provider bindings and site manifests. Map old identities and verify permissions on the target. Reconcile record counts and world transforms, test representative returns and retain rollback only while the prior service is available.

## Documented developer problems

P13 · The Azure lifecycle record establishes an exit date. It gives no customer loss count. P171 · Google required ARCore 1.33.0 or later by 31 August 2023 and activation of the ARCore API. Earlier clients faced host and resolve failure even with stored data intact (RB14).

## Existing alternatives

Use documented overlapping endpoints where supported. For server moves, test allocation and move traffic in stages. For a site whose reference cannot be recovered, budget a new registration and obtain acceptance against the original task.

## Recurring technical requirements

Distinguish client rollout, account remapping, state transfer, physical revalidation, operational overlap and application redesign. Track labour, parallel billing, failed restores and site visits separately.

## Root cause analysis

A provider lifecycle change creates a deadline. The resulting burden depends on retained compatible data, client adoption and dependence on private services. A server binary accepted by another host says little about whether map semantics survive.

## Potential infrastructure opportunities

A portability inventory might expose unmapped references and unsupported clients. Test whether ordinary release management and existing migration guides already find them.

## Evidence and confidence

The lifecycle and endpoint terms are first-party records. AWS reports a ten-day Apex Legends traffic cutover without player-facing downtime (RB15). Edgegap and Combat Waffle report Ghosts of Tabor running in test within days, lower operating costs and extensive support exchanges (RB16). These are separate vendor-selected cases. Neither independently audits total transition cost.

## Counterevidence

Google preserved data and permitted overlapping APIs. The two completed hosting transitions show continuity is feasible. Edgegap advertises faster plugin migrations (RB18), a weak signal of low effort. Lower hosting bills, brief testing and short traffic cutovers do not establish low total migration cost.

## Research limitations

No verified low-total-cost anchor migration, post-export labour breakdown, independent frequency estimate or completed Azure map transfer surfaced. Both Microsoft retirements involve one provider.

## Relevant NexUP implications

Separate an occasional exit checklist from continuous runtime infrastructure. Treat Q04 re-registration as a conditional cost until supported by customer records.

## Proposed future experiments

Later review completed changes with deployment histories, invoices and permissioned site logs. Compare like-for-like endpoint, hosting and anchor moves separately. Measure staff time after export, user interruption, re-registration and rollback. Drop a standalone tool if ordinary guides cover repeat tasks at low effort.

## Key findings

Migration planning has precedent across services. Recurring paid demand and the residual cost of a spatial exit remain open.

## References

- [C33 · Azure Spatial Anchors - Microsoft Lifecycle · Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- [C41 · Azure Remote Rendering - Microsoft Lifecycle · Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-remote-rendering)
- [RB14 · ARCore 1.33 Cloud Anchor endpoint changes  ·  Google for Developers](https://developers.google.com/ar/develop/cloud-anchors/endpoint-changes)
- [RB15 · Apex Legends Migrates to Amazon GameLift Servers in Just 10 Days · AWS for Games Blog](https://aws.amazon.com/blogs/gametech/apex-legends-migrates-to-amazon-gamelift-servers-in-just-10-days/)
- [RB16 · Edgegap - Case Studies - Combat Waffle Studios](https://edgegap.com/case-studies/combat-waffle-studios-ghosts-of-tabor)
- [RB18 · Multiplay - Game Server Hosting by Edgegap](https://edgegap.com/migration/unity-multiplay)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
