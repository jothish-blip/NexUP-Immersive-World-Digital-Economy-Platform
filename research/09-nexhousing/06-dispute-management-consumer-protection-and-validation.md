# 06 · Property Dispute Management, Consumer Protection, and Validation Requirements

**Phase 09 · 23 December 2026 · 17-Case Failure Matrix, Consumer Safeguards & 13 Strictly Unexecuted Validation Protocols.** Resolves every contractual expiry, unauthorized customization, sublease chain failure, legal takedown, and platform shutdown scenario (`DSP01–DSP17`) while separating independent tenant assets cleanly from hosting tenancy, then defines **13 empirical & tabletop validation experiments (`EXP_H01–EXP_H13`)** marked strictly **PROPOSED / NOT EXECUTED (`D0`)**.

[17 Dispute Cases CSV](data/disputes_and_failures.csv) · [13 Unexecuted Experiments CSV](data/cross_system_and_validation.csv) · [Phase 04 Experiments](../04-consumer-business-demand/28-datasets/future-experiment-register.csv)

---

## 1. Guiding Governance Rules (`Bragg`, `EU 2019/770`, `India CPA 2019`)

1. **Lease Termination Never Destroys Independent Assets (`DSP01`, `DSP09`, `DSP14`, `J05`, `O05`):** Non-payment or natural contract expiration revokes *hosted public room allocation* after a transparent `14–30` day retry grace window, freezes room state cleanly in cheap cold storage (`HS01`), and preserves unconditional user self-service download of Layer 4 user-owned assets (`glTF/USD`, furniture, customer order CSVs, LMS grades) for a minimum `30–90` day window (`Minecraft Realms` 18-mo precedent `C23`).
2. **Sharp Boundary Between Legal Removal vs Voluntary Deprecation (`Phase 08` Rule Applied):**
   - *Mandatory Legal / Safety / DMCA Takedown (`DSP06`):* Infringing meshes, counterfeit brands, malware scripts, or unlawful content are disabled globally immediately upon verified notice (`substituted cleanly by safe placeholder framing`), shielding non-infringing neighbor items inside the same shop.
   - *Voluntary Creator Catalog Sunset (`DSP11`, `INT08`):* A template author retiring a catalog product stops *new* sales while preserving paid active tenants' valid runtime snapshots until contract term end (`90-day` migration bridge).
3. **Shielding Innocent Mall Merchants From Bad-Actor Landlords (`DSP10`, `J07`):** Suspending a third-party mall operator (`AC01`) isolates the operator's edit/leasing console **without instantaneously blackholing compliant paying shop tenants inside the building**, granting a `30-day` direct-URL migration bridge (`O59`).

---

## 2. Seventeen-Case Dispute & Failure Containment Matrix (`disputes_and_failures.csv`)

| Cluster & Case IDs | Failure / Dispute Trigger | Technical Containment | Recovery & Consumer Protection Outcome |
|---|---|---|---|
| **Billing & Natural Expiry (`DSP01`, `DSP08`, `DSP09`)** | Unpaid rent (`DSP01`); unusable latency refund claim (`DSP08`); end of term (`DSP09`) | Seal door & unlist directory cleanly; freeze live room to cold `R2`; capture objective conformity/latency logs (`NH09`) | `14–30d` retry grace (`DSP01`), processor pro-rata SLA refund (`DSP08`), free self-service `Layer 4` export (`DSP09` / `O57`) |
| **Termination & Deadlock (`DSP02`, `DSP04`, `DSP05`)** | Arbitrary suspension (`DSP02`); conflicting owners/heirs (`DSP04`); rogue staff tamper (`DSP05`) | Write-freeze ownership changes (`J32`); synchronous `INT10` role revoke; audit-tagged `Bragg`-compliant clause cite (`NH03`) | Independent review appeal (`O25`), court/corporate-resolution unlock (`O42`), `1`-click rollback to pre-tamper `release_id` |
| **Sublease & Fraud (`DSP03`, `DSP07`, `DSP10`)** | Unauthorized sublease (`DSP03`); scam mall listing (`DSP07`); suspended operator (`DSP10`) | Block creation missing `sublease_flag`; pre-publish KYB gate (`J06`); isolate `operator_id` cleanly (`J07`) | Fraud refunds + `14–30d` direct migration bridge protecting innocent shopkeepers (`DSP03/10`) |
| **Content IP & Upgrades (`DSP06`, `DSP11`, `DSP13`, `DSP14`)** | DMCA/stolen asset (`DSP06`); voluntary creator exit (`DSP11`); breaking `v2` template (`DSP13`); locked locker (`DSP14`) | Swap ONLY infringing file (`DSP06`); lock active tenant to immutable `release_id` (`INT01`); segregate independent `Layer 4` locker | Counter-notice appeal (`O74`), `90d` sunset bridge (`DSP11`), opt-in `v2` diff rollback (`DSP13`), move paid goods to free room or `.glb` (`O05`) |
| **Privacy, Outages & Insolvencies (`DSP12`, `DSP15`, `DSP16`, `DSP17`)** | Outage split-brain (`DSP12`); stalking/secret recording (`DSP15`); closed shop (`DSP16`); **NexUP shutdown (`DSP17`)** | Hold writes & replay revocations pre-unlock (`J35` `O87`); `1-click` link-kill & block (`O26/55`); closeout receipt preservation (`O86`); zero-egress cold export (`HS12`) | Idempotent restore (`DSP12`), GDPR/DPDP 72h alert & unseen exit (`DSP15`), buyer PA/order logs separated (`DSP16`), **`>=60d` pre-funded open `.glb/.usd` export SLA (`DSP17`, `P04-UQ07`)** |

---

## 3. Thirteen Conceptual Validation Experiments (`EXP_H01–EXP_H13` — Strictly UNEXECUTED)

> **Epistemic Status:** None of the `13` experiments below have been executed. They define exact operational tests, success gates, and explicit falsification thresholds before Phase 15–17 builds or capital deployment.

1. **`EXP_H01` Virtual Home Demand & Retention (`O05, P04-UQ05, J04/05`):** Non-leading DCE (`free baseline` vs `$5–$15/mo` capacity) + 4-week non-gamer diary with zero resale promise (`Pass: >=15% D30 return or positive unit WTP; Fail: <5% return / $0 WTP`).
2. **`EXP_H02` Commercial Storefront Merchant ROI (`O58, P04-UQ02, J06`):** `90`-day retail A/B net margin against Shopify `2D` baseline (`NH15`) (`Pass: >=70% 90d renewal intent + net margin lift > rent fee; Fail: $0 sales uplift`).
3. **`EXP_H03` Institutional Campus & Vendor Solvency Audit (`P04-UQ07, F08`):** University IT/CISO review testing GDPR/DPDP isolation, `WCAG 2D` parity & wind-down export covenants (`Pass: CISO sign-off + >=1yr letter; Fail: lock-in/K-12 budget reject`).
4. **`EXP_H04` Tenant Customization Usability (`J04, O56, FPT-04`):** Unassisted `<30m` Layer 3 storefront setup & private lock test (`Pass: >=80% valid config `<30m` with `0` leaked ACLs`).
5. **`EXP_H05` Multi-Tenant Mall Isolation Drill (`J07, O59`):** `10`-shop mall boundary stress + simulated operator suspension (`Pass: 0 overlaps; innocent shops unaffected by operator freeze`).
6. **`EXP_H06` Lease Expiry & Data Preservation (`J05, J32, O57, O84`):** Force expiry/delinquency on populated stores (`Pass: 100% Layer 4 UGC + order CSVs export intact while Layer 1 master locks`).
7. **`EXP_H07` Concurrent Transfer & Double-Booking Race (`O42, O84`):** Parallel overlapping buyout & reservation requests across shards (`Pass: 1 atomic commit winner, 0 double-bookings`).
8. **`EXP_H08` Instant Access Revocation (`O56, O108, O119`):** Revoke live employee/forwarded link mid-voice session (`Pass: peer evicted from audio & scene within provisional <5s design target, 0 cache leaks`).
9. **`EXP_H09` Non-Speculative Occupancy Renewal Cohort (`A07, P04-UQ05`):** Flat rent vs elastic pay-per-event cohort renewal without resale upside (`Pass: >=75% 90d active cohort retention`).
10. **`EXP_H10` Active vs Dormant Hibernation Compute Telemetry (`O02, HS01–03`):** Load test `1,000` WebSocket idle/waking rooms (`Pass: verifies actual idle duration charges & measured cold wake latency against provisional <2s / NH13 baseline targets`).
11. **`EXP_H11` Template v2 Upgrade & Safe Rollback (`O14, O107, O117`):** Upgrade populated storefront shell and trigger rollback (`Pass: slot diffs flagged cleanly pre-apply; 100% Layer 3/4 preservation`).
12. **`EXP_H12` Multi-Jurisdiction Legal Counsel Tabletop (`A07, NH03/09/11`):** External US/EU/India legal counsel walkthrough against `DSP01–17` (`Pass: zero statutory unfair-forfeiture, consumer-conformity, or ECO tax blindspots`).
13. **`EXP_H13` External Cross-Platform Re-Import Round-Trip (`VC05, O05, J33`):** Export `10` rooms (`glTF/USD + JSON`) cleanly into Blender / Three.js (`Pass: 100% meshes, PBR materials & spatial placements load intact outside NexUP`).
