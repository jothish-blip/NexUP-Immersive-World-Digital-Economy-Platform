# 03 — Taxonomy Conservation, Assumptions Feasibility (`A01–A35`), and Contradiction Check

**Datasets:** [`data/a01_a35_resolution_feasibility.csv`](data/a01_a35_resolution_feasibility.csv) · [`data/claim_epistemic_ledger.csv`](data/claim_epistemic_ledger.csv) · [`data/recomputed_decision_math.csv`](data/recomputed_decision_math.csv)
**Cross-Checked Anchors:** [`research-assumptions-register.csv`](../00-program-foundation/research-assumptions-register.csv) · [`learning/progress-tracker.md`](../../learning/progress-tracker.md)

---

## 1. Unique-ID ISIC Set & `AP01–AP17` Conservation (`419` Classes)

Beyond total counts, Phase 20 verified **set identity** across Phases `02`, `07`, `13`, and `17`:

- **Exact `419` Class ID Set (`sym_diff = 0`):** Extracting `level == "class"` from Phase 02's [`global-industry-taxonomy.csv`](../02-global-industry-application-discovery/23-datasets/global-industry-taxonomy.csv) yields `419` unique IDs (`IS0111`..`IS9900`), matching Phase 07's [`isic_419_crosswalk.csv`](../07-nexworld/data/isic_419_crosswalk.csv) byte-for-byte with **zero missing or duplicate class identifiers**.
- **Exact `AP01–AP17` Family Set Symmetry:** Phases `07`, `13`, and `17` cover identical `AP01–AP17` (`385` mapped links) plus explicit `34`-class residual tracking (`UNMAPPED_NO_WORKFLOW_LINK` / `AP18_UNMAPPED` / `OTHER-34-ISIC` = `419` total), preserving the complete global landscape while conditionally grouping `149` classes (`AP01/02/05/13/14`) into `CAND-05` (`with single-vertical alternatives preserved`).

---

## 2. Calibrated Epistemic Claim Ledger (`CLM-01..12` — Modeled vs Proven)

Every material program statement inside [`data/claim_epistemic_ledger.csv`](data/claim_epistemic_ledger.csv) is strictly bounded by its evidence type (never elevating modeled or local results into universal laws):

| Category | Claim IDs | Carefully Scoped Program Statements |
| :--- | :--- | :--- |
| **`MODELED_SCENARIO_CONCLUSION`** | `CLM-01` | In modeled scenarios (`S06`: `45%` L4 GPU streaming + `25%` always-on occupancy = `-$6.54M/mo`; `HS02`: `54.75×` idle RAM), unconstrained cloud streaming / warm hosts cause severe deficits within NexUP's target pricing—without claiming every possible cloud-streaming niche model fails. |
| **`CONDITIONAL_ARCHITECTURE_CHOICE`** | `CLM-02` | Own-acquirer billing (`PS01 $0` custody) avoids modeled retail MoR RTO/clawback deficits (`S09 -$229k/mo`; `RWI-02 -$10.17/order`), yet remains strictly **conditional on net merchant ROI (`A12`) and signed jurisdictional legal counsel** (`§194-O`/RBI/DPDP/tax). |
| **`HYPOTHETICAL_SCENARIO_MODEL`** | `CLM-03` | Hypothetical `SEC-OPS-01..10` scenario calculations (using Roblox `24%` & IBM `$4.44M` comparators) yield `322.41%` T&S cost bleed under unverified free `<18` social surges (`SEC-OPS-08`), recommending adult `PS01` + closed `LTI 1.3 SSO` until moderated economics & legal memos are verified. |
| **`MEASURED_LOCAL_HOST_EVIDENCE`** | `CLM-04` | Directly verified on **`85` measured Apple M5 JSONL runs** (`17` warmup separated, `diff = 0.0`): TCP `p95` hid `65.12 ms` HoL tail spikes (`0.0663 ms` UDP `p95`); Node `Buffer` bypassed V8 heap (`169.04 ms` watchdog); `C++20` ran `1.27 ms` vs `Node 2.20 ms` / `Python 6.96 ms` (`1k` rooms); `Go/Rust`, `Wasmtime`, `cgroups`, & `WAN` await Linux CI. |
| **`CONDITIONAL_CANDIDATE_WITH_VISION`** | `CLM-05..06` | `Stage-0 CAND-00` (`+ parallel VPLAN-01`) -> conditional `CAND-05` (`AP01/02/05/13/14`, `$226.2k` dedup `RES-02`, semantic `2D` parity) preserves `CAND-01/02/03`, explicit stop/reassess/pivot triggers, the complete 4-system vision, & provisional telemetry caps (`<=22 MB`, `<2 s`, `<5 s`, `~45%` mall fill). |
| **`REJECTED_PRE_PMF_SCOPE`** | `CLM-07..08` | Monolithic walkable consumer city as Day-1 MVP (`CAND-10` ranked `#11/11`, `2026` shutdowns), Day-1 US Seed burn (`RES-04 $113.39k/mo`), premature Dual Native (`DOWN-05 $1.18M/yr`), & blockchain speculative land (`-89%/-95%`) are rejected pre-PMF (preserving open worlds in long-term vision). |
| **`UNRESOLVED_DECISION`** | `CLM-09..12` | `D6–D8` demand & Day-90 ROI (`D0`); `ADR-01/02` on physical `4GB` Android / `WKWebView` / TV & `Go/Rust` CI; external `OWASP` (`$6.5k`), `EAA` (`$5.5k`) & IN/US/EU counsel (`$14k`); and Founder `learning/` (`15/15 NOT STARTED`). |

---

## 3. Remaining Feasible Desk Audit Across `A01–A35` & Learning Integrity

Following Section 5, Phase 20 audited every single assumption **`A01–A35`** inside [`data/a01_a35_resolution_feasibility.csv`](data/a01_a35_resolution_feasibility.csv):

- **What desk & local analysis genuinely settled:** Updated stale figures in `A31`, `A32`, `A33`, and `A35` inside [`research-assumptions-register.csv`](../00-program-foundation/research-assumptions-register.csv) (`RES-00` `$143.75/mo`, `$34.1k` dedup Stage-1 CapEx -> `$536.1k` / `$665.7k` dedup `M1–20` cash, `RES-05 == CF-STAGE-3 -$5,061.62`, `2M` vs `480k` MAU split, parallel low-risk discovery `VPLAN-01`), verified live statute PDFs (`DPDP`, `WCAG`, `LTI 1.3`, `R2`, `SISFS`), and confirmed `85` measured Phase 15 Apple M5 runs (`0.0` diff).
- **What strictly stays `OPEN` (`35/35` rows untouched as `OPEN`, ZERO fabrications):** Host checks verified **`go`, `rustc`, `cargo`, `docker`, and `wasmtime` are `NOT_INSTALLED`**, preventing local `Go/Rust` or `cgroups` experiments; physical `<$145` `4GB` Android / `WKWebView` / TV captures, WAN TURN, third-party `$26k` audits/counsel, and `D6–D8` interviews/pilots have zero real-world runs; and [`learning/progress-tracker.md`](../../learning/progress-tracker.md) strictly stays **`15/15 NOT STARTED`**.
