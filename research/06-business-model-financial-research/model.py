#!/usr/bin/env python3
"""
Phase 06 Reproducible Financial Feasibility, Restructuring & Scenario Engine.
Generates (only when executed directly via main()):
  1. data/phase05_restructured.csv (32 rows: forensic restructuring of all 8 Phase 05 cases)
  2. data/company_scenarios.csv (13 full-company scenarios: S01-S12 + S13 equal-footing client-rendered persistent world)
  3. data/sensitivity_matrix.csv (21 rows: parametric stress sweeps across GPU %, occupancy, scale & refunds)

All monetary values in USD unless explicitly noted; S11 models India INR parity benchmarks (@ INR 85/USD).
Separates:
  - Merchant-direct checkout ($0 escrow liability & $0 GTV clawbacks) vs Platform-MoR escrow stress (S09)
  - Fixed monthly SaaS break-even fees vs variable per-order take-rate break-even volumes
  - World persistence/hibernation vs continuous server GPU pixel streaming (S05 vs S13 vs S06)
  - Accounting EBITDA vs CapEx, steady-state cash tax, Operating Cash Flow (OCF), Free Cash Flow (FCF),
    working-capital liquidity reserves, B2B monthly churn, CAC, Gross LTV, and net cash-burn runway.
"""
import csv
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data'
P05_CASES = BASE.parent / '05-digital-economy-employment' / 'data' / 'cases.csv'

EFFECTIVE_TAX_RATE = 0.22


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
# PART 1: FORENSIC RESTRUCTURING OF ALL 8 PHASE 05 MIDDLE CASES (PURE COMPUTE)
# ==============================================================================
def compute_phase05_restructuring():
    cases = read_csv(P05_CASES)
    rows = []
    # Reproduces Phase 05 middle economics cleanly and tests 3 structural adjustments
    # separating variable per-order take rates from fixed monthly SaaS subscriptions.
    saas_override_monthly = {
        'goods': 95.0,
        'education': 90.0,
        'professional': 110.0,
        'asset': 65.0,
        'space': 115.0,
        'support': 125.0,
        'ticket': 220.0,
        'custom': 200.0,
    }

    for r in cases:
        m_name = r['model']
        p = float(r['price'])
        n0 = int(r['orders'])
        w_u = float(r['worker'])
        c_u = float(r['creator'])
        f_u = float(r['fulfilment'])
        cnt_u = float(r['content'])
        mf = float(r['merchant_fixed'])
        pf = float(r['platform_fixed'])
        take = float(r['take_pct']) / 100.0
        ref = float(r['refund_pct']) / 100.0
        inf_u = float(r['infra'])
        sup_u = float(r['support'])

        for mode in ('P05_MoR_Baseline', 'Merchant_Acquirer_C', 'B2B_SaaS_Restructured', 'Scaled_2x_Modular_C'):
            n = n0 * 2 if mode == 'Scaled_2x_Modular_C' else n0
            gtv = n * p
            refunds = gtv * ref
            net_sales = gtv - refunds
            card_total = n * (0.03 * p + 0.30)
            fraud_total = n * (0.005 * p)
            infra_total = n * inf_u
            support_total = n * sup_u
            worker_total = n * w_u
            creator_total = n * c_u
            fulfil_total = n * f_u
            content_total = n * cnt_u

            if mode == 'P05_MoR_Baseline':
                plat_rev = net_sales * take
                plat_proc_fraud = card_total + fraud_total
                merch_proc_fraud = 0.0
                escrow_funds = net_sales - plat_rev
            elif mode in ('Merchant_Acquirer_C', 'Scaled_2x_Modular_C'):
                plat_rev = net_sales * take
                plat_proc_fraud = plat_rev * 0.023
                merch_proc_fraud = card_total + fraud_total
                escrow_funds = 0.0
            else:
                plat_rev = saas_override_monthly[m_name] + infra_total + support_total
                plat_proc_fraud = plat_rev * 0.023
                merch_proc_fraud = card_total + fraud_total
                escrow_funds = 0.0

            merch_gross_after_nexup = net_sales - plat_rev
            merch_contrib = merch_gross_after_nexup - worker_total - creator_total - fulfil_total - content_total - merch_proc_fraud
            merch_res = merch_contrib - mf

            plat_var_cost = plat_proc_fraud + infra_total + support_total
            plat_contrib = plat_rev - plat_var_cost
            plat_res = plat_contrib - pf
            joint = merch_res + plat_res

            total_ext_costs = worker_total + creator_total + fulfil_total + content_total + card_total + fraud_total + infra_total + support_total
            expected_joint = net_sales - total_ext_costs - mf - pf - (plat_rev * 0.023 if mode != 'P05_MoR_Baseline' else 0.0)
            assert math.isclose(joint, expected_joint, abs_tol=1e-5), (m_name, mode, joint, expected_joint)

            if mode == 'B2B_SaaS_Restructured':
                # Fixed monthly fee must cover platform fixed allocation + 2.3% billing fee on pass-through infra/support
                be_orders = 'N/A (Fixed Monthly SaaS)'
                saas_be_fee = (pf + 0.023 * (infra_total + support_total)) / (1.0 - 0.023)
            else:
                unit_contrib = plat_contrib / n if n else 0.0
                be_orders = math.ceil(pf / unit_contrib - 1e-10) if unit_contrib > 0 else 'NO_FINITE_BE'
                saas_be_fee = 'N/A (Take Rate)'

            rows.append({
                'row_id': f'P05R-{m_name}-{mode}',
                'model': m_name,
                'phase04_task': r['phase04'],
                'architecture_mode': mode,
                'orders': n,
                'gtv_usd': gtv,
                'escrow_funds_handled_usd': escrow_funds,
                'recognized_platform_rev_usd': plat_rev,
                'platform_var_cost_usd': plat_var_cost,
                'platform_contrib_usd': plat_contrib,
                'platform_fixed_alloc_usd': pf,
                'platform_net_alloc_usd': plat_res,
                'merchant_net_result_usd': merch_res,
                'joint_surplus_usd': joint,
                'platform_breakeven_orders': be_orders,
                'saas_breakeven_monthly_fee_usd': saas_be_fee,
                'diagnosis_note': (
                    'Unit contrib neg on ticket (-$0.16) / sub-scale on others' if mode == 'P05_MoR_Baseline'
                    else ('Removes GTV card MoR drag cleanly' if mode != 'B2B_SaaS_Restructured' else 'Fixed monthly SaaS fee decoupled from order count')
                )
            })

    return rows


# ==============================================================================
# PART 2: FULL COMPANY FINANCIAL SCENARIO MODEL (13 SCENARIOS - PURE COMPUTE)
# ==============================================================================
# Tariff baselines (AWS g6/g5, low-egress object storage @ Cloudflare R2 tariffs,
# metered WebRTC @ LiveKit tariffs, Stripe/Razorpay gateways) serve strictly as market
# cost benchmarks without selecting NexUP's final technical stack.
SCENARIO_SPECS = [
    dict(
        id='S01', name='Pre-Launch Zero Revenue ($0)', regime='Zero Revenue / Validation', market='India + Global Lean',
        b2b_orgs=0, inst=0, paid_cons=0, free_users=50, gtv_per_org=0.0, b2b_saas=0.0, inst_mo=0.0,
        cons_mo=0.0, ad_arpu=0.0, take_pct=0.0, creator_share_pct=0.0, b2b_onboarding_cogs=0.0,
        gpu_share=0.0, sess_hrs=2.0, occ_pct=1.0, ref_pct=0.0, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.029, r2_gb=0.05, cf_gb=0.1, ts_mau=0.10, rd_mo=18000.0, sm_mo=2500.0, ga_mo=4500.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.0, b2b_cac=0.0,
        note='Pre-revenue lean team; $0 receipts; runway driven purely by R&D/G&A burn and CapEx'
    ),
    dict(
        id='S02', name='Early Pilot Conservative (Modular C)', regime='Early Stage (Conservative)', market='Mixed US/IN Pilot',
        b2b_orgs=25, inst=2, paid_cons=0, free_users=4000, gtv_per_org=1200.0, b2b_saas=49.0, inst_mo=650.0,
        cons_mo=0.0, ad_arpu=0.0, take_pct=0.04, creator_share_pct=0.0, b2b_onboarding_cogs=12.0,
        gpu_share=0.0, sess_hrs=0.8, occ_pct=1.0, ref_pct=0.05, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.029, r2_gb=0.04, cf_gb=0.05, ts_mau=0.05, rd_mo=28000.0, sm_mo=10000.0, ga_mo=7000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.06, b2b_cac=400.0,
        note='25 browser-3D merchants ($49/mo) + 2 lab pilots; merchant own acquirer ($0 escrow); early burn stage'
    ),
    dict(
        id='S03', name='Early Modular Base (Approach C)', regime='Early Stage (Base)', market='Mixed US/IN Launch',
        b2b_orgs=120, inst=8, paid_cons=300, free_users=25000, gtv_per_org=2200.0, b2b_saas=79.0, inst_mo=950.0,
        cons_mo=5.0, ad_arpu=0.0, take_pct=0.04, creator_share_pct=0.28, b2b_onboarding_cogs=14.0,
        gpu_share=0.02, sess_hrs=1.2, occ_pct=0.85, ref_pct=0.04, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.028, r2_gb=0.06, cf_gb=0.08, ts_mau=0.06, rd_mo=44000.0, sm_mo=18000.0, ga_mo=10000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.055, b2b_cac=450.0,
        note='Early multi-vertical B2B/education traction; merchant direct acquiring ($0 escrow); sub-OpEx break-even'
    ),
    dict(
        id='S04', name='Growing Adoption Base (Approach C Client-Rendered)', regime='Growth Stage (Base C)', market='Global Multi-Market',
        b2b_orgs=1500, inst=45, paid_cons=12000, free_users=250000, gtv_per_org=3200.0, b2b_saas=99.0, inst_mo=1500.0,
        cons_mo=6.0, ad_arpu=0.05, take_pct=0.035, creator_share_pct=0.30, b2b_onboarding_cogs=15.0,
        gpu_share=0.03, sess_hrs=2.0, occ_pct=0.85, ref_pct=0.04, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.027, r2_gb=0.08, cf_gb=0.10, ts_mau=0.08, rd_mo=135000.0, sm_mo=135000.0, ga_mo=52000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.04, b2b_cac=600.0,
        note='1500 orgs + 45 inst; merchant direct ($0 escrow/$0 GTV clawback); positive FCF once CapEx & tax settled'
    ),
    dict(
        id='S05', name='Large-Scale Modular (Approach C Client-Rendered)', regime='Large Scale (Optimistic C)', market='Global Scale',
        b2b_orgs=8000, inst=180, paid_cons=95000, free_users=2000000, gtv_per_org=4500.0, b2b_saas=119.0, inst_mo=2200.0,
        cons_mo=7.0, ad_arpu=0.10, take_pct=0.035, creator_share_pct=0.30, b2b_onboarding_cogs=14.0,
        gpu_share=0.05, sess_hrs=2.5, occ_pct=0.85, ref_pct=0.035, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.026, r2_gb=0.10, cf_gb=0.12, ts_mau=0.07, rd_mo=780000.0, sm_mo=890000.0, ga_mo=340000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.04, b2b_cac=680.0,
        note='Modular client rendering + zero-egress object storage; 5% optional GPU; equals S13 in rev & rendering'
    ),
    dict(
        id='S06', name='Large-Scale Server-GPU Always-On Shock (D Cloud-GPU)', regime='High Infra / Cloud Streaming Shock', market='Global Persistent Cloud',
        b2b_orgs=8000, inst=180, paid_cons=95000, free_users=2000000, gtv_per_org=4500.0, b2b_saas=119.0, inst_mo=2200.0,
        cons_mo=7.0, ad_arpu=0.10, take_pct=0.035, creator_share_pct=0.30, b2b_onboarding_cogs=18.0,
        gpu_share=0.45, sess_hrs=4.0, occ_pct=0.25, ref_pct=0.035, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.026, r2_gb=0.25, cf_gb=1.80, ts_mau=0.28, rd_mo=950000.0, sm_mo=890000.0, ga_mo=360000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=True,
        monthly_churn=0.04, b2b_cac=680.0,
        note='Isolates continuous 45% L4 cloud GPU streaming + 25% always-on host occupancy -> catastrophic -$6.57M/mo FCF collapse'
    ),
    dict(
        id='S07', name='Low Conversion & High Churn Shock (Base Stress)', regime='Low Conversion / Churn Stress', market='Global Multi-Market',
        b2b_orgs=750, inst=22, paid_cons=3000, free_users=250000, gtv_per_org=2400.0, b2b_saas=79.0, inst_mo=1200.0,
        cons_mo=5.0, ad_arpu=0.02, take_pct=0.03, creator_share_pct=0.30, b2b_onboarding_cogs=18.0,
        gpu_share=0.03, sess_hrs=1.8, occ_pct=0.85, ref_pct=0.06, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.028, r2_gb=0.08, cf_gb=0.10, ts_mau=0.08, rd_mo=135000.0, sm_mo=165000.0, ga_mo=52000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.075, b2b_cac=850.0,
        note='7.5%/mo B2B churn + $850 CAC escalation wipes gross profit and yields severe monthly cash deficit'
    ),
    dict(
        id='S08', name='Low Commercial Space Occupancy Shock (15% Always-On)', regime='Low Occupancy Stress', market='Global / Property Heavy',
        b2b_orgs=1500, inst=45, paid_cons=12000, free_users=250000, gtv_per_org=1400.0, b2b_saas=59.0, inst_mo=1500.0,
        cons_mo=4.0, ad_arpu=0.02, take_pct=0.03, creator_share_pct=0.25, b2b_onboarding_cogs=18.0,
        gpu_share=0.15, sess_hrs=2.5, occ_pct=0.15, ref_pct=0.05, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.028, r2_gb=0.20, cf_gb=0.35, ts_mau=0.10, rd_mo=145000.0, sm_mo=140000.0, ga_mo=55000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=True,
        monthly_churn=0.065, b2b_cac=600.0,
        note='Always-on 15% occupancy streamed rooms bleed compute vs hibernated room state'
    ),
    dict(
        id='S09', name='Platform-MoR Escrow, Refund & Clawback Shock', regime='Refund / Fraud / Payment Loss', market='Global / High RTO',
        b2b_orgs=1500, inst=45, paid_cons=12000, free_users=250000, gtv_per_org=3200.0, b2b_saas=99.0, inst_mo=1500.0,
        cons_mo=6.0, ad_arpu=0.05, take_pct=0.035, creator_share_pct=0.30, b2b_onboarding_cogs=15.0,
        gpu_share=0.03, sess_hrs=2.0, occ_pct=0.85, ref_pct=0.18, clawback_loss_pct=0.025,
        escrow_share_of_gtv=0.25, is_mor_escrow=True,
        proc_pct=0.038, r2_gb=0.08, cf_gb=0.10, ts_mau=0.14, rd_mo=135000.0, sm_mo=135000.0, ga_mo=62000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.04, b2b_cac=600.0,
        note='Deliberate MoR/escrow stress: 25% GTV escrow custody + 18% refunds + 1.5% $15 chargebacks + 2.5% unrecovered clawback'
    ),
    dict(
        id='S10', name='Worker & Creator Compensation Guarantee Stress', regime='Fair Payout & Margin Compression', market='Global',
        b2b_orgs=1500, inst=45, paid_cons=12000, free_users=250000, gtv_per_org=3200.0, b2b_saas=85.0, inst_mo=1350.0,
        cons_mo=6.0, ad_arpu=0.05, take_pct=0.022, creator_share_pct=0.45, b2b_onboarding_cogs=18.0,
        gpu_share=0.03, sess_hrs=2.0, occ_pct=0.85, ref_pct=0.04, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.027, r2_gb=0.08, cf_gb=0.10, ts_mau=0.08, rd_mo=135000.0, sm_mo=135000.0, ga_mo=52000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.04, b2b_cac=600.0,
        note='Lifting creator/educator share to 45% + cutting take rate to 2.2% compresses contribution below OpEx'
    ),
    dict(
        id='S11', name='India Mobile-First PPP & Sachet Market (USD @ ₹85/$)', regime='India Market Conditions', market='India (INR localized)',
        b2b_orgs=1800, inst=60, paid_cons=24000, free_users=500000, gtv_per_org=750.0, b2b_saas=18.0, inst_mo=420.0,
        cons_mo=1.75, ad_arpu=0.015, take_pct=0.025, creator_share_pct=0.25, b2b_onboarding_cogs=5.50,
        gpu_share=0.0, sess_hrs=1.5, occ_pct=0.90, ref_pct=0.08, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.0236, r2_gb=0.03, cf_gb=0.04, ts_mau=0.025, rd_mo=56000.0, sm_mo=48000.0, ga_mo=22000.0,
        gpu_rate=0.9664, eg_rate=0.109, is_always_on_host=False,
        monthly_churn=0.06, b2b_cac=120.0,
        note='India PPP: ₹1499/mo SMB ($18) + ₹149/mo user ($1.75) + Razorpay 2.36% tariff + India $0.109/GB CDN; 0% cloud GPU'
    ),
    dict(
        id='S12', name='US/EU High-WTP Enterprise & Retail Cohort', regime='International High-ARPU', market='US & Western Europe',
        b2b_orgs=800, inst=35, paid_cons=8000, free_users=90000, gtv_per_org=5500.0, b2b_saas=149.0, inst_mo=2400.0,
        cons_mo=10.0, ad_arpu=0.15, take_pct=0.04, creator_share_pct=0.25, b2b_onboarding_cogs=22.0,
        gpu_share=0.04, sess_hrs=2.2, occ_pct=0.85, ref_pct=0.035, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.029, r2_gb=0.10, cf_gb=0.12, ts_mau=0.08, rd_mo=175000.0, sm_mo=175000.0, ga_mo=68000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.025, b2b_cac=1400.0,
        note='High-ARPU US/EU enterprise cohort (2.5% churn, $1400 CAC); below scale break-even until >~950 orgs'
    ),
    dict(
        id='S13', name='Large-Scale Persistent World Client-Rendered & Hibernated (D Equiv to S05)', regime='Large Scale (Client-Rendered D)', market='Global Persistent Client-First',
        b2b_orgs=8000, inst=180, paid_cons=95000, free_users=2000000, gtv_per_org=4500.0, b2b_saas=119.0, inst_mo=2200.0,
        cons_mo=7.0, ad_arpu=0.10, take_pct=0.035, creator_share_pct=0.30, b2b_onboarding_cogs=14.0,
        gpu_share=0.05, sess_hrs=2.5, occ_pct=0.85, ref_pct=0.035, clawback_loss_pct=0.0,
        escrow_share_of_gtv=0.0, is_mor_escrow=False,
        proc_pct=0.026, r2_gb=0.12, cf_gb=0.15, ts_mau=0.085, rd_mo=815000.0, sm_mo=890000.0, ga_mo=340000.0,
        gpu_rate=0.805, eg_rate=0.085, is_always_on_host=False,
        monthly_churn=0.04, b2b_cac=680.0,
        note='Identical rendering (5% GPU), usage (2.5h), dynamic hibernation (no 24/7 GPU), & rev as S05; adds only world state-sync & plaza moderation delta'
    ),
]


def eval_scenario(s):
    gtv_m = s['b2b_orgs'] * s['gtv_per_org'] + s['inst'] * s['inst_mo'] * 1.5
    escrow_liability_m = gtv_m * s['escrow_share_of_gtv'] * (1.0 - s['ref_pct']) if s['is_mor_escrow'] else 0.0

    saas_rev = s['b2b_orgs'] * s['b2b_saas']
    inst_rev = s['inst'] * s['inst_mo']
    cons_rev = s['paid_cons'] * s['cons_mo']
    comm_attr_rev = (s['b2b_orgs'] * s['gtv_per_org']) * (1.0 - s['ref_pct']) * s['take_pct']
    ad_rev = s['free_users'] * s['ad_arpu']
    recognized_rev_m = saas_rev + inst_rev + cons_rev + comm_attr_rev + ad_rev

    active_total = s['free_users'] + s['paid_cons'] + s['b2b_orgs'] * 3 + s['inst'] * 40
    storage_r2_m = active_total * s['r2_gb'] * 0.0185
    egress_m = active_total * s['cf_gb'] * s['eg_rate']
    total_user_hrs = active_total * s['sess_hrs']
    streamed_hrs = total_user_hrs * s['gpu_share']
    # Continuous always-on room instances divide effective concurrency by occupancy;
    # dynamically hibernated spaces keep idle GPUs off (multiplier = 1.0).
    occ_multiplier = (1.0 / max(s['occ_pct'], 0.10)) if s['is_always_on_host'] else 1.0
    gpu_hrs_needed = (streamed_hrs / 2.0) * occ_multiplier
    gpu_cost_m = gpu_hrs_needed * s['gpu_rate']
    infra_total_m = storage_r2_m + egress_m + gpu_cost_m

    creator_partner_cogs_m = (cons_rev + inst_rev * 0.35 + comm_attr_rev * 0.30) * s['creator_share_pct']
    b2b_onboarding_cogs_m = s['b2b_orgs'] * s['b2b_onboarding_cogs']

    direct_collected = saas_rev + inst_rev + cons_rev + comm_attr_rev
    if s['is_mor_escrow']:
        dispute_rate = 0.015
        tx_count_est = s['b2b_orgs'] * 30 + s['paid_cons'] + (s['inst'] * 2)
        clawback_loss_m = gtv_m * s['clawback_loss_pct']
        proc_disputes_m = (direct_collected * s['proc_pct']) + (tx_count_est * dispute_rate * 15.0) + (direct_collected * s['ref_pct'] * 0.25) + clawback_loss_m
    else:
        dispute_rate = 0.002
        tx_count_est = s['b2b_orgs'] + s['paid_cons'] + (s['inst'] * 2)
        clawback_loss_m = 0.0
        proc_disputes_m = (direct_collected * s['proc_pct']) + (tx_count_est * dispute_rate * 15.0) + (direct_collected * s['ref_pct'] * 0.15)

    ts_support_m = active_total * s['ts_mau'] + (s['b2b_orgs'] * 6.00)

    total_cogs_m = infra_total_m + proc_disputes_m + ts_support_m + creator_partner_cogs_m + b2b_onboarding_cogs_m
    gross_profit_m = recognized_rev_m - total_cogs_m
    gm_pct = (gross_profit_m / recognized_rev_m * 100.0) if recognized_rev_m > 0 else 0.0

    corp_opex_m = s['rd_mo'] + s['sm_mo'] + s['ga_mo']
    ebitda_m = gross_profit_m - corp_opex_m
    ebitda_margin_pct = (ebitda_m / recognized_rev_m * 100.0) if recognized_rev_m > 0 else 0.0

    capex_m = 250.0 if recognized_rev_m == 0.0 else max(800.0, round(s['rd_mo'] * 0.03, 2))
    est_cash_tax_m = max(0.0, ebitda_m - capex_m) * EFFECTIVE_TAX_RATE
    operating_cash_flow_m = ebitda_m - est_cash_tax_m
    free_cash_flow_m = operating_cash_flow_m - capex_m

    net_cash_burn_m = max(0.0, -free_cash_flow_m)
    wc_reserve = (escrow_liability_m * 0.04) + (corp_opex_m * 1.5)
    runway_250k = (250000.0 / net_cash_burn_m) if net_cash_burn_m > 0 else 'FCF_POSITIVE'
    runway_1m = (1000000.0 / net_cash_burn_m) if net_cash_burn_m > 0 else 'FCF_POSITIVE'

    # Acquisition & retention unit metrics on B2B SaaS core
    if s['b2b_orgs'] > 0 and s['monthly_churn'] > 0 and gm_pct > 0:
        b2b_unit_gm = s['b2b_saas'] * (gm_pct / 100.0)
        b2b_gross_ltv = b2b_unit_gm / s['monthly_churn']
        ltv_cac_ratio = b2b_gross_ltv / s['b2b_cac'] if s['b2b_cac'] > 0 else 0.0
        cac_payback_mo = s['b2b_cac'] / b2b_unit_gm if b2b_unit_gm > 0 else 0.0
        churn_repl_sm = s['b2b_orgs'] * s['monthly_churn'] * s['b2b_cac']
    else:
        b2b_gross_ltv = 0.0
        ltv_cac_ratio = 0.0
        cac_payback_mo = 0.0
        churn_repl_sm = 0.0

    assert math.isclose(recognized_rev_m, saas_rev + inst_rev + cons_rev + comm_attr_rev + ad_rev, abs_tol=1e-6)
    assert math.isclose(ebitda_m, recognized_rev_m - total_cogs_m - corp_opex_m, abs_tol=1e-6)
    assert math.isclose(free_cash_flow_m, ebitda_m - est_cash_tax_m - capex_m, abs_tol=1e-6)

    return {
        'scenario_id': s['id'],
        'scenario_name': s['name'],
        'regime': s['regime'],
        'market_scope': s['market'],
        'b2b_paying_orgs': s['b2b_orgs'],
        'institutional_contracts': s['inst'],
        'paid_consumers': s['paid_cons'],
        'free_active_users': s['free_users'],
        'gtv_monthly_usd': gtv_m,
        'escrow_funds_liability_usd': escrow_liability_m,
        'recognized_rev_monthly_usd': recognized_rev_m,
        'recognized_rev_annual_usd': recognized_rev_m * 12.0,
        'infra_cloud_monthly_usd': infra_total_m,
        'creator_partner_cogs_monthly_usd': creator_partner_cogs_m + b2b_onboarding_cogs_m,
        'payment_dispute_monthly_usd': proc_disputes_m,
        'ts_support_monthly_usd': ts_support_m,
        'gross_profit_monthly_usd': gross_profit_m,
        'gross_margin_pct': gm_pct,
        'corp_opex_monthly_usd': corp_opex_m,
        'ebitda_monthly_usd': ebitda_m,
        'ebitda_margin_pct': ebitda_margin_pct,
        'capex_monthly_usd': capex_m,
        'est_cash_tax_monthly_usd': est_cash_tax_m,
        'operating_cash_flow_monthly_usd': operating_cash_flow_m,
        'free_cash_flow_monthly_usd': free_cash_flow_m,
        'ebitda_annual_usd': ebitda_m * 12.0,
        'fcf_annual_usd': free_cash_flow_m * 12.0,
        'working_capital_reserve_usd': wc_reserve,
        'assumed_b2b_monthly_churn_pct': s['monthly_churn'] * 100.0,
        'assumed_b2b_cac_usd': s['b2b_cac'],
        'implied_b2b_gross_ltv_usd': b2b_gross_ltv,
        'implied_ltv_cac_ratio': ltv_cac_ratio,
        'implied_cac_payback_months': cac_payback_mo,
        'steady_state_churn_repl_sm_usd': churn_repl_sm,
        'runway_months_on_250k': runway_250k,
        'runway_months_on_1m': runway_1m,
        'assumption_and_limit_note': s['note']
    }


def compute_company_scenarios():
    return [eval_scenario(s) for s in SCENARIO_SPECS]


# ==============================================================================
# PART 3: REPRODUCIBLE SENSITIVITY SWEEPS ON GROWTH BASE (S04) (PURE COMPUTE)
# ==============================================================================
def compute_sensitivity():
    base = next(s for s in SCENARIO_SPECS if s['id'] == 'S04')
    sweeps = []

    for g_pct in (0.0, 0.05, 0.10, 0.15, 0.30, 0.50):
        mod = {**base, 'gpu_share': g_pct, 'is_always_on_host': g_pct >= 0.15, 'occ_pct': 0.30 if g_pct >= 0.15 else 0.85}
        r = eval_scenario(mod)
        sweeps.append({
            'sweep_id': f'SW-GPU-{int(g_pct*100)}', 'parameter': 'Cloud GPU Streaming Share (%) [Scenario S04 Test]',
            'param_value': f'{int(g_pct*100)}% (occ {int(mod["occ_pct"]*100)}%)',
            'recognized_rev_m': r['recognized_rev_monthly_usd'],
            'infra_monthly_usd': r['infra_cloud_monthly_usd'],
            'gross_margin_pct': r['gross_margin_pct'],
            'ebitda_monthly_usd': r['ebitda_monthly_usd'],
            'free_cash_flow_monthly_usd': r['free_cash_flow_monthly_usd'],
        })

    for occ in (0.10, 0.25, 0.50, 0.75, 0.90):
        mod = {**base, 'gpu_share': 0.15, 'is_always_on_host': True, 'occ_pct': occ}
        r = eval_scenario(mod)
        sweeps.append({
            'sweep_id': f'SW-OCC-{int(occ*100)}', 'parameter': 'Always-On Room Occupancy (%) [Scenario S04 @ 15% GPU]',
            'param_value': f'{int(occ*100)}% occ @ 15% stream',
            'recognized_rev_m': r['recognized_rev_monthly_usd'],
            'infra_monthly_usd': r['infra_cloud_monthly_usd'],
            'gross_margin_pct': r['gross_margin_pct'],
            'ebitda_monthly_usd': r['ebitda_monthly_usd'],
            'free_cash_flow_monthly_usd': r['free_cash_flow_monthly_usd'],
        })

    for orgs in (250, 500, 1000, 1500, 2500, 5000):
        mod = {**base, 'b2b_orgs': orgs, 'inst': int(orgs * 0.03), 'paid_cons': orgs * 8}
        r = eval_scenario(mod)
        sweeps.append({
            'sweep_id': f'SW-SCALE-{orgs}', 'parameter': 'Paying B2B Organizations Count [Scenario S04 Test]',
            'param_value': f'{orgs} B2B orgs',
            'recognized_rev_m': r['recognized_rev_monthly_usd'],
            'infra_monthly_usd': r['infra_cloud_monthly_usd'],
            'gross_margin_pct': r['gross_margin_pct'],
            'ebitda_monthly_usd': r['ebitda_monthly_usd'],
            'free_cash_flow_monthly_usd': r['free_cash_flow_monthly_usd'],
        })

    for rf, claw in ((0.02, 0.001), (0.05, 0.003), (0.10, 0.010), (0.15, 0.020), (0.25, 0.035)):
        mod = {**base, 'is_mor_escrow': True, 'escrow_share_of_gtv': 0.25, 'ref_pct': rf, 'clawback_loss_pct': claw}
        r = eval_scenario(mod)
        sweeps.append({
            'sweep_id': f'SW-REF-{int(rf*100)}', 'parameter': 'MoR Escrow Refund & Clawback Shock (%) [S04 Switched to MoR]',
            'param_value': f'{int(rf*100)}% ref / {claw*100:.1f}% clawback',
            'recognized_rev_m': r['recognized_rev_monthly_usd'],
            'infra_monthly_usd': r['infra_cloud_monthly_usd'],
            'gross_margin_pct': r['gross_margin_pct'],
            'ebitda_monthly_usd': r['ebitda_monthly_usd'],
            'free_cash_flow_monthly_usd': r['free_cash_flow_monthly_usd'],
        })

    return sweeps


def main():
    p05_rows = compute_phase05_restructuring()
    sc_rows = compute_company_scenarios()
    sw_rows = compute_sensitivity()
    write_csv('phase05_restructured', p05_rows)
    write_csv('company_scenarios', sc_rows)
    write_csv('sensitivity_matrix', sw_rows)
    print(f'Generated {len(p05_rows)} restructured Phase 05 rows, {len(sc_rows)} company scenarios, and {len(sw_rows)} sensitivity sweeps cleanly.')


if __name__ == '__main__':
    main()
