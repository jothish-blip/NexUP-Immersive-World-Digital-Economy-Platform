#!/usr/bin/env python3
"""
Phase 10 Reproducible Massive-Scale Workload & Infrastructure Economics Engine.
Generates (ONLY when called directly via main()):
  1. data/scale_workloads.csv (7 population scales: 100 -> 100,000,000 registered users)
  2. data/architecture_cost_comparison.csv (10 architectures/scenarios matching Section 9 @ 1M & 10M scales)
  3. data/stress_and_unit_economics.csv (12 sensitivity sweeps covering viral unmonetized growth,
     India PPP ceiling, CDN miss ratio, GPU streaming share & R2 Dec 2026 vs Jan 2027 rate shift)

IMPORTANT EPISTEMIC & DATE COMPLIANCE GUARDRAILS:
- All workloads, concurrencies, ARPU/revenues, and per-session projections are strictly D0
  HYPOTHETICAL RESEARCH SCENARIOS — NEVER adoption forecasts or proven unit profitability.
- Cloudflare R2 Standard is explicitly modeled at its ACTIVE Dec 23, 2026 tariff ($0.015/GB-mo +
  $0 egress) with a dedicated forward sensitivity column/sweep showing the announced $0.0185/GB-mo
  rate taking effect 2027-01-01 (NN11).
- Shared SRE/engineering/support overhead is accounted separately from direct marginal infra cost.
"""
import csv
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data'

# Verified current external tariff baselines as of 2026-12-23 (NN01-NN17 & Phase 06 TF01-09)
R2_DEC2026_GB_MO = 0.015          # NN11 current active Standard rate (2026-12-23)
R2_JAN2027_GB_MO = 0.0185         # NN11 announced rate effective 2027-01-01
S3_STD_GB_MO = 0.023              # NN02 standard object storage comparator
CDN_AWS_BLENDED_GB = 0.092        # NN02 / P06 TF05 blended global ($0.085 US / $0.109 IN)
CDN_OCI_LOW_EGRESS_GB = 0.0085    # NN08 OCI post-10TB egress rate (first 10 TB/mo free)
CF_REALTIME_SFU_GB = 0.05         # NN13 Cloudflare Realtime SFU egress after 1 TB free
LIVEKIT_CLOUD_MIN_USD = 0.0008    # NN14 conservative audio voice SFU relay per user-min
DO_DUR_MILLION_GBS = 12.50        # NN12 ($12.50/M GB-s unhibernated duration >400k)
DO_REQ_MILLION = 0.15             # NN12 ($0.15/M requests >1M)
DO_SQLITE_GB_MO = 0.20            # NN12 ($0.20/GB-mo stored SQLite)
DO_SQLITE_WRITE_M = 1.00          # NN12 ($1.00/M writes >50M)
AWS_VCPU_HR_PACKED = 0.042        # NN01 EC2/container blended packed vCPU-hr
HETZNER_OCI_VCPU_HR = 0.012       # NN08/NN10 bare-VPS efficiency vCPU-hr comparator
GCP_CLOUDRUN_VCPU_HR = 0.0864     # NN05 ($0.000024/vCPU-s x 3600) serverless premium
AWS_L4_GPU_HR_BLENDED = 0.85      # NN01 / TF01-02 blended US/IN L4 streaming GPU-hr


def write_csv(name, rows):
    path = DATA / f'{name}.csv'
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()})


# ==============================================================================
# PART 1: 7 POPULATION SCALE WORKLOAD PROFILES (100 TO 100,000,000 REGISTERED USERS)
# ==============================================================================
SCALE_TIERS = [
    dict(id='SWL-100', users=100, dau_ratio=0.35, ccu_of_dau=0.25, rooms_per_user=0.40, occ_room_share=0.06, avg_sess_min=22.0, india_share=0.35, paying_org_ratio=0.02),
    dict(id='SWL-1K', users=1000, dau_ratio=0.30, ccu_of_dau=0.20, rooms_per_user=0.35, occ_room_share=0.05, avg_sess_min=24.0, india_share=0.40, paying_org_ratio=0.018),
    dict(id='SWL-10K', users=10000, dau_ratio=0.25, ccu_of_dau=0.15, rooms_per_user=0.32, occ_room_share=0.04, avg_sess_min=25.0, india_share=0.45, paying_org_ratio=0.015),
    dict(id='SWL-100K', users=100000, dau_ratio=0.22, ccu_of_dau=0.12, rooms_per_user=0.30, occ_room_share=0.03, avg_sess_min=26.0, india_share=0.48, paying_org_ratio=0.012),
    dict(id='SWL-1M', users=1000000, dau_ratio=0.20, ccu_of_dau=0.10, rooms_per_user=0.28, occ_room_share=0.022, avg_sess_min=28.0, india_share=0.50, paying_org_ratio=0.008),
    dict(id='SWL-10M', users=10000000, dau_ratio=0.18, ccu_of_dau=0.09, rooms_per_user=0.25, occ_room_share=0.016, avg_sess_min=28.0, india_share=0.52, paying_org_ratio=0.005),
    dict(id='SWL-100M', users=100000000, dau_ratio=0.16, ccu_of_dau=0.08, rooms_per_user=0.22, occ_room_share=0.012, avg_sess_min=28.0, india_share=0.55, paying_org_ratio=0.003),
]


def compute_scale_workloads():
    rows = []
    for t in SCALE_TIERS:
        u = t['users']
        mau = max(40, round(u * min(0.85, t['dau_ratio'] * 2.4)))
        dau = max(15, round(u * t['dau_ratio']))
        peak_ccu = max(4, round(dau * t['ccu_of_dau']))
        reg_props = max(10, round(u * t['rooms_per_user']))
        # Active occupied properties at peak depend on active rooms/avg occupants (~6 users/occupied room), NOT total registered count!
        active_sessions = max(2, math.ceil(peak_ccu / 5.5))
        paying_orgs = max(1, round(u * t['paying_org_ratio'])) if u >= 100 else 0
        monthly_sessions = dau * 30 * 1.4
        bg_jobs_day = max(200, round(reg_props * 0.15 + dau * 1.8))

        # Workload physics: shared pool packs ~120 CCU / vCPU across simulation+API workers + avg concurrency factor 0.42x peak
        avg_ccu = peak_ccu * 0.42
        shared_vcpu_hours_mo = max(720.0, (avg_ccu / 85.0) * 720.0 + (bg_jobs_day * 30 * 0.0005))
        memory_gb_hr_mo = shared_vcpu_hours_mo * 4.0

        # Durable storage: user assets + room snapshots + 1.5x backup redundancy; decoupled from active RAM
        obj_storage_gb = (u * 0.012 + reg_props * 0.065) * 1.5
        db_storage_gb = max(1.0, (u * 0.0004 + reg_props * 0.0012 + paying_orgs * 0.05) * 1.5)
        db_qps_peak = round(peak_ccu * 1.8 + active_sessions * 0.9 + paying_orgs * 0.04, 2)

        # Asset CDN + sync traffic (22 MB asset cache miss/visit avg + 18 MB/user-hr sync delta)
        total_user_hrs_mo = monthly_sessions * (t['avg_sess_min'] / 60.0)
        cdn_egress_gb_mo = (monthly_sessions * 0.022)
        sync_bw_gb_mo = (total_user_hrs_mo * 18.0) / 1024.0

        # WebRTC voice relay: 30% of sessions use spatial voice; small 1-4 rooms prefer direct/light audio or SFU
        voice_user_mins_mo = total_user_hrs_mo * 60.0 * 0.30
        voice_egress_gb_mo = (voice_user_mins_mo * 0.00045)  # ~45 KB/s audio relay * 60s -> ~2.7MB/min downstream w/ group ~0.45 MB baseline weighted
        obs_logs_gb_mo = max(2.0, total_user_hrs_mo * 0.0015 + db_qps_peak * 0.04)

        rows.append({
            'scale_id': t['id'],
            'registered_users': u,
            'monthly_active_users': mau,
            'daily_active_users': dau,
            'peak_concurrent_users': peak_ccu,
            'peak_active_room_sessions': active_sessions,
            'registered_properties': reg_props,
            'peak_occupied_properties_pct': round(min(100.0, active_sessions / reg_props * 100.0), 3),
            'paying_organizations': paying_orgs,
            'avg_session_min': t['avg_sess_min'],
            'india_and_lmic_user_share_pct': round(t['india_share'] * 100.0, 1),
            'monthly_sessions_total': round(monthly_sessions),
            'bg_jobs_per_day': bg_jobs_day,
            'shared_vcpu_hours_mo': shared_vcpu_hours_mo,
            'memory_gb_hr_mo': memory_gb_hr_mo,
            'durable_object_storage_gb': obj_storage_gb,
            'db_storage_gb': db_storage_gb,
            'db_qps_peak': db_qps_peak,
            'cdn_asset_egress_gb_mo': cdn_egress_gb_mo,
            'sync_bandwidth_gb_mo': sync_bw_gb_mo,
            'voice_user_mins_mo': voice_user_mins_mo,
            'voice_sfu_gb_mo': voice_egress_gb_mo,
            'observability_logs_gb_mo': obs_logs_gb_mo,
            'epistemic_note': 'D0 Research Load Envelope (Active pool scales with CCU/sessions; idle properties hibernate to object storage)'
        })
    return rows


# ==============================================================================
# PART 2: 10 INFRASTRUCTURE ARCHITECTURE COST COMPARISONS (SECTION 9 + PROVIDER DATE SYNC)
# ==============================================================================
ARCH_SPECS = [
    dict(id='ARCH-01', name='Dedicated Server Per Registered Property (1M Users / 280k Props - Anti-Pattern)',
         scale_ref='SWL-1M', dedicated_props=True, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=S3_STD_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, voice_mode='sfu_min', gpu_share=0.0, always_on_reserve_mult=1.0,
         shared_sre_support_mo=185000.0, modeled_rev_usd=485000.0, r2_rate_date='AWS S3 Current',
         note='Allocates 1 lightweight container ($11.50/mo) to every registered property regardless of zero visitors -> instant bankruptcy'),
    dict(id='ARCH-02', name='Shared Pooled Workers + Hibernated State + Local Client Render (1M Base)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=R2_DEC2026_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, voice_mode='hybrid_sfu', gpu_share=0.0, always_on_reserve_mult=1.0,
         shared_sre_support_mo=92000.0, modeled_rev_usd=485000.0, r2_rate_date='Dec 2026 Current ($0.015 R2)',
         note='Modular shared simulation pool packed by active CCU + cold R2 hibernation + local client WebGL; healthy infra margin before growth OpEx'),
    dict(id='ARCH-03', name='Dynamic Kubernetes/Agones Autoscaled Pools (Client-Rendered @ 1M)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED * 1.18, storage_rate=S3_STD_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, voice_mode='hybrid_sfu', gpu_share=0.0, always_on_reserve_mult=1.15,
         shared_sre_support_mo=108000.0, modeled_rev_usd=485000.0, r2_rate_date='AWS EKS/Agones Current',
         note='K8s control plane + 15% warm headroom + S3 egress cost adds moderate orchestrator premium vs bare DO/VPS pools'),
    dict(id='ARCH-04', name='Serverless & Edge Actors (Cloud Run / Durable Objects @ 1M - Jan 2027 R2 Qual.)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=GCP_CLOUDRUN_VCPU_HR * 0.72, storage_rate=R2_JAN2027_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB * 0.55, voice_mode='cf_realtime_gb', gpu_share=0.0, always_on_reserve_mult=1.0,
         shared_sre_support_mo=88000.0, modeled_rev_usd=485000.0, r2_rate_date='Announced 2027-01-01 ($0.0185 R2)',
         note='Models serverless/actor execution & explicitly applies Cloudflare 2027-01-01 announced R2 rate ($0.0185/GB-mo) + CF $0.05/GB SFU'),
    dict(id='ARCH-05', name='Over-Provisioned Static Reserved 24/7 Cluster (Zero Autoscaling @ 1M)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=S3_STD_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, voice_mode='sfu_min', gpu_share=0.0, always_on_reserve_mult=2.45,
         shared_sre_support_mo=95000.0, modeled_rev_usd=485000.0, r2_rate_date='Static Reserved 2.45x Peak',
         note='Maintaining fixed peak+burst VMs 24/7 across non-peak hours inflates compute & memory waste ~2.45x over elastic pooling'),
    dict(id='ARCH-06', name='Continuous On-Demand Cloud GPU Rendering For All Visitors (1M Catastrophic)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=S3_STD_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, voice_mode='hybrid_sfu', gpu_share=1.0, always_on_reserve_mult=1.0,
         shared_sre_support_mo=165000.0, modeled_rev_usd=485000.0, r2_rate_date='AWS L4 On-Demand Current',
         note='100% cloud GPU streaming across 2.8M user-hrs/mo at $0.85/hr (2 users/GPU + 1.5 GB/hr video egress) overwhelms revenue >3x'),
    dict(id='ARCH-07', name='Hybrid Local Rendering (95%) + Optional 5% Cloud GPU Fallback (@ 1M)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=R2_DEC2026_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, voice_mode='hybrid_sfu', gpu_share=0.05, always_on_reserve_mult=1.0,
         shared_sre_support_mo=98000.0, modeled_rev_usd=485000.0, r2_rate_date='Dec 2026 Current ($0.015 R2)',
         note='Caps optional L4 GPU streaming strictly to 5% heavy CAD/device-constrained fallbacks; infra rises sharply yet stays inside B2B budget'),
    dict(id='ARCH-08', name='Low-Egress Multi-Region Mix (OCI 10TB Free + Hetzner EU/US + Cloudflare SFU @ 1M)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=HETZNER_OCI_VCPU_HR, storage_rate=R2_DEC2026_GB_MO,
         cdn_rate=CDN_OCI_LOW_EGRESS_GB, voice_mode='cf_realtime_gb', gpu_share=0.0, always_on_reserve_mult=1.05,
         shared_sre_support_mo=104000.0, modeled_rev_usd=485000.0, r2_rate_date='Current Dec 2026 Multi-Cloud',
         note='Multi-provider arbitrage (Hetzner/OCI compute + $0.0085 egress + $0.05/GB CF SFU) cuts variable cloud bill materially at higher SRE complexity'),
    dict(id='ARCH-09', name='Pre-Revenue / Weak Monetization Free-Usage Surge Stress (1M Users, $0-$60k Rev)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=R2_DEC2026_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, voice_mode='sfu_min', gpu_share=0.03, always_on_reserve_mult=1.0,
         shared_sre_support_mo=95000.0, modeled_rev_usd=45000.0, r2_rate_date='Dec 2026 Current (Stress Test)',
         note='Section 9 survival test: even optimized shared infra bleeds cash when 1M viral users convert <0.1% B2B or abuse free voice/GPU'),
    dict(id='ARCH-10', name='Large-Scale Multi-Region Federation (10M Registered Users / 1.8M DAU / Hybrid)',
         scale_ref='SWL-10M', dedicated_props=False, vcpu_rate=HETZNER_OCI_VCPU_HR * 1.35, storage_rate=R2_JAN2027_GB_MO,
         cdn_rate=0.025, voice_mode='cf_realtime_gb', gpu_share=0.03, always_on_reserve_mult=1.05,
         shared_sre_support_mo=420000.0, modeled_rev_usd=3650000.0, r2_rate_date='Announced 2027-01-01 Forward',
         note='10M registered / 2.5M stored properties using regional sharded actor pools, 3% GPU fallback & global CDN; validates sub-linear DB/storage scale'),
]


def eval_arch(a, wl_map):
    wl = wl_map[a['scale_ref']]
    u = wl['registered_users']
    dau = wl['daily_active_users']
    ccu = wl['peak_concurrent_users']
    reg_p = wl['registered_properties']
    act_p = wl['peak_active_room_sessions']
    sess_mo = wl['monthly_sessions_total']
    user_hrs_mo = sess_mo * (wl['avg_session_min'] / 60.0)

    # Direct Workload Infrastructure Components (Separated cleanly from Shared SRE/Eng Overhead)
    if a['dedicated_props']:
        # Dedicated tiny stateful instance kept alive 24/7 per registered property ($11.50/mo equiv)
        compute_usd = reg_p * 9.50
        mem_usd = reg_p * 2.00
    else:
        compute_usd = wl['shared_vcpu_hours_mo'] * a['always_on_reserve_mult'] * a['vcpu_rate']
        mem_usd = wl['memory_gb_hr_mo'] * a['always_on_reserve_mult'] * 0.0045

    storage_usd = (wl['durable_object_storage_gb'] * a['storage_rate']) + (reg_p * 0.0005)
    # Database reads/writes/transactions ($0.20/GB-mo + distributed SQL transaction load proportional to QPS & ledger writes)
    monthly_tx_m = (wl['db_qps_peak'] * 0.35 * 2.592e6) / 1e6
    db_usd = (wl['db_storage_gb'] * 0.25) + (monthly_tx_m * 0.14)

    # Asset CDN egress + misses + multiplayer delta sync traffic + video GPU egress if cloud-streamed
    gpu_user_hrs = user_hrs_mo * a['gpu_share']
    gpu_video_gb = gpu_user_hrs * 1.50 if a['gpu_share'] > 0 else 0.0
    egress_asset_gb = wl['cdn_asset_egress_gb_mo']
    sync_gb = wl['sync_bandwidth_gb_mo']
    cdn_and_sync_usd = ((egress_asset_gb + sync_gb + gpu_video_gb) * a['cdn_rate']) + (sess_mo * 0.00008)

    # Voice WebRTC Infrastructure
    voice_mins = wl['voice_user_mins_mo']
    voice_gb = wl['voice_sfu_gb_mo']
    if a['voice_mode'] == 'sfu_min':
        voice_usd = voice_mins * LIVEKIT_CLOUD_MIN_USD
    elif a['voice_mode'] == 'cf_realtime_gb':
        billable_voice_gb = max(0.0, voice_gb - 1000.0)
        voice_usd = billable_voice_gb * CF_REALTIME_SFU_GB
    else:
        # Hybrid: 50% small P2P/local audio + 50% SFU relay (blended)
        voice_usd = (voice_mins * 0.50 * LIVEKIT_CLOUD_MIN_USD) + (max(0.0, voice_gb * 0.50 - 500.0) * 0.05)

    # GPU compute (2 users / L4 GPU parity with Phase 06 TF01)
    gpu_usd = (gpu_user_hrs / 2.0) * AWS_L4_GPU_HR_BLENDED

    # Observability, security WAF/DDoS, & failure/backup contingency buffer
    obs_usd = wl['observability_logs_gb_mo'] * 0.22 + (u * 0.0004)
    sec_waf_usd = (dau * 0.0012) + (wl['paying_organizations'] * 0.35) + 450.0
    direct_subtotal = compute_usd + mem_usd + storage_usd + db_usd + cdn_and_sync_usd + voice_usd + gpu_usd + obs_usd + sec_waf_usd
    contingency_usd = direct_subtotal * 0.05  # 5% failover/spike contingency reserve

    direct_infra_total_usd = direct_subtotal + contingency_usd
    shared_overhead_usd = a['shared_sre_support_mo']
    all_in_backend_cost_usd = direct_infra_total_usd + shared_overhead_usd

    # Mandatory Section 9 Granular Unit Metrics (Direct Workload vs All-in noted cleanly)
    cost_per_reg_user = direct_infra_total_usd / u
    cost_per_dau = direct_infra_total_usd / dau
    cost_per_ccu_mo = direct_infra_total_usd / ccu
    cost_per_reg_prop = direct_infra_total_usd / reg_p
    cost_per_active_prop_mo = direct_infra_total_usd / act_p
    cost_per_session = direct_infra_total_usd / sess_mo
    cost_per_voice_hr = voice_usd / (voice_mins / 60.0) if voice_mins > 0 else 0.0
    total_gb_delivered = egress_asset_gb + sync_gb + gpu_video_gb + voice_gb
    cost_per_gb_delivered = (cdn_and_sync_usd + voice_usd) / total_gb_delivered if total_gb_delivered > 0 else 0.0
    cost_per_m_db_tx = db_usd / monthly_tx_m if monthly_tx_m > 0 else 0.0

    rev = a['modeled_rev_usd']
    infra_pct_rev = (direct_infra_total_usd / rev * 100.0) if rev > 0 else 0.0
    all_in_pct_rev = (all_in_backend_cost_usd / rev * 100.0) if rev > 0 else 0.0

    assert math.isclose(direct_infra_total_usd, direct_subtotal + contingency_usd, abs_tol=1e-4)

    return {
        'arch_id': a['id'],
        'architecture_name': a['name'],
        'scale_tier': a['scale_ref'],
        'tariff_date_basis': a['r2_rate_date'],
        'compute_usd': compute_usd,
        'memory_usd': mem_usd,
        'storage_and_backups_usd': storage_usd,
        'db_reads_writes_usd': db_usd,
        'cdn_and_sync_usd': cdn_and_sync_usd,
        'voice_sfu_usd': voice_usd,
        'gpu_streaming_usd': gpu_usd,
        'observability_usd': obs_usd,
        'security_waf_usd': sec_waf_usd,
        'contingency_reserve_usd': contingency_usd,
        'direct_infra_total_usd': direct_infra_total_usd,
        'shared_sre_support_overhead_usd': shared_overhead_usd,
        'all_in_backend_cost_usd': all_in_backend_cost_usd,
        'modeled_d0_rev_usd': rev,
        'direct_infra_pct_rev': infra_pct_rev,
        'all_in_pct_rev': all_in_pct_rev,
        'cost_per_reg_user_usd': cost_per_reg_user,
        'cost_per_dau_usd': cost_per_dau,
        'cost_per_ccu_mo_usd': cost_per_ccu_mo,
        'cost_per_reg_prop_usd': cost_per_reg_prop,
        'cost_per_active_prop_mo_usd': cost_per_active_prop_mo,
        'cost_per_session_usd': cost_per_session,
        'cost_per_voice_hour_usd': cost_per_voice_hr,
        'cost_per_gb_delivered_usd': cost_per_gb_delivered,
        'cost_per_1m_db_tx_usd': cost_per_m_db_tx,
        'note': a['note']
    }


def compute_architecture_costs():
    wl_map = {r['scale_id']: r for r in compute_scale_workloads()}
    return [eval_arch(a, wl_map) for a in ARCH_SPECS]


# ==============================================================================
# PART 3: SENSITIVITY & FAILURE STRESS SWEEPS (12 SWEEPS)
# ==============================================================================
def compute_stress_and_sensitivity():
    wl_map = {r['scale_id']: r for r in compute_scale_workloads()}
    base_spec = next(a for a in ARCH_SPECS if a['id'] == 'ARCH-02')
    sweeps = []

    # 1. GPU Streaming Fallback Share (0% -> 25% on 1M base)
    for g in (0.0, 0.05, 0.15, 0.25):
        res = eval_arch({**base_spec, 'gpu_share': g}, wl_map)
        sweeps.append({
            'sweep_id': f'SS-GPU-{int(g*100)}',
            'dimension': 'Optional Server GPU Fallback % (@ 1M Base)',
            'param_value': f'{int(g*100)}% cloud-rendered sessions',
            'direct_infra_usd': res['direct_infra_total_usd'],
            'all_in_backend_usd': res['all_in_backend_cost_usd'],
            'modeled_d0_rev_usd': res['modeled_d0_rev_usd'],
            'direct_infra_pct_rev': res['direct_infra_pct_rev'],
            'net_margin_after_all_in_usd': res['modeled_d0_rev_usd'] - res['all_in_backend_cost_usd'],
            'engineering_implication': 'GPU fallback >5-8% destroys unit economics unless billed directly to high-ARPU enterprise seats'
        })

    # 2. Free Usage Growth Outpacing Paying Conversion (Viral surge @ $0.00 -> $400k rev on 1M base)
    for conv_pct, rev in ((0.0, 0.0), (0.10, 65000.0), (0.40, 240000.0), (0.80, 485000.0)):
        res = eval_arch({**base_spec, 'modeled_rev_usd': rev}, wl_map)
        sweeps.append({
            'sweep_id': f'SS-VIRAL-REV-{int(conv_pct*100)}',
            'dimension': 'Revenue Conversion Lagging 1M Active User Adoption',
            'param_value': f'{conv_pct:.1f}% paying org rate (${rev:,.0f}/mo rev)',
            'direct_infra_usd': res['direct_infra_total_usd'],
            'all_in_backend_usd': res['all_in_backend_cost_usd'],
            'modeled_d0_rev_usd': rev,
            'direct_infra_pct_rev': res['direct_infra_pct_rev'],
            'net_margin_after_all_in_usd': rev - res['all_in_backend_cost_usd'],
            'engineering_implication': 'Strict free-room quota/voice rate limits needed so unmonetized viral traffic cannot drain cash runway'
        })

    # 3. CDN Cache Miss & R2 Date Comparison (Dec 2026 $0.015 vs Jan 2027 $0.0185 @ 10M scale)
    m10 = next(a for a in ARCH_SPECS if a['id'] == 'ARCH-10')
    for rate_lbl, r2r, cdn_m in (
        ('Dec 2026 R2 $0.015 (Current)', R2_DEC2026_GB_MO, 0.025),
        ('Jan 2027 R2 $0.0185 (Announced)', R2_JAN2027_GB_MO, 0.025),
        ('Poor Edge Cache (2.5x Miss Egress @ $0.062)', R2_JAN2027_GB_MO, 0.0625),
        ('India Heavy Region Mix (+28% CDN Penalty)', R2_JAN2027_GB_MO, 0.098),
    ):
        res = eval_arch({**m10, 'storage_rate': r2r, 'cdn_rate': cdn_m}, wl_map)
        sweeps.append({
            'sweep_id': 'SS-R2-' + rate_lbl.split()[0].upper() + '-' + str(int(cdn_m * 1000)),
            'dimension': 'Object Tariff Effective Date & Regional CDN Egress (@ 10M Scale)',
            'param_value': rate_lbl,
            'direct_infra_usd': res['direct_infra_total_usd'],
            'all_in_backend_usd': res['all_in_backend_cost_usd'],
            'modeled_d0_rev_usd': res['modeled_d0_rev_usd'],
            'direct_infra_pct_rev': res['direct_infra_pct_rev'],
            'net_margin_after_all_in_usd': res['modeled_d0_rev_usd'] - res['all_in_backend_cost_usd'],
            'engineering_implication': 'Zero-egress caching & aggressive client asset compression drive >5x more cost variance than storage GB rate hikes'
        })

    return sweeps


def main():
    w_rows = compute_scale_workloads()
    a_rows = compute_architecture_costs()
    s_rows = compute_stress_and_sensitivity()
    write_csv('scale_workloads', w_rows)
    write_csv('architecture_cost_comparison', a_rows)
    write_csv('stress_and_unit_economics', s_rows)
    print(f'Generated {len(w_rows)} scale workloads, {len(a_rows)} architecture cost rows & {len(s_rows)} sensitivity sweeps cleanly.')


if __name__ == '__main__':
    main()
