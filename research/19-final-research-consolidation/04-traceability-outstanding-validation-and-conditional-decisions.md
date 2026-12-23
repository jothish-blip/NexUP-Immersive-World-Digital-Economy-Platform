# 04 · End-to-End Traceability (`A01–A35`), Conditional Decisions & Validation Plan

## 1. Epistemic State Classification Across the Entire Research Program

To prevent mistaking thorough desk synthesis for market proof, every finding across Phases `00–18` falls strictly into one epistemic boundary ([`assumption_and_vision_traceability.csv`](data/assumption_and_vision_traceability.csv) covers ALL `35/35` `OPEN` assumptions `A01–A35`):

- **Verified Historical / Provenance (`Phase 00, 03, 04, 05`):** Migrated git baseline, audited SEC filings (`13` issuers), `2026` platform exits (`Workrooms`, `Rec Room`, `ENGAGE XR`, `Spatial`, `HoloLens`), provenance exclusion of `Ofgem`/`NPCI`/`404` URLs, and statutory texts (`India DPDP §9`, `CPA 2019`, `EU EAA 2025`, `Apple 3.1.1/XP29`).
- **Measured Local Workstation Only (`Phase 15` · `102` Deterministic Subprocess Runs on Apple M5 macOS):** Valid ONLY on local POSIX loopback/NVMe CPU (`AOI -99.55%`, `clang -ffp-contract=off`, `Buffer.alloc` bypass, `p95` HoL trap, `50->1` coalesce, `revocation_WAL` `0.275 ms`, `1,000`-burst `Debits==Credits`, `7/7` DNS SSRF blocks, `73.2–84.9%` Zipf PoP cache). **Does NOT validate mobile GPUs, WAN carrier NAT, or multi-node concurrency.**
- **Modeled Hypothetical (`Phases 05, 06, 09–14, 16, 17`):** Every financial (`S01–S13`), occupancy (`HS01–12`), safety Ops (`SEC-OPS-01..10`), TCO (`ARCH-01..10`), and cash runway (`RES-01..06`, `CF-STAGE-0..3`) projection rests on external tariff inputs + explicit `D0` conversion/churn/cost assumptions.
- **Blocked / Strictly Unexecuted (`A01–A35` ALL `OPEN`):** Physical `<\$145` `4GB` Android/`WKWebView`/Smart TV captures (`EXP_G/X`), Linux `Go vs Rust` CI compiles (`BLK-COMP`), live PoP/TURN canary (`BLK-NET`), external OWASP pentest (`\$6.5k`), manual NVDA/VoiceOver EAA audit (`\$5.5k`), signed tri-jurisdictional legal counsel (`\$14k`), human interviews/A-B/paid pilots (`D6–D8`), and founder `A–O` personal assessments (`15/15 NOT STARTED`).

---

## 2. Summary of Conditional Architectural, Product & Staffing Decisions ([`conditional_decisions_summary.csv`](data/conditional_decisions_summary.csv))

| Decision ID | Conditional Baseline or Selected Sequence | Rejected / Deferred Pre-PMF | Exact Gate / Reversal Rule |
|---|---|---|---|
| **`DEC-01-ECOSYSTEM`** | **`Approach C`** Connected URL-First Spaces (`INT01–10`) | `Approach D` monolithic walkable cities (`Stage 3+` only) | Retain `Approach D` only if unscheduled world discovery later proves incremental margin > T&S/walk loss (`EXP-05/09`) |
| **`DEC-02-CLIENT-UI`** | Web/PWA Core (`CAD-01`) + semantic HTML **2D parity** (`<=22 MB` wire) | **`Babylon` vs `Three` (`ADR-01`) UNDECIDED**; Native `Play/iOS` deferred | Drop heavy 3D -> `Three.js` / `2D` HTML-first if `>20%` of physical `4GB` Androids thermal-crash |
| **`DEC-03-BACKEND`** | Single-Region `Postgres` ACID + `Cloudflare R2` (`\$0` egress) | **`Go` vs `Rust` (`ADR-02`) UNDECIDED**; `Wasmtime` UGC deferred (`Stage 3+`) | Lock `Go` if Linux CI `<3 ms` p95 & `<25 MB`; escalate hot loop only if GC spikes (`>15 ms`) |
| **`DEC-04-PROPERTY`** | Non-speculative `5-layer` contractual licenses (`L1–L4`) & safe `.glb` export | **Blockchain / NFT land scarcity REJECTED** (`-89%/-95%` failures) | Never depend on resale token appreciation; keep optional research only |
| **`DEC-05-PAYMENTS`** | Conditional Merchant-Direct (`PS01` `\$0` custody) + `LTI 1.3 SSO` (`PS07`) | **Pooled retail MoR (`S09/RWI-02`) disfavored**; Connect (`PS03`) gated | Both `PS01` and Connect (`PS03/05`) stay strictly conditional on unit economics & signed IN `§194-O`/RBI/tax memos |
| **`DEC-06-FIRST-SLICE`** | **Stage 0 `CAND-00` -> Conditional Stage 1 `CAND-05` (`149` ISIC)** | **`CAND-10` `#11/11` deferred**; `CAND-01/02/03` preserved | `<20%` Concierge or `>=60%` 2D resolution stops MVP build -> reassess/pivot; isolate winning vertical at Stage 2 |
| **`DEC-07-TEAM-CASH`** | Parallel `RES-00` (`\$144/mo`) -> `M1–4` (`\$20.4k`) -> `M5–12` `5.5 FTE` (`\$226.2k`) -> `\$536.1k` M1–20 (`\$665.7k` `\$0`-rev) | US BLS Seed (`RES-04 \$113.4k/mo`) & Dual Native (`DOWN-05 \$1.18M/yr`) | Do NOT hire Wave 1 staff until `\$226.2k–\$325.8k` Stage-1 cash + Step-0 hardware/CI + `VPLAN-01` clear |
| **`DEC-08-SAFETY`** | Adult `PS01` B2B + closed verified School `LTI 1.3 SSO` (`hypothetical SEC-OPS-01..03`) | Open `<18` consumer plazas (`SEC-OPS-08 322%` modeled shock) | Hard blocked until external pentest (`\$6.5k`), EAA audit (`\$5.5k`), & legal memos (`\$14k`) sign |

---

## 3. Prioritized Sequential & Parallel Validation Roadmap ([`prioritized_validation_roadmap.csv`](data/prioritized_validation_roadmap.csv))

Minimal exploration, founder study, and low-risk Stage-0 customer discovery run cleanly in parallel (`Steps 1–2`); expensive hardware spend (`Step 3`) and commercial engineering (`Step 4`) wait strictly on evidence (`no permanent blind bans — evidence-based stop, reassess, or pivot!`):**

1. **`VAL-01` — Founder Independent Study (`Parallel`, `\$0`, `[A35]`):** Complete `A–O` answers, diagrams, rubric defenses, and `LAB-01..05` inside [progress-tracker.md](../../learning/progress-tracker.md). **Non-leading interview prep starts immediately (`does NOT block low-risk Stage-0 interviews behind 50h of A–O study`).**
2. **`VAL-02` — Low-Risk Discovery & `RES-00` Local Exploration (`M1–4 Parallel`, `\$144/mo` min -> `\$20.4k` `RES-01` cap):** Run [`VPLAN-01`](../17-mvp-product-development/04-ethical-primary-validation-and-experiment-design.md) (`33–47` prospects w/ interview guide + `AoIR/DPDP` consent + founder authorization; `>=5` anchor letters floor). **`>=40%` scheduled manual glTF pilots advances; `20–39%` iterates once; `<20%` OR `>=60%` 2D resolution stops MVP build to reassess/pivot (`2D` tools, narrow alternate segment, or shelve).**
3. **`VAL-03` — Step-0 Physical Device & Linux CI Bench (`M1–4 Parallel`, `~\$1.5k + <\$500` Canary):** Test `<=22 MB` bundles on physical `4GB` Android (`EXP_G01`), Safari `WKWebView` (`EXP_X11`), Smart TV (`EXP_G11`), and `Go vs Rust` Linux CI (`ADR-01/02`) prior to Stage-1 payroll.
4. **`VAL-04` — Conditional Narrow Build & Usability (`M5–12`, `\$226.2k` Dedup `RES-02`):** Ship `CAND-05` JSON+glTF presets cleanly (`>=75%` `<30m` SME publish `VPLAN-02`, `0` WCAG traps, `<5%` Android LMK crash).
5. **`VAL-05` — Hard Pre-Beta Statutory & AppSec Gates (`M12`, `\$26,000` Third-Party):** Clear external OWASP pentest (`\$6.5k`), Manual NVDA/VoiceOver EU EAA audit (`\$5.5k`), signed IN/US/EU counsel memos (`\$14k`, `LGATE-01..04`), and `STEST-01..07/13/14`.
6. **`VAL-06` — Disclosed Closed Paid Pilot (`M13–20`, `PLT-GATE-2 \$289.5k` gap w/ rev):** Measure `VPLAN-03/04` (`25->120` adult `PS01` orgs + `2–8` LTI cohorts) — advance to scale/Seed (`>=1,660` org threshold for `24/7 SEC-OPS-04` + D&O) **only if `D7->D8` paid Day-90 net kept-order ROI holds above `<=5.5%/mo` B2B churn**.
