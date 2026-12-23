#!/usr/bin/env python3
"""
NexUP Phase 21 — Reproducible Global Consumer Market Sizing & Demand Funnel Model.

Computes strictly deduplicated bottom-up TAM, SAM, and Year-5 SOM across 5 non-overlapping
net-platform-revenue demand tranches (never summing overlapping headcounts or gross physical GMV),
along with a consumer adoption/migration funnel and sensitivity matrix.

Usage:
  python3 research/21-global-consumer-demand-validation/analysis/market_sizing_and_demand_model.py
  python3 research/21-global-consumer-demand-validation/analysis/market_sizing_and_demand_model.py --out-dir /tmp/p21_out
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List


@dataclass(frozen=True)
class PopulationBaseParams:
    scenario: str
    internet_users_m: float
    device_connectivity_pass_rate: float
    consumer_utility_fit_rate: float
    som_yr5_active_share_of_sam: float
    blended_yr5_payer_conversion_of_active: float


POP_SCENARIOS: Dict[str, PopulationBaseParams] = {
    "Conservative": PopulationBaseParams(
        scenario="Conservative",
        internet_users_m=6150.0,
        device_connectivity_pass_rate=0.38,  # Excludes GSMA usage/budget-RAM & weak broadband shortfall
        consumer_utility_fit_rate=0.10,       # High 2D preference + social-graph inertia filter
        som_yr5_active_share_of_sam=0.0025,   # 0.25% of SAM active without guaranteed viral migration
        blended_yr5_payer_conversion_of_active=0.035,
    ),
    "Base": PopulationBaseParams(
        scenario="Base",
        internet_users_m=6150.0,
        device_connectivity_pass_rate=0.50,
        consumer_utility_fit_rate=0.16,
        som_yr5_active_share_of_sam=0.0075,   # 0.75% of SAM active across mixed segments
        blended_yr5_payer_conversion_of_active=0.055,
    ),
    "Optimistic": PopulationBaseParams(
        scenario="Optimistic",
        internet_users_m=6150.0,
        device_connectivity_pass_rate=0.62,
        consumer_utility_fit_rate=0.24,
        som_yr5_active_share_of_sam=0.0200,   # 2.00% of SAM active assuming break-out social/B2B loops
        blended_yr5_payer_conversion_of_active=0.080,
    ),
}


@dataclass(frozen=True)
class SegmentTrancheParams:
    segment_id: str
    segment_name: str
    billing_unit: str
    tam_eligible_units_m: Dict[str, float]
    tam_payer_rate: Dict[str, float]
    annual_net_platform_rev_per_payer_usd: Dict[str, float]
    sam_filter_rate: Dict[str, float]
    som_yr5_capture_of_sam: Dict[str, float]
    comparator_anchor: str
    evidence_grade: str


SEGMENTS: List[SegmentTrancheParams] = [
    SegmentTrancheParams(
        segment_id="SEG-01",
        segment_name="Consumer Social Hangouts, Avatar Identity & Club Passes",
        billing_unit="Unique Social/Sandbox Consumer",
        tam_eligible_units_m={"Conservative": 1200.0, "Base": 1500.0, "Optimistic": 1850.0},
        tam_payer_rate={"Conservative": 0.025, "Base": 0.038, "Optimistic": 0.055},
        annual_net_platform_rev_per_payer_usd={"Conservative": 14.0, "Base": 22.0, "Optimistic": 32.0},
        sam_filter_rate={"Conservative": 0.22, "Base": 0.30, "Optimistic": 0.38},
        som_yr5_capture_of_sam={"Conservative": 0.0025, "Base": 0.0075, "Optimistic": 0.0200},
        comparator_anchor="Discord Nitro (~3.6% payer @ ~$38/yr), Roblox/VRChat social cohort",
        evidence_grade="D4-D5 comparator; D0 NexUP",
    ),
    SegmentTrancheParams(
        segment_id="SEG-02",
        segment_name="Consumer Virtual Concerts, Shows & Ticketed Culture Venues",
        billing_unit="Digital Event Attendee (ex-Free Promo)",
        tam_eligible_units_m={"Conservative": 750.0, "Base": 950.0, "Optimistic": 1200.0},
        tam_payer_rate={"Conservative": 0.010, "Base": 0.018, "Optimistic": 0.030},
        annual_net_platform_rev_per_payer_usd={"Conservative": 8.0, "Base": 12.0, "Optimistic": 18.0},
        sam_filter_rate={"Conservative": 0.18, "Base": 0.25, "Optimistic": 0.35},
        som_yr5_capture_of_sam={"Conservative": 0.0025, "Base": 0.0075, "Optimistic": 0.0180},
        comparator_anchor="Paid online concerts/ticketing net fee (excl. $0 free Fortnite promos)",
        evidence_grade="D4-D5 comparator; D0 NexUP",
    ),
    SegmentTrancheParams(
        segment_id="SEG-03",
        segment_name="Assisted High-Consideration 3D Commerce (Net Merchant SaaS & Attributed Fee Only)",
        billing_unit="Paying High-Consideration Merchant Store",
        tam_eligible_units_m={"Conservative": 3.0, "Base": 4.5, "Optimistic": 6.5},
        tam_payer_rate={"Conservative": 0.06, "Base": 0.10, "Optimistic": 0.16},
        annual_net_platform_rev_per_payer_usd={"Conservative": 600.0, "Base": 900.0, "Optimistic": 1400.0},
        sam_filter_rate={"Conservative": 0.25, "Base": 0.35, "Optimistic": 0.45},
        som_yr5_capture_of_sam={"Conservative": 0.0080, "Base": 0.0200, "Optimistic": 0.0450},
        comparator_anchor="Shopify/IKEA dimensional 3D commerce & Matterport showrooms (net rev, NOT GMV)",
        evidence_grade="D4-D5 selective; D0 NexWorld mall",
    ),
    SegmentTrancheParams(
        segment_id="SEG-04",
        segment_name="Interactive STEM Labs, Vocational Training & Campus Seats (Net SaaS)",
        billing_unit="Institutional / University STEM Student Seat",
        tam_eligible_units_m={"Conservative": 45.0, "Base": 75.0, "Optimistic": 110.0},
        tam_payer_rate={"Conservative": 0.04, "Base": 0.07, "Optimistic": 0.12},
        annual_net_platform_rev_per_payer_usd={"Conservative": 12.0, "Base": 18.0, "Optimistic": 28.0},
        sam_filter_rate={"Conservative": 0.22, "Base": 0.32, "Optimistic": 0.42},
        som_yr5_capture_of_sam={"Conservative": 0.0100, "Base": 0.0250, "Optimistic": 0.0500},
        comparator_anchor="Labster / vocational hazardous-training LTI budgets (ex-free PhET)",
        evidence_grade="D4-D5 institutional; D0 consumer self-pay",
    ),
    SegmentTrancheParams(
        segment_id="SEG-05",
        segment_name="Creator Studios, Club Hosting & Commercial Space SaaS (Non-Speculative)",
        billing_unit="Paying Creator Studio / Commercial Host",
        tam_eligible_units_m={"Conservative": 1.5, "Base": 3.0, "Optimistic": 5.0},
        tam_payer_rate={"Conservative": 0.08, "Base": 0.14, "Optimistic": 0.22},
        annual_net_platform_rev_per_payer_usd={"Conservative": 120.0, "Base": 180.0, "Optimistic": 260.0},
        sam_filter_rate={"Conservative": 0.25, "Base": 0.35, "Optimistic": 0.48},
        som_yr5_capture_of_sam={"Conservative": 0.0050, "Base": 0.0150, "Optimistic": 0.0350},
        comparator_anchor="Second Life commercial estates (~10% fee) / hosted club spaces (ex-NFT speculation)",
        evidence_grade="D5 Second Life niche; D0 mainstream",
    ),
]


def compute_tam_sam_som() -> List[Dict[str, object]]:
    rows: List[Dict[str, object]] = []
    for scen_name, pop in POP_SCENARIOS.items():
        device_users_m = pop.internet_users_m * pop.device_connectivity_pass_rate
        sam_users_m = device_users_m * pop.consumer_utility_fit_rate
        som_active_m = sam_users_m * pop.som_yr5_active_share_of_sam
        som_paying_m = som_active_m * pop.blended_yr5_payer_conversion_of_active

        tam_total = 0.0
        sam_total = 0.0
        som_total = 0.0

        for seg in SEGMENTS:
            tam_payers_m = seg.tam_eligible_units_m[scen_name] * seg.tam_payer_rate[scen_name]
            arppu = seg.annual_net_platform_rev_per_payer_usd[scen_name]
            tam_rev_m = tam_payers_m * arppu
            sam_payers_m = tam_payers_m * seg.sam_filter_rate[scen_name]
            sam_rev_m = tam_rev_m * seg.sam_filter_rate[scen_name]
            som_payers_m = sam_payers_m * seg.som_yr5_capture_of_sam[scen_name]
            som_rev_m = sam_rev_m * seg.som_yr5_capture_of_sam[scen_name]

            tam_total += tam_rev_m
            sam_total += sam_rev_m
            som_total += som_rev_m

            rows.append({
                "scenario": scen_name,
                "row_type": "Segment",
                "segment_id": seg.segment_id,
                "segment_name": seg.segment_name,
                "billing_unit": seg.billing_unit,
                "deduplicated_tam_users_m": round(pop.internet_users_m, 3),
                "deduplicated_sam_users_m": round(sam_users_m, 3),
                "deduplicated_som_yr5_active_users_m": round(som_active_m, 4),
                "deduplicated_som_yr5_paying_users_m": round(som_paying_m, 4),
                "tam_paying_units_m": round(tam_payers_m, 4),
                "sam_paying_units_m": round(sam_payers_m, 4),
                "som_yr5_paying_units_m": round(som_payers_m, 5),
                "annual_net_rev_per_paying_unit_usd": round(arppu, 2),
                "tam_net_platform_rev_usd_m": round(tam_rev_m, 3),
                "sam_net_platform_rev_usd_m": round(sam_rev_m, 3),
                "som_yr5_net_platform_rev_usd_m": round(som_rev_m, 3),
                "comparator_anchor": seg.comparator_anchor,
                "evidence_grade": seg.evidence_grade,
            })

        rows.append({
            "scenario": scen_name,
            "row_type": "Total_Deduplicated",
            "segment_id": "ALL-DEDUP",
            "segment_name": "Total Cleanly Partitioned Net Platform Revenue (Ex-GMV, Zero Headcount Double-Count)",
            "billing_unit": "Multi-Tranche Portfolio",
            "deduplicated_tam_users_m": round(pop.internet_users_m, 3),
            "deduplicated_sam_users_m": round(sam_users_m, 3),
            "deduplicated_som_yr5_active_users_m": round(som_active_m, 4),
            "deduplicated_som_yr5_paying_users_m": round(som_paying_m, 4),
            "tam_paying_units_m": 0.0,  # Not summed across consumers + org seats
            "sam_paying_units_m": 0.0,
            "som_yr5_paying_units_m": 0.0,
            "annual_net_rev_per_paying_unit_usd": 0.0,
            "tam_net_platform_rev_usd_m": round(tam_total, 3),
            "sam_net_platform_rev_usd_m": round(sam_total, 3),
            "som_yr5_net_platform_rev_usd_m": round(som_total, 3),
            "comparator_anchor": "Reconciles vs Phase 06/16/19/20 (~1,660 orgs break-even benchmark sits inside Base)",
            "evidence_grade": "Hypothetical Reproducible Model (D4-D5 Inputs / D0 NexUP)",
        })
    return rows


def compute_migration_funnel() -> List[Dict[str, object]]:
    # Models 100-user cohorts per channel to expose realistic cold-start & 2D friction drop-offs
    stages = [
        ("STG-01", "Exposed Target Audience Reaches Web/App Link", 1.00, 1.00, 1.00, 1.00, "100% baseline impression/invite click before load."),
        ("STG-02", "Passes Device/Browser/Speed Threshold (>=4GB RAM + >=15Mbps)", 0.72, 0.48, 0.58, 0.78, "Mobile non-gamers & budget Android suffer WebGL/data/thermal drop-offs."),
        ("STG-03", "Proceeds Past Onboarding Without Account/Avatar Friction Drop", 0.46, 0.16, 0.44, 0.52, "Forced avatar/signup prior to value causes massive mainstream abandonment."),
        ("STG-04", "Completes Meaningful First Activity (Tour/Preview/Room/Lab)", 0.28, 0.08, 0.31, 0.41, "B2B high-consideration link & LMS-embedded labs outperform general social roaming."),
        ("STG-05", "Day-30 Voluntary Organic Return Rate (Without Employer/School Mandate)", 0.055, 0.012, 0.035, 0.045, "Incumbent friend graph on WhatsApp/Discord & 2D Amazon speed curb repeat consumer returns."),
        ("STG-06", "12-Month Net Payer / SaaS Conversion of Initial Exposed Cohort", 0.008, 0.001, 0.014, 0.022, "Only B2B/Edu cohorts retain consistent multi-month revenue; solo consumer social pays weakly."),
    ]
    rows: List[Dict[str, object]] = []
    for sid, label, gam, nongam, merch, edu, driver in stages:
        rows.append({
            "stage_id": sid,
            "funnel_stage": label,
            "active_gamer_survival_rate": gam,
            "mainstream_non_gamer_survival_rate": nongam,
            "high_consideration_shopper_survival_rate": merch,
            "enrolled_stem_student_survival_rate": edu,
            "primary_attrition_driver": driver,
        })
    return rows


def compute_sensitivity() -> List[Dict[str, object]]:
    base_seg_rows = [r for r in compute_tam_sam_som() if r["scenario"] == "Base" and r["row_type"] == "Segment"]
    base_total = [r for r in compute_tam_sam_som() if r["scenario"] == "Base" and r["row_type"] == "Total_Deduplicated"][0]
    base_sam = float(base_total["sam_net_platform_rev_usd_m"])
    base_som = float(base_total["som_yr5_net_platform_rev_usd_m"])

    # Segment-level algebraic sensitivity shocks recomputed directly from Base segment SAM/SOM
    cases = [
        ("SENS-01", "Baseline (Base Scenario)", "No parameter shock",
         {s: (1.0, 1.0, 1.0) for s in ["SEG-01", "SEG-02", "SEG-03", "SEG-04", "SEG-05"]}),
        ("SENS-02", "Budget Android & Mobile Data Drop-Off (-35% consumer SAM)", "Heavy mobile/WebGL friction trims SEG-01/02/03 SAM",
         {"SEG-01": (0.65, 1.00, 1.00), "SEG-02": (0.65, 1.00, 1.00), "SEG-03": (0.70, 1.00, 1.00), "SEG-04": (0.90, 1.00, 1.00), "SEG-05": (0.85, 1.00, 1.00)}),
        ("SENS-03", "Zero Friend-Graph Migration (-60% Social SOM Capture)", "Friends remain on Discord/WhatsApp/Roblox; consumer social stalls",
         {"SEG-01": (1.00, 0.40, 1.00), "SEG-02": (1.00, 0.50, 1.00), "SEG-03": (1.00, 1.00, 1.00), "SEG-04": (1.00, 1.00, 1.00), "SEG-05": (1.00, 0.65, 1.00)}),
        ("SENS-04", "Mandatory 3D Avatar Friction in Commerce (-55% SEG-03 Capture)", "Mainstream shoppers reject login/avatar gating on retail preview links",
         {"SEG-01": (1.00, 1.00, 1.00), "SEG-02": (1.00, 1.00, 1.00), "SEG-03": (0.65, 0.45, 1.00), "SEG-04": (1.00, 1.00, 1.00), "SEG-05": (1.00, 0.85, 1.00)}),
        ("SENS-05", "Strong B2B & Institutional Lab Breakout (+85% SEG-03/04 Capture)", "Verified 3D return drop & university LTI expansion without social bloat",
         {"SEG-01": (1.00, 1.00, 1.00), "SEG-02": (1.00, 1.00, 1.00), "SEG-03": (1.15, 1.85, 1.05), "SEG-04": (1.15, 1.85, 1.05), "SEG-05": (1.05, 1.25, 1.00)}),
        ("SENS-06", "Emerging-Market PPP Pricing Compression (-40% Consumer ARPPU)", "Heavy India/SEA/LATAM mix compresses SEG-01/02/05 pricing tiers",
         {"SEG-01": (1.10, 1.05, 0.60), "SEG-02": (1.10, 1.05, 0.60), "SEG-03": (1.00, 1.00, 0.85), "SEG-04": (1.00, 1.00, 0.85), "SEG-05": (1.05, 1.00, 0.65)}),
    ]
    rows: List[Dict[str, object]] = []
    for cid, name, shock, mults in cases:
        adj_sam = 0.0
        adj_som = 0.0
        for srow in base_seg_rows:
            sid = str(srow["segment_id"])
            sam_m, cap_m, arppu_m = mults[sid]
            seg_sam_adj = float(srow["sam_net_platform_rev_usd_m"]) * sam_m * arppu_m
            seg_som_adj = float(srow["som_yr5_net_platform_rev_usd_m"]) * sam_m * cap_m * arppu_m
            adj_sam += seg_sam_adj
            adj_som += seg_som_adj
        rows.append({
            "sensitivity_id": cid,
            "case_name": name,
            "driver_mechanism": shock,
            "base_sam_net_rev_usd_m": round(base_sam, 3),
            "adjusted_sam_net_rev_usd_m": round(adj_sam, 3),
            "base_som_yr5_net_rev_usd_m": round(base_som, 3),
            "adjusted_som_yr5_net_rev_usd_m": round(adj_som, 3),
            "delta_vs_base_som_pct": round(((adj_som - base_som) / base_som) * 100.0, 2),
        })
    return rows


def write_csv(path: Path, rows: List[Dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="NexUP Phase 21 reproducible market sizing & demand model.")
    default_root = Path(__file__).resolve().parent.parent
    parser.add_argument("--out-dir", type=Path, default=default_root, help="Output base directory (contains data/ and analysis/)")
    args = parser.parse_args()

    out = args.out_dir
    tam_rows = compute_tam_sam_som()
    funnel_rows = compute_migration_funnel()
    sens_rows = compute_sensitivity()

    write_csv(out / "data" / "market_sizing_tam_sam_som.csv", tam_rows)
    write_csv(out / "analysis" / "adoption_migration_funnel.csv", funnel_rows)
    write_csv(out / "analysis" / "market_sizing_sensitivity.csv", sens_rows)

    totals = [r for r in tam_rows if r["segment_id"] == "ALL-DEDUP"]
    for t in totals:
        print(
            f"{t['scenario']}: SAM_Users={t['deduplicated_sam_users_m']}M | "
            f"SOM_Active={t['deduplicated_som_yr5_active_users_m']}M | "
            f"TAM_Rev=${t['tam_net_platform_rev_usd_m']}M | "
            f"SAM_Rev=${t['sam_net_platform_rev_usd_m']}M | "
            f"SOM_Yr5_Rev=${t['som_yr5_net_platform_rev_usd_m']}M"
        )


if __name__ == "__main__":
    main()
