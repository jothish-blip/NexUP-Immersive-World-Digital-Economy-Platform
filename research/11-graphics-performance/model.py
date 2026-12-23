#!/usr/bin/env python3
"""
Phase 11 Reproducible Graphics Budgets, Device Quality Tiers & Rendering Economics Engine.
Generates (ONLY when invoked directly via main()):
  1. data/workload_taxonomy_global.csv (All 17 Phase 02/07 AP families + AP18_UNMAPPED = 419 ISIC classes)
  2. data/device_quality_tiers.csv (8 platform quality envelopes: Low/Mid Android, iOS, Win, macOS, Browser, Smart TV, Optional XR)
  3. data/optimization_and_rendering_economics.csv (4 progressive asset compression configs + 8 equal-workload
     Local vs Hybrid vs Cloud GPU cost, network, cold-start & energy comparisons)

IMPORTANT EPISTEMIC DISCIPLINE:
- ALL triangle counts, draw-call caps, frame-time percentiles (p50/p95/p99), RAM/VRAM limits, thermal durations,
  and energy wattages are strictly PROVISIONAL ENGINEERING BUDGET TARGETS (UNMEASURED — NO HARDWARE TELEMETRY).
- Local development host specs (Apple M5 16GB macOS) are recorded purely as non-mobile desk metadata; NEVER
  extrapolate desktop Apple Silicon numbers to 4GB Android phones or Smart TVs.
"""
import csv
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data'
P07_AP = BASE.parent / '07-nexworld' / 'data' / 'applications_nexworld.csv'

# Verified Phase 10 / 06 tariff constants (2026-12-23 baseline; R2 Dec 2026 $0.015 & AWS L4 blended $0.85/hr)
AWS_L4_GPU_HR_USD = 0.85
AWS_VCPU_HR_PACKED = 0.042
CDN_AWS_BLENDED_GB = 0.092
R2_DEC2026_GB_MO = 0.015
CLIENT_LOCAL_CACHE_SKIP = 0.12     # Matches Phase 10 AUD-03 (25 MB raw ceiling * 0.88 = 22 MB wire visit)
EDGE_CACHE_HIT_RATE = 0.85         # Matches Phase 10 EXP_B16 target (85% edge hit / 15% origin shield)
CLOUD_VIDEO_BITRATE_MBPS = 6.5     # 1080p30/60 interactive WebRTC H.264/HEVC stream ~2.925 GB/hr decimal
CLOUD_VIDEO_GB_PER_HR = round((CLOUD_VIDEO_BITRATE_MBPS / 8.0) * 3600.0 / 1000.0, 4)  # 2.925 GB/hr decimal (1.5 GB/hr at low 720p ~3.3 Mbps)

# Power & Energy engineering assumptions (provisional estimates strictly labeled unmeasured)
SERVER_L4_SYSTEM_KW = 0.195        # 72W T4/L4 GPU share + host CPU/RAM/NIC + ~1.25x PUE overhead (2 users/GPU => 0.0975 kW/user)
SERVER_STATE_SYNC_KW_PER_USER = 0.0004  # Shared worker pool (85 CCU/vCPU; ~34W host vCPU+PUE / 85 users)
CLIENT_MOBILE_SOC_KW = 0.0038      # ~3.8W active SoC+display load on midrange mobile local WebGL/WebGPU render
CLIENT_MOBILE_STREAM_KW = 0.0029   # ~2.9W hardware video decode + cellular/WiFi radio during cloud Pixel Streaming


def write_csv(name, rows):
    path = DATA / f'{name}.csv'
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()})


def read_p07_ap_counts():
    counts = {}
    with P07_AP.open(newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            counts[r['ap_id']] = int(r['p02_mapped_industries'])
    return counts


# ==============================================================================
# PART 1: COMPLETE PHASE 02/07 GLOBAL WORKLOAD TAXONOMY (17 AP + 34 UNMAPPED = 419 ISIC)
# ==============================================================================
WORKLOAD_SPECS = [
    dict(ap='AP01', space_type='Architectural Interior & Layout Twin (Home/Office Shell)', space_m2=180,
         tri_low_k=45, tri_high_k=320, dc_low=55, dc_high=240, tex_mb=18, crowd_max=10, reuse_pct=65,
         wire_mb=14.5, physics='Static raycast + millimeter bounds check', acc='CRITICAL_LOCKED',
         verdict='3D ESSENTIAL FOR CLASHES (Millimeter dims MUST NOT distort)',
         alt_2d='Lease forms, square-footage tables & utility billing stay 2D'),
    dict(ap='AP02', space_type='Industrial Machinery & Maintenance Service Bay', space_m2=120,
         tri_low_k=60, tri_high_k=450, dc_low=65, dc_high=280, tex_mb=20, crowd_max=8, reuse_pct=50,
         wire_mb=19.0, physics='Rigid hull bounds + tool-hatch clearance envelope', acc='CRITICAL_LOCKED',
         verdict='3D HIGH UTILITY (Tolerance clearance & lockout labels locked)',
         alt_2d='Serial-number tables, compliance checklists & PDFs stay 2D'),
    dict(ap='AP03', space_type='Hospitality Room & Seated Venue Sightline Preview', space_m2=450,
         tri_low_k=35, tri_high_k=190, dc_low=45, dc_high=180, tex_mb=16, crowd_max=4, reuse_pct=75,
         wire_mb=12.0, physics='First-person ramp slope & turn-radius capsule', acc='CRITICAL_LOCKED',
         verdict='CONDITIONAL WIDGET FIRST (Fresh timestamped photo/dim accuracy)',
         alt_2d='Booking checkout, dates & repeat flyer seat maps stay 2D'),
    dict(ap='AP04', space_type='Exploded-Part Support Triage Booth', space_m2=25,
         tri_low_k=25, tri_high_k=150, dc_low=35, dc_high=130, tex_mb=10, crowd_max=3, reuse_pct=80,
         wire_mb=8.5, physics='Hierarchy exploded offsets + synced ray pointer', acc='CRITICAL_LOCKED',
         verdict='ESCALATED TIER-2 ONLY (Exact screw/cable color coding locked)',
         alt_2d='Password resets, billing & Tier-1 FAQ stay pure 2D chat/forms'),
    dict(ap='AP05', space_type='Hazardous Lab Classroom & Vocational Training Facility', space_m2=350,
         tri_low_k=55, tri_high_k=360, dc_low=70, dc_high=280, tex_mb=22, crowd_max=35, reuse_pct=60,
         wire_mb=20.5, physics='Procedural trigger steps + PPE hazard collision zones', acc='CRITICAL_LOCKED',
         verdict='STRONG CANDIDATE IF SCAFFOLDED (Dial needles & warnings crisp)',
         alt_2d='Theory reading, quizzes & attendance stay 2D LMS'),
    dict(ap='AP06', space_type='Clinical Therapy & Tactile Physical Performance Triage', space_m2=0,
         tri_low_k=0, tri_high_k=0, dc_low=0, dc_high=0, tex_mb=0, crowd_max=2, reuse_pct=100,
         wire_mb=0.5, physics='None (2D scheduling & credential card only)', acc='2D_PREFERRED',
         verdict='UNSUITABLE FOR 3D EXECUTION (Physical touch cannot virtualize)',
         alt_2d='All 32 mapped healthcare/personal physical services remain 2D/in-person'),
    dict(ap='AP07', space_type='Tax Regulatory Filing Bank KYC & Record Administration', space_m2=0,
         tri_low_k=0, tri_high_k=0, dc_low=0, dc_high=0, tex_mb=0, crowd_max=2, reuse_pct=100,
         wire_mb=0.4, physics='None (pure native accessible DOM form UI)', acc='2D_PREFERRED',
         verdict='UNSUITABLE - KEEP 100% 2D FORMS (3D lobbies cause error & lag)',
         alt_2d='All 68 bureaucratic/financial classes bypass 3D rendering completely'),
    dict(ap='AP08', space_type='Opt-In Homes Studios Offices & Recurring Community Clubrooms', space_m2=240,
         tri_low_k=30, tri_high_k=210, dc_low=45, dc_high=190, tex_mb=15, crowd_max=40, reuse_pct=85,
         wire_mb=11.5, physics='Simple seating/door triggers + spatial voice radius', acc='ADAPTIVE_FLEXIBLE',
         verdict='SOCIAL PLACE CONTINUITY (Supports graceful avatar/shadow reduction)',
         alt_2d='Kanban sprints, file lists & async DM threads remain fast 2D tabs'),
    dict(ap='AP09', space_type='Interactive Creator Showroom & Versioned Digital Asset Gallery', space_m2=160,
         tri_low_k=40, tri_high_k=380, dc_low=50, dc_high=260, tex_mb=22, crowd_max=20, reuse_pct=55,
         wire_mb=18.0, physics='Turntable animation rig + shader/LOD inspect toggle', acc='MODERATE_SCOPED',
         verdict='MODULAR INSPECTOR FIRST (Optional showcase world)',
         alt_2d='License tables, hash diffs & checkout licensing stay 2D'),
    dict(ap='AP10', space_type='Outdoor Civic District Streetscape & Zoning Sightline Twin', space_m2=25000,
         tri_low_k=70, tri_high_k=520, dc_low=85, dc_high=380, tex_mb=24, crowd_max=60, reuse_pct=70,
         wire_mb=22.0, physics='Far LOD impostors + sun-shadow & curb occlusion checks', acc='CRITICAL_LOCKED',
         verdict='OUTDOOR STREAMED TILES + IMPOSTORS (Shadow & massing truthful)',
         alt_2d='Petition signing, zoning codes & tax forms stay 2D WCAG web portals'),
    dict(ap='AP11', space_type='Confidential Advisory Consultation (Legal/Medical/Financial)', space_m2=16,
         tri_low_k=0, tri_high_k=90, dc_low=0, dc_high=90, tex_mb=6, crowd_max=4, reuse_pct=95,
         wire_mb=2.0, physics='None unless inspecting an explicit anatomical/site mesh', acc='2D_PREFERRED',
         verdict='2D E2EE VIDEO PREFERRED (Optional 3D artifact popup only)',
         alt_2d='Routine counseling & document review avoid awkward avatars'),
    dict(ap='AP12', space_type='Live Performance Concert Auditorium & Overflow Stage Shards', space_m2=4500,
         tri_low_k=65, tri_high_k=480, dc_low=80, dc_high=340, tex_mb=20, crowd_max=80, reuse_pct=75,
         wire_mb=21.0, physics='GPU-instanced crowd <=80 peers + stage video broadcast feed', acc='ADAPTIVE_FLEXIBLE',
         verdict='CROWD-CAPPED SHARDS + IMPOSTOR TIERS (Audio/caption continuity priority)',
         alt_2d='Replays, lyric sheets & ticket checkout stay lightweight 2D/video'),
    dict(ap='AP13', space_type='Parametric Custom Fit & Commercial Product Configurator Shop', space_m2=90,
         tri_low_k=35, tri_high_k=260, dc_low=40, dc_high=190, tex_mb=18, crowd_max=12, reuse_pct=78,
         wire_mb=14.0, physics='KHR_materials_variants + real-scale tape measure', acc='CRITICAL_LOCKED',
         verdict='MODULAR WIDGET FIRST / OPTIONAL SHOWROOM (PBR albedo & scale locked)',
         alt_2d='Commodity groceries, staples & nutrition carts stay 100% 2D'),
    dict(ap='AP14', space_type='Shared Household Co-Buying Room & Commercial Mall Wing', space_m2=280,
         tri_low_k=40, tri_high_k=240, dc_low=55, dc_high=210, tex_mb=16, crowd_max=16, reuse_pct=80,
         wire_mb=13.5, physics='Floor-plan snap grid + shared pointer + merchant cart handoff', acc='CRITICAL_LOCKED',
         verdict='PRIVATE CO-BUYING STRONGEST (SKU price & dimensions must stay exact)',
         alt_2d='Solo impulse staples & payment card capture hand off directly to 2D merchant'),
    dict(ap='AP15', space_type='Pre-Hire Remote Workplace Tour & Hazard Orientation', space_m2=600,
         tri_low_k=45, tri_high_k=290, dc_low=60, dc_high=230, tex_mb=18, crowd_max=5, reuse_pct=72,
         wire_mb=16.0, physics='Waypoint tour + equipment proximity acoustic/hazard markers', acc='MODERATE_SCOPED',
         verdict='N=1 GUIDED PREVIEW (Preserves safety signage clarity)',
         alt_2d='Resumes, salary offer letters & tax onboarding forms stay 2D'),
    dict(ap='AP16', space_type='Logistics Dispatch & Specialized Heavy Crane Lift Planning', space_m2=1500,
         tri_low_k=0, tri_high_k=310, dc_low=0, dc_high=250, tex_mb=14, crowd_max=12, reuse_pct=70,
         wire_mb=12.0, physics='Swept-volume boom swing clash envelope (rare lift cases only)', acc='2D_PREFERRED',
         verdict='MAINLY 2D GIS DISPATCH (Enable 3D strictly for complex lift clashes)',
         alt_2d='Daily fleet tracking, manifests & route tables remain pure 2D GIS'),
    dict(ap='AP17', space_type='Museum Cultural Heritage Reconstruction & Multi-Era Exhibit', space_m2=900,
         tri_low_k=50, tri_high_k=390, dc_low=60, dc_high=280, tex_mb=22, crowd_max=30, reuse_pct=65,
         wire_mb=19.5, physics='Close-orbit artifact LOD swap + docent audio spatial zone', acc='MODERATE_SCOPED',
         verdict='ACCESSIBLE CULTURAL SHOWCASE (High-LOD download on demand only)',
         alt_2d='Encyclopedia text, audio transcripts & ticketing remain open 2D web'),
    dict(ap='AP18_UNMAPPED', space_type='34 Residual Unmapped ISIC Industries (Open Evidence Classification)', space_m2=0,
         tri_low_k=0, tri_high_k=0, dc_low=0, dc_high=0, tex_mb=0, crowd_max=0, reuse_pct=100,
         wire_mb=0.5, physics='Default 2D baseline until specific spatial value demonstrated', acc='2D_PREFERRED',
         verdict='DEFAULT 2D UNTIL CASE PROVEN (Reconciles remaining 34/419 ISIC classes)',
         alt_2d='Prevents arbitrary 3D bloat across unvalidated specialty industries'),
]


def compute_workload_taxonomy():
    ap_counts = read_p07_ap_counts()
    rows = []
    for w in WORKLOAD_SPECS:
        cnt = 34 if w['ap'] == 'AP18_UNMAPPED' else ap_counts[w['ap']]
        rows.append({
            'workload_id': f'WLG-{w["ap"]}',
            'ap_family': w['ap'],
            'p02_isic_class_count': cnt,
            'environment_category': w['space_type'],
            'typical_footprint_m2': w['space_m2'],
            'provisional_tri_k_low_tier': w['tri_low_k'],
            'provisional_tri_k_high_tier': w['tri_high_k'],
            'provisional_draw_calls_low': w['dc_low'],
            'provisional_draw_calls_high': w['dc_high'],
            'pbr_texture_pool_mb_cap': w['tex_mb'],
            'visible_crowd_cap_peers': w['crowd_max'],
            'instancing_asset_reuse_pct': w['reuse_pct'],
            'initial_wire_payload_mb': w['wire_mb'],
            'simulation_and_collision_mode': w['physics'],
            'accuracy_criticality': w['acc'],
            'rendering_verdict': w['verdict'],
            'conventional_2d_boundary': w['alt_2d'],
        })
    return rows


# ==============================================================================
# PART 2: EIGHT DEVICE QUALITY TIERS (PROVISIONAL DESIGN ENVELOPES - UNMEASURED)
# ==============================================================================
DEVICE_SPECS = [
    dict(id='DQT-01', cls='Low-End Android (India/LMIC Entry)',
         hw='4GB RAM (64GB eMMC; ~1.5GB free user headroom), Helio G81 / Unisoc T7250, Mali-G52, Android 12-14',
         res='360x800 CSS / 540x960 (0.65x DRS)', fps=30, p50=26.0, p95=33.0, p99=46.0,
         cpu_cap=65, gpu_cap=75, ram_mb=550, vram_mb=180, cache_mb=65, therm_min=15,
         bat_pct_hr=18.0, wire_mb=12.0, sync_mb_hr=14.0,
         scale_policy='Static DRS 0.65x + Nearest bilinear; ZERO dynamic shadows; max 12 full avatars -> 2D card switch if OOM/thermal hits',
         status='PROVISIONAL TARGET ONLY (ZERO Android Go/entry device telemetry captured)'),
    dict(id='DQT-02', cls='Midrange Android ($150-$450 Mass Tier)',
         hw='6-8GB RAM / 128-256GB, Snapdragon 6/7 / Dimensity 7050, Adreno/Mali Vulkan/GLES3, Android 13-15',
         res='1080x2400 Native -> 720p-900p (0.75-0.85x DRS)', fps=30, p50=22.0, p95=31.0, p99=40.0,
         cpu_cap=60, gpu_cap=78, ram_mb=950, vram_mb=380, cache_mb=120, therm_min=28,
         bat_pct_hr=15.0, wire_mb=22.0, sync_mb_hr=18.0,
         scale_policy='Vulkan/WebGPU on Chrome 121+ else WebGL2; 1 directional shadow + baked GI; FP16 shaders; drops to 30 FPS stability cap',
         status='PROVISIONAL TARGET ONLY (ZERO midrange Android thermal capture executed)'),
    dict(id='DQT-03', cls='iOS / iPadOS (iPhone 13-16 & Standard iPad)',
         hw='4-8GB RAM Unified, Apple A15-A18 / M2 iPad, Metal 3 / Safari WebKit WKWebView (~strict Jetsam tab limits)',
         res='1170x2532 -> 0.75x-1.0x via MetalFX Spatial (Native)', fps=60, p50=13.5, p95=16.6, p99=24.0,
         cpu_cap=55, gpu_cap=72, ram_mb=850, vram_mb=360, cache_mb=120, therm_min=35,
         bat_pct_hr=14.0, wire_mb=22.0, sync_mb_hr=18.0,
         scale_policy='Safari WebGL2 universal default (+ WebGPU opt); native MetalFX Spatial if native; strict WKWebView buffer eviction avoids Jetsam crash',
         status='PROVISIONAL TARGET ONLY (ZERO physical iPhone/iPad Safari Jetsam capture executed)'),
    dict(id='DQT-04', cls='Windows Laptop / Desktop (Office iGPU vs RTX dGPU)',
         hw='8GB Iris Xe / Radeon iGPU (Base) to 16-32GB + RTX 3060/4060 (Ultra), Windows 11, DX12/Vulkan/Edge WebGPU',
         res='1920x1080 Base (0.85x FSR1/2) -> 2560x1440 Ultra', fps=60, p50=13.0, p95=16.6, p99=25.0,
         cpu_cap=50, gpu_cap=75, ram_mb=1800, vram_mb=1100, cache_mb=350, therm_min=120,
         bat_pct_hr=22.0, wire_mb=25.0, sync_mb_hr=22.0,
         scale_policy='Auto-tier by WebGPU GPUAdapterInfo: iGPU locks Medium (FSR2 upscaling); dGPU unlocks dynamic shadows & >=40 full avatars',
         status='PROVISIONAL TARGET ONLY (ZERO Windows laptop/desktop frame-time capture executed)'),
    dict(id='DQT-05', cls='macOS Desktop / Apple Silicon Laptop',
         hw='8-24GB Unified Memory, Apple M1-M5 (`Host Reference Noted Only: MacBook Air M5 16GB Metal 4`), macOS',
         res='2560x1664 Retina -> 1440x900 internal + MetalFX/WebGPU', fps=60, p50=11.0, p95=16.0, p99=22.0,
         cpu_cap=45, gpu_cap=68, ram_mb=2200, vram_mb=1400, cache_mb=400, therm_min=180,
         bat_pct_hr=12.0, wire_mb=25.0, sync_mb_hr=22.0,
         scale_policy='MetalFX Temporal/Spatial on Retina; WebGPU Safari/Chrome; fanless Air throttles after sustained load unless capped @ 60 FPS',
         status='HOST HARDWARE PROFILED ONLY (M5 16GB); 3D runtime frames UNMEASURED — DO NOT EXTRAPOLATE TO MOBILE'),
    dict(id='DQT-06', cls='Zero-Install Web Browser Shell (Chrome / Safari / Firefox)',
         hw='Shared cross-device browser sandbox (`Chrome ~70% global / >90% IN`); HTTP Archive ~2.5MB median baseline',
         res='Viewport-adaptive 720p-1080p (<2.5MB JS boot + stream)', fps=30, p50=18.0, p95=32.0, p99=45.0,
         cpu_cap=55, gpu_cap=75, ram_mb=750, vram_mb=300, cache_mb=100, therm_min=30,
         bat_pct_hr=16.0, wire_mb=22.0, sync_mb_hr=18.0,
         scale_policy='WebGPU preferred where adapter exists -> seamless WebGL2 fallback; IndexedDB immutable SHA-256 cache prevents redownload bloat',
         status='PROVISIONAL TARGET ONLY (WebGPU Android fragmentation & Safari memory caps require Phase 12/15 runs)'),
    dict(id='DQT-07', cls='Smart Television (Living-Room Cast / Watch View)',
         hw='1.5-2GB RAM budget quad-ARM Smart TV SoC (Android TV / Tizen / webOS), HDMI 4K display, D-pad remote ONLY',
         res='1080p UI stream / Passive Guided Tour Video/Simplified Cast', fps=30, p50=28.0, p95=33.0, p99=50.0,
         cpu_cap=70, gpu_cap=80, ram_mb=380, vram_mb=140, cache_mb=40, therm_min=240,
         bat_pct_hr=0.0, wire_mb=10.0, sync_mb_hr=12.0,
         scale_policy='NEVER require free 3D mouse/touch orbiting via TV remote: restricted strictly to guided camera tours, concerts (`AP12`), & family watch',
         status='PROVISIONAL TARGET ONLY (ZERO physical Smart TV hardware or remote test executed)'),
    dict(id='DQT-08', cls='Optional Standalone XR Headset / Mixed Reality Glasses',
         hw='Quest 3S/3 (`8GB-12GB`) or Vision Pro / XR WebXR (`STRICTLY OPTIONAL - 2025 shipments -12%`)',
         res='~1832x1920/eye stereoview @ 72-90Hz (fixed foveated render)', fps=72, p50=11.0, p95=13.8, p99=17.5,
         cpu_cap=65, gpu_cap=82, ram_mb=1600, vram_mb=750, cache_mb=250, therm_min=45,
         bat_pct_hr=38.0, wire_mb=25.0, sync_mb_hr=24.0,
         scale_policy='Multiview stereo pass + snap-turn teleportation strictly optional (`EXP_H`); mandatory comfort vignette & 2D planar escape',
         status='PROVISIONAL TARGET ONLY (ZERO XR HMD trials executed; cybersickness constraints unverified)'),
]


def compute_device_quality_tiers():
    rows = []
    for d in DEVICE_SPECS:
        rows.append({
            'tier_id': d['id'],
            'device_platform': d['cls'],
            'representative_hardware_os': d['hw'],
            'target_viewport_and_drs_res': d['res'],
            'target_fps': d['fps'],
            'provisional_p50_frame_ms': d['p50'],
            'provisional_p95_frame_ms': d['p95'],
            'provisional_p99_stutter_ms': d['p99'],
            'cpu_util_cap_pct': d['cpu_cap'],
            'gpu_util_cap_pct': d['gpu_cap'],
            'peak_ram_budget_mb': d['ram_mb'],
            'peak_vram_budget_mb': d['vram_mb'],
            'persistent_local_cache_cap_mb': d['cache_mb'],
            'thermal_sustained_window_min': d['therm_min'],
            'battery_drain_pct_hr_target': d['bat_pct_hr'],
            'initial_wire_bw_cap_mb': d['wire_mb'],
            'sustained_sync_mb_hr': d['sync_mb_hr'],
            'scaling_and_degradation_policy': d['scale_policy'],
            'measurement_epistemic_status': d['status'],
        })
    return rows


# ==============================================================================
# PART 3: ASSET OPTIMIZATION & LOCAL VS HYBRID VS CLOUD GPU COST/ENERGY MODEL
# ==============================================================================
def compute_rendering_economics():
    rows = []

    # Section A: 4 Asset Pipeline Stages on Identical Typical Multi-Tenant Showroom/Classroom Scene
    opt_stages = [
        ('OPT-01-NAIVE', 'Naive Unoptimized DCC Export (PNG RGBA8 + Uncompressed Triangles + No LODs)',
         98.0, 98.0, 1250000, 1450, 420.0, 392.0, 4.9, 0.0115,
         'Explodes 4GB Android RAM (>420MB RGBA8 VRAM); 39s load @ 20Mbps or >6.5 min on weak rural 2Mbps link (~11.5 Wh/user-hr w/ heavy CPU/GPU churn)'),
        ('OPT-02-DRACO-JPEG', 'Legacy GLB (Draco Geometry + Standard JPEG/PNG + Manual Scale Check)',
         36.5, 32.1, 480000, 420, 290.0, 128.4, 1.6, 0.0074,
         'Slow WASM CPU decode freeze during page load; uncompressed PNG->GPU RGBA8 still exceeds 4GB mobile budget (~7.4 Wh/user-hr)'),
        ('OPT-03-KTX2-MESHOPT', 'Target NexUP Standard (`meshopt` BufferView + `KTX2 BasisU ETC1S/UASTC` + 3 LODs + GPU Instancing)',
         25.0, 22.0, 210000, 140, 82.0, 17.6, 0.45, 0.0042,
         'Reconciles P10 <25MB raw / 22MB wire ceiling; KTX2 uploads hardware-compressed directly to Adreno/Metal/BC7 (~5x lower VRAM; ~4.2 Wh/hr)'),
        ('OPT-04-LIGHT-2D-FALLBACK', 'Low-End Android / Weak 3G Fallback (`12MB` Micro-GLB LOD2 + Impostor Crowds + 2D Price/Spec Lock)',
         12.0, 10.6, 45000, 55, 38.0, 8.5, 0.20, 0.0031,
         'Fits Android Go/4GB RAM cleanly; keeps hazardous lab colors, prices & dims exact via HTML DOM overlay (~3.1 Wh/hr)'),
    ]
    for oid, desc, raw_mb, wire_mb, tris, dc, vram_mb, load_2mbps_s, cold_s, kwh_u_hr, note in opt_stages:
        rows.append({
            'record_id': oid,
            'model_category': 'Asset Compression Stage',
            'workload_baseline': 'Single Store/Classroom Scene (`210k->45k` target triangles)',
            'cloud_gpu_share_pct': 0.0,
            'raw_scene_or_stream_mb': raw_mb,
            'wire_egress_gb_per_session': round(wire_mb / 1000.0, 4),
            'scene_vram_mb': vram_mb,
            'draw_calls': dc,
            'cold_wake_or_decode_s': cold_s,
            'compute_and_gpu_usd_hr': 0.001,
            'network_delivery_usd_hr': round((wire_mb / 1000.0) * CDN_AWS_BLENDED_GB * 2.14, 4),
            'total_infra_usd_per_user_hr': round(0.001 + (wire_mb / 1000.0) * CDN_AWS_BLENDED_GB * 2.14, 4),
            'est_total_energy_kwh_per_user_hr': kwh_u_hr,
            'budget_4gb_android_viability': 'PASS_TARGET' if vram_mb <= 180.0 else 'FAIL_OOM_RISK',
            'epistemic_note': f'PROVISIONAL MODEL ESTIMATE: {note}'
        })

    # Section B: Equal-Workload Comparison Across Local vs Hybrid vs 100% Cloud GPU (per 1M Monthly User Hours @ 28m avg)
    # Using SWL-1M scale = 3,920,000 monthly user hours (8.4M sessions) for exact continuity with Phase 10 ARCH-02/06/07!
    scenarios = [
        ('RCM-01-LOCAL-R2', 'Local vs Cloud Equal Workload (`SWL-1M` = 3.92M hrs/mo)',
         '100% Client Local WebGPU/WebGL2 + Cold R2 Storage ($0 Origin Miss)',
         0.0, 22.0, 82.0, 140, 1.4, 0.0009, 0.0052, 0.0175, 0.0042,
         'PASS_IF_LOD_ENFORCED', 'Zero cloud GPU bills; scales effortlessly if KTX2/meshopt holds <=22MB wire budget ($68.6k/mo full ARCH-02 parity)'),
        ('RCM-02-LOCAL-OCI-LOW', 'Local vs Cloud Equal Workload (`SWL-1M` = 3.92M hrs/mo)',
         '100% Client Local + Low-Egress OCI (10TB Free) + Edge SFU (`ARCH-08`)',
         0.0, 22.0, 82.0, 140, 1.4, 0.0003, 0.0007, 0.0050, 0.0042,
         'PASS_IF_LOD_ENFORCED', 'Cheapest multi-cloud variable footprint ($0.005/user-hr direct backend = $19.7k/mo) — trades lower India PoP choice if Hetzner used'),
        ('RCM-03-HYBRID-2PCT', 'Local vs Cloud Equal Workload (`SWL-1M` = 3.92M hrs/mo)',
         '98% Local Client + 2% Enterprise CAD / Locked Legacy Fallback (L4 @ $0.85/hr)',
         2.0, 22.0, 82.0, 140, 3.2, 0.0094, 0.0106, 0.0285, 0.0061,
         'PAID_SEAT_ONLY', 'Restricting cloud GPU strictly to 2% paid CAD/engineering hours keeps blended cost low while funding L4 GPUs via seat add-ons'),
        ('RCM-04-HYBRID-5PCT', 'Local vs Cloud Equal Workload (`SWL-1M` = 3.92M hrs/mo)',
         '95% Local Client + 5% Cloud GPU Fallback (`ARCH-07` Parity)',
         5.0, 22.0, 82.0, 140, 5.5, 0.0222, 0.0185, 0.0455, 0.0090,
         'ARPU_DEPENDENT_HYP', 'Matches Phase 10 ARCH-07 ($178.3k/mo direct infra -> $0.0455/hr blended); viable at $3.43M S13 ARPU (+$214k FCF), loses money at $485k ARPU'),
        ('RCM-05-HYBRID-15PCT', 'Local vs Cloud Equal Workload (`SWL-1M` = 3.92M hrs/mo)',
         '85% Local Client + 15% Cloud GPU Fallback (Budget Android Unoptimized Relief)',
         15.0, 22.0, 82.0, 140, 10.5, 0.0647, 0.0451, 0.1190, 0.0185,
         'FAIL_ECON_WITHOUT_SURCHARGE', '15% cloud fallback multiplies infra bill >5.8x over local rendering ($397.7k/mo) — unsustainable for free consumer traffic'),
        ('RCM-06-CLOUD-720P', 'Local vs Cloud Equal Workload (`SWL-1M` = 3.92M hrs/mo)',
         '100% Cloud GPU Streaming (720p ~3.3 Mbps / 1.5 GB/hr + 2 users/L4 `ARCH-06`)',
         100.0, 1500.0, 0.0, 0, 14.0, 0.4259, 0.1380, 0.6104, 0.1008,
         'BANKRUPTCY_IF_FREE', 'Matches Phase 10 ARCH-06 ($2.39M/mo -> $0.610/user-hr); consumes ~24x more total energy/user-hr than local WebGPU'),
        ('RCM-07-CLOUD-1080P', 'Local vs Cloud Equal Workload (`SWL-1M` = 3.92M hrs/mo)',
         '100% High-Fidelity Cloud Pixel Streaming (1080p60 6.5 Mbps / 2.925 GB/hr / 1 user/L4)',
         100.0, 2925.0, 0.0, 0, 16.5, 0.8509, 0.2691, 1.1760, 0.1983,
         'ENTERPRISE_BESPOKE_ONLY', '1 dedicated L4/user + 2.925 GB/hr video egress costs ~$1.18/user-hr & ~198 Wh/hr — ONLY viable for $50-$150/seat CAD/medical training'),
        ('RCM-08-CAD-WORKSTATION', 'Bespoke Enterprise CAD Simulation (`50k hrs/mo` Industrial Seat Tier)',
         '100% Server Workstation GPU Pass-Through (`STEP/OpenUSD` Private Industrial Twin)',
         100.0, 2925.0, 0.0, 0, 18.0, 0.8509, 0.2691, 1.1760, 0.1983,
         'VIABLE_AT_$99+_SEAT', 'Demonstrates why workstation GPU streaming belongs strictly to bespoke B2B industrial licenses where 40hr/mo usage = $47 infra under $149+ seat'),
    ]
    for rid, wlbl, desc, gpu_pct, mb_or_hr, vram_mb, dc, wake_s, cpu_gpu_hr, net_hr, tot_hr, kwh_hr, pass_st, note in scenarios:
        rows.append({
            'record_id': rid,
            'model_category': wlbl,
            'workload_baseline': desc,
            'cloud_gpu_share_pct': gpu_pct,
            'raw_scene_or_stream_mb': mb_or_hr,
            'wire_egress_gb_per_session': round((mb_or_hr / 1000.0) * (28.0 / 60.0), 4) if gpu_pct > 20 else round((22.0 / 1000.0), 4),
            'scene_vram_mb': vram_mb,
            'draw_calls': dc,
            'cold_wake_or_decode_s': wake_s,
            'compute_and_gpu_usd_hr': cpu_gpu_hr,
            'network_delivery_usd_hr': net_hr,
            'total_infra_usd_per_user_hr': tot_hr,
            'est_total_energy_kwh_per_user_hr': kwh_hr,
            'budget_4gb_android_viability': pass_st,
            'epistemic_note': f'PROVISIONAL COST/ENERGY MODEL (D0): {note}'
        })

    return rows


def main():
    wl = compute_workload_taxonomy()
    dq = compute_device_quality_tiers()
    re = compute_rendering_economics()
    write_csv('workload_taxonomy_global', wl)
    write_csv('device_quality_tiers', dq)
    write_csv('optimization_and_rendering_economics', re)
    print(f'Generated {len(wl)} workload families, {len(dq)} device quality tiers & {len(re)} rendering optimization rows cleanly.')


if __name__ == '__main__':
    main()
