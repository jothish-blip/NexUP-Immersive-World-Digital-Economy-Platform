# Method and evidence policy · 13 December 2026

Parallel desk review covered industry and hardware (A), platform and standards (B), engineering (C), commercial and developer evidence (D). R12 and R13 synthesize those tracks. English-language searches used official vendor domains, lifecycle pages, published standards, academic papers, financial disclosures, tracker summaries, GitHub issues, support forums, reviews and engineering case studies. Search examples include “shared spatial anchors load failed Unity”, “OpenXR regression headset Godot”, “Cloud Anchors quotas”, “GameDriver XR testing”, and “spatial anchor patents”. Prefer dated primary records over commentary and use communities to locate symptoms. This is a targeted review without probabilistic sampling or a reproducible exhaustive search universe.

**How to audit.** Look up the bracketed or plain ID in [source register](../03-datasets/source-verification-register.csv), including also_cited_as. The register combines repeated links, locale variants and parallel documentation branches of one work. Original alternate URLs are preserved. Count unique documents, not independent confirmations. Source areas record originating investigations. A finding can be reused downstream. Some evidence was available as indexed passages or public summaries. No implication of complete paywalled access. Access dates record the research session. Publication precision follows visible metadata. Unconfirmed dates, mutable links, geographic availability and dynamic prices require recheck before reliance.

|Label|Use|
|---|---|
|VERIFIED FACT|Directly inspectable record, limited to what it says|
|REPORTED OBSERVATION|Claim by participant, vendor or tracker|
|CORROBORATED FINDING|Convergent sources, with shared origins disclosed|
|TECHNICAL INFERENCE|Reasoning from constraints, including design choices|
|ASSUMPTION|Chosen input, threshold or illustration|
|RESEARCH HYPOTHESIS|Proposition that needs a test|
|SPECULATIVE FORECAST|Conditional scenario|
|UNVERIFIED CLAIM|Excluded from decision evidence|

High confidence applies to explicit records or convergent evidence within scope. Medium indicates contextual limits, partial triangulation or derived implications. Low reflects single anecdotes, extrapolation or weak commercial signals. Insufficient evidence means no responsible conclusion. Tables inherit the section classification. Unlabeled proposed tests, costs, scores and business implications are analytical judgments. Pricing is listed supply and can change.

## Opportunity evaluation

Unchanged weights in order — severity 15, demand 15, incumbent gap 10, differentiation 10, commercial potential 10, feasibility 10, small team suitability 10, scale 5, portability 5, defense 5, vision fit 5. Multiply 1–5 ratings by weights, sum and divide by five. Demand sensitivity uses 15/30/10/5/10/10/5/5/5/5/0. Small team sensitivity uses 10/10/10/5/10/15/25/5/5/5/0. Both sum to 100. Demand measures evidence for this job. One means no direct purchase signal, two isolated adjacent needs, three repeated effort or adoption of substitutes, four observed payment for comparable work and five repeated purchases of the specific service. The evidence threshold is now applied more conservatively. Unchanged ratings retain the original judgments, including speculative defensibility and strategic fit. The [audit table](../03-datasets/opportunity-scoring-revised.csv) preserves every input. Confidence is qualitative and independent of rank. Scores measure judgment, never the probability of success.

O1 and O2 identifiers follow the baseline CSV even when rank changes. One rating step on severity or demand changes the result by three points. Adding field staffing requirements or stronger proof of purchase can change the order. No score selects a product.

|ID and hypothesis|Old rank → R1|Old → R1 /100|Demand emphasis|Small team emphasis|Evidence confidence|
|---|---|---|---:|---:|---|
|O1 Release regression triage|2 → 1|72 → 63|63|67|Medium problem, low demand|
|O2 Anchor recovery audit|1 → 2|74 → 60|56|59|Medium problem, low demand|
|O3 Privacy review of XR traces|3 → 3|64 → 59|51|62|High risk evidence, insufficient buyer evidence|
|O4 Managed shared state|4 → 4|58 → 53|53|48|High supply, low unmet demand|
|O5 GPU edge fleet|5 → 5|46 → 38|34|32|Low solution fit|


[Reverification rules and counts](../04-evidence/evidence-verification-report.md)

[Library](../README.md) · [Evidence](../03-datasets/source-verification-register.csv)
