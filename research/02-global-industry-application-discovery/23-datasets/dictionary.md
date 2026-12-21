# Relational guide

[Discovery index](../README.md) · [Sources](source-evidence-register.csv)

Import all fields as UTF-8 text to preserve leading zeros. The first field is the key unless otherwise specified. Application-industry and application-occupation use the first two columns. All IDs are case sensitive. IS prefixes denote ISIC Rev. 4 nodes including leading zeros. Parent ROOT terminates hierarchy. Industry, workflow, application, occupation and requirement point to the inventory, workflow register, application register, occupation taxonomy and Phase 01 F register respectively. Space-separated lists in applications or source fields represent multiple links. Country sample is ISO alpha-3 and joins country_code. Each year is a separate observation. Source IDs point to the evidence register. OPEN means unresolved. OUTSIDE marks indicators outside the 2020 collection. For the country table mobile_per100, services_gdp_pct, labor_participation_15plus_pct and fixed_per100 join WDI1, WDI2, WDI3 and WDI4 respectively. The source WB is for internet reach. Whole denotes absence of a partial marker in the Census correspondence. Nonapplicable subsystems are Omit. All narrative comparisons are hypotheses except source facts.

Fields use their header meanings in the entity's context. ID is a stable row key. Code and edition denote the original classification. Counts and level numbers are nonnegative integers, country observations decimal percentages, dates ISO or stated reference periods, and other descriptive fields free text. Low means analytical inference without outcome validation. Medium means supported within a scoped observation only. For WTP levels, technology codes and commercial ratings see [method](../01-methodology/method.md). Q1 through Q6 are three-dimensional necessity, co-presence, return, simultaneous response, realism and manipulation in order. Y signals relevant, S situational and N unnecessary. Q7–10 record comparator, target, burden and reason. Comparison routes are the closest test, including negative controls. No indication of demand is implicit.

Refresh official inputs only after version and license review. Keep source codes intact, inspect changed relationships before updating mappings, preserve assigned identifiers by appending new cases and never sorting source arrays in place. Run inventory, analysis and validation from the phase root. Revisit contrasting evidence before regrading. Never carry a payment level to a new buyer without evidence.

| Table | Rows | Ordered fields |
|---|---:|---|
| [application-industry-mapping](application-industry-mapping.csv) | 385 | application, industry, workflow |
| [application-occupation-mapping](application-occupation-mapping.csv) | 17 | application, occupation, role |
| [business-model-register](business-model-register.csv) | 27 | id, model, industry, application, payer_and_value, revenue_basis, cost_or_barrier |
| [business-needs-register](business-needs-register.csv) | 17 | id, application, candidate, comparator |
| [business-workflow-register](business-workflow-register.csv) | 88 | id, industry, decision, application, constraint |
| [consumer-needs-register](consumer-needs-register.csv) | 17 | id, application, candidate, comparator |
| [contradictory-evidence-register](contradictory-evidence-register.csv) | 5 | id, application, positive_lead, counterweight, test |
| [country-evidence-register](country-evidence-register.csv) | 34 | id, country_code, country, year, internet_users_pct, source, mobile_per100, services_gdp_pct, labor_participation_15plus_pct, fixed_per100 |
| [creator-developer-opportunities](creator-developer-opportunities.csv) | 17 | id, application, craft, input, maintenance, existing_tool |
| [cross-industry-capability-matrix](cross-industry-capability-matrix.csv) | 8 | id, capability, applications, classes, division_workflows, dependency, limit, confidence |
| [emerging-opportunity-register](emerging-opportunity-register.csv) | 5 | id, horizon, application, present, technology, behavior, economics, lead, countercase, indicator, stop |
| [employment-income-opportunities](employment-income-opportunities.csv) | 28 | id, role, application, occupation, skill_output, payer, verification, possible_pay_basis, comparator |
| [enterprise-institutional-opportunities](enterprise-institutional-opportunities.csv) | 14 | id, workflow, application, budget_owner, purchase_test |
| [existing-alternatives-register](existing-alternatives-register.csv) | 17 | application, incumbent, cost, advantage, limit |
| [future-phase-traceability](future-phase-traceability.csv) | 24 | requirement, application, finding, next_phase, test |
| [geographic-coverage-register](geographic-coverage-register.csv) | 17 | id, region, sample, hypothetical_workflow, local_test |
| [global-industry-taxonomy](global-industry-taxonomy.csv) | 766 | id, edition, code, activity_scope, parent, level, section, geography, source, inclusions_exclusions_reference, status |
| [global-occupation-taxonomy](global-occupation-taxonomy.csv) | 10 | id, isco08_major, occupation, source |
| [human-activity-register](human-activity-register.csv) | 32 | id, objective, application, current_method, frequency_trigger |
| [immersion-necessity-assessment](immersion-necessity-assessment.csv) | 17 | application, Q1_to_Q6, Q7_alternative, Q8_target, Q9_burden, verdict, Q10_reason |
| [immersive-application-register](immersive-application-register.csv) | 17 | id, application, participants, problem, proposed_experience, payer, worker, asset, systems, source, confidence |
| [india-opportunity-register](india-opportunity-register.csv) | 8 | id, segment, participant, barrier, test, application |
| [industry-class-screening](industry-class-screening.csv) | 419 | industry, potential, decision_factor, division_constraint, comparison_route, confidence, source, analyst_rationale |
| [industry-classification-crosswalk](industry-classification-crosswalk.csv) | 1655 | id, naics2017, title, naics_part, industry, isic_part, scope, source |
| [industry-coverage-matrix](industry-coverage-matrix.csv) | 88 | industry, classes, screened, unresolved_fit, status |
| [industry-division-research](industry-division-research.csv) | 88 | industry, scope, decision, countercase, application, source, confidence |
| [industry-problem-register](industry-problem-register.csv) | 17 | id, application, candidate, comparator |
| [industry-subsector-register](industry-subsector-register.csv) | 419 | id, industry, workflow, specific_test |
| [negative-findings-register](negative-findings-register.csv) | 17 | application, risk, fallback, why |
| [nexengine-opportunity-mapping](nexengine-opportunity-mapping.csv) | 17 | application, scope, asset_work, data, change |
| [nexhousing-opportunity-mapping](nexhousing-opportunity-mapping.csv) | 17 | application, scope, space, operator, grant |
| [nexnodes-opportunity-mapping](nexnodes-opportunity-mapping.csv) | 17 | application, scope, service_intent, cost_driver, integration_comparator |
| [nexworld-opportunity-mapping](nexworld-opportunity-mapping.csv) | 17 | application, scope, participants, interaction, space |
| [occupation-industry-mapping](occupation-industry-mapping.csv) | 10 | occupation, industry |
| [occupational-task-register](occupational-task-register.csv) | 10 | occupation, task, workplace_tools, communication, scope, application, alternative, outcome_test |
| [overlooked-industry-register](overlooked-industry-register.csv) | 26 | id, case, application, barrier, simpler_option |
| [preliminary-commercial-screening](preliminary-commercial-screening.csv) | 17 | application, consumer, business, worker, creator, platform, social, technical, uncertainty, buyer, switch_trigger, maintenance, revenue_candidate |
| [real-world-integration-opportunities](real-world-integration-opportunities.csv) | 23 | id, inside_action, application, minimum_data, provider_authority, fulfilment, confirmation, fallback |
| [research-freshness-register](research-freshness-register.csv) | 17 | application, durable_need, payer_dependency, market_signal, trend_assumption, technical_dependency, review_trigger, regulatory_review, future_scenario |
| [research-gap-register](research-gap-register.csv) | 17 | id, gap, phase, test |
| [social-community-opportunities](social-community-opportunities.csv) | 18 | id, activity, application, return_hypothesis, risk_or_boundary |
| [source-evidence-register](source-evidence-register.csv) | 30 | id, url, title, issuer_or_author, publication_or_period, geography, domain, scoped_claim, limitation, accessed, type, independence, verification, confidence |
| [technical-dependency-screening](technical-dependency-screening.csv) | 17 | application, visual, asset, avatar, live, physics, state, concurrency, voice, sync, device, bandwidth, integration, security, identity, privacy, moderation, accessibility, compute_budget, content_budget |
| [virtual-environment-opportunities](virtual-environment-opportunities.csv) | 25 | id, space, application, controller, grant, maintenance_driver |
| [willingness-to-pay-evidence](willingness-to-pay-evidence.csv) | 17 | application, level, buyer, purchase, value_basis, country, date, source, scope_limit, confidence |
