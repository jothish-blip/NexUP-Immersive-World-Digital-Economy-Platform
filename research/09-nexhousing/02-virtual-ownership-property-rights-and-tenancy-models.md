# 02 · Virtual Ownership, Property Rights, Jurisdictions, and Tenancy Models

**Phase 09 · 23 December 2026 · Legal Frameworks, Ownership Boundaries & 14 Occupancy Arrangements.** Analyzes what "owning virtual property" actually means legally under United States contract/unconscionability doctrine (`Bragg v. Linden` `NH03`, `Linden Lab ToS` `NH01`), European Union `Directive (EU) 2019/770` (`NH09`), United Kingdom `Law Commission` "third category" property distinctions (`NH10`), and India's `CPA 2019`, `E-Commerce Rules 2020`, `IT Act 2000`, and `TPA 1882` (`NH11`), then specifies **14 non-speculative leasing/tenancy models (`TN01–TN14`)**. **Legal findings clarify unresolved statutes requiring qualified local counsel review before contract drafting (`EXP_H12`).**

[Rights & Jurisdictions CSV](data/rights_and_jurisdictions.csv) · [14 Tenancy Models CSV](data/tenancy_and_leasing_models.csv) · [Sources NH01–NH18](data/sources.csv)

---

## 1. User Expectations vs Enforceable Contractual Reality (`RJ01–RJ06`)

Platforms routinely market virtual spaces using real-world metaphors ("own your store", "buy virtual land"), yet across every major platform inspected (`Linden Lab NH01`, `Spatial NH04`, `Decentraland NH05`), users receive **a revocable software hosting and configuration service license**, never physical real-estate title (`SR03`, `R08`). Leaving that gap ambiguous breeds user betrayal upon account bans, creator withdrawals, or platform insolvencies (`Rec Room`, `Workrooms`, `ENGAGE XR` `P04-UQ07`).

NexHousing protects both parties cleanly by codifying **four separable legal layers**:
1. **Occupancy License (`NexHousing` Layer 2/3):** Contractual permission to inhabit, brand, and invite visitors into an allocated bounded volume for an explicit duration (`monthly, annual, metered hour, or indefinite free tier`), expressly labeled *Space Occupancy & Configuration Agreement* rather than property deed (`RJ01`).
2. **Independent User Content & Furnishings (`Layer 4` `RJ02`):** Non-infringing textures, `.glb/.usd` product SKUs, and user furnishings created or uploaded by tenants remain **owned by the tenant/creator**, stored outside any single space's tenancy clock so rental non-renewal locks the storefront shell **without forfeiting personal assets or order histories (`J05`, `O05`, `O57`)**.
3. **Master Template License Separation (`Layer 1` `RJ03` / `INT08`):** Architects/creators retain underlying catalog IP while granting time-consistent display copies; tenants own Layer 3 customization parameters (`logo positions, swatch picks, ACLs`) without unlocking illegal resale of raw creator master geometry.
4. **Business Data Controller Rights (`RJ05`):** Customer orders, CRM logs, and university assessment transcripts follow `GDPR Art. 20` / `India DPDP Act 2023` portability rules — operators (`landlords/mall hosts`) or NexUP can **never hold merchant customer records hostage over disputed lease bills**.

---

## 2. Multi-Jurisdictional Analysis (`US · EU · UK · India`) & Questions for Legal Counsel (`RJ07–RJ10`)

| Jurisdiction | Governing Authority & Mechanism (`Sources`) | Core Constraint on NexHousing Contracts | Unresolved Questions Assigned to Local Legal Counsel |
|---|---|---|---|
| **United States (`RJ07`)** | `Bragg v. Linden Research` (`487 F. Supp. 2d 593` `NH03`); State Unfair Competition / California Contract Law; `NH01` ToS | Even explicit clickwrap "license-only" ToS fails judicial scrutiny when paired with **procedurally & substantively unconscionable one-sided arbitration** or uncompensated arbitrary confiscation of paid user value | Do prepaid unused virtual-space deposits trigger state unclaimed-property escheatment rules after prolonged inactivity (`J31`)? Can explicit "virtual land" labels constitute deceptive marketing without prominent disclaimers? |
| **European Union (`RJ08`)** | `Directive (EU) 2019/770` Digital Content & Digital Services (`NH09` European Commission official summary) | Binds consumer digital hosting **whether paid in money OR personal data**; mandates objective performance conformity, security updates, fee-free termination on adverse layout changes, and post-exit return of non-personal user content | Which EU Member States extend consumer conformity/modification withdrawal protections to solo micro-merchants leasing virtual booths (`O12`)? What runtime telemetry counts as exempt security maintenance vs data-as-price? |
| **United Kingdom (`RJ09`)** | `Law Commission Digital Assets` (`NH10` Final Report project) | Clarifies "third category" personal property for **rivalrous cryptographic objects**, distinguishing them cleanly from non-rivalrous contractual cloud database grants | Ensuring clear consumer disclosure so NexHousing's non-blockchain occupancy records cannot be mischaracterized as rivalrous financial assets (`FCA / consumer duty`) |
| **India (`RJ10`)** | `Consumer Protection Act 2019`, `Consumer Protection (E-Commerce) Rules 2020`, `IT Act 2000 §10A/§79`, `Transfer of Property Act 1882 §5` (`NH11`), `Income Tax §194-O / CGST §52` (`P06 TF10`) | Virtual room allocations are digital services (not immovable `TPA §5` property); `CPA 2019 §2(46)` voids unfair one-sided forfeiture clauses; `E-Commerce Rules` mandate published INR terms, cancellation transparency, and **48h acknowledgement / 30d grievance redressal** | If commercial sub-leasing commissions flow through mall operators (`TN10/11`), does NexUP trigger E-Commerce Operator (`0.1% §194-O TDS` / `0.5% TCS`) filings even when physical order payments go merchant-direct (`Phase 13`)? |

---

## 3. Fourteen Non-Speculative Occupancy & Leasing Models (`tenancy_and_leasing_models.csv`)

Replacing fixed-plot virtual land speculation with **utility-aligned occupancy agreements**:

- **Personal & Community (`TN01–TN02`):** `TN01` **Free Baseline Personal Space** (elastic hibernated, `0` commercial rights, zero idle GPU burn) paired with optional `TN02` **Monthly/Annual Residential or Creator Plus** for expanded guest capacity & persistent studio snapshots (`Minecraft Realms` / `SL Plus` `$11.99/mo` comparator, zero expiration ransom on downgrade).
- **Elastic, Time-Boxed & Event Spaces (`TN03–TN06`):** `TN03` **Short-Term Pop-Up (`1–30` days)** for seasonal drops; `TN04` **Pay-Per-Use Metered Consultation Room** billing strictly active runtime (`0` paused compute charges); `TN05` **Scheduled Calendar Reservation** (`Cloudbeds NH17` deterministic conflict locking for labs/consultations); `TN06` **Event-Based Burst Venue** spinning up capacity strictly during scheduled show hours (`HS08` defeats paying `28` idle days/month!).
- **Institutional, Enterprise & Long-Term (`TN07, TN09, TN12, TN13`):** `TN07` **Institutional Campus License** (`HS07` active-term + cold off-semester break archive); `TN09` **Shared Co-Working Per-Seat Pass** with instant SSO offboarding (`O119`, capped against `Gather $12/seat` ceiling `NH14`); `TN12` **Multi-Year Digital Twin Stewardship** (`Omniverse C85`); `TN13` **Pure Usage-Based Metered Studio Tier** with hard spend caps preventing surprise bill shock (`NH13`).
- **Commercial Stores, Multi-Tenant Malls, Subleases & Turnkey Services (`TN08, TN10, TN11, TN14`):** `TN08` **KYB-Verified Commercial Storefront**; `TN10` **Multi-Tenant Commercial Mall Building** separating operator shell responsibility from isolated merchant shops (`J07`, innocent-tenant protection during operator suspension `DSP10`); `TN11` **Authorized Cascading Subleasing** (`sublease_end <= master_end`, `>=14d` cascading transition notice); `TN14` **Creator-Managed Turnkey Property Service** enabling creators to earn legitimate real-world service income building & maintaining spaces for non-technical SMEs (`INT08`).
