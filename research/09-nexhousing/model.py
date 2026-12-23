#!/usr/bin/env python3
"""
Phase 09 Corrected Reproducible Occupancy, Space Hosting & Property Economics Model.
Applies all mandatory Phase 09 corrections ahead of Phase 10:
  1. Explicitly computes optional 5% server GPU fallback cost inside HS05 (previously 0).
  2. Fixes SW-FREE-RATIO-5X..250X free-home subsidy records cleanly without mixing comparator
     revenues, missing revenues, and operating margins across shared columns.
  3. Separates registered properties, paying tenants, vacant/dormant counts, monthly visits,
     simultaneous active occupancy, churn %, renewal %, and CAC replacement costs.
  4. Models realistic operational workloads: storage+multi-region recovery backup, SQLite/DB ops,
     stateful orchestration compute, optional/dedicated GPU fallback, asset+multiplayer delta
     bandwidth, WebRTC spatial voice relays, and background jobs/monitoring/security.
  5. Distinguishes Infra Expenses -> Gross Contribution -> Operating Profit (EBITDA) -> Cash Flow (FCF).
  6. Reconciles HS03/HS05/HS11 cleanly against Phase 06 company scenarios (S04/S13/S11) without
     double-counting shared corporate R&D/G&A or omitting property/support workloads.

All monetary values USD unless explicitly labeled. Strictly D0 HYPOTHETICAL (UNVALIDATED).
"""
import csv
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data'
P06_SCENARIOS = BASE.parent / '06-business-model-financial-research' / 'data' / 'company_scenarios.csv'

# Verified external tariffs (Phase 06 TF01-TF15 & Phase 09 NH02, NH12-NH18)
R2_GB_MONTH_USD = 0.0185          # Phase 06 TF04 ($0 egress storage benchmark)
RECOVERY_REPLICATION_MULT = 1.50  # Primary snapshot + regional PITR recovery backup overhead
CDN_US_GB_USD = 0.085             # Phase 06 TF05 (CloudFront US/EU egress)
CDN_IN_GB_USD = 0.109             # Phase 06 TF05 (CloudFront India egress)
DO_MEM_GB = 0.125                 # NH13 Footnote 5 (128 MB billed memory allocation)
DO_DUR_MILLION_GBS_USD = 12.50    # NH13 ($12.50/M GB-s active unhibernated duration >400k)
DO_REQ_MILLION_USD = 0.15         # NH13 ($0.15/M requests >1M)
DO_SQLITE_GB_MO_USD = 0.20        # NH13 ($0.20/GB-mo stored SQLite)
DO_SQLITE_WRITE_M_USD = 1.00      # NH13 ($1.00/M row writes >50M)
AWS_L4_US_HR_USD = 0.805          # Phase 06 TF01 / NH18
AWS_L4_IN_HR_USD = 0.9664         # Phase 06 TF02 / NH18
VOICE_SFU_USER_MIN_USD = 0.0008   # Conservative WebRTC SFU voice benchmark (TF06 LiveKit class)
STRIPE_DISPUTE_USD = 15.0         # Phase 06 TF08 ($15/chargeback fee)
EFFECTIVE_TAX_RATE = 0.22         # Corporate cash tax parity with Phase 06 model.py


def read_csv(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write_csv(name, rows):
    path = DATA / f'{name}.csv'
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()})


# ==============================================================================
# PART 1: 12 CORRECTED NEXHOUSING OCCUPANCY & WORKLOAD SCENARIOS (D0)
# ==============================================================================
HOUSING_SCENARIO_SPECS = [
    dict(
        id='HS01',
        name='Free Personal Spaces (100k Homes - Elastic Hibernated)',
        category='Free Personal Spaces',
        rendering_state='Client-Rendered + Hibernated State Store',
        registered_spaces=100000,
        paying_tenants=0,
        active_spaces_mo=8500,
        avg_active_hrs_per_active_space_mo=16.0,
        avg_sim_occupants=1.6,
        avg_visits_per_active_space_mo=14.0,
        voice_participation_share=0.45,
        monthly_fee_usd=0.0,
        avg_snapshot_gb_per_reg_space=0.035,
        avg_monthly_egress_gb_per_active_space=0.35,
        sync_mb_per_user_hr=18.0,
        gpu_fallback_share=0.0,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.0,
        proc_fee_pct=0.0,
        monthly_churn_pct=0.08,
        assumed_cac_usd=0.0,
        support_per_reg_space_usd=0.004,
        support_per_active_space_usd=0.05,
        housing_direct_opex_mo=12000.0,
        alloc_corp_overhead_mo=18000.0,
        note='D0: 100k registered free homes (8.5k active in month); cold R2 + provisional hibernated wake vs HS02 bleed'
    ),
    dict(
        id='HS02',
        name='Free Personal Spaces (100k Homes - Unhibernated 24/7 Memory Anti-Pattern)',
        category='Free Personal Spaces (Anti-Pattern)',
        rendering_state='Always-On 24/7 Warm Memory State (Non-Hibernated)',
        registered_spaces=100000,
        paying_tenants=0,
        active_spaces_mo=8500,
        avg_active_hrs_per_active_space_mo=16.0,
        avg_sim_occupants=1.6,
        avg_visits_per_active_space_mo=14.0,
        voice_participation_share=0.45,
        monthly_fee_usd=0.0,
        avg_snapshot_gb_per_reg_space=0.035,
        avg_monthly_egress_gb_per_active_space=0.35,
        sync_mb_per_user_hr=18.0,
        gpu_fallback_share=0.0,
        uses_24x7_memory=True,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.0,
        proc_fee_pct=0.0,
        monthly_churn_pct=0.08,
        assumed_cac_usd=0.0,
        support_per_reg_space_usd=0.004,
        support_per_active_space_usd=0.05,
        housing_direct_opex_mo=12000.0,
        alloc_corp_overhead_mo=18000.0,
        note='NH13 anti-pattern proof: holding 100k empty rooms in 128 MB RAM 720h/mo burns >$404k/mo even when 91.5% vacant'
    ),
    dict(
        id='HS03',
        name='Commercial Stores & Malls (Low 15% Active Utilization - Hibernated Client-First)',
        category='Commercial Tenancy (Low Occ Elastic)',
        rendering_state='Client-Rendered + Provisional Hibernated Wake',
        registered_spaces=1550,
        paying_tenants=1550,
        active_spaces_mo=233,
        avg_active_hrs_per_active_space_mo=120.0,
        avg_sim_occupants=2.2,
        avg_visits_per_active_space_mo=180.0,
        voice_participation_share=0.20,
        monthly_fee_usd=55.45,
        avg_snapshot_gb_per_reg_space=0.15,
        avg_monthly_egress_gb_per_active_space=2.80,
        sync_mb_per_user_hr=22.0,
        gpu_fallback_share=0.0,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.02,
        proc_fee_pct=0.029,
        monthly_churn_pct=0.04,
        assumed_cac_usd=180.0,
        support_per_reg_space_usd=2.50,
        support_per_active_space_usd=4.50,
        housing_direct_opex_mo=32000.0,
        alloc_corp_overhead_mo=48000.0,
        note='1500 shops + 50 malls paying avg $55.45; only 233 simultaneously busy (85% quiet/hibernated); reconciles against P06 S04'
    ),
    dict(
        id='HS04',
        name='Commercial Stores & Malls (Low 15% Occupancy - Dedicated 24/7 GPU Server)',
        category='Commercial Tenancy (Always-On GPU Shock)',
        rendering_state='Always-On L4 GPU Instance Per Registered Space',
        registered_spaces=1550,
        paying_tenants=1550,
        active_spaces_mo=233,
        avg_active_hrs_per_active_space_mo=120.0,
        avg_sim_occupants=2.2,
        avg_visits_per_active_space_mo=180.0,
        voice_participation_share=0.20,
        monthly_fee_usd=55.45,
        avg_snapshot_gb_per_reg_space=0.35,
        avg_monthly_egress_gb_per_active_space=14.0,
        sync_mb_per_user_hr=540.0,
        gpu_fallback_share=1.0,
        uses_24x7_memory=True,
        uses_always_on_gpu_per_reg_space=True,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.02,
        proc_fee_pct=0.029,
        monthly_churn_pct=0.04,
        assumed_cac_usd=180.0,
        support_per_reg_space_usd=4.00,
        support_per_active_space_usd=6.00,
        housing_direct_opex_mo=42000.0,
        alloc_corp_overhead_mo=48000.0,
        note='Always-on dedicated L4 GPU per registered space + video egress regardless of 15% traffic burns >$900k/mo (P06 S08 parity)'
    ),
    dict(
        id='HS05',
        name='Commercial Growth Scale (60% Active Utilization - 5% GPU Fallback Priced In)',
        category='Commercial Growth Scale',
        rendering_state='Client-Rendered (95%) + Measured 5% Optional GPU Fallback',
        registered_spaces=8180,
        paying_tenants=8180,
        active_spaces_mo=4908,
        avg_active_hrs_per_active_space_mo=155.0,
        avg_sim_occupants=2.8,
        avg_visits_per_active_space_mo=320.0,
        voice_participation_share=0.22,
        monthly_fee_usd=82.20,
        avg_snapshot_gb_per_reg_space=0.20,
        avg_monthly_egress_gb_per_active_space=2.0,
        sync_mb_per_user_hr=24.0,
        gpu_fallback_share=0.05,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.015,
        proc_fee_pct=0.026,
        monthly_churn_pct=0.04,
        assumed_cac_usd=210.0,
        support_per_reg_space_usd=2.20,
        support_per_active_space_usd=3.20,
        housing_direct_opex_mo=145000.0,
        alloc_corp_overhead_mo=295000.0,
        note='CORRECTION APPLIED: explicitly prices 5% GPU fallback sessions ($42.9k GPU + SFU + sync + CAC + $295k corp OpEx alloc vs P06 S13)'
    ),
    dict(
        id='HS06',
        name='Multi-Tenant Mall Marketplace (200 Operators / 35% Vacant Sub-Booths)',
        category='Multi-Tenant Mall Operations',
        rendering_state='Client-Rendered Shared Mall Commons + Instanced Booths',
        registered_spaces=200,
        paying_tenants=200,
        active_spaces_mo=130,
        avg_active_hrs_per_active_space_mo=210.0,
        avg_sim_occupants=14.0,
        avg_visits_per_active_space_mo=1400.0,
        voice_participation_share=0.25,
        monthly_fee_usd=199.0,
        avg_snapshot_gb_per_reg_space=0.80,
        avg_monthly_egress_gb_per_active_space=6.5,
        sync_mb_per_user_hr=28.0,
        gpu_fallback_share=0.02,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.03,
        proc_fee_pct=0.029,
        monthly_churn_pct=0.05,
        assumed_cac_usd=350.0,
        support_per_reg_space_usd=8.0,
        support_per_active_space_usd=10.0,
        housing_direct_opex_mo=24000.0,
        alloc_corp_overhead_mo=22000.0,
        note='200 mall operators @ $199/mo (E10 comparator); includes real mall voice/crowd bandwidth + operator churn replacement'
    ),
    dict(
        id='HS07',
        name='Institutional Campuses & Labs (Seasonal 8-Mo Active / 4-Mo Cold Archive)',
        category='Institutional & Education',
        rendering_state='Dormant Semester Snapshots + Active Lab Windows',
        registered_spaces=1500,
        paying_tenants=1500,
        active_spaces_mo=750,
        avg_active_hrs_per_active_space_mo=84.0,
        avg_sim_occupants=8.5,
        avg_visits_per_active_space_mo=420.0,
        voice_participation_share=0.60,
        monthly_fee_usd=90.0,
        avg_snapshot_gb_per_reg_space=0.60,
        avg_monthly_egress_gb_per_active_space=1.80,
        sync_mb_per_user_hr=20.0,
        gpu_fallback_share=0.02,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.005,
        proc_fee_pct=0.02,
        monthly_churn_pct=0.015,
        assumed_cac_usd=600.0,
        support_per_reg_space_usd=3.50,
        support_per_active_space_usd=5.00,
        housing_direct_opex_mo=48000.0,
        alloc_corp_overhead_mo=45000.0,
        note='60 universities x 25 rooms averaged across 8 active & 4 break months; includes heavy 60% instructor/student WebRTC voice load'
    ),
    dict(
        id='HS08',
        name='Scheduled Event Venues (500 Venues - Elastic 12 hrs/mo Burst Shards)',
        category='Event Venues (Elastic Burst)',
        rendering_state='Cold Storage + Event-Only Instance & WebRTC SFU Burst',
        registered_spaces=500,
        paying_tenants=500,
        active_spaces_mo=400,
        avg_active_hrs_per_active_space_mo=15.0,
        avg_sim_occupants=65.0,
        avg_visits_per_active_space_mo=520.0,
        voice_participation_share=0.35,
        monthly_fee_usd=65.0,
        avg_snapshot_gb_per_reg_space=0.45,
        avg_monthly_egress_gb_per_active_space=4.50,
        sync_mb_per_user_hr=30.0,
        gpu_fallback_share=0.0,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.025,
        proc_fee_pct=0.029,
        monthly_churn_pct=0.06,
        assumed_cac_usd=160.0,
        support_per_reg_space_usd=3.00,
        support_per_active_space_usd=4.00,
        housing_direct_opex_mo=18000.0,
        alloc_corp_overhead_mo=18000.0,
        note='Elastic event-only provisioning avoids 98% idle compute while pricing 65-occupant voice/sync fanout bursts realistically'
    ),
    dict(
        id='HS09',
        name='Enterprise Virtual Workplaces (800 Orgs @ Gather $12/seat Ceiling Test)',
        category='Enterprise Offices',
        rendering_state='Client-Rendered SSO Office + Voice Mesh',
        registered_spaces=800,
        paying_tenants=800,
        active_spaces_mo=440,
        avg_active_hrs_per_active_space_mo=200.0,
        avg_sim_occupants=6.0,
        avg_visits_per_active_space_mo=600.0,
        voice_participation_share=0.80,
        monthly_fee_usd=120.0,
        avg_snapshot_gb_per_reg_space=0.30,
        avg_monthly_egress_gb_per_active_space=2.50,
        sync_mb_per_user_hr=22.0,
        gpu_fallback_share=0.02,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.008,
        proc_fee_pct=0.028,
        monthly_churn_pct=0.025,
        assumed_cac_usd=750.0,
        support_per_reg_space_usd=6.00,
        support_per_active_space_usd=7.00,
        housing_direct_opex_mo=65000.0,
        alloc_corp_overhead_mo=58000.0,
        note='10-seat enterprise orgs @ $120/mo; heavy 80% voice load + $750 CAC & SOC2 enterprise support push operating EBITDA negative sub-scale'
    ),
    dict(
        id='HS10',
        name='Property Disputes, Unclear Exit & Refund Escalation Stress (15% Disputes)',
        category='Disputes & Governance Stress',
        rendering_state='Client-Rendered + Manual Legal Hold / Escalation',
        registered_spaces=1550,
        paying_tenants=1550,
        active_spaces_mo=620,
        avg_active_hrs_per_active_space_mo=75.0,
        avg_sim_occupants=2.0,
        avg_visits_per_active_space_mo=140.0,
        voice_participation_share=0.20,
        monthly_fee_usd=55.45,
        avg_snapshot_gb_per_reg_space=0.25,
        avg_monthly_egress_gb_per_active_space=2.0,
        sync_mb_per_user_hr=22.0,
        gpu_fallback_share=0.0,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.15,
        proc_fee_pct=0.038,
        monthly_churn_pct=0.08,
        assumed_cac_usd=180.0,
        support_per_reg_space_usd=12.50,
        support_per_active_space_usd=8.00,
        housing_direct_opex_mo=48000.0,
        alloc_corp_overhead_mo=48000.0,
        note='15% space disputes + 8% churn escalates payment chargebacks, triage CS & replacement CAC, driving deeply negative EBITDA/FCF'
    ),
    dict(
        id='HS11',
        name='India Localized SME & Coaching Rooms (PPP ₹799/$9.40 Booths - Client-First)',
        category='India Localized Property',
        rendering_state='Ultra-Light <25MB Browser Client + Cold SQLite',
        registered_spaces=2750,
        paying_tenants=2750,
        active_spaces_mo=1375,
        avg_active_hrs_per_active_space_mo=72.0,
        avg_sim_occupants=2.4,
        avg_visits_per_active_space_mo=220.0,
        voice_participation_share=0.30,
        monthly_fee_usd=11.75,
        avg_snapshot_gb_per_reg_space=0.06,
        avg_monthly_egress_gb_per_active_space=0.60,
        sync_mb_per_user_hr=12.0,
        gpu_fallback_share=0.0,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_IN_HR_USD,
        cdn_rate_gb=CDN_IN_GB_USD,
        dispute_rate_pct=0.025,
        proc_fee_pct=0.0236,
        monthly_churn_pct=0.06,
        assumed_cac_usd=35.0,
        support_per_reg_space_usd=0.80,
        support_per_active_space_usd=0.90,
        housing_direct_opex_mo=21000.0,
        alloc_corp_overhead_mo=32000.0,
        note='India PPP (₹799 SMB + ₹2999 coaching); India +28% CDN ($0.109/GB) & Razorpay 2.36% PA rate -> negative operating EBITDA at 2.75k spaces'
    ),
    dict(
        id='HS12',
        name='Shutdown & Mass Tenant Asset Export Contingency (Zero-Egress R2 vs CDN)',
        category='Shutdown / Export Contingency',
        rendering_state='Dormant Bulk ZIP/glTF Archival Export Window',
        registered_spaces=2000,
        paying_tenants=0,
        active_spaces_mo=2000,
        avg_active_hrs_per_active_space_mo=2.0,
        avg_sim_occupants=1.0,
        avg_visits_per_active_space_mo=2.0,
        voice_participation_share=0.0,
        monthly_fee_usd=0.0,
        avg_snapshot_gb_per_reg_space=0.50,
        avg_monthly_egress_gb_per_active_space=0.50,
        sync_mb_per_user_hr=2.0,
        gpu_fallback_share=0.0,
        uses_24x7_memory=False,
        uses_always_on_gpu_per_reg_space=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.05,
        proc_fee_pct=0.0,
        monthly_churn_pct=0.0,
        assumed_cac_usd=0.0,
        support_per_reg_space_usd=2.25,
        support_per_active_space_usd=0.0,
        housing_direct_opex_mo=18000.0,
        alloc_corp_overhead_mo=15000.0,
        note='30-day bulk export contingency of 1000 GB cumulative user archives; Day-1 wind-down reserve requirement before shutdown'
    ),
]


def eval_housing_scenario(s):
    reg = s['registered_spaces']
    tenants = s['paying_tenants']
    act = s['active_spaces_mo']
    vacant = reg - act
    vacancy_pct = (vacant / reg * 100.0) if reg > 0 else 0.0
    rev_m = tenants * s['monthly_fee_usd']

    total_space_active_hrs = act * s['avg_active_hrs_per_active_space_mo']
    total_user_active_hrs = total_space_active_hrs * s['avg_sim_occupants']
    monthly_visits = act * s['avg_visits_per_active_space_mo']

    # 1. Storage & Multi-Region Recovery Backup
    storage_and_recovery_usd = reg * s['avg_snapshot_gb_per_reg_space'] * R2_GB_MONTH_USD * RECOVERY_REPLICATION_MULT

    # 2. Database Storage & Read/Write Operations (DO SQLite benchmark rates NH13)
    sqlite_gb_total = max(0.0, reg * 0.005 - 5.0)
    db_writes_m = (monthly_visits * 6.0 + tenants * 25.0) / 1e6
    db_ops_usd = (sqlite_gb_total * DO_SQLITE_GB_MO_USD) + (max(0.0, db_writes_m - 50.0) * DO_SQLITE_WRITE_M_USD)

    # 3. Stateful Room Orchestration Compute (Hibernated active hours vs 24/7 unhibernated warm RAM)
    billed_hrs = (reg * 720.0) if s['uses_24x7_memory'] else total_space_active_hrs
    gb_sec = billed_hrs * 3600.0 * DO_MEM_GB
    billable_gb_sec = max(0.0, gb_sec - 400000.0)
    req_m = (total_user_active_hrs * 180.0 + monthly_visits * 4.0) / 1e6
    billable_req_m = max(0.0, req_m - 1.0)
    stateful_compute_usd = 5.0 + (billable_gb_sec / 1e6) * DO_DUR_MILLION_GBS_USD + billable_req_m * DO_REQ_MILLION_USD

    # 4. GPU Fallback / Always-On Streaming Compute (EXPLICIT on HS05 5% AND HS04 100%)
    if s['uses_always_on_gpu_per_reg_space']:
        gpu_hrs = reg * 720.0
    else:
        gpu_streamed_user_hrs = total_user_active_hrs * s['gpu_fallback_share']
        gpu_hrs = gpu_streamed_user_hrs / 2.0  # 2 users/L4 GPU parity with Phase 06 TF01
    gpu_fallback_usd = gpu_hrs * s['gpu_rate_hr']

    # 5. Asset Delivery + Multiplayer Delta Synchronization Bandwidth
    asset_gb = act * s['avg_monthly_egress_gb_per_active_space']
    sync_gb = (total_user_active_hrs * s['sync_mb_per_user_hr']) / 1024.0
    asset_and_sync_bw_usd = (asset_gb + sync_gb) * s['cdn_rate_gb']

    # 6. WebRTC Voice Communication (LiveKit/SFU audio benchmark)
    voice_user_mins = total_user_active_hrs * 60.0 * s['voice_participation_share']
    voice_media_usd = voice_user_mins * VOICE_SFU_USER_MIN_USD

    # 7. Background Jobs, Monitoring, Telemetry & Security/WAF Operations
    jobs_monitoring_sec_usd = (reg * 0.003) + (act * 0.12) + 0.03 * (stateful_compute_usd + asset_and_sync_bw_usd + voice_media_usd)

    total_infra_usd = (
        storage_and_recovery_usd
        + db_ops_usd
        + stateful_compute_usd
        + gpu_fallback_usd
        + asset_and_sync_bw_usd
        + voice_media_usd
        + jobs_monitoring_sec_usd
    )

    # Variable commercial/support/churn replacement costs
    disputes_count = tenants * s['dispute_rate_pct']
    refund_fee_leak_usd = rev_m * s['dispute_rate_pct'] * 0.50
    proc_dispute_usd = (rev_m * s['proc_fee_pct']) + (disputes_count * STRIPE_DISPUTE_USD) + refund_fee_leak_usd
    support_mod_usd = (reg * s['support_per_reg_space_usd']) + (act * s['support_per_active_space_usd'])
    churn_repl_cac_usd = tenants * s['monthly_churn_pct'] * s['assumed_cac_usd']

    # Accounting waterfall: Infra -> Gross Contribution -> Operating Profit (EBITDA) -> Actual Cash Flow (FCF)
    total_var_cost_usd = total_infra_usd + proc_dispute_usd + support_mod_usd + churn_repl_cac_usd
    gross_contrib_usd = rev_m - total_var_cost_usd
    gm_pct = (gross_contrib_usd / rev_m * 100.0) if rev_m > 0 else 0.0

    total_opex_usd = s['housing_direct_opex_mo'] + s['alloc_corp_overhead_mo']
    operating_profit_ebitda_usd = gross_contrib_usd - total_opex_usd
    ebitda_margin_pct = (operating_profit_ebitda_usd / rev_m * 100.0) if rev_m > 0 else 0.0

    capex_usd = 200.0 if rev_m == 0.0 else max(600.0, round(s['housing_direct_opex_mo'] * 0.04, 2))
    est_cash_tax_usd = max(0.0, operating_profit_ebitda_usd - capex_usd) * EFFECTIVE_TAX_RATE
    operating_cash_flow_usd = operating_profit_ebitda_usd - est_cash_tax_usd
    actual_free_cash_flow_usd = operating_cash_flow_usd - capex_usd

    infra_per_reg_usd = total_infra_usd / reg if reg else 0.0
    infra_pct_of_rev = (total_infra_usd / rev_m * 100.0) if rev_m > 0 else 0.0

    # Unit contribution & break-even paid tenants required to cover total housing + allocated corporate OpEx
    unit_contrib_per_tenant = gross_contrib_usd / tenants if tenants else 0.0
    be_tenants = math.ceil(total_opex_usd / unit_contrib_per_tenant - 1e-10) if unit_contrib_per_tenant > 0 else 'UNVIABLE_NEGATIVE_UNIT_CONTRIB'

    assert math.isclose(gross_contrib_usd, rev_m - total_var_cost_usd, abs_tol=1e-5)
    assert math.isclose(operating_profit_ebitda_usd, gross_contrib_usd - total_opex_usd, abs_tol=1e-5)
    assert math.isclose(actual_free_cash_flow_usd, operating_profit_ebitda_usd - est_cash_tax_usd - capex_usd, abs_tol=1e-5)

    return {
        'scenario_id': s['id'],
        'scenario_name': s['name'],
        'category': s['category'],
        'rendering_state': s['rendering_state'],
        'registered_spaces': reg,
        'paying_tenants': tenants,
        'active_spaces_mo': act,
        'vacant_or_dormant_spaces': vacant,
        'vacancy_pct': vacancy_pct,
        'monthly_visits_total': monthly_visits,
        'avg_simultaneous_occupants': s['avg_sim_occupants'],
        'monthly_churn_pct': s['monthly_churn_pct'] * 100.0,
        'implied_renewal_pct': (1.0 - s['monthly_churn_pct']) * 100.0,
        'assumed_monthly_fee_usd': s['monthly_fee_usd'],
        'recognized_housing_rev_usd': rev_m,
        'storage_and_recovery_usd': storage_and_recovery_usd,
        'db_ops_usd': db_ops_usd,
        'stateful_compute_usd': stateful_compute_usd,
        'gpu_fallback_usd': gpu_fallback_usd,
        'asset_and_sync_bw_usd': asset_and_sync_bw_usd,
        'voice_media_usd': voice_media_usd,
        'jobs_monitoring_sec_usd': jobs_monitoring_sec_usd,
        'total_infra_usd': total_infra_usd,
        'infra_per_reg_space_usd': infra_per_reg_usd,
        'infra_pct_of_rev': infra_pct_of_rev,
        'payment_dispute_usd': proc_dispute_usd,
        'support_mod_usd': support_mod_usd,
        'churn_repl_cac_usd': churn_repl_cac_usd,
        'gross_contrib_usd': gross_contrib_usd,
        'gross_margin_pct': gm_pct,
        'housing_direct_opex_usd': s['housing_direct_opex_mo'],
        'alloc_corp_overhead_usd': s['alloc_corp_overhead_mo'],
        'operating_profit_ebitda_usd': operating_profit_ebitda_usd,
        'ebitda_margin_pct': ebitda_margin_pct,
        'capex_usd': capex_usd,
        'est_cash_tax_usd': est_cash_tax_usd,
        'operating_cash_flow_usd': operating_cash_flow_usd,
        'actual_free_cash_flow_usd': actual_free_cash_flow_usd,
        'breakeven_paying_tenants': be_tenants,
        'epistemic_status': 'D0 HYPOTHETICAL (PROVISIONAL WORKLOAD TARGETS)',
        'note': s['note']
    }


def compute_housing_scenarios():
    return [eval_housing_scenario(s) for s in HOUSING_SCENARIO_SPECS]


# ==============================================================================
# PART 2: CLEAN UN-OVERLOADED SENSITIVITY & PHASE 06 RECONCILIATION
# ==============================================================================
def compute_occupancy_sensitivity():
    rows = []
    hs03 = next(s for s in HOUSING_SCENARIO_SPECS if s['id'] == 'HS03')

    # Sweep 1: Active Utilization % vs Visitor Activity (Hibernated HS03 Base)
    for util, hrs, sim in ((0.05, 40.0, 1.5), (0.15, 120.0, 2.2), (0.35, 140.0, 2.5), (0.60, 160.0, 2.8), (0.90, 200.0, 3.2)):
        act_cnt = round(1550 * util)
        mod = {**hs03, 'active_spaces_mo': act_cnt, 'avg_active_hrs_per_active_space_mo': hrs, 'avg_sim_occupants': sim}
        res = eval_housing_scenario(mod)
        rows.append({
            'sweep_id': f'SW-HIB-{int(util*100)}',
            'dimension': 'Hibernated Commercial Active Occupancy & Load Sweep (HS03 Base)',
            'param_setting': f'{int(util*100)}% active ({act_cnt}/1550 spaces, {sim} sim users)',
            'standalone_rev_usd': res['recognized_housing_rev_usd'],
            'hibernated_infra_usd': res['total_infra_usd'],
            'non_hibernated_comparator_infra_usd': 'N/A (Single Hibernated Run)',
            'var_non_infra_costs_usd': res['payment_dispute_usd'] + res['support_mod_usd'] + res['churn_repl_cac_usd'],
            'gross_contrib_usd': res['gross_contrib_usd'],
            'operating_profit_ebitda_usd': res['operating_profit_ebitda_usd'],
            'actual_free_cash_flow_usd': res['actual_free_cash_flow_usd'],
            'notes': f"Infra/Rev={res['infra_pct_of_rev']:.2f}%; BE={res['breakeven_paying_tenants']} tenants"
        })

    # Sweep 2: CLEAN UNMIXED Free Personal Home Subsidy Comparison (per 1,550 paid B2B spaces)
    # Reports strictly the incremental standalone cost of X:1 free homes WITHOUT contaminating HS03 revenue!
    hs01_base = next(s for s in HOUSING_SCENARIO_SPECS if s['id'] == 'HS01')
    hs02_base = next(s for s in HOUSING_SCENARIO_SPECS if s['id'] == 'HS02')
    for ratio in (5, 25, 100, 250):
        free_reg = 1550 * ratio
        free_act = round(free_reg * 0.085)
        hib = eval_housing_scenario({**hs01_base, 'registered_spaces': free_reg, 'active_spaces_mo': free_act, 'housing_direct_opex_mo': 0.0, 'alloc_corp_overhead_mo': 0.0})
        warm = eval_housing_scenario({**hs02_base, 'registered_spaces': free_reg, 'active_spaces_mo': free_act, 'housing_direct_opex_mo': 0.0, 'alloc_corp_overhead_mo': 0.0})
        hib_var = hib['total_infra_usd'] + hib['support_mod_usd']
        subsidy_share_of_hs03 = (hib_var / 85947.50) * 100.0
        rows.append({
            'sweep_id': f'SW-FREE-RATIO-{ratio}X',
            'dimension': 'Standalone Free Home Cohort Subsidy Burden (Zero Standalone Revenue; No Revenue Mixing)',
            'param_setting': f'{ratio}:1 ratio ({free_reg:,} free reg / {free_act:,} active)',
            'standalone_rev_usd': 0.0,
            'hibernated_infra_usd': hib['total_infra_usd'],
            'non_hibernated_comparator_infra_usd': round(warm['total_infra_usd'], 4),
            'var_non_infra_costs_usd': hib['support_mod_usd'],
            'gross_contrib_usd': -hib_var,
            'operating_profit_ebitda_usd': -hib_var,
            'actual_free_cash_flow_usd': -(hib_var + 200.0),
            'notes': f"Hibernated total variable subsidy=${hib_var:,.2f}/mo ({subsidy_share_of_hs03:.2f}% of $85.9k HS03 ref rev) vs 24/7 warm memory=${warm['total_infra_usd']:,.2f}/mo"
        })

    # Sweep 3: Third-party 20-Booth Mall Operator P&L vs Vacancy (Operator entity economics, not NexUP HQ)
    for vacancy_pct in (0.10, 0.25, 0.40, 0.60, 0.75):
        booths_total = 20
        occupied = booths_total * (1.0 - vacancy_pct)
        gross_rent = occupied * 35.0
        nexup_comm = gross_rent * 0.15
        operator_var = nexup_comm + (booths_total * 2.0)
        operator_gross = gross_rent - operator_var
        operator_ebitda = operator_gross - 199.0  # $199/mo mall host subscription
        rows.append({
            'sweep_id': f'SW-MALL-VAC-{int(vacancy_pct*100)}',
            'dimension': 'Third-Party 20-Booth Mall Operator Entity Economics (@$35/booth, 15% comm, $199 host fee)',
            'param_setting': f'{int(vacancy_pct*100)}% vacant ({occupied:.0f}/20 occupied)',
            'standalone_rev_usd': gross_rent,
            'hibernated_infra_usd': 199.0,
            'non_hibernated_comparator_infra_usd': 'N/A (Operator P&L)',
            'var_non_infra_costs_usd': operator_var,
            'gross_contrib_usd': operator_gross,
            'operating_profit_ebitda_usd': operator_ebitda,
            'actual_free_cash_flow_usd': operator_ebitda,
            'notes': 'Operator breaks even on $199 host + $40 maint at ~9 occupied booths (45% occ) BEFORE moderation/curation labor'
        })

    # Sweep 4: Dispute, Fraud & Refund Stress (HS03 Base)
    for dr in (0.01, 0.05, 0.15):
        mod = {**hs03, 'dispute_rate_pct': dr, 'support_per_reg_space_usd': 2.50 + dr * 50.0}
        res = eval_housing_scenario(mod)
        rows.append({
            'sweep_id': f'SW-DISP-{int(dr*100)}',
            'dimension': 'Commercial Tenancy Contribution & Cash Flow vs Dispute Rate (HS03 Base)',
            'param_setting': f'{int(dr*100)}% space dispute/refund rate',
            'standalone_rev_usd': res['recognized_housing_rev_usd'],
            'hibernated_infra_usd': res['total_infra_usd'],
            'non_hibernated_comparator_infra_usd': 'N/A (Dispute Stress)',
            'var_non_infra_costs_usd': res['payment_dispute_usd'] + res['support_mod_usd'] + res['churn_repl_cac_usd'],
            'gross_contrib_usd': res['gross_contrib_usd'],
            'operating_profit_ebitda_usd': res['operating_profit_ebitda_usd'],
            'actual_free_cash_flow_usd': res['actual_free_cash_flow_usd'],
            'notes': f"BE={res['breakeven_paying_tenants']} tenants to cover total housing+alloc OpEx"
        })

    return rows


def compute_phase06_reconciliation():
    """Explicit programmatic reconciliation comparing HS03/HS05/HS11 to Phase 06 S04/S13/S11."""
    p06 = {r['scenario_id']: r for r in read_csv(P06_SCENARIOS)}
    p09 = {r['scenario_id']: r for r in compute_housing_scenarios()}
    recs = []
    pairs = [
        ('REC-P06-S04', 'HS03', 'S04', 'Growth Cohort (1.5k orgs): HS03 property lease subset ($85.9k of $461.8k total company rev); adds $48k shared corp overhead + $32k direct housing ops; no double-counting against S04 $322k total OpEx'),
        ('REC-P06-S13', 'HS05', 'S13', 'Large Scale (8k orgs + 180 malls): HS05 prices explicit 5% optional GPU fallback ($42.9k GPU inside $76.4k infra) + voice/sync/DB/CAC + $295k corp OpEx alloc vs P06 S13 ($138.8k full-co infra / $2.05M OpEx / $331.8k FCF)'),
        ('REC-P06-S11', 'HS11', 'S11', 'India PPP Cohort: HS11 models sub-scale 2,750 low-ARPU rooms ($32.3k vs $138.2k P06 S11); both confirm negative EBITDA (-$36.8k P09 vs -$44.9k P06) pre-scale'),
    ]
    for rid, h_id, c_id, note in pairs:
        h, c = p09[h_id], p06[c_id]
        recs.append({
            'reconciliation_id': rid,
            'p09_scenario_id': h_id,
            'p06_company_scenario_id': c_id,
            'p09_housing_rev_usd': h['recognized_housing_rev_usd'],
            'p06_company_rev_usd': float(c['recognized_rev_monthly_usd']),
            'housing_rev_share_of_company_pct': h['recognized_housing_rev_usd'] / float(c['recognized_rev_monthly_usd']) * 100.0,
            'p09_housing_infra_usd': h['total_infra_usd'],
            'p06_company_infra_usd': float(c['infra_cloud_monthly_usd']),
            'p09_housing_total_opex_usd': h['housing_direct_opex_usd'] + h['alloc_corp_overhead_usd'],
            'p06_company_opex_usd': float(c['corp_opex_monthly_usd']),
            'p09_housing_ebitda_usd': h['operating_profit_ebitda_usd'],
            'p06_company_ebitda_usd': float(c['ebitda_monthly_usd']),
            'p09_housing_fcf_usd': h['actual_free_cash_flow_usd'],
            'p06_company_fcf_usd': float(c['free_cash_flow_monthly_usd']),
            'reconciliation_note': note,
        })
    return recs


def main():
    sc_rows = compute_housing_scenarios()
    sw_rows = compute_occupancy_sensitivity()
    rec_rows = compute_phase06_reconciliation()
    write_csv('occupancy_economics', sc_rows)
    write_csv('occupancy_sensitivity', sw_rows)
    write_csv('phase06_reconciliation', rec_rows)
    print(f'Generated {len(sc_rows)} Phase 09 scenarios, {len(sw_rows)} clean sweeps, and {len(rec_rows)} Phase 06 reconciliation rows.')


if __name__ == '__main__':
    main()
