# R11 — Market Opportunities and Business Models

**Research date** · 13 December 2026

## 3. Research objectives

Estimate who might pay repeatedly for spatial infrastructure and what would prevent a sustainable business.

## 4. Executive summary

**CORROBORATED FINDING · Medium.** Developer subscriptions produce revenue (D23) and production teams use managed services (D27). No observed purchase isolates the value of independent anchor recovery or release triage. Start with the budget holder’s incident record.

## 5. Scope and methodology

Separate financial evidence, deployment evidence, advertised prices and assumptions. Use bottom-up calculations with explicit denominators. The public literature reviewed does not yield a defensible count of qualifying teams.

## 6. Foundational concepts

TAM is annual spend if every relevant buyer paid. SAM filters this to supported sites, languages, compliance and distribution. SOM limits it further to the number realistically sold and retained. Contribution is the money remaining after delivery costs.

## 7. Current technology landscape

|Buyer and user|Job or purchase trigger|Evidence or missing proof|Route and obstacle|
|---|---|---|---|
|Game studio / release lead|Scale a launch and prevent regressions|nDreams case D27, usage plans D13 D14|Engine community, strong native substitutes|
|Training integrator / site lead|Reopen the correct session after an update|D01 resolved. D02 uncertain and D03 partial, site cost unknown|Implementation partner, visits erode margin|
|Industrial manufacturing and digital twins / operations|Tie instructions to a maintained machine|KLM vendor example A17 and twin APIs D34|Integrator, legacy asset IDs|
|Architecture / design reviewers|Compare model revisions in place|Scene composition C06, buyer demand unknown|Design plugin, conversion loss|
|Healthcare / simulation educators|Repeat training under restricted capture|Privacy signal D35, no purchase data|Institutional pilot, review overhead|
|University / public research lab|Share a device pool|Education plan D20|Campus procurement, semester churn|
|Government / IT|Operate in restricted locations|Private deployment hypothesis|Long tenders and accreditation|
|Independent developer / startup|Get a first build running cheaply|Free tiers D13 D18|Self-service, low willingness to pay|
|Telecom / OEM|Demonstrate regional rendering or certify builds|Network dependencies C08 C13|Joint lab, concentration risk|

## 8. Detailed technical analysis

Build the denominator from unique organizations with two maintained configurations and repeated deployments. Collapse subsidiary duplicates if the same team buys. At an illustrative $3,600 annual contract, **per 1,000 qualifying teams assumed** TAM is $3.6m. If 20% are reachable, SAM is $720k. If two sellers can close ten retained accounts each in a year, SOM is min(200,20) × $3,600 = $72k annualized. Halving both reachable share and sales capacity gives $360k and $36k. These are scale illustrations, with no evidence for 1,000 actual buyers or a forecast of cash receipts. Do not multiply shipments by a developer fee.

**ASSUMPTION · USD/month per team.** At a $300 subscription, include $20 base service allocation, $0.05 per test run and $50 per support hour. Contribution = price less those costs. This excludes development, acquisition, tax, overhead and incident reserves.

|Usage|Runs|Support h|Cost|Contribution|Margin|
|---|---:|---:|---:|---:|---:|
|Light|100|0.5|50|250|83%|
|Typical hypothesis|400|2|140|160|53%|
|Support intensive|1,000|6|370|−70|−23%|

At 400 runs support must stay below 5.2 hours to retain positive contribution. At $160 contribution a $2,400 acquisition cost takes 15 months to recover before churn. A $20,000 monthly fixed base requires 125 such teams just to cover it. A buyer saving $200/month in R09 would rationally decline this price. Require observed avoided labor or downtime exceeding price plus change cost.

## 9. Existing technologies and solutions

|Model|Meter and precedent or assumption|Economic test|
|---|---|---|
|SaaS / developer seat|Team access, D23 adjacent|Are releases frequent enough between projects?|
|Usage API / PaaS|Messages B12, connections D14|Can buyers predict bursts and cap spend?|
|IaaS resale|Compute D15|Can utilization cover standby and support?|
|Enterprise / private|Annual SSO or site controls D20|Does contract cover updates and security evidence?|
|Managed services|Per recovery drill|Can labor per site fall after the first?|
|Open core|Free local fixture, paid history|Will anyone need shared records?|
|Marketplace|Integration fee|Does partner traffic outweigh policy dependency?|
|Infrastructure partner|OEM or operator minimum commitment|Who bears idle capacity risk?|

## 10. Architecture and technology diagrams

```mermaid
flowchart LR
Lead[Eligible team] --> Proof[Observed recurring loss]
Proof --> Trial[Compared with existing workflow]
Trial --> Paid[Paid repeat]
Paid --> Margin[Positive contribution]
```

## 11. Industry and developer evidence

Unity describes Create subscriptions and enterprise support contracts commonly spanning one to five years (D23). Its advertising economics cannot be transferred to XR developer services. AWS describes a VR studio using hosted servers and creating its own scale tests (D27). Contract size, discounts and the buyer’s incremental spend remain unknown.

## 12. Comparative analysis

A free tier could offer local checks, synthetic traces and one project with no hosted retention. A team tier could store approved comparisons. Enterprise private deployment adds identity federation, deletion evidence and patch obligations. Share the event vocabulary across tiers, measure support and compliance costs separately.

## 13. Existing limitations

A feature used at annual commissioning invites one-time service revenue. Recurring pricing requires repeat deployment or audit evidence. Dollar offers exclude local procurement and currency effects.

## 14. Unresolved technical problems

Unknowns include event volume, support tail, trace size, local processing restrictions and usable access to fleet data.

## 15. Commercial implications

At two assumed site visits costing $600 each and 12 engineering hours at $75, direct cost is $2,100. A $3,000 drill leaves $900 before overhead. A second unplanned $1,200 travel cycle reverses that margin. A site engagement and a software subscription merit different sales motions.

## 16. Relevance to NexUP

One customer profile should set the first research questions. A free student tier can teach workflows but gives weak evidence of enterprise procurement.

## 17. Potential opportunities

Test O1 through release managers and O2 through site integrators. Separate privacy safeguards from the unproven hypothesis of a paid review service.

## 18. Counterarguments and contradictory evidence

R01’s Q2 definitions produce different growth estimates (A22 A23). Even a growing installed base could consolidate into fewer developer accounts. Low-cost bundled tooling D19 D21 may eliminate the budget.

## 19. Technical and commercial risks

Long evaluation periods, security questionnaires, cloud exposure and partner dependency can exhaust a small team before renewals.

## 20. Research limitations

No global buyer census, cohort retention, independently verified savings, invoice or sales pipeline. Regional accessibility and price elasticity unresolved.

## 21. Key findings

**RESEARCH HYPOTHESIS · Low.** Independent QA has a recurring trigger in organizations that continuously release to heterogeneous fleets. A small number of exceptional migrations cannot establish that trigger.

## 22. Recommendations for further investigation

Request the last three qualifying incidents, actual recovery work and an approved budget owner. Compare willingness to pay for a single review with a recurring commitment. Do not count verbal interest as conversion.

## 23. Confidence assessment

High for filed contract structure, medium for adjacent deployments from vendor accounts, insufficient evidence for NexUP revenue.

### Phase 01 review

IDC’s broader Q2 2026 count grew 35.3% year over year. Its units were 70.3% display-less audio glasses, 14.3% display glasses and 15.4% headsets (A23). The separate +5.1% AR/VR series also includes glasses (A22). It is unsafe to use the first series’ headset fraction as the second series’ denominator. AI is a feature across devices. Enterprise is a buyer context. Neither is a mutually exclusive device class. Neither tracker reports how many teams maintain immersive software.

### From hardware to spending

Measure distinct active devices over a defined interval, repeat successful sessions per active device, maintained applications per organization, then invoices paid for a specific workflow. These require separate denominators and joins. A fleet can have many users per device and one developer contract. A headset can ship without ever reaching a paid service.

Unity’s Create subscription revenue description D23 validates an adjacent revenue model. The nDreams case D27 records usage without disclosing an invoice. Education device rates D20 establish an offer. Neither provides a conversion rate for an independent service. Until a deduplicated organization sample and budget evidence exist, the normalized 1,000-team illustration is arithmetic only. Changing assumed annual price and qualified-team count by half together reduces modeled spend to one quarter. Even a correct total leaves procurement delays and renewal unmeasured.

## 24. References

- A17 · [Apple Vision Pro brings a new era of spatial computing to business - Apple](https://www.apple.com/newsroom/2024/04/apple-vision-pro-brings-a-new-era-of-spatial-computing-to-business/)
- A22 · [IDC - Augmented and Virtual Reality Headsets Market Insights: Q2 2026](https://www.idc.com/promo/arvr/)
- A23 · [IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/)
- B12 · [Realtime Pricing | Supabase Docs](https://supabase.com/docs/guides/realtime/pricing)
- C06 · [Introduction to USD — Universal Scene Description 26.11 documentation](https://openusd.org/release/intro.html)
- C08 · [Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C13 · [Available Wavelength Zones - AWS Wavelength](https://docs.aws.amazon.com/wavelength/latest/developerguide/available-wavelength-zones.html)
- D01 · [Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #256 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/256)
- D13 · [Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing)
- D14 · [UGS Pricing](https://unity.com/products/gaming-services/pricing)
- D15 · [Dedicated Game Server Hosting - Amazon GameLift Pricing - Amazon Web Services](https://aws.amazon.com/gamelift/servers/pricing/)
- D18 · [Pricing - Immersal](https://immersal.com/pricing)
- D19 · [Developer tools in Varjo Base | Varjo for developers](https://developer.varjo.com/docs/get-started/developer-tools-in-varjo-base)
- D20 · [ArborXR Pricing: XR Device Management Plans](https://arborxr.com/pricing)
- D21 · [Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D23 · [unity-20251231](https://www.sec.gov/Archives/edgar/data/1810806/000181080626000011/unity-20251231.htm)
- D27 · [Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D34 · [Welcome - AWS IoT TwinMaker](https://docs.aws.amazon.com/iot-twinmaker/latest/apireference/Welcome.html)
- D35 · [Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198)

[Program index](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

---

**Continue** · [R12 · technological differentiation](../01-research-reports/R12-technological-differentiation.md) · [All reports](../README.md)
