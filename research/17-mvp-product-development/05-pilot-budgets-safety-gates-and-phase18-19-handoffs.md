# 05 · Reconciled Pilot Budgets (`PLT-GATE-0..3`), Safety Gates & Phase 18/19 Handoffs

```mermaid
flowchart TD
    G0["PLT-GATE-0: Stage-0 Concierge + Step-0 4GB/CI Lab ($20.4k)"] -->|">=40% D6 Pilot Commit + Step-0 Clear"| G1["PLT-GATE-1: Narrow Web MVP Build (`CAND-05` · $229.7k / 8-mo mid)"]
    G0 -->|"Fail (<20% Commit OR 4GB Unfixable)"| STOP0["STOP / Pivot Pure 2D Tools (Preserve Capital!)"]
    G1 -->|"Pentest + Manual EAA + IN/US/EU Counsel + EXP-10 <30m Pass"| G2["PLT-GATE-2: Closed PS01 + LTI Pilot ($289.5k Net Gap · SEC-OPS-02/03)"]
    G1 -->|"Statutory Block or OOM"| HOLD1["Hold Launch Behind 2D HTML Parity"]
    G2 -->|"D8 Day-90 Cohort Uplift + Churn <=5.5% + Positive Contribution"| G3["PLT-GATE-3: Expansion (>=1,650 Orgs or Seed for SEC-OPS-04 / Connect)"]
    G2 -->|"Churn >40% or Unit Loss"| PIVOT2["Cut Lagging Vertical (Isolate Winners Only)"]
```

## 1. Audited Pilot Operating Envelopes, Moderation & Stop Triggers ([`pilot_budget_gates_and_pivots.csv`](data/pilot_budget_gates_and_pivots.csv))

All envelopes below match [Phase 16 `model.py`](../16-engineering-team-funding/model.py) and [Phase 14 `SEC-OPS-01..03`](../14-security-safety-governance/data/security_ops_economics.csv) cleanly without double-counting:

- **`PLT-GATE-0-NO-BUILD` (`Months 1–4` · `$20,428` total):** Runs on `RES-01` (`$3,500` lab/incorporation + `$4,232/mo`) + `SEC-OPS-01` readiness (`$3,025/mo`, zero public traffic/minors). **Hard Stop:** Zero hiring of Wave 1 engineers until real Step-0 `4GB` Android + `Go/Rust` CI benchmarks pass, `>=5` initial prototype anchor letters hold (`CF-STAGE-0-PROOF`), AND the full `VPLAN-01` wave (`33–47` interviews) clears `>=40%` (`~13–19` commitments; `20–39%` = narrow/iterate once; `<20%` = halt build).
- **`PLT-GATE-1-NARROW-BUILD` (`Months 5–12` `8`-mo midpoint · `$229,724.88` total):** Runs on India-lean `RES-02` (`$37,600` setup/workstations/pentest/EAA/legal + `$24,015.61/mo` burn at **`$0` pre-launch revenue** per `P17-AUD-03`). Requires clearing OWASP pentest (`$6.5k`), manual NVDA/VoiceOver EAA audit (`$5.5k`), signed India `§194-O`/RBI/DPDP + US COPPA + EU DSA counsel memos (`$14k`), and `STEST-01..07/14` pre-release verification before admitting external users.
- **`PLT-GATE-2-CLOSED-BETA` (`Months 13–20` `8`-mo closed pilot · `$289,490.08` net cash gap):** Evaluates `25 -> 120` adult `PS01` orgs + `2 -> 8` university `LTI 1.3` cohorts (`$52,002.56/mo` `RES-03` burn less `$16,191.30/mo` midpoint pilot rev, incorporating `SEC-OPS-02/03` `$6,245–$17,140.50/mo` AppSec & India `48h` Grievance coverage). **Release & Rollback Rule:** Blue/green versioned templates (`REQ-MVP-14`, `<60s` rollback, `Layer 1–4` preserved), instant WebGPU->2D fallback flag, automated pre-traffic `revocation_wal` replay on backup restores, and instant `1`-tap vertical cut if retail vs labs diverges (`VAL-02/06`).
- **`PLT-GATE-3-GROWTH-DEFERRED` (`Future Expansion`):** Unlocks `CAND-07` creator asset payouts, consumer social clubrooms (`CAND-06`), and native apps ONLY once unit contribution exceeds `SEC-OPS-04` (`$49,110/mo` `24/7` `730 h/mo` moderation @ `~1,650+` paying orgs OR funded Seed) and legal clearance covers Connect splits (`LGATE-01/04`). Never admits unverified minor public plazas sub-scale (`SEC-OPS-08`).

## 2. Bounded Phase 17 Verdict, Non-Production Boundary & Handoffs ([`handoffs_to_phase18_19.csv`](data/handoffs_to_phase18_19.csv))

- **Bounded Internal Verdict (`2026-12-23`):** `ACCEPTED FOR PROGRESSION` (`Phase 18 Pre-Execution Audit P18-AUD-01..03; Research Agent, 2026-12-23`). Zero production server, app, customer billing endpoint, human outreach, or public website was created in Phase 17; all software decisions remain conditional on founder study (`Phase 18`), `VPLAN-01` Concierge clearance, Step-0 hardware/CI benchmarks, and external pentest/EAA/counsel memos (`$26k`).
- **To Phase 18 — Founder Study (`learning/progress-tracker.md` still `15/15 NOT STARTED`):** Hands off (`HO-P18-01..03`) the strategic trade-offs between `CAND-00` Concierge deferral, `CAND-05` Web Declarative Hybrid vs single vertical (`CAND-01/03`), `SEC-OPS-04` cash constraints, `67.6%` multi-profile rank sensitivity, and non-leading customer interview mastery required before the founder approves external build capital.
- **To Phase 19 — Final Consolidation (`HO-P19-01..02`):** Hands off full end-to-end traceability spanning Phases `00–17` (`419`-ISIC `AP01–AP17` map, `F01–F22` requirements, `A01–A34` **`OPEN`** assumptions, `D0–D5` secondary evidence, `102` local Phase 15 telemetry checks, audited Phase 16 `RES/CF` models, and `11` Phase 17 normalized datasets) without mislabeling any unexecuted pilot or `D0` hypothesis as validated.
