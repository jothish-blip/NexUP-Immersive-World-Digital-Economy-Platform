#!/usr/bin/env python3
"""
NexUP Phase 21 (v2 Corrected) — Independent Five-Segment Geo-PPP Market Sizing & Funnel Model.

Corrections applied vs v1 (market_sizing_v1_preserved.csv):
1. Replaces repeated 6,150.0M internet-user TAM column with FIVE independently justified,
   non-overlapping eligible buyer universes:
     - SEG-01: Individual Consumers (Adult 18+ Multi-App Digital Consumers, ~2.4B-3.1B)
     - SEG-02: Commercial Merchants (Dimensional / High-Consideration Stores, ~3.2M-5.5M orgs)
     - SEG-03: Educational & Training Institutions (STEM/Vocational Institutions + Student Seats)
     - SEG-04: Event Organizers (Concert, Conference, Cultural & Paid Workshop Hosts)
     - SEG-05: Creator Businesses & Service Providers (Monetizing 3D/Tutor/Studio Businesses)
2. Stratifies every segment across three mutually exclusive Geographic & PPP tiers
   (GEO-HI 1.00x, GEO-UMI 0.38x, GEO-LMI 0.15x) anchored to DataReportal, Lumikai,
   UNESCO, Shopify, and Goldman Sachs baselines.
3. Explicitly separates Individual Active Users, Individual Paying Users, Paying Organizations,
   and Institutional Seats, while keeping Gross GMV separate from Net Platform Revenue.
4. Outputs reproducible comparison tables against preserved v1 baseline.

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
class GeoTier:
    tier_id: str
    tier_name: str
    consumer_pop_share: float
    org_share: float
    ppp_price_index: float
    consumer_device_speed_pass: float
    org_digital_readiness_pass: float


GEO_TIERS: List[GeoTier] = [
    GeoTier(
        tier_id="GEO-HI",
        tier_name="High-Income Broadband Core (US, UK, EU-Core, JP, KR, GCC)",
        consumer_pop_share=0.22,
        org_share=0.45,
        ppp_price_index=1.00,
        consumer_device_speed_pass=0.84,
        org_digital_readiness_pass=0.78,
    ),
    GeoTier(
        tier_id="GEO-UMI",
        tier_name="Upper-Middle Digital Core (LATAM Core, ASEAN-UMI, Rest UMI)",
        consumer_pop_share=0.28,
        org_share=0.30,
        ppp_price_index=0.38,
        consumer_device_speed_pass=0.58,
        org_digital_readiness_pass=0.52,
    ),
    GeoTier(
        tier_id="GEO-LMI",
        tier_name="Lower-Middle Mobile-First Core (India, Indonesia/SEA-LMI, Developing)",
        consumer_pop_share=0.50,
        org_share=0.25,
        ppp_price_index=0.15,
        consumer_device_speed_pass=0.32,
        org_digital_readiness_pass=0.34,
    ),
]


@dataclass(frozen=True)
class SegmentDef:
    segment_id: str
    customer_type: str
    segment_name: str
    entity_unit_label: str
    is_consumer_segment: bool
    tam_eligible_entities_m: Dict[str, float]
    tam_institutional_seats_m: Dict[str, float]  # Only >0 for SEG-03
    tam_payer_or_adopt_rate: Dict[str, float]
    sam_utility_fit_rate: Dict[str, float]
    hi_nominal_annual_net_rev_per_paying_unit_usd: Dict[str, float]
    hi_avg_seats_per_paying_inst: float
    som_yr5_capture_of_sam: Dict[str, float]
    active_to_paying_ratio: Dict[str, float]  # Used for active user/org derivation
    implied_gmv_to_platform_rev_mult: float  # Gross GMV context per $1 net platform rev
    denominator_source_basis: str
    evidence_grade: str


SEGMENTS_V2: List[SegmentDef] = [
    SegmentDef(
        segment_id="SEG-01",
        customer_type="Individual Consumers",
        segment_name="Social Hangouts, Avatar Identity & Private Club Spaces",
        entity_unit_label="Adult 18+ Interactive Multi-App Consumers",
        is_consumer_segment=True,
        tam_eligible_entities_m={"Conservative": 2400.0, "Base": 2718.0, "Optimistic": 3100.0},
        tam_institutional_seats_m={"Conservative": 0.0, "Base": 0.0, "Optimistic": 0.0},
        tam_payer_or_adopt_rate={"Conservative": 0.025, "Base": 0.036, "Optimistic": 0.052},
        sam_utility_fit_rate={"Conservative": 0.14, "Base": 0.22, "Optimistic": 0.30},
        hi_nominal_annual_net_rev_per_paying_unit_usd={"Conservative": 30.0, "Base": 38.0, "Optimistic": 48.0},
        hi_avg_seats_per_paying_inst=0.0,
        som_yr5_capture_of_sam={"Conservative": 0.0025, "Base": 0.0075, "Optimistic": 0.0180},
        active_to_paying_ratio={"Conservative": 0.035, "Base": 0.050, "Optimistic": 0.075},
        implied_gmv_to_platform_rev_mult=1.0,  # Direct digital sub/cosmetic spend (net excl. store tax)
        denominator_source_basis="DataReportal 6.15B x ~68% 18+ x ~65% active community slice (excl. youth & passive viewers); Discord 3.6% Nitro anchor",
        evidence_grade="D4-D5 comparator; D0 NexUP",
    ),
    SegmentDef(
        segment_id="SEG-02",
        customer_type="Commercial Merchants",
        segment_name="Dimensional 3D Product Showrooms & Assisted Retail (SaaS + Attributed Fee)",
        entity_unit_label="High-Consideration Merchant Organizations",
        is_consumer_segment=False,
        tam_eligible_entities_m={"Conservative": 3.20, "Base": 4.20, "Optimistic": 5.50},
        tam_institutional_seats_m={"Conservative": 0.0, "Base": 0.0, "Optimistic": 0.0},
        tam_payer_or_adopt_rate={"Conservative": 0.08, "Base": 0.12, "Optimistic": 0.18},
        sam_utility_fit_rate={"Conservative": 0.24, "Base": 0.34, "Optimistic": 0.45},
        hi_nominal_annual_net_rev_per_paying_unit_usd={"Conservative": 900.0, "Base": 1200.0, "Optimistic": 1600.0},
        hi_avg_seats_per_paying_inst=0.0,
        som_yr5_capture_of_sam={"Conservative": 0.0060, "Base": 0.0160, "Optimistic": 0.0360},
        active_to_paying_ratio={"Conservative": 0.35, "Base": 0.45, "Optimistic": 0.60},
        implied_gmv_to_platform_rev_mult=12.5,  # e.g. $12.5k attributed physical sales per $1k merchant SaaS/fee
        denominator_source_basis="Shopify millions (~2.5-3.5M live) + non-Shopify dimensional stores (furniture/auto/home/apparel fit)",
        evidence_grade="D4-D5 Shopify selection bias audited; D0 NexUP",
    ),
    SegmentDef(
        segment_id="SEG-03",
        customer_type="Educational Institutions",
        segment_name="University STEM Virtual Labs & Vocational Training Campuses (SaaS)",
        entity_unit_label="Higher-Ed & Vocational Institutions (w/ Student Seats)",
        is_consumer_segment=False,
        tam_eligible_entities_m={"Conservative": 0.018, "Base": 0.022, "Optimistic": 0.028},  # 18k-28k institutions
        tam_institutional_seats_m={"Conservative": 86.0, "Base": 100.0, "Optimistic": 120.0},  # UNESCO 269M x STEM lab share
        tam_payer_or_adopt_rate={"Conservative": 0.06, "Base": 0.10, "Optimistic": 0.16},
        sam_utility_fit_rate={"Conservative": 0.26, "Base": 0.36, "Optimistic": 0.48},
        hi_nominal_annual_net_rev_per_paying_unit_usd={"Conservative": 16.0, "Base": 22.0, "Optimistic": 30.0},  # Billed per active seat!
        hi_avg_seats_per_paying_inst=4545.0,
        som_yr5_capture_of_sam={"Conservative": 0.0080, "Base": 0.0200, "Optimistic": 0.0450},
        active_to_paying_ratio={"Conservative": 0.50, "Base": 0.65, "Optimistic": 0.80},
        implied_gmv_to_platform_rev_mult=1.0,  # Direct institutional SaaS license
        denominator_source_basis="UNESCO 269M global tertiary enrollment (~32-45% STEM/health/vocational seats across ~18k-28k orgs); Labster Hedges g 0.40-0.78",
        evidence_grade="D4-D5 institutional B2B; D0 NexUP",
    ),
    SegmentDef(
        segment_id="SEG-04",
        customer_type="Event Organizers",
        segment_name="Paid Concerts, Conferences, Cultural Exhibits & Workshop Venue Hosts",
        entity_unit_label="Commercial & Creator Event Organizer Entities",
        is_consumer_segment=False,
        tam_eligible_entities_m={"Conservative": 0.80, "Base": 1.25, "Optimistic": 1.90},
        tam_institutional_seats_m={"Conservative": 0.0, "Base": 0.0, "Optimistic": 0.0},
        tam_payer_or_adopt_rate={"Conservative": 0.06, "Base": 0.10, "Optimistic": 0.15},
        sam_utility_fit_rate={"Conservative": 0.20, "Base": 0.28, "Optimistic": 0.38},
        hi_nominal_annual_net_rev_per_paying_unit_usd={"Conservative": 360.0, "Base": 520.0, "Optimistic": 750.0},
        hi_avg_seats_per_paying_inst=0.0,
        som_yr5_capture_of_sam={"Conservative": 0.0040, "Base": 0.0110, "Optimistic": 0.0250},
        active_to_paying_ratio={"Conservative": 0.30, "Base": 0.40, "Optimistic": 0.55},
        implied_gmv_to_platform_rev_mult=6.5,  # Gross ticket & sponsor revenue per $1 venue hosting/take fee
        denominator_source_basis="Global commercial conference promoters, ticketed workshop hosts & cultural venues (excl. $0 free promos)",
        evidence_grade="D4-D5 mixed precedent; D0 NexUP",
    ),
    SegmentDef(
        segment_id="SEG-05",
        customer_type="Creator Businesses & Service Providers",
        segment_name="3D Asset Studios, Hosted Private Realms, Tutors & Spatial Consultants",
        entity_unit_label="Monetizing Creator & Independent Service Businesses",
        is_consumer_segment=False,
        tam_eligible_entities_m={"Conservative": 1.50, "Base": 2.40, "Optimistic": 3.60},
        tam_institutional_seats_m={"Conservative": 0.0, "Base": 0.0, "Optimistic": 0.0},
        tam_payer_or_adopt_rate={"Conservative": 0.08, "Base": 0.13, "Optimistic": 0.20},
        sam_utility_fit_rate={"Conservative": 0.22, "Base": 0.32, "Optimistic": 0.44},
        hi_nominal_annual_net_rev_per_paying_unit_usd={"Conservative": 180.0, "Base": 260.0, "Optimistic": 380.0},
        hi_avg_seats_per_paying_inst=0.0,
        som_yr5_capture_of_sam={"Conservative": 0.0050, "Base": 0.0140, "Optimistic": 0.0320},
        active_to_paying_ratio={"Conservative": 0.25, "Base": 0.38, "Optimistic": 0.52},
        implied_gmv_to_platform_rev_mult=8.0,  # ~12.5% net take vs ~87.5% retained creator/service payout
        denominator_source_basis="Goldman Sachs ~4% monetizing pro creator tier (~2M+ ex-casual uploaders) + spatial/Upwork service pros",
        evidence_grade="D5 Second Life / Upwork comparators; D0 NexUP",
    ),
]


def compute_geo_ppp_and_segments() -> tuple[List[Dict[str, object]], List[Dict[str, object]]]:
    geo_rows: List[Dict[str, object]] = []
    seg_summary_rows: List[Dict[str, object]] = []

    for scen in ["Conservative", "Base", "Optimistic"]:
        tot_tam_rev = 0.0
        tot_sam_rev = 0.0
        tot_som_rev = 0.0
        tot_som_gmv = 0.0

        tot_som_active_ind = 0.0
        tot_som_paying_ind = 0.0
        tot_som_paying_orgs = 0.0
        tot_som_inst_seats = 0.0

        for seg in SEGMENTS_V2:
            s_tam_elig_entities = seg.tam_eligible_entities_m[scen]
            s_tam_elig_seats = seg.tam_institutional_seats_m[scen]
            s_tam_paying_units = 0.0
            s_sam_paying_units = 0.0
            s_som_paying_units = 0.0

            s_tam_rev = 0.0
            s_sam_rev = 0.0
            s_som_rev = 0.0
            s_som_gmv = 0.0

            s_sam_orgs = 0.0
            s_som_orgs = 0.0
            s_sam_ind = 0.0
            s_som_active_ind = 0.0
            s_som_paying_ind = 0.0
            s_sam_seats = 0.0
            s_som_seats = 0.0

            for g in GEO_TIERS:
                share = g.consumer_pop_share if seg.is_consumer_segment else g.org_share
                dev_pass = g.consumer_device_speed_pass if seg.is_consumer_segment else g.org_digital_readiness_pass
                ppp_price = seg.hi_nominal_annual_net_rev_per_paying_unit_usd[scen] * g.ppp_price_index

                geo_elig_entities = s_tam_elig_entities * share
                geo_elig_seats = s_tam_elig_seats * share

                # For SEG-03 (Institutions), seats drive billing, while org count tracks institutions cleanly
                if seg.segment_id == "SEG-03":
                    tam_bill_units = geo_elig_seats * seg.tam_payer_or_adopt_rate[scen]
                    sam_bill_units = tam_bill_units * dev_pass * seg.sam_utility_fit_rate[scen]
                    som_bill_units = sam_bill_units * seg.som_yr5_capture_of_sam[scen]

                    tam_orgs_paying = geo_elig_entities * seg.tam_payer_or_adopt_rate[scen]
                    sam_orgs_paying = tam_orgs_paying * dev_pass * seg.sam_utility_fit_rate[scen]
                    som_orgs_paying = sam_orgs_paying * seg.som_yr5_capture_of_sam[scen]

                    s_sam_orgs += sam_orgs_paying
                    s_som_orgs += som_orgs_paying
                    s_sam_seats += sam_bill_units
                    s_som_seats += som_bill_units
                else:
                    tam_bill_units = geo_elig_entities * seg.tam_payer_or_adopt_rate[scen]
                    sam_bill_units = tam_bill_units * dev_pass * seg.sam_utility_fit_rate[scen]
                    som_bill_units = sam_bill_units * seg.som_yr5_capture_of_sam[scen]

                    if seg.is_consumer_segment:
                        sam_active_c = geo_elig_entities * dev_pass * seg.sam_utility_fit_rate[scen]
                        som_active_c = sam_active_c * seg.som_yr5_capture_of_sam[scen]
                        s_sam_ind += sam_active_c
                        s_som_active_ind += som_active_c
                        s_som_paying_ind += som_bill_units
                    else:
                        s_sam_orgs += sam_bill_units
                        s_som_orgs += som_bill_units

                g_tam_rev = tam_bill_units * ppp_price
                g_sam_rev = sam_bill_units * ppp_price
                g_som_rev = som_bill_units * ppp_price
                g_som_gmv = g_som_rev * seg.implied_gmv_to_platform_rev_mult

                s_tam_paying_units += tam_bill_units
                s_sam_paying_units += sam_bill_units
                s_som_paying_units += som_bill_units
                s_tam_rev += g_tam_rev
                s_sam_rev += g_sam_rev
                s_som_rev += g_som_rev
                s_som_gmv += g_som_gmv

                geo_rows.append({
                    "scenario": scen,
                    "segment_id": seg.segment_id,
                    "customer_type": seg.customer_type,
                    "geo_tier_id": g.tier_id,
                    "tier_share_used": share,
                    "ppp_price_index": g.ppp_price_index,
                    "device_or_org_readiness_pass": dev_pass,
                    "ppp_adjusted_annual_rev_per_unit_usd": round(ppp_price, 2),
                    "geo_tam_eligible_entities_m": round(geo_elig_entities, 4),
                    "geo_tam_eligible_seats_m": round(geo_elig_seats, 4),
                    "geo_tam_net_rev_usd_m": round(g_tam_rev, 3),
                    "geo_sam_net_rev_usd_m": round(g_sam_rev, 3),
                    "geo_som_yr5_net_rev_usd_m": round(g_som_rev, 4),
                })

            blended_arppu = (s_tam_rev / s_tam_paying_units) if s_tam_paying_units > 0 else 0.0
            tot_tam_rev += s_tam_rev
            tot_sam_rev += s_sam_rev
            tot_som_rev += s_som_rev
            tot_som_gmv += s_som_gmv
            tot_som_active_ind += s_som_active_ind
            tot_som_paying_ind += s_som_paying_ind
            tot_som_paying_orgs += s_som_orgs
            tot_som_inst_seats += s_som_seats

            seg_summary_rows.append({
                "scenario": scen,
                "row_type": "Segment",
                "segment_id": seg.segment_id,
                "customer_type": seg.customer_type,
                "segment_name": seg.segment_name,
                "eligible_entity_unit": seg.entity_unit_label,
                "tam_eligible_entities_m": round(s_tam_elig_entities, 4),
                "tam_eligible_institutional_seats_m": round(s_tam_elig_seats, 3),
                "sam_active_individuals_m": round(s_sam_ind, 3),
                "som_yr5_active_individuals_m": round(s_som_active_ind, 4),
                "som_yr5_paying_individuals_m": round(s_som_paying_ind, 5),
                "sam_paying_organizations_k": round(s_sam_orgs * 1000.0, 2),
                "som_yr5_paying_organizations_k": round(s_som_orgs * 1000.0, 3),
                "som_yr5_institutional_seats_k": round(s_som_seats * 1000.0, 2),
                "ppp_blended_annual_rev_per_unit_usd": round(blended_arppu, 2),
                "tam_net_platform_rev_usd_m": round(s_tam_rev, 4),
                "sam_net_platform_rev_usd_m": round(s_sam_rev, 4),
                "som_yr5_net_platform_rev_usd_m": round(s_som_rev, 4),
                "som_yr5_gross_gmv_context_usd_m": round(s_som_gmv, 4),
                "denominator_source_basis": seg.denominator_source_basis,
                "evidence_grade": seg.evidence_grade,
            })

        seg_summary_rows.append({
            "scenario": scen,
            "row_type": "Portfolio_Total_Separated",
            "segment_id": "ALL-5-SEGS",
            "customer_type": "Separated Consumer + Merchant + Institution + Event + Creator Portfolio",
            "segment_name": "Deduplicated Net Platform Revenue (Separated Individual & Org Units; GMV Reported Apart)",
            "eligible_entity_unit": "Multi-Entity Non-Overlapping Portfolio",
            "tam_eligible_entities_m": 0.0,  # Never add individual consumers + commercial orgs
            "tam_eligible_institutional_seats_m": round(SEGMENTS_V2[2].tam_institutional_seats_m[scen], 3),
            "sam_active_individuals_m": round(sum(r["sam_active_individuals_m"] for r in seg_summary_rows if r["scenario"] == scen and r["row_type"] == "Segment"), 3),
            "som_yr5_active_individuals_m": round(tot_som_active_ind, 4),
            "som_yr5_paying_individuals_m": round(tot_som_paying_ind, 5),
            "sam_paying_organizations_k": round(sum(r["sam_paying_organizations_k"] for r in seg_summary_rows if r["scenario"] == scen and r["row_type"] == "Segment"), 2),
            "som_yr5_paying_organizations_k": round(tot_som_paying_orgs * 1000.0, 3),
            "som_yr5_institutional_seats_k": round(tot_som_inst_seats * 1000.0, 2),
            "ppp_blended_annual_rev_per_unit_usd": 0.0,
            "tam_net_platform_rev_usd_m": round(tot_tam_rev, 4),
            "sam_net_platform_rev_usd_m": round(tot_sam_rev, 4),
            "som_yr5_net_platform_rev_usd_m": round(tot_som_rev, 4),
            "som_yr5_gross_gmv_context_usd_m": round(tot_som_gmv, 4),
            "denominator_source_basis": "Independent per-segment Geo-PPP rollup; individual users & organizations NEVER added into one headcount total",
            "evidence_grade": "Hypothetical Reproducible v2 Model (D4-D5 Inputs / D0 NexUP)",
        })

    return seg_summary_rows, geo_rows


def compute_migration_funnel() -> List[Dict[str, object]]:
    # Reconciles cold link exposure conversion with SAM device pass & SOM steady-state retention
    stages = [
        ("STG-01", "Exposed Target Audience Reaches Web/App Link", 1.00, 1.00, 1.00, 1.00, "100% baseline impression/invite click; maps directly to SAM addressable exposure base."),
        ("STG-02", "Passes Device/Browser/Speed Threshold (>=4GB RAM + >=15Mbps)", 0.72, 0.48, 0.58, 0.78, "Mirrors Geo-PPP device pass weighting (84% GEO-HI / 58% GEO-UMI / 32% GEO-LMI average ~50%-58%)."),
        ("STG-03", "Proceeds Past Onboarding Without Account/Avatar Friction Drop", 0.46, 0.16, 0.44, 0.52, "Forced avatar/signup prior to value loses mainstream non-gamers; aligns to SEG SAM utility fit filter."),
        ("STG-04", "Completes Meaningful First Activity (Tour/Preview/Room/Lab)", 0.28, 0.08, 0.31, 0.41, "Direct URL B2B retail previews & LMS LTI STEM labs clear ~3x-5x better than unguided virtual walking."),
        ("STG-05", "Day-30 Voluntary Organic Return Rate (Without Employer/School Mandate)", 0.055, 0.012, 0.035, 0.045, "Drives Year-5 active stock retention (0.75% Base SOM capture of SAM individuals; 42%-82% B2B logo renewals)."),
        ("STG-06", "12-Month Net Payer / SaaS Conversion of Initial Exposed Cohort", 0.008, 0.001, 0.014, 0.022, "Yields $3.9599M Base Yr-5 Platform Rev across 2.275M Ind / 2.688k Orgs / 42.62k Inst Seats."),
    ]
    return [
        {
            "stage_id": sid,
            "funnel_stage": label,
            "active_gamer_survival_rate": gam,
            "mainstream_non_gamer_survival_rate": nongam,
            "high_consideration_shopper_survival_rate": merch,
            "enrolled_stem_student_survival_rate": edu,
            "primary_attrition_driver": driver,
        }
        for sid, label, gam, nongam, merch, edu, driver in stages
    ]


def compute_sensitivity(seg_summary_rows: List[Dict[str, object]]) -> List[Dict[str, object]]:
    base_segs = [r for r in seg_summary_rows if r["scenario"] == "Base" and r["row_type"] == "Segment"]
    base_tot = [r for r in seg_summary_rows if r["scenario"] == "Base" and r["row_type"] == "Portfolio_Total_Separated"][0]
    base_sam = float(base_tot["sam_net_platform_rev_usd_m"])
    base_som = float(base_tot["som_yr5_net_platform_rev_usd_m"])

    # Segment-level algebraic sensitivity shocks around Base v2 portfolio
    cases = [
        ("SENS-01", "Baseline (v2 Geo-PPP Base Scenario)", "Unshocked v2 Base trajectory",
         {s: (1.0, 1.0, 1.0) for s in ["SEG-01", "SEG-02", "SEG-03", "SEG-04", "SEG-05"]}),
        ("SENS-02", "Budget Android & LMI Connectivity Drop (-35% consumer/creator SAM)", "Severe 4GB RAM & <22MB mobile drop in GEO-LMI",
         {"SEG-01": (0.65, 1.00, 1.00), "SEG-02": (0.75, 1.00, 1.00), "SEG-03": (0.90, 1.00, 1.00), "SEG-04": (0.75, 1.00, 1.00), "SEG-05": (0.70, 1.00, 1.00)}),
        ("SENS-03", "Zero Friend-Graph Migration (-60% SEG-01 Capture)", "Consumers stay inside Discord/WhatsApp/Roblox clubs",
         {"SEG-01": (1.00, 0.40, 1.00), "SEG-02": (1.00, 1.00, 1.00), "SEG-03": (1.00, 1.00, 1.00), "SEG-04": (1.00, 0.65, 1.00), "SEG-05": (1.00, 0.70, 1.00)}),
        ("SENS-04", "Mandatory 3D Avatar Gate on Retail Links (-55% SEG-02 Capture)", "Shoppers bounce when retail previews require avatar login",
         {"SEG-01": (1.00, 1.00, 1.00), "SEG-02": (0.65, 0.45, 1.00), "SEG-03": (1.00, 1.00, 1.00), "SEG-04": (1.00, 1.00, 1.00), "SEG-05": (1.00, 0.90, 1.00)}),
        ("SENS-05", "Verified B2B 3D ROI & LTI University Breakout (+75% SEG-02/03)", "Strong Day-90 merchant & university lab retention expansion",
         {"SEG-01": (1.00, 1.00, 1.00), "SEG-02": (1.15, 1.75, 1.05), "SEG-03": (1.15, 1.75, 1.05), "SEG-04": (1.05, 1.25, 1.00), "SEG-05": (1.10, 1.25, 1.00)}),
        ("SENS-06", "Steeper GEO-LMI / India Mix Shift (-30% blended PPP realization)", "Greater share of India/SEA users lowers effective global ARPU",
         {"SEG-01": (1.10, 1.05, 0.65), "SEG-02": (1.05, 1.00, 0.75), "SEG-03": (1.05, 1.00, 0.75), "SEG-04": (1.05, 1.00, 0.70), "SEG-05": (1.05, 1.00, 0.70)}),
    ]
    rows: List[Dict[str, object]] = []
    for cid, name, shock, mults in cases:
        adj_sam = 0.0
        adj_som = 0.0
        for srow in base_segs:
            sid = str(srow["segment_id"])
            sam_m, cap_m, arppu_m = mults[sid]
            adj_sam += float(srow["sam_net_platform_rev_usd_m"]) * sam_m * arppu_m
            adj_som += float(srow["som_yr5_net_platform_rev_usd_m"]) * sam_m * cap_m * arppu_m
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


def compute_country_rollup(geo_rows: List[Dict[str, object]]) -> List[Dict[str, object]]:
    # Reconciles all 10 global markets (MKT-01..10) to Base/Cons/Opt Geo-PPP tier allocations
    country_allocs = [
        ("MKT-02", "United States", "GEO-HI", 0.38, "Primary high-ARPU B2B retail + university STEM hub"),
        ("MKT-03", "United Kingdom", "GEO-HI", 0.10, "High-ARPU English higher-ed & retail (Ofcom Children's Codes compliant)"),
        ("MKT-04", "European Union (Tracked Core)", "GEO-HI", 0.26, "Strong B2B/cultural tier strictly post-GDPR & EU EAA June 2025"),
        ("MKT-06", "Japan", "GEO-HI", 0.10, "Niche VTuber/creator/retail showcase (localization required)"),
        ("MKT-07", "South Korea", "GEO-HI", 0.08, "High-fiber early avatar & creator testbed"),
        ("MKT-09-GCC", "Middle East (GCC Anchor)", "GEO-HI", 0.08, "High-AOV luxury showroom & partner event market"),
        ("MKT-10", "Latin America (Brazil/Mexico Core)", "GEO-UMI", 0.45, "Mobile-first growth tier w/ Pix fintech; light <22MB asset constraint"),
        ("MKT-08-UMI", "Southeast Asia (MY/TH/VN/Rest-UMI)", "GEO-UMI", 0.30, "Video/live-commerce heavy ASEAN upper-middle segment"),
        ("MKT-05-EX", "Rest UMI & Deferred China Note", "GEO-UMI", 0.25, "China (~1.30B) tracked separately & deferred pending NPPA/JV license"),
        ("MKT-01", "India", "GEO-LMI", 0.62, "Supply/pilot core (~1.03B online / UPI); strict 0.15x PPP B2B/LTI constraint"),
        ("MKT-08-LMI", "Southeast Asia (Indonesia/PH LMI + Rest)", "GEO-LMI", 0.38, "High mobile gamer volume (~45 Mbps ID) requiring 2D/light WebGL"),
    ]
    rows: List[Dict[str, object]] = []
    for scen in ["Conservative", "Base", "Optimistic"]:
        tier_sums: Dict[str, tuple[float, float, float]] = {}
        for tid in ["GEO-HI", "GEO-UMI", "GEO-LMI"]:
            sub = [r for r in geo_rows if r["scenario"] == scen and r["geo_tier_id"] == tid]
            tier_sums[tid] = (
                sum(float(x["geo_tam_net_rev_usd_m"]) for x in sub),
                sum(float(x["geo_sam_net_rev_usd_m"]) for x in sub),
                sum(float(x["geo_som_yr5_net_rev_usd_m"]) for x in sub),
            )
        for mkt_id, name, tid, wt, note in country_allocs:
            t_tam, t_sam, t_som = tier_sums[tid]
            rows.append({
                "scenario": scen,
                "market_id": mkt_id,
                "region_or_country": name,
                "geo_tier_id": tid,
                "within_tier_weight": wt,
                "allocated_tam_net_rev_usd_m": round(t_tam * wt, 4),
                "allocated_sam_net_rev_usd_m": round(t_sam * wt, 4),
                "allocated_som_yr5_net_rev_usd_m": round(t_som * wt, 4),
                "market_entry_posture": note,
            })
    return rows


def compute_v1_vs_v2_comparison(v2_rows: List[Dict[str, object]], base_dir: Path) -> List[Dict[str, object]]:
    v1_path = base_dir / "data" / "market_sizing_v1_preserved.csv"
    if not v1_path.is_file():
        return []
    with v1_path.open("r", encoding="utf-8", newline="") as f:
        v1_rows = list(csv.DictReader(f))
    out: List[Dict[str, object]] = []
    for scen in ["Conservative", "Base", "Optimistic"]:
        v1_tot = [r for r in v1_rows if r["scenario"] == scen and r["row_type"] == "Total_Deduplicated"][0]
        v2_tot = [r for r in v2_rows if r["scenario"] == scen and r["row_type"] == "Portfolio_Total_Separated"][0]
        out.append({
            "scenario": scen,
            "v1_tam_net_rev_usd_m": round(float(v1_tot["tam_net_platform_rev_usd_m"]), 3),
            "v2_tam_net_rev_usd_m": round(float(v2_tot["tam_net_platform_rev_usd_m"]), 3),
            "v1_sam_net_rev_usd_m": round(float(v1_tot["sam_net_platform_rev_usd_m"]), 3),
            "v2_sam_net_rev_usd_m": round(float(v2_tot["sam_net_platform_rev_usd_m"]), 3),
            "v1_som_yr5_net_rev_usd_m": round(float(v1_tot["som_yr5_net_platform_rev_usd_m"]), 3),
            "v2_som_yr5_net_rev_usd_m": round(float(v2_tot["som_yr5_net_platform_rev_usd_m"]), 3),
            "v2_vs_v1_som_delta_usd_m": round(float(v2_tot["som_yr5_net_platform_rev_usd_m"]) - float(v1_tot["som_yr5_net_platform_rev_usd_m"]), 3),
            "structural_change_summary": "Replaced uniform 6.15B TAM w/ independent per-segment Geo-PPP bases & separated event organizers + inst seats.",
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
    parser = argparse.ArgumentParser(description="NexUP Phase 21 v2 Geo-PPP Market Sizing Engine.")
    default_root = Path(__file__).resolve().parent.parent
    parser.add_argument("--out-dir", type=Path, default=default_root, help="Output base directory")
    parser.add_argument("--source-dir", type=Path, default=default_root, help="Source directory containing preserved v1")
    args = parser.parse_args()

    out = args.out_dir
    seg_rows, geo_rows = compute_geo_ppp_and_segments()
    country_rows = compute_country_rollup(geo_rows)
    funnel_rows = compute_migration_funnel()
    sens_rows = compute_sensitivity(seg_rows)
    cmp_rows = compute_v1_vs_v2_comparison(seg_rows, args.source_dir)

    write_csv(out / "data" / "market_sizing_tam_sam_som.csv", seg_rows)
    write_csv(out / "data" / "market_sizing_geo_ppp_breakdown.csv", geo_rows)
    write_csv(out / "data" / "market_sizing_country_rollup.csv", country_rows)
    write_csv(out / "analysis" / "adoption_migration_funnel.csv", funnel_rows)
    write_csv(out / "analysis" / "market_sizing_sensitivity.csv", sens_rows)
    if cmp_rows:
        write_csv(out / "analysis" / "market_sizing_v1_vs_v2_comparison.csv", cmp_rows)

    for t in [r for r in seg_rows if r["row_type"] == "Portfolio_Total_Separated"]:
        print(
            f"{t['scenario']}: SAM_Ind={t['sam_active_individuals_m']}M | "
            f"SOM_Ind={t['som_yr5_active_individuals_m']}M | "
            f"SOM_Orgs={t['som_yr5_paying_organizations_k']}k | "
            f"SOM_Seats={t['som_yr5_institutional_seats_k']}k | "
            f"TAM=${t['tam_net_platform_rev_usd_m']}M | "
            f"SAM=${t['sam_net_platform_rev_usd_m']}M | "
            f"SOM=${t['som_yr5_net_platform_rev_usd_m']}M | "
            f"GMV_Context=${t['som_yr5_gross_gmv_context_usd_m']}M"
        )


if __name__ == "__main__":
    main()
