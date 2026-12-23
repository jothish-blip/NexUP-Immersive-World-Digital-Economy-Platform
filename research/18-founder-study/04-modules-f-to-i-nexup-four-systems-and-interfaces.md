# 04 · Tier 3 NexUP Core Systems: Modules F, G, H & I (`NexWorld, NexEngine, NexHousing & NexNodes`)

> **Tier Overview (`~12.5 Hours`):** Maps technical fundamentals (`Areas A–E`) cleanly onto NexUP's four internal product systems (`R01–R32`), proving why strict ownership boundaries across **Experiences (`F`)**, **Authoring (`G`)**, **Space Rights (`H`)**, and **Execution Ledger (`I`)** prevent catastrophic tenant, legal, and billing failures.

---

## Cross-System Architecture Overview (`INT01–10`, `XSYS01–03`, `NXH-IF01–06`, `NN-IF01–09`)

```mermaid
sequenceDiagram
    participant U as Participant (NexWorld)
    participant E as Authoring (NexEngine)
    participant H as Rights & Leases (NexHousing)
    participant N as Authority & Ledger (NexNodes)
    E->>N: Upload glTF/JSON Preset (`INT01` -> Scan + Hash `SHA-256`)
    N-->>E: Immutable `release_id` Registered (`Layer 1`)
    H->>N: Verify Operator (`L2`) vs Tenant (`L3`) Boundary (`NXH-IF01..05`)
    U->>N: Open URL (`BP-01`) -> Authenticate `<5m` Persona or LTI SSO (`NN-IF01`)
    N-->>U: Check `revocation_epoch` -> Wake Room + Send `Layer 1-3` Scene
    U->>N: Order (`PS01` Own Acquirer) or Submit LTI Grade (`PS07` / `NN-IF02`)
    N->>N: Record Double-Entry `Debits==Credits` (`L4`) Outside Operator Scope
```

---

## Module F · NexWorld architecture (`Area F` · `~3.0h` · Phases `01, 07, 11, 12`)

1. **Prerequisites:** Areas A–E.
2. **Definitions:** **4-Plane Decoupling** (`cold persistence`, `on-demand simulation`, `AOI sync`, `client GPU rendering`), **Environment Facets (`EN01–17`)**, **Alias Isolation (`SA02`)**, **Mandatory `2D` Parity (`REQ-MVP-10`)**.
3. **Mechanism:** Every of NexWorld's `17` functional facets (`EN01–17`) resolves via **direct deep URL (`PL10`)** OR optional world discovery (`zero mandatory pedestrian commute before utility`). Social identity aliases (`SA02`) remain isolated from verified work credentials, `<18` university learners stay sandboxed inside `LTI 1.3 SSO` (`0` ad cookies), and **zero compulsory streak decay (`SA06`)** allows free departure (`1`-tap `FB12`) anytime (`O83`).
4. **Source Examples & Negative Evidence:** Phase 07 traces **all `419` ISIC classes** (`176` candidate + `87` conditional + `122` unsuitable `2D/physical` + exact `34` unmapped residuals) and all **`105` `DAX` cases** cleanly, rejecting always-on cities (`CAND-10`, `0.7%` mobile `D30` retention in `Rec Room` comps).
5. **Worked Example:** For `AP14` (buying a sofa with family, `N<=4`), skipping a `200m` `3D` mall spawn (`+4 min` mobile wait) in favor of `1`-tap shared URL preserves household consensus while hitting the `<22 MB` wire cap (`OPT-03`).
6. **Trade-Offs:** Ambient serendipity (`walking districts`) vs high-intent conversion speed (`A15`: `EXP-05/09` must prove whether walking beats direct deep links!).
7. **Practical Exercise & Rubric (`LAB-05`):** Walk through `AP13/14`, `AP05`, and `AP01` via [`BP-01..BP-06`](../17-mvp-product-development/03-mvp-architecture-blueprint-and-functional-specs.md) — identify where `2D` parity takes over if WebGPU fails. (*Rubric must show semantic DOM checkout works cleanly without `<canvas>`.*)
8. **Knowledge Check & Decision (`Q-F1..2`):** See [Report 08](08-practical-labs-assessments-rubrics-and-glossary.md#area-f). Decide whether to block anonymous product previews behind avatar creation (`Reversal: >15% high-intent bounce EXP-09`).

---

## Module G · NexEngine and creator ecosystems (`Area G` · `~3.0h` · Phases `01, 08, 15`)

1. **Prerequisites:** Area F + Area C (`glTF / KTX2`).
2. **Definitions:** **Declarative JSON+glTF Presets (`WBS-02`)**, **Immutable `release_id` (`PUB05`)**, **Capability Sandboxing (`Wasmtime + cgroups`)**, **`XSYS01–03`** interfaces.
3. **Mechanism:** Instead of building a proprietary engine (`Unity` burned `50.3%` rev on R&D `F04`; `GDC 23%` failure risk) or trusting arbitrary JS scripts (`Phase 15 WARN-P15-V8-BUFFER`: Node `Buffer.alloc(4MB)` bypassed V8 heap limits cleanly until external `169 ms` kills!), NexEngine (`Stage 1`) ships **no-code JSON room presets (`<30 min EXP-10`)** compiled to immutable `SHA-256` bundles while deferring programmable scripting safely to OS-cgroup-isolated **`Wasmtime`** (`ADR-03`, `Stage 3+`).
4. **Source Examples & Negative Evidence:** Phase 08 documents **`81.6%` of UEFN creators earning `<\$100/yr`** and `Roblox DevEx` median around `\$1,500/yr` (`E01`) — proving passive consumer revenue-sharing cannot sustain creators pre-buyer density. Commissioned B2B packs (`\$1.5k–\$4k`) beat speculative marketplace cold-start Day-1.
5. **Worked Example `[ILLUSTRATIVE]`:** An artist publishes a clinic template (`Layer 1`). `30` clinics customize rooms (`Layer 3`). If the artist voluntarily retires (`PUB08/DSP11`), *new* listings pause while active tenant snapshots (`L3`) continue cleanly — *unlike* a verified statutory DMCA infringement (`DSP06`), which quarantines infringing assets immediately while preserving unrelated tenant SKU receipts (`L4`).
6. **Trade-Offs:** Beginner simplicity (`fixed presets`) vs developer freedom (`imperative scripting`).
7. **Practical Exercise & Rubric (`LAB-03`):** Inspect [`bench_sandbox_sec.mjs`](../15-technology-selection-experiments/harness/bench_sandbox_sec.mjs) (`Buffer.alloc` bypass) — explain why `Node worker_threads` cannot safely host untrusted marketplace UGC scripts without Linux `cgroups` and Wasmtime `MemoryLimiter`.
8. **Knowledge Check & Decision (`Q-G1..2`):** See [Report 08](08-practical-labs-assessments-rubrics-and-glossary.md#area-g). Decide between opening open third-party creator script splits (`CAND-07`) Day 1 vs manual certified packs + `PS01` (`CAND-05`).

---

## Module H · NexHousing and digital property (`Area H` · `~3.0h` · Phases `01, 09, 13`)

1. **Prerequisites:** Areas F & G.
2. **Definitions:** **5-Layer Property Segregation (`L1 Creator -> L2 Operator -> L3 Tenant Customizations -> L4 Independent User Assets/Receipts -> L5 Ephemeral Runtime`)**, **Non-Speculative Hosting License**, **Synchronous Enterprise Offboarding (`INT10` / `NXH-IF04`)**.
3. **Mechanism:** Virtual spaces are **contractual usage licenses** governed by US (*Bragg*), EU (`Directive (EU) 2019/770`), UK (`Property (Digital Assets etc.) Act 2025`), and India (`CPA 2019` unfair-contract protections) — NOT blockchain deeds or speculative scarcity. Separating `L1–L4` cleanly guarantees: *(a)* a shopping mall landlord (`L2`) CANNOT read merchant (`L3`) sales books (`AC01/02`), *(b)* banning an operator (`DSP10`) grants innocent shops a `30`-day portable export migration, and *(c)* expired leases (`DSP01`) preserve `.glb/.usd + CSV` `L4` exports (`O57`, `EXP_H06`).
4. **Source Examples & Negative Evidence:** Phase 09 (`PH-X01`) records `-89%` to `-95%` Web3 virtual-land crashes; `HS06` sweep (`SW-MALL-VAC-40`) proves commercial malls go cash-negative below **`~45%` paid booth occupancy**; `HS10` misses profitability when disputes and vacancy (`55%`) erode fees (`-\$73.4k/mo` FCF).
5. **Worked Example `[AUDITED P09 HS05 vs HS04]`:** Running commercial workspaces with `24/7` dedicated GPUs (`HS04`) loses **`-\$936,900/mo` FCF**, whereas hibernated client-first spaces (`HS05`, incl. explicit `5%` optional cloud GPU priced at `\$42,867.70/mo`) reach `+\$18,300/mo` FCF ONLY above `~7,671` paying commercial tenants.
6. **Trade-Offs:** Expandable private rooms (`zero artificial scarcity`, `O22`) vs hype-driven artificial plot auctions (`unsustainable without continuous new speculators`).
7. **Practical Exercise & Rubric (`LAB-03`):** Trace `DSP10` (landlord banned for fraud) across `L1–L4` and list what stays intact, what freezes, and which party triggers exports.
8. **Knowledge Check & Decision (`Q-H1..2`):** See [Report 08](08-practical-labs-assessments-rubrics-and-glossary.md#area-h). Decide whether lease expiry (`unpaid monthly rent`) deletes customer receipts and user-uploaded furniture immediately vs `30–90` day cold archival export (`Statutory breach under EU 2019/770 / CPA 2019`).

---

## Module I · NexNodes and backend engineering (`Area I` · `~3.5h` · Phases `01, 10, 13, 15`)

1. **Prerequisites:** Areas D–H.
2. **Definitions:** **Modular Monolith ACID Core**, **Transactional Outbox + `idempotency_key`**, **Double-Entry Ledger (`Debits == Credits`)**, **`600ms` ERP Circuit Break (`EXP_I05`)**, **`NN-IF01..09`**.
3. **Mechanism:** NexNodes cleanly isolates strong consistency (`Serializable ACID Postgres`: bookings, `100`-thread `1/99` fencing locks, `PS01` webhook dedupe, `debited == credited`) inside one modular core, while delegating high-frequency ephemeral positions to pooled `WebRTC` workers (`AOT Go or Rust` pending Linux CI validation `ADR-02`). If an external merchant inventory API stalls (`>600 ms`), checkout fails gracefully to verifiable outbox/manual confirmation without stuttering multiplayer frames (`<=0.10 ms` tick preserved in `Phase 15 P15-EXP-PAY-LEDGER`).
4. **Source Examples & Telemetry (`[PHASE 15 LOOPBACK + P16 AUDIT]`):**
   - **Loopback Burst Proof (`Phase 15 P15-EXP-PAY-LEDGER`):** `1,000` concurrent burst checkouts (`10` orders × `100` retries) produced strictly **`10` unique settlements (`Debits == Credits == 19,990` cents, `0` double charges)**, `1/99` strict lease `HTTP 409` fencing, and **`HTTP 401`** rejection of tampered HMAC webhooks.
   - **Critical Warning (`P16-AUD-03`):** `1,000` rooms simulated in `1.26 ms` C++ (`2.56 MB` RSS) vs `1.79 ms` Node (`85.5–211.6 MB` RSS spike) proves compute efficiency ONLY — NEVER extrapolate CPU loop timings to size production SRE operations without live network I/O benchmarks!
5. **Worked Example:** When an external Stripe/Razorpay webhook (`charge.succeeded`) arrives *out of order* after an admin already issued a refund (`EXP_I02`), NexNodes ignores the stale webhook payload and executes a canonical server-to-server `GET /payment_intents/{id}` verify before marking `fulfill = False` (`preventing double-fulfill or unbacked shipping`).
6. **Trade-Offs:** One single-region PostgreSQL + R2 Compose stack (`\$850/mo` Stage-1 tools) vs multi-region microservices (`premature Kubernetes + CockroachDB adds \$92k–\$108k/mo SRE drag pre-PMF`).
7. **Practical Exercise & Rubric (`LAB-02 / LAB-03`):** Inspect [`bench_payments_and_ledger.py`](../15-technology-selection-experiments/harness/bench_payments_and_ledger.py) — trace how `idempotency_key` + `canonical GET` protect both duplicate mobile clicks and out-of-order refunds.
8. **Knowledge Check & Decision (`Q-I1..2`):** See [Report 08](08-practical-labs-assessments-rubrics-and-glossary.md#area-i). Choose whether `Stage-1` MVP puts auth, room leases, billing outbox, and LTI passback into `12` separate microservices (`Kafka + Istio`) vs `1` modular PostgreSQL ACID core + worker pool.
