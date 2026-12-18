# Supplier costs and illustrative business economics

14 December 2026 · USD per month unless specified. These are two separate exercises. A supplier meter is a published way to count resource use. A customer outcome is a reason someone might pay. No NexUP price, actual customer, available financing or forecast is implied.

## A · Public supplier observations

[Rate sheet](../../03-datasets/phase09-supplier-rates.csv) · [Usage assumptions and outputs](../../03-datasets/phase09-usage.csv)

[Cloudflare R2 Standard](https://developers.cloudflare.com/r2/pricing/) and [Workers Standard](https://developers.cloudflare.com/workers/platform/pricing/) list account-level rates without a geographic multiplier in these tables. Neither table quotes an India deployment. Pages updated 8 December 2026. The R2 table displays $0.0185. Its transition notice specifies $0.015 per GB-month before the change, $0.0185 for new or restarted pay-as-you-go subscriptions from 1 January 2027 and for earlier subscribers from 15 March 2027. Contract renewals differ. Reconfirm before use.

Each profile is a separate account with all included quantities unused. Assume constant average storage, one Standard bucket, no retrieval tier, no other products and direct Internet delivery. R2 lists no direct egress fee. Connected services, other providers, taxes, currency conversion, domain names, logging and support are outside this example. Use paid Workers for the three nonstudent profiles. The student uses storage alone.

| Profile | GB-month | Writes M | Reads M | Calls M | CPU ms/call | Current USD | After transition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Student | 3 | 0.01 | 0.1 | 0 | 0 | 0.0 | 0.0 |
| Independent | 50 | 0.1 | 1 | 1 | 4 | 5.6 | 5.74 |
| Studio | 510 | 3 | 25 | 20 | 5 | 31.3 | 33.05 |
| Enterprise | 5010 | 21 | 210 | 120 | 8 | 293.6 | 311.1 |

M means millions. Subtract the included 10 GB-month, one million Class A operations and ten million Class B operations. Floor each remainder at zero, round each positive remainder up to a whole billing unit and multiply by storage rate, $4.50 and $0.36 respectively. Assume each write and read maps to one A and B operation respectively. Multipart actions and lists may alter that mapping.

For dynamic Workers requests add $5, $0.30 per million above ten million and $0.02 per million CPU milliseconds above 30 million. Studio CPU consumption is 20 million × 5 ms. Its account costs $9.40 for Workers, $14.40 for operations and $7.50 for storage. Total $31.30. Do not multiply the included allowance by the number of end users on a shared account.

[AWS Lambda example 1](https://aws.amazon.com/lambda/pricing/) is a different US East (N. Virginia) x86 workload. Three million requests × 0.12 seconds × 1.5 GB equals 540,000 GB-seconds. Applying the example’s eligible allowances gives 140,000 × $0.0000166667 plus two × $0.20, about $2.73. Other services, traffic and storage are extra. CPU milliseconds and allocated memory-duration are different measures. No ranking follows. For a GPU compare the device-hour with host, minimum reservation, queue and transfer charges. [Earlier supplier evidence](../../03-datasets/source-verification-register.csv) includes C19, B08 and D14. No current GPU quote is assumed.

## B · Business stress cases

[Inputs and outputs](../../03-datasets/phase09-finance.csv) · [28 sensitivities](../../03-datasets/phase09-sensitivity.csv) · [Phase 08 assumptions](../../13-technology-infrastructure-research/engineering-planning/scenarios.md) · [Phase 07 bounded comparisons](../../03-datasets/engineering-resource-assessment.csv)

A payer unit means one paid seat, team, organization or workshop group, not a distinct company count. All quantities are invented for arithmetic only. Low, base and high vary scale and intensity together. They are neither probabilities nor demand estimates.

| Scope | Assumed monthly amount per unit | Usage per payer | Incremental unit allowance | Extra support per payer | Shared monthly overhead |
|---|---:|---|---:|---:|---:|
| Local | 25 | Checks | 0.01 | 6 minutes | 850 |
| Hosted | 250 | Active room hours | 0.12 | 45 minutes | 3,000 |
| Regional | 3,000 | Tenant compute hours | 0.15 | 480 minutes | 35,000 |
| Experience | 120 | Facilitated sessions | 5 | 45 minutes | 2,200 |

The first three scopes reuse each matching Phase 08 one-time economic estimate, monthly nonlabor floor, standing operations hours and hourly rates ($50, $60, $80). Local uses the earlier MA comparison as a lower-bound proxy, excluding full productization. For this stress exercise treat previous operating allowances as reserved readiness. Add only new work above that reservation. If actual supplier bills already include some modeled delivery, replace overlapping lines before relying on any result.

The fourth scope is a new illustrative workshop. Build allowances of $12,000/$48,000/$150,000 represent 300/1,200/3,750 hours at $40. Standing content, moderation and support use 20/100/400 hours plus $100/$500/$2,400 in service allowances. The $5 session increment assumes shared facilitation. Dedicated staff could cost substantially more. Use a separate model for personal, physical or regulated deployments.

Overhead is a rough allowance for ongoing engineering, documentation, research, administration, security and legal review. No adequacy is assumed. The floor covers reserved computing, storage, network, AI, licences and monitoring where applicable. Hardware and fixtures appear in earlier setup estimates. Capital expenditure buys longer-lived assets, while operating expenditure maintains activity. The model uses economic values, without accounting capitalization or depreciation.

| Case | Payers | Usage each | Revenue | Delivery | Contribution | Fixed | Result | Break-even units |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Local-Low | 10 | 5 | 250 | 50.5 | 187.0 | 950 | -763.0 | 51 |
| Local-Base | 80 | 15 | 2000 | 412.0 | 1488.0 | 1100 | 388.0 | 60 |
| Local-High | 300 | 30 | 7500 | 1590.0 | 5535.0 | 1480 | 4055.0 | 81 |
| Hosted-Low | 8 | 100 | 2000 | 456.0 | 1444.0 | 4280 | -2836.0 | 24 |
| Hosted-Base | 60 | 250 | 15000 | 4500.0 | 9750.0 | 8280 | 1470.0 | 51 |
| Hosted-High | 180 | 500 | 45000 | 18900.0 | 23850.0 | 20250 | 3600.0 | 153 |
| Regional-Low | 10 | 1000 | 30000 | 7900.0 | 20600.0 | 57000 | -36400.0 | 28 |
| Regional-Base | 70 | 3000 | 210000 | 76300.0 | 123200.0 | 121800 | 1400.0 | 70 |
| Regional-High | 220 | 7000 | 660000 | 371800.0 | 255200.0 | 358000 | -102800.0 | 309 |
| Experience-Low | 8 | 2 | 960 | 320.0 | 592.0 | 3100 | -2508.0 | 42 |
| Experience-Base | 90 | 4 | 10800 | 4500.0 | 5760.0 | 6700 | -940.0 | 105 |
| Experience-High | 350 | 8 | 42000 | 24500.0 | 15400.0 | 20600 | -5200.0 | 469 |

### Reproduce any row

1. Revenue proxy = paying units × assumed amount. Direct variable delivery = paying units × (usage per unit × incremental allowance + support minutes × hourly rate ÷ 60).
2. Leakage is an assumed 5% of billings for payment costs, credits and refunds. Contribution = revenue proxy − variable delivery − leakage. Contribution margin is contribution divided by revenue. Fixed monthly costs = standing hours × hourly rate + floor + overhead.
3. Monthly economic result = contribution − fixed costs. Break-even units = fixed costs divided by positive contribution per payer, rounded up. No finite break-even exists at nonpositive unit contribution. This calculation assumes constant usage mix and no capacity step.
4. Gross profit convention for this exercise subtracts leakage, delivery, floor and standing operations labor from billings. Gross margin divides that amount by billings. The hosted base gives $15,000 − $750 − $4,500 − $480 − $4,800 = $4,470 or 29.8%. Subtract overhead for $1,470. Gross and contribution are intermediate views of the same spending. Never add them together.
5. For a flat twelve months after launch, multiply result by 12 and subtract build once. Hosted base gives −$69,860. This excludes ramp, tax, financing, acquisition and unplanned incidents. Cash flow counts actual receipts and payments when settled. A delayed invoice can leave a funding gap even with positive modeled contribution. Unpaid founder time is economic cost without immediate cash outflow.

Actual acquisition cost would divide attributable sales and outreach spend by new paying accounts. Retention measures how many eligible starting accounts remain at period end, excluding new arrivals. Neither is measured. Replacing five lost teams at an assumed $300 each consumes $1,500 and wipes out the hosted base surplus. No conversion or churn rate is inferred.

### Failure cases

Each sensitivity changes one base input. Halve payers without shrinking standing costs. Double metered use or support independently. Proxy half utilization at unchanged throughput by doubling reserved nonlabor cost, an intentionally broad estimate. Raise only the metered rate 25% for a supplier shock. Add 50% of build for longer development at the same blended cost, leaving steady operations unchanged. Model an upstream change as 20 additional maintenance hours each month.

Hosted base falls to −$3,405 at half adoption and −$1,230 at double support. Regional high loses $102,800 a month because each fixed-fee organization consumes much more capacity. All three first-party cases lose money. Avoid extrapolating the local surplus to a scalable business. Reserve recovery, provider migration, incident credits and moderation explicitly before considering any real commitment.
