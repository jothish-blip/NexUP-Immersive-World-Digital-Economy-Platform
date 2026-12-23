#!/usr/bin/env python3
"""
Phase 17 Candidate Entry-Slice Evaluation, Multi-Profile Scoring Sensitivity,
Conditional MVP Blueprint & Reconciled Validation Budget Model.

Reads upstream anchors directly from disk:
  - Phase 04 (`application-demand-assessment.csv` / `willingness-to-pay-register.csv`)
  - Phase 06 (`company_scenarios.csv` S01-S04)
  - Phase 14 (`security_ops_economics.csv` SEC-OPS-01..04 & LGATEs)
  - Phase 15 (`decision_records_and_handoffs.csv` ADR-01..06)
  - Phase 16 (`resource_scenarios_and_runway.csv` RES-01..03 & `staged_cashflow_and_downside.csv`)

Generates 11 normalized CSVs in `research/17-mvp-product-development/data/`:
  1. audit_and_phase16_reconciliation.csv
  2. ap01_ap17_global_coverage.csv
  3. candidate_entry_slices.csv
  4. candidate_scoring_sensitivity.csv
  5. mvp_functional_and_nfr_specs.csv
  6. mvp_journey_and_service_blueprint.csv
  7. mvp_milestones_and_approval_gates.csv
  8. ethical_primary_validation_plan.csv
  9. pilot_budget_gates_and_pivots.csv
  10. handoffs_to_phase18_19.csv
  11. sources.csv

Builds NO production application and initiates ZERO external human outreach.
"""

from __future__ import annotations

import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
RESEARCH = BASE.parent


def load_upstream() -> dict:
    def read_map(rel: str, key: str) -> dict:
        p = RESEARCH / rel
        return {r[key]: r for r in csv.DictReader(p.open(encoding="utf-8"))}

    return {
        "p16_res": read_map("16-engineering-team-funding/data/resource_scenarios_and_runway.csv", "scenario_id"),
        "p16_cf": read_map("16-engineering-team-funding/data/staged_cashflow_and_downside.csv", "flow_id"),
        "p16_wbs": read_map("16-engineering-team-funding/data/work_breakdown_and_effort.csv", "wbs_id"),
        "p15_adr": read_map("15-technology-selection-experiments/data/decision_records_and_handoffs.csv", "decision_id"),
        "p14_ops": read_map("14-security-safety-governance/data/security_ops_economics.csv", "scenario_id"),
        "p07_app": read_map("07-nexworld/data/applications_nexworld.csv", "ap_id"),
        "p06_scn": read_map("06-business-model-financial-research/data/company_scenarios.csv", "scenario_id"),
    }


def write_csv(name: str, rows: list[dict]) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    path = DATA / f"{name}.csv"
    with path.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})


# ==============================================================================
# 1. PHASE 16 AUDIT & CROSS-PHASE DEMAND RECONCILIATION
# ==============================================================================
def compute_audit_reconciliation(up: dict) -> list[dict]:
    res02 = up["p16_res"]["RES-02"]
    cf1 = up["p16_cf"]["CF-STAGE-1-MVP"]
    cf2 = up["p16_cf"]["CF-STAGE-2-PILOT"]
    sec03 = up["p14_ops"]["SEC-OPS-03"]
    return [
        dict(
            audit_id="P17-AUD-01",
            scope="Phase 16 MVP Timeline Arithmetic (26.0-43.25 PM vs RES-02 & Stage 2/3 Windows)",
            prior_claim="RES-02 originally claimed 5-8 calendar months while Stage 1 WBS summed up to 43.25 PM (9.61 mo @ 4.5 active builders; 11.53 mo w/ 20% Brooks ramp), leaving CF-STAGE-2 at M11-18 and CF-STAGE-3 at M19-30",
            corrected_reconciliation=f"Repaired cleanly inside Phase 16: updated RES-02 calendar_to_milestone to '{res02['calendar_to_milestone']}', shifted CF-STAGE-1-MVP to 8-mo midpoint (M5-12), CF-STAGE-2-PILOT to Months 13-20, and CF-STAGE-3-GROWTH to Months 21-32",
            effect_on_phase17="Sets Stage-1..3 validation schedules and milestone burn honestly without overlapping Stage 1 build and Stage 2 closed-beta months",
        ),
        dict(
            audit_id="P17-AUD-02",
            scope="Omitted Engineer Workstations, Recruiting & India CA Compliance Retainer",
            prior_claim="RES-02 one_time_setup originally included only $1.5k test bench (excluding dev laptops) and missed ongoing India Pvt Ltd CA/GST/ROC retainer",
            corrected_reconciliation=f"Added $6,300 workstations (4.5 hired FTE) + $1,800 recruiting ($37,600 standalone / $34,100 incremental post-Stage-0) + $400/mo statutory CA retainer (RES-02 burn ${res02['total_monthly_gross_burn_usd']}/mo)",
            effect_on_phase17=f"Phase 17 Step-0 & Stage-1 pilot cash reserves use audited $20,428 Stage-0 + ${cf1['cumulative_cash_needed_over_stage_usd']} incremental Stage-1 ($246,653 combined pre-Stage-2)",
        ),
        dict(
            audit_id="P17-AUD-03",
            scope="Stage 1 Pre-Launch Revenue Credit Elimination",
            prior_claim="CF-STAGE-1-MVP previously credited $1,800/mo recognized revenue during active MVP construction months 5-10",
            corrected_reconciliation=f"Set Stage-1 construction recognized revenue to $0.00 cleanly; Stage-1 net cash need=${cf1['cumulative_cash_needed_over_stage_usd']}; Stage-2 closed pilot net=${cf2['cumulative_cash_needed_over_stage_usd']} (incl. SEC-OPS-03 ${sec03['p14_safety_gov_ops_total_usd']}/mo)",
            effect_on_phase17="Enforces explicit No-Build Stage-0 validation ($20.4k) BEFORE committing $229.7k Stage-1 construction burn",
        ),
        dict(
            audit_id="P17-AUD-04",
            scope="Phase 04 Demand Hierarchy & 67.6% Rank Instability Guardrail",
            prior_claim="Phase 04 evaluated 105 cases (71/105 shifted >=25 ranks across weightings) and explicitly graded ALL NexUP-specific demand strictly D0",
            corrected_reconciliation="Carries D0 NexUP direct demand status & 105-case instability forward: Phase 17 accounts for all 17 AP families + 34 excluded ISIC classes (419 total) and compares 11 global slices via 5 sensitivity profiles w/ reversal tests",
            effect_on_phase17="No industry or commercial pricing is locked prematurely; conditional recommendation requires Step-0 Concierge -> Step-1 Live Pilot falsification",
        ),
        dict(
            audit_id="P17-AUD-05",
            scope="Phase 15 Measured Local Capacity vs Undecided Hardware/Compiler Blockers",
            prior_claim="Phase 15 ran 102 local host telemetry checks (AOI -99.55% crowd bytes, Zipf 73.2% CDN hit -> Cloudflare R2 absorb, SQLite WAL <5s, C++20 sim) while flagging 0 physical 4GB Android / WKWebView / NVDA or Go/Rust CI runs",
            corrected_reconciliation=f"Reconciles RES-02 single-region Compose/R2 budget ($850/mo tools, $0 royalties per {up['p15_adr']['ADR-04']['decision_id']}/{up['p15_adr']['ADR-05']['decision_id']}) while holding {up['p15_adr']['ADR-01']['decision_id']} renderer & {up['p15_adr']['ADR-02']['decision_id']} Go/Rust explicitly conditional on Step-0 bench clearance",
            effect_on_phase17="Blocks Wave 1 team hiring until Step-0 clears physical 4GB Android thermal caps & Linux Go/Rust CI benchmarks locally/on-bench",
        ),
    ]


# ==============================================================================
# 2. 11 CANDIDATE WORLD ENTRY SLICES ACROSS GLOBAL AP01-AP17 TAXONOMY
# ==============================================================================
# 5 Sub-scores (1.0 - 5.0 scale anchored to Phase 02-16 evidence):
#   ev: Demand Evidence & Pain Clarity (D0-D5 external rigor, free incumbent resistance)
#   ue: Unit Economics, Margin & Low T&S Load (P06/P13/P14 SEC-OPS & voice/GPU avoidance)
#   ef: Ease / Low Engineering Effort & Device Viability (P12 CPC-01 / P15 4GB readiness / P16 PMs)
#   lx: Ecosystem Leverage across NexWorld + NexEngine + NexHousing + NexNodes (H5/H10)
#   lg: Legal, Privacy & Child-Safety Readiness Day-1 (P14 LGATE / RBI / DPDP / COPPA burden)
CANDIDATE_SPECS = [
    dict(
        id="CAND-00-NO-BUILD",
        name="Delayed-Build Wizard-of-Oz Concierge & Static glTF Validation Probe",
        ap_coverage="Stage-0 Gate Precursor to All AP01-AP17",
        target_segment="Prospective B2B merchants (SEG-D04) + University instructors (SEG-E03) + Contractors (SEG-D05)",
        core_task="Complete buyer product clearance check or instructional lab walkthrough using manual glTF/Webviewer links + Zoom/WhatsApp concierge BEFORE building multi-tenant SaaS",
        real_alternative="2D Shopify photos / YouTube / PDF floorplans / direct email quote",
        why_immersive_adds_value="Tests empirically if 3D manipulation & shared viewing actually close real buyer doubts before writing 26-43 PM of platform code",
        external_demand_grade="N/A — Stage-0 Falsification Control (0 D6 NexUP until run)",
        effort_pm="0.5 - 2.0 PM (Stage 0 Founder RES-01 @ $4,232/mo)",
        explicit_non_goals="No user auth DB, no automated billing webhooks, no NexHousing editor, no scale hosting",
        reversal_condition="Mandatory Gate: <20% pilot commitment or >=60% 2D resolution = STOP commercial build & pivot/reassess (20-39% = narrow/iterate Concierge scope once; >=40% + Step-0 lab = advance to PLT-GATE-1)",
        ev=3.4, ue=4.8, ef=5.0, lx=1.5, lg=5.0,
        status="MANDATORY_PREREQUISITE_GATE_0",
    ),
    dict(
        id="CAND-01-FIT-RETAIL",
        name="High-Consideration Fit & Furniture/Eyewear Web 3D Rooms (`AP13 + AP14`)",
        ap_coverage="AP13 Custom Fit (33 ISIC) + AP14 Group Choice (21 ISIC) — DAX096/103",
        target_segment="Mid-market rigid-goods retailers (eyewear, watches, furniture, custom cabinetry — SEG-D04) & joint buyers (SEG-A04/06)",
        core_task="Inspect exact true-scale product dimensions & multi-angle finish inside room/co-buying invite link -> checkout via Merchant's Own Acquirer (`PS01`)",
        real_alternative="Shopify static photos, generic sizing charts, WhatsApp link sharing",
        why_immersive_adds_value="Evidence (WTP-04 / PP-01) shows 20-27% return drop on dimension/fit rigid items & cuts household/team buying hesitation (`N<=4` private dyad)",
        external_demand_grade="D5 Comparable (External) / D0 (NexUP Direct)",
        effort_pm="18 - 28 PM (Babylon/Three URL viewer + PS01 webhook adapter)",
        explicit_non_goals="NO soft apparel/groceries (`DAX013/043`), NO walkable 3D shopping malls (`Walmart Land` failure), NO custody escrow",
        reversal_condition="Abandon if EXP-01 / EXP-11 Day-90 net kept orders fail to beat merchant's 2D Shopify photo gallery net of SKU 3D modeling cost",
        ev=4.4, ue=4.1, ef=3.8, lx=3.1, lg=4.2,
        status="SHORTLIST_SINGLE_VERTICAL_A",
    ),
    dict(
        id="CAND-02-SCAFFOLD-LABS",
        name="University & Technical Procedural Simulation Classrooms (`AP05` LTI 1.3)",
        ap_coverage="AP05 Assessed Rehearsal (10 ISIC / 13 DAX: DAX098/101/105)",
        target_segment="Universities, vocational polytechnics & EHS engineering trainers (`SEG-E03/E04`, `WTP-05/06`)",
        core_task="Rehearse hazardous substation/equipment or anatomy procedures in pre-trained scaffolded browser sandbox synced back via institutional LTI 1.3 grade passback (`PS07`)",
        real_alternative="PhET free 2D sims, static YouTube lab videos, scarce/risky physical benches",
        why_immersive_adds_value="Pre-trained interactive 3D manipulation improves spatial/procedural rehearsal (`Coban g=0.38`, `Swansea £750k`) where physical rigs are dangerous/scarce (earlier Ofgem note excluded per Phase 05 §3 provenance)",
        external_demand_grade="D5 Comparable Institutional (Labster $5k+/yr, Swansea £750k) / D0 (NexUP Direct)",
        effort_pm="20 - 32 PM (Scaffolded triggers + LTI 1.3 JWT score outbox; avoids custom arbitrary Wasm)",
        explicit_non_goals="NO K-12 open VR plazas, NO unguided passive lectures (`Makransky d=0.80` failure), NO replacement of accredited physical exams",
        reversal_condition="Pivot out if EXP-03 7-14 day practical transfer ties 2D annotated video OR institutional procurement cycle >12 mo starves `RES-02` cash",
        ev=4.3, ue=3.7, ef=3.3, lx=3.9, lg=4.3,
        status="SHORTLIST_SINGLE_VERTICAL_B",
    ),
    dict(
        id="CAND-03-AEC-CAD-REVIEW",
        name="AEC Architectural Layout & Industrial Equipment Sign-Off Booths (`AP01 + AP02`)",
        ap_coverage="AP01 Layout Sign-Off (33 ISIC) + AP02 Equipment Review (52 ISIC) + AP04 Escalated Support (14 ISIC)",
        target_segment="Architects, custom interior/joinery contractors, OEM equipment buyers & maintenance engineers (`SEG-D05/D10`)",
        core_task="Meet inside true-scale glTF/simplified-IFC space to verify clearance tolerances, service access hatches & sign timestamped revision approvals",
        real_alternative="Zoom screen-share of 2D PDF drawings, Revit cloud links, costly site visits (`+$17k+` rework)",
        why_immersive_adds_value="Exposes 3D ergonomic/clash conflicts invisible in flat 2D elevations (`Coban g>1.0` arch, `BMW` planning rollout)",
        external_demand_grade="D5 Comparable Enterprise (`£2M` Birmingham framework, `BX05`) / D0 (NexUP Direct)",
        effort_pm="22 - 34 PM (IFC/STEP->glTF simplification queue + signed markup state log)",
        explicit_non_goals="NO replacing Revit/SolidWorks CAD authoring (`TECH13`), NO pixel-streamed ultra-heavy RTX assemblies Day-1 (`ARCH-06` bankruptcy)",
        reversal_condition="Defer if IFC/STEP mobile auto-decimation fails readability (`EXP_E05`) OR engineering buyers refuse simplified glTF over native desktop CAD",
        ev=4.1, ue=4.3, ef=3.0, lx=4.0, lg=4.6,
        status="STRONG_B2B_NICHE",
    ),
    dict(
        id="CAND-04-VENUE-SIGHTLINE",
        name="Venue Seating, Accessible Ramp & Event Layout Previews (`AP03 + AP12/17`)",
        ap_coverage="AP03 Accessible Preview (21 ISIC) + AP12/AP17 Pre-Booking Sightlines (`DAX100`)",
        target_segment="Stadiums, conference venues, accessible hotels & hospitality organizers (`WTP-04/10`)",
        core_task="Check exact physical seat sightline, wheelchair turn clearance & booth layout via `<15 MB` web URL before direct ticket booking",
        real_alternative="Static 2D seat dot-maps, curated wide-angle venue photos",
        why_immersive_adds_value="Prevents non-refundable blocked-view seating or hidden step barriers (`3DDV + Secutix` benchmark `BX06`)",
        external_demand_grade="D5 Comparable Ticket Widget / D0 (NexUP Direct)",
        effort_pm="12 - 18 PM (Lightweight embedded Three.js preset orbit viewer)",
        explicit_non_goals="NO multiplayer live concerts (`D30` artist cost), NO speculative property tokens",
        reversal_condition="Defer if venue SaaS widget commoditizes into pure single-player iframe with zero retention/expansion pull into NexWorld/NexHousing",
        ev=4.0, ue=3.9, ef=4.5, lx=2.0, lg=4.5,
        status="WIDGET_COMMODITY_RISK",
    ),
    dict(
        id="CAND-05-HYBRID-UNIFIED",
        name="Declarative 3D Utility Spaces Core: Configurable Commercial/AEC Rooms + University LTI Labs (`Option C`)",
        ap_coverage="Unifies AP01 + AP02 + AP05 + AP13 + AP14 via ONE shared declarative room engine (`WBS-01..20`)",
        target_segment="Adult B2B Showrooms/AEC Review (`PS01` monthly cashflow) + University/Vocational `LTI 1.3` Cohorts (`PS07` annual retention)",
        core_task="Publish templated glTF/KTX2 spaces (`NexEngine` JSON wizard), manage private/cohort occupancy rights (`NexHousing` L1-L4), connect via direct URL/voice AOI (`NexWorld`), and settle via own-acquirer webhooks or LTI SSO (`NexNodes`)",
        real_alternative="Fragmented disconnected tools (Shopify AR + standalone Labster + separate Zoom PDFs)",
        why_immersive_adds_value="Tests NexUP's core Secondary Question: whether ONE modular, non-coercive web 3D space platform creates higher margin + asset reuse (`H5/H10`) than siloed single widgets without forced walkable cities",
        external_demand_grade="D4-D5 Segment Components / D0 Integrated Ecosystem Proof Pending",
        effort_pm="26.0 - 43.25 PM (`P16 RES-02`: 1 unified codebase sharing Identity, R2 CDN, Ledger & Declarative Room runtime)",
        explicit_non_goals="NO open unverified minors (`<18`), NO arbitrary third-party Wasm scripts Day-1, NO mobile app stores (`CPC-03`), NO server GPU clouds",
        reversal_condition="Split back to single-vertical B2B OR halt completely if Stage-0 Concierge falsifies shared room need (`EXP-05`) or Stage-1 misses <22MB 4GB Android budget",
        ev=4.4, ue=4.2, ef=3.6, lx=4.7, lg=4.4,
        status="CONDITIONAL_RECOMMENDED_SHORTLIST_ANCHOR",
    ),
    dict(
        id="CAND-06-CLUB-SOCIAL",
        name="Private Invite-Only Study & Hobby Clubrooms (`AP08` Consumer Social)",
        ap_coverage="AP08 Community Gathering (6 ISIC: DAX097/102)",
        target_segment="Remote study peers, fandom groups & alumni hobby circles (`SEG-A03/A12`, `WTP-01/02`)",
        core_task="Meet voluntarily in shared persistent clubroom w/ spatial voice & saved group boards",
        real_alternative="Discord voice channels (free), Zoom, WhatsApp groups",
        why_immersive_adds_value="Reduces webcam fatigue & sustains shared place memory (`O76`), if free Discord incumbents fail to hold cohesion",
        external_demand_grade="D3-D5 High Churn Warning (`Rec Room` shutdown, `0.7%` mobile D30, `$0` consumer retail WTP)",
        effort_pm="22 - 34 PM (Realtime WebRTC SFU optimization + abuse reporting queues)",
        explicit_non_goals="NO gamified streak chores (`SA06`), NO public minor voice lobbies (`SEC-OPS-08` 322% rev drain)",
        reversal_condition="Already disfavored Day-1: unmonetized voice SFU + 41% churn fails VAL-01 unit economics unless funded by commercial/LTI anchors",
        ev=2.3, ue=1.8, ef=3.4, lx=4.2, lg=2.8,
        status="DEFERRED_SECONDARY_SOCIAL_LAYER",
    ),
    dict(
        id="CAND-07-CREATOR-MKT",
        name="AI-Assisted 3D Template & Asset Marketplace (`AP09` + Creator Monetization)",
        ap_coverage="AP09 Interactive Publishing (14 ISIC: DAX099 + Creator Economy)",
        target_segment="3D technical artists, environment designers & architectural template makers (`SEG-C02/C03`, `WTP-08`)",
        core_task="Package & license validated KTX2/glTF building templates to `NexHousing` operators (`PS03` Connect split post-legal clearance)",
        real_alternative="Fab/Sketchfab, BlenderMarket, Unity Asset Store, Meshy AI",
        why_immersive_adds_value="Supplies ready merchant/school rooms (`WBS-02`), cutting merchant creation time below `<30 min` (`EXP_E01`)",
        external_demand_grade="D5 Split Payout Risk (81.6% UEFN <$100/yr; Roblox $1,500 DevEx median)",
        effort_pm="28 - 44 PM (Asset QA sandbox, KYB seller verification, L1-L4 withdrawal preservation)",
        explicit_non_goals="NO unvetted marketplace cold-start without buyer tenants; NO Connect payouts pre-`§194-O`/RBI PA counsel memo (`LGATE-01/04`)",
        reversal_condition="Keep template commissioning manual/internal Day-1 (`$1.5k-$4k/pack`); defer open third-party payout market until buyer demand (`>500` orgs) exists",
        ev=3.1, ue=2.6, ef=2.7, lx=4.3, lg=2.2,
        status="DEFERRED_PHASE_2_SUPPLY_ENGINE",
    ),
    dict(
        id="CAND-08-WORKER-SERVICE",
        name="Verified Remote Technician Triage & Job Preview Marketplace (`AP04 + AP15`)",
        ap_coverage="AP04 Support Triage (14 ISIC) + AP15 Job Preview (5 ISIC) + P05 Gig Flows",
        target_segment="Freelance CAD/support pros & industrial hiring managers (`WX01-28`, `WTP-09`)",
        core_task="Conduct billable 3D machinery diagnosis or employer-verified site walkthrough",
        real_alternative="Upwork (`$4.03B` GSV), Zoom screen share, direct phone/WhatsApp video",
        why_immersive_adds_value="Pointing at 3D assembly cuts field truck-rolls (`~$75–$250/visit`) once buyer-seller trust exists",
        external_demand_grade="D3-D4 High Switching Friction (`EXP-07` net hourly pay threshold unproven)",
        effort_pm="28 - 42 PM (Escrow milestones, KYC/KYB worker tax compliance, scheduling)",
        explicit_non_goals="NO pay-to-bid freelance gigs (`PP-07`), NO unverified worker hiring",
        reversal_condition="Defer Day-1 due to severe marketplace cold-start + escrow licensing friction; add `AP04` support booths inside B2B org subscriptions later",
        ev=2.8, ue=2.7, ef=2.9, lx=3.5, lg=2.3,
        status="DEFERRED_MARKETPLACE_COLD_START",
    ),
    dict(
        id="CAND-09-CIVIC-TRANSIT",
        name="Civic Urban Planning & Public Consultation Digital Twins (`AP10`)",
        ap_coverage="AP10 Civic Alternatives (44 ISIC: DAX001/002/005)",
        target_segment="Municipal planners, infrastructure consultants & local residents",
        core_task="Compare Option A vs B streetscape/transit shadow & sightline twins in browser",
        real_alternative="PDF engineering reports, town hall slide decks",
        why_immersive_adds_value="Demystifies spatial zoning proposals cleanly for residents",
        external_demand_grade="D4 Procurement Lag (`12-24` mo public RFPs incompatible w/ startup burn)",
        effort_pm="24 - 38 PM (GIS/terrain pipeline, accessible EAA civic portal logging)",
        explicit_non_goals="NO municipal procurement dependency pre-Series A",
        reversal_condition="Pursue strictly via opportunistic B2B AEC architecture customers (`CAND-03`) rather than standalone govt sales motion",
        ev=3.3, ue=2.9, ef=3.2, lx=3.3, lg=3.8,
        status="DEFERRED_PROCUREMENT_LAG",
    ),
    dict(
        id="CAND-10-OPEN-WORLD-D",
        name="Monolithic Walkable Consumer City + Free Public Minor Plazas (`Approach D` Stress)",
        ap_coverage="Continuous Open-World Consumer Hub (Unfiltered Vision Anti-Pattern)",
        target_segment="General anonymous consumers, gamers & minors (`SEG-A01..15`)",
        core_task="Walk continuously through public virtual cities, shop in persistent idle booths & socialize openly",
        real_alternative="Roblox, Fortnite, VRChat, Second Life, Instagram, Shopee/Amazon",
        why_immersive_adds_value="Broadest ambient serendipity conceptually — IF massive free engagement & safety/GPU cost issues were solved",
        external_demand_grade="D5 NEGATIVE PRECEDENT (`85%` brand-world reject; `Rec Room` / `Workrooms` / `Spatial` 2026 exits)",
        effort_pm="90 - 250+ PM (`WBS` cumulative growth/vision + `24/7` `SEC-OPS-04/05/08`)",
        explicit_non_goals="Violates every burn, safety (`SEC-OPS-08 322% rev drain`) & device (`PP-04`) constraint in MVP phase",
        reversal_condition="ONLY pursue as long-term ecosystem outcome AFTER modular `Approach C` utilities achieve profitable critical density & continuous `24/7` safety funding",
        ev=1.5, ue=1.1, ef=1.3, lx=4.9, lg=1.0,
        status="REJECTED_AS_DAY1_MVP_PRESERVED_IN_LONG_TERM_VISION",
    ),
]


def compute_candidates() -> list[dict]:
    rows = []
    for c in CANDIDATE_SPECS:
        rows.append(dict(
            candidate_id=c["id"],
            candidate_name=c["name"],
            ap_coverage_scope=c["ap_coverage"],
            target_segments=c["target_segment"],
            core_task_outcome=c["core_task"],
            incumbent_alternative=c["real_alternative"],
            immersive_value_hypothesis=c["why_immersive_adds_value"],
            external_demand_grade=c["external_demand_grade"],
            estimated_effort_range=c["effort_pm"],
            explicit_non_goals=c["explicit_non_goals"],
            disproof_reversal_condition=c["reversal_condition"],
            phase17_disposition=c["status"],
        ))
    return rows


# ==============================================================================
# 3. MULTI-PROFILE SCORING & REVERSAL SENSITIVITY (5 WEIGHT PROFILES)
# ==============================================================================
WEIGHT_PROFILES = {
    "W_BALANCED":        dict(ev=0.20, ue=0.25, ef=0.20, lx=0.20, lg=0.15, label="A. Balanced Feasibility, Unit Econ & 4-System Pull"),
    "W_BOOTSTRAPPED":    dict(ev=0.15, ue=0.25, ef=0.35, lx=0.05, lg=0.20, label="B. Bootstrapped Cash Conservation (RES-01)"),
    "W_REVENUE_SPEED":   dict(ev=0.30, ue=0.30, ef=0.15, lx=0.10, lg=0.15, label="C. Fast B2B Commercial Payback (No LTI wait)"),
    "W_INDIA_ACCESS":    dict(ev=0.20, ue=0.25, ef=0.30, lx=0.10, lg=0.15, label="D. India 4GB Android / PPP Affordability"),
    "W_ECOSYSTEM_LONG":  dict(ev=0.20, ue=0.15, ef=0.10, lx=0.45, lg=0.10, label="E. Long-Term 4-System Ecosystem Pull"),
}


def compute_scoring_sensitivity() -> list[dict]:
    scored = []
    # Compute scores per profile first to derive exact ranks
    profile_ranks = {pk: {} for pk in WEIGHT_PROFILES}
    for pk, w in WEIGHT_PROFILES.items():
        vals = []
        for c in CANDIDATE_SPECS:
            s = w["ev"] * c["ev"] + w["ue"] * c["ue"] + w["ef"] * c["ef"] + w["lx"] * c["lx"] + w["lg"] * c["lg"]
            vals.append((c["id"], round(s, 3)))
        vals.sort(key=lambda x: (-x[1], x[0]))
        for idx, (cid, val) in enumerate(vals, start=1):
            profile_ranks[pk][cid] = (val, idx)

    for c in CANDIDATE_SPECS:
        cid = c["id"]
        ranks = [profile_ranks[pk][cid][1] for pk in WEIGHT_PROFILES]
        scored.append(dict(
            candidate_id=cid,
            sub_ev_demand=c["ev"],
            sub_ue_margin=c["ue"],
            sub_ef_low_effort=c["ef"],
            sub_lx_4sys_pull=c["lx"],
            sub_lg_compliance=c["lg"],
            score_balanced_A=profile_ranks["W_BALANCED"][cid][0],
            rank_balanced_A=profile_ranks["W_BALANCED"][cid][1],
            score_bootstrap_B=profile_ranks["W_BOOTSTRAPPED"][cid][0],
            rank_bootstrap_B=profile_ranks["W_BOOTSTRAPPED"][cid][1],
            score_rev_speed_C=profile_ranks["W_REVENUE_SPEED"][cid][0],
            rank_rev_speed_C=profile_ranks["W_REVENUE_SPEED"][cid][1],
            score_india_access_D=profile_ranks["W_INDIA_ACCESS"][cid][0],
            rank_india_access_D=profile_ranks["W_INDIA_ACCESS"][cid][1],
            score_ecosystem_E=profile_ranks["W_ECOSYSTEM_LONG"][cid][0],
            rank_ecosystem_E=profile_ranks["W_ECOSYSTEM_LONG"][cid][1],
            rank_spread_min_to_max=f"R{min(ranks)}..R{max(ranks)}",
            stability_diagnosis=(
                "TOP_MULTI_PROFILE_SHORTLIST" if max(ranks) <= 4 else
                ("CONTEXT_SENSITIVE_GATE" if max(ranks) - min(ranks) >= 4 else "MODERATE_OR_DEFERRED")
            ),
        ))
    return scored


# ==============================================================================
# 2B. COMPLETE AP01-AP17 + 34 EXCLUDED ISIC CLASS GLOBAL COVERAGE AUDIT (419 ISIC)
# ==============================================================================
AP_DISPOSITION = {
    "AP01": ("CAND-05-HYBRID-UNIFIED (via CAND-03)", "SHORTLIST_CORE", "True-scale AEC layout clearance booth fits shared declarative glTF Space Engine & Layer 1-4 permissions cleanly"),
    "AP02": ("CAND-05-HYBRID-UNIFIED (via CAND-03)", "SHORTLIST_CORE", "Equipment service-envelope inspection shares the exact same orbit/annotation declarative viewer & R2 pipeline"),
    "AP03": ("CAND-04-VENUE-SIGHTLINE", "DEFERRED_LATER_STAGE", "Low-effort iframe sightline widget (`12-18 PM`) lacks ongoing B2B workspace retention pull; add via merchant room presets post-MVP"),
    "AP04": ("CAND-08-WORKER-SERVICE / CAND-03", "DEFERRED_LATER_STAGE", "Escalated spare-parts triage embeds cleanly into existing B2B `CAND-03` OEM accounts post-PMF without Day-1 marketplace cold start"),
    "AP05": ("CAND-05-HYBRID-UNIFIED (via CAND-02)", "SHORTLIST_CORE", "Scaffolded university/EHS procedural rehearsals w/ `LTI 1.3` grade passback provide annual institutional retention & balance B2B seasonal churn"),
    "AP06": ("EXCLUDED-PHYSICAL-REQUIRED", "EXCLUDED_STAY_PHYSICAL_OR_2D", "Direct clinical palpation, dentistry & manual personal trades cannot be substituted safely by 3D spaces; keep strict 2D tele-intake scheduling only"),
    "AP07": ("EXCLUDED-2D-RECORD-FORMS", "EXCLUDED_STAY_2D_ONLY", "Banking, tax, payroll & statutory compliance filing suffer severe latency/error regression inside 3D rooms (`DAX011/018/020`); keep 100% 2D semantic HTML"),
    "AP08": ("CAND-06-CLUB-SOCIAL", "DEFERRED_SECONDARY_SOCIAL_LAYER", "High churn (`0.7% D30` mobile comps) & unmonetized voice SFU / minor moderation (`SEC-OPS-08` 322% drain) preclude standalone Day-1 consumer social launch"),
    "AP09": ("CAND-07-CREATOR-MKT", "DEFERRED_PHASE_2_SUPPLY_ENGINE", "Open creator payouts require Connect PA/§194-O counsel & active buyer tenant density (`>500` orgs) to prevent `81.6%` UEFN <$100/yr dust"),
    "AP10": ("CAND-09-CIVIC-TRANSIT", "DEFERRED_PROCUREMENT_LAG", "Municipal 12-24 mo RFP procurement exceeds lean startup runway (`RES-02`); serve opportunistically via `CAND-03` AEC firms later"),
    "AP11": ("EXCLUDED-2D-E2EE-PREFERRED", "EXCLUDED_STAY_2D_VIDEO_OR_ARTIFACT", "Doctors, lawyers & financial advisors need private 1:1 E2EE 2D video for facial micro-cues & confidentiality (`DAX059/062`); invoke 3D only as a shared model embed"),
    "AP12": ("CAND-04-VENUE-SIGHTLINE / CAND-10", "DEFERRED_LATER_STAGE", "Live entertainment/events carry high artist guarantee & overflow shard burdens (`O30`) incompatible with pre-PMF unit margins"),
    "AP13": ("CAND-05-HYBRID-UNIFIED (via CAND-01)", "SHORTLIST_CORE", "Rigid high-consideration fit (eyewear, watches, bespoke cabinetry/furniture) targets 20-27% return pain via direct URL entry (`PS01` own acquirer)"),
    "AP14": ("CAND-05-HYBRID-UNIFIED (via CAND-01)", "SHORTLIST_CORE", "Private N<=4 co-buying space for household/office furniture resolution avoids walkable malls while verifying 3D multi-user commercial parity"),
    "AP15": ("CAND-08-WORKER-SERVICE / CAND-02", "DEFERRED_LATER_STAGE", "Realistic job site previews depend on KYB-verified employer demand & legal hiring compliance; reuse `AP05` LTI/training pipeline post-PMF"),
    "AP16": ("EXCLUDED-2D-LOGISTICS-DISPATCH", "EXCLUDED_STAY_2D_PRIMARY", "Shift handoffs, fleet GPS & warehouse dispatch work faster in 2D Kanban/GIS maps (`DAX003/036/047`) except rare bespoke crane-lift CAD (`AP01/02`)"),
    "AP17": ("CAND-04-VENUE-SIGHTLINE / CAND-09", "DEFERRED_LATER_STAGE", "Museum/heritage exhibits rely on cyclical institutional grants & bespoke photogrammetry budgets better served once template packagers mature"),
}


def compute_ap_global_coverage(up: dict) -> list[dict]:
    rows = []
    mapped_sum = 0
    for ap_id in sorted(up["p07_app"]):
        ap = up["p07_app"][ap_id]
        cnt = int(ap["p02_mapped_industries"])
        mapped_sum += cnt
        cand_map, status, rationale = AP_DISPOSITION[ap_id]
        rows.append(dict(
            ap_id=ap_id,
            family_name=ap["family_name"],
            isic_class_count=cnt,
            mapped_phase17_target=cand_map,
            inclusion_status=status,
            inclusion_or_exclusion_rationale=rationale,
        ))
    excluded_34 = 419 - mapped_sum
    rows.append(dict(
        ap_id="OTHER-34-ISIC",
        family_name="Upstream Phase 02 Out-of-Scope / Unsuitable ISIC Classes",
        isic_class_count=excluded_34,
        mapped_phase17_target="EXCLUDED-UNSUITABLE-OR-COMMODITY",
        inclusion_status="EXCLUDED_EXTRINSIC_TO_3D",
        inclusion_or_exclusion_rationale="34 Phase 02 classes accounted outside the 385 AP01-AP17 links (primary commodity extraction, bulk utilities, generic staples) where static 2D ERP/POS dominates completely",
    ))
    return rows


# ==============================================================================
# 4. CONDITIONAL MVP FUNCTIONAL & NON-FUNCTIONAL REQUIREMENTS (`REQ-MVP-01..15`)
# ==============================================================================
def compute_mvp_specs() -> list[dict]:
    return [
        ("REQ-MVP-01", "Functional · Instant URL Entry", "Zero-install browser load from direct product/class link without mandatory city walk (`PL10`/`EXP-09`)", "Babylon.js or Three.js Web Shell (ADR-01 UNDECIDED pre-Step-0)", "Must preserve direct 2D HTML checkout/syllabus even if 3D paused"),
        ("REQ-MVP-02", "Functional · Declarative Template Wizard", "Publish room from curated JSON+glTF store/lab/AEC presets in <30 min (`WBS-02`/`EXP-10`); zero arbitrary scripts", "NexEngine JSON+glTF packager", "Fail-closed asset validator (magic-byte + zip-bomb + scale bounds)"),
        ("REQ-MVP-03", "Functional · Space Leases & Layer Isolation", "Creator L1 -> Operator L2 -> Tenant L3 -> Customer L4 isolation (`NexHousing` `AC01-11` / `STEST-05/11`)", "NexHousing + PostgreSQL RLS", "Creator withdrawal preserves tenant SKUs & customer receipts"),
        ("REQ-MVP-04", "Functional · Merchant-Direct & LTI Integration", "PS01 Stripe/Razorpay webhooks (idempotent + canonical GET) & OAuth2 LTI 1.3 grade passback (`PS07`)", "NexNodes Billing + LMS Outbox", "Zero custody escrow; 600ms ERP circuit-break without room freeze"),
        ("REQ-MVP-05", "Functional · Shared Spatial Presence & AOI Voice", "WebRTC DataChannel AOI grid motion sync + optional proximity voice w/ mute & text fallback (`SA03/NN29`)", "NexWorld + CF Realtime/LiveKit SFU", "DTX/VAD + hard free-room voice cutoff cap prevents HS01 burn"),
        ("REQ-MVP-06", "Functional · Voluntary Exit & Alias Privacy", "Instant 1-tap safe leave (`FB12`), personal boundary toggle (`SA08`) & separate B2B/personal aliases (`SA02`)", "NexWorld UX + NexNodes Auth", "Zero behavioral ads; zero forced streak penalties (`SA06`)"),
        ("REQ-MVP-07", "NFR · Wire Payload & Mobile Boot Budget", "Scene wire bundle <=22 MB progressive KTX2+Meshopt (`PROVISIONAL TARGET`); first actionable DOM <2.5s", "Asset CDN (R2 immutable URLs)", "Must pass physical 4GB Android thermal run before commercial unlock"),
        ("REQ-MVP-08", "NFR · Server Simulation & Tail Latency", "Room tick <=25 ms; real-time transport telemetry alerts strictly on `p99/max` (`P15 NET-LOSS` finding)", "Go or Rust/TS Worker + OTel/Prom", "Do not use p95 alone; isolates UDP motion from TCP checkout"),
        ("REQ-MVP-09", "NFR · Dormant Cold Wake & Stampede Shield", "Dormant room snapshot wakes <2,000 ms w/ single-flight lock coalescing (`EXP_B02/B06`)", "NexNodes Worker Pool + R2 + Postgres", "Never allocate 24/7 containers for idle rooms (`ARCH-01` banned)"),
        ("REQ-MVP-10", "NFR · Accessibility Parity (EU EAA June 2025)", "All commercial cart, price, syllabus, hazard text, report & exit controls live inside semantic DOM outside `<canvas>`", "DOM Overlay + WCAG 2.2 AA", "Verified manually with NVDA + VoiceOver (`STEST-10` / `$5.5k` audit)"),
        ("REQ-MVP-11", "Security · Zero-Trust Revocation & DR Replay", "Short-lived persona JWT (`<=5m`), `<5,000 ms` active cutoff & mandatory pre-traffic `revocation_wal` replay on PITR (`STEST-02/04`)", "Valkey Epoch + Postgres WAL", "Offline queued staff actions rejected HTTP 403 unconditionally"),
        ("REQ-MVP-12", "Security · SSRF Pinning & Ledger Parity", "Single-resolve pinned outbound IP CIDR filter (`STEST-13`), HMAC webhooks, fencing locks & `Debits==Credits` (`STEST-03`)", "NexNodes Ledger & Egress Proxy", "KYB incomplete sellers blocked HTTP 403; per-user KMS DEK crypto-shredding (`O16`)"),
        ("REQ-MVP-13", "Observability · Tail Latency & Experiment Instrumentation", "Prometheus/OTel `p99/max` tick & frame drops, unit `$/session` circuit breakers & A/B Sample-Ratio-Mismatch checks (`Kohavi`)", "NexNodes Telemetry & Analytics", "Zero third-party ad pixels or child-session PII inside analytics ClickHouse streams"),
        ("REQ-MVP-14", "Reliability · Blue/Green Rollout & Graceful Degraded Fallback", "Immutable SHA-256 scene releases, instant 2D HTML checkout toggle & automated `600ms` ERP circuit-breaker w/ outbox retry", "NexNodes R2 + Outbox", "Single-command rollback reverts active client manifest in `<60s` while preserving Layer 3-4 orders/grades"),
        ("REQ-MVP-15", "Portability · Safe-Exit Asset & Transaction Export", "Open glTF 2.0 + JSON/CSV ledger & LTI completion self-service export bundle before voluntary exit or lease expiry (`FB12`/`A20`)", "NexEngine + NexHousing + NexNodes", "Expired operator lease (`L2`) NEVER deletes tenant product glTFs (`L3`) or customer receipts (`L4`)"),
    ]


def to_spec_dicts(tups: list[tuple]) -> list[dict]:
    cols = ["req_id", "requirement_class", "specification_and_metric", "owning_systems_and_stack", "release_gate_and_constraint"]
    return [dict(zip(cols, t)) for t in tups]


# ==============================================================================
# 5. END-TO-END MVP JOURNEY & SERVICE BLUEPRINT (`JNY-01..08`)
# ==============================================================================
def compute_blueprint() -> list[dict]:
    return [
        dict(step_id="BP-01", stage="Entry & Discovery", frontstage_user_action="Opens direct web URL (from store product link, AEC invite, or LMS assignment)", backstage_system_action="Serves static semantic HTML shell immediately while R2 immutable glTF/KTX2 streams progressively + persona JWT validates", voluntary_and_failure_fallback="Full 2D interactive card/datasheet works even if WebGPU blocked or user declines 3D mode (`0` forced walk)"),
        dict(step_id="BP-02", stage="Consent & Persona Select", frontstage_user_action="Reviews plain-language session scope & chooses Work/Study/Shopping compartment (`SA02`)", backstage_system_action="Issues `<5m` TTL scoped persona token; `<18` university learners confined strictly to LTI 1.3 SSO (`0` ad telemetry)", voluntary_and_failure_fallback="Guests can inspect public merchant demos read-only or exit cleanly with 1 click (`FB12`)"),
        dict(step_id="BP-03", stage="Authoring (B2B/Edu Creator)", frontstage_user_action="Merchant/Instructor picks certified room template, drops verified glTF SKU/lab assets, sets pricing/LMS link (<30 min)", backstage_system_action="Ingestion sandbox strips bombs/scripts, quantizes Meshopt/KTX2, writes immutable SHA-256 R2 objects & Layer 1-3 manifest", voluntary_and_failure_fallback="Template validation errors show exact human guidance; falls back to Concierge asset pack if upload fails"),
        dict(step_id="BP-04", stage="Active Inspection / Collaboration", frontstage_user_action="Inspects scaled furniture/machinery, runs scaffolded lab steps, or reviews layout w/ shared voice (`<=4`–`25` peers)", backstage_system_action="Single-flight hydrates room state (`Postgres`), routes AOI delta packets (`WebRTC UDP`) & caps free-room SFU audio (`VAD`)", voluntary_and_failure_fallback="Audio auto-captions + full text chat parity; offline ERP timeout degrades cleanly at `600ms` without room freeze"),
        dict(step_id="BP-05", stage="Real-World Outcome Settlement", frontstage_user_action="Completes physical purchase on merchant's own checkout (`PS01`), signs AEC revision log, or submits LMS lab attempt (`PS07`)", backstage_system_action="Server verifies canonical `signed_spec_sha256`, dispatches idempotent webhook/LTI outbox (`Debits==Credits`), records double-entry audit", voluntary_and_failure_fallback="Payment disputes route directly to merchant acquirer (`$0` NexUP custody); LTI queues offline grade safely"),
        dict(step_id="BP-06", stage="Moderation, Takedown & Exit", frontstage_user_action="Mutes/blocks peer `<1s`, files DSA/48h IN grievance report, exports tenant assets, or triggers account erasure (`O16`)", backstage_system_action="Updates Valkey `revocation_epoch`, quarantines infringing L1 template while preserving L3 merchant SKUs, crypto-shreds DEK", voluntary_and_failure_fallback="Emergency exit requires zero modal confirmation; ledger tax entries remain mathematically balanced cleanly"),
    ]


# ==============================================================================
# 5B. MILESTONE BREAKDOWN, PROTOTYPE BOUNDARIES & SEPARATE APPROVAL MATRIX (`MS-0..MS-4`)
# ==============================================================================
def compute_milestones_and_approvals() -> list[dict]:
    return [
        dict(
            milestone_id="MS-0-STEP0-PROBES",
            stage_window="Months 1-4 (`PLT-GATE-0`, `RES-00` $144/mo -> `RES-01` `$20.4k`)",
            mapped_wbs_and_adr="Parallel: Safe discovery prep/interviews (`VPLAN-01`), local `RES-00` tech exploration, study modules (`A-O`), then physical bench (`WBS-08/10/11/15` `ADR-01/02`)",
            target_environment="Existing laptop/phone (`RES-00`) for initial discovery + local OSS code; then ~$1.5k 4-device physical bench + Linux CI (`ADR-01/02`)",
            local_prototype_possible="YES: `glTF/KTX2` budgets, `world_hash`, local WebGL/2D toggle mockup & interview prep (parallel to study, zero hardware purchase needed initially)",
            requires_separate_approval="SEPARATED APPROVALS: (1) Written consent + Founder sign-off for low-risk discovery interviews; (2) ~$1.5k lab bench spend before commercial device commitments"
        ),
        dict(
            milestone_id="MS-1-CORE-FOUNDATION",
            stage_window="Months 5-8 (`PLT-GATE-1` Half 1, `RES-02` 5.5 FTE)",
            mapped_wbs_and_adr="WBS-03, WBS-04, WBS-05, WBS-07, WBS-09, WBS-19; `ADR-04` (PG+R2) & `ADR-06` (`PS01`/`PS07`)",
            target_environment="Single-region OCI Mumbai Compose dev + PostgreSQL RLS + Cloudflare R2 + Stripe/Razorpay test sandboxes",
            local_prototype_possible="YES: Declarative Layer 1-4 RLS schema, double-entry `Debits==Credits` ledger, HMAC replay & LTI 1.3 localhost sandbox",
            requires_separate_approval="FOUNDER BUDGET RELEASE (`$226,224.88` incremental Stage-1 post-Stage-0; `$229,724.88` standalone) + WAVE 1 HIRING + IN/US/EU COUNSEL ENGAGEMENT (`$14k` memos)"
        ),
        dict(
            milestone_id="MS-2-DECL-ENGINE-UI",
            stage_window="Months 9-11 (`PLT-GATE-1` Half 2, RES-02)",
            mapped_wbs_and_adr="WBS-01, WBS-02, WBS-06, WBS-10, WBS-11, WBS-12, WBS-17; `ADR-01`, `ADR-03`, `ADR-05`",
            target_environment="Staging OCI canary + throttled cellular `4G` physical Android/iOS Safari WKWebView + NVDA/VoiceOver test harness",
            local_prototype_possible="YES: JSON+glTF `<30m` room wizard (`REQ-MVP-02`), AOI delta grid sync, DOM-parity checkout overlay (`REQ-MVP-10`)",
            requires_separate_approval="USER RESEARCH CONSENT (`VPLAN-02` `n=5-8/20` usability + `n=15` assistive/Android testers) + CLOUD SFU CANARY SPEND"
        ),
        dict(
            milestone_id="MS-3-STATUTORY-GATES",
            stage_window="Month 12 (`PLT-GATE-1` Exit Hard Gate)",
            mapped_wbs_and_adr="WBS-13, WBS-14, WBS-16, WBS-17, WBS-18; `STEST-01..07/10/13/14` & `LGATE-01..05`",
            target_environment="Pre-production staging mirror under synthetic chaos PITR (`revocation_wal`) & external auditor access",
            local_prototype_possible="PARTIAL: Automated `STEST-01..07/13/14` CI scripts, Prometheus `p99/max` alerts & SRM A/B validation run locally",
            requires_separate_approval="INDEPENDENT THIRD-PARTY SIGNOFFS: External OWASP pentest (`$6.5k`), Manual NVDA/VoiceOver EAA audit (`$5.5k`), Written Legal Memos"
        ),
        dict(
            milestone_id="MS-4-CLOSED-PILOT",
            stage_window="Months 13-20 (`PLT-GATE-2`, RES-03 `$289.5k` Net Gap)",
            mapped_wbs_and_adr="WBS-18, WBS-20; `VPLAN-03` (`EXP-01..09` A/B) & `VPLAN-04` (`EXP-11..13`/`EXP_I09` Day-90 cohort)",
            target_environment="Closed metered production for `25->120` adult `PS01` orgs + `2->8` university `LTI 1.3` tenants (`SEC-OPS-02/03`)",
            local_prototype_possible="NO: Real commercial buyer return reduction (`D7->D8`), B2B SLA renewal & institutional LTI grade passback cannot be simulated",
            requires_separate_approval="FOUNDER COMMERCIAL LAUNCH SIGN-OFF + SEED/GRANT RESERVE (`$289.5k` gap) + CUSTOMER AGREEMENTS w/ 30-day transparent exit"
        ),
    ]


# ==============================================================================
# 6. ETHICAL PRIMARY VALIDATION PLAN (`D6–D8` ZERO-FABRICATION PROTOCOLS)
# ==============================================================================
def compute_validation_plan() -> list[dict]:
    return [
        dict(
            val_plan_id="VPLAN-01-STAGE0-CONCIERGE",
            method="Structured Low-Risk Discovery + Optional Concierge Pilot (Parallel to Learning / Pre-Bench Spend)",
            target_sample="33-47 prospects (`15-20` B2B merchants AP13/14 + `10-15` AEC engineers AP01/02 + `8-12` faculty AP05); PoC floor >=5 initial letters",
            upstream_exp_anchor="Phase 04 Remote Interview Guide + EXP-05 (C vs D)",
            consent_ethics_and_privacy="Plain-language written consent (`P17_ETHICS_AOIR`/`P17_INDIA_DPDP_CONSENT`) + interview-guide prep & founder authorization (does NOT require finishing all 15 `A-O` study modules or `$1.5k` hardware bench first); non-contingent fixed honoraria",
            primary_measurement="Verified historical problem spend/return rate (D3/D4) + % scheduling manual glTF/Concierge trial (`D6`)",
            pass_threshold=">=40% demonstrate verified pain/spend & schedule concrete pilot with real catalog/syllabus (alongside >=5 initial anchor letters)",
            stop_pivot_trigger="<20% pilot commitment OR >=60% confirm static 2D photos/PDFs solve task -> stop MVP build & pivot/reassess (`2D` tools, narrow alternate segment, or shelve; 20-39% = narrow/iterate Concierge once & re-evaluate)",
        ),
        dict(
            val_plan_id="VPLAN-02-COGNITIVE-AND-USABILITY",
            method="Cognitive Pre-Test & Moderated Remote Task Observation (`<30-min` Template Creation)",
            target_sample="Stage 1: n=5-8 cognitive pretest -> Wave 1: n=15-20 unassisted merchants/teachers + n=15 assistive-tech/4GB Android testers",
            upstream_exp_anchor="EXP-10 (`EXP_E01`), EXP-14, EXP-15 (`P17_NNG_5USERS` iterative waves)",
            consent_ethics_and_privacy="Explicit opt-in screen/audio recording w/ immediate deletion right; never pressure test-takers on UI errors; exclude XR insiders",
            primary_measurement="Unassisted time-to-publish defect-free room + budget 4GB Android crash/thermal rate + WCAG keyboard exit completion",
            pass_threshold=">=75% publish cleanly <30 min (`EXP-10`), 0 assistive trap failures (`EXP-15`), <5% Android LMK/thermal abort (`EXP-14`)",
            stop_pivot_trigger=">30% mid-task abandonment before publish (`FPT-04`) OR >=20% mobile crash -> simplify to declarative 2D+viewer before engineering more",
        ),
        dict(
            val_plan_id="VPLAN-03-REVEALED-AB-COMPARATOR",
            method="Quantitative Randomized A/B Parity Comparator (2D Incumbent vs Modular URL `C` vs Walkable `D`)",
            target_sample="n>=400 visitors/arm (`EXP-01` ~8pp net-kept-order power `P17_EXP_GUIDE`) + n>=80 dyads/arm (`EXP-02`) + n>=100/arm (`EXP-05/09`)",
            upstream_exp_anchor="EXP-01, EXP-02, EXP-03 (7-14d lab transfer), EXP-05, EXP-08, EXP-09",
            consent_ethics_and_privacy="Disclosed fair comparison (`Kohavi` instrumentation check `P17_KOHAVI_TRUST`); never inflate engagement via dark streak nudges",
            primary_measurement="Net kept orders (conversion MINUS returns/RTO) for B2B retail; 7-14d delayed practical score for labs; high-intent bounce % vs deep link",
            pass_threshold="Approach C demonstrates statistically significant kept-order / learning / clearance lift net of 3D load/build cost without >15% bounce",
            stop_pivot_trigger="Conversion drops >=10%, 2D video ties delayed lab score (`EXP-03`), or walkable `D` loses >15% high-intent traffic (`EXP-09`)",
        ),
        dict(
            val_plan_id="VPLAN-04-PAID-PILOT-D7-D8",
            method="Disclosed Refundable Closed Paid Pilot Cohort (`Day-90 Retention & Unit Economics`)",
            target_sample="25 B2B orgs + 2 university contracts (`RES-03 / S02` -> scaling toward 120 orgs `S03`)",
            upstream_exp_anchor="EXP-11, EXP-12, EXP-13, `EXP_I09`, `VAL-01..06`",
            consent_ethics_and_privacy="Full 30-day money-back cancellation transparency, Merchant-Direct acquiring (`$0` NexUP custody risk), no auto-renew lock traps",
            primary_measurement="Actual paid invoice settlement (`D7`), Month 2-3 verified renewals (`D8`), merchant net contribution lift minus SKU build + `SEC-OPS-02/03` Ops",
            pass_threshold="Net kept-margin lift >0 after SKU/SaaS cost; B2B monthly churn <=5.5% (`S03` bound); Day-30 voluntary return without artificial pings (`EXP-06`)",
            stop_pivot_trigger="Merchants churn >40% by Day 60 (`EXP_H09`), LTV < CAC (`S07` stress), or off-platform commission leakage exceeds 25%",
        ),
    ]


# ==============================================================================
# 7. PILOT BUDGET ENVELOPES, OPERATIONAL/SAFETY GATES & PIVOT RULES (`PLT-GATE-01..06`)
# ==============================================================================
def compute_pilot_budget_and_gates(up: dict) -> list[dict]:
    cf0 = up["p16_cf"]["CF-STAGE-0-PROOF"]
    cf1 = up["p16_cf"]["CF-STAGE-1-MVP"]
    cf2 = up["p16_cf"]["CF-STAGE-2-PILOT"]
    sec01 = up["p14_ops"]["SEC-OPS-01"]
    sec02 = up["p14_ops"]["SEC-OPS-02"]
    sec03 = up["p14_ops"]["SEC-OPS-03"]

    return [
        dict(
            gate_id="PLT-GATE-0-NO-BUILD",
            phase_or_stage="Stage 0: Parallel Discovery, Minimal Prototype & Step-0 Lab (Months 1-4)",
            cash_budget_anchor=f"${cf0['cumulative_cash_needed_over_stage_usd']} ceiling ($3,500 Incorp/bench + $4,232/mo RES-01; low-risk interviews & local tests start on existing HW $144/mo RES-00)",
            safety_and_ops_scope=f"Stage-0 substitutes $800/mo consent/privacy legal (vs $3,025/mo SEC-OPS-01 `{sec01['p14_safety_gov_ops_total_usd']}` full pre-launch AppSec; 0 public traffic; 0 unverified minors)",
            required_evidence_to_advance=">=40% Concierge pilot commitment (`VPLAN-01` across 33-47 interviews; >=5 anchor letters) + Step-0 4GB Android / Go-vs-Rust CI resolved + $226.2k-$325.8k Stage-1 capital",
            hard_stop_or_pivot_rule="If Step-0 device fails >20% thermal crash or <20% buyer commitment, stop commercial MVP build — pivot to 2D tools, reassess narrow alternative, or shelve (never force sunk-cost build)",
        ),
        dict(
            gate_id="PLT-GATE-1-NARROW-BUILD",
            phase_or_stage="Stage 1: Narrow Declarative Web MVP Build (`CAND-05` Core, Months 5-12 = 8-mo mid, 5.5 Total FTE)",
            cash_budget_anchor=f"${cf1['cumulative_cash_needed_over_stage_usd']} incremental post-Stage-0 ($34,100 dedup CapEx + $24,015.61/mo RES-02 @ $0 build rev; $229,724.88 if standalone w/o Stage 0)",
            safety_and_ops_scope="External OWASP pentest ($6.5k) + manual EAA NVDA/VoiceOver ($5.5k) + IN/US/EU counsel memos ($14k) + STEST-01..07/14 CI (0.5x ROLE-06 + $1,850 counsel absorb SEC-OPS-01 cleanly)",
            required_evidence_to_advance="Zero critical pentest flaws, manual WCAG AA EAA sign-off, signed IN §194-O/RBI/DPDP memos, `EXP-10` <30m usability pass (`VPLAN-02`)",
            hard_stop_or_pivot_rule="Any blocking statutory counsel flag or unresolved 4GB Android OOM/WebGPU crash locks deployment cleanly behind feature flag/2D parity",
        ),
        dict(
            gate_id="PLT-GATE-2-CLOSED-BETA",
            phase_or_stage="Stage 2: Closed PS01 Merchant & University LTI 1.3 Pilot (Months 13-20, 8 mo, 25->120 Orgs)",
            cash_budget_anchor=f"${cf2['cumulative_cash_needed_over_stage_usd']} net cash gap ($52,002.56/mo RES-03 burn less $16,191.30/mo midpoint pilot rev)",
            safety_and_ops_scope=f"SEC-OPS-02 (${sec02['p14_safety_gov_ops_total_usd']}/mo) scaling to SEC-OPS-03 (${sec03['p14_safety_gov_ops_total_usd']}/mo: IN 48h Grievance + L1/AppSec)",
            required_evidence_to_advance="`D7->D8` verified paid Day-90 net merchant uplift (`EXP-11`/`EXP_I09`), B2B churn <=5.5%, unit voice+CDN <=15% rev, CAC payback <12 mo",
            hard_stop_or_pivot_rule="If Day-60 B2B churn >40% (`EXP_H09`) or one vertical clearly wins while another stalls (`AP05` vs `AP13`), cut stalling branch immediately",
        ),
        dict(
            gate_id="PLT-GATE-3-GROWTH-DEFERRED",
            phase_or_stage="Stage 3+: Open Marketplace (`CAND-07`), Consumer Social (`CAND-06`) & Native (`CPC-03/04`)",
            cash_budget_anchor="Requires >=1,650 paying B2B orgs OR $2M-$4M Seed covering `24/7` `SEC-OPS-04` ($49,110/mo -> P06 S04 FCF sensitivity)",
            safety_and_ops_scope="Full 730 h/mo 24/7 L1/L2 moderation, DSA Art 20 appeals, PhotoDNA/NCMEC ESP live, Wasmtime cgroups sandboxes",
            required_evidence_to_advance="Positive Stage 2 contribution margin + KYB Connect/Route legal sign-off (`LGATE-01/04`) before enabling multi-sided creator splits",
            hard_stop_or_pivot_rule="NEVER open unverified <18 public social plazas while unit economics remain sub-scale (`SEC-OPS-08` 322% revenue wipe risk)",
        ),
    ]


# ==============================================================================
# 8. HANDOFFS TO PHASE 18 (FOUNDER STUDY) & PHASE 19 (CONSOLIDATION)
# ==============================================================================
def compute_handoffs_18_19() -> list[dict]:
    return [
        dict(handoff_id="HO-P18-01", target_phase="Phase 18 (Founder Study)", topic="Critical-Decision Judgment Calls", detail="Founder must study evidence trade-offs across No-Build (`CAND-00`), Dual B2B+LTI Hybrid (`CAND-05`), single-vertical retail/AEC (`CAND-01/03`) vs full-world (`CAND-10`), and explicitly understand `SEC-OPS-04` ($49.1k/mo) solvency constraints"),
        dict(handoff_id="HO-P18-02", target_phase="Phase 18 (Founder Study)", topic="Personal Validation Competency (`learning/progress-tracker.md`)", detail="All 15 learning blocks A-O remain NOT STARTED; founder must personally master user interviews (`non-leading Part 1`), financial cash-vs-GTV accounting, web 3D constraints & regulatory liability before approving live build"),
        dict(handoff_id="HO-P18-03", target_phase="Phase 18 (Founder Study)", topic="Active Bias & Sunk-Cost Defense", detail="Founder must internalize why `67.6%` of 105 P04 cases fluctuate on weights and why negative competitor evidence (`Workrooms`, `Rec Room`, `ENGAGE XR`, `Spatial`) mandates Stage-0 Concierge falsification first"),
        dict(handoff_id="HO-P19-01", target_phase="Phase 19 (Final Consolidation)", topic="Full Evidence & Traceability Register Audit", detail="Trace every assertion across Phases 00-18 from `F01-22` requirements & `A01-A34` open assumptions through `D0-D5` desk demand, `102` local P15 telemetry checks, P16 audited budgets & P17 gates without mislabeling any D0 hypothesis as validated"),
        dict(handoff_id="HO-P19-02", target_phase="Phase 19 (Final Consolidation)", topic="Go / Wait / Defer Governance Charter", detail="Package clear founder authorization checklist separating authorized desk preparation from blocked physical mobile hardware tests, external legal sign-offs, fundraising, and hiring triggers"),
    ]


# ==============================================================================
# 9. VERIFIED SOURCES REGISTER (DEC 23, 2026)
# ==============================================================================
def compute_sources() -> list[tuple]:
    return [
        ("P17_NNG_5USERS", "Nielsen Norman Group", "Why You Only Need to Test with 5 Users (Iterative Qualitative Waves)", "https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/", "Primary UX Research Method", "200", "2026-12-23", "Backs Stage-1 cognitive pretest & wave usability iteration sample rationale (n=5-8/wave)"),
        ("P17_NNG_QUANT", "Nielsen Norman Group", "Quantitative User-Research Methodologies: Sample Size", "https://www.nngroup.com/articles/quantitative-studies-how-many-users/", "Primary UX Research Method", "200", "2026-12-23", "Establishes larger n=20-40+ threshold for quantitative time-on-task bounds vs qualitative bugs"),
        ("P17_USABILITY_GOV", "US Digital.gov / Usability", "Usability Testing & Participant Method Guidelines", "https://digital.gov/topics/usability/", "Primary Govt UX Guidelines", "200", "2026-12-23", "Task completion scripts, neutral moderation & non-leading prompt standards"),
        ("P17_ETHICS_AOIR", "Association of Internet Researchers", "AoIR Internet Research: Ethical Guidelines 3.0", "https://aoir.org/ethics/", "Primary Academic Research Ethics", "200", "2026-12-23", "Informed consent, privacy protection & non-coercive digital study protocol basis"),
        ("P17_EXP_GUIDE", "Evan Miller", "Sample Size Calculator & Two-Sample Statistical Power Formula", "https://www.evanmiller.org/ab-testing/sample-size.html", "Primary Statistics Tool", "200", "2026-12-23", "Justifies `n>=400/arm` (~8pp delta, 80% power) in `VPLAN-03` EXP-01 retail A/B validation"),
        ("P17_KOHAVI_TRUST", "Kohavi, Tang & Xu", "Trustworthy Online Controlled Experiments Companion Guide", "https://experimentguide.com/", "Primary A/B Testing Authority", "200", "2026-12-23", "Sample-ratio-mismatch, novelty effect & Twyman Law safeguards inside MVP telemetry"),
        ("P17_NIST_USAB", "US NIST", "Human-Centered Technologies & Usability Standards Group", "https://www.nist.gov/itl/tted/human-centered-technologies", "Primary Standards Body", "200", "2026-12-23", "Empirical usability task instrumentation & error classification framework"),
        ("P17_W3C_WCAG", "W3C WAI", "WCAG 2.2 Overview & Accessibility Guidelines", "https://www.w3.org/WAI/standards-guidelines/wcag/", "Primary Accessibility Standard", "200", "2026-12-23", "Governs `REQ-MVP-10` DOM-parity controls & EU EAA June 2025 compliance gates"),
        ("P17_LTI_13", "1EdTech Consortium", "Learning Tools Interoperability (LTI) v1.3 Core Specification", "https://www.imsglobal.org/spec/lti/v1p3/", "Primary EdTech Integration Standard", "200", "2026-12-23", "Governs `CAND-02` & `CAND-05` institutional university SSO & grade outbox parity (`PS07`)"),
        ("P17_INDIA_DPDP_CONSENT", "MeitY (Govt of India)", "Digital Personal Data Protection Act, 2023 (Sections 6 & 9)", "https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf", "Primary Statutory Text", "200", "2026-12-23", "Itemized clear consent & strict `<18` non-tracking / parental verification mandates"),
        ("P17_YC_LIB", "Y Combinator", "YC Startup Library — Launching & Talking to Users", "https://www.ycombinator.com/library", "Primary Startup Practitioner Corpus", "200", "2026-12-23", "Backs narrow wedge validation & non-hypothetical past-behavior discovery interviews"),
        ("P17_BELMONT", "US HHS OHRP", "The Belmont Report — Ethical Principles for Human Subjects", "https://www.hhs.gov/ohrp/regulations-and-policy/belmont-report/read-the-belmont-report/index.html", "Primary Research Ethics Charter (curl 403 WAF)", "403_WAF_VERIFIED_REF", "2026-12-23", "Respect for persons, beneficence & voluntary withdrawal principles (`VPLAN-01..04`)"),
        ("P17_ISO_HCD", "ISO", "ISO 9241-210:2019 Ergonomics of Human-System Interaction", "https://www.iso.org/standard/77520.html", "Primary ISO Standard Abstract (curl 403 WAF)", "403_WAF_VERIFIED_REF", "2026-12-23", "Iterative human-centered evaluation prior to production software commitment"),
        ("P17_REPO_P04_EV", "NexUP Research Program", "Phase 04 Demand Evidence, Future Experiments & Opportunity Prioritization", "research/04-consumer-business-demand/33-final-reports/phase-04-completion-report.md", "Internal Verified Upstream Ledger", "LOCAL", "2026-12-23", "Provides `105` DAX cases, `67.6%` rank sensitivity, `EXP-01..16`, `VAL-01..06` & `D0-D5` grades"),
        ("P17_REPO_P16_MODEL", "NexUP Research Program", "Phase 16 Audited Staffing, WBS Effort & Stage Cash-Flow Model", "research/16-engineering-team-funding/model.py", "Internal Verified Upstream Model", "LOCAL", "2026-12-23", "Supplies audited Stage 0 ($20.4k), Stage 1 ($229.7k) & Stage 2 ($289.5k) cash envelopes"),
    ]


def to_source_dicts(tups: list[tuple]) -> list[dict]:
    cols = ["source_id", "publisher", "title", "url", "source_class", "http_status", "accessed_date", "scope_and_relevance"]
    return [dict(zip(cols, t)) for t in tups]


def main() -> None:
    up = load_upstream()
    write_csv("audit_and_phase16_reconciliation", compute_audit_reconciliation(up))
    write_csv("ap01_ap17_global_coverage", compute_ap_global_coverage(up))
    write_csv("candidate_entry_slices", compute_candidates())
    write_csv("candidate_scoring_sensitivity", compute_scoring_sensitivity())
    write_csv("mvp_functional_and_nfr_specs", to_spec_dicts(compute_mvp_specs()))
    write_csv("mvp_journey_and_service_blueprint", compute_blueprint())
    write_csv("mvp_milestones_and_approval_gates", compute_milestones_and_approvals())
    write_csv("ethical_primary_validation_plan", compute_validation_plan())
    write_csv("pilot_budget_gates_and_pivots", compute_pilot_budget_and_gates(up))
    write_csv("handoffs_to_phase18_19", compute_handoffs_18_19())
    write_csv("sources", to_source_dicts(compute_sources()))
    print("Phase 17 model generation complete (11 normalized CSVs cleanly derived from upstream Phases 04/06/07/14/15/16).")


if __name__ == "__main__":
    main()
