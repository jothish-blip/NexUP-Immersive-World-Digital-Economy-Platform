# 06 · Business models and financial research

**IN REVIEW · Desk research prepared 23 December 2026.** Phases `00–05` accepted for progression; Phase `07` (`NexWorld`) remains `NOT STARTED`. Zero final MVP, technology stack, pricing strategy, or funding target is selected. Direct primary customer and commercial validation (`Tracks E–H`) remain pending. [Roadmap](../00-program-foundation/research-roadmap.md) · [Program status](../00-program-foundation/research-status.md) · [Assumptions](../00-program-foundation/research-assumptions-register.csv)

Start with the [consolidated findings & completion report](06-consolidated-findings-and-completion-report.md) (`10` Founder Answers & Phase 07 readiness) and [financial scenario analysis](04-financial-scenario-modelling-and-sensitivity.md).

## Six consolidated research reports & datasets

| Report | Supporting datasets (`data/`) |
|---|---|
| [01 · Global business models & monetization (`18` models, `8` archetypes)](01-global-business-models-and-monetization.md) | [Business models](data/business_models.csv) · [13 SEC comparators](data/comparators.csv) · [Archetype comparison](data/archetype_comparison.csv) |
| [02 · Platform economic architecture & stakeholder value](02-platform-architecture-and-stakeholder-value.md) | [Cross-system flows (`PF01–08`)](data/platform_flows.csv) · [Stakeholder value (`SH01–08`)](data/stakeholder_value.csv) |
| [03 · Financial feasibility & unit economics](03-financial-feasibility-and-unit-economics.md) | [Phase 05 restructured (`32` rows)](data/phase05_restructured.csv) · [Published cloud/payment/tax tariffs](data/tariffs.csv) |
| [04 · Financial scenario modelling & sensitivity (`S01–S12`)](04-financial-scenario-modelling-and-sensitivity.md) | [Company scenarios (`12` regimes)](data/company_scenarios.csv) · [Sensitivity matrix (`21` sweeps)](data/sensitivity_matrix.csv) |
| [05 · Commercial risks & validation requirements (`RK01–RK12`)](05-commercial-risks-and-validation-requirements.md) | [Risks & stop gates](data/risks_and_validation.csv) · [Assumptions register](../00-program-foundation/research-assumptions-register.csv) |
| [06 · Consolidated findings & completion report](06-consolidated-findings-and-completion-report.md) | [Verified source register (`31` direct HTTP 200 URLs)](data/sources.csv) |

Use [model.py](model.py) and [verify.py](verify.py) to reproduce every table and audit every identity, link, and assumption locally without network calls. Historical Phases `04–05` inputs and unresolved limitations (`provenance-corrections.csv`, `A01–A14`, `O13/O15/O80`) remain preserved.
