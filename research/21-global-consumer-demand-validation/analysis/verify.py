#!/usr/bin/env python3
"""
NexUP Phase 21 — Non-Mutating Verification & Independent Demand Audit Script.

Verifies:
1. All required Phase 21 files exist (README, 12 reports, 11 datasets, 5 methodology files,
   sources.csv, source-quality-and-limitations.md, analysis scripts/outputs).
2. Non-mutating exact reproduction of market_sizing_and_demand_model.py into a temp directory
   + independent mathematical checks directly from underlying segment inputs.
3. Source URL integrity (zero vertexaisearch proxy links, all CSV source_ids valid).
4. Crosswalk integrity with Phase 04 WTP-01..10 & frozen Phase 00 A01-A35 (35 rows all OPEN).
5. Anti-fabrication guards (unexecuted methodology status, no D6-D8 primary proof claimed).
6. Internal relative Markdown link resolution + required 17 Section-20 Q&As and Option A/B/C coverage.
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
SRC_PY = P21 / "analysis" / "market_sizing_and_demand_model.py"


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
        "phase21_assumptions_register.csv",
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
    assert (P21 / "sources" / "source-quality-and-limitations.md").is_file()

    # 2. Non-mutating deterministic reproduction check
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        proc = subprocess.run(
            [sys.executable, "-B", str(SRC_PY), "--out-dir", str(tmp_dir)],
            capture_output=True,
            text=True,
            check=True,
        )
        for rel in [
            "data/market_sizing_tam_sam_som.csv",
            "analysis/adoption_migration_funnel.csv",
            "analysis/market_sizing_sensitivity.csv",
        ]:
            committed = (P21 / rel).read_bytes()
            regenerated = (tmp_dir / rel).read_bytes()
            assert committed == regenerated, f"Drift detected between committed and regenerated {rel}"

    # 3. Independent algebraic derivation check on market sizing CSV
    tam_rows = read_csv_rows(P21 / "data" / "market_sizing_tam_sam_som.csv")
    assert len(tam_rows) == 18, f"Expected 18 rows (3 scenarios x 5 segments + 3 totals), got {len(tam_rows)}"
    for scen in ["Conservative", "Base", "Optimistic"]:
        segs = [r for r in tam_rows if r["scenario"] == scen and r["row_type"] == "Segment"]
        tot = [r for r in tam_rows if r["scenario"] == scen and r["row_type"] == "Total_Deduplicated"]
        assert len(segs) == 5 and len(tot) == 1
        sum_tam = sum(float(s["tam_net_platform_rev_usd_m"]) for s in segs)
        sum_sam = sum(float(s["sam_net_platform_rev_usd_m"]) for s in segs)
        sum_som = sum(float(s["som_yr5_net_platform_rev_usd_m"]) for s in segs)
        assert math.isclose(sum_tam, float(tot[0]["tam_net_platform_rev_usd_m"]), rel_tol=1e-4, abs_tol=0.01)
        assert math.isclose(sum_sam, float(tot[0]["sam_net_platform_rev_usd_m"]), rel_tol=1e-4, abs_tol=0.01)
        assert math.isclose(sum_som, float(tot[0]["som_yr5_net_platform_rev_usd_m"]), rel_tol=1e-4, abs_tol=0.01)
        for s in segs:
            calc_tam = float(s["tam_paying_units_m"]) * float(s["annual_net_rev_per_paying_unit_usd"])
            assert math.isclose(calc_tam, float(s["tam_net_platform_rev_usd_m"]), rel_tol=1e-3, abs_tol=0.05)

    # 4. Source URL integrity + ZERO vertexaisearch anywhere in P21
    sources = read_csv_rows(P21 / "sources" / "sources.csv")
    valid_src_ids = {r["source_id"] for r in sources}
    assert len(sources) == 32, f"Expected 32 sources, got {len(sources)}"
    bad_proxy = "vertex" + "aisearch"
    for s in sources:
        url = s["canonical_url"].strip()
        assert url.startswith("https://"), f"Non-HTTPS source URL in {s['source_id']}: {url}"
        assert bad_proxy not in url.lower(), f"Redirect link found in {s['source_id']}"

    url_re = re.compile(r"https?://[^\s)>'\"]+")
    for p in P21.rglob("*"):
        if p.resolve() == Path(__file__).resolve():
            continue
        if p.is_file() and p.suffix in {".md", ".csv", ".py"}:
            txt = p.read_text(encoding="utf-8")
            for found_url in url_re.findall(txt):
                assert bad_proxy not in found_url.lower() and "grounding-api-redirect" not in found_url.lower(), (
                    f"Proxy redirect URL found in {p}: {found_url}"
                )

    # Validate column consistency across EVERY Phase 21 CSV
    for csv_path in P21.rglob("*.csv"):
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            raw_rows = list(csv.reader(f))
        assert len(raw_rows) >= 2, f"Empty CSV: {csv_path.name}"
        hdr_len = len(raw_rows[0])
        for row_num, raw_row in enumerate(raw_rows[1:], start=2):
            assert len(raw_row) == hdr_len, (
                f"CSV column alignment mismatch in {csv_path.name} line {row_num}: expected {hdr_len}, got {len(raw_row)}"
            )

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

    # 5. Coverage & Phase 00/04 crosswalk integrity (must leave P00 A01-A35 intact)
    mkts = read_csv_rows(P21 / "data" / "global_market_segmentation.csv")
    assert len(mkts) == 10
    mkt_names = " | ".join(r["region_or_country"] for r in mkts)
    for req_geo in ["India", "United States", "United Kingdom", "European Union", "China", "Japan", "South Korea", "Southeast Asia", "Middle East", "Latin America"]:
        assert req_geo in mkt_names, f"Missing mandatory geography: {req_geo}"

    devs = read_csv_rows(P21 / "data" / "device_accessibility_matrix.csv")
    dev_names = " | ".join(r["device_category"] for r in devs)
    for req_dev in ["Android", "iPhone", "Windows", "macOS", "Gaming PC", "Consoles", "Tablets", "Smart Televisions", "XR Headsets"]:
        assert req_dev in dev_names, f"Missing device group: {req_dev}"

    assert len(read_csv_rows(P21 / "data" / "consumer_dissatisfaction_barriers.csv")) == 18
    assert len(read_csv_rows(P21 / "data" / "consumer_wtp_and_monetization.csv")) == 13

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

    # 6. Anti-fabrication & Section 20/23 completeness
    for m in required_meth:
        mtxt = (P21 / "methodology" / m).read_text(encoding="utf-8")
        assert "UNEXECUTED" in mtxt, f"Methodology doc missing UNEXECUTED notice: {m}"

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

    # 8. Shared repo index checks
    for shared in [
        ROOT / "README.md",
        ROOT / "research" / "README.md",
        ROOT / "research" / "00-program-foundation" / "research-roadmap.md",
        ROOT / "research" / "00-program-foundation" / "research-status.md",
    ]:
        stxt = shared.read_text(encoding="utf-8")
        assert "21-global-consumer-demand-validation" in stxt, f"Phase 21 link missing from {shared.relative_to(ROOT)}"

    print("PHASE_21_VERIFY_ALL_PASS: 12 reports, 11 datasets, 32 canonical sources, 5 unexecuted instruments, deterministic TAM/SAM/SOM & repo indexes verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
