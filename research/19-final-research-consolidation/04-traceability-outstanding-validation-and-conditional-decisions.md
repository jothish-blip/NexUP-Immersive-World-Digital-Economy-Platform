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
| **`DEC-05-PAYMENTS`** | Merchant-Direct own acquirer (`PS01` `\$0` custody) + `LTI 1.3 SSO` (`PS07`) | **Pooled consumer retail MoR (`S09/RWI-02`) REJECTED**; Connect (`PS03`) gated | Enable multi-party Connect splits (`CAND-07`) ONLY after signed IN `§194-O`/RBI memos & buyer volume |
| **`DEC-06-FIRST-SLICE`** | **Stage 0 `CAND-00-NO-BUILD` -> Conditional Stage 1 `CAND-05-HYBRID-UNIFIED` (`149` ISIC)** | **`CAND-10` Open World `#11/11` REJECTED Day-1**; single vertical cuts preserved | `<20%` Concierge pilot commitment = HALT software build; cut stalling retail or LTI branch at Stage 2 |
| **`DEC-07-TEAM-CASH`** | India-anchored lean core (`RES-02 \$24.02k/mo`, `8-mo \$229.7k`) -> `\$539.6k` `M1–20` | US BLS Seed (`RES-04 \$113.4k/mo`) & Dual Native (`DOWN-05 \$1.18M/yr`) | Do NOT hire Wave 1 staff until `\$250k–\$326k` Stage-1 cash (`SISFS`/SAFE) + Step-0 clear |
| **`DEC-08-SAFETY`** | Adult `PS01` B2B + closed verified School `LTI 1.3 SSO` (`0` child ads) | Open `<18` consumer plazas (`SEC-OPS-08 322%` T&S drain) | Hard blocked until external pentest (`\$6.5k`), EAA audit (`\$5.5k`), & legal memos (`\$14k`) sign |

---

## 3. Prioritized Sequential Validation Roadmap ([`prioritized_validation_roadmap.csv`](data/prioritized_validation_roadmap.csv))

Engineering build commitment happens **ONLY** after clearing Steps `1–3` cleanly (`stopping forever at Step 3 if buyer need fails disproof!):`

1. **`VAL-01` — Founder Independent Study (`~50h`, `\$0`, `[A35]`):** Complete `A–O` answers, diagrams, rubric defenses, and `LAB-01..05` inspections inside [progress-tracker.md](../../learning/progress-tracker.md) cleanly prior to external interviews.
2. **`VAL-02` — Step-0 Physical Device & Linux CI Bench (`~Mo 1–2`, `~\$1.5k + <\$500` Canary):** Test `<=22 MB` web bundles on physical `4GB` Android (`EXP_G01`), Safari `WKWebView` (`EXP_X11`), Smart TV (`EXP_G11`), and `Go vs Rust` Linux CI (`ADR-01/02`).
3. **`VAL-03` — Stage-0 Concierge Discovery (`Mo 1–4`, `PLT-GATE-0 \$20,428` total):** Run non-leading [`VPLAN-01`](../17-mvp-product-development/04-ethical-primary-validation-and-experiment-design.md) interviews (`33–47` retail/AEC/faculty prospects); require `>=5` initial letters + `>=40%` scheduled manual glTF pilots (`<20%` OR `>=60%` 2D sufficiency = **HALT BUILD permanently**!).
4. **`VAL-04` — Conditional Narrow Build & Usability (`Mo 5–11`, `RES-02`):** Ship `CAND-05` JSON+glTF declarative presets cleanly (`>=75%` `<30m` SME publish `VPLAN-02`, `0` WCAG traps, `<5%` Android LMK crash).
5. **`VAL-05` — Hard Pre-Beta Statutory & AppSec Gates (`Mo 12`, `\$26,000` Third-Party):** Clear external OWASP pentest (`\$6.5k`), Manual NVDA/VoiceOver EU EAA audit (`\$5.5k`), signed IN/US/EU counsel memos (`\$14k`, `LGATE-01..04`), and `STEST-01..07/13/14`.
6. **`VAL-06` — Disclosed Closed Paid Pilot (`Mo 13–20`, `PLT-GATE-2 \$289.5k` gap):** Measure `VPLAN-03/04` (`25->120` adult `PS01` orgs + `2–8` LTI cohorts) — advance to scale/Seed (`>=1,650` org threshold for `24/7 SEC-OPS-04`) **only if `D7->D8` paid Day-90 net kept-order ROI holds cleanly above `<=5.5%/mo` B2B churn**.
