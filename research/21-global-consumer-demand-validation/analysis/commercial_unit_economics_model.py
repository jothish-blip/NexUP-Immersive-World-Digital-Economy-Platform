#!/usr/bin/env python3
"""
NexUP Phase 21 — Commercial Assumptions, Revenue Waterfall & Stakeholder Unit Economics Model.

Ties directly into `market_sizing_and_demand_model.compute_geo_ppp_and_segments()` so every
Year-5 recognized platform revenue and GMV figure matches `data/market_sizing_tam_sam_som.csv`
to full numerical precision across all 6 commercial pathways:
  - COM-01: Social Consumers (70% of SEG-01)
  - COM-02: Private Virtual Spaces (30% of SEG-01)
  - COM-03: Commercial Merchants (100% of SEG-02; Merchant-Direct 92% GMV retained by merchant)
  - COM-04: Educational Institutions (100% of SEG-03; 10% curriculum author share vs 90% SaaS)
  - COM-05: Event Organizers (100% of SEG-04; ~84.6% gross event proceeds retained by host/artists)
  - COM-06: Creators & Service Providers (100% of SEG-05; 87.5% payout retained by creator/provider)

Usage:
  python3 research/21-global-consumer-demand-validation/analysis/commercial_unit_economics_model.py
  python3 research/21-global-consumer-demand-validation/analysis/commercial_unit_economics_model.py --out-dir /tmp/p21_out
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from market_sizing_and_demand_model import compute_geo_ppp_and_segments


@dataclass(frozen=True)
class CommercialCostProfile:
    lane_id: str
    commercial_category: str
    linked_sizing_segment: str
    seg_id: str
    seg_rev_share: float
    implied_gmv_mult: float
    platform_share_of_gmv: float
    payment_processing_rate_on_rev: float
    refund_dispute_rate_on_rev: float
    annual_logo_retention_rate: Dict[str, float]
    cac_to_gross_rev_ratio: Dict[str, float]
    hosting_cdn_cost_rate: Dict[str, float]
    moderation_safety_ops_rate: Dict[str, float]
    stakeholder_note: str


PROFILES: List[CommercialCostProfile] = [
    CommercialCostProfile(
        lane_id="COM-01",
        commercial_category="Social Consumers (Avatar Identity & Club Passes)",
        linked_sizing_segment="SEG-01 (70% Consumer Social share)",
        seg_id="SEG-01",
        seg_rev_share=0.70,
        implied_gmv_mult=1.0,
        platform_share_of_gmv=1.00,
        payment_processing_rate_on_rev=0.060,
        refund_dispute_rate_on_rev=0.030,
        annual_logo_retention_rate={"Conservative": 0.28, "Base": 0.42, "Optimistic": 0.56},
        cac_to_gross_rev_ratio={"Conservative": 0.85, "Base": 0.55, "Optimistic": 0.38},
        hosting_cdn_cost_rate={"Conservative": 0.22, "Base": 0.16, "Optimistic": 0.12},
        moderation_safety_ops_rate={"Conservative": 0.35, "Base": 0.22, "Optimistic": 0.18},
        stakeholder_note="Consumers expect $0 base entry; paid tiers face high churn & high Roblox-comparable T&S load.",
    ),
    CommercialCostProfile(
        lane_id="COM-02",
        commercial_category="Private Virtual Spaces (Minecraft-Realms-Style Club Hosting)",
        linked_sizing_segment="SEG-01 (30% Private Club Space share)",
        seg_id="SEG-01",
        seg_rev_share=0.30,
        implied_gmv_mult=1.0,
        platform_share_of_gmv=1.00,
        payment_processing_rate_on_rev=0.032,
        refund_dispute_rate_on_rev=0.025,
        annual_logo_retention_rate={"Conservative": 0.48, "Base": 0.62, "Optimistic": 0.74},
        cac_to_gross_rev_ratio={"Conservative": 0.55, "Base": 0.34, "Optimistic": 0.22},
        hosting_cdn_cost_rate={"Conservative": 0.18, "Base": 0.12, "Optimistic": 0.09},
        moderation_safety_ops_rate={"Conservative": 0.10, "Base": 0.06, "Optimistic": 0.05},
        stakeholder_note="1 paying organizer hosts 6-12 friends; hibernated private rooms slash hosting & public moderation drag.",
    ),
    CommercialCostProfile(
        lane_id="COM-03",
        commercial_category="Commercial Merchants (3D Showrooms & Physical Fulfillment Links)",
        linked_sizing_segment="SEG-02 (100%)",
        seg_id="SEG-02",
        seg_rev_share=1.00,
        implied_gmv_mult=12.5,
        platform_share_of_gmv=0.08,  # 1 / 12.5 = 8% effective SaaS + attributed fee; 92% retained by Merchant!
        payment_processing_rate_on_rev=0.028,
        refund_dispute_rate_on_rev=0.045,
        annual_logo_retention_rate={"Conservative": 0.55, "Base": 0.72, "Optimistic": 0.84},
        cac_to_gross_rev_ratio={"Conservative": 0.48, "Base": 0.30, "Optimistic": 0.20},
        hosting_cdn_cost_rate={"Conservative": 0.08, "Base": 0.05, "Optimistic": 0.04},
        moderation_safety_ops_rate={"Conservative": 0.06, "Base": 0.04, "Optimistic": 0.03},
        stakeholder_note="92% gross merchandise funds stay directly with Merchants (PS01); platform earns SaaS + net attributed cut.",
    ),
    CommercialCostProfile(
        lane_id="COM-04",
        commercial_category="Educational Institutions (University STEM Labs & Vocational SaaS)",
        linked_sizing_segment="SEG-03 (100%)",
        seg_id="SEG-03",
        seg_rev_share=1.00,
        implied_gmv_mult=1.0,
        platform_share_of_gmv=1.00,  # Pure institutional software license (partner curriculum royalties separate R&D or ~10%)
        payment_processing_rate_on_rev=0.020,
        refund_dispute_rate_on_rev=0.015,
        annual_logo_retention_rate={"Conservative": 0.70, "Base": 0.82, "Optimistic": 0.90},
        cac_to_gross_rev_ratio={"Conservative": 0.42, "Base": 0.26, "Optimistic": 0.18},
        hosting_cdn_cost_rate={"Conservative": 0.10, "Base": 0.07, "Optimistic": 0.05},
        moderation_safety_ops_rate={"Conservative": 0.05, "Base": 0.03, "Optimistic": 0.02},
        stakeholder_note="Highest retention (82% Base) once embedded in Canvas/Moodle LTI; low moderation overhead.",
    ),
    CommercialCostProfile(
        lane_id="COM-05",
        commercial_category="Event Organizers (Ticketed Concerts, Conferences & Workshops)",
        linked_sizing_segment="SEG-04 (100%)",
        seg_id="SEG-04",
        seg_rev_share=1.00,
        implied_gmv_mult=6.5,
        platform_share_of_gmv=1.0 / 6.5,  # ~15.38% host SaaS + ticketing take; ~84.62% retained by organizers/artists
        payment_processing_rate_on_rev=0.035,
        refund_dispute_rate_on_rev=0.080,
        annual_logo_retention_rate={"Conservative": 0.38, "Base": 0.54, "Optimistic": 0.68},
        cac_to_gross_rev_ratio={"Conservative": 0.50, "Base": 0.35, "Optimistic": 0.24},
        hosting_cdn_cost_rate={"Conservative": 0.18, "Base": 0.12, "Optimistic": 0.09},
        moderation_safety_ops_rate={"Conservative": 0.14, "Base": 0.09, "Optimistic": 0.06},
        stakeholder_note="Organizers retain ~84.6% of ticket/sponsor GMV; platform carries high burst-audio & refund risk.",
    ),
    CommercialCostProfile(
        lane_id="COM-06",
        commercial_category="Creators & Service Providers (Asset Packs, Studios, Tutors & Consultants)",
        linked_sizing_segment="SEG-05 (100%)",
        seg_id="SEG-05",
        seg_rev_share=1.00,
        implied_gmv_mult=8.0,
        platform_share_of_gmv=0.125,  # 12.5% marketplace/escrow cut; 87.5% paid directly to creators/providers!
        payment_processing_rate_on_rev=0.030,
        refund_dispute_rate_on_rev=0.050,
        annual_logo_retention_rate={"Conservative": 0.44, "Base": 0.64, "Optimistic": 0.78},
        cac_to_gross_rev_ratio={"Conservative": 0.46, "Base": 0.28, "Optimistic": 0.18},
        hosting_cdn_cost_rate={"Conservative": 0.09, "Base": 0.06, "Optimistic": 0.04},
        moderation_safety_ops_rate={"Conservative": 0.12, "Base": 0.08, "Optimistic": 0.05},
        stakeholder_note="Creators retain 87.5% net proceeds (~Second Life/Fab comparator), viable ONLY once buyer demand congregates.",
    ),
]

# Post-launch annual Core OpEx floors (India-anchored lean pod ~$1.0M/yr vs expanded scale ~$2.1M-$7.8M/yr)
FIXED_OPEX_USD_M: Dict[str, float] = {
    "Conservative": 1.05,  # Bare-minimum India post-seed ops + compliance + AppSec
    "Base": 2.15,          # Lean multi-pod engineering + EU EAA/DPDP compliance + B2B sales support
    "Optimistic": 7.80,    # Multi-region enterprise/institutional commercial scale ops
}


def compute_commercial_models() -> tuple[List[Dict[str, object]], List[Dict[str, object]]]:
    seg_rows, _ = compute_geo_ppp_and_segments()
    stakeholder_rows: List[Dict[str, object]] = []
    pnl_rows: List[Dict[str, object]] = []

    for scen in ["Conservative", "Base", "Optimistic"]:
        scen_seg_map = {
            str(r["segment_id"]): r
            for r in seg_rows
            if r["scenario"] == scen and r["row_type"] == "Segment"
        }

        tot_gmv = 0.0
        tot_retained = 0.0
        tot_gross_rev = 0.0
        tot_pay_refund = 0.0
        tot_net_rev = 0.0
        tot_infra = 0.0
        tot_mod = 0.0
        tot_cac = 0.0
        tot_contrib = 0.0

        for prof in PROFILES:
            seg_som_rev = float(scen_seg_map[prof.seg_id]["som_yr5_net_platform_rev_usd_m"])
            gross_rev = seg_som_rev * prof.seg_rev_share
            gmv = gross_rev * prof.implied_gmv_mult
            retained = gmv - gross_rev  # Exact non-overlapping stakeholder funds!

            pay_fee = gross_rev * prof.payment_processing_rate_on_rev
            refund_res = gross_rev * prof.refund_dispute_rate_on_rev
            net_rev = gross_rev - pay_fee - refund_res
            infra = gross_rev * prof.hosting_cdn_cost_rate[scen]
            mod = gross_rev * prof.moderation_safety_ops_rate[scen]
            cac = gross_rev * prof.cac_to_gross_rev_ratio[scen]
            contrib = net_rev - infra - mod - cac
            contrib_pct = (contrib / gross_rev * 100.0) if gross_rev > 0 else 0.0

            tot_gmv += gmv
            tot_retained += retained
            tot_gross_rev += gross_rev
            tot_pay_refund += (pay_fee + refund_res)
            tot_net_rev += net_rev
            tot_infra += infra
            tot_mod += mod
            tot_cac += cac
            tot_contrib += contrib

            stakeholder_rows.append({
                "scenario": scen,
                "lane_id": prof.lane_id,
                "commercial_category": prof.commercial_category,
                "linked_sizing_segment": prof.linked_sizing_segment,
                "gross_gmv_usd_m": round(gmv, 4),
                "merchant_creator_retained_usd_m": round(retained, 4),
                "platform_gross_revenue_usd_m": round(gross_rev, 4),
                "payment_processing_usd_m": round(pay_fee, 4),
                "refund_dispute_reserve_usd_m": round(refund_res, 4),
                "platform_net_revenue_usd_m": round(net_rev, 4),
                "hosting_cdn_cost_usd_m": round(infra, 4),
                "moderation_safety_cost_usd_m": round(mod, 4),
                "annual_cac_spend_usd_m": round(cac, 4),
                "lane_contribution_margin_usd_m": round(contrib, 4),
                "lane_contribution_margin_pct": round(contrib_pct, 2),
                "annual_logo_retention_rate": prof.annual_logo_retention_rate[scen],
                "stakeholder_economics_note": prof.stakeholder_note,
            })

        fixed_opex = FIXED_OPEX_USD_M[scen]
        operating_income = tot_contrib - fixed_opex
        op_margin_pct = (operating_income / tot_gross_rev * 100.0) if tot_gross_rev > 0 else 0.0

        if operating_income < -0.5:
            verdict = "STRUCTURAL LOSS (Scale insufficient for Fixed R&D/Safety Floor)"
        elif operating_income < 0:
            verdict = "NEAR BREAK-EVEN DEFICIT (Needs SENS-05 B2B/Lab breakout or ultra-lean OpEx)"
        else:
            verdict = "OPERATING SURPLUS ONLY IF B2B/INST RETENTION & LIGHT INFRA HOLD"

        pnl_rows.append({
            "scenario": scen,
            "total_ecosystem_gmv_usd_m": round(tot_gmv, 4),
            "merchant_and_creator_funds_retained_usd_m": round(tot_retained, 4),
            "recognized_platform_gross_revenue_usd_m": round(tot_gross_rev, 4),
            "payment_fees_and_refund_reserves_usd_m": round(tot_pay_refund, 4),
            "net_revenue_after_payment_refunds_usd_m": round(tot_net_rev, 4),
            "variable_hosting_and_cdn_cost_usd_m": round(tot_infra, 4),
            "moderation_and_safety_ops_cost_usd_m": round(tot_mod, 4),
            "annual_customer_acquisition_cac_usd_m": round(tot_cac, 4),
            "total_contribution_margin_usd_m": round(tot_contrib, 4),
            "fixed_core_rd_compliance_opex_usd_m": round(fixed_opex, 4),
            "platform_operating_income_usd_m": round(operating_income, 4),
            "platform_operating_margin_pct": round(op_margin_pct, 2),
            "sustainability_verdict": verdict,
        })

    return stakeholder_rows, pnl_rows


def compute_breakeven(pnl_rows: List[Dict[str, object]], seg_rows: List[Dict[str, object]]) -> List[Dict[str, object]]:
    # Reconciles exact break-even revenue, GMV, and implied paying B2B/Inst org counts (Audit A08)
    out: List[Dict[str, object]] = []
    for p in pnl_rows:
        scen = str(p["scenario"])
        gross_rev = float(p["recognized_platform_gross_revenue_usd_m"])
        contrib = float(p["total_contribution_margin_usd_m"])
        fixed_opex = float(p["fixed_core_rd_compliance_opex_usd_m"])
        gmv = float(p["total_ecosystem_gmv_usd_m"])

        contrib_margin_ratio = (contrib / gross_rev) if gross_rev > 0 else 0.0
        gmv_mult = (gmv / gross_rev) if gross_rev > 0 else 1.0
        be_gross_rev = (fixed_opex / contrib_margin_ratio) if contrib_margin_ratio > 0 else 0.0
        be_gmv = be_gross_rev * gmv_mult
        rev_gap = be_gross_rev - gross_rev

        tot_row = [r for r in seg_rows if r["scenario"] == scen and r["row_type"] == "Portfolio_Total_Separated"][0]
        yr5_orgs_k = float(tot_row["som_yr5_paying_organizations_k"])
        # Blended implied orgs scaled linearly by Break-Even/Yr5 SOM ratio (hypothetical scale multiple)
        scale_mult = (be_gross_rev / gross_rev) if gross_rev > 0 else 0.0
        implied_be_orgs = yr5_orgs_k * 1000.0 * scale_mult

        if scen == "Conservative":
            note = "UNVIABLE AT 4.91% CONTRIBUTION MARGIN (requires $21.39M rev from COM-01 heavy social mix); proves social-heavy low-retention fails."
        elif scen == "Base":
            note = "Requires $5.894M Platform Gross Rev (+$1.934M vs Base Yr-5 $3.960M) OR lean India-only OpEx <=$1.44M/yr (~1.66k Phase 19/20 orgs vs ~4.0k blended)."
        else:
            note = "Already past $14.422M break-even inside Optimistic Yr-5 ($29.910M), generating +$8.376M operating surplus IF retention & light infra hold."

        out.append({
            "scenario": scen,
            "projected_yr5_gross_rev_usd_m": round(gross_rev, 4),
            "fixed_annual_opex_usd_m": round(fixed_opex, 4),
            "blended_contribution_margin_ratio": round(contrib_margin_ratio, 4),
            "breakeven_platform_gross_rev_usd_m": round(be_gross_rev, 4),
            "breakeven_ecosystem_gmv_usd_m": round(be_gmv, 4),
            "revenue_gap_to_breakeven_usd_m": round(rev_gap, 4),
            "scale_multiple_vs_yr5_som": round(scale_mult, 3),
            "implied_breakeven_paying_orgs_blended": round(implied_be_orgs, 0),
            "breakeven_interpretation": note,
        })
    return out


def write_csv(path: Path, rows: List[Dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="NexUP Phase 21 Commercial P&L & Stakeholder Economics Engine.")
    default_root = Path(__file__).resolve().parent.parent
    parser.add_argument("--out-dir", type=Path, default=default_root, help="Output base directory")
    args = parser.parse_args()

    s_rows, p_rows = compute_commercial_models()
    seg_rows, _ = compute_geo_ppp_and_segments()
    be_rows = compute_breakeven(p_rows, seg_rows)
    write_csv(args.out_dir / "data" / "stakeholder_economics_breakdown.csv", s_rows)
    write_csv(args.out_dir / "data" / "commercial_pnl_scenarios.csv", p_rows)
    write_csv(args.out_dir / "data" / "commercial_breakeven_analysis.csv", be_rows)

    for b in be_rows:
        print(
            f"BE {b['scenario']}: ContribRatio={b['blended_contribution_margin_ratio']} | "
            f"BE_GrossRev=${b['breakeven_platform_gross_rev_usd_m']}M | "
            f"BE_GMV=${b['breakeven_ecosystem_gmv_usd_m']}M | "
            f"Gap=${b['revenue_gap_to_breakeven_usd_m']}M | BE_Orgs={b['implied_breakeven_paying_orgs_blended']}"
        )


if __name__ == "__main__":
    main()
