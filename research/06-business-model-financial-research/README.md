# 06 · Business models and financial research

**ACCEPTED FOR PROGRESSION (Corrected 23 December 2026) · Desk Research.** Phases `00–05` accepted for progression; Phase `06` corrected per independent review (separating world persistence from server-side GPU rendering, adding equal-footing client-rendered persistent scenario `S13`, decoupling fixed monthly SaaS break-even, reconciling Merchant-Direct `$0` escrow vs `S09` MoR shock, separating EBITDA from CapEx/tax/OCF/FCF & CAC/churn, removing premature stack commitments, and fixing `verify.py` non-mutating comparisons). All commercial, legal, and primary validation limitations remain explicitly preserved (`A04`, `A12–A14`, `O13/O15/O80`).

Start with the [consolidated findings & completion report](06-consolidated-findings-and-completion-report.md) (`10` Founder Answers & Phase 07 readiness) and [financial scenario analysis](04-financial-scenario-modelling-and-sensitivity.md).

## Six consolidated research reports & datasets

| Report | Supporting datasets (`data/`) |
|---|---|
| [01 · Global business models & monetization (`18` models, `9` archetype views)](01-global-business-models-and-monetization.md) | [Business models](data/business_models.csv) · [13 SEC comparators](data/comparators.csv) · [Archetype comparison](data/archetype_comparison.csv) |
| [02 · Platform economic architecture & stakeholder value](02-platform-architecture-and-stakeholder-value.md) | [Cross-system flows (`PF01–08`)](data/platform_flows.csv) · [Stakeholder value (`SH01–08`)](data/stakeholder_value.csv) |
| [03 · Financial feasibility & unit economics](03-financial-feasibility-and-unit-economics.md) | [Phase 05 restructured (`32` rows)](data/phase05_restructured.csv) · [Published cloud/payment/tax tariffs](data/tariffs.csv) |
| [04 · Financial scenario modelling & sensitivity (`S01–S13`)](04-financial-scenario-modelling-and-sensitivity.md) | [Company scenarios (`13` regimes)](data/company_scenarios.csv) · [Sensitivity matrix (`22` sweeps)](data/sensitivity_matrix.csv) |
| [05 · Commercial risks & validation requirements (`RK01–RK12`)](05-commercial-risks-and-validation-requirements.md) | [Risks & stop gates](data/risks_and_validation.csv) · [Assumptions register](../00-program-foundation/research-assumptions-register.csv) |
| [06 · Consolidated findings & completion report](06-consolidated-findings-and-completion-report.md) | [Verified source register (`31` canonical URLs)](data/sources.csv) |

Use [model.py](model.py) and [verify.py](verify.py) to reproduce every table and audit every identity, link, and assumption locally without network calls or mutating disk CSVs during verification.
