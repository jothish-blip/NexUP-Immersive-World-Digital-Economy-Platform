# S11 · Where do authority and trust boundaries sit?

**Recommendation · medium confidence.** Prefer application-owned adapters and explicit contracts. Add separate authority only for shared changes.

## Basis and alternatives

An integration exposed event IDs until an allowlist was added. A local provider swap preserved client models.

Embedded adapters keep data local. A hosted execution service centralizes updates but expands exposure. Federated writers require conflict rules.

## Decision implications

[Conceptual flow](../architecture/conceptual-ecosystem.md) keeps the two business layers separable. The developer may use an observation routine without a shared state service. A hosted authority may later accept proposals without rendering any scene. See [alternatives](../architecture/alternative-architectures.md) and [component decisions](../architecture/component-boundaries.md).

## Constraints and reversal

One process tested no hostile tenant boundary. A replaceable provider may still change behavior.

A host engineer owns extraction and an independent reviewer checks disclosures. Hosting costs are unjustified at entry.

**Reconsideration.** Reconsider if independent users require cross-session collaboration and accept an authority model.

Founder approval remains pending under [the approval register](../../03-datasets/founder-approval-requirements.csv) — FD-A FD-C.

## Evidence

[CHAIN](../../03-datasets/strategic-requirement-traceability.csv) · [DUAL](../../03-datasets/strategic-requirement-traceability.csv) · [Q07](../../08-problem-opportunity-discovery/investigations/Q07-spatial-permissions.md) · [Q13](../../08-problem-opportunity-discovery/investigations/Q13-real-time-collaboration.md) · [Q19](../../08-problem-opportunity-discovery/investigations/Q19-spatial-security.md) · [X10](../../10-experimental-research/experiments/X10-environment-synchronization/README.md) · [X12](../../10-experimental-research/experiments/X12-digital-ownership/README.md) · [X13](../../10-experimental-research/experiments/X13-ecosystem-integration/README.md) · [X14](../../10-experimental-research/experiments/X14-developer-integration/README.md)

[Corrected findings and limits](../../10-experimental-research/validation-r1/independent-validation-report.md) · [Decision index](../README.md)
