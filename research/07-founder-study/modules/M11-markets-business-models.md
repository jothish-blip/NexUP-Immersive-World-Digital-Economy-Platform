# M11 · Markets and Business Models

## 2. Related research report

[R11 · Market Opportunities and Business Models](../../01-research-reports/R11-market-business-models.md)

## 3. Prerequisites

Read [M10](M10-competitors.md) on substitute services and [M06](M06-cloud-edge-distributed-computing.md) on workload placement. Be able to multiply a count by a price per unit.

## 4. Learning objectives

Identify the person who benefits, the person who can spend and the unit actually billed. Calculate two possible monthly outcomes for the same subscription. Explain what new evidence would change a market estimate.

## 5. Beginner-friendly introduction

A hundred students enter the virtual laboratory for an hour. The class goes well. Has the supplier found a hundred paying customers? The school may own a single license, the students may have free accounts and one technician may be doing unpaid recovery work. Start with who pays for what. Then ask how often the activity repeats and what it costs to support.

## 6. Essential terminology

- **Revenue** is the amount earned for supplying a service over a stated period. A contract signature and a cash receipt can occur at different times.
- **Recurring revenue** comes from continuing access or repeated consumption. Renewal risk remains even under an annual contract.
- **Contribution** here means revenue less the incremental costs assigned to serving one more team. **Gross margin** is revenue less the accounting cost of delivering service, divided by revenue. Shared delivery costs can make these measures differ.
- **Acquisition cost** is the expense of winning a paying account. **Retention** measures which customers or how much recurring revenue remains from the same starting group. Lost accounts are called churn.

## 7. Foundational concepts

### Three ways to draw the service boundary

A department using **software as a service** (SaaS) opens a finished teaching dashboard. Its developer might use **platform as a service** (PaaS) to manage user sessions through an API. An operator renting virtual machines under **infrastructure as a service** (IaaS) manages more software directly. The important difference for a buyer is who has to recover the service on exam day.

An API business may charge per call, while a developer subscription charges for ongoing access. Enterprise licensing can bundle usage, audit obligations and support. A private deployment can require separate updates for each institution. Managed services charge for work the operator continues to perform. With an open-core approach, a freely available core may support paid team features if the license and customer need allow it. A marketplace may take a share of sales in return for access to buyers. These are model choices. No particular combination has been validated for NexUP.

## 8. Technical mechanisms

### Two bills for the same fictional lab

All figures below are **illustrative assumptions in USD**, independent of published vendor rates. A 30-day month contains 720 hours. With 100 simultaneous users for just one hour, peak concurrency is 100 and average concurrency is 100 user-hours divided by 720 hours, about 0.139. A provider charging by peak load sees a very different workload from one charging by time.

|Hypothetical supplier cost|Quantity and unit price|Monthly amount|
|---|---|---:|
|API|200,000 calls at $0.00005|$10|
|Storage|100 GB retained on average at $0.02 per GB-month|$2|
|Compute|40 server-hours at $0.20|$8|
|Transfer and account operations|Assumed allocation|$20|
|Support|Two hours at $50|$100|

Now assume the customer pays $300 per month. Delivery costs total $140. Contribution is $160, or 53.3% of revenue. The same non-labor cost can be modeled in R11 as $20 plus 400 test runs at $0.05. These are alternative descriptions of the $40, so use only one.

At six support hours with unchanged usage, cost rises to $340 and contribution falls to −$40. Before fixed costs the break-even support time is ($300 − $40) ÷ $50 = 5.2 hours. With $20,000 of monthly fixed expense and $160 per team, operating break-even requires 125 such teams. At $2,400 acquisition cost, one team takes 15 months to repay acquisition from contribution, assuming unchanged service cost and uninterrupted retention. Tax, financing, discounts, expansion and incident reserves are excluded.

## 9. System architecture

A payment system needs trustworthy usage counts. In this hypothetical design, the application sends an account identifier, billing period, event type and unique operation identifier to a meter. It counts a retried logical operation once if the contract charges for success. A supplier might still charge for both underlying attempts. The billing service applies allowances and rates. Finance reconciles billed units with upstream invoices and support records. A meter can count sessions without retaining pupils’ raw movements (A30).

## 10. Technology diagrams

```mermaid
flowchart TD
A[Lab session] --> B[Approved usage events]
B --> C[Account meter]
C --> D[Contract rules]
D --> E[Customer invoice]
A --> F[Cloud and support costs]
E --> G[Monthly contribution]
F --> G
A --> H[Teaching outcome]
H --> I[Department renewal decision]
```

Read the paths independently. A correct invoice cannot tell you whether the department found the session useful. A popular class may consume more support than the invoice covers.

## 11. Real-world examples

The R1 review recorded Photon game-plan concurrency pricing (B08), Unity Relay average concurrency and traffic charges (D14), and ArborXR device-based administration plans (D20). These units cover different functions. A quoted game entitlement may be unsuitable for a commercial training class. Recheck allowed use, regions, peak calculations and minimums before comparing.

## 12. Existing technologies and providers

A free mapping allowance from Immersal (D18) lets developers explore a bounded task. Supabase lists message-based Realtime allowances (B12). Unity’s filing documents subscriptions, support and consumption services (D23). AWS describes one studio using managed infrastructure and custom scale tests (D27). A published price demonstrates supply. A deployment shows use. A service provider’s revenue establishes payment for its own offering. None supplies a buyer for a new lab service.

## 13. Practical application workflow

### Follow one lesson through five buyer contexts

Each row is hypothetical. Determine which pain the payer actually bears before proposing any meter.

|Account|Need and possible payment trigger|Potential barrier|
|---|---|---|
|University student|Local practice, free sample data and capped usage|No purchasing authority or credit card|
|Independent developer|Predictable cost for an occasional release|A free simulator and manual check may suffice|
|Small startup|Managed room state to avoid operating servers|Traffic bursts and uncertain runway|
|Growing technology company|Multiple build targets, shared history and support|Switching and integration costs|
|Multinational enterprise|Regional controls, procurement evidence and a dedicated response agreement|Security review and private maintenance|

Suppose the last buyer pays $60,000 annually for a private instance. At $24,000 annual delivery overhead and 40 support hours per month costing $60 each, the remainder is $7,200 before acquisition and other expenses. A one-time $10,000 migration would consume that first-year remainder. Ask whether the same work returns at renewal.

## 14. Technical limitations

Averages hide bursts. Device counts hide shared use. A regional deployment can duplicate idle capacity. A free tier can teach developers while generating support costs even if no one upgrades. A local-only sample, spending alerts and a hard trial limit can bound exposure. A limit also needs a graceful failure mode during a lesson.

## 15. Research evidence and uncertainty

**Market sizing exercise, entirely hypothetical.** Total addressable market (TAM) counts distinct eligible organizations times plausible annual spend. With 1,000 organizations at $3,600, that gives $3.6 million. Serviceable available market (SAM) applies supported regions, integrations and procurement filters. At 20% eligibility it is $720,000. Serviceable obtainable market (SOM) adds a practical sales and retention constraint. Twenty retained accounts would imply $72,000 annualized. These R11 assumptions illustrate arithmetic only. One institution may buy once for many labs.

The broad IDC category included 70.3% display-less audio glasses in Q2 2026 (A23). Shipment counts cannot supply the organization denominator. Direct evidence would include approved budgets, invoices linked to the specific problem, observed support hours and renewal decisions.

## 16. Relationship to NexUP

NexNodes might incur variable hosting charges while a hypothetical NexEngine integration uses fixed team licenses. The team would carry consumption risk if usage grew without a fee change. Affordable self-service might coexist with paid institutional support if measured support and retention justified that split. No pricing recommendation follows.

## 17. Practical exercises

**[E11 · Paper exercise](../practical-exercises/module-exercises.md)** — A fictional lab pays $360 each month. Suppliers bill 300,000 calls at $0.00004 each, 200 GB-month at $0.03 and 60 server-hours at $0.20. Support costs $60 per hour. Ignore other costs except $12,000 monthly fixed expense. Compare two and six support hours. Calculate the zero-contribution threshold and account count needed to cover fixed expense in the two-hour case. Identify an omitted cost and a renewal signal.

**Expected outcome** — Distinguish metered expenses, labor, fixed costs and evidence of repeated value.

## 18. Founder reasoning exercises

Use your E11 work. Which payer would notice a missed lab? What if the university values predictable spending more than the cheapest average price? Explain which cost the provider would absorb and how the budget holder could compare it with retaining the current arrangement.

## 19. Knowledge assessment

Complete the five [M11 questions](../assessments/module-assessments.md) independently. Use the diagram here for the architecture item. Record unresolved assumptions in the [tracker](../study-tracker.md).

## 20. Module summary

Trace each number back to a user action, delivery obligation or contract. Track outcomes and renewal separately. A feasible positive contribution for one account still leaves acquisition, overhead and repeatability unresolved.

## 21. Completion criteria

Demonstrate a dimensionally correct calculation, identify the real decision maker and explain one scenario in which higher usage reduces contribution. State which numbers need buyer evidence.

## 22. References and further reading

[Verification register](../../03-datasets/source-verification-register.csv) · Evidence status at the R1 review on 13 December 2026. Check claim scope and limitations before applying any example.

- A23 · [IDC — IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/) · Directly verified
- A30 · [Nair et al. — Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification) · Directly verified
- B08 · [Photon — Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing) · Directly verified
- B12 · [Supabase — Realtime Pricing | Supabase Docs](https://supabase.com/docs/guides/realtime/pricing) · Directly verified
- D14 · [Unity — UGS Pricing](https://unity.com/products/gaming-services/pricing) · Directly verified
- D18 · [Immersal — Pricing - Immersal](https://immersal.com/pricing) · Directly verified
- D20 · [ArborXR — ArborXR Pricing: XR Device Management Plans](https://arborxr.com/pricing) · Directly verified
- D23 · [Unity Software — unity-20251231](https://www.sec.gov/Archives/edgar/data/1810806/000181080626000011/unity-20251231.htm) · Directly verified
- D27 · [AWS — Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/) · Directly verified

[Study library](../README.md) · [Glossary](../terminology-glossary.md) · [Next · M12](M12-technological-differentiation.md)
