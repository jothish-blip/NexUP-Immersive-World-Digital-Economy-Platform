# 02 · Multi-Profile Sensitivity Scoring, Conditional Selection & Reversal Conditions

## 1. Five-Profile Quantitative Sensitivity Analysis ([`candidate_scoring_sensitivity.csv`](data/candidate_scoring_sensitivity.csv))

Consistent with Phase 04's discovery that single-weight rankings mask critical trade-offs, [`model.py`](model.py) scores all `11` slices across five dimensions (`1.0–5.0`: Demand Evidence `ev`, Unit Margin & Low T&S Load `ue`, Low Effort/Device Fit `ef`, 4-System Ecosystem Leverage `lx`, and Day-1 Legal Safety `lg`) under five opposing weighting profiles (`A: Balanced`, `B: Bootstrapped Cash Conservation`, `C: Fast B2B Payback`, `D: India 4GB Device / PPP`, `E: Long-Term 4-System Ecosystem Pull`):

| Candidate ID | Balanced (`A`) | Bootstrap (`B`) | Rev Speed (`C`) | India Access (`D`) | Ecosystem (`E`) | Rank Spread | Disposition |
|---|---:|---:|---:|---:|---:|---|---|
| **`CAND-05-HYBRID-UNIFIED`** | **`4.250 (#1)`** | `4.085 (#3)` | **`4.250 (#1)`** | `4.140 (#2)` | **`4.425 (#1)`** | **`R1..R3`** | **Shortlist Winner (Conditional on Stage-0 Concierge)** |
| **`CAND-00-NO-BUILD`** | `3.930 (#3)` | **`4.535 (#1)`** | `4.110 (#2)` | **`4.280 (#1)`** | `3.075 (#9)` | `R1..R9` | **Mandatory Stage-0 Gate Before Building `CAND-05`** |
| **`CAND-01-FIT-RETAIL`** | `3.915 (#4)` | `4.010 (#4)` | `4.060 (#3)` | `3.985 (#4)` | `3.690 (#4)` | `R3..R4` | Top Single-Vertical Pivot Option |
| **`CAND-03-AEC-CAD-REVIEW`** | `3.985 (#2)` | `3.860 (#5)` | `4.060 (#4)` | `3.885 (#5)` | `4.025 (#2)` | `R2..R5` | Strongest B2B Margin/CAD Niche |
| **`CAND-02-SCAFFOLD-LABS`** | `3.870 (#5)` | `3.780 (#6)` | `3.930 (#5)` | `3.810 (#6)` | `3.930 (#3)` | `R3..R6` | Institutional Retention Pillar of `CAND-05` |
| **`CAND-04-VENUE-SIGHTLINE`** | `3.750 (#6)` | `4.150 (#2)` | `3.920 (#6)` | `4.000 (#3)` | `3.185 (#8)` | `R2..R8` | Low Effort Widget (Weak World Leverage) |
| **`CAND-09-CIVIC-TRANSIT`** | `3.255 (#7)` | `3.265 (#7)` | `3.240 (#7)` | `3.245 (#7)` | `3.280 (#6)` | `R6..R7` | Deferred (`12–24 mo` Municipal Lag) |
| **`CAND-07-CREATOR-MKT`** | `3.000 (#8)` | `2.715 (#10)` | `2.875 (#8)` | `2.840 (#8)` | `3.435 (#5)` | `R5..R10` | Deferred (`Stage 3+` Supply Scale) |
| **`CAND-06-CLUB-SOCIAL`** | `2.850 (#10)` | `2.755 (#8)` | `2.580 (#10)` | `2.770 (#10)` | `3.240 (#7)` | `R7..R10` | Deferred Secondary Social Layer |
| **`CAND-08-WORKER-SERVICE`** | `2.860 (#9)` | `2.745 (#9)` | `2.780 (#9)` | `2.800 (#9)` | `3.060 (#10)` | `R9..R10` | Deferred Cold-Start Freelance Hub |
| **`CAND-10-OPEN-WORLD-D`** | **`1.965 (#11)`** | **`1.400 (#11)`** | **`1.615 (#11)`** | **`1.605 (#11)`** | **`2.900 (#11)`** | **`R11..R11`** | **Rejected as MVP / Preserved in Long-Term Vision** |

## 2. Conditional Recommendation & Explicit Reversal Triggers

**Two-Step Conditional Recommendation (No Production Code Approved Without Stage-0 Proof):**
1. **Immediate First Step (`Stage 0 — MANDATORY`): Execute `CAND-00-NO-BUILD` (`RES-01` `$20.4k`)**, which ranks **#1 under Bootstrapped Cash Conservation (`B`) and India Low-End Access (`D`)**. Use manual clickable/static glTF URL probes with real merchants, AEC firms, and faculty alongside Phase 17 Step-0 physical `4GB` Android benchmarks and `Go vs Rust` CI verification before committing full engineering headcount.
2. **Conditional Narrow MVP Candidate (`Stage 1 -> Stage 2`): `CAND-05-HYBRID-UNIFIED` (`Approach C` Unified Declarative Utility Spaces Core)** ranks **#1 in `A`, `C`, and `E`** (`R1..R3` stable shortlist) because ONE shared template engine (`26–43.25 PM` `RES-02`) validates commercial **Fit/AEC Spaces (`AP01/02/13/14` `PS01` own acquirer)** alongside **University/Technical Procedural Classrooms (`AP05` `PS07` LTI 1.3 SSO)** while strictly isolating out public minors, custody wallets, and native mobile app stores.

### Conditions That Overturn or Pivot This Selection
- **Stop, Pivot or Reassess (`CAND-00` wins Stage 0):** If Stage-0 Concierge produces `<20%` genuine pilot commitments or `>=60%` confirm 2D photos/videos/PDFs solve their problem (`20–39%` = iterate/narrow Concierge wedge once and re-evaluate; `>=40%` = pass `VPLAN-01`), stop software build on this candidate cleanly rather than forcing permanent inaction—reassess alternative segments or keep pure `2D` workflows.
- **Pivot to Single-Vertical `CAND-01` (Retail Fit) or `CAND-03` (AEC Clash Booth):** If Stage-1/2 trials show institutional LTI cycles stalling `>9–12` months while merchant showrooms convert fast — OR conversely if B2B retail fails `EXP-01` return lift while university labs renew cleanly (`CAND-02`), cut the lagging branch immediately inside one shared codebase.
- **Pivot to Mobile/HTML-First 2D Viewer (`Three.js`):** If `CAND-05` Babylon scenes exceed `22 MB` / crash `>20%` of physical `4GB` Android handsets (`ADR-01` / `EXP-14`).
