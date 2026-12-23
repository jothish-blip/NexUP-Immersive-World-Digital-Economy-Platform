#!/usr/bin/env python3
"""
Phase 12 Reproducible Cross-Platform Compatibility, Sector Mapping & Store/QA Economics Engine.
Generates (ONLY when invoked directly via main()):
  1. data/sector_platform_constraints.csv (Maps ALL 17 Phase 02/07 AP families + AP18_UNMAPPED = 419 ISIC classes to platform realities)
  2. data/platform_cost_and_complexity_scenarios.csv (7 cross-platform delivery/distribution/QA/compatibility scenarios CPC-01..07
     showing store fees [separating one-time Play $25 setup from annual Apple $99/yr], consistent Play Asset Delivery CDN weighting,
     CI/QA matrix headcount, & cloud GPU fallback effects against Phase 10/11 unit economics)

IMPORTANT EPISTEMIC BOUNDARY:
- External store terms (Apple $99/yr + 3.1.1/3.1.3(d)(e)/4.7, Google Play $25 ONE-TIME reg + 15% first-$1M fee, EU EAA June 2025)
  are primary documented baselines; engineering QA FTE rates, user OS shares (e.g. 35% Android Play share), & digital IAP GMV splits
  are strictly D0 HYPOTHETICAL SCENARIOS.
"""
import csv
import importlib.util
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data'
P11_WL = BASE.parent / '11-graphics-performance' / 'data' / 'workload_taxonomy_global.csv'


def write_csv(name, rows):
    path = DATA / f'{name}.csv'
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()})


def load_p11_workloads():
    with P11_WL.open(newline='', encoding='utf-8') as f:
        return {r['ap_family']: r for r in csv.DictReader(f)}


# ==============================================================================
# PART 1: COMPLETE 419-ISIC SECTOR TO PLATFORM CONSTRAINT MATRIX (SPC-01..18)
# ==============================================================================
SECTOR_SPECS = [
    dict(ap='AP01', sector='Architecture Construction & Lease Shell Reviews',
         web='PRIMARY (`<=22MB` URL on laptop; simplified 12MB on 4GB phone)',
         ios='SAFARI_WEB_PREFERRED (App binary blocked unless index/IAP per 4.7)',
         android='CHROME_WEBGPU_OR_WEBGL2 (Play wrapper adds large PAD optional packs)',
         desktop='STRONGLY_RECOMMENDED (Windows MSIX/Mac Notarized optional for IFC authoring)',
         tv='WATCH_ONLY (Passive guided apartment walkthrough via D-pad)',
         gap='HIGH: Multi-100MB IFC models crash WKWebView Jetsam & 4GB Android unless decimated or L4-streamed (`RCM-08`)',
         workaround='Enforce browser LOD1 (`14.5MB`) + 2D dimension DOM table; reserve native/cloud workstation (`RCM-08`) for BIM drafters'),
    dict(ap='AP02', sector='Industrial Manufacturing Equipment & Maintenance',
         web='CONDITIONAL (`19MB` simplified bay; fails raw CAD STEP without bake)',
         ios='CONDITIONAL_READONLY (iPad field review via Safari/WebGL2; avoid App Store gate)',
         android='CONDITIONAL_TABLET (Midrange rugged Android >=6GB; low 4GB clips textures)',
         desktop='PRIMARY_AUTHOR_AND_ENGINEER (Workstation mouse + multi-monitor UIA)',
         tv='UNSUITABLE (Requires precise orbit/section-plane slicing)',
         gap='CRITICAL: Proprietary STEP/NURBS geometries exceed browser buffers & confidential NDA specs forbid unencrypted local WebGL caching',
         workaround='Ship simplified collision hulls to browsers OR bill `$99+/seat` cloud Pixel Streaming (`RCM-08`) to protect NDA IP'),
    dict(ap='AP03', sector='Travel Hospitality & Accessible Venue Sightlines',
         web='PRIMARY_ZERO_INSTALL (Crucial because travelers click QR/booking links once!)',
         ios='SAFARI_DIRECT_URL (Avoid forcing 100MB app store install pre-booking)',
         android='CHROME_MOBILE_4GB_READY (`12MB` pack + 2D floorplan instant fallback)',
         desktop='PRIMARY_PARITY (Easy trip-planning tabs + keyboard nav)',
         tv='STRONG_FIT_CAST (Family vacation/venue seat planning on living-room TV)',
         gap='MEDIUM: Safari WKWebView LRU storage evicts cached hotels cleanly; poor rural hotel Wi-Fi stalls >20MB textures; physical tax relies on venue/customer country not OS GPS alone',
         workaround='Progressive `2D` dimension table + clickable seat viewpoints BEFORE heavy 3D pano load (`FB01`)'),
    dict(ap='AP04', sector='Technical Warranty Support & Hardware Triage',
         web='PRIMARY_LINK_FROM_TICKET (Launched directly from support SMS/email)',
         ios='SAFARI_WEB (`Camera/Audio permissions` explicitly consented per session; physical warranty exempt per 3.1.3(d/e))',
         android='CHROME_MOBILE (Works on 4GB phone via `8.5MB` exploded subassembly)',
         desktop='PRIMARY_AGENT_VIEW (Screen-share + synced pointer)',
         tv='UNSUITABLE (2-way small text/screw color inspection fails at 10-foot view)',
         gap='MEDIUM: Corporate VPNs/firewalls block UDP WebRTC requiring HTTPS WebSocket + TURN port 443 fallback',
         workaround='Mandate WebSocket fallback for pointer coordinates + TCP/TLS TURN for Tier-2 audio (`TR03`)'),
    dict(ap='AP05', sector='Schools Universities Hazardous Labs & Vocational Training',
         web='PRIMARY_CLASSROOM_CHROMEBOOK (`4-8GB` school Chromebooks MUST pass EAA/WCAG)',
         ios='CONDITIONAL_IPAD_SAFARI (`3.1.3(d)` exempts 1-to-1 live tutoring; 1-to-many B2C courses hit Apple 3.1.1 IAP if sold inside iOS app!)',
         android='SUPPORTED_MIDRANGE_OR_DOM (`DQT-01` drops shaders; keeps dials crisp)',
         desktop='PRIMARY_LAB_SIM (Full keyboard + NVDA/Narrator + caption parity)',
         tv='PASSIVE_LECTURE_ONLY (Watch instructor demo via TV captions)',
         gap='CRITICAL: EU EAA (`June 2025`) & US ADA Title II mandate 100% keyboard/screen-reader parity; canvas-only lab equipment fails procurement!',
         workaround='Parallel semantic ARIA step checklist & keyboard lab controls outside 3D canvas (`FB08`); bill institutional cohorts via Web/B2B invoice'),
    dict(ap='AP06', sector='Physical Healthcare Therapy & Tactile Services',
         web='2D_ONLY_BYPASS (`0.5MB` intake scheduling form + practitioner license badge)',
         ios='SAFARI_OR_APP_2D (Physical services & 1-on-1 live telehealth exempt from IAP per `3.1.3(d)/(e)`)',
         android='CHROME_ANDROID_4GB_READY (Fast `2D` WhatsApp-friendly card)',
         desktop='2D_SCHEDULING_PORTAL',
         tv='UNSUITABLE_PRIVACY (Never render personal clinical intake on shared living-room TV!)',
         gap='HIGH PRIVACY: Shared household Android phones expose medical/therapy tabs unless ephemeral session purge works',
         workaround='Enforce 1-tap `FB12` shared-phone exit clearing cookies/IndexedDB cleanly & keep 100% 2D'),
    dict(ap='AP07', sector='Tax Gov Permitting Banking KYC & Admin Forms',
         web='100PCT_2D_WCAG_HTML (`0.4MB` DOM form; WebGL completely bypassed!)',
         ios='SAFARI_WEBAUTHN_PASSKEY (Zero App Store tax; browser passkey autofill & accessibility intact vs WebView credential traps)',
         android='CHROME_2D_HTML (Works on Android Go `2GB/4GB` & unreliable 3G connections)',
         desktop='100PCT_2D_WCAG_HTML (`UIA / Narrator` + keyboard compliance)',
         tv='UNSUITABLE_FORBIDDEN (Insecure & unusable via TV remote)',
         gap='HIGH COMPLIANCE: Putting regulatory forms inside 3D canvases or unbridged WebViews breaks passkey autofill, screen readers & EU EAA compliance',
         workaround='Bypass 3D engine & hybrid WebViews cleanly (`FB11`); link strictly via system browser NexNodes REST + HTML forms'),
    dict(ap='AP08', sector='Homes Studios Offices & Opt-In Community Clubrooms',
         web='PRIMARY_BROWSER_HUB (11.5MB room + spatial voice + persistent IndexedDB prefs)',
         ios='CONDITIONAL_BACKGROUND_DROP (`Background App Refresh` suspends WebSocket <30s on minimize)',
         android='CONDITIONAL_DOZE (`Android Doze` suspends sockets when screen locked unless FCM push wake)',
         desktop='STRONG_MULTITASK (Persistent window alongside Slack/Docs + keyboard mute)',
         tv='WATCH_HANGOUT_LITE (Audio + avatar lounge TV mode via controller/remote)',
         gap='MEDIUM: Minimizing phone browser to answer WhatsApp breaks active room WebSocket unless graceful delta resume works',
         workaround='Epoch/sequence catch-up resume (`<3s` on foreground focus) + FCM/APNs optional chime wake without keepalive drain'),
    dict(ap='AP09', sector='Creator 3D Asset Storefronts & Versioned Galleries',
         web='PRIMARY_INSPECTOR_URL (`18MB` turntable glTF preview + clean web license checkout)',
         ios='HIGH_STORE_FRICTION (`Apple 3.1.1` demands 30%/15% IAP on digital 3D assets unlocked inside native iOS app!)',
         android='HIGH_STORE_FRICTION (`Google Play Billing` 15%/30% on digital goods sold inside Play app!)',
         desktop='PRIMARY_PRO_DOWNLOAD (Direct `.glb/.usd` ZIP creator exits cleanly to Blender/Godot)',
         tv='PASSIVE_GALLERY_ONLY (Cannot download or unzip 3D assets cleanly on Smart TV)',
         gap='CRITICAL DISTRIBUTION FEE: Selling digital avatar outfits/3D templates inside native App Store triggers 15-30% platform cut!',
         workaround='Execute creator marketplace purchases via open Web browser SaaS checkout (`Phase 06 Merchant/Web Direct`), inspect read-only in native apps'),
    dict(ap='AP10', sector='Civic Districts Transit Hubs & Public Zoning Reviews',
         web='PRIMARY_PUBLIC_URL (`22MB` streamed urban block; zero-install citizen access)',
         ios='SAFARI_SUPPORTED (Public civic consultations must remain free without app store login walls)',
         android='MIDRANGE_OR_LITE_2D (`DQT-01` uses `12MB` ortho view so rural residents are not excluded)',
         desktop='PRIMARY_PLANNER_AND_ACCESSIBLE (Keyboard waypoint jumps + `WCAG 2.2` audit log)',
         tv='CONDITIONAL_TOWN_HALL_VIEW (Cast civic street options smoothly on community screens)',
         gap='HIGH ACCESSIBILITY: Public-sector EU/US tenders (`EAA/ADA`) legally reject 3D visualizations lacking text/keyboard objection equivalence',
         workaround='Mandatory paired HTML accessibility table listing sun-shadow deltas, dimensions & direct form submit'),
    dict(ap='AP11', sector='Private Legal Medical Financial Consultations (`E2EE`)',
         web='2D_VIDEO_FIRST (`WebRTC E2EE` call + optional `2MB` single diagram popup)',
         ios='SAFARI_OR_NATIVE_CALLKIT (`3.1.3(d)` EXEMPTS 1-to-1 live real-time advice from Apple IAP; group webinars still pay IAP!)',
         android='CHROME_WEBRTC_LOW_BW (Audio degrades gracefully down to 32 kbps on 3G)',
         desktop='PRIMARY_ADVISOR_DESK (Document screen-share + accessible transcripts)',
         tv='UNSUITABLE_FORBIDDEN (Confidential counseling unsuited for family TV screens)',
         gap='MEDIUM NAT/SCOPE: Strict firewalls block UDP P2P requiring TLS TCP 443 TURN relay; 1-to-1 vs 1-to-many boundary governs iOS IAP',
         workaround='Keep consultations 2D WebRTC/audio first + TURN 443 relay (`FB11`); bill 1-to-many cohorts cleanly on external Web'),
    dict(ap='AP12', sector='Live Concerts Performances & Overflow Broadcast Events',
         web='PRIMARY_ATTENDEE_SHARD (`21MB` hall + `<=80`-peer instanced crowd + adaptive video stream)',
         ios='SAFARI_WEBAUDIO_GESTURE (Requires explicit tap to unlock Safari AudioContext; paid virtual stream tickets hit 3.1.1 inside iOS app!)',
         android='MIDRANGE_OR_AUDIO_ONLY (`4GB` caps avatars to 12 real + 68 impostors `FB04`)',
         desktop='PRIMARY_MULTI_VIEW (`Gamepad/Keyboard` camera presets + live captions)',
         tv='STRONG_FIT_PRIMARY (Best living-room use case: 55" concert stream + D-pad group reaction bar)',
         gap='HIGH TELEMETRY/INPUT: Unbatched TV WebGL crashes 1.5GB TV SoCs; Safari blocks un-tapped autoplay audio',
         workaround='Tap-to-join audio unlock modal + Smart TV routes cleanly to passive 1080p stream + crisp 5-button overlay; web ticketing for digital shows'),
    dict(ap='AP13', sector='Custom Parametric Fit Millwork Eyewear Watches Retail',
         web='PRIMARY_EMBED_WIDGET (`14MB` SKU configurator embedded cleanly on merchant site!)',
         ios='SAFARI_QUICKLOOK_COMPAT (`3.1.3(e)` exempts physical shipped goods from IAP; note WKWebView blocks Apple Pay if script-injected `XP29`)',
         android='CHROME_ANDROID_4GB_READY (`UASTC` hero fabric/swatch clarity locked; native WebView requires `upi://` intent bridge)',
         desktop='PRIMARY_CONFIGURATOR (Exact color & millimeter caliper inspector)',
         tv='UNSUITABLE_LIMITED (Color calibration unverified on varied home TVs; awkward remote sliders)',
         gap='MEDIUM COLOR/INPUT: Mobile touch pinch-rotate traps single-finger users unless +/- Orbit buttons exist (`O07`); WebView breaks Apple Pay/UPI links',
         workaround='Visible ARIA +/- Rotate & Material Swatch buttons + route final payment to system browser/native acquirer sheet (`FB08`)'),
    dict(ap='AP14', sector='Household Furniture Co-Buying & Commercial Mall Wings',
         web='PRIMARY_INVITE_URL (`13.5MB` private room -> hands off cart cleanly to merchant URL!)',
         ios='SAFARI_PREFERRED (Shared mobile link via iMessage/WhatsApp -> direct physical purchase zero IAP via `3.1.3(e)`)',
         android='CHROME_MOBILE_4GB_READY (`WhatsApp link -> Chrome` <5s; offline cart preserved via server sync, live checkout re-priced online)',
         desktop='PRIMARY_CO_BUYING (Multi-user synchronized room snap-grid)',
         tv='CONDITIONAL_FAMILY_REVIEW (Cast living-room sofa preview cleanly to TV for household consensus; finish pay on phone!)',
         gap='MEDIUM CACHE: Returning families on `Firefox`/`Safari` lose local caches if IndexedDB evicts (`XP22`)',
         workaround='Store room layout/cart state server-side (`SVC06`) treating IndexedDB strictly as disposable `.glb` mesh cache; re-lock stock/price online pre-pay'),
    dict(ap='AP15', sector='Pre-Hire Remote Workplace Tour & Safety Orientation',
         web='PRIMARY_CANDIDATE_LINK (`16MB` anonymized facility tour works on candidate personal phone)',
         ios='SAFARI_SUPPORTED (`$0` install friction for job applicants)',
         android='CHROME_ANDROID (`1-tap reduced motion` + audio safety transcript)',
         desktop='PRIMARY_HR_REVIEW',
         tv='PASSIVE_TOUR_ONLY (Rarely needed outside group hiring kiosks)',
         gap='LOW-MEDIUM: Enterprise HR SSO/employer domain verification must work without forcing app installs on blue-collar applicants',
         workaround='Scoped temporary invite URLs (`Phase 10 INT10`) expiring cleanly post-interview'),
    dict(ap='AP16', sector='Logistics Fleet Dispatch & Rare Heavy Crane Lift Planning',
         web='2D_GIS_FIRST (`95%` routine routes purely 2D Web GIS; load 3D `12MB` crane sweep ONLY if lift clashes)',
         ios='SAFARI_OR_FIELD_IPAD (`Offline cached map tiles`)',
         android='RUGGED_ANDROID_2D_PRIMARY (Minimal battery/data drain for drivers in field)',
         desktop='DISPATCH_CONTROL_CENTER (Multi-screen tables + rare 3D crane CAD modal)',
         tv='WALLBOARD_DASHBOARD_CAST (Read-only 2D hub status screen in warehouse)',
         gap='MEDIUM NETWORK: Field drivers drop 4G repeatedly inside warehouses; real-time WebSockets thrash battery',
         workaround='2D offline-first queue + WorkManager (`XP11`) telemetry batches; isolate 3D lift planner to desktop supervisors'),
    dict(ap='AP17', sector='Museum Heritage Artifacts & Multi-Era Cultural Tours',
         web='PRIMARY_QR_EXHIBIT_LINK (Scan museum QR -> inspect hi-res/low-res LOD in Chrome/Safari)',
         ios='SAFARI_SUPPORTED (Optional `USDZ` / `glTF` inspect)',
         android='CHROME_ANDROID (Audio narration + live captions)',
         desktop='PRIMARY_CLASSROOM_PREP',
         tv='STRONG_FIT_CULTURAL_CAST (Guided museum docent tour on Smart TV in schools/homes)',
         gap='MEDIUM STORAGE: Streaming full heritage meshes drains India tourist prepaid SIMs unless LOD1 opens first',
         workaround='Load `10MB` museum summary mesh first; stream `19.5MB` close-up texture ONLY on explicit "Inspect Surface" tap'),
    dict(ap='AP18_UNMAPPED', sector='Residual 34 Unmapped ISIC Sectors (`Open Classification`)',
         web='DEFAULT_2D_WEB_BASELINE (`0.5MB` accessible HTML until spatial value proven)',
         ios='SAFARI_2D_HTML',
         android='CHROME_2D_HTML',
         desktop='2D_HTML_PORTAL',
         tv='UNSUITABLE',
         gap='POLICY DISCIPLINE: Avoid inventing artificial 3D workloads across unproven industries',
         workaround='Maintain clean 2D baseline pending Phase 02/04 workflow demand evidence'),
]


def compute_sector_platform_constraints():
    wl = load_p11_workloads()
    rows = []
    for s in SECTOR_SPECS:
        w = wl[s['ap']]
        rows.append({
            'sector_constraint_id': f'SPC-{s["ap"]}',
            'ap_family': s['ap'],
            'p02_isic_class_count': int(w['p02_isic_class_count']),
            'sector_domain': s['sector'],
            'web_browser_status': s['web'],
            'ios_ipados_status': s['ios'],
            'android_status': s['android'],
            'windows_macos_desktop_status': s['desktop'],
            'smart_tv_console_status': s['tv'],
            'primary_compatibility_gap': s['gap'],
            'documented_workaround_or_deferral': s['workaround'],
        })
    return rows


# ==============================================================================
# PART 2: PLATFORM DISTRIBUTION COST, QA EFFORT & COMPATIBILITY SCENARIOS (CPC-01..07)
# ==============================================================================
def compute_platform_cost_scenarios():
    p10_spec = importlib.util.spec_from_file_location('p10_model', BASE.parent / '10-nexnodes' / 'model.py')
    p10_mod = importlib.util.module_from_spec(p10_spec)
    p10_spec.loader.exec_module(p10_mod)
    p10_wl = {r['scale_id']: r for r in p10_mod.compute_scale_workloads()}
    a02 = next(a for a in p10_mod.ARCH_SPECS if a['id'] == 'ARCH-02')
    r02 = p10_mod.eval_arch(a02, p10_wl)
    base_infra_mo = r02['direct_infra_total_usd']  # $68,621.5526 exact

    # Modeled D0 Scenario Parameters:
    # SWL-1M Rev = $485,000/mo ($285k B2B SaaS / physical web attribution + $200k digital goods pool where 50% [$100k] crosses native IAP if enabled).
    # Play Asset Delivery (PAD) saves 45% of asset CDN egress strictly on the Android Play app share (modeled 35% -> 15.75% consistent global CDN save!).
    # Google Play Console $25 registration is ONE-TIME setup (`$0/mo` recurring OPEX); Apple Developer ($99/yr) & EV MSIX ($199/yr) recur annually!
    DIGITAL_ELIGIBLE_VOL_USD = 200000.0
    TOTAL_REV_USD = 485000.0
    ANDROID_PLAY_PAD_GLOBAL_SAVE = 0.35 * 0.45  # 0.1575 consistent across Play wrapper scenarios!

    configs = [
        dict(cid='CPC-01', name='Open Web / PWA Core First (Zero-Install URL Shell + Desktop/Mobile Web)',
             platforms='Web (`Chrome/Safari/Firefox` + Mobile Browsers)',
             setup_onetime_usd=0.0, recurring_reg_yr_usd=0.0, digital_iap_rate=0.0, pad_cdn_save_pct=0.0, extra_gpu_share=0.0,
             ci_qa_device_lab_usd_mo=8500.0, cross_eng_sre_delta_mo=0.0, qa_test_targets=4,
             coverage='Mobile/desktop WebGL2/WebGPU browsers + 2D HTML (excludes TV & VR unless casted; exact % telemetry unmeasured)',
             verdict='HIGHEST MARGIN / FASTEST ITERATION: $0 store toll + 1 codebase; ideal Phase 17 candidate base'),
        dict(cid='CPC-02', name='Web PWA + Android Google Play Wrapper (Play Asset Delivery + In-App Play Billing 15%)',
             platforms='Web + Android APK/AAB (Play Store w/ In-App Digital IAP)',
             setup_onetime_usd=25.0, recurring_reg_yr_usd=0.0, digital_iap_rate=0.15, pad_cdn_save_pct=ANDROID_PLAY_PAD_GLOBAL_SAVE, extra_gpu_share=0.0,
             ci_qa_device_lab_usd_mo=21000.0, cross_eng_sre_delta_mo=12000.0, qa_test_targets=9,
             coverage='Adds home-screen push/FCM + Doze WorkManager + PAD offline packs (35% Android share saves 15.75% global asset CDN = $2.2k/mo)',
             verdict='MODERATE TAX ONLY IF DIGITAL IAP SOLD IN-APP (15% <=$1M XP28): $25 ONE-TIME reg; PAD CDN savings (-$2.2k) dwarfed by +$48k IAP+QA burden'),
        dict(cid='CPC-03', name='Web + Dual Android Play & iOS App Store Native Digital Checkout (15-30% IAP + WKWebView)',
             platforms='Web + Android Play + iOS/iPadOS App Store (Dual Mobile)',
             setup_onetime_usd=25.0, recurring_reg_yr_usd=99.0, digital_iap_rate=0.225, pad_cdn_save_pct=ANDROID_PLAY_PAD_GLOBAL_SAVE, extra_gpu_share=0.0,
             ci_qa_device_lab_usd_mo=38000.0, cross_eng_sre_delta_mo=24000.0, qa_test_targets=15,
             coverage='Full mobile store presence (keeps consistent 15.75% Android PAD save); triggers Safari WKWebView Jetsam & Guideline 4.7 review queue',
             verdict='SEVERE MARGIN & VELOCITY DRAG IF DIGITAL SOLD IN-APP: $22.5k/mo IAP tax + $62k/mo QA/eng tax crushes low-ARPU $485k tier!'),
        dict(cid='CPC-04', name='Web PWA + Signed Desktop Workstations (Windows MSIX + macOS Notarized App for Pro Creators)',
             platforms='Web + Signed Win MSIX (`WebView2`) + macOS `.dmg` (`Notarized`)',
             setup_onetime_usd=0.0, recurring_reg_yr_usd=298.0, digital_iap_rate=0.0, pad_cdn_save_pct=0.0, extra_gpu_share=0.0,
             ci_qa_device_lab_usd_mo=22000.0, cross_eng_sre_delta_mo=16000.0, qa_test_targets=8,
             coverage='Solves Enterprise AppLocker blocks, Apple Gatekeeper, & local disk CAD caching for AP01/AP02 creators ($199/yr Win + $99/yr Apple = $24.83/mo; $0 IAP)',
             verdict='HIGH ENTERPRISE UTILITY / ZERO STORE TOLL: Unlocks corporate IT buyers cleanly when paired w/ Web consumer links'),
        dict(cid='CPC-05', name='All-Surface Broad Native Footprint (Web + Play + iOS + Desktop + Android TV/Tizen/webOS Smart TVs)',
             platforms='Web + Android + iOS + Win/Mac + Tizen + webOS + Android TV',
             setup_onetime_usd=25.0, recurring_reg_yr_usd=298.0, digital_iap_rate=0.225, pad_cdn_save_pct=ANDROID_PLAY_PAD_GLOBAL_SAVE, extra_gpu_share=0.0,
             ci_qa_device_lab_usd_mo=68000.0, cross_eng_sre_delta_mo=44000.0, qa_test_targets=24,
             coverage='Adds 3 Smart TV OS runtimes & Seller Office cert cycles for passive living-room viewing alongside dual mobile + desktop certs',
             verdict='PREMATURE COMPLEXITY BLOAT: +$112k/mo multi-OS QA/eng burden + IAP drag delays core commercial viability pre-scale'),
        dict(cid='CPC-06', name='Maximal Native + Consoles (Xbox/PS/Nintendo) & OpenXR Headset Ecosystem',
             platforms='All above + Consoles + Native OpenXR (`Quest/VisionOS`)',
             setup_onetime_usd=25.0, recurring_reg_yr_usd=2500.0, digital_iap_rate=0.25, pad_cdn_save_pct=ANDROID_PLAY_PAD_GLOBAL_SAVE, extra_gpu_share=0.0,
             ci_qa_device_lab_usd_mo=125000.0, cross_eng_sre_delta_mo=85000.0, qa_test_targets=34,
             coverage='Adds NDA console certification dev-kits & multi-SDK OpenXR testing for small peripheral headset/console segment (est. ~1-2% early users; preserves 15.75% Android PAD save)',
             verdict='DEFERRED NON-VIABLE EARLY STAGE: $235.2k/mo store+QA+eng tax ($301.6k/mo total burden) explodes fixed runway burn'),
        dict(cid='CPC-07', name='Web First + 10% Cloud Pixel-Streaming Compatibility Rescue (To Support Old/Unsupported GPUs)',
             platforms='Web + On-Demand AWS L4 Pixel Streaming Fallback (`10%` of SWL-1M Hours)',
             setup_onetime_usd=0.0, recurring_reg_yr_usd=0.0, digital_iap_rate=0.0, pad_cdn_save_pct=0.0, extra_gpu_share=0.10,
             ci_qa_device_lab_usd_mo=14000.0, cross_eng_sre_delta_mo=10000.0, qa_test_targets=6,
             coverage='Rescues incompatible 3D driver devices via WebRTC server video — proves cost shift when compatibility turns into cloud GPU',
             verdict='PROVES COMPATIBILITY -> COST LINK: Rescuing 10% GPU incompatibility on cloud adds +$219.4k/mo infra (4.20x local infra / 4.05x total burden)!'),
    ]

    rows = []
    for c in configs:
        arch_spec = {**a02, 'gpu_share': c['extra_gpu_share']}
        res = p10_mod.eval_arch(arch_spec, p10_wl)
        cdn_save_usd = res['cdn_edge_asset_usd'] * c['pad_cdn_save_pct']
        adj_infra_usd = res['direct_infra_total_usd'] - cdn_save_usd
        store_fee_usd_mo = (DIGITAL_ELIGIBLE_VOL_USD * 0.50) * c['digital_iap_rate'] if c['digital_iap_rate'] > 0 else 0.0
        amort_rec_reg_usd_mo = c['recurring_reg_yr_usd'] / 12.0
        total_plat_burden_mo = adj_infra_usd + store_fee_usd_mo + amort_rec_reg_usd_mo + c['ci_qa_device_lab_usd_mo'] + c['cross_eng_sre_delta_mo']
        pct_of_485k_rev = (total_plat_burden_mo / TOTAL_REV_USD) * 100.0
        rows.append({
            'scenario_id': c['cid'],
            'strategy_name': c['name'],
            'platforms_included': c['platforms'],
            'qa_matrix_targets_count': c['qa_test_targets'],
            'store_setup_onetime_usd': c['setup_onetime_usd'],
            'store_recurring_reg_usd_mo': amort_rec_reg_usd_mo,
            'modeled_store_iap_tax_usd_mo': store_fee_usd_mo,
            'adjusted_cloud_infra_usd_mo': adj_infra_usd,
            'ci_qa_device_lab_usd_mo': c['ci_qa_device_lab_usd_mo'],
            'cross_platform_eng_delta_usd_mo': c['cross_eng_sre_delta_mo'],
            'total_platform_burden_usd_mo': total_plat_burden_mo,
            'pct_of_485k_d0_rev': pct_of_485k_rev,
            'net_delta_vs_web_first_usd_mo': total_plat_burden_mo - (base_infra_mo + 8500.0),
            'coverage_scope': c['coverage'],
            'economic_and_release_verdict': c['verdict'],
            'epistemic_status': 'D0 HYPOTHETICAL COST/COMPLEXITY MODEL (External fees documented XP04/XP27/XP28; QA FTE & IAP revenue split synthetic)'
        })
    return rows


def main():
    spc = compute_sector_platform_constraints()
    cpc = compute_platform_cost_scenarios()
    write_csv('sector_platform_constraints', spc)
    write_csv('platform_cost_and_complexity_scenarios', cpc)
    print(f'Generated {len(spc)} sector compatibility mappings (419 ISIC) & {len(cpc)} cross-platform cost scenarios cleanly.')


if __name__ == '__main__':
    main()