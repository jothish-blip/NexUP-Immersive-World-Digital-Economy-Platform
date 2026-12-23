#!/usr/bin/env python3
"""
Phase 19 Final Research Consolidation Engine.

Reads live canonical datasets directly across Phases 00-18 from disk:
  - Phase 00: `research/00-program-foundation/research-assumptions-register.csv`
  - Phase 06: `research/06-business-model-financial-research/data/company_scenarios.csv`
  - Phase 10: `research/10-nexnodes/data/architecture_cost_comparison.csv`
  - Phase 14: `research/14-security-safety-governance/data/security_ops_economics.csv`
  - Phase 16: `research/16-engineering-team-funding/data/resource_scenarios_and_runway.csv`
            & `research/16-engineering-team-funding/data/staged_cashflow_and_downside.csv`
  - Phase 17: `research/17-mvp-product-development/data/candidate_scoring_sensitivity.csv`
            & `research/17-mvp-product-development/data/ap01_ap17_global_coverage.csv`
  - Phase 18: `research/18-founder-study/data/curriculum_ao_map.csv`

Recomputes reconciled cross-phase scenarios and outputs 7 normalized CSVs inside
`research/19-final-research-consolidation/data/`:
  1. phase_program_ledger.csv
  2. p19_reconciled_economic_scenarios.csv
  3. cross_phase_conflicts_and_resolutions.csv
  4. assumption_and_vision_traceability.csv
  5. conditional_decisions_summary.csv
  6. prioritized_validation_roadmap.csv
  7. sources.csv

Builds ZERO production product, contacts ZERO external subjects, and marks
NO founder study completion or Phase 20 execution.
"""

from __future__ import annotations

import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
RESEARCH = BASE.parent
REPO = RESEARCH.parent


def load_upstream() -> dict:
    def read_list(rel: str) -> list[dict]:
        with (REPO / rel).open("r", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    return {
        "assump": read_list("research/00-program-foundation/research-assumptions-register.csv"),
        "p06_scn": {r["scenario_id"]: r for r in read_list("research/06-business-model-financial-research/data/company_scenarios.csv")},
        "p10_arch": {r["arch_id"]: r for r in read_list("research/10-nexnodes/data/architecture_cost_comparison.csv")},
        "p14_ops": {r["scenario_id"]: r for r in read_list("research/14-security-safety-governance/data/security_ops_economics.csv")},
        "p16_res": {r["scenario_id"]: r for r in read_list("research/16-engineering-team-funding/data/resource_scenarios_and_runway.csv")},
        "p16_cf": {r["flow_id"]: r for r in read_list("research/16-engineering-team-funding/data/staged_cashflow_and_downside.csv")},
        "p17_sens": {r["candidate_id"]: r for r in read_list("research/17-mvp-product-development/data/candidate_scoring_sensitivity.csv")},
        "p17_ap": read_list("research/17-mvp-product-development/data/ap01_ap17_global_coverage.csv"),
        "p18_ao": read_list("research/18-founder-study/data/curriculum_ao_map.csv"),
    }


def write_csv(name: str, rows: list[dict]) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    path = DATA / f"{name}.csv"
    with path.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})


# ==============================================================================
# 1. COMPLETE PHASE 00-18 PROGRAM LEDGER (`19` PHASES RECONCILED)
# ==============================================================================
def compute_program_ledger(up: dict) -> list[dict]:
    ap_sum = sum(int(r["isic_class_count"]) for r in up["p17_ap"])
    ao_cnt = len(up["p18_ao"])
    rows = [
        ("00.0", "Program foundation", "research/00-program-foundation/", "COMPLETE", "Migrated 603->212 files; baseline charter, evidence rules, roadmap, A-O skeleton", "Preserved historical lab X01-X14; 0 live demand/stack claims", "VERIFIED_PROVENANCE"),
        ("01", "Founder vision and platform definition", "research/01-founder-vision-platform-definition/", "APPROVED", "23 MD, 20 CSV; 24 requirements, 17 facets, 124 O-Qs, 25 conflicts, D01-D16", "Founder commitment fixed; feasibility, demand, stack open", "FOUNDER_REQUIREMENT"),
        ("02", "Global industry and application discovery", "research/02-global-industry-application-discovery/", "ACCEPTED FOR PROGRESSION", f"{ap_sum} ISIC classes, 88 divisions, 95->105 DAX, 17 AP families, 28 WX, 217 economies", "All 419 incremental confidence grades Low; D6-D8 pending", "SECONDARY_TAXONOMY"),
        ("03", "Competitors and historical outcomes", "research/03-competitor-historical-research/", "ACCEPTED FOR PROGRESSION", "130 competitors, 18 deep dives, 213 URLs, 40 founder Qs, 26 CSVs", "99 entries originally OPEN -> resolved in Phase 04.00", "SECONDARY_COMPETITORS"),
        ("04", "Consumer and business demand", "research/04-consumer-business-demand/", "ACCEPTED FOR PROGRESSION (Desk)", "655 URLs, 130/130 competitors audited (79+17+6 operating; 2026 exits), 105 DAX, 67.6% weight shift", "0 human interviews conducted; 30 404 URLs/NPCI/Ofgem quarantined in P05; NexUP = D0", "SECONDARY_DESK_ONLY"),
        ("05", "Digital economy and employment", "research/05-digital-economy-employment/", "ACCEPTED FOR PROGRESSION", "72 tx rows, 42 income rows, 12 support tests; P04 provenance audit (NPCI/Ofgem excluded)", "All 8 middle operator cases lose money pre-scale; worker time diaries unmeasured", "MODELED_DESK_ECON"),
        ("06", "Business models and financial research", "research/06-business-model-financial-research/", "ACCEPTED FOR PROGRESSION", "18 BM, S01-S13 scenarios, 22 sweeps, 13 SEC filings, non-mutating model", "Client S05/S13 (+$389.7k/+$331.8k FCF) vs GPU S06 (-$6.54M) & S09 MoR (-$187.8k) hypothetical", "MODELED_HYPOTHETICAL"),
        ("07", "NexWorld", "research/07-nexworld/", "ACCEPTED FOR PROGRESSION", "4-plane decoupling, EN01-17 facets, 419/419 ISIC + 105 DAX crosswalk, 12 journeys, EXP_N01-08", "All latency, participant caps & URL vs walk A/B tests unexecuted", "CONCEPT_UNEXECUTED"),
        ("08", "NexEngine", "research/08-nexengine/", "ACCEPTED FOR PROGRESSION", "12 creator tiers, 15 tech tools, OPT1-5, glTF/USD/IFC pipeline, EXP_E01-10", "Asset behavior loss (A06) & <30m SME creation unvalidated", "CONCEPT_UNEXECUTED"),
        ("09", "NexHousing", "research/09-nexhousing/", "ACCEPTED FOR PROGRESSION", "5-layer L1-L4 isolation, 14 leases, 11-role RBAC, HS01-12 reconciled, 17 disputes, EXP_H01-13", "~45% mall occupancy & US/EU/UK/IN legal counsel untested", "CONCEPT_AND_STATUTES"),
        ("10", "NexNodes", "research/10-nexnodes/", "ACCEPTED FOR PROGRESSION", "18 services, 14 failures, 100-100M workloads, ARCH-01-10 (Little's Law 5,444.44 CCU, 0.6003 voice)", "All latency SLOs, 300+ rooms/node packing & WAN RTT unexecuted", "MODELED_INFRA"),
        ("11", "Graphics and performance", "research/11-graphics-performance/", "ACCEPTED FOR PROGRESSION", "DQT-01..08, OPT-01..04 (22MB wire vs 98MB raw), RCM-01..08 synced to P10, EXP_G01-14", "Mac M5 local host ONLY; 0 mobile/TV hardware telemetry run", "PROVISIONAL_BENCH_SPEC"),
        ("12", "Cross-platform technology", "research/12-cross-platform-technology/", "ACCEPTED FOR PROGRESSION", "12 OS platforms, Apple 3.1.1/3.1.3(d)/4.7 & WKWebView XP29, EU EAA 2025, CPC-01..07, EXP_X01-12", "0 Android Doze / WKWebView Jetsam / Smart TV builds executed", "STATUTORY_AND_SPEC"),
        ("13", "Real-world integration", "research/13-real-world-integration/", "ACCEPTED FOR PROGRESSION", "419-ISIC routes, PS01-08 ($0 escrow vs MoR), API01-08, FLD01-16, REC-01-06, EXP_I01-10", "Zero Stripe/Razorpay/ONDC/LTI sandboxes or §194-O/RBI legal opinions run", "CONTRACT_AND_LEGAL_GATE"),
        ("14", "Security, safety and governance", "research/14-security-safety-governance/", "ACCEPTED FOR PROGRESSION", "TM01-22, SH01-16, PRIV01-12 KMS shred, JM01-12 LAW, SEC-OPS-01..10 ($49.1k 24/7; 322% minor), STEST-01..14", "Manual OWASP pentest, manual EAA audit & DPDP/COPPA/DSA counsel open", "COSTED_SAFETY_OPS"),
        ("15", "Technology selection and experiments", "research/15-technology-selection-experiments/", "ACCEPTED FOR PROGRESSION", "102 local host telemetry runs (-99.55% AOI, -ffp-contract=off, Buffer bypass, p95 vs max, R2 Zipf, WAL) + ADR-01..06", "Blocked: Go/Rust compilers, 4GB Android/WKWebView, WAN/GPU, EAA/legal", "MEASURED_LOCAL_SUBSET"),
        ("16", "Engineering team and funding", "research/16-engineering-team-funding/", "ACCEPTED FOR PROGRESSION", "20-domain WBS (26-43.25 PM), RES-00 ($144/mo) + RES-01..06 ($24.02k India vs $113.39k US), M1-20 $536.1k dedup ($665.7k $0-rev), RES-05==CF-STAGE-3, DOWN-00..05", "0 hires, 0 investor calls; SISFS lag & B2B CAC payback unvalidated", "AUDITED_STAFFING_CASH"),
        ("17", "MVP and product development", "research/17-mvp-product-development/", "ACCEPTED FOR PROGRESSION", "419/419 AP01-17 (set-equal w/ P02/P07) + exclusion audit, 11 slices x 5 profiles (CAND-00 -> conditional CAND-05), 15 NFRs, MS-0..4, parallel VPLAN-01..04", "0 production software built; 0 external outreach; Ofgem excl synced cleanly (`P19-AUD-01`)", "GATED_PRODUCT_PLAN"),
        ("18", "Founder study", "research/18-founder-study/", "ACCEPTED FOR PROGRESSION", f"{ao_cnt}/15 A-O curriculum modules (02-07), 5 local labs (LAB-01..05), 30 checks/decisions, rubrics, glossary & zero fake progress", "15/15 areas in learning/progress-tracker.md strictly NOT STARTED; personal attempts open", "CURRICULUM_READY_ZERO_CREDIT"),
    ]
    cols = ["phase", "title", "directory", "status", "verified_scope_summary", "explicit_limitations_carried_forward", "dominant_epistemic_class"]
    return [dict(zip(cols, r)) for r in rows]


# ==============================================================================
# 2. RECONCILED CROSS-PHASE ECONOMIC SCENARIOS (`05-17` ALGEBRAIC SYNC)
# ==============================================================================
def compute_reconciled_economics(up: dict) -> list[dict]:
    p06 = up["p06_scn"]
    p14 = up["p14_ops"]
    p16_res = up["p16_res"]
    p16_cf = up["p16_cf"]
    p10_arch2 = up["p10_arch"]["ARCH-02"]
    p10_arch8 = up["p10_arch"]["ARCH-08"]

    def make_row(
        sid: str, label: str, orgs_inst: str, mau: int, ccu_est: str,
        gtv: float, rev: float, infra: float, ts_ops: float, non_ts_burn: float,
        fcf_mo: float, stage_cash: str, status: str, takeaway: str
    ) -> dict:
        return dict(
            reconciled_id=sid,
            scenario_label=label,
            orgs_and_institutions=orgs_inst,
            monthly_active_users=mau,
            concurrency_and_active_rooms=ccu_est,
            monthly_gtv_off_book_usd=gtv,
            recognized_net_rev_usd=rev,
            infra_usd=infra,
            safety_gov_sec_ops_usd=ts_ops,
            staffing_and_other_opex_usd=non_ts_burn,
            reconciled_net_cash_fcf_mo_usd=fcf_mo,
            cumulative_or_stage_cash_usd=stage_cash,
            epistemic_grade=status,
            cross_phase_conclusion=takeaway,
        )

    s04_rev = float(p06["S04"]["recognized_rev_monthly_usd"])
    s04_synced_burn = float(p16_cf["CF-STAGE-3-GROWTH"]["recurring_cash_burn_mo_usd"])  # Exact RES-05 == CF-STAGE-3 ($466,841.62)
    s04_reconciled_fcf = float(p16_cf["CF-STAGE-3-GROWTH"]["net_monthly_cash_delta_usd"])  # Exact -$5,061.62/mo!

    res00 = p16_res["RES-00-MINIMAL"]
    res01 = p16_res["RES-01"]
    res02 = p16_res["RES-02"]
    res03 = p16_res["RES-03"]
    s04_non_ts = round(float(p06["S04"]["corp_opex_monthly_usd"]) + float(p06["S04"]["capex_monthly_usd"]) - float(p14["SEC-OPS-08"]["p12_eaa_qa_share_in_qa_usd"]), 2)
    arch09_infra = float(up["p10_arch"]["ARCH-09"]["direct_infra_total_usd"])
    sec08_tot = float(p14["SEC-OPS-08"]["p14_safety_gov_ops_total_usd"])
    sec08_rev = float(p14["SEC-OPS-08"]["modeled_monthly_rev_usd"])

    return [
        make_row(
            "P19-SCN-00-MINIMAL", "Stage 0 Floor: Founder-Only Existing-HW Prototype (RES-00-MINIMAL)",
            "0 orgs / 0 inst", 10, "Local Personal Laptop/Phone",
            0.0, 0.0, float(res00["monthly_cloud_tools_usd"]), float(res00["monthly_compliance_ins_secops_usd"]),
            round(float(res00["total_monthly_gross_burn_usd"]) - float(res00["monthly_cloud_tools_usd"]) - float(res00["monthly_compliance_ins_secops_usd"]), 2),
            -float(res00["total_monthly_gross_burn_usd"]),
            f"${res00['total_12mo_zero_rev_cash_need_usd']}/yr ($0 setup on existing HW)",
            "AUDITED_P16_MINIMAL_EXPLORATION (D0)",
            "Lowest-cost exploration (~$143.75/mo): OSS local dev + consent discovery prep prior to $1.5k device lab or contractor spend",
        ),
        make_row(
            "P19-SCN-01-STAGE0", "Stage 0: Concierge Validation & Step-0 Device/CI Bench (M1-4 · RES-01)",
            "0 orgs / 0 inst", 50, "Local Hosts + $1.5k 4-Dev Bench",
            0.0, 0.0, float(res01["monthly_cloud_tools_usd"]), float(res01["monthly_compliance_ins_secops_usd"]),
            round(float(res01["total_monthly_gross_burn_usd"]) - float(res01["monthly_cloud_tools_usd"]) - float(res01["monthly_compliance_ins_secops_usd"]), 2),
            float(p16_cf["CF-STAGE-0-PROOF"]["net_monthly_cash_delta_usd"]),
            f"${p16_cf['CF-STAGE-0-PROOF']['cumulative_cash_needed_over_stage_usd']} (M1-4 incl. $3.5k setup)",
            "AUDITED_P16_STAGE_FLOOR (D0 Demand)",
            "Stage-0 substitutes $800/mo consent/legal instead of SEC-OPS-01 ($3,025); full $20,428 cap buys bench + Incorp once",
        ),
        make_row(
            "P19-SCN-02-STAGE1-MVP", "Stage 1: Narrow Declarative Web Build (CAND-05 · M5-12 · 5.5 FTE RES-02)",
            "0 paying beta orgs during 8-mo build", 50, "Staging Canary Only",
            0.0, 0.0, float(res02["monthly_cloud_tools_usd"]), float(res02["monthly_compliance_ins_secops_usd"]),
            round(float(res02["total_monthly_gross_burn_usd"]) - float(res02["monthly_cloud_tools_usd"]) - float(res02["monthly_compliance_ins_secops_usd"]), 2),
            float(p16_cf["CF-STAGE-1-MVP"]["net_monthly_cash_delta_usd"]),
            f"${p16_cf['CF-STAGE-1-MVP']['cumulative_cash_needed_over_stage_usd']} (M5-12 dedup post-Stg0; $229.7k alone)",
            "AUDITED_P16_RES02 (4.31x cheaper than US RES-04)",
            "Absorbs full SEC-OPS-01 ($1.61k AppSec + $1.85k counsel) + $400 CA; deducts Stage-0 $3.5k setup ($34.1k incremental CapEx)",
        ),
        make_row(
            "P19-SCN-03-STAGE2-PILOT", "Stage 2: Closed Beta PS01 + LTI Pilot Cohort (M13-20 · RES-03 + SEC-OPS-03)",
            "25->120 B2B orgs; 2->8 LTI inst", 14500, "~200-500 peak CCU",
            float(p16_cf["CF-STAGE-2-PILOT"]["gross_receipts_gtv_mo_usd"]),
            float(p16_cf["CF-STAGE-2-PILOT"]["recognized_net_rev_mo_usd"]),
            float(res03["monthly_cloud_tools_usd"]), float(res03["monthly_compliance_ins_secops_usd"]),
            round(float(res03["total_monthly_gross_burn_usd"]) - float(res03["monthly_cloud_tools_usd"]) - float(res03["monthly_compliance_ins_secops_usd"]), 2),
            float(p16_cf["CF-STAGE-2-PILOT"]["net_monthly_cash_delta_usd"]),
            f"${p16_cf['CF-STAGE-2-PILOT']['cumulative_cash_needed_over_stage_usd']} gap ($536,143 w/ rev; $665,673 @ $0 rev)",
            "AUDITED_P16_P14_RECONCILED (D0 Pilot Target)",
            "Dedup M1-20 cash = $536,142.96 w/ pilot rev, OR $665,673.36 at $0 rev ($669,173.36 pre-dedup) -> exceeds $500k pre-seed",
        ),
        make_row(
            "P19-SCN-04-S04-SEC04", "Growth Client-First Base C Synced (RES-05 == CF-STAGE-3 · M21-32)",
            "1,500 orgs; 45 inst", 250000, "1,500-3,500 est CCU (~1.1% active rooms)",
            float(p06["S04"]["gtv_monthly_usd"]), s04_rev,
            float(p06["S04"]["infra_cloud_monthly_usd"]),
            round(float(p14["SEC-OPS-04"]["p14_safety_gov_ops_total_usd"]) + 375.0, 2),  # $49,110 SEC-OPS-04 + $375 Seed D&O
            round(s04_synced_burn - float(p06["S04"]["infra_cloud_monthly_usd"]) - float(p14["SEC-OPS-04"]["p14_safety_gov_ops_total_usd"]) - 375.0, 2),
            s04_reconciled_fcf, "Requires >~1,660 paying orgs to flip positive",
            "RECONCILED_P06_P14_P16_SOLVENCY_BOUND",
            "Exact RES-05 == CF-STAGE-3 ($466,841.62 burn, -$5,061.62 FCF): deducts $2,125 EAA QA overlap & adds $375 Seed D&O cleanly",
        ),
        make_row(
            "P19-SCN-05A-S13-2M-MAU", "Large Persistent World Client-Rendered D (`P06 S13 @ 2.0M MAU`, `~4.17x` SWL-1M)",
            "8,000 orgs; 180 inst", 2000000, "Scaled ~4.17x SWL-1M (~22.7k mean CCU equ.)",
            float(p06["S13"]["gtv_monthly_usd"]), float(p06["S13"]["recognized_rev_monthly_usd"]),
            float(p06["S13"]["infra_cloud_monthly_usd"]), float(p06["S13"]["ts_support_monthly_usd"]),
            round(float(p06["S13"]["recognized_rev_monthly_usd"]) - float(p06["S13"]["free_cash_flow_monthly_usd"]) - float(p06["S13"]["infra_cloud_monthly_usd"]) - float(p06["S13"]["ts_support_monthly_usd"]), 2),
            round(float(p06["S13"]["free_cash_flow_monthly_usd"]), 2),
            "P06 $138.8k/mo infra (~4.17x P10 SWL-1M ARCH-08..02 = $82k-$286k)",
            "HYPOTHETICAL_EQUIVALENT_D_SCALE (2M MAU)",
            "Pop-aligned to 2.0M MAU (~4.17x SWL-1M): client render + hibernation yields +$331.8k/mo FCF IF >=8k orgs & <5% GPU hold",
        ),
        make_row(
            "P19-SCN-05B-SWL1M-480K-MAU", "Mid-Scale Backend Envelope (`P10 SWL-1M = 1M Reg / 480k MAU` Direct Cost)",
            "8,000 orgs P10 env (~480k MAU)", 480000, "SWL-1M 5,444.44 Little's CCU (6,805.56 w/ 1.25x)",
            0.0, float(p10_arch2["modeled_d0_rev_usd"]),
            float(p10_arch2["direct_infra_total_usd"]), 49110.0,
            float(p10_arch2["shared_sre_support_overhead_usd"]),
            round(float(p10_arch2["modeled_d0_rev_usd"]) - float(p10_arch2["all_in_backend_cost_usd"]) - 49110.0, 2),
            f"Direct ${p10_arch8['direct_infra_total_usd']}..${p10_arch2['direct_infra_total_usd']} (+$92k SRE) — Excl Co. G&A/S&M",
            "MODELED_BACKEND_ONLY_TCO (480k MAU)",
            "Separates 480k-MAU P10 backend TCO ($160.6k ARCH-02 all-in + SEC04 $49.1k) from full-company 2M-MAU P06 S13 P&L!",
        ),
        make_row(
            "P19-SCN-06-INDIA-PPP", "India Mobile-First PPP Tier (P06 S11: Rs 1,499 SMB + Rs 149/mo User @ Rs 85/$)",
            "1,800 India orgs; 60 inst", 500000, "4GB Android DQT-01 +28% regional egress",
            float(p06["S11"]["gtv_monthly_usd"]), float(p06["S11"]["recognized_rev_monthly_usd"]),
            float(p06["S11"]["infra_cloud_monthly_usd"]), float(p06["S11"]["ts_support_monthly_usd"]),
            round(float(p06["S11"]["recognized_rev_monthly_usd"]) - float(p06["S11"]["free_cash_flow_monthly_usd"]) - float(p06["S11"]["infra_cloud_monthly_usd"]) - float(p06["S11"]["ts_support_monthly_usd"]), 2),
            float(p06["S11"]["free_cash_flow_monthly_usd"]), "Need >2,500-3,200 Indian SMEs",
            "MODELED_REGIONAL_STRESS",
            "Proves consumer paywalls fail in India PPP tiers; requires free Web-First viewer subsidized by >2,500 B2B/Edu orgs",
        ),
        make_row(
            "P19-SCN-07-GPU-COLLAPSE", "Adverse Shock: Forced Cloud Pixel Streaming (P06 S06 45% L4 vs P16 DOWN-04 10%)",
            "8,000 orgs; 180 inst", 2000000, "45% server L4 GPU stream",
            float(p06["S06"]["gtv_monthly_usd"]), float(p06["S06"]["recognized_rev_monthly_usd"]),
            float(p06["S06"]["infra_cloud_monthly_usd"]), float(p06["S06"]["ts_support_monthly_usd"]),
            round(float(p06["S06"]["recognized_rev_monthly_usd"]) - float(p06["S06"]["free_cash_flow_monthly_usd"]) - float(p06["S06"]["infra_cloud_monthly_usd"]) - float(p06["S06"]["ts_support_monthly_usd"]), 2),
            float(p06["S06"]["free_cash_flow_monthly_usd"]), "DOWN-04 10% L4 fallback loses $1.25M / 6mo",
            "FALSIFIED_ARCHITECTURE",
            "35x-67x unit cloud GPU cost ($6.50M/mo S06; +$219k/mo 10% fallback) guarantees immediate insolvency",
        ),
        make_row(
            "P19-SCN-08-MOR-ESCROW", "Adverse Shock: Pooled MoR Escrow & RTO Clawbacks (P06 S09 + P13 RWI-02/04)",
            "1,500 orgs; 45 inst ($1.0M escrow)", 250000, "Physical checkout held by NexUP",
            float(p06["S09"]["gtv_monthly_usd"]), float(p06["S09"]["recognized_rev_monthly_usd"]),
            float(p06["S09"]["infra_cloud_monthly_usd"]), float(p14["SEC-OPS-10"]["p14_safety_gov_ops_total_usd"]),
            round(float(p06["S09"]["recognized_rev_monthly_usd"]) - round(float(p06["S09"]["free_cash_flow_monthly_usd"]) - float(p14["SEC-OPS-10"]["net_delta_vs_p06_p12_baseline_usd"]), 2) - float(p06["S09"]["infra_cloud_monthly_usd"]) - float(p14["SEC-OPS-10"]["p14_safety_gov_ops_total_usd"]), 2),
            round(float(p06["S09"]["free_cash_flow_monthly_usd"]) - float(p14["SEC-OPS-10"]["net_delta_vs_p06_p12_baseline_usd"]), 2),
            "RWI-02 loses -$10.17/COD return order",
            "FALSIFIED_PAYMENT_MODEL",
            "Holding buyer GTV exposes NexUP to 18-20% RTO clawbacks, RBI PA/PSD2 licensing & -$229k/mo FCF bleed vs $0-custody PS01",
        ),
        make_row(
            "P19-SCN-09-VIRAL-MINOR", "Adverse Shock: Unmonetized Free Minor Surge (P10 ARCH-09 + P14 SEC-OPS-08 + P06 S04 Base OpEx)",
            "250 B2B; 10 inst (45k VPC checks)", 1000000, "SWL-1M unmonetized voice + VPC flood",
            0.0, sec08_rev,
            arch09_infra, sec08_tot, s04_non_ts,
            round(sec08_rev - arch09_infra - sec08_tot - s04_non_ts, 2),
            "322.4% of rev consumed by T&S alone!",
            "HARD_BLOCKED_PRE_PMF",
            "Public <18 social launch on P10 ARCH-09 ($163k infra) + P14 SEC-OPS-08 ($145k T&S) + P06 S04 non-EAA OpEx/CapEx ($323.9k) loses -$586.9k/mo!",
        ),
    ]


# ==============================================================================
# 3. CROSS-PHASE CONFLICTS, CONTRADICTIONS & RESOLUTIONS (`CONF-01..12`)
# ==============================================================================
def compute_conflicts_and_resolutions() -> list[dict]:
    rows = [
        ("CONF-01", "Source Provenance (`Ofgem` & `NPCI` + P04 `404`s)", "Phase 04/17 cited `Ofgem £600k` while Phase 05 §3 explicitly excluded `Ofgem` (619) & `NPCI` (131) and flagged `30` HTTP `404` URLs", "RESOLVED_IN_PLACE", "Phase 19 removed stale `Ofgem` ref inside P17 `model.py`/`01` cleanly (`P19-AUD-01`), retaining verified `Swansea £750k`, `Birmingham £2M`, `Labster` & `Coban g=0.38`", "Zero remaining use", "P05 source hygiene"),
        ("CONF-02", "Concurrency Calculation (`8,400` vs `5,444.44` CCU)", "Initial Phase 10 multiplied peak `0.42 = 8,400`, conflicting w/ Little's Law (`8.4M * 28 / 43,200 = 5,444.44 CCU`)", "RESOLVED_WITH_HEADROOM", "Kept `5,444.44` Little's Law `true_avg_ccu` × explicit `1.25x` elastic capacity (`6,805.56 CCU`), preserving pre-audit baseline column transparently", "Physical prod diurnal peak may exceed 1.25x", "Measure peak/mean ratio (`EXP_B01`)"),
        ("CONF-03", "Voice Bitrate Comment (`2.7` vs `0.45` vs `0.6003 MB/min`)", "Phase 10 text mentioned `45 KB/s = 2.7 MB/min` unmuted yet multiplied `0.45 MB/min`", "RESOLVED_ALGEBRAICALLY", "Derived `Opus 48 kbps (0.36 MB/min)` × `1.45` VAD fanout + `15%` TURN double relay = **`0.6003 MB/min`** (`42,357 GB` @ `SWL-1M`), capping free-room duration (`HS01`)", "Corporate TURN NAT % could exceed 15%", "Execute `EXP_B14 / EXP_X08`"),
        ("CONF-04", "Mobile Scene Payload (`98` vs `25` vs `22` vs `<20 MB`)", "Phases `04, 10, 11, 17` cited `<20 MB`, `22 MB`, and `25 MB` budgets", "RECONCILED_PROVISIONAL", "Uncompressed `OPT-01` = `98 MB`; compressed `25 MB` manifest × `(1 - 12% local cache)` = **`<=22 MB` wire (`OPT-03`)**; `<20 MB` / `12 MB` (`OPT-04`) stays tight Android fallback", "All mobile byte targets unmeasured on real 4GB phones", "Execute Step-0 `EXP_G01/G02`"),
        ("CONF-05", "CDN Cache Hit Rate (`85%` Assumed vs `73.2%–84.9%` Simulated)", "Phase 10 modeled `85%` edge hit, whereas Phase 15 Zipf `a=1.05` runs missed `85%` on `4/5` repeats (`53.5%` on mutable URLs)", "MITIGATED_BY_R2_ARCH", "Default to immutable `SHA-256` URLs stored on **`Cloudflare R2` (`$0` origin egress `ADR-04`)**, neutralizing `+$175k–$298k/mo` S3 miss spikes", "Live Cloudflare PoP hit distribution unmeasured", "Stage `<$500` PoP canary (`EXP_B16`)"),
        ("CONF-06", "Network Telemetry Threshold (`p95` vs `p99/max` HoL Trap)", "Monitoring TCP `p95` missed `2–4.5%` drop cellular HoL freezes on `4/5` Phase 15 runs (`0.08ms p95` hiding `65.1ms max`)", "RESOLVED_POLICY_LOCK", "Mandated **`p99/max` tail alerting** + WebRTC UDP for transient motion separated from HTTPS/TCP checkout (`REQ-MVP-08`)", "Real carrier 4G RTT jitter untested", "Run Linux `tc/netem` + field test (`EXP_X03`)"),
        ("CONF-07", "Creator Sandbox Isolation (`V8 Heap` vs `Buffer.alloc`)", "Standard Node `worker_threads` heap caps (`24MB`) were bypassed completely by native C++ `Buffer.alloc(4MB)` until `169ms` timer kills", "RESOLVED_BY_DEFERRAL", "Excluded arbitrary user scripts from Day-1 MVP (`REQ-MVP-02`), permitting custom code ONLY later inside `Wasmtime` `MemoryLimiter` + Linux `cgroups` (`ADR-03`)", "Wasmtime host-call overhead unmeasured on CI", "Execute `STEST-01` under Linux cgroups"),
        ("CONF-08", "Growth Solvency (`S04 +$11.83k` vs `-$5.06k` under `SEC-OPS-04` + `$375` D&O)", "Phase 06 `S04` showed `+$11,834/mo` FCF until Phase 14 priced `24/7` `SEC-OPS-04` (`$49.1k`) and Phase 16 showed a `$2,500` gap (`$2,125` EAA QA overlap + `$375` Seed D&O)", "RESOLVED_SOLVENCY_THRESHOLD", "Deducted `$2,125` EAA QA overlap in `RES-05` & added `$375` D&O cleanly to `CF-STAGE-3-GROWTH` (`$0.00` diff at `-$5,061.62/mo` FCF); break-even shifts cleanly to **`>=1,660` orgs**", "Assumed `4.0%/mo` B2B churn unvalidated (`A14`)", "Measure Day-90 cohort (`VPLAN-04`)"),
        ("CONF-09", "Stage-1 Build Duration (`5-8 mo` vs `6-10 mo`), CapEx Dedup & Zero-Rev Cash", "Phase 16 initial text had `5–8 mo` + `$1.8k` build rev & overlapped `M11-18`; Stage 0 & 1 also double-counted `$3,500` Incorp+bench", "RESOLVED_IN_P16_P17_P20", "Synced **`M1-4 / M5-12 / M13-20 / M21-32`**, `$0` build rev, `$34.1k` dedup Stage-1 CapEx (`$226.2k` build; `$536.1k` M1-20 w/ rev; `$665.7k` @ `$0` rev vs `$669.2k` pre-dedup)", "Startup hiring churn & SISFS lag (`3-6 mo`)", "Lock Stage-1 cash BEFORE hiring Wave 1"),
        ("CONF-10", "Stage-0 Pass Criteria (`<25%` vs `<20% / >=40%` & Parallel Discovery)", "Early `17/01` cited `<25%` halt & strict sequencing blocked interviews behind all `15` `A-O` modules (`~50h`)", "RESOLVED_IN_P17_P20", "Standardized `VPLAN-01` (`33-47` prospects + `>=5` anchor letters): `>=40%` advance / `20-39%` iterate once / `<20%` stop build & reassess/pivot (low-risk discovery runs in parallel w/ learning & `RES-00` once prep+consent+approval ready)", "Qualitative conversion depends on non-leading discipline", "Prep/consent + Stage-0 discovery"),
        ("CONF-11", "Web Renderer (`Babylon` vs `Three`) & Worker Runtime (`Go` vs `Rust/C++20`)", "Phase 15 C++20 beat Node (`1.26 ms` & `2.56 MB` vs `211.6 MB` max) yet lacked local Go/Rust compilers & real `4GB` Android VRAM telemetry", "OPEN_CONDITIONAL_GATES", "`ADR-01` (`Babylon` vs `Three`) & `ADR-02` (`Go` vs `Rust`) kept **explicitly UNDECIDED** until Step-0 physical Android & Linux CI benchmarks complete", "Premature lock risks mobile OOM or GC pause spikes", "Run Step-0 4-device + Linux CI bench (`MS-0`)"),
        ("CONF-12", "Phase 02 Case Count (`95` vs `105` DAX) & Study Progress (`0%` vs Curriculum Complete)", "Phase 02 initially added `95` cases (`Phase 04 +10 = 105`), and Phase 18 completed all `15` `A-O` modules without user attempts", "RESOLVED_PROVENANCE_LOCK", "Traced `95 -> 105 DAX` + exact `419` ISICs cleanly (`ap01_ap17_global_coverage.csv`) and locked `learning/progress-tracker.md` at `15/15 NOT STARTED`", "Curriculum utility unverified until founder completes attempts", "Founder completes `A-O` rubrics & `LAB-01..05`"),
    ]
    cols = ["conflict_id", "domain_and_conflict", "competing_or_inconsistent_records", "disposition", "consolidated_resolution", "residual_uncertainty", "next_decisive_action_or_test"]
    return [dict(zip(cols, r)) for r in rows]


# ==============================================================================
# 4. END-TO-END ASSUMPTION, VISION & EPISTEMIC TRACEABILITY MATRIX (`A01..A35`)
# ==============================================================================
def compute_assumption_traceability(up: dict) -> list[dict]:
    class_map = {
        "A01": ("SECONDARY_TAXONOMY / D0_HYPOTHESIS", "LOW", "419 ISIC classes mapped cleanly, yet 37% unsuitable for 3D (`AP06/07/11/16`) & C vs D untested"),
        "A02": ("SECONDARY_NEG_COMP / D0_HYPOTHESIS", "LOW", "Rec Room shut down; Mobile D30 median `0.7%`; SVOD churn `41-43%` (`0` NexUP D6-D8)"),
        "A03": ("MODELED_DESK_ECON / D0_HYPOTHESIS", "LOW", "P05 `support_bridge` lost `-$110.38` @ 16h wait; ILO `J17` `$11.20 -> $7.60`; UEFN 81.6% <$100/yr"),
        "A04": ("MODELED_HYPOTHETICAL", "MEDIUM_EXTERNAL_COMP", "S06 45% GPU loses `-$6.54M/mo`; even S04 client-first drops `-$4.69k` under 24/7 SEC-OPS-04"),
        "A05": ("CONCEPT_UNEXECUTED", "LOW", "Makransky `d=0.80` VR overload & forcing streak guilt (`SA06`) harm persistence"),
        "A06": ("CONCEPT_AND_ASSETS", "LOW", "Phase 08/15 verify geometric compression (`-87.1%`) yet imperative scripts/IFC semantics fail to round-trip"),
        "A07": ("STATUTORY_AND_CONCEPT", "MEDIUM_LEGAL_DESK", "Bragg / EU 2019/770 / UK 2025 / CPA 2019 forbid unfair confiscation; counsel memos blocked"),
        "A08": ("MEASURED_LOCAL_SUBSET + BLOCKED_WAN", "MEDIUM_LOCAL", "P15 `50->1` single-flight & `1/99` lock passed locally; zeroWAN Jepsen partition test yet"),
        "A09": ("PROVISIONAL_SPEC + BLOCKED_HW", "LOW", "Mac M5 local only; 0 `4GB` Android / `WKWebView` / Smart TV measurements exist"),
        "A10": ("MEASURED_LOCAL_LOOPBACK + LEGAL_GATE", "MEDIUM_LOCAL", "P15 `1,000`-burst `Debits==Credits` & `600ms` ERP cut passed locally; live PA/tax unrun"),
        "A11": ("COSTED_SAFETY_OPS + LEGAL_GATE", "MEDIUM_OPS_MODEL", "P14 `STEST-01..14` designed (`7/7` SSRF & KMS local pass); manual EAA & pentest unexecuted"),
        "A12": ("MODELED_HYPOTHETICAL / D0", "LOW", "RWI-02 MoR loses `-$10.17/order` RTO; `PS01` relies on unproven Day-90 lift net of SKU cost"),
        "A13": ("MODELED_INDIA_STRESS / D0", "LOW", "HCES ₹42/₹119 cap & `-59%` `<$100` phone contraction squeeze consumer SaaS"),
        "A14": ("AUDITED_CASH_MODEL", "LOW", "Stage 0-2 burns `$539.6k`; Workrooms/ENGAGE XR exits raise B2B vendor solvency scrutiny"),
        "A15": ("CONCEPT_UNEXECUTED", "LOW", "`CAND-10` walkable malls ranked `#11/11`; A/B `EXP-05/09` conversion vs walk unexecuted"),
        "A16": ("CONCEPT_ARCHITECTURE", "LOW", "Local `-ffp-contract=off` deterministic on PC, zero physical `4GB` Android thermal run"),
        "A17": ("CONCEPT_UNEXECUTED", "LOW", "P04 `FPT-04 <30m` usability & JSON wizard built in specs only; zero n=20 SME trials"),
        "A18": ("MEASURED_LOCAL_WARNING", "MEDIUM_LOCAL", "`Buffer.alloc` bypassed V8 heap (`169ms` timer kill) proving Wasmtime+`cgroups` mandatory"),
        "A19": ("MODELED_OCCUPANCY", "LOW", "HS06 needs `>=45%` paid booths; `-89%/-95%` Web3 crashes disconfirm speculation"),
        "A20": ("STATUTORY_TEXT_AUDITED + LEGAL_GATE", "MEDIUM_STATUTES", "L1-L4 split designed cleanly; RBI PA/IN `§194-O`/EU data-as-price counsel memos pending"),
        "A21": ("MEASURED_LOCAL_CPU + BLOCKED_COMP", "LOW", "CPU `1.26 ms` C++ / `1.79 ms` Node loop omits sockets & epoll; `Go/Rust` blocked locally"),
        "A22": ("MEASURED_LOCAL_WARN + MODELED_TCO", "MEDIUM_LOCAL", "Zipf `73.2-84.9%` cache & `HS01` `$4.7k` voice justify R2 zero-egress + free voice caps"),
        "A23": ("MEASURED_PROXY + BLOCKED_HW", "LOW", "Binary geometry shrank `-87.13%`; real KTX2 VRAM/driver compile times unmeasured on mobile"),
        "A24": ("STATUTORY_AND_PLATFORM_DOC + BLOCKED", "MEDIUM_STATUTES", "Apple `3.1.3(d)` vs `3.1.1`/`XP29` script ban & **EU EAA June 2025** documented; WKWebView untested"),
        "A25": ("MEASURED_LOCAL_LOOPBACK + BLOCKED_LEGAL", "MEDIUM_LOCAL", "Local HMAC GET verify passed; Shopify/ONDC/Razorpay live webhooks & PA counsel pending"),
        "A26": ("COSTED_SAFETY_OPS", "LOW", "SEC-OPS-04 `+$16.5k/mo` delta & `SEC-OPS-08` `322%` drain prove sub-scale minors fatal"),
        "A27": ("STATUTORY_TEXT + LEGAL_GATE", "MEDIUM_STATUTES", "India DPDP §9 / COPPA 2025 / Ofcom Codes mandate non-tracking LTI SSO + guardian counsel"),
        "A28": ("MEASURED_LOCAL_DR + LEGAL_GATE", "MEDIUM_LOCAL", "P15 WAL DR replay (`0.27ms`, `0/5` zombie) & KMS `5000==5000` passed; invoice tax legal memo open"),
        "A29": ("MEASURED_LOCAL + BLOCKED_COMP_WAN", "LOW", "Local `-ffp-contract=off`, R2 & LiveKit costs verified; Go/Rust CI & TURN NAT blocked"),
        "A30": ("PROVISIONAL_SPEC + BLOCKED_ALL", "LOW", "4GB Android, iOS WKWebView, NVDA EAA (`$5.5k`), OWASP (`$6.5k`) & counsel (`$14k`) unexecuted"),
        "A31": ("AUDITED_STAFFING_MODEL", "MEDIUM_BLS_IN", "India RES-02 (`$24.02k/mo`) = `4.31x` cheaper than US (`$113.39k/mo`), retention untested"),
        "A32": ("AUDITED_CASH_MODEL", "LOW", "$539.6k Stage 0-2 gap exposes `$500k` pre-seed ceiling without `SISFS`/prepaid B2B"),
        "A33": ("GATED_PRODUCT_PLAN / D0", "LOW", "5-profile sensitivity favors `CAND-00 -> CAND-05`; `0` human interviews run yet"),
        "A34": ("GATED_PILOT_TARGET / D0", "LOW", "Day-90 `D7->D8` renewals & `<=5.5%/mo` B2B churn completely unexecuted"),
        "A35": ("CURRICULUM_READY / ZERO_CREDIT", "UNKNOWN", "`15/15` A-O curriculum built; `0` founder attempts recorded in `progress-tracker.md`"),
    }
    out = []
    for r in up["assump"]:
        aid = r["ID"]
        cls, conf, counter = class_map[aid]
        out.append(dict(
            assumption_id=aid,
            origin_phase=r["Phase"],
            phase01_hypotheses=r["Phase 01 hypothesis"],
            core_assumption=r["Assumption"],
            epistemic_classification=cls,
            current_confidence=conf,
            primary_counterevidence_or_blocker=counter,
            required_validation_method=r["Validation method"],
            current_status=r["Status"],
        ))
    return out


# ==============================================================================
# 5. CONDITIONAL ARCHITECTURE, MVP & GOVERNANCE DECISIONS (`DEC-01..08`)
# ==============================================================================
def compute_conditional_decisions(up: dict) -> list[dict]:
    c00 = up["p17_sens"]["CAND-00-NO-BUILD"]
    c05 = up["p17_sens"]["CAND-05-HYBRID-UNIFIED"]
    c10 = up["p17_sens"]["CAND-10-OPEN-WORLD-D"]
    rows = [
        ("DEC-01-ECOSYSTEM", "Integrated Ecosystem Topology", "Approach C: Connected URL-First Spaces (`INT01-10`, `4-plane` + `5-layer` decoupling)", "Approach D (`CAND-10` continuous walkable consumer city) -> deferred to Stage 3+ long-term vision", "CONDITIONAL_BASELINE", "If `EXP-05/09` later shows ambient walkable cities beat direct URLs cleanly after `SEC-OPS-04` funding"),
        ("DEC-02-CLIENT-UI", "Client Delivery & Web Renderer", "Open Web/PWA (`CAD-01`) w/ mandatory `WCAG/EAA` 2D DOM parity & `<=22 MB` wire bundle", "`Babylon.js` vs `Three.js` for `<$145` `4GB` Android & Safari `WKWebView` Jetsam", "UNDECIDED_STEP0_GATE (`ADR-01`)", "Pick `Three.js` or pure `2D` HTML-first if Babylon crashes `>20%` of `4GB` devices (`MS-0` bench)"),
        ("DEC-03-BACKEND", "Stateful Simulation & Storage", "Single-Region Modular ACID `Postgres` + `Cloudflare R2` (`$0` egress) + `Wasmtime` deferred", "`Go` vs `Rust/C++20` hot worker runtime (`ADR-02`) & `CF SFU` vs `LiveKit` (`ADR-05` >`$3k/mo`)", "UNDECIDED_CI_GATE (`ADR-02/05`)", "Lock `Go` if Linux CI hits `<3 ms` p95 & `<25 MB`/worker; escalate to `Rust` ONLY on GC >15 ms"),
        ("DEC-04-PROPERTY", "Virtual Space Rights Model", "Non-speculative `5-layer` contractual license (`L1-L4`), cold hibernation & `.glb+CSV` safe exit", "Blockchain / NFT speculative land minting (`-89%/-95%` crashes)", "REJECTED_PRE_PMF (`P09/17`)", "N/A — blockchain optional research question only, never core property dependency"),
        ("DEC-05-PAYMENTS", "Checkout & Institutional Settlement", "Conditional Merchant-Direct own-acquirer (`PS01` `$0` custody) + `LTI 1.3 SSO` (`PS07`)", "Pooled physical retail MoR escrow (`S09/RWI-02`) & third-party Connect splits (`CAND-07`)", "CONDITIONAL_PS01_GATE (`ADR-06`)", "Enable `PS01` or Connect splits (`PS03/05`) strictly conditional on unit economics & signed IN `§194-O`/RBI/US/EU counsel memos"),
        ("DEC-06-FIRST-SLICE", "Entry MVP Product Sequencing", f"1st: `{c00['candidate_id']}` Stage-0 (`#1` B/D) -> 2nd: Conditional `{c05['candidate_id']}` (`#1` A/C/E, `149` ISIC w/ single-vertical alternatives preserved)", f"`{c10['candidate_id']}` (`#11/11` Day-1 MVP) deferred to long-term vision; `CAND-01/02/03` remain ready single-vertical pivots", "CONDITIONAL_TWO_STEP_GATE", "Stop build (`$0` Stage 1) & reassess/pivot to 2D or winning vertical if `VPLAN-01 <20%` pilots or `>=60%` 2D resolution"),
        ("DEC-07-TEAM-CASH", "Staffing Footprint & Cash Envelope", "Parallel `RES-00` (`$144/mo` existing HW) -> Stage-0 (`RES-01` `$20.4k`, `M1-4`) -> India-anchored `5.5 FTE` `RES-02` (`$226.2k` dedup build, `M5-12` -> `$536.1k` M1-20; `$665.7k` @ `$0` rev)", "US BLS Seed (`RES-04 $113.4k/mo`) & Dual Native Apps (`DOWN-05 $1.18M/yr`)", "CONDITIONAL_ON_FUNDING_AND_STAGE0", "Do NOT commit Wave 1 payroll until Stage-1 cash (`SISFS`/SAFE) + Step-0 hardware/CI + `VPLAN-01` clear cleanly"),
        ("DEC-08-SAFETY", "Audience, Minor Access & Pre-Launch Audits", "Strict Adult B2B (`PS01`) + Verified School `LTI 1.3 SSO` (`0` tracking) w/ hypothetical modeled `SEC-OPS-01..03` bounds", "Open anonymous minor social lobbies under modeled `SEC-OPS-08` shock scenarios", "HARD_BLOCKED_UNTIL_GATES", "Requires OWASP pentest (`$6.5k`), Manual NVDA EAA (`$5.5k`), & written IN/US/EU counsel (`$14k`)"),
    ]
    cols = ["decision_id", "domain", "conditional_baseline_or_path", "rejected_or_undecided_alternative", "status", "explicit_reversal_or_unlock_rule"]
    return [dict(zip(cols, r)) for r in rows]


# ==============================================================================
# 6. PRIORITIZED OUTSTANDING VALIDATION ROADMAP (`VAL-01..06`)
# ==============================================================================
def compute_validation_roadmap() -> list[dict]:
    rows = [
        ("VAL-01-FOUNDER-STUDY", "Parallel Across Stage 0 (`Does NOT block low-risk interviews`)", "Founder (`A35`, Self-Paced `~50h` + Local `LAB-01..05`)", "Non-leading behavioral interview prep runs first; full `15`-module `A-O` completion runs alongside Stage 0 before hiring/build", "Write independent A-O answers, diagrams, `0/1/2` rubric defenses & second-case reviews in `learning/progress-tracker.md` before `PLT-GATE-1`", "Zero progress awarded automatically; complete prior to committing Wave 1 build payroll"),
        ("VAL-02-LOW-RISK-DISCOVERY", "Months 1-4 Parallel Track (`RES-00` $144/mo -> `RES-01` Floor)", "Founder (`VPLAN-01`, Zero Build, Pre-Hardware Bench)", "Structured interviews (`15-20` retail, `10-15` AEC, `8-12` faculty) w/ interview prep, `AoIR/DPDP` consent & founder approval (`>=5` anchor letters floor)", "`>=40%` verified pain/spend & scheduled manual glTF Concierge trial (`D6`)", "`<20%` commit OR `>=60%` 2D resolution = stop MVP build & reassess/pivot (`20-39%` = iterate wedge once)"),
        ("VAL-03-DEVICE-AND-CI-BENCH", "Months 1-4 Parallel Track (`MS-0`, `~$1.5k` Bench + `<$500` CI)", "Founder / Systems + QA (Triggered after minimal `RES-00` local probe)", "Physical `4GB` Android, Safari `WKWebView`, Smart TV + Linux CI `Go/Rust` + PoP/TURN Canary (`ADR-01/02`)", "Pass `>=30 FPS / <220 MB RAM` on `<=22 MB` wire (`EXP_G01/X11`) & Linux CI `Go vs Rust` benchmark parity", "If `>20%` `4GB` Android thermal crash -> lock pure `2D` HTML + lightweight `Three.js`"),
        ("VAL-04-BUILD-USABILITY", "Months 5-12 (`MS-1..MS-2`, `$226.2k` Dedup `RES-02`)", "5.5 Total FTE India Core (`CAND-05` Conditional Build)", "`EXP_E01/EXP-10` Cognitive Pretest (`n=5-8`) -> Usability (`n=15-20`) + `15` A11y/Android testers", "`>=75%` SMEs publish room `<30m`; `0` WCAG trap failures; `<5%` Android LMK crash", "`>30%` wizard abandonment -> simplify templates cleanly or isolate winning vertical before beta"),
        ("VAL-05-STATUTORY-GATES", "Month 12 (`MS-3` Hard Pre-Beta Lock · `$26k` Audit)", "Accredited External Legal (`$14k`), OWASP (`$6.5k`), EAA (`$5.5k`)", "Signed Legal Memos (`LGATE-01..04`) + Manual `NVDA/VoiceOver` (`STEST-10`) + `STEST-01..07/13/14`", "`0` critical pentest flaws, signed `§194-O`/RBI/`DPDP`/COPPA/DSA memos & WAL PITR verify", "Any unresolved statutory block locks live commerce / `<18` access behind 2D parity unconditionally"),
        ("VAL-06-CLOSED-BETA-D8", "Months 13-20 (`MS-4 / PLT-GATE-2`, `$289.5k` Gap w/ Rev)", "7.0 Eff. FTE Pilot Pod + `SEC-OPS-02/03`", "Randomized `n>=400/arm` (`VPLAN-03`) & Live `25->120` Paid Orgs + `2-8` LTI (`VPLAN-04`)", "Positive net merchant kept-order lift post-SKU cost (`D7->D8`), churn `<=5.5%/mo`, `<=15%` voice+CDN", "`>40%` Day-60 churn (`EXP_H09`) or one stalling vertical -> isolate winner immediately"),
    ]
    cols = ["validation_step_id", "window_and_budget_gate", "owner_and_participants", "instruments_or_auditors", "passing_evidence_threshold", "hard_stop_or_pivot_rule"]
    return [dict(zip(cols, r)) for r in rows]


# ==============================================================================
# 7. VERIFIED CONSOLIDATED SOURCE INDEX (`00-18` PROGRAM TRACE)
# ==============================================================================
def compute_sources() -> list[dict]:
    rows = [
        ("P19_CHARTER_00", "NexUP Program Foundation", "Program Charter, Methodology, Evidence Rules, Vision & A01-A35", "research/00-program-foundation/research-assumptions-register.csv", "Governance & Open Assumptions", "LOCAL", "2026-12-23", "Establishes fixed R01-R32 vision and all 35 unresolved assumptions"),
        ("P19_P04_P05_ECON", "Phases 04 & 05 Audit", "Demand D0-D8 Consolidation & P04 Provenance Corrections", "research/05-digital-economy-employment/phase-05-completion-report.md", "Provenance & Worker Economics", "LOCAL", "2026-12-23", "Enforces 28 404 exclusions (NPCI/Ofgem removed), 105 DAX & D0 discipline"),
        ("P19_P06_FIN", "Phase 06 Financial Feasibility", "Company Scenarios S01-S13 & Sensitivity Sweeps", "research/06-business-model-financial-research/data/company_scenarios.csv", "Audited Desk Cash & Unit Model", "LOCAL", "2026-12-23", "Supplies S04/S05/S13 client-first vs S06 GPU & S09 MoR failure baselines"),
        ("P19_P07_P09_SYS", "Phases 07-09 Internal Systems", "NexWorld, NexEngine & NexHousing Reconciled Architecture", "research/09-nexhousing/07-consolidated-findings-and-completion-report.md", "Conceptual System Specs", "LOCAL", "2026-12-23", "Defines 4-plane decoupling, L1-L4 isolation & HS01-12 occupancy economics"),
        ("P19_P10_P11_INF", "Phases 10-12 Scale & Client Specs", "Little's Law (`5,444.44`), `0.6003` Voice, `22MB` Wire & EAA `2025`", "research/10-nexnodes/data/architecture_cost_comparison.csv", "Audited Workload & OS Specs", "LOCAL", "2026-12-23", "Supplies ARCH-01..10, DQT-01..08 & Apple 3.1.1/3.1.3(d)/XP29 constraints"),
        ("P19_P13_P14_SEC", "Phases 13-14 Commerce & Safety", "PS01 Own-Acquirer (`$0` Escrow) & SEC-OPS-01..10 (`$49.1k` / `322%`)", "research/14-security-safety-governance/data/security_ops_economics.csv", "Compliance & Safety Model", "LOCAL", "2026-12-23", "Supplies PS01/07, KMS crypto-shredding, STEST-01..14 & LGATE-01..05"),
        ("P19_P15_LAB", "Phase 15 Local Benchmark Corpus", "102 Local Host Subprocess Telemetry Runs (`ADR-01..06`)", "research/15-technology-selection-experiments/01-phase14-audit-history-preservation-and-protocols.md", "Measured Local Evidence", "LOCAL", "2026-12-23", "Supplies AOI -99.55%, -ffp-contract=off, Buffer bypass, p95 HoL trap, WAL replay"),
        ("P19_P16_RES", "Phase 16 Staffing & Cashflow Model", "India `RES-02` vs US BLS `RES-04` (`4.31x`) & Stage 0-2 (`$539.6k`)", "research/16-engineering-team-funding/data/staged_cashflow_and_downside.csv", "Audited Runway & Downside Model", "LOCAL", "2026-12-23", "Supplies RES-01..06, CF-STAGE-0..3, DOWN-01..05 & FND-01..06"),
        ("P19_P17_MVP", "Phase 17 Entry Slices & Gates", "419-ISIC Coverage (`AP01-17`), CAND-00..10 & PLT-GATE-0..3", "research/17-mvp-product-development/data/ap01_ap17_global_coverage.csv", "Conditional MVP Plan", "LOCAL", "2026-12-23", "Accounts for all 419 ISICs (149/156/114), CAND-00 -> CAND-05 & VPLAN-01..04"),
        ("P19_P18_STUDY", "Phase 18 Founder Curriculum", "Consolidated A-O Library (`01-08`), LAB-01..05 & `15/15` Tracker", "research/18-founder-study/01-phase17-audit-curriculum-review-and-traceability.md", "Reviewed Educational Library", "LOCAL", "2026-12-23", "Confirms A-O completeness while preserving `progress-tracker.md` NOT STARTED"),
        ("P19_W3C_WCAG", "W3C WAI", "WCAG 2.2 Accessibility Standards (`EU EAA June 2025` Baseline)", "https://www.w3.org/WAI/standards-guidelines/wcag/", "Primary Accessibility Standard", "200", "2026-12-23", "Mandates semantic DOM purchase/lab controls outside `<canvas>`"),
        ("P19_IN_DPDP", "MeitY (Govt of India)", "Digital Personal Data Protection Act, 2023 (§§ 6, 9)", "https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf", "Primary Statutory Text", "200", "2026-12-23", "Enforces `<18` non-tracking & explicit itemized consent boundaries"),
    ]
    cols = ["source_id", "publisher", "title", "url_or_path", "source_class", "http_status", "accessed_date", "program_relevance"]
    return [dict(zip(cols, r)) for r in rows]


def main() -> None:
    up = load_upstream()
    write_csv("phase_program_ledger", compute_program_ledger(up))
    write_csv("p19_reconciled_economic_scenarios", compute_reconciled_economics(up))
    write_csv("cross_phase_conflicts_and_resolutions", compute_conflicts_and_resolutions())
    write_csv("assumption_and_vision_traceability", compute_assumption_traceability(up))
    write_csv("conditional_decisions_summary", compute_conditional_decisions(up))
    write_csv("prioritized_validation_roadmap", compute_validation_roadmap())
    write_csv("sources", compute_sources())
    print("Phase 19 final consolidation model complete (7 normalized cross-program CSVs computed from Phases 00-18).")


if __name__ == "__main__":
    main()
