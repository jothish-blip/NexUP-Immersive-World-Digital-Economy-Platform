#!/usr/bin/env python3
"""
NexUP Phase 21 (v2) — Non-Mutating Independent Verification Suite.

Verifies:
1. All required v2 deliverables, preserved v1 baselines, and correction register exist.
2. Non-mutating temp-dir deterministic execution of BOTH:
   - market_sizing_and_demand_model.py
   - commercial_unit_economics_model.py
   confirming exact byte match across all 7 generated CSVs.
3. Independent algebraic checks:
   - 5 distinct buyer segment eligible populations (zero repeated 6,150.0M placeholder!).
   - Geo-PPP tier (GEO-HI/UMI/LMI) summations match segment totals cleanly.
   - Commercial P&L Gross Rev == Market Sizing Yr-5 SOM Rev to $0.001M.
   - GMV - Participant Retained Funds == Platform Gross Revenue; Net Rev & Operating Income match algebraically.
4. Source traceability across 54 split sources (`SRC21-01..SRC21-54`) in CSVs AND Markdown reports, zero proxy redirects.
5. Preserved Phase 00 A01-A35 (35/35 OPEN) & Phase 04 WTP-01..10 crosswalks + CSV column-width alignment.
6. Explicit ZERO PRIMARY FIELDWORK EXECUTED status & neutral methodology wording + Section 20/23 completeness.
7. Internal relative Markdown links across all Phase 21 .md files & shared repo indexes.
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
    ]
    for r in required_reports:
        assert (P21 / "reports" / r).is_file(), f"Missing report: {r}"

    required_data = [
        "gaming_platforms_demand.csv",
        "digital_lifestyle_benchmarks.csv",
        "persistent_world_and_social.csv",
        "virtual_property_economy.csv",
        "commerce_edu_events_demand.csv",
        "global_market_segmentation.csv",
        "device_accessibility_matrix.csv",
        "consumer_dissatisfaction_barriers.csv",
        "consumer_wtp_and_monetization.csv",
        "market_sizing_tam_sam_som.csv",
        "market_sizing_geo_ppp_breakdown.csv",
        "market_sizing_v1_preserved.csv",
        "commercial_pnl_scenarios.csv",
        "stakeholder_economics_breakdown.csv",
        "phase21_assumptions_register.csv",
        "phase21_correction_register.csv",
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

    # 2. Non-mutating deterministic reproduction check for BOTH Python models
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
            "data/commercial_pnl_scenarios.csv",
            "data/stakeholder_economics_breakdown.csv",
            "analysis/adoption_migration_funnel.csv",
            "analysis/market_sizing_sensitivity.csv",
            "analysis/market_sizing_v1_vs_v2_comparison.csv",
        ]:
            committed = (P21 / rel).read_bytes()
            regenerated = (tmp_dir / rel).read_bytes()
            assert committed == regenerated, f"Drift detected between committed and regenerated {rel}"

    # 3. Independent mathematical & schema checks on reconstructed v2 market sizing & commercial P&L
    tam_rows = read_csv_rows(P21 / "data" / "market_sizing_tam_sam_som.csv")
    geo_rows = read_csv_rows(P21 / "data" / "market_sizing_geo_ppp_breakdown.csv")
    pnl_rows = read_csv_rows(P21 / "data" / "commercial_pnl_scenarios.csv")
    stk_rows = read_csv_rows(P21 / "data" / "stakeholder_economics_breakdown.csv")
    assert len(tam_rows) == 18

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

    # 4. CSV column width alignment + 54 unbundled sources integrity + ZERO proxy links
    for csv_path in P21.rglob("*.csv"):
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            raw_rows = list(csv.reader(f))
        assert len(raw_rows) >= 2, f"Empty CSV: {csv_path.name}"
        hdr_len = len(raw_rows[0])
        for row_num, raw_row in enumerate(raw_rows[1:], start=2):
            assert len(raw_row) == hdr_len, f"CSV column alignment mismatch in {csv_path.name} line {row_num}: expected {hdr_len}, got {len(raw_row)}"

    sources = read_csv_rows(P21 / "sources" / "sources.csv")
    valid_src_ids = {r["source_id"] for r in sources}
    assert len(sources) == 55, f"Expected 55 unbundled sources, got {len(sources)}"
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

    # 5. Crosswalks & Coverage invariants
    assert len(read_csv_rows(P21 / "data" / "phase21_correction_register.csv")) == 10
    p00_assump = read_csv_rows(ROOT / "research" / "00-program-foundation" / "research-assumptions-register.csv")
    assert len(p00_assump) == 35 and all(r["Status"] == "OPEN" for r in p00_assump), "Frozen P00 assumptions mutated!"
    p00_ids = {r["ID"] for r in p00_assump}
    for row in read_csv_rows(P21 / "data" / "phase21_assumptions_register.csv"):
        for aid in row["linked_foundation_assumptions"].split(";"):
            assert aid.strip() in p00_ids, f"Invalid foundation assumption link {aid}"

    p04_wtp = {r["wtp_id"] for r in read_csv_rows(ROOT / "research" / "04-consumer-business-demand" / "28-datasets" / "willingness-to-pay-register.csv")}
    for row in read_csv_rows(P21 / "data" / "consumer_wtp_and_monetization.csv"):
        for wid in row["phase04_wtp_links"].split(";"):
            assert wid.strip() in p04_wtp, f"Invalid Phase 04 WTP link {wid}"

    # 6. Primary fieldwork status, Section 20/23 completeness & neutral instruments check
    for m in required_meth:
        mtxt = (P21 / "methodology" / m).read_text(encoding="utf-8")
        assert "ZERO PRIMARY FIELDWORK EXECUTED" in mtxt, f"Missing exact status banner in {m}"
        assert "Hate it" not in mtxt, f"Biased survey wording detected in {m}"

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

    print("PHASE_21_V2_VERIFY_ALL_PASS: 12 reports, 16 data CSVs (incl. preserved v1 & correction register), 55 unbundled sources, Geo-PPP 5-segment sizing, 6-lane commercial P&L, and 5 hardened unexecuted instruments verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
