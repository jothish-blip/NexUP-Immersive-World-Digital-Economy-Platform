# Can the same transaction support a worker, a business and the platform?

**Illustrative arithmetic only.** All amounts are USD over four weeks. The scenarios impose activity levels, costs and compensation. No probability, realized transaction, recommended price, tax assessment, headcount plan or forecast is attached to them.

## A worked example that joins both sides

A telecom firm buys confirmed resolutions from a service contractor (DAX054). The contractor pays an independent specialist. A customer who mistakes one router model for another may benefit from shared annotation, but a photograph may solve the same problem. Measure recontacts, first-time accuracy and customer effort. A paid resolution must exclude repeats for the same fault.

At 80 resolutions for $24 each, gross spend is $1,920. Expected refunds of $57.60 leave $1,862.40. The operator keeps $167.616 and the contractor receives $1,694.784. Subtract $960 gross specialist pay, $40 creator fees, $80 fulfilment, $16 other content and $120 allocated contractor cost. The contractor retains $478.784. The operator spends $81.60 on processing, $9.60 on other losses, $20 on infrastructure and $48 on service and moderation. Its $8.416 contribution falls to a **$46.584 deficit** after $55 allocated overhead. Combined residual is $432.20. This ignores other corporate expenses.

The worker delivers 36 hours and spends four preparing, six finding work, ten waiting and three training. From $960 subtract $76.80 external intermediation, $9.60 currency costs, $28.80 disputes and $52 for tools, connection, training and acquisition. That leaves $792.80 over 59 hours, **$13.44 per hour** before reserves. A purely illustrative reserve of $118.92 leaves $673.88. The external intermediation fee is an additional assumed cost of sourcing work through an intermediary. It does not accrue to NexUP. Remove it for a direct arrangement. Worker disputes here concern acceptance of work, distinct from a customer refund paid by the seller.

### Would changing the split fix it?

The [joint calculation](data/support_bridge.csv) asks what compensation would leave the worker $21.53 per hour before reserves, the US employee median in J01. This is a comparison point. Self-employment can also lack employer benefits and predictable hours. Holding basic unit costs constant, divide the target for all hours plus worker expense by 0.88, the assumed retained fraction. Subtract required compensation from the available proceeds. The minimum operator fee covers processing, risk, service and allocated costs. The maximum affordable fee leaves the contractor at zero after that compensation.

| Resolutions | Search and wait hours | Worker gross required | Minimum fee per case | Maximum fee per case | Combined residual |
|---:|---:|---:|---:|---:|---:|
| 40 | 16 | 1,013.26 | 3.37 | −6.75 | −404.66 |
| 80 | 32 | 1,894.03 | 2.68 | −3.60 | −501.83 |
| 80 | 16 | 1,502.58 | 2.68 | 1.30 | −110.38 |
| 80 | 8 | 1,306.85 | 2.68 | 3.74 | 85.35 |
| 120 | 16 | 1,991.90 | 2.45 | 3.98 | 183.90 |

A negative ceiling means even free platform access would leave the seller short. At 80 cases with ordinary waiting, changing the fee only reallocates a deficit. With eight fewer unpaid hours, the same 80 cases can support both sides under some splits. The original fee still leaves the operator short. A nonnegative interval establishes mathematical room only. No evidence establishes 80 buyers, the value of a service resolution, sustainable creator pay or willingness to accept the split.

## Eight transaction experiments

[Inputs](data/cases.csv) attach each budget and acceptance event to one Phase 04 case. [Outputs](data/transactions.csv) separate expenditure, returns, compensation, merchant receipts, platform income and cost. Here the low, middle and high columns show operator results after allocated overhead. The final column gives minimum orders for the operator using middle economics, with no capacity expansion.

| Unit and evidence question | Low | Middle | High | Middle seller result | Required orders |
|---|---:|---:|---:|---:|---:|
| Cabinet order · fewer returned misfits? | −61.91 | −2.04 | 121.86 | 381.04 | 21 |
| Learner session · practical transfer? | −58.65 | −28.20 | 26.55 | 183.20 | 161 |
| Design review · costly revisions prevented? | −57.12 | −11.32 | 67.18 | 316.32 | 13 |
| Template license · enough buyers after support? | −37.86 | −1.98 | 61.62 | 94.48 | 32 |
| Venue booking · preparation saved? | −89.83 | −53.24 | −0.39 | 175.84 | 28 |
| Service resolution · fewer repeat calls? | −76.74 | −46.58 | 5.27 | 478.78 | 523 |
| Admission · fewer unsuitable seats? | −92.38 | −66.00 | −2.40 | 774.00 | No finite volume |
| Custom module · accepted and reused? | −126.80 | −47.60 | 84.80 | 272.00 | 4 |

These outcomes follow the chosen assumptions. All eight operators lose after allocated cost in the middle case. A ticket produces $3.36 of fee revenue against $3.52 of variable costs, so another sale increases the loss. The resolution case yields only about 11 cents before fixed expense. Reaching 523 orders may require extra staff and capacity, invalidating that threshold. At 80 cases an additional three fee points moves $55.872 from contractor to platform, leaving combined surplus unchanged. This is a stress test, not a fee recommendation.

### Calculation rules

* Units times price gives gross transaction value (GTV). Expected returns reduce customer spend. Seller sales after returns equal that same amount. Never add those fields together. The platform retains a fraction of net sales. The seller pays workers and creators on original volume even when the customer obtains a refund. Other content means outside inputs such as licensed references. Fulfilment includes goods and external delivery. The asset seller is modeled as a reseller distinct from the artist.
* Seller contribution subtracts operator fees, pay, fulfilment and other content from net sales. Operator contribution subtracts 3% of original GTV plus $0.30 per charge, an additional 0.5% residual loss assumption, infrastructure and support from operator revenue. Losses exclude amounts already refunded. The payment cost is hypothetical. P16 lists different US rates. Each extra $0.19 per payment costs $15.20 at 80 charges before any percentage difference.
* The two fixed allocations are commitments to a single activity over four weeks, including setup, baseline maintenance and operational cover. Results after those allocations exclude shared corporate overhead, financing and tax. The minimum volume is fixed expense divided by positive unit contribution, rounded up. This assumes prices, service quality and marginal cost stay constant.
* Empty has zero charges with fixed cost preserved. Middle uses the input rows. Low halves orders, increases fulfilment, other content, infrastructure, support and fixed expense by 25%, and multiplies returns and residual loss by 1.5. High doubles orders, reduces those selected expenses 15%, lifts direct pay and royalties 10% and halves return and loss rates. These paired changes intentionally describe stressful and favorable combinations.
* Five additional runs isolate doubled volume, 25% higher selected costs, 25% higher compensation, doubled refund and loss rates, and three extra percentage points of platform fee. Compare within each activity. Varying volume at constant fee does not prove customers will accept that fee. The ticket and support examples illustrate why the direction of response matters.

## Income after the time nobody invoices

[Work assumptions](data/work_inputs.csv) and [worker calculations](data/worker_income.csv) cover seven contracts, including two alternatives for the same support occupation. The middle column before reserves is comparable in direction to a posted gross rate after deducting necessary freelance costs. Local employee protections and taxes complicate comparisons.

| Contract | Zero demand result before reserves | Low hourly after reserve | Middle hourly before reserve | Middle hourly after reserve | High hourly after reserve |
|---|---:|---:|---:|---:|---:|
| Guaranteed payroll | 3,444.80 | 18.30 | 21.53 | 18.30 | 18.30 |
| Support by resolution | −52 | 6.33 | 13.44 | 11.42 | 14.91 |
| Interpreter by session | −40 | 10.09 | 20.39 | 17.33 | 22.08 |
| Retained-sale commission | −42 | 2.27 | 7.86 | 6.68 | 12.53 |
| Trainer per learner | −58 | 4.31 | 12.02 | 10.21 | 15.31 |
| Project developer | −115 | 7.05 | 16.97 | 14.43 | 20.18 |
| Template royalty | −103 | 3.76 | 12.29 | 10.44 | 22.21 |

The guaranteed example uses J01's historical US median as an input and assumes an existing paid 160-hour roster, including standby and employer-provided tools. At zero demand the employer still owes that modeled wage. It is a separate contract alternative, never an assertion of an available job. For comparison J02's US interpreter median of $60,170 a year divided by an illustrative 2,080 hours gives $28.93. Even the high contractor illustration yields $25.97 before reserve. No exchange-rate or purchasing-power conversion makes these US figures suitable wage floors elsewhere.

The independent paths have 0%, 25%, 50% or 100% of putative capacity paid. Gross equals units times rate. Deduct fee, currency cost and disputed compensation independently as fractions of gross, then equipment allocation, connectivity, paid training and acquisition. A reserve of 15% of positive residual illustrates uncertainty about taxes and contributions. It is neither a tax rate nor a determination of take-home income. Include delivery, preparation, bids, unpaid waiting, training and any paid standby in hours. The artist also spends 40 hours building the item even at zero sales. No revenue is guaranteed for that work.

Low also raises worker cash overhead 25%, search and waiting 50% and dispute rates 50%. High cuts search and waiting 25% and halves disputes. At middle bookings a 20% rate cut reduces support earnings before reserve to $10.57 per hour. Doubling search and waiting alone yields almost the same result. Fixed expenses persist in the zero-demand case. Test actual unsuccessful proposals, interrupted sessions and withheld payouts through records before modeling dependable income.

Only the support bridge formally joins one worker's volume to a seller's ledger. Other scenarios represent alternative contracts and volumes. Do not add the rows into a forecast. Reproduce all outputs with `python3 -B model.py` from this directory. Phase 06 needs measured cohorts, capacity steps, customer acquisition, refunds after the observation window, working capital, currency, tax, benefit and local operating costs before financial feasibility can be assessed.
