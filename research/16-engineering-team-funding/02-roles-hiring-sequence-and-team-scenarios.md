# 02 · Specialized Roles, Hiring Sequence, India vs US BLS Payroll & Agency Comparison

## 1. Transparent Compensation Basis (`Dec 2026 Research Parity`)

To avoid guessing developer costs, [`model.py`](model.py) evaluates two transparent regional payroll baselines side-by-side in `USD` (keeping Phase 06 `S11` parity of **`₹85 / USD`**):

- **India Product Startup Baseline (`Bengaluru Product Market + Statutory Load`):** Mid-to-senior startup fullstack, backend Go/systems, and AppSec cash packages span **`₹16 – ₹35+ LPA`** (`technical 3D artists ₹16 LPA`, `commerce/LTI ₹24 LPA`, `AppSec ₹28 LPA`, `Go/netcode ₹30 LPA`, `senior TS/WebGL ₹32 LPA`). Adding employer statutory EPF (`12%` of basic+DA once `>=20` employees), Payment of Gratuity (`4.81%`), health insurance, and statutory leave applies a conservative **`1.168x`** employer burden multiplier (`$2,179 – $3,670/mo` loaded per FTE, `[P16_IN_SALARY_PARITY]`).
- **US National Benchmark (`BLS May 2025 OEWS + Sep 2026 ECEC`):** The U.S. Bureau of Labor Statistics reports a **Software Developer median annual wage of `$135,980/yr`** (`$11,332/mo` cash) and Private Industry **Employer Costs for Employee Compensation (ECEC, released Dec 16, 2026)** of `70.0%` wages (`$33.17/hr`) vs `30.0%` benefits incl. `7.65%` FICA (`$14.22/hr`), creating a **`1.4286x`** total-compensation multiplier (**`$194,257/yr` or `$16,188/mo` loaded per median US SWE**, `[P16_BLS_SOFT]`, `[P16_BLS_ECEC]`, `[P16_IRS_FICA]`).

## 2. Hiring Sequence & External Specialist Gating ([`roles_and_hiring_sequence.csv`](data/roles_and_hiring_sequence.csv))

- **Wave 0 (`Immediate Prototype`):** `ROLE-01` Founder (prototype/B2B validation) + fractional `3D asset pack` contractors (`$1.5k–$4k/pack`). Zero full-time payroll fixed until Step-0 hardware feasibility holds.
- **Wave 1 (`MVP Core — 4.5 FTEs + Founder`):** `ROLE-02` Senior TypeScript + WebGL/WebGPU (`$3,670/mo IN` vs `$17,807/mo US`), `ROLE-03` Full-Stack Commerce/Ledger/LTI (`$2,753/mo IN`), `ROLE-04` Go/WebRTC/Postgres Systems (`$3,441/mo IN`), `ROLE-05` Technical 3D Artist & QA Bench (`$1,835/mo IN`), and `0.5x ROLE-06` AppSec (`$1,606/mo IN`).
- **Wave 2 (`Pilot & Legal Gates`):** Full `ROLE-06` AppSec, `ROLE-07` A11y/Support onboarding (`$1,376/mo IN`), PLUS **mandatory non-negotiable external specialists (`ROLE-09`)**: independent SaaS penetration test (`$6,500` one-time), manual NVDA/VoiceOver EU EAA audit (`$5,500` one-time), and India/US/EU regulatory counsel (`$14,000` initial legal memos before live money/minors).
- **Wave 3 & Wave 4 (`Deferred Past PMF`):** `ROLE-08` `24/7` `730 h/mo` T&S moderation desks (`$11.68k–$36.14k/mo SEC-OPS-04/05`) and `ROLE-10` Rust/C++/K8s Agones specialists (`>$50k CCU`) stay strictly deferred until adult B2B ARR supports fixed shift overhead.

## 3. Staffing Scenario Comparison ([`resource_scenarios_and_runway.csv`](data/resource_scenarios_and_runway.csv))

| Scenario ID | Team & Compliance Structure | FTEs | One-Time Gates (`USD`) | Monthly Payroll/Contract (`USD`) | All-In Monthly Gross Burn (`incl. 15% Cont.`) | `12-Mo $0-Rev` Cash Need | `$500k` Pre-Seed Runway | Primary Bottleneck / Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **`RES-01`** | Bootstrapped Solo Founder + Micro-Contracts | `1.0` | `$3,500` | `$2,200` | **`$4,232`** | `$54,284` | `117.3 mo` | **Proof Only:** Cannot fund `$26k` external pentest/EAA/legal gates cleanly |
| **`RES-02`** | **Lean India Multidisciplinary MVP Squad** (`Leading`) | **`5.5`** | **`$37,600`** | **`$15,083`** | **`$24,016`** | **`$325,787`** | **`19.25 mo`** | **Feasible Pre-Seed MVP Envelope:** Fits within P06 `S01` (`$25k/mo`) incl. workstations & CA (`6–10 mo` build `P17-AUD-01/02`) |
| **`RES-03`** | Closed Pilot Pod (`India Eng + SEC-OPS-03 + GTM`) | `7.0` | `$42,000` | `$15,454` | **`$52,003`** | `$666,031` | `8.81 mo` | **Exposes `S02/S03` Funding Gap (`P16-AUD-02`):** `SEC-OPS-03` (`$17.1k`) requires Seed reserve |
| **`RES-04`** | Exact Same `5.5` FTE Build @ **US BLS Loaded Parity** | `5.5` | `$45,000` | `$81,524` | **`$113,389`** | **`$1,405,668`** | **`4.01 mo`** | **Unsustainable Pre-PMF:** `4.31x` higher `12-mo` cash burn than `RES-02`! |
| **`RES-05`** | Growth Scale Reconciling Exact `S04 + SEC-OPS-04` | `20.0` | `$65,000` | `$187,000` | **`$468,967`** *(no +15%)* | `$5,692,599` | `N/A` | **Margin Squeeze:** `24/7` T&S delta leaves `S04` net negative without `>1,650` orgs |
| **`RES-06`** | External Studio / Agency Build (`Anti-Pattern`) | `5.0` | `$29,500` | `$58,000` | **`$74,060`** | `$918,220` | `6.35 mo` | **High IP/Handover Risk:** `3.1x` costlier than `RES-02` w/ post-launch debug stall |
