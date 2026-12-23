# 08 · Safe Local Labs, Assessments, Rubrics, Glossary, Reading List & Phase 19 Handoffs

> [!CAUTION]
> **Unattempted Study Rule ([`learning/progress-tracker.md`](../../learning/progress-tracker.md)):** ZERO exercises, practical labs, assessments, or decisions below have been completed by the founder. All `15/15` areas remain **`NOT STARTED`**. Attempt writing your own reasoned answers BEFORE consulting Section 3 rubrics.

---

## 1. Five Feasible Safe Local Practical Labs (`LAB-01`–`LAB-05`)

Every lab below runs safely on the local macOS workstation (`Python 3.15.2`, `Node.js v26.13.1`, `clang++`, `SQLite`) with **zero external human outreach, zero cloud spend, and zero production writes**.

| Lab ID | Focus (`Modules`) | Exact Local Resource & Command | Learning Goal & Prerequisite / Hardware Limitation Boundary |
|---|---|---|---|
| **`LAB-01`** | **Scene & Asset Budget (`B`, `C`)** | Read [`bench_assets_cache_tenant_gdpr.py`](../15-technology-selection-experiments/harness/bench_assets_cache_tenant_gdpr.py) + inspect [`opt_models`](../11-graphics-performance/model.py) | Derive how `int16 + zlib` (`-87.13%`) & `KTX2/Meshopt` compress into `<=22 MB` wire budgets. *Limitation:* No `4GB` Android VRAM/thermal capture locally (`BLK-HW-ANDROID-IOS-TV`). |
| **`LAB-02`** | **Network & Tail Latency (`D`, `E`, `I`)** | Run `python3 -B research/15-technology-selection-experiments/harness/bench_net_loss_and_revocation.py` (or inspect raw `.jsonl`) + `clang++ -ffp-contract=off` note | Verify why `p95` misses `2–4.5%` packet-loss `65.1 ms` TCP HoL spikes while `p99/max` catches them & how `3×3` AOI cuts `99.55%` crowd egress. *Limitation:* Loopback `127.0.0.1` only; zero WAN cellular carrier NAT (`BLK-NET`). |
| **`LAB-03`** | **Persistence, Sandbox & Access (`E`, `G`, `H`, `I`, `M`)** | Run `python3 -B research/15-technology-selection-experiments/harness/bench_wake_and_dr.py` & inspect `bench_sandbox_sec.mjs` | Reproduce `50->1` single-flight coalesce, `revocation_WAL` (`0/5` zombie restores), `Buffer.alloc` V8 bypass, `7/7` DNS SSRF blocks, & `Debits==Credits`. *Limitation:* No multi-node Linux cgroups/`Go`/`Rust` CI (`BLK-COMP`). |
| **`LAB-04`** | **Spreadsheet Economics (`J`, `L`, `N`)** | Inspect [`support_bridge.csv`](../05-digital-economy-employment/data/support_bridge.csv), [`company_scenarios.csv`](../06-business-model-financial-research/data/company_scenarios.csv), & [`staged_cashflow_and_downside.csv`](../16-engineering-team-funding/data/staged_cashflow_and_downside.csv) | Reconcile `GTV` vs recognized rev (`\$275.4k` vs `\$16.2k/mo`), prove `\$539.6k` Stage `0..2` cumulative need, verify `SEC-OPS-04` (`+\$16.5k/mo`) squeezing `S04`, & test `RES-02` vs `RES-04` (`4.31×`). *Limitation:* All revenue/churn rates remain `D0` unvalidated hypotheses. |
| **`LAB-05`** | **Product Trade-Off & `419`-ISIC Review (`A`, `F`, `K`, `L`, `M`, `O`)** | Inspect [`ap01_ap17_global_coverage.csv`](../17-mvp-product-development/data/ap01_ap17_global_coverage.csv) & [`candidate_scoring_sensitivity.csv`](../17-mvp-product-development/data/candidate_scoring_sensitivity.csv) + [`bp`](../17-mvp-product-development/data/mvp_journey_and_service_blueprint.csv) | Account for `149` shortlist vs `156` 2D/physical vs `114` deferred ISICs, rewrite `5` leading discovery questions (`VPLAN-01`), & classify `MS-0..MS-4` local vs external approvals. *Limitation:* Zero human subjects interviewed (`VPLAN-01` paused). |

---

## 2. Master Unattempted Knowledge Check & Decision Bank (`A–O`)

### Area A {#area-a}
- **Q-A1:** Trace what survives vs deletes when the last person leaves a room in cold hibernation, and why `\$7.75k/mo` (`HS02`) becomes `\$424.1k/mo` if held warm.
- **Q-A2:** Explain two reasons Approach `C` (`Direct URL spaces`) beats Approach `D` (`Walkable city`) before product-market fit, and name the one condition under which `D` adds net value.

### Area B {#area-b}
- **Q-B1:** Derive using Phase 11 unit costs why `45%` cloud Pixel Streaming (`S06`) yields `-\$6.54M/mo` FCF even at `\$3.43M/mo` revenue.
- **Q-B2:** Under `FB10`, give one visual simplification that is **safe** on `<\$145` phones and one that breaks customer utility.

### Area C {#area-c}
- **Q-C1:** Why can a `.glb` file pass visual geometry verification yet break interactive room logic (`A06`), and how did `clang -O3` extend historical failure `X09`?
- **Q-C2:** Explain `25 MB` raw cap -> `22 MB` wire transfer (`12%` cache) and calculate why a single `4K` PNG violates budget discipline.

### Area D {#area-d}
- **Q-D1:** Why did `4/5` cellular loss runs pass `tcp_p95_ms < 0.1 ms` while users still suffered `65.1 ms` TCP stalls (`375×–515×` worse than UDP)?
- **Q-D2:** Reconcile `45 KB/s` (`2.7 MB/min`) unmuted audio against Phase 10's audited `0.6003 MB/min` `Opus+VAD+TURN` formula.

### Area E {#area-e}
- **Q-E1:** Walk step-by-step through `STEST-02`: why did naive `backup_T0` restore `5/5` banned employees and how did `revocation_WAL` fix it in `0.275 ms`?
- **Q-E2:** Why does Cloudflare `R2` (`\$0` origin egress) protect against Phase 15's observed `73.2%–84.9%` Zipf PoP cache miss boundary (`SS-R2`)?

### Area F {#area-f}
- **Q-F1:** Map `AP14` (buying furniture jointly) cleanly across [`BP-01..BP-06`](../17-mvp-product-development/03-mvp-architecture-blueprint-and-functional-specs.md), showing exact fallbacks if WebGPU fails or checkout pauses.
- **Q-F2:** Why does NexWorld mandate explicit non-coercive return summaries (`SA06`, `O83`) and isolate work aliases (`SA02`)?

### Area G {#area-g}
- **Q-G1:** Describe Phase 15's `Buffer.alloc` discovery (`169 ms` external timer kill) and why Day-1 `NexEngine` keeps arbitrary UGC scripts disabled.
- **Q-G2:** Explain using `81.6%` UEFN `<\$100/yr` why open asset marketplaces (`CAND-07`) wait behind buyer density.

### Area H {#area-h}
- **Q-H1:** Map what happens to Creator (`L1`), Landlord (`L2`), Tenant Shop (`L3`), and Buyer Receipts (`L4`) if an operator lease terminates (`DSP10`) vs expires (`DSP01`).
- **Q-H2:** Why does commercial mall viability hinge near `~45%` paid booth occupancy (`HS06`) even without speculative tokens?

### Area I {#area-i}
- **Q-I1:** Trace how `idempotency_key` + canonical `GET /payment_intents` resolve out-of-order refund webhooks (`EXP_I02`), and why `600ms` ERP circuit-breaking preserves multiplayer tick SLA.
- **Q-I2:** Why can't `1,000` rooms simulated in `1.26 ms` (`P15 C++20`) independently establish multi-node SRE staffing?

### Area J {#area-j}
- **Q-J1:** Calculate net hourly pay for a remote support agent hitting `16h` unpaid idle waiting vs `8h` scheduled queue (`support_bridge.csv`).
- **Q-J2:** Explain two statutory and unit-margin reasons `PS01` (`\$0` custody) beats pooled `PS04` (`-\$10.17`/order RTO) for consumer retail.

### Area K {#area-k}
- **Q-K1:** Account mathematically for ALL `419` ISIC classes (`149 + 156 + 114`) and justify excluding `AP06/07/11/16` (`122` classes).
- **Q-K2:** Contrast US vs India `S11` monetization (`₹42/₹119` HCES ceilings + `+20%/+28%` compute/egress premiums).

### Area L {#area-l}
- **Q-L1:** Why did students prefer VR biology (`Makransky d=0.80`) while performing *worse* on delayed tests, and what Phase 04 evidence discipline protects against hype?
- **Q-L2:** Rewrite *"Wouldn't you pay ₹1,499/mo for a `3D` showroom?"* into a non-leading `VPLAN-01` discovery prompt and state `VPLAN-01` halt rules.

### Area M {#area-m}
- **Q-M1:** Explain how per-user KMS crypto-shredding satisfies GDPR/DPDP erasure (`O16`) simultaneously with `7–10`-year tax accounting (`Debits==Credits`).
- **Q-M2:** Show arithmetically why unverified `<18` consumer social launches collapse into `322.41%` safety burn (`SEC-OPS-08`) and state EU EAA (`June 2025`) DOM rules.

### Area N {#area-n}
- **Q-N1:** Reconcile `Stage 0` (`\$20,428`) + `Stage 1` (`\$229,724.88`) + `Stage 2` (`\$289,490.08`) = `\$539,642.96` (`M1–M20`) against a `\$500k` pre-seed and compare `RES-02` vs `RES-04` (`4.31×`).
- **Q-N2:** Explain why `\$100k` conditional cloud credits (`FND-04`) cannot solve `DOWN-02`, `\$26k` third-party gates, or `RES-02` payroll burn.

### Area O {#area-o}
- **Q-O1:** Defend why Phase 17 requires **Stage-0 `CAND-00`** (`#1` Bootstrap) BEFORE spending `\$229.7k` building **`CAND-05`** (`#1` Balanced/Rev Speed/Ecosystem) while keeping `CAND-10` rejected at `#11`.
- **Q-O2:** Classify which validation steps run safely on local macOS (`MS-0`) vs require separate founder budget, human ethics consent, physical Android lab, or independent specialists (`\$26k`).

---

## 3. Self-Assessment Grading Rubrics (Read Only *After* Attempting)

Award points **only after writing complete personal prose + diagrams + numeric checks (`requires 1 independent second-case verification pre-tracker update`)**:
- **Score `0` (`Revision Required`):** Confuses `GTV` with net revenue, `D1` waitlists with `D7/D8` demand, local CPU loop latency with WAN/mobile performance, or proposes open `<18` consumer plazas pre-`SEC-OPS-04`.
- **Score `1` (`Partial`):** States core mechanism cleanly (`e.g. cold sleep, AOI, PS01, L1-L4`) but omits arithmetic failure threshold (`e.g. 65.1ms HoL, ~45% mall breakeven, 322% SEC-OPS-08, <20% halt`), negative comparator, or reversal trigger.
- **Score `2` (`Pass Standard`):** Explains plain mechanism + exact quantitative boundary + documented counterexample + explicit condition that would force stopping or reversing the decision (`preserving A01–A35 OPEN`).

---

## 4. Concept Glossary & Reading List ([`concept_glossary_and_traceability.csv`](data/concept_glossary_and_traceability.csv) · [`reading_list_and_handoffs.csv`](data/reading_list_and_handoffs.csv))

- **Master Concept Index (`20` Audited Terms):** `4-Plane Decoupling`, `Little's Law True CCU (5,444.44)`, `Opus+VAD+TURN (0.6003 MB/min)`, `Spatial Grid AOI (-99.55%)`, `Tail HoL Trap (p95 vs max)`, `FP Contraction Drift (-ffp-contract=off)`, `Zipf Cache Miss Amplification (73.2–84.9%)`, `Single-Flight Hydration (50->1)`, `Revocation WAL DR Replay`, `Buffer.alloc Heap Bypass`, `Single-Resolve DNS Pinning`, `Per-User KMS Crypto-Shredding`, `5-Layer Housing Split (L1–L4)`, `Merchant-Direct Own Acquirer (PS01)`, `Double-Entry Outbox + Fencing`, `EU EAA June 2025 DOM Parity`, `Demand Hierarchy (D0–D8)`, `Stage-0 Concierge Gate (CAND-00)`, `Loaded Labor Multiplier (1.168× vs 1.4286×)`, and `24/7 SEC-OPS-04 Cliff (\$49.1k/mo)`. *(Full phase links in `concept_glossary_and_traceability.csv`.)*
- **Essential Reading Sequence (`READ-01..06`):** `Phase 01 Complete Vision` -> `Phase 04 Demand Completion` -> `Phase 06 Financial Feasibility` -> `Phase 10 NexNodes Audited Architecture` -> `Phase 14 Security & Legal Barriers` -> `Phase 17 MVP & Pilot Gates`.

---

## 5. Conclusions, Specialist Dependencies & Handoff to Phase 19

1. **What the Founder Should Independently Defend (`Post-Study Target`):** Why persistent worlds do not burn `24/7` server GPUs; why `2D` HTML parity & `<22 MB` local client compression beat streaming pixels; why `p99/max` telemetry, `R2` zero egress, `Wasmtime/cgroups`, and `revocation_WAL` matter; why `PS01` own-acquirer billing + `5-layer` leases prevent custody bankruptcy; how `419` ISICs prune `AP06/07/11/16`; and why `CAND-00` (`\$20.4k`) must try to *disprove* `CAND-05` before risking `\$229.7k` (`Stage 1`) + `\$289.5k` (`Stage 2`).
2. **What Requires Hands-On Physical/Lab Evidence:** Physical `<\$145` `4GB` Android (`30m` thermal/RAM/`22MB` boot), Safari `WKWebView` Jetsam survival, Smart TV D-pad focus navigation, Linux CI `Go` vs `Rust` networking under `tc/netem`, live Cloudflare PoP edge hit ratio + TURN firewall traversal, and real `VPLAN-01..04` human buyer/learner discovery & Day-90 retention.
3. **What Requires Qualified Independent Specialists (`NEVER Self-Certified`):** Tri-jurisdictional legal counsel memos (`\$14,000`: India `§194-O`/RBI PA/DPDP Rule 10, US COPPA/NCMEC, EU DSA/PSD2), external OWASP penetration testing (`\$6,500`), accredited manual `NVDA/VoiceOver` EU EAA accessibility sign-off (`\$5,500`), Chartered Accountant statutory setup/GST/Transfer Pricing, and independent research ethics clearance (`<18` LTI studies).
4. **Handoff to Phase 19 — Final Research Consolidation (`NOT STARTED`):** Hands off `HO-P19-01..03`, complete audited traceability (`Phases 00–18`, `A01–A35 OPEN`), clean `15/15 NOT STARTED` founder progress separation, and explicit stop/specialist boundaries (`zero self-awarded study completions`).
