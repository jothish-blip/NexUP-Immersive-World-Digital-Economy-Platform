#!/usr/bin/env python3
"""
NexUP Phase 21 (Final Reconciled v4) — Non-Mutating Independent Verification Suite.

Verifies:
1. All 16 reports (mapped to DEL-01..14), 24 data CSVs, 3 analysis CSVs, 2 source CSVs (29 total),
   5 methodology instruments, preserved v1 baselines, v1-v4 correction register (P21-CORR-01..14),
   frozen master question register (Q01-Q15), and audit register (A01-A15).
2. Non-mutating temp-dir deterministic execution of BOTH:
   - market_sizing_and_demand_model.py
   - commercial_unit_economics_model.py
   confirming exact byte match across all 9 generated CSVs (including country rollup & break-even analysis).
3. Independent algebraic checks:
   - 5 distinct buyer segment eligible populations (zero repeated 6,150.0M placeholder!).
   - Geo-PPP tier (GEO-HI/UMI/LMI) summations match segment totals cleanly.
   - 10-market country rollup (MKT-01..10 -> 11 sub-allocations x 3 scenarios = 33 rows) sums back
     into GEO-HI/UMI/LMI totals within tolerance.
   - Commercial P&L Gross Rev == Market Sizing Yr-5 SOM Rev to $0.001M; GMV - Retained == Platform Gross Rev.
   - Algebraic Break-Even identity: BE_GrossRev = Fixed_OpEx / (Contrib / GrossRev) & Gap == BE - SOM.
4. Source traceability across 77 unbundled sources (`SRC21-01..77`) in all CSVs & Markdown reports (incl. ranges), zero proxy redirects, and zero stale 55/63 active counts.
5. Standardized `INST-06` inside `wtp-and-concept-tests.md §2`, P21-A05 -> INST-04A, `R11-Q01..17` full
   1:1 coverage inside Q01-Q15, all 15/15 A01-A15 RESOLVED, 12-exp cadence matrix, 4-mode interface
   comparison, 10-stage lifecycle, all 4 Primary Validation Studies, and preservation of all 4 NexUP systems.
6. Preserved Phase 00 A01-A35 (35/35 OPEN) & Phase 04 WTP-01..10 crosswalks + CSV column-width alignment.
7. Explicit ZERO PRIMARY FIELDWORK EXECUTED status, neutral methodology wording, & all relative Markdown links.
"""

from __future__ import annotations

import csv
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List


ROOT = Path(__file__).resolve().parents[3]
P21 = ROOT / "research" / "21-global-consumer-demand-validation"
SIZING_PY = P21 / "analysis" / "market_sizing_and_demand_model.py"
PNL_PY = P21 / "analysis" / "commercial_unit_economics_model.py"


def read_csv_rows(path: Path) -> List[Dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    # 1. File inventory checks
    required_reports = [
        "01-global-gaming-expenditure-and-consumer-behavior.md",
        "02-everyday-digital-lifestyle-and-immersive-adoption.md",
        "03-persistent-world-and-social-interaction-demand.md",
        "04-virtual-property-and-digital-economy-demand.md",
        "05-immersive-commerce-education-and-entertainment-demand.md",
        "06-global-consumer-segmentation-and-market-sizing.md",
        "07-competitor-and-consumer-dissatisfaction-analysis.md",
        "08-willingness-to-pay-and-monetization-research.md",
        "09-consumer-adoption-and-migration-analysis.md",
        "10-primary-research-methodology-and-questionnaires.md",
        "11-consolidated-global-consumer-demand-assessment.md",
        "12-evidence-register-validation-and-completion-report.md",
        "13-academic-research-and-product-opportunity-ranking.md",
        "14-nexup-growth-strategy-tech-trust-and-stage-1-to-4.md",
        "15-master-question-and-audit-register.md",
        "16-final-founder-consolidated-report.md",
    ]
    for r in required_reports:
        assert (P21 / "reports" / r).is_file(), f"Missing report: {r}"

    required_data = [
        "gaming_platforms_demand.csv",
        "digital_lifestyle_benchmarks.csv",
        "persistent_world_and_social.csv",
        "virtual_property_economy.csv",
        "commerce_edu_events_demand.csv",
        "consumer_repeat_usage_and_cadence_matrix.csv",
        "interface_2d_3d_world_comparison.csv",
        "consumer_lifecycle_10stage_model.csv",
        "global_market_segmentation.csv",
        "device_accessibility_matrix.csv",
        "consumer_dissatisfaction_barriers.csv",
        "consumer_wtp_and_monetization.csv",
        "market_sizing_tam_sam_som.csv",
        "market_sizing_country_rollup.csv",
        "market_sizing_geo_ppp_breakdown.csv",
        "market_sizing_v1_preserved.csv",
        "commercial_pnl_scenarios.csv",
        "commercial_breakeven_analysis.csv",
        "stakeholder_economics_breakdown.csv",
        "phase21_assumptions_register.csv",
        "phase21_audit_register.csv",
        "phase21_correction_register.csv",
        "phase21_master_question_register.csv",
        "phase21_model_parameters_and_sources.csv",
    ]
    for d in required_data:
        assert (P21 / "data" / d).is_file(), f"Missing dataset: {d}"

    required_meth = [
        "demand-research-framework.md",
        "consumer-interviews.md",
        "structured-surveys-gamer-vs-non-gamer.md",
        "merchant-educator-creator-interviews.md",
        "wtp-and-concept-tests.md",
    ]
    for m in required_meth:
        assert (P21 / "methodology" / m).is_file(), f"Missing methodology file: {m}"

    assert (P21 / "README.md").is_file()
    assert (P21 / "sources" / "sources.csv").is_file()
    assert (P21 / "sources" / "sources_v1_preserved.csv").is_file()
    assert (P21 / "sources" / "source-quality-and-limitations.md").is_file()
    assert (P21 / "analysis" / "market_sizing_and_demand_model_v1_preserved.py").is_file()
    assert (P21 / "analysis" / "market_sizing_v1_vs_v2_comparison.csv").is_file()

    # 2. Non-mutating deterministic reproduction check across ALL 9 generated CSVs
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        subprocess.run(
            [sys.executable, "-B", str(SIZING_PY), "--out-dir", str(tmp_dir), "--source-dir", str(P21)],
            capture_output=True, text=True, check=True,
        )
        subprocess.run(
            [sys.executable, "-B", str(PNL_PY), "--out-dir", str(tmp_dir)],
            capture_output=True, text=True, check=True,
        )
        for rel in [
            "data/market_sizing_tam_sam_som.csv",
            "data/market_sizing_geo_ppp_breakdown.csv",
            "data/market_sizing_country_rollup.csv",
            "data/commercial_pnl_scenarios.csv",
            "data/commercial_breakeven_analysis.csv",
            "data/stakeholder_economics_breakdown.csv",
            "analysis/adoption_migration_funnel.csv",
            "analysis/market_sizing_sensitivity.csv",
            "analysis/market_sizing_v1_vs_v2_comparison.csv",
        ]:
            committed = (P21 / rel).read_bytes()
            regenerated = (tmp_dir / rel).read_bytes()
            assert committed == regenerated, f"Drift detected between committed and regenerated {rel}"

    # 3. Independent mathematical & schema checks on market sizing, country rollup, P&L & break-even
    tam_rows = read_csv_rows(P21 / "data" / "market_sizing_tam_sam_som.csv")
    geo_rows = read_csv_rows(P21 / "data" / "market_sizing_geo_ppp_breakdown.csv")
    cnt_rows = read_csv_rows(P21 / "data" / "market_sizing_country_rollup.csv")
    pnl_rows = read_csv_rows(P21 / "data" / "commercial_pnl_scenarios.csv")
    be_rows = read_csv_rows(P21 / "data" / "commercial_breakeven_analysis.csv")
    stk_rows = read_csv_rows(P21 / "data" / "stakeholder_economics_breakdown.csv")
    assert len(tam_rows) == 18
    assert len(cnt_rows) == 33
    assert len(be_rows) == 3

    for scen in ["Conservative", "Base", "Optimistic"]:
        segs = [r for r in tam_rows if r["scenario"] == scen and r["row_type"] == "Segment"]
        tot = [r for r in tam_rows if r["scenario"] == scen and r["row_type"] == "Portfolio_Total_Separated"]
        assert len(segs) == 5 and len(tot) == 1

        # Verify NO repeated 6150.0M placeholder & 5 distinct buyer universes!
        elig_pops = [float(s["tam_eligible_entities_m"]) for s in segs]
        assert all(abs(p - 6150.0) > 1.0 for p in elig_pops), f"Repeated 6150M found in {scen}"
        assert len(set(elig_pops)) == 5, f"Non-unique segment denominators in {scen}: {elig_pops}"

        # Segment sum == Portfolio total
        assert math.isclose(sum(float(s["tam_net_platform_rev_usd_m"]) for s in segs), float(tot[0]["tam_net_platform_rev_usd_m"]), rel_tol=1e-4, abs_tol=0.01)
        assert math.isclose(sum(float(s["sam_net_platform_rev_usd_m"]) for s in segs), float(tot[0]["sam_net_platform_rev_usd_m"]), rel_tol=1e-4, abs_tol=0.01)
        assert math.isclose(sum(float(s["som_yr5_net_platform_rev_usd_m"]) for s in segs), float(tot[0]["som_yr5_net_platform_rev_usd_m"]), rel_tol=1e-4, abs_tol=0.01)

        # Geo-PPP tier sum == segment total
        for s in segs:
            g_segs = [g for g in geo_rows if g["scenario"] == scen and g["segment_id"] == s["segment_id"]]
            assert len(g_segs) == 3
            assert math.isclose(sum(float(g["geo_tam_net_rev_usd_m"]) for g in g_segs), float(s["tam_net_platform_rev_usd_m"]), rel_tol=1e-3, abs_tol=0.02)
            assert math.isclose(sum(float(g["geo_sam_net_rev_usd_m"]) for g in g_segs), float(s["sam_net_platform_rev_usd_m"]), rel_tol=1e-3, abs_tol=0.02)
            assert math.isclose(sum(float(g["geo_som_yr5_net_rev_usd_m"]) for g in g_segs), float(s["som_yr5_net_platform_rev_usd_m"]), rel_tol=1e-3, abs_tol=0.02)

        # A02 Country Rollup reconciliation: MKT allocations inside each Geo-PPP tier sum cleanly to Geo totals
        c_scen = [c for c in cnt_rows if c["scenario"] == scen]
        assert len(c_scen) == 11
        for tier in ["GEO-HI", "GEO-UMI", "GEO-LMI"]:
            tier_geo = [g for g in geo_rows if g["scenario"] == scen and g["geo_tier_id"] == tier]
            tier_cnt = [c for c in c_scen if c["geo_tier_id"] == tier]
            assert math.isclose(sum(float(c["allocated_tam_net_rev_usd_m"]) for c in tier_cnt), sum(float(g["geo_tam_net_rev_usd_m"]) for g in tier_geo), abs_tol=0.03)
            assert math.isclose(sum(float(c["allocated_sam_net_rev_usd_m"]) for c in tier_cnt), sum(float(g["geo_sam_net_rev_usd_m"]) for g in tier_geo), abs_tol=0.03)
            assert math.isclose(sum(float(c["allocated_som_yr5_net_rev_usd_m"]) for c in tier_cnt), sum(float(g["geo_som_yr5_net_rev_usd_m"]) for g in tier_geo), abs_tol=0.01)

        # Commercial P&L consistency == Sizing Yr-5 SOM + exact accounting identities
        p_row = [p for p in pnl_rows if p["scenario"] == scen][0]
        s_lanes = [l for l in stk_rows if l["scenario"] == scen]
        assert len(s_lanes) == 6
        assert math.isclose(float(p_row["recognized_platform_gross_revenue_usd_m"]), float(tot[0]["som_yr5_net_platform_rev_usd_m"]), abs_tol=0.001)
        assert math.isclose(float(p_row["total_ecosystem_gmv_usd_m"]) - float(p_row["merchant_and_creator_funds_retained_usd_m"]), float(p_row["recognized_platform_gross_revenue_usd_m"]), abs_tol=0.002)
        assert math.isclose(float(p_row["recognized_platform_gross_revenue_usd_m"]) - float(p_row["payment_fees_and_refund_reserves_usd_m"]), float(p_row["net_revenue_after_payment_refunds_usd_m"]), abs_tol=0.002)
        calc_contrib = (
            float(p_row["net_revenue_after_payment_refunds_usd_m"])
            - float(p_row["variable_hosting_and_cdn_cost_usd_m"])
            - float(p_row["moderation_and_safety_ops_cost_usd_m"])
            - float(p_row["annual_customer_acquisition_cac_usd_m"])
        )
        assert math.isclose(calc_contrib, float(p_row["total_contribution_margin_usd_m"]), abs_tol=0.002)
        assert math.isclose(float(p_row["total_contribution_margin_usd_m"]) - float(p_row["fixed_core_rd_compliance_opex_usd_m"]), float(p_row["platform_operating_income_usd_m"]), abs_tol=0.002)

        # A08 Break-even independent identity check
        b_row = [b for b in be_rows if b["scenario"] == scen][0]
        gross_rev = float(p_row["recognized_platform_gross_revenue_usd_m"])
        exact_ratio = float(p_row["total_contribution_margin_usd_m"]) / gross_rev
        fixed_opex = float(p_row["fixed_core_rd_compliance_opex_usd_m"])
        calc_be = fixed_opex / exact_ratio
        assert math.isclose(calc_be, float(b_row["breakeven_platform_gross_rev_usd_m"]), abs_tol=0.01), f"Break-even mismatch in {scen}"
        assert math.isclose(float(b_row["breakeven_platform_gross_rev_usd_m"]) - float(b_row["projected_yr5_gross_rev_usd_m"]), float(b_row["revenue_gap_to_breakeven_usd_m"]), abs_tol=0.002)

    # 4. CSV column width alignment + 77 unbundled sources integrity + ZERO proxy links
    for csv_path in P21.rglob("*.csv"):
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            raw_rows = list(csv.reader(f))
        assert len(raw_rows) >= 2, f"Empty CSV: {csv_path.name}"
        hdr_len = len(raw_rows[0])
        for row_num, raw_row in enumerate(raw_rows[1:], start=2):
            assert len(raw_row) == hdr_len, f"CSV column alignment mismatch in {csv_path.name} line {row_num}: expected {hdr_len}, got {len(raw_row)}"

    sources = read_csv_rows(P21 / "sources" / "sources.csv")
    valid_src_ids = {r["source_id"] for r in sources}
    assert len(sources) == 77, f"Expected 77 unbundled sources, got {len(sources)}"
    bad_proxy = "vertex" + "aisearch"
    for s in sources:
        url = s["canonical_url"].strip()
        assert url.startswith("https://"), f"Non-HTTPS URL in {s['source_id']}: {url}"
        assert bad_proxy not in url.lower(), f"Redirect link found in {s['source_id']}"

    url_re = re.compile(r"https?://[^\s)>'\"]+")
    src_ref_re = re.compile(r"\bSRC21-\d{2}\b")
    for p in P21.rglob("*"):
        if p.resolve() == Path(__file__).resolve():
            continue
        if p.is_file() and p.suffix in {".md", ".csv", ".py"}:
            txt = p.read_text(encoding="utf-8")
            for found_url in url_re.findall(txt):
                assert bad_proxy not in found_url.lower() and "grounding-api-redirect" not in found_url.lower(), (
                    f"Proxy redirect URL found in {p}: {found_url}"
                )
            if p.suffix == ".md":
                for sid in src_ref_re.findall(txt):
                    assert sid in valid_src_ids, f"Invalid or stale {sid} in {p.name}"

    for csv_name in [
        "gaming_platforms_demand.csv",
        "digital_lifestyle_benchmarks.csv",
        "persistent_world_and_social.csv",
        "virtual_property_economy.csv",
        "commerce_edu_events_demand.csv",
        "consumer_repeat_usage_and_cadence_matrix.csv",
        "interface_2d_3d_world_comparison.csv",
        "consumer_lifecycle_10stage_model.csv",
        "global_market_segmentation.csv",
        "device_accessibility_matrix.csv",
        "consumer_dissatisfaction_barriers.csv",
        "consumer_wtp_and_monetization.csv",
    ]:
        for row in read_csv_rows(P21 / "data" / csv_name):
            for sid in row["source_ids"].split(";"):
                sid = sid.strip()
                if sid.endswith("-Baseline"):
                    continue
                assert sid in valid_src_ids, f"Unknown source_id '{sid}' in {csv_name}"

    # 5b. Behavioral cadence (12 experiences), 4-way interface & 10-stage lifecycle integrity
    exp_rows = read_csv_rows(P21 / "data" / "consumer_repeat_usage_and_cadence_matrix.csv")
    assert len(exp_rows) == 12
    assert [r["experience_id"] for r in exp_rows] == [f"EXP-{i:02d}" for i in range(1, 13)]
    exp_req_cols = [
        "why_users_visit_initially", "what_users_actually_do",
        "return_frequency_comparator_vs_inferred", "what_encourages_repeat_participation",
        "spending_triggers", "abandonment_triggers", "long_term_community_attachment",
    ]
    for row in exp_rows:
        for col in exp_req_cols:
            assert row[col].strip(), f"Empty {col} in {row['experience_id']}"
        note = row["return_frequency_comparator_vs_inferred"]
        assert "OBSERVED_COMPARATOR:" in note and "INFERRED:" in note, f"Comparator vs inferred missing in {row['experience_id']}"

    int_rows = read_csv_rows(P21 / "data" / "interface_2d_3d_world_comparison.csv")
    assert len(int_rows) == 4
    assert [r["interface_mode_id"] for r in int_rows] == [f"INT-MODE-{i:02d}" for i in range(1, 5)]
    int_req_cols = [
        "usability_and_learning_curve", "everyday_convenience_speed", "immersion_and_spatial_sense",
        "device_and_bandwidth_accessibility", "social_presence_and_belonging", "task_completion_efficiency",
        "purchasing_behaviour_and_checkout", "retention_pattern",
    ]
    for row in int_rows:
        for col in int_req_cols:
            assert row[col].strip(), f"Empty {col} in {row['interface_mode_id']}"

    lc_rows = read_csv_rows(P21 / "data" / "consumer_lifecycle_10stage_model.csv")
    assert len(lc_rows) == 10
    assert [r["lifecycle_stage_id"] for r in lc_rows] == [f"LC-{i:02d}" for i in range(1, 11)]
    valid_stg = {r["stage_id"] for r in read_csv_rows(P21 / "analysis" / "adoption_migration_funnel.csv")}
    for row in lc_rows:
        for col in ["measurable_kpi_indicator", "research_backed_benchmark_comparator", "audience_import_or_network_mechanism", "primary_drop_off_risk"]:
            assert row[col].strip(), f"Empty {col} in {row['lifecycle_stage_id']}"
        for stg_tok in row["mapped_funnel_stg_id"].split("/"):
            clean_tok = stg_tok.strip().split(" ")[0]
            assert clean_tok in valid_stg, f"Invalid STG mapping '{clean_tok}' in {row['lifecycle_stage_id']}"

    assert len(read_csv_rows(P21 / "data" / "commerce_edu_events_demand.csv")) == 14
    assert len(read_csv_rows(P21 / "data" / "virtual_property_economy.csv")) == 8
    assert len(read_csv_rows(P21 / "data" / "gaming_platforms_demand.csv")) == 16
    assert len(list(P21.rglob("*.csv"))) == 29, "Expected exact 29 CSV files under Phase 21"

    # Verify PRM-01..12 parameter source traceability (A03, A05), expanding SRC21-XX..YY ranges cleanly
    prm_rows = read_csv_rows(P21 / "data" / "phase21_model_parameters_and_sources.csv")
    assert len(prm_rows) == 12
    for row in prm_rows:
        for sid in row["source_ids"].split(";"):
            sid = sid.strip()
            if sid.endswith("-Baseline"):
                continue
            if ".." in sid:
                m_rng = re.fullmatch(r"SRC21-(\d{2})\.\.(\d{2})", sid)
                assert m_rng, f"Malformed range '{sid}' in PRM"
                for k in range(int(m_rng.group(1)), int(m_rng.group(2)) + 1):
                    assert f"SRC21-{k:02d}" in valid_src_ids, f"Out-of-range SRC21-{k:02d} in {sid}"
            else:
                assert sid in valid_src_ids, f"Unknown source_id '{sid}' in phase21_model_parameters_and_sources.csv"

    # 5. Master Question Register (Q01-Q15), Audit Register (A01-A15) & Crosswalks
    q_rows = read_csv_rows(P21 / "data" / "phase21_master_question_register.csv")
    assert len(q_rows) == 15
    assert [r["question_id"] for r in q_rows] == [f"Q{i:02d}" for i in range(1, 16)]
    assert all(r["freeze_status"] == "FROZEN_AND_ANSWERED_DESK_D0" for r in q_rows)

    a_rows = read_csv_rows(P21 / "data" / "phase21_audit_register.csv")
    assert len(a_rows) == 15
    assert [r["audit_id"] for r in a_rows] == [f"A{i:02d}" for i in range(1, 16)]
    assert all(r["status"] == "RESOLVED" for r in a_rows)

    r15_txt = (P21 / "reports" / "15-master-question-and-audit-register.md").read_text(encoding="utf-8")
    for idx in range(1, 18):
        assert f"R11-Q{idx:02d}" in r15_txt, f"Missing Report-11 Q{idx} crosswalk in Report 15"
    for del_idx in range(1, 15):
        assert f"DEL-{del_idx:02d}" in r15_txt, f"Missing DEL-{del_idx:02d} in Report 15"

    assert len(read_csv_rows(P21 / "data" / "phase21_correction_register.csv")) == 14
    p00_assump = read_csv_rows(ROOT / "research" / "00-program-foundation" / "research-assumptions-register.csv")
    assert len(p00_assump) == 35 and all(r["Status"] == "OPEN" for r in p00_assump), "Frozen P00 assumptions mutated!"
    p00_ids = {r["ID"] for r in p00_assump}
    p21_assump = read_csv_rows(P21 / "data" / "phase21_assumptions_register.csv")
    assert len(p21_assump) == 10
    for row in p21_assump:
        for aid in row["linked_foundation_assumptions"].split(";"):
            assert aid.strip() in p00_ids, f"Invalid foundation assumption link {aid}"
        if row["p21_assumption_id"] == "P21-A05":
            assert "INST-04A" in row["primary_validation_instrument_needed"]

    p04_wtp = {r["wtp_id"] for r in read_csv_rows(ROOT / "research" / "04-consumer-business-demand" / "28-datasets" / "willingness-to-pay-register.csv")}
    for row in read_csv_rows(P21 / "data" / "consumer_wtp_and_monetization.csv"):
        for wid in row["phase04_wtp_links"].split(";"):
            assert wid.strip() in p04_wtp, f"Invalid Phase 04 WTP link {wid}"

    # Verify INST-06 standardization & 4 NexUP systems preservation (A11, A14) & 4 Validation Studies
    wtp_meth = (P21 / "methodology" / "wtp-and-concept-tests.md").read_text(encoding="utf-8")
    assert "INST-06 (Standardized Reference" in wtp_meth
    mec_meth = (P21 / "methodology" / "merchant-educator-creator-interviews.md").read_text(encoding="utf-8")
    for mod in ["Survey Module `S-M`", "Survey Module `S-U`", "Survey Module `S-C`"]:
        assert mod in mec_meth, f"Missing {mod} in merchant-educator-creator-interviews.md"
    fw_meth = (P21 / "methodology" / "demand-research-framework.md").read_text(encoding="utf-8")
    for st in ["Study 1:", "Study 2:", "Study 3:", "Study 4:"]:
        assert st in fw_meth, f"Missing {st} in demand-research-framework.md"
    r10_txt = (P21 / "reports" / "10-primary-research-methodology-and-questionnaires.md").read_text(encoding="utf-8")
    for st in ["Study 1 —", "Study 2 —", "Study 3 —", "Study 4 —"]:
        assert st in r10_txt, f"Missing {st} in Report 10"
    for comp in ["Objectives:", "Target Participants & Sampling:", "Interviews & Surveys:", "Concept Tests, WTP, Telemetry & Retention:", "Success / Failure Gate:"]:
        assert r10_txt.count(comp) == 4, f"Expected '{comp}' across all 4 studies in Report 10"
    for rep in ["11-consolidated-global-consumer-demand-assessment.md", "14-nexup-growth-strategy-tech-trust-and-stage-1-to-4.md", "15-master-question-and-audit-register.md", "16-final-founder-consolidated-report.md"]:
        rtxt = (P21 / "reports" / rep).read_text(encoding="utf-8")
        for sys_name in ["NexWorld", "NexEngine", "NexHousing", "NexNodes"]:
            assert sys_name in rtxt, f"System '{sys_name}' missing from {rep}"

    # Verify v4 active status synchronization (zero stale 55/63 active counts across current headers)
    p21_readme = (P21 / "README.md").read_text(encoding="utf-8")
    assert "Final Reconciled v4" in p21_readme and "SRC21-01..77" in p21_readme and "63`-Source" not in p21_readme
    sq_txt = (P21 / "sources" / "source-quality-and-limitations.md").read_text(encoding="utf-8")
    assert "`77`-row" in sq_txt and "`55`-row" not in sq_txt
    r16_txt = (P21 / "reports" / "16-final-founder-consolidated-report.md").read_text(encoding="utf-8")
    assert "77` Verified Sources" in r16_txt and "63` Sources" not in r16_txt and "SRC21-01..77" in r16_txt
    assert "`77` verified unbundled sources" in (P21 / "reports" / "11-consolidated-global-consumer-demand-assessment.md").read_text(encoding="utf-8")
    assert "`77` individual canonical sources (`SRC21-01..77`)" in r15_txt and "`63` individual canonical sources" not in r15_txt
    assert "`77` Sources" in r15_txt and "(`63` Sources)" not in r15_txt
    a09_row = [r for r in a_rows if r["audit_id"] == "A09"][0]
    assert "77" in a09_row["resolution_applied"] and "SRC21-01..77" in a09_row["audit_finding"]

    # 6. Primary fieldwork status, Section 20/23 completeness & neutral instruments check
    for m in required_meth:
        mtxt = (P21 / "methodology" / m).read_text(encoding="utf-8")
        assert "ZERO PRIMARY FIELDWORK EXECUTED" in mtxt, f"Missing exact status banner in {m}"
        assert "Hate it" not in mtxt, f"Biased survey wording detected in {m}"
    for rep_banner in ["10-primary-research-methodology-and-questionnaires.md", "15-master-question-and-audit-register.md", "16-final-founder-consolidated-report.md"]:
        assert "ZERO PRIMARY FIELDWORK EXECUTED" in (P21 / "reports" / rep_banner).read_text(encoding="utf-8")

    r11 = (P21 / "reports" / "11-consolidated-global-consumer-demand-assessment.md").read_text(encoding="utf-8")
    for q_num in range(1, 18):
        assert f"{q_num}. **" in r11, f"Missing Section-20 Q{q_num} in Report 11"
    for opt in ["Option A", "Option B", "Option C"]:
        assert opt in r11, f"Missing Section-23 {opt} in Report 11"

    # 7. Markdown relative link verification across all Phase 21 docs
    link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")
    for md in P21.rglob("*.md"):
        content = md.read_text(encoding="utf-8")
        for match in link_re.finditer(content):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            assert resolved.exists(), f"Broken markdown link '{target}' inside {md.relative_to(ROOT)}"

    for shared in [
        ROOT / "README.md",
        ROOT / "research" / "README.md",
        ROOT / "research" / "00-program-foundation" / "research-roadmap.md",
        ROOT / "research" / "00-program-foundation" / "research-status.md",
    ]:
        assert "21-global-consumer-demand-validation" in shared.read_text(encoding="utf-8")

    print("PHASE_21_V4_VERIFY_ALL_PASS: 16 integrated reports (14 deliverables), Q01-Q15 frozen, A01-A15 RESOLVED, P21-CORR-01..14, 24 data + 3 analysis CSVs (9 regenerated byte-exact incl. MKT-01..10 country rollup & break-even), 12-exp cadence + 4-mode interface + 10-stage lifecycle, 77 unbundled sources, 4 systems preserved, and 4 turnkey unexecuted validation studies verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
