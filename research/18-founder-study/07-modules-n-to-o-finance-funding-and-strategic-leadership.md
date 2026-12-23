# 07 · Tier 6 Cash, Funding & Strategic Decisions: Modules N & O

> **Tier Overview (`~7 Hours` · Phases `06, 14, 15, 16, 17`):** Connects engineering architecture directly to bank balance survival (`N`) and equips the founder to defend, pause, pivot, or stop software development strictly on evidence (`O`).

---

## Module N · Finance, funding and company development (`Area N` · `~3.5h`)

1. **Prerequisites:** Areas J–M (`SEC-OPS`, `PS01`, `419`-ISIC margins).
2. **Beginner-Friendly Definitions:**
   - **Loaded Labor Cost Multiplier (`1.168×` India vs `1.4286×` US BLS):** Total employer outflow (`salary + EPF/Gratuity OR US FICA/benefits`) above headline base pay.
   - **Staged Cash Burn vs Recognized Margin:** Cash leaving the bank *today* (`payroll + setups + gates`) minus actual collected platform SaaS receipts — never crediting merchant `GTV` or pre-launch `"pipeline hope"` (`P17-AUD-03`).
   - **Post-Money SAFE Dilution + Option Pool Stacking:** Selling `7%` fixed equity + a `\$10M` SAFE + a `10%–15%` Seed ESOP pool compounds cumulatively to `~22%–30%` founder dilution on Seed close (`FND-05/06`).
3. **Mechanism (`Audited Stage 0 -> Stage 2 Cash Cascade`):**

```mermaid
flowchart LR
    S0["Stage 0: Concierge + 4GB Lab (Mo 1-4: \$20,428 Total)"] -->|">=40% VPLAN-01 + Step-0 Clear"| S1["Stage 1: Narrow Web Build (Mo 5-12 = 8mo: \$229,725 @ \$0 Rev)"]
    S1 -->|"\$26k Pentest/EAA/Legal + <30m Pass"| S2["Stage 2: Closed Pilot 25->120 Orgs (Mo 13-20: \$289,490 Net Gap)"]
    S2 -->|"D8 Day-90 Cohort Lift & <=5.5% Churn"| S3["Stage 3: Requires >=1,650 Orgs OR Seed for \$49.1k/mo SEC-OPS-04"]
```

4. **Source-Linked Examples (`[AUDITED P16 MODEL + BLS/GOV DATA]`):**
   - **Geography Arbitrage (`Phase 16 RES-02 vs RES-04`):** Identical `5.5` FTE Narrow Web MVP (`26–43.25 PM`):
     - **India-Anchored Core (`RES-02`):** `\$37,600` setup (`workstations \$6.3k + recruiting \$1.8k + \$26k pentest/EAA/legal + entity/4-device lab`) + `\$24,015.61/mo` burn (`incl. 1.168× statutory + \$400/mo CA + 15% buffer`). A `\$500k` pre-seed yields **`19.25` months** runway (`\$325,787` 12-mo `$0`-rev need).
     - **US BLS Loaded Parity (`RES-04`, BLS May 2025 `\$135,980/yr` × `1.4286` Sep 2026 ECEC = `\$194,257/yr`/SWE):** Burns **`\$113,388.98/mo` (`\$1,405,668` 12-mo = `4.31×` India)**, exhausting `\$500k` in **`4.01` months**!
   - **Non-Dilutive India Grants vs Cloud Credit Cliffs (`FND-02/03/04`):** DPIIT **`SISFS`** (`~₹20L = \$23.5k` grant + `~₹50L = \$58.8k` debenture) & **`MeitY SAMRIDH`** help offset early cash *but* carry `3–6` month incubator screening delays; cloud vouchers (`\$1k–\$5k` bootstrap; `\$100k–\$350k` requires institutional VC backing!) strictly exclude salaries, pentests, counsel, and expire cleanly at `12–24` months.
5. **Negative Evidence (`Five Downside Traps DOWN-01..05`):**
   - `DOWN-02` (`50%` slower B2B adoption): adds `+\$172k/yr` shortfall (`-\$37,644/mo` net burn).
   - `DOWN-03` (`Early minor flood + 4mo freeze`): burns **`-\$82,859/mo`** (`SEC-OPS-04`).
   - `DOWN-04` (`Mobile WebGPU fail -> 10% AWS L4 rescue`): explodes burn to **`-\$207,548/mo` (`\$1.25M` in `6` mo)**.
   - `DOWN-05` (`Premature iOS + Android wrappers CPC-03`): adds `+\$73.8k/mo` -> **`\$1.18M/yr`** net burn!
6. **Quantitative Worked Example (`[P17-AUD-01..03 AUDIT PROOF]`):** Before audit, pre-launch revenue credit + skipped workstations hid real burn. Reconciling `Stage 0` (`\$20,428.00`) + `Stage 1` (`8` mo × `\$24,015.61 + \$37,600 = \$229,724.88` at **`\$0` build rev**) + `Stage 2` (`8` mo × `[\$52,002.56 - \$16,191.30] + \$3,000 = \$289,490.08`) equals **`\$539,642.96`** (`20` months) — proving **a `\$500k` pre-seed falls ~`\$40k` short of finishing Stage 2 without DPIIT grants or upfront B2B prepayments**!
7. **Trade-Offs:** Bootstrapped Stage-0 (`\$4.23k/mo` proof-only, cannot fund `\$26k` external audits alone) vs India-lean pre-seed (`\$250k–\$326k` pre-pilot -> Seed only post-`D8` proof) vs premature `$2M+` Seed forcing headcount pre-PMF.
8. **Practical Exercise & Rubric (`LAB-04`):** Audit [`staged_cashflow_and_downside.csv`](../16-engineering-team-funding/data/staged_cashflow_and_downside.csv) — verify why adding `\$100k` AWS cloud credits fails to pay one single month of `RES-02` salaries or pentests.
9. **Knowledge Check & Decision (`Q-N1..2`):** See [Report 08](08-practical-labs-assessments-rubrics-and-glossary.md#area-n). Decide whether to accept a `\$500k` pre-seed SAFE to hire a US core team (`RES-04` `4.01 mo`) + ship native iOS (`DOWN-05`) vs India-lean Web Core (`RES-02`).

---

## Module O · Engineering leadership and strategic decisions (`Area O` · `~3.5h`)

1. **Prerequisites:** All Areas `A–N`.
2. **Beginner-Friendly Definitions:**
   - **Stage-Gated Reversibility (`PLT-GATE-0..3`):** Committing cash only one falsifiable step at a time while preserving a `1`-command exit/pivot path (`vertical cut` or `2D` parity fallback).
   - **Sunk-Cost Fallacy vs Evidence Discipline:** Rejecting emotional pressure to `"build the full dream city first"` when external comparators (`CAND-10`), cash floors (`\$539.6k`), and minor moderation cliffs (`SEC-OPS-08`) falsify it pre-PMF.
3. **Mechanism (`Decision Architecture Without Lock-In`):** Keep **`ADR-01` (`Babylon vs Three`), `ADR-02` (`Go vs Rust`), and `ADR-05` (`CF SFU vs LiveKit`) explicitly open** locally until Step-0 physical `4GB` Android + Linux CI runs resolve them cleanly; gate Stage-1 engineering behind **`CAND-00-NO-BUILD`** Stage-0 Concierge discovery (`<20%` commit or `>=60%` `2D` sufficiency halts build cleanly, saving `\$229.7k`!), and execute `CAND-05-HYBRID-UNIFIED` via isolated `BP-01..06` templates so Retail (`CAND-01`), AEC (`CAND-03`), or Labs (`CAND-02`) can be trimmed cleanly without discarding shared infrastructure.
4. **Source Examples & Negative Evidence:**
   - **Phase 17 Scoring Sensitivity ([`candidate_scoring_sensitivity.csv`](../17-mvp-product-development/data/candidate_scoring_sensitivity.csv)):** **`CAND-00-NO-BUILD` wins `#1` in Bootstrap (`4.535`) & India Access (`4.280`)**, **`CAND-05` wins `#1` in Balanced (`4.250`), Rev Speed (`4.250`), & Ecosystem Pull (`4.425`)**, while **`CAND-10-OPEN-WORLD-D` ranks dead last (`#11`) across ALL `5` profiles (`1.400–2.900`)**.
   - **Local vs External Approval Discipline ([`mvp_milestones_and_approval_gates.csv`](../17-mvp-product-development/data/mvp_milestones_and_approval_gates.csv)):** Local macOS handles UI/JSON mockups, `world_hash` simulation, and local `STEST` CI scripts (`MS-0`), whereas human discovery outreach (`33–47` prospects), `4GB` Android field telemetry, `\$26k` third-party audits, hiring, and paid billing ALWAYS require explicit separate authorizations (`MS-1..MS-4`).
5. **Worked Example `[STRATEGIC STOP SCENARIO]`:** Suppose during Stage-2 `PLT-GATE-2` (`Months 13–20`), university `LTI 1.3` procurement drags past `12` months with `0` paid renewals while eyewear/furniture showrooms (`CAND-01`) achieve positive kept-order ROI in `60` days. Instead of burning all `\$289.5k` sustaining two sales tracks, the founder cuts the stalled education onboarding track (`PIVOT2`), concentrating `RES-02` onto `CAND-01` commercial accounts while keeping the declarative engine compatible cleanly for future campus reactivation.
6. **Trade-Offs:** Preserving optionality (`slower Step-0 discipline`) vs rushing premature full-world complexity (`irreversible \$500k–\$1.4M burn before D6 proof`).
7. **Practical Exercise & Rubric (`LAB-05`):** Given `MS-0..MS-4` and `PLT-GATE-0..3`, classify `8` concrete engineering actions into `(a) authorized local prototype now`, `(b) requires separate founder/ethics sign-off`, and `(c) requires accredited third-party specialist`.
8. **Knowledge Check & Decision (`Q-O1..2`):** See [Report 08](08-practical-labs-assessments-rubrics-and-glossary.md#area-o). Defend OR reverse the `CAND-00 -> CAND-05` progression when a well-funded advisor pushes to pivot straight into public `<18` avatar gaming (`CAND-10`).
