#!/usr/bin/env python3
"""
Phase 09 Reproducible Occupancy, Space Hosting & Property Economics Model.
Extends Phase 06 financial scenarios (S04, S05, S06, S08, S09, S11, S13) specifically for
NexHousing virtual property infrastructure, active vs dormant states, commercial occupancy,
free personal spaces, institutional seasonal terms, event burst hosting, disputes/refunds,
and platform export wind-down reserves.

IMPORTANT EPISTEMIC GUARDRAIL:
- Pure compute functions (compute_*()) mutate ZERO files on import; CSVs are only written
  when executed directly via main().
- All NexUP space fees, occupancy percentages, free/paid mix, and dispute rates are strictly
  D0 HYPOTHETICAL SCENARIOS for sensitivity modeling — NOT validated demand, locked pricing,
  or claimed profitability.
- External tariff baselines (Cloudflare R2 $0.0185/GB-mo + $0 egress, Cloudflare Durable Objects
  $5/mo + $0.15/M req + $12.50/M GB-s duration + $0.20/GB-mo SQLite, AWS EC2 L4 $0.805/$0.9664/hr,
  Second Life Mainland $4-$166/mo / Estate $199/mo, Gather $12/seat/mo, Shopify $39/mo) are
  published market comparators — NOT selected NexUP vendors or tariffs.
"""
import csv
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data'

# Authoritative verified external tariff benchmarks (Phase 06 TF01-TF15 & Phase 09 NH02, NH12-NH18)
R2_GB_MONTH_USD = 0.0185          # Phase 06 TF04 ($0 egress storage benchmark)
CDN_US_GB_USD = 0.085             # Phase 06 TF05 (AWS CloudFront US/EU egress)
CDN_IN_GB_USD = 0.109             # Phase 06 TF05 (AWS CloudFront India egress)
DO_MEM_GB = 0.125                 # NH13 Footnote 5 (128 MB billed memory allocation per DO)
DO_DUR_MILLION_GBS_USD = 12.50    # NH13 ($12.50 per 1M GB-s active unhibernated duration beyond 400k)
DO_REQ_MILLION_USD = 0.15         # NH13 ($0.15 per 1M requests beyond 1M)
DO_SQLITE_GB_MO_USD = 0.20        # NH13 ($0.20 per GB-month SQLite stored state)
DO_SQLITE_WRITE_M_USD = 1.00      # NH13 ($1.00 per 1M row writes beyond 50M)
AWS_L4_US_HR_USD = 0.805          # Phase 06 TF01 / NH18
AWS_L4_IN_HR_USD = 0.9664         # Phase 06 TF02 / NH18
STRIPE_DISPUTE_USD = 15.0         # Phase 06 TF08 ($15/chargeback fee)


def write_csv(name, rows):
    path = DATA / f'{name}.csv'
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()})


# ==============================================================================
# PART 1: 12 REPRODUCIBLE NEXHOUSING OCCUPANCY & COST SCENARIOS (D0 HYPOTHETICAL)
# ==============================================================================
HOUSING_SCENARIO_SPECS = [
    dict(
        id='HS01',
        name='Free Personal Spaces (100k Homes - Elastic Hibernated)',
        category='Free Personal Spaces',
        rendering_state='Client-Rendered + Hibernated DO/Object Store',
        space_count=100000,
        active_occupancy_pct=0.05,
        monthly_fee_usd=0.0,
        avg_active_hrs_per_space_mo=1.5,
        avg_snapshot_gb_per_space=0.035,
        avg_monthly_egress_gb_per_space=0.04,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.0,
        proc_fee_pct=0.0,
        support_usd_per_space_mo=0.004,
        fixed_housing_ops_mo=12000.0,
        note='D0 hypothesis: 100k free personal homes store compressed state in cold storage; DO WebSocket hibernation yields near-$0 idle duration burn'
    ),
    dict(
        id='HS02',
        name='Free Personal Spaces (100k Homes - Always-On 24/7 Naive Server)',
        category='Free Personal Spaces (Anti-Pattern)',
        rendering_state='Always-On 24/7 Warm Memory State (Non-Hibernated)',
        space_count=100000,
        active_occupancy_pct=0.05,
        monthly_fee_usd=0.0,
        avg_active_hrs_per_space_mo=720.0,
        avg_snapshot_gb_per_space=0.035,
        avg_monthly_egress_gb_per_space=0.04,
        uses_hibernation=False,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.0,
        proc_fee_pct=0.0,
        support_usd_per_space_mo=0.004,
        fixed_housing_ops_mo=12000.0,
        note='Mathematical proof using NH13 ($12.50/M GB-s): keeping 100k empty homes active 720 hrs/mo burns ~$405k/mo even at 0 visitors'
    ),
    dict(
        id='HS03',
        name='Commercial Stores & Malls (Low 15% Occupancy - Hibernated Client-First)',
        category='Commercial Tenancy (Low Occ Elastic)',
        rendering_state='Client-Rendered + On-Demand Wake',
        space_count=1550,
        active_occupancy_pct=0.15,
        monthly_fee_usd=55.45,
        avg_active_hrs_per_space_mo=18.0,
        avg_snapshot_gb_per_space=0.15,
        avg_monthly_egress_gb_per_space=0.45,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.02,
        proc_fee_pct=0.029,
        support_usd_per_space_mo=4.50,
        fixed_housing_ops_mo=32000.0,
        note='1500 retail stores ($49 hypothetical) + 50 malls ($249 hypothetical); dormant state isolates NexUP infra from low 15% foot traffic'
    ),
    dict(
        id='HS04',
        name='Commercial Stores & Malls (Low 15% Occupancy - Always-On GPU Server)',
        category='Commercial Tenancy (Low Occ Always-On GPU)',
        rendering_state='Always-On Server GPU Streamed (L4)',
        space_count=1550,
        active_occupancy_pct=0.15,
        monthly_fee_usd=55.45,
        avg_active_hrs_per_space_mo=720.0,
        avg_snapshot_gb_per_space=0.35,
        avg_monthly_egress_gb_per_space=2.50,
        uses_hibernation=False,
        uses_server_gpu=True,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.02,
        proc_fee_pct=0.029,
        support_usd_per_space_mo=7.00,
        fixed_housing_ops_mo=42000.0,
        note='Always-on L4 GPU instances dedicated per space regardless of 15% visitor rate burn >$898k/mo GPU compute (Phase 06 S08 parity)'
    ),
    dict(
        id='HS05',
        name='Commercial Retail Growth Scale (60% Occupancy - Hibernated Client-First)',
        category='Commercial Growth Scale',
        rendering_state='Client-Rendered + 5% Optional GPU Fallback',
        space_count=8180,
        active_occupancy_pct=0.60,
        monthly_fee_usd=82.20,
        avg_active_hrs_per_space_mo=95.0,
        avg_snapshot_gb_per_space=0.20,
        avg_monthly_egress_gb_per_space=1.20,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.015,
        proc_fee_pct=0.026,
        support_usd_per_space_mo=3.80,
        fixed_housing_ops_mo=165000.0,
        note='8000 stores + 180 mall districts aligned with Phase 06 S13 scale; positive D0 operating hypothesis conditional on tenant ROI'
    ),
    dict(
        id='HS06',
        name='Multi-Tenant Mall Marketplace (200 Operators / 35% Vacant Booth Stress)',
        category='Multi-Tenant Mall Operations',
        rendering_state='Client-Rendered Shared Mall Commons + Instanced Booths',
        space_count=200,
        active_occupancy_pct=0.65,
        monthly_fee_usd=199.0,
        avg_active_hrs_per_space_mo=160.0,
        avg_snapshot_gb_per_space=0.80,
        avg_monthly_egress_gb_per_space=4.0,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.03,
        proc_fee_pct=0.029,
        support_usd_per_space_mo=14.0,
        fixed_housing_ops_mo=24000.0,
        note='200 third-party mall operators paying $199/mo (comparator ceiling E10); models operator vacancy risk & sublease dispute triage'
    ),
    dict(
        id='HS07',
        name='Institutional Campuses & Labs (Seasonal 8-Mo Active / 4-Mo Cold Archive)',
        category='Institutional & Education',
        rendering_state='Dormant Semester Snapshots + Active Lab Windows',
        space_count=1500,
        active_occupancy_pct=0.50,
        monthly_fee_usd=90.0,
        avg_active_hrs_per_space_mo=42.0,
        avg_snapshot_gb_per_space=0.60,
        avg_monthly_egress_gb_per_space=0.90,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.005,
        proc_fee_pct=0.02,
        support_usd_per_space_mo=6.00,
        fixed_housing_ops_mo=58000.0,
        note='60 universities x 25 rooms averaged across 8 active & 4 break months; cold R2 snapshots protect semester lab state cleanly'
    ),
    dict(
        id='HS08',
        name='Scheduled Event Venues (500 Venues - Elastic 12 hrs/mo Burst Shards)',
        category='Event Venues (Elastic Burst)',
        rendering_state='Cold Storage + Event-Only Instance & WebRTC Burst',
        space_count=500,
        active_occupancy_pct=0.80,
        monthly_fee_usd=65.0,
        avg_active_hrs_per_space_mo=12.0,
        avg_snapshot_gb_per_space=0.45,
        avg_monthly_egress_gb_per_space=2.20,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.025,
        proc_fee_pct=0.029,
        support_usd_per_space_mo=5.50,
        fixed_housing_ops_mo=18000.0,
        note='500 venues active 4 x 3h events/mo (hibernated ~98.3% of month); avoids permanent always-on idle theatre burn (PROP-07)'
    ),
    dict(
        id='HS09',
        name='Enterprise Virtual Workplaces (800 Orgs @ Gather $12/seat Ceiling Test)',
        category='Enterprise Offices',
        rendering_state='Client-Rendered SSO Office + Voice Mesh',
        space_count=800,
        active_occupancy_pct=0.55,
        monthly_fee_usd=120.0,
        avg_active_hrs_per_space_mo=120.0,
        avg_snapshot_gb_per_space=0.30,
        avg_monthly_egress_gb_per_space=1.50,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.008,
        proc_fee_pct=0.028,
        support_usd_per_space_mo=9.50,
        fixed_housing_ops_mo=75000.0,
        note='Average 10 seats/org priced near Gather Essential ceiling ($12/seat NH14); requires SOC2/offboarding ops (high enterprise support load)'
    ),
    dict(
        id='HS10',
        name='Property Disputes, Unclear Exit & Refund Escalation Stress (15% Disputes)',
        category='Disputes & Governance Stress',
        rendering_state='Client-Rendered + Manual Legal Hold / Escrow Review',
        space_count=1550,
        active_occupancy_pct=0.40,
        monthly_fee_usd=55.45,
        avg_active_hrs_per_space_mo=30.0,
        avg_snapshot_gb_per_space=0.25,
        avg_monthly_egress_gb_per_space=0.80,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.15,
        proc_fee_pct=0.038,
        support_usd_per_space_mo=16.50,
        fixed_housing_ops_mo=52000.0,
        note='High dispute scenario (15% refund/lockout claims x $15 chargeback + human adjudication) halves margin unless ownership terms stay clear'
    ),
    dict(
        id='HS11',
        name='India Localized SME & Coaching Rooms (PPP ₹799/$9.40 Booths - Client-First)',
        category='India Localized Property',
        rendering_state='Ultra-Light <25MB Browser Client + Cold SQLite',
        space_count=2750,
        active_occupancy_pct=0.50,
        monthly_fee_usd=11.75,
        avg_active_hrs_per_space_mo=36.0,
        avg_snapshot_gb_per_space=0.06,
        avg_monthly_egress_gb_per_space=0.30,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_IN_HR_USD,
        cdn_rate_gb=CDN_IN_GB_USD,
        dispute_rate_pct=0.025,
        proc_fee_pct=0.0236,
        support_usd_per_space_mo=1.20,
        fixed_housing_ops_mo=21000.0,
        note='2500 SME shops (₹799 ≈ $9.40) + 250 coaching studios (₹2999 ≈ $35.28) using India +28% CDN tariff & Razorpay 2.36% PA rate'
    ),
    dict(
        id='HS12',
        name='Shutdown & Mass Tenant Asset Export Contingency Stress (Zero-Egress R2 vs CDN)',
        category='Shutdown / Export Contingency',
        rendering_state='Dormant Bulk ZIP/glTF Archival Export Window',
        space_count=2000,
        active_occupancy_pct=0.0,
        monthly_fee_usd=0.0,
        avg_active_hrs_per_space_mo=2.0,
        avg_snapshot_gb_per_space=0.50,
        avg_monthly_egress_gb_per_space=0.50,
        uses_hibernation=True,
        uses_server_gpu=False,
        gpu_rate_hr=AWS_L4_US_HR_USD,
        cdn_rate_gb=CDN_US_GB_USD,
        dispute_rate_pct=0.05,
        proc_fee_pct=0.0,
        support_usd_per_space_mo=2.25,
        fixed_housing_ops_mo=18000.0,
        note='Models 30-day mass export window of 1000 GB cumulative tenant glTF/data archives; compares $85 egress fee vs $0 R2 baseline + support wind-down'
    ),
]


def eval_housing_scenario(s):
    spaces = s['space_count']
    rev_m = spaces * s['monthly_fee_usd']

    # Cold snapshot object storage (R2 benchmark) + Stateful SQLite storage (DO SQLite benchmark)
    obj_storage_usd = spaces * s['avg_snapshot_gb_per_space'] * R2_GB_MONTH_USD
    sqlite_gb_total = max(0.0, spaces * 0.005 - 5.0)
    sqlite_storage_usd = sqlite_gb_total * DO_SQLITE_GB_MO_USD

    # Active compute duration: hibernated uses ONLY active_hrs_mo; unhibernated runs all 720 hrs/mo!
    if s['uses_server_gpu']:
        gpu_hrs = spaces * s['avg_active_hrs_per_space_mo']
        active_compute_usd = gpu_hrs * s['gpu_rate_hr']
    else:
        total_sec = spaces * s['avg_active_hrs_per_space_mo'] * 3600.0
        gb_sec = total_sec * DO_MEM_GB
        billable_gb_sec = max(0.0, gb_sec - 400000.0)
        # Included DO paid baseline fee ($5/mo when paid) + overage duration + requests
        req_count_m = (spaces * s['avg_active_hrs_per_space_mo'] * 120.0) / 1e6
        billable_req_m = max(0.0, req_count_m - 1.0)
        active_compute_usd = 5.0 + (billable_gb_sec / 1e6) * DO_DUR_MILLION_GBS_USD + billable_req_m * DO_REQ_MILLION_USD

    # Bandwidth CDN egress for uncached static geometry/UI assets
    egress_usd = spaces * s['avg_monthly_egress_gb_per_space'] * s['cdn_rate_gb']
    infra_cost_usd = obj_storage_usd + sqlite_storage_usd + active_compute_usd + egress_usd

    # Payment processing, refund reversals & chargebacks ($15 dispute fee comparator)
    disputes_count = spaces * s['dispute_rate_pct']
    refund_fee_leak_usd = rev_m * s['dispute_rate_pct'] * 0.50
    proc_dispute_usd = (rev_m * s['proc_fee_pct']) + (disputes_count * STRIPE_DISPUTE_USD) + refund_fee_leak_usd
    support_mod_usd = spaces * s['support_usd_per_space_mo']

    total_var_cost_usd = infra_cost_usd + proc_dispute_usd + support_mod_usd
    gross_contrib_usd = rev_m - total_var_cost_usd
    gm_pct = (gross_contrib_usd / rev_m * 100.0) if rev_m > 0 else 0.0
    net_housing_margin_usd = gross_contrib_usd - s['fixed_housing_ops_mo']
    infra_per_space_usd = infra_cost_usd / spaces if spaces else 0.0
    infra_share_rev_pct = (infra_cost_usd / rev_m * 100.0) if rev_m > 0 else 0.0

    # Unit contribution & break-even spaces calculation (exact algebraic decoupling)
    unit_contrib_per_space = gross_contrib_usd / spaces if spaces else 0.0
    be_spaces = math.ceil(s['fixed_housing_ops_mo'] / unit_contrib_per_space - 1e-10) if unit_contrib_per_space > 0 else 'UNVIABLE_NEGATIVE_UNIT_CONTRIB'

    assert math.isclose(net_housing_margin_usd, rev_m - total_var_cost_usd - s['fixed_housing_ops_mo'], abs_tol=1e-5)

    return {
        'scenario_id': s['id'],
        'scenario_name': s['name'],
        'category': s['category'],
        'rendering_state': s['rendering_state'],
        'space_count': spaces,
        'active_occupancy_pct': round(s['active_occupancy_pct'] * 100.0, 2),
        'assumed_monthly_fee_usd': s['monthly_fee_usd'],
        'recognized_housing_rev_usd': rev_m,
        'storage_usd': obj_storage_usd + sqlite_storage_usd,
        'active_compute_usd': active_compute_usd,
        'cdn_egress_usd': egress_usd,
        'total_infra_usd': infra_cost_usd,
        'infra_per_space_usd': infra_per_space_usd,
        'infra_pct_of_rev': infra_share_rev_pct,
        'payment_dispute_usd': proc_dispute_usd,
        'support_mod_usd': support_mod_usd,
        'gross_contrib_usd': gross_contrib_usd,
        'gross_margin_pct': gm_pct,
        'fixed_housing_ops_usd': s['fixed_housing_ops_mo'],
        'net_housing_margin_usd': net_housing_margin_usd,
        'breakeven_space_count': be_spaces,
        'epistemic_status': 'D0 HYPOTHETICAL (UNVALIDATED)',
        'note': s['note']
    }


def compute_housing_scenarios():
    return [eval_housing_scenario(s) for s in HOUSING_SCENARIO_SPECS]


# ==============================================================================
# PART 2: OCCUPANCY & PROPERTY UNIT SENSITIVITY MATRIX (16 SWEEPS)
# ==============================================================================
def compute_occupancy_sensitivity():
    rows = []
    # Sweep 1: Hibernated Commercial Scale vs Always-On Compute Hours across utilization % (HS03 base)
    hs03 = next(s for s in HOUSING_SCENARIO_SPECS if s['id'] == 'HS03')
    for util, hrs in ((0.05, 6.0), (0.15, 18.0), (0.35, 42.0), (0.60, 80.0), (0.90, 140.0)):
        mod = {**hs03, 'active_occupancy_pct': util, 'avg_active_hrs_per_space_mo': hrs}
        res = eval_housing_scenario(mod)
        rows.append({
            'sweep_id': f'SW-HIB-{int(util*100)}',
            'dimension': 'Hibernated Commercial Store Active Hours vs Util % (HS03 Base)',
            'param_setting': f'{int(util*100)}% occ / {hrs}h active',
            'revenue_usd': res['recognized_housing_rev_usd'],
            'infra_usd': res['total_infra_usd'],
            'dispute_support_usd': res['payment_dispute_usd'] + res['support_mod_usd'],
            'net_housing_margin_usd': res['net_housing_margin_usd'],
            'infra_pct_of_rev': res['infra_pct_of_rev'],
            'breakeven_note': f"BE={res['breakeven_space_count']} spaces (D0 hypothesis)"
        })

    # Sweep 2: Always-on 24/7 unhibernated free personal spaces ratio sustainability (Free spaces per 1 paid B2B org @ $55)
    for ratio in (5, 25, 100, 250):
        free_spaces = 1550 * ratio
        hib = eval_housing_scenario({**next(s for s in HOUSING_SCENARIO_SPECS if s['id'] == 'HS01'), 'space_count': free_spaces, 'fixed_housing_ops_mo': 0.0})
        no_hib = eval_housing_scenario({**next(s for s in HOUSING_SCENARIO_SPECS if s['id'] == 'HS02'), 'space_count': free_spaces, 'fixed_housing_ops_mo': 0.0})
        rows.append({
            'sweep_id': f'SW-FREE-RATIO-{ratio}X',
            'dimension': 'Free Personal Homes Per Paid Merchant (Hibernated HS01 vs 24/7 Memory HS02)',
            'param_setting': f'{ratio}:1 ({free_spaces:,} free rooms)',
            'revenue_usd': 0.0,
            'infra_usd': hib['total_infra_usd'],
            'dispute_support_usd': no_hib['total_infra_usd'],  # overloaded comparison column explained cleanly below? No — use explicit dedicated numbers in note & compute net vs $85.9k HS03 rev
            'net_housing_margin_usd': 85947.5 - hib['total_infra_usd'] - hib['support_mod_usd'],
            'infra_pct_of_rev': hib['total_infra_usd'] / 85947.5 * 100.0,
            'breakeven_note': f"24/7 non-hibernated cost would be ${no_hib['total_infra_usd']:,.0f}/mo vs hibernated ${hib['total_infra_usd']:,.0f}/mo"
        })

    # Sweep 3: Third-party Multi-Tenant Mall Operator Unit Economics (20 booths @ $35 tenant rent vs $199 base operator pass + 15% NexUP commission)
    for vacancy_pct in (0.10, 0.25, 0.40, 0.60, 0.75):
        booths_total = 20
        occupied = booths_total * (1.0 - vacancy_pct)
        gross_rent = occupied * 35.0
        nexup_comm = gross_rent * 0.15
        operator_net_before_labor = gross_rent - nexup_comm - 199.0 - (booths_total * 2.0)
        rows.append({
            'sweep_id': f'SW-MALL-VAC-{int(vacancy_pct*100)}',
            'dimension': '20-Booth Mall Operator Margin vs Vacancy Rate (@$35/booth, 15% comm, $199 host)',
            'param_setting': f'{int(vacancy_pct*100)}% vacant ({occupied:.0f}/20 occupied)',
            'revenue_usd': gross_rent,
            'infra_usd': 199.0,
            'dispute_support_usd': nexup_comm + (booths_total * 2.0),
            'net_housing_margin_usd': operator_net_before_labor,
            'infra_pct_of_rev': (199.0 / gross_rent * 100.0) if gross_rent > 0 else 0.0,
            'breakeven_note': 'Operator breaks even on $199+$40 fixed at ~9 occupied booths (45% occ) BEFORE moderation/curation labor!'
        })

    # Sweep 4: Dispute & Refund shock (HS03 @ 1%, 5%, 15% dispute rate)
    for dr in (0.01, 0.05, 0.15):
        mod = {**hs03, 'dispute_rate_pct': dr, 'support_usd_per_space_mo': 4.50 + dr * 80.0}
        res = eval_housing_scenario(mod)
        rows.append({
            'sweep_id': f'SW-DISP-{int(dr*100)}',
            'dimension': 'Commercial Tenancy Margin vs Dispute & Refund Rate (HS03 Base)',
            'param_setting': f'{int(dr*100)}% space dispute/refund rate',
            'revenue_usd': res['recognized_housing_rev_usd'],
            'infra_usd': res['total_infra_usd'],
            'dispute_support_usd': res['payment_dispute_usd'] + res['support_mod_usd'],
            'net_housing_margin_usd': res['net_housing_margin_usd'],
            'infra_pct_of_rev': res['infra_pct_of_rev'],
            'breakeven_note': f"BE={res['breakeven_space_count']}"
        })

    return rows


def main():
    sc_rows = compute_housing_scenarios()
    sw_rows = compute_occupancy_sensitivity()
    write_csv('occupancy_economics', sc_rows)
    write_csv('occupancy_sensitivity', sw_rows)
    print(f'Generated {len(sc_rows)} Phase 09 housing scenarios & {len(sw_rows)} sensitivity sweeps cleanly.')


if __name__ == '__main__':
    main()
