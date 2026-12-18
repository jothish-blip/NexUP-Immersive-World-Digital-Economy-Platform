# S15 · Which tools minimize new uncertainty?

**Recommendation · medium confidence.** Propose local JavaScript under the existing Node runtime with pinned readers, offline files and independent observation.

## Basis and alternatives

The previous Mac ran two readers and a validator with locked packages.

Python is strong for analysis but needs a bridge to these readers. A browser exposes rendering but adds automation and environmental variability.

## Decision implications

The [ten decisions](../architecture/architecture-decision-records.md) follow the target selection. Prefer the exercised host stack because observing the same fixture avoids a translation bridge and new hosting work. Treat installed versions as research controls only. A mismatch with customers’ supported readers invalidates the stack choice.

## Constraints and reversal

Headless access can disagree with visible behavior. A package upgrade can change outputs or licensing.

One JavaScript engineer and a technical artist can attempt the comparison. Any target mismatch requires a new estimate.

**Reconsideration.** Reopen the stack if real cases need unavailable licensed hosts, rendering or a device.

Founder approval remains pending under [the approval register](../../03-datasets/founder-approval-requirements.csv) — FD-07.

## Evidence

[R13](../../01-research-reports/R13-technical-feasibility-resources.md) · [X01](../../10-experimental-research/experiments/X01-asset-verification/README.md) · [X08](../../10-experimental-research/experiments/X08-cross-engine-behavior/README.md) · [L051](../../03-datasets/source-verification-register.csv) · [L052](../../03-datasets/source-verification-register.csv) · [L054](../../03-datasets/source-verification-register.csv) · [L055](../../03-datasets/source-verification-register.csv)

[Corrected findings and limits](../../10-experimental-research/validation-r1/independent-validation-report.md) · [Decision index](../README.md)
