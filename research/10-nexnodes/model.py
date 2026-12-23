#!/usr/bin/env python3
"""
Phase 10 Reproducible Massive-Scale Workload & Infrastructure Economics Engine
(Audited & Corrected During Phase 11 Pre-Execution Audit).

Generates (ONLY when called directly via main()):
  1. data/scale_workloads.csv (7 population scales: 100 -> 100,000,000 registered users)
  2. data/architecture_cost_comparison.csv (10 architectures/scenarios matching Section 9 @ 1M & 10M scales)
  3. data/stress_and_unit_economics.csv (sensitivity sweeps + full-company P06/P09 P&L GPU sweeps)
  4. data/audit_and_correction_register.csv (traceable Phase 10 -> Phase 11 audit issues, baseline vs corrected figures)

CRITICAL AUDIT CORRECTIONS & PRESERVED BASELINE LINEAGE:
- Concurrency (P10-AUD-01): True time-averaged concurrent users is derived strictly via Little's Law:
  `true_avg_ccu = monthly_sessions * avg_session_min / 43,200` (5,444.44 at SWL-1M, NOT 8,400 = peak * 0.42).
  Elastic capacity headroom (`1.25x`) is separated explicitly into `reserve_headroom_mult`. Original
  pre-correction values (`baseline_p10_*`) are preserved side by side.
- Voice Derivation (P10-AUD-02): Reconciles the contradictory `45 KB/s -> 2.7 MB/min` vs `0.45 MB/min` comment.
  Explicitly models Opus `32 kbps` speech + `16 kbps` RTP/UDP/SRTP header (`48 kbps = 0.36 MB/min` per active
  speaker stream), VAD weighted room fan-out (`1.45` active streams/min = `0.522 MB/min`), and `15%` NAT TURN
  double-relay (`0.0783 MB/min` -> `0.6003 MB/min` decimal), while tracking the continuous `45 KB/s` (`2.70 MB/min`)
  unmuted no-VAD ceiling separately.
- Cache vs Transport vs OCI Free Tier & 22 vs 25 MB (P10-AUD-03): Reconciles the `<25 MB` scene ceiling
  (`RAW_SCENE_CEILING_MB = 25.0`) with `12%` local browser/IndexedDB reuse -> `22.0 MB` over-the-wire CDN egress;
  splits `85%` CDN edge cache hits from `15%` origin-fill misses (`origin_miss_egress_usd`), separates real-time
  `sync_bandwidth` transport (`realtime_sync_transport_usd`) and voice (`voice_sfu_usd`), and deducts Oracle Cloud's
  `10 TB/month` (`10,000 GB`) free public outbound egress allowance in `ARCH-08`.
- GPU Sensitivity + Full Business Costs (P10-AUD-04): Evaluates `SS-GPU-*` sensitivity INCLUDING Phase 06/09
  non-infra business costs (payment fees, creator share net-of-overlap, T&S/onboarding, incremental Corp OpEx
  minus `$92k` Phase 10 SRE to avoid double-counting, CapEx & `22%` tax) across both `$485k/mo` (`P10 SWL-1M`)
  and `$3.43M/mo` (`P06 S13`). Explicitly labels any `5-8%` GPU ceiling strictly as an unvalidated `D0` hypothesis.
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
S3_ORIGIN_EGRESS_GB = 0.090       # NN02 S3 -> external internet/CDN origin miss egress rate
CDN_AWS_BLENDED_GB = 0.092        # NN02 / P06 TF05 blended global ($0.085 US / $0.109 IN)
CDN_EDGE_R2_BLENDED_GB = 0.072    # Edge CDN delivery excluding free R2 origin miss fill
CDN_OCI_LOW_EGRESS_GB = 0.0085    # NN08 OCI post-10TB egress rate (first 10,000 GB/mo free)
OCI_FREE_EGRESS_GB_MO = 10000.0   # NN08 verified 10 TB/month free public outbound internet transfer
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

# Explicit Workload & Media Physical Derivation Constants (Phase 10 Audit Corrections)
MINUTES_PER_30D_MONTH = 43200.0
ELASTIC_HEADROOM_MULT = 1.25      # Diurnal burst & pod warm buffer over true time-averaged CCU
RAW_SCENE_CEILING_MB = 25.0       # Unified P09 HS11 / P10 / P11 max first-visit scene budget (decimal MB)
CLIENT_LOCAL_CACHE_SKIP = 0.12    # 12% local IndexedDB/HTTP asset reuse -> 22.0 MB wire CDN request/visit
EDGE_CDN_HIT_RATIO = 0.85         # 85% edge cache hit -> 15% origin shield fetch
OPUS_TOTAL_BITRATE_KBPS = 48.0    # 32 kbps Opus voice + 16 kbps RTP/SRTP/UDP header = 6.0 KB/s = 0.36 MB/min
VOICE_STREAM_MB_MIN = 0.36        # 6.0 KB/s * 60s = 0.36 MB/min per continuous unmuted speaker stream
VOICE_FANOUT_STREAMS = 1.45       # Weighted active speakers heard w/ DTX/VAD across room sizes
VOICE_TURN_RELAY_MULT = 0.15      # 15% symmetric NAT/firewall TURN double-relay transport overhead
VOICE_CORRECTED_MB_MIN = round(VOICE_STREAM_MB_MIN * VOICE_FANOUT_STREAMS * (1.0 + VOICE_TURN_RELAY_MULT), 4)  # 0.6003 MB/min
VOICE_UNMUTED_45KBPS_MB_MIN = 2.7 # 45 KB/s continuous multi-speaker without VAD = 2.70 MB/min (decimal)

# Non-infra Business Costs Reconciled to Phase 06 S04 (avoiding $92k SRE double counting)
P06_S04_PROC_DISPUTES_RATIO = 0.032
P06_S04_CREATOR_SHARE_RATIO = 0.080
P06_S04_ONBOARD_SUPPORT_NET_USD = 52964.0  # Full P06 S04 T&S/Support ($30,464) + B2B Onboarding ($22,500); zero double-subtraction
P06_S04_CORP_OPEX_NET_SRE_USD = 230000.0   # $322k Corp OpEx (R&D/S&M/G&A) minus $92k P10 SRE deducted strictly ONCE
P06_S04_CAPEX_USD = 4050.0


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
        active_sessions = max(2, math.ceil(peak_ccu / 5.5))
        paying_orgs = max(1, round(u * t['paying_org_ratio'])) if u >= 100 else 0
        monthly_sessions = dau * 30 * 1.4
        bg_jobs_day = max(200, round(reg_props * 0.15 + dau * 1.8))

        # AUD-01 FIXED: True time-averaged concurrent users via Little's Law (sessions * min / 43,200)
        true_avg_ccu = (monthly_sessions * t['avg_sess_min']) / MINUTES_PER_30D_MONTH
        baseline_p10_avg_ccu = peak_ccu * 0.42
        effective_provisioned_ccu = true_avg_ccu * ELASTIC_HEADROOM_MULT
        shared_vcpu_hours_mo = max(720.0, (effective_provisioned_ccu / 85.0) * 720.0 + (bg_jobs_day * 30 * 0.0005))
        baseline_p10_vcpu_hours_mo = max(720.0, (baseline_p10_avg_ccu / 85.0) * 720.0 + (bg_jobs_day * 30 * 0.0005))
        memory_gb_hr_mo = shared_vcpu_hours_mo * 4.0

        # Durable storage: decoupled from active RAM
        obj_storage_gb = (u * 0.012 + reg_props * 0.065) * 1.5
        db_storage_gb = max(1.0, (u * 0.0004 + reg_props * 0.0012 + paying_orgs * 0.05) * 1.5)
        db_qps_peak = round(peak_ccu * 1.8 + active_sessions * 0.9 + paying_orgs * 0.04, 2)

        # AUD-03 FIXED: 25 MB scene cap * (1 - 12% local cache) = 22 MB wire request; 85% edge hit / 15% origin miss
        total_user_hrs_mo = monthly_sessions * (t['avg_sess_min'] / 60.0)
        wire_scene_mb = RAW_SCENE_CEILING_MB * (1.0 - CLIENT_LOCAL_CACHE_SKIP)  # 22.0 MB
        cdn_egress_gb_mo = (monthly_sessions * (wire_scene_mb / 1000.0))        # decimal GB
        origin_miss_gb_mo = cdn_egress_gb_mo * (1.0 - EDGE_CDN_HIT_RATIO)
        sync_bw_gb_mo = (total_user_hrs_mo * 18.0) / 1000.0                     # decimal GB parity (18 MB/user-hr)
        baseline_p10_sync_bw_gb_mo = (total_user_hrs_mo * 18.0) / 1024.0

        # AUD-02 FIXED: Explicit Opus 48 kbps (0.36 MB/min) * 1.45 VAD fanout + 15% TURN = 0.6003 MB/min
        voice_user_mins_mo = total_user_hrs_mo * 60.0 * 0.30
        voice_raw_media_gb_mo = voice_user_mins_mo * (VOICE_STREAM_MB_MIN * VOICE_FANOUT_STREAMS / 1000.0)
        voice_turn_relay_gb_mo = voice_raw_media_gb_mo * VOICE_TURN_RELAY_MULT
        voice_egress_gb_mo = voice_raw_media_gb_mo + voice_turn_relay_gb_mo
        voice_unmuted_45kbps_gb_mo = voice_user_mins_mo * (VOICE_UNMUTED_45KBPS_MB_MIN / 1000.0)
        baseline_p10_voice_sfu_gb_mo = voice_user_mins_mo * 0.00045
        obs_logs_gb_mo = max(2.0, total_user_hrs_mo * 0.0015 + db_qps_peak * 0.04)

        rows.append({
            'scale_id': t['id'],
            'registered_users': u,
            'monthly_active_users': mau,
            'daily_active_users': dau,
            'peak_concurrent_users': peak_ccu,
            'true_avg_ccu': true_avg_ccu,
            'reserve_headroom_mult': ELASTIC_HEADROOM_MULT,
            'effective_provisioned_ccu': effective_provisioned_ccu,
            'baseline_p10_avg_ccu': baseline_p10_avg_ccu,
            'peak_active_room_sessions': active_sessions,
            'registered_properties': reg_props,
            'peak_occupied_properties_pct': round(min(100.0, active_sessions / reg_props * 100.0), 3),
            'paying_organizations': paying_orgs,
            'avg_session_min': t['avg_sess_min'],
            'india_and_lmic_user_share_pct': round(t['india_share'] * 100.0, 1),
            'monthly_sessions_total': round(monthly_sessions),
            'bg_jobs_per_day': bg_jobs_day,
            'shared_vcpu_hours_mo': shared_vcpu_hours_mo,
            'baseline_p10_vcpu_hours_mo': baseline_p10_vcpu_hours_mo,
            'memory_gb_hr_mo': memory_gb_hr_mo,
            'durable_object_storage_gb': obj_storage_gb,
            'db_storage_gb': db_storage_gb,
            'db_qps_peak': db_qps_peak,
            'raw_scene_budget_mb': RAW_SCENE_CEILING_MB,
            'wire_cdn_scene_mb': wire_scene_mb,
            'cdn_asset_egress_gb_mo': cdn_egress_gb_mo,
            'origin_miss_egress_gb_mo': origin_miss_gb_mo,
            'sync_bandwidth_gb_mo': sync_bw_gb_mo,
            'baseline_p10_sync_bw_gb_mo': baseline_p10_sync_bw_gb_mo,
            'voice_user_mins_mo': voice_user_mins_mo,
            'voice_raw_media_gb_mo': voice_raw_media_gb_mo,
            'voice_turn_relay_gb_mo': voice_turn_relay_gb_mo,
            'voice_sfu_gb_mo': voice_egress_gb_mo,
            'voice_unmuted_45kbps_gb_mo': voice_unmuted_45kbps_gb_mo,
            'baseline_p10_voice_sfu_gb_mo': baseline_p10_voice_sfu_gb_mo,
            'observability_logs_gb_mo': obs_logs_gb_mo,
            'epistemic_note': 'D0 Research Load Envelope (Little Law true_avg_ccu + 1.25x headroom; Opus+VAD+TURN derived; original baseline preserved)'
        })
    return rows


# ==============================================================================
# PART 2: 10 INFRASTRUCTURE ARCHITECTURE COST COMPARISONS (CORRECTED & PRESERVED)
# ==============================================================================
ARCH_SPECS = [
    dict(id='ARCH-01', name='Dedicated Server Per Registered Property (1M Users / 280k Props - Anti-Pattern)',
         scale_ref='SWL-1M', dedicated_props=True, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=S3_STD_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, origin_rate=S3_ORIGIN_EGRESS_GB, sync_rate=CDN_AWS_BLENDED_GB, free_egress_gb=0.0,
         voice_mode='sfu_min', gpu_share=0.0, always_on_reserve_mult=1.0,
         shared_sre_support_mo=185000.0, modeled_rev_usd=485000.0, r2_rate_date='AWS S3 Current',
         baseline_p10_direct_usd=3478261.04,
         note='Allocates 1 container ($11.50/mo) per registered property regardless of zero visitors -> instant bankruptcy'),
    dict(id='ARCH-02', name='Shared Pooled Workers + Hibernated State + Local Client Render (1M Base)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=R2_DEC2026_GB_MO,
         cdn_rate=CDN_EDGE_R2_BLENDED_GB, origin_rate=0.0, sync_rate=CDN_AWS_BLENDED_GB, free_egress_gb=0.0,
         voice_mode='hybrid_sfu', gpu_share=0.0, always_on_reserve_mult=1.0,
         shared_sre_support_mo=92000.0, modeled_rev_usd=485000.0, r2_rate_date='Dec 2026 Current ($0.015 R2)',
         baseline_p10_direct_usd=72915.0853,
         note='Pooled compute on true_avg_ccu * 1.25 headroom + cold R2 ($0 origin miss) + separated edge CDN/sync + local client render'),
    dict(id='ARCH-03', name='Dynamic Kubernetes/Agones Autoscaled Pools (Client-Rendered @ 1M)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED * 1.18, storage_rate=S3_STD_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, origin_rate=S3_ORIGIN_EGRESS_GB, sync_rate=CDN_AWS_BLENDED_GB, free_egress_gb=0.0,
         voice_mode='hybrid_sfu', gpu_share=0.0, always_on_reserve_mult=1.15,
         shared_sre_support_mo=108000.0, modeled_rev_usd=485000.0, r2_rate_date='AWS EKS/Agones Current',
         baseline_p10_direct_usd=74729.564,
         note='K8s control plane + 15% warm headroom + S3 15% origin-miss egress charge over bare R2 storage'),
    dict(id='ARCH-04', name='Serverless & Edge Actors (Cloud Run / Durable Objects @ 1M - Jan 2027 R2 Qual.)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=GCP_CLOUDRUN_VCPU_HR * 0.72, storage_rate=R2_JAN2027_GB_MO,
         cdn_rate=CDN_EDGE_R2_BLENDED_GB * 0.65, origin_rate=0.0, sync_rate=CDN_AWS_BLENDED_GB * 0.55, free_egress_gb=0.0,
         voice_mode='cf_realtime_gb', gpu_share=0.0, always_on_reserve_mult=1.0,
         shared_sre_support_mo=88000.0, modeled_rev_usd=485000.0, r2_rate_date='Announced 2027-01-01 ($0.0185 R2)',
         baseline_p10_direct_usd=34862.6906,
         note='Serverless actors + Jan 2027 R2 ($0.0185/GB-mo; $0 origin egress) + Cloudflare Realtime $0.05/GB SFU'),
    dict(id='ARCH-05', name='Over-Provisioned Static Reserved 24/7 Cluster (Zero Autoscaling @ 1M)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=S3_STD_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, origin_rate=S3_ORIGIN_EGRESS_GB, sync_rate=CDN_AWS_BLENDED_GB, free_egress_gb=0.0,
         voice_mode='sfu_min', gpu_share=0.0, always_on_reserve_mult=3.38,
         shared_sre_support_mo=95000.0, modeled_rev_usd=485000.0, r2_rate_date='Static Reserved (Peak + 15% Buffer)',
         baseline_p10_direct_usd=109174.227,
         note='Holding static VMs sized for peak_ccu (20k + 15% buffer vs 6,806 provisioned mean) multiplies compute waste ~3.38x'),
    dict(id='ARCH-06', name='Continuous On-Demand Cloud GPU Rendering For All Visitors (1M Catastrophic)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=S3_STD_GB_MO,
         cdn_rate=CDN_AWS_BLENDED_GB, origin_rate=S3_ORIGIN_EGRESS_GB, sync_rate=CDN_AWS_BLENDED_GB, free_egress_gb=0.0,
         voice_mode='hybrid_sfu', gpu_share=1.0, always_on_reserve_mult=1.0,
         shared_sre_support_mo=165000.0, modeled_rev_usd=485000.0, r2_rate_date='AWS L4 On-Demand Current',
         baseline_p10_direct_usd=2390603.6053,
         note='100% cloud GPU video across 3.92M user-hrs/mo (2 users/L4 + 1.5 GB/hr egress) overwhelms revenue >4x'),
    dict(id='ARCH-07', name='Hybrid Local Rendering (95%) + Optional 5% Cloud GPU Fallback (@ 1M)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=R2_DEC2026_GB_MO,
         cdn_rate=CDN_EDGE_R2_BLENDED_GB, origin_rate=0.0, sync_rate=CDN_AWS_BLENDED_GB, free_egress_gb=0.0,
         voice_mode='hybrid_sfu', gpu_share=0.05, always_on_reserve_mult=1.0,
         shared_sre_support_mo=98000.0, modeled_rev_usd=485000.0, r2_rate_date='Dec 2026 Current ($0.015 R2)',
         baseline_p10_direct_usd=188780.4853,
         note='5% cloud L4 GPU fallback on SWL-1M costs ~$101k/mo direct GPU+video on top of local pools'),
    dict(id='ARCH-08', name='Low-Egress Multi-Region Mix (OCI 10TB Free + Hetzner EU/US + Cloudflare SFU @ 1M)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=HETZNER_OCI_VCPU_HR, storage_rate=R2_DEC2026_GB_MO,
         cdn_rate=CDN_OCI_LOW_EGRESS_GB, origin_rate=0.0, sync_rate=CDN_OCI_LOW_EGRESS_GB, free_egress_gb=OCI_FREE_EGRESS_GB_MO,
         voice_mode='cf_realtime_gb', gpu_share=0.0, always_on_reserve_mult=1.05,
         shared_sre_support_mo=104000.0, modeled_rev_usd=485000.0, r2_rate_date='Current Dec 2026 Multi-Cloud (10TB OCI Free)',
         baseline_p10_direct_usd=19533.7303,
         note='Explicitly deducts OCI first 10,000 GB/mo free egress across outbound sync/origin traffic + CF $0.05/GB SFU'),
    dict(id='ARCH-09', name='Pre-Revenue / Weak Monetization Free-Usage Surge Stress (1M Users, $45k Rev)',
         scale_ref='SWL-1M', dedicated_props=False, vcpu_rate=AWS_VCPU_HR_PACKED, storage_rate=R2_DEC2026_GB_MO,
         cdn_rate=CDN_EDGE_R2_BLENDED_GB, origin_rate=0.0, sync_rate=CDN_AWS_BLENDED_GB, free_egress_gb=0.0,
         voice_mode='sfu_min', gpu_share=0.03, always_on_reserve_mult=1.0,
         shared_sre_support_mo=95000.0, modeled_rev_usd=45000.0, r2_rate_date='Dec 2026 Current (Stress Test)',
         baseline_p10_direct_usd=171262.2853,
         note='Unmonetized viral adoption stress test: rate caps needed before free voice/GPU exhaustion drains cash'),
    dict(id='ARCH-10', name='Large-Scale Multi-Region Federation (10M Registered Users / 1.8M DAU / Hybrid)',
         scale_ref='SWL-10M', dedicated_props=False, vcpu_rate=HETZNER_OCI_VCPU_HR * 1.35, storage_rate=R2_JAN2027_GB_MO,
         cdn_rate=0.025, origin_rate=0.0, sync_rate=0.025, free_egress_gb=OCI_FREE_EGRESS_GB_MO,
         voice_mode='cf_realtime_gb', gpu_share=0.03, always_on_reserve_mult=1.05,
         shared_sre_support_mo=420000.0, modeled_rev_usd=3650000.0, r2_rate_date='Announced 2027-01-01 Forward',
         baseline_p10_direct_usd=715471.6371,
         note='10M registered / 2.5M stored properties; deducts 10 TB OCI allowance & applies Jan 2027 R2 rate'),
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

    if a['dedicated_props']:
        compute_usd = reg_p * 9.50
        mem_usd = reg_p * 2.00
    else:
        compute_usd = wl['shared_vcpu_hours_mo'] * a['always_on_reserve_mult'] * a['vcpu_rate']
        mem_usd = wl['memory_gb_hr_mo'] * a['always_on_reserve_mult'] * 0.0045

    storage_usd = (wl['durable_object_storage_gb'] * a['storage_rate']) + (reg_p * 0.0005)
    monthly_tx_m = (wl['db_qps_peak'] * 0.35 * 2.592e6) / 1e6
    db_usd = (wl['db_storage_gb'] * 0.25) + (monthly_tx_m * 0.14)

    # AUD-03 FIXED: Separate CDN edge asset egress, 15% origin cache miss egress, and sync/GPU transport;
    # Apply free outbound allowance (OCI 10,000 GB) to billable egress cleanly!
    gpu_user_hrs = user_hrs_mo * a['gpu_share']
    gpu_video_gb = gpu_user_hrs * 1.50 if a['gpu_share'] > 0 else 0.0
    egress_asset_gb = wl['cdn_asset_egress_gb_mo']
    origin_miss_gb = wl['origin_miss_egress_gb_mo']
    sync_gb = wl['sync_bandwidth_gb_mo']

    free_rem = a.get('free_egress_gb', 0.0)
    billable_origin_miss_gb = max(0.0, origin_miss_gb - free_rem)
    free_rem = max(0.0, free_rem - origin_miss_gb)
    billable_sync_gb = max(0.0, sync_gb - free_rem)
    free_rem = max(0.0, free_rem - sync_gb)
    billable_cdn_asset_gb = max(0.0, egress_asset_gb - free_rem) if a['id'] == 'ARCH-08' else egress_asset_gb

    cdn_edge_asset_usd = (billable_cdn_asset_gb * a['cdn_rate']) + (sess_mo * 0.00008)
    origin_miss_egress_usd = billable_origin_miss_gb * a['origin_rate']
    realtime_sync_transport_usd = (billable_sync_gb * a['sync_rate']) + (gpu_video_gb * a['cdn_rate'])

    # Separate Voice WebRTC SFU/TURN Service & Media Delivery
    voice_mins = wl['voice_user_mins_mo']
    voice_gb = wl['voice_sfu_gb_mo']
    if a['voice_mode'] == 'sfu_min':
        voice_usd = voice_mins * LIVEKIT_CLOUD_MIN_USD
    elif a['voice_mode'] == 'cf_realtime_gb':
        billable_voice_gb = max(0.0, voice_gb - 1000.0)
        voice_usd = billable_voice_gb * CF_REALTIME_SFU_GB
    else:
        voice_usd = (voice_mins * 0.50 * LIVEKIT_CLOUD_MIN_USD) + (max(0.0, voice_gb * 0.50 - 500.0) * 0.05)

    gpu_usd = (gpu_user_hrs / 2.0) * AWS_L4_GPU_HR_BLENDED

    obs_usd = wl['observability_logs_gb_mo'] * 0.22 + (u * 0.0004)
    sec_waf_usd = (dau * 0.0012) + (wl['paying_organizations'] * 0.35) + 450.0
    direct_subtotal = (compute_usd + mem_usd + storage_usd + db_usd +
                       cdn_edge_asset_usd + origin_miss_egress_usd +
                       realtime_sync_transport_usd + voice_usd + gpu_usd + obs_usd + sec_waf_usd)
    contingency_usd = direct_subtotal * 0.05

    direct_infra_total_usd = direct_subtotal + contingency_usd
    shared_overhead_usd = a['shared_sre_support_mo']
    all_in_backend_cost_usd = direct_infra_total_usd + shared_overhead_usd

    cost_per_reg_user = direct_infra_total_usd / u
    cost_per_dau = direct_infra_total_usd / dau
    cost_per_ccu_mo = direct_infra_total_usd / ccu
    cost_per_reg_prop = direct_infra_total_usd / reg_p
    cost_per_active_prop_mo = direct_infra_total_usd / act_p
    cost_per_session = direct_infra_total_usd / sess_mo
    cost_per_voice_hr = voice_usd / (voice_mins / 60.0) if voice_mins > 0 else 0.0
    total_gb_delivered = egress_asset_gb + sync_gb + gpu_video_gb + voice_gb
    cost_per_gb_delivered = (cdn_edge_asset_usd + origin_miss_egress_usd + realtime_sync_transport_usd + voice_usd) / total_gb_delivered
    cost_per_m_db_tx = db_usd / monthly_tx_m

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
        'cdn_edge_asset_usd': cdn_edge_asset_usd,
        'origin_miss_egress_usd': origin_miss_egress_usd,
        'realtime_sync_transport_usd': realtime_sync_transport_usd,
        'voice_sfu_usd': voice_usd,
        'gpu_streaming_usd': gpu_usd,
        'observability_usd': obs_usd,
        'security_waf_usd': sec_waf_usd,
        'contingency_reserve_usd': contingency_usd,
        'direct_infra_total_usd': direct_infra_total_usd,
        'baseline_p10_direct_infra_usd': a['baseline_p10_direct_usd'],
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
# PART 3: SENSITIVITY & FULL-COMPANY P&L RECONCILED SWEEPS (AUD-04 FIXED)
# ==============================================================================
def compute_stress_and_sensitivity():
    wl_map = {r['scale_id']: r for r in compute_scale_workloads()}
    base_spec = next(a for a in ARCH_SPECS if a['id'] == 'ARCH-02')
    sweeps = []

    # 1. GPU Streaming Fallback Share (0% -> 25% @ 1M Base WITH Full P06/P09 Non-Infra Business Costs Reconciled)
    for g in (0.0, 0.05, 0.15, 0.25):
        res = eval_arch({**base_spec, 'gpu_share': g}, wl_map)
        rev = res['modeled_d0_rev_usd']
        # Reconcile full Phase 06 S04 non-infra COGS + incremental OpEx net of $92k SRE (zero double-counting!)
        non_infra_biz_cogs = (rev * P06_S04_PROC_DISPUTES_RATIO) + (rev * P06_S04_CREATOR_SHARE_RATIO) + P06_S04_ONBOARD_SUPPORT_NET_USD
        full_co_total_cost = res['all_in_backend_cost_usd'] + non_infra_biz_cogs + P06_S04_CORP_OPEX_NET_SRE_USD
        full_co_ebitda = rev - full_co_total_cost
        cash_tax = max(0.0, full_co_ebitda - P06_S04_CAPEX_USD) * 0.22
        full_co_fcf = full_co_ebitda - cash_tax - P06_S04_CAPEX_USD
        sweeps.append({
            'sweep_id': f'SS-GPU-{int(g*100)}',
            'dimension': 'Optional Server GPU Fallback % (@ 1M Base w/ Full Co. Cost Reconciliation)',
            'param_value': f'{int(g*100)}% cloud-rendered sessions',
            'direct_infra_usd': res['direct_infra_total_usd'],
            'all_in_backend_usd': res['all_in_backend_cost_usd'],
            'non_infra_biz_cogs_usd': non_infra_biz_cogs,
            'incremental_corp_opex_usd': P06_S04_CORP_OPEX_NET_SRE_USD,
            'modeled_d0_rev_usd': rev,
            'direct_infra_pct_rev': res['direct_infra_pct_rev'],
            'backend_margin_after_all_in_usd': rev - res['all_in_backend_cost_usd'],
            'full_company_ebitda_usd': full_co_ebitda,
            'full_company_fcf_usd': full_co_fcf,
            'engineering_implication': 'D0 HYPOTHESIS ONLY: ~5-8% ceiling applies solely to mid-tier SaaS ARPU ($485k/mo); enterprise seat surcharges change break-even'
        })

    # 1b. High-ARPU S13 Comparison at 5% GPU (reconciles Phase 06 S13 + Phase 09 HS05 @ $3.43M/mo rev)
    s13_res = eval_arch({**base_spec, 'gpu_share': 0.05, 'modeled_rev_usd': 3428900.0}, wl_map)
    s13_rev = 3428900.0
    s13_non_infra_cogs = 462511.0 + 104003.925 + 228727.0 + (8000 * 14.0)  # Full P06 S13 Creator+Proc+T&S+Onboarding
    s13_corp_opex = 2045000.0 - 92000.0                                     # $92k P10 SRE deducted strictly ONCE
    s13_ebitda = s13_rev - (s13_res['all_in_backend_cost_usd'] + s13_non_infra_cogs + s13_corp_opex)
    s13_capex = 24450.0
    s13_fcf = s13_ebitda - max(0.0, s13_ebitda - s13_capex) * 0.22 - s13_capex
    sweeps.append({
        'sweep_id': 'SS-GPU-5-S13-RECON',
        'dimension': 'Optional Server GPU 5% Reconciled @ High-ARPU P06 S13 ($3.43M/mo Rev)',
        'param_value': '5% cloud GPU (@ $3.429M P06 S13 / P09 HS05 parity)',
        'direct_infra_usd': s13_res['direct_infra_total_usd'],
        'all_in_backend_usd': s13_res['all_in_backend_cost_usd'],
        'non_infra_biz_cogs_usd': s13_non_infra_cogs,
        'incremental_corp_opex_usd': s13_corp_opex,
        'modeled_d0_rev_usd': s13_rev,
        'direct_infra_pct_rev': s13_res['direct_infra_pct_rev'],
        'backend_margin_after_all_in_usd': s13_rev - s13_res['all_in_backend_cost_usd'],
        'full_company_ebitda_usd': s13_ebitda,
        'full_company_fcf_usd': s13_fcf,
        'engineering_implication': 'Proves 5-8% GPU bound depends directly on ARPU density: S13 sustains 5% GPU cleanly (+$214k FCF) while low-ARPU $485k compresses early'
    })

    # 2. Free Usage Growth Outpacing Paying Conversion
    for conv_pct, rev in ((0.0, 0.0), (0.10, 65000.0), (0.40, 240000.0), (0.80, 485000.0)):
        res = eval_arch({**base_spec, 'modeled_rev_usd': rev}, wl_map)
        non_infra_biz_cogs = (rev * P06_S04_PROC_DISPUTES_RATIO) + (rev * P06_S04_CREATOR_SHARE_RATIO) + P06_S04_ONBOARD_SUPPORT_NET_USD
        full_co_ebitda = rev - (res['all_in_backend_cost_usd'] + non_infra_biz_cogs + P06_S04_CORP_OPEX_NET_SRE_USD)
        cash_tax = max(0.0, full_co_ebitda - P06_S04_CAPEX_USD) * 0.22
        full_co_fcf = full_co_ebitda - cash_tax - P06_S04_CAPEX_USD
        sweeps.append({
            'sweep_id': f'SS-VIRAL-REV-{int(conv_pct*100)}',
            'dimension': 'Revenue Conversion Lagging 1M Active User Adoption',
            'param_value': f'{conv_pct:.1f}% paying org rate (${rev:,.0f}/mo rev)',
            'direct_infra_usd': res['direct_infra_total_usd'],
            'all_in_backend_usd': res['all_in_backend_cost_usd'],
            'non_infra_biz_cogs_usd': non_infra_biz_cogs,
            'incremental_corp_opex_usd': P06_S04_CORP_OPEX_NET_SRE_USD,
            'modeled_d0_rev_usd': rev,
            'direct_infra_pct_rev': res['direct_infra_pct_rev'],
            'backend_margin_after_all_in_usd': rev - res['all_in_backend_cost_usd'],
            'full_company_ebitda_usd': full_co_ebitda,
            'full_company_fcf_usd': full_co_fcf,
            'engineering_implication': 'Strict free-room quota/voice rate limits needed so unmonetized viral traffic cannot drain cash runway'
        })

    # 3. CDN Cache Miss & R2 Date Comparison (Dec 2026 $0.015 vs Jan 2027 $0.0185 @ 10M scale)
    m10 = next(a for a in ARCH_SPECS if a['id'] == 'ARCH-10')
    for rate_lbl, r2r, cdn_m, orig_m in (
        ('Dec 2026 R2 $0.015 (Current)', R2_DEC2026_GB_MO, 0.025, 0.0),
        ('Jan 2027 R2 $0.0185 (Announced)', R2_JAN2027_GB_MO, 0.025, 0.0),
        ('Poor Edge Cache (2.5x Origin/CDN Miss @ S3 $0.09)', R2_JAN2027_GB_MO, 0.0625, 0.09),
        ('India Heavy Region Mix (+28% CDN Penalty)', R2_JAN2027_GB_MO, 0.098, 0.0),
    ):
        res = eval_arch({**m10, 'storage_rate': r2r, 'cdn_rate': cdn_m, 'sync_rate': cdn_m, 'origin_rate': orig_m}, wl_map)
        rev = res['modeled_d0_rev_usd']
        non_infra_biz_cogs = (rev * 0.14) + 190000.0
        corp_opex_10m = 1953000.0 - 420000.0
        ebitda = rev - (res['all_in_backend_cost_usd'] + non_infra_biz_cogs + corp_opex_10m)
        fcf = ebitda - max(0.0, ebitda - 25000.0) * 0.22 - 25000.0
        sweeps.append({
            'sweep_id': 'SS-R2-' + rate_lbl.split()[0].upper() + '-' + str(int(cdn_m * 1000)),
            'dimension': 'Object Tariff Effective Date & Regional CDN Egress (@ 10M Scale)',
            'param_value': rate_lbl,
            'direct_infra_usd': res['direct_infra_total_usd'],
            'all_in_backend_usd': res['all_in_backend_cost_usd'],
            'non_infra_biz_cogs_usd': non_infra_biz_cogs,
            'incremental_corp_opex_usd': corp_opex_10m,
            'modeled_d0_rev_usd': rev,
            'direct_infra_pct_rev': res['direct_infra_pct_rev'],
            'backend_margin_after_all_in_usd': rev - res['all_in_backend_cost_usd'],
            'full_company_ebitda_usd': ebitda,
            'full_company_fcf_usd': fcf,
            'engineering_implication': 'Zero-egress caching & aggressive client asset compression drive >5x more cost variance than storage GB rate hikes'
        })

    return sweeps


# ==============================================================================
# PART 4: TRACEABLE PHASE 10 AUDIT & CORRECTION REGISTER (AUD-01..AUD-05)
# ==============================================================================
def compute_audit_register():
    wl = {r['scale_id']: r for r in compute_scale_workloads()}['SWL-1M']
    ar = {r['arch_id']: r for r in compute_architecture_costs()}
    st = {r['sweep_id']: r for r in compute_stress_and_sensitivity()}
    return [
        {
            'issue_id': 'P10-AUD-01',
            'severity': 'HIGH',
            'evidence_location': 'research/10-nexnodes/model.py:compute_scale_workloads (L78-94) & scale_workloads.csv',
            'observed_error': 'Used avg_ccu = peak_ccu * 0.42 (8,400 CCU @ SWL-1M; 77,182.94 vCPU-hrs/mo) instead of Little Law sessions*min/43,200 = 5,444.44 true_avg_ccu (1.543x discrepancy).',
            'correction': f'Derived true_avg_ccu = monthly_sessions * avg_sess_min / 43,200 ({wl["true_avg_ccu"]:.2f} @ SWL-1M) and separated reserve_headroom_mult = 1.25 ({wl["effective_provisioned_ccu"]:.2f} CCU, {wl["shared_vcpu_hours_mo"]:.2f} vCPU-hrs/mo), while retaining baseline_p10_* columns.',
            'affected_files_claims': 'model.py, scale_workloads.csv, architecture_cost_comparison.csv, Report 04, Report 05, Report 07',
            'verification': 'Non-mutating reproduction verified cleanly by research/10-nexnodes/verify.py; SWL-1M baseline 8,400 vs 5,444.44 + 1.25x headroom reconciled.',
            'remaining_risk': 'Actual diurnal peak-to-mean variance & multi-room CPU packing (>=300 rooms/node) remain unvalidated D0 targets until EXP_B01.'
        },
        {
            'issue_id': 'P10-AUD-02',
            'severity': 'HIGH',
            'evidence_location': 'research/10-nexnodes/model.py:L97 & scale_workloads.csv (SWL-1M voice_sfu_gb_mo=31,752)',
            'observed_error': 'Comment claimed ~45 KB/s audio * 60s (=2.70 MB/min decimal) yet multiplied by 0.00045 GB/min (0.45 MB/min = 7.5 KB/s = 60 kbps) without deriving VAD, fanout or TURN relay.',
            'correction': f'Derived Opus 32+16=48 kbps (0.36 MB/min) * 1.45 VAD weighted fanout (0.522 MB/min) + 15% NAT TURN double-relay (0.0783 MB/min) = 0.6003 MB/min ({wl["voice_sfu_gb_mo"]:.2f} GB/mo @ SWL-1M vs baseline 31,752.00 GB/mo) plus separate 2.70 MB/min unmuted 45 KB/s worst case ({wl["voice_unmuted_45kbps_gb_mo"]:,.1f} GB/mo).',
            'affected_files_claims': 'model.py, scale_workloads.csv, architecture_cost_comparison.csv, Report 04, Report 05',
            'verification': 'Verified deterministic bit-to-byte derivation (48 kbps / 8 * 60 = 0.36 MB/min) across all 7 SWL tiers.',
            'remaining_risk': 'True NAT symmetric TURN percentage & room group size distribution depend on live classroom/social telemetry (EXP_B14).'
        },
        {
            'issue_id': 'P10-AUD-03',
            'severity': 'HIGH',
            'evidence_location': 'research/10-nexnodes/model.py:L90,L217-225 & Report 04/05/07 (22 vs 25 MB; OCI 10 TB)',
            'observed_error': 'Bundled edge CDN assets with real-time sync in one column, left 22 MB vs <25 MB scene budget unreconciled, and omitted Oracle Cloud OCI 10 TB/mo free egress allowance in ARCH-08.',
            'correction': f'Split cdn_edge_asset_usd, origin_miss_egress_usd (15% origin fetch), realtime_sync_transport_usd, & voice_sfu_usd; unified 25 MB ceiling * (1-12% local cache)=22 MB wire request; deducted 10,000 GB OCI free allowance (ARCH-02 ${ar["ARCH-02"]["direct_infra_total_usd"]:,.2f} vs baseline $72,915.09; ARCH-08 ${ar["ARCH-08"]["direct_infra_total_usd"]:,.2f} vs baseline $19,533.73).',
            'affected_files_claims': 'model.py, scale_workloads.csv, architecture_cost_comparison.csv, stress_and_unit_economics.csv, Report 04, Report 05, Report 07',
            'verification': 'Verified NN08 (OCI 10 TB free + $0.0085/GB), NN11 (R2 $0.015 Dec 2026 vs $0.0185 Jan 2027), NN13/14 tariffs on 2026-12-23.',
            'remaining_risk': 'Requires EXP_B13/B16 30-day synthetic cache hit telemetry to verify 85% edge hit and 12% client local cache skip.'
        },
        {
            'issue_id': 'P10-AUD-04',
            'severity': 'MEDIUM-HIGH',
            'evidence_location': 'research/10-nexnodes/model.py:compute_stress_and_sensitivity (L303-320) & Report 05/07',
            'observed_error': 'SS-GPU-0..25 omitted full non-infra COGS, S&M/R&D/G&A OpEx, CapEx & tax, presenting net_margin_after_all_in as company margin and framing 5-8% GPU ceiling as a hard rule.',
            'correction': f'Reconciled Phase 06 S04/S13 & Phase 09 HS05 business costs cleanly (deducting $92k P10 SRE strictly ONCE from Corp OpEx to avoid double-counting), added full_company_ebitda/fcf & SS-GPU-5-S13-RECON (${st["SS-GPU-5-S13-RECON"]["full_company_fcf_usd"]:+,.2f} FCF @ $3.43M rev vs ${st["SS-GPU-5"]["full_company_fcf_usd"]:+,.2f} @ $485k rev), and qualified 5-8% strictly as an unvalidated D0 hypothesis.',
            'affected_files_claims': 'model.py, stress_and_unit_economics.csv, Report 05, Report 07',
            'verification': 'Cross-checked exact S04/S13 non-infra line items against Phase 06 model.py and Phase 09 phase06_reconciliation.csv (0 double counting).',
            'remaining_risk': 'Paid enterprise willingness to pay for cloud-GPU seats and B2B churn/CAC (A04, A12, A14) remain OPEN unvalidated assumptions.'
        },
        {
            'issue_id': 'P10-AUD-05',
            'severity': 'LOW-MEDIUM',
            'evidence_location': 'research/10-nexnodes/04,05,07 & technology_comparison.csv',
            'observed_error': 'Phase 10 left regional billing verification notes & cross-phase baseline vs corrected lineage scattered without a dedicated structured audit register.',
            'correction': 'Added persistent audit_and_correction_register.csv, updated Reports 04-07 & README, and marked Phase 10 ACCEPTED FOR PROGRESSION preserving A08, A21 & A22 OPEN.',
            'affected_files_claims': 'data/audit_and_correction_register.csv, README.md, verify.py, Report 04, Report 05, Report 06, Report 07',
            'verification': 'All Phase 06-10 verify.py scripts executed non-mutating post-correction with 0 errors.',
            'remaining_risk': 'Zero runtime load, jepsen, revocation or billing telemetry executed; all EXP_B01-18 remain queued in Phase 15.'
        }
    ]


def main():
    w_rows = compute_scale_workloads()
    a_rows = compute_architecture_costs()
    s_rows = compute_stress_and_sensitivity()
    aud_rows = compute_audit_register()
    write_csv('scale_workloads', w_rows)
    write_csv('architecture_cost_comparison', a_rows)
    write_csv('stress_and_unit_economics', s_rows)
    write_csv('audit_and_correction_register', aud_rows)
    print(f'Generated {len(w_rows)} scale workloads, {len(a_rows)} architecture rows, {len(s_rows)} sweeps & {len(aud_rows)} audit records cleanly.')


if __name__ == '__main__':
    main()
