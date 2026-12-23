#!/usr/bin/env python3
"""
Phase 14 — Security, Safety & Governance Reproducible Economics & Risk Tolerance Model.

Generates:
  - research/14-security-safety-governance/data/security_ops_economics.csv
  - research/14-security-safety-governance/data/risk_tolerances_and_thresholds.csv

Methodology & No-Double-Count Reconciliation:
  - All Phase 14 figures represent D0 modeled operational cost bounds under scale & adverse shocks.
  - Infrastructure WAF & Observability tooling from Phase 10 (security_waf_usd + observability_usd)
    and baseline Accessibility QA from Phase 12 (CPC-01 $8.5k/mo EAA share) are tracked explicitly
    as baseline offsets rather than silent double-counts.
  - Compares required human Trust & Safety moderation, DSA/India 48h appeals, CERT-In 6h IR,
    KYB/DPDP §9 minor verification, legal/EAA audits, and MoR fraud reserves directly against
    Phase 06 ts_support_monthly_usd and external public 10-K comparator (Roblox FY25 24% rev).
"""
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data'
P06_CSVS = BASE.parent / '06-business-model-financial-research' / 'data' / 'company_scenarios.csv'
P10_CSVS = BASE.parent / '10-nexnodes' / 'data' / 'architecture_cost_comparison.csv'


def load_lookup(path, key_col):
    with path.open(newline='', encoding='utf-8') as f:
        return {r[key_col]: r for r in csv.DictReader(f)}


def compute_safety_ops_scenarios():
    p06 = load_lookup(P06_CSVS, 'scenario_id')
    p10 = load_lookup(P10_CSVS, 'arch_id')

    # Reference anchors read directly from committed Phase 06 & Phase 10 CSVs
    s01_ts = float(p06['S01']['ts_support_monthly_usd'])
    s02_ts = float(p06['S02']['ts_support_monthly_usd'])
    s03_ts = float(p06['S03']['ts_support_monthly_usd'])
    s04_ts = float(p06['S04']['ts_support_monthly_usd'])
    s09_ts = float(p06['S09']['ts_support_monthly_usd'])
    s09_disp = float(p06['S09']['payment_dispute_monthly_usd'])
    s13_ts = float(p06['S13']['ts_support_monthly_usd'])
    arch02_sec_obs = float(p10['ARCH-02']['security_waf_usd']) + float(p10['ARCH-02']['observability_usd'])
    arch10_sec_obs = float(p10['ARCH-10']['security_waf_usd']) + float(p10['ARCH-10']['observability_usd'])
    # Scale WAF/observability proportionally from ARCH-02 (480k MAU = $5,532.02/mo) with $250/mo base WAF/SIEM floor
    def scaled_sec_obs(mau_n):
        return round(max(250.0, arch02_sec_obs * (mau_n / 480000.0)), 2) if mau_n > 50 else 0.0

    # Note: Phase 12 CPC-01 budgets $8,500/mo CI & Device QA Lab; allocate ~25% ($2,125) to EAA accessibility testing once live
    eaa_qa_p12 = 2125.0

    # Continuous 24/7 seat multiplier: 8,760 hrs/yr / 1,920 productive hrs/FTE = 4.5625 FTEs/seat * 160 hrs/mo = 730 hrs/mo/seat
    HRS_PER_24X7_DESK_MO = 730.0

    # Pure unit parameters (no synthetic external revenue forecast claims; D0 operational staffing bounds)
    # Blended moderation labor reflects India hybrid hubs (~$12-$16.50/hr) + US/EU legal/appeal leads (~$38-$48/hr).
    specs = [
        dict(
            sid='SEC-OPS-01',
            name='Pre-Launch Closed Sandbox & Counsel Prep (S01 Anchor · Zero Public Traffic)',
            regime='Pre-Launch / Gated',
            p_anchor='P06 S01 ($0 rev · 50 internal users)',
            mau=50, paying_orgs=0, inst_orgs=0, rev_mo=float(p06['S01']['recognized_rev_monthly_usd']),
            report_rate=0.0, auto_filter=0.0, tickets_hr=15.0, l1_rate_hr=18.0, min_desks=0.0, l1_floor=0.0,
            appeal_share=0.0, ip_disputes=0, appeals_hr=3.0, l2_rate_hr=42.0, l2_floor=0.0,
            hash_nlp_mo=0.0, kyb_new=0, kyb_unit=2.0, age_new=0, age_unit=1.2,
            sec_eng_fte=0.15, eng_fte_mo=4500.0, pentest_bounty_mo=500.0, ir_burst=0.0,
            legal_retainer=1500.0, eaa_audit_mo=350.0, escrow_gtv=0.0, scam_loss_rate=0.0,
            p06_ts_base=s01_ts, p10_sec_obs_base=0.0, p12_eaa_base=0.0,
            diag='Internal synthetic sandbox ONLY: zero open public chat/minors keeps T&S mod $0 while reserving $3.0k/mo legal/pentest readiness pre-launch'
        ),
        dict(
            sid='SEC-OPS-02',
            name='Early Closed Pilot (B2B SaaS + University LTI SSO Only · No Open Minor Plazas)',
            regime='Closed Pilot (PS01/PS07)',
            p_anchor='P06 S02 (25 orgs · 2 inst · 4k MAU)',
            mau=4000, paying_orgs=25, inst_orgs=2, rev_mo=float(p06['S02']['recognized_rev_monthly_usd']),
            report_rate=0.0015, auto_filter=0.50, tickets_hr=14.0, l1_rate_hr=15.0, min_desks=0.0, l1_floor=450.0,
            appeal_share=0.10, ip_disputes=2, appeals_hr=2.5, l2_rate_hr=40.0, l2_floor=300.0,
            hash_nlp_mo=150.0, kyb_new=10, kyb_unit=2.0, age_new=0, age_unit=0.0,
            sec_eng_fte=0.35, eng_fte_mo=5500.0, pentest_bounty_mo=800.0, ir_burst=0.0,
            legal_retainer=2000.0, eaa_audit_mo=600.0, escrow_gtv=0.0, scam_loss_rate=0.0,
            p06_ts_base=s02_ts, p10_sec_obs_base=scaled_sec_obs(4000), p12_eaa_base=800.0,
            diag='LTI SSO gates minors; sync hash block runs <1s, human triage operates business-hours only ($450/mo); S02 $358 understates AppSec+legal ($6.25k) by ~$5.09k/mo'
        ),
        dict(
            sid='SEC-OPS-03',
            name='Early Commercial Launch (PS01 Retail + Briefs + First EU/India KYB & Appeals)',
            regime='Early Base (Approach C)',
            p_anchor='P06 S03 (120 orgs · 8 inst · 25k MAU)',
            mau=25000, paying_orgs=120, inst_orgs=8, rev_mo=float(p06['S03']['recognized_rev_monthly_usd']),
            report_rate=0.003, auto_filter=0.72, tickets_hr=16.0, l1_rate_hr=15.0, min_desks=0.25, l1_floor=1600.0,
            appeal_share=0.08, ip_disputes=8, appeals_hr=2.5, l2_rate_hr=42.0, l2_floor=800.0,
            hash_nlp_mo=600.0, kyb_new=45, kyb_unit=2.2, age_new=120, age_unit=1.25,
            sec_eng_fte=1.0, eng_fte_mo=6500.0, pentest_bounty_mo=1500.0, ir_burst=0.0,
            legal_retainer=3500.0, eaa_audit_mo=1200.0, escrow_gtv=18000.0, scam_loss_rate=0.003,
            p06_ts_base=s03_ts, p10_sec_obs_base=scaled_sec_obs(25000), p12_eaa_base=eaa_qa_p12,
            diag='First public India/EU launch triggers IN 48h Grievance Officer, DSA notices & AppSec FTE ($17.14k/mo vs $2.28k S03 T&S; +$12.74k gap incl. EAA)'
        ),
        dict(
            sid='SEC-OPS-04',
            name='Growing Base (1.5k Orgs · 45 Inst · 250k Free · S04 Parity Client-Rendered)',
            regime='Growth Base (PS01/PS07)',
            p_anchor='P06 S04 ($461.8k rev) + P12 CPC-01',
            mau=250000, paying_orgs=1500, inst_orgs=45, rev_mo=float(p06['S04']['recognized_rev_monthly_usd']),
            report_rate=0.004, auto_filter=0.80, tickets_hr=18.0, l1_rate_hr=16.0, min_desks=1.0, l1_floor=2500.0,
            appeal_share=0.05, ip_disputes=35, appeals_hr=2.5, l2_rate_hr=42.0, l2_floor=1800.0,
            hash_nlp_mo=2400.0, kyb_new=250, kyb_unit=2.0, age_new=1800, age_unit=1.10,
            sec_eng_fte=2.5, eng_fte_mo=7500.0, pentest_bounty_mo=3500.0, ir_burst=0.0,
            legal_retainer=6500.0, eaa_audit_mo=2000.0, escrow_gtv=0.0, scam_loss_rate=0.0,
            p06_ts_base=s04_ts, p10_sec_obs_base=scaled_sec_obs(250000), p12_eaa_base=eaa_qa_p12,
            diag='1 full 24/7 L1 seat ($11.68k) + L2/SOC/DPO ($49.11k total) exceeds S04 $30.5k T&S+$2.1k EAA by +$16.52k/mo, wiping S04 +$11.83k/mo FCF down to -$4.69k without higher ARPU/org density!'
        ),
        dict(
            sid='SEC-OPS-05',
            name='Large Scale Persistent World (2M MAU · 8k Orgs · 180 Inst · S13 + SWL-1M)',
            regime='Large Persistent Base',
            p_anchor='P06 S13 ($3.429M rev) + P10 ARCH-02',
            mau=2000000, paying_orgs=8000, inst_orgs=180, rev_mo=float(p06['S13']['recognized_rev_monthly_usd']),
            report_rate=0.0045, auto_filter=0.84, tickets_hr=20.0, l1_rate_hr=16.5, min_desks=3.0, l1_floor=8000.0,
            appeal_share=0.05, ip_disputes=220, appeals_hr=2.5, l2_rate_hr=44.0, l2_floor=6000.0,
            hash_nlp_mo=18000.0, kyb_new=1100, kyb_unit=1.8, age_new=22000, age_unit=0.95,
            sec_eng_fte=8.0, eng_fte_mo=9500.0, pentest_bounty_mo=14000.0, ir_burst=0.0,
            legal_retainer=28000.0, eaa_audit_mo=6000.0, escrow_gtv=850000.0, scam_loss_rate=0.005,
            p06_ts_base=s13_ts, p10_sec_obs_base=arch02_sec_obs, p12_eaa_base=eaa_qa_p12,
            diag='3 continuous 24/7 multilingual L1 desks (13.7 FTE = $36.14k) + L2/SOC/DPO ($217.06k total) fits inside S13 $228.7k T&S+$2.1k EAA (-$13.80k cushion; $222.59k w/ ARCH-02 WAF)'
        ),
        dict(
            sid='SEC-OPS-06',
            name='Hyper-Scale Global Federation (10M Reg / 4.32M MAU · Multi-Lingual 24/7)',
            regime='Global Scale (SWL-10M)',
            p_anchor='P10 ARCH-10 ($3.65M D0 rev)',
            mau=4320000, paying_orgs=50000, inst_orgs=600, rev_mo=float(p10['ARCH-10']['modeled_d0_rev_usd']),
            report_rate=0.005, auto_filter=0.86, tickets_hr=20.0, l1_rate_hr=18.0, min_desks=6.0, l1_floor=15000.0,
            appeal_share=0.05, ip_disputes=550, appeals_hr=2.5, l2_rate_hr=46.0, l2_floor=12000.0,
            hash_nlp_mo=42000.0, kyb_new=4500, kyb_unit=1.6, age_new=55000, age_unit=0.85,
            sec_eng_fte=16.0, eng_fte_mo=10500.0, pentest_bounty_mo=25000.0, ir_burst=0.0,
            legal_retainer=55000.0, eaa_audit_mo=10000.0, escrow_gtv=2400000.0, scam_loss_rate=0.005,
            p06_ts_base=s13_ts, p10_sec_obs_base=arch10_sec_obs, p12_eaa_base=eaa_qa_p12,
            diag='6 continuous 24/7 multilingual L1 desks (27.4 FTE = $78.84k) + L2/SOC/legal hits $474.78k/mo (13.01% of $3.65M rev; $513.35k w/ WAF/Obs vs Roblox 10-K 24% Infra+T&S)'
        ),
        dict(
            sid='SEC-OPS-07',
            name='Adverse Shock 1: Coordinated Harassment / Raid & Spatial Voice Abuse Surge (5x Reports)',
            regime='Adverse Raid Shock',
            p_anchor='P06 S13 + 5x Flag Surge Stress',
            mau=2000000, paying_orgs=8000, inst_orgs=180, rev_mo=float(p06['S13']['recognized_rev_monthly_usd']),
            report_rate=0.020, auto_filter=0.65, tickets_hr=15.0, l1_rate_hr=21.0, min_desks=8.0, l1_floor=12000.0,
            appeal_share=0.08, ip_disputes=480, appeals_hr=2.2, l2_rate_hr=48.0, l2_floor=10000.0,
            hash_nlp_mo=38000.0, kyb_new=1100, kyb_unit=1.8, age_new=22000, age_unit=0.95,
            sec_eng_fte=9.0, eng_fte_mo=9500.0, pentest_bounty_mo=14000.0, ir_burst=25000.0,
            legal_retainer=35000.0, eaa_audit_mo=6000.0, escrow_gtv=850000.0, scam_loss_rate=0.008,
            p06_ts_base=s13_ts, p10_sec_obs_base=arch02_sec_obs, p12_eaa_base=eaa_qa_p12,
            diag='Coordinated raid demands 8 surge L1 desks ($122.64k) + DSA Art 20 appeals ($80.29k) pushing total to $436.11k/mo (+$205.26k over S13 T&S+EAA baseline!)'
        ),
        dict(
            sid='SEC-OPS-08',
            name='Adverse Shock 2: Viral Unmonetized Free-User & Minor Verification Flood (1M MAU · $45k Rev)',
            regime='Adverse Unmonetized Surge',
            p_anchor='P10 ARCH-09 ($45k rev stress)',
            mau=1000000, paying_orgs=250, inst_orgs=10, rev_mo=float(p10['ARCH-09']['modeled_d0_rev_usd']),
            report_rate=0.006, auto_filter=0.80, tickets_hr=18.0, l1_rate_hr=16.5, min_desks=2.0, l1_floor=4000.0,
            appeal_share=0.06, ip_disputes=140, appeals_hr=2.5, l2_rate_hr=42.0, l2_floor=3000.0,
            hash_nlp_mo=11000.0, kyb_new=80, kyb_unit=1.8, age_new=45000, age_unit=1.10,
            sec_eng_fte=3.5, eng_fte_mo=8500.0, pentest_bounty_mo=5000.0, ir_burst=0.0,
            legal_retainer=14000.0, eaa_audit_mo=3000.0, escrow_gtv=40000.0, scam_loss_rate=0.005,
            p06_ts_base=s04_ts, p10_sec_obs_base=arch02_sec_obs, p12_eaa_base=eaa_qa_p12,
            diag='Consumer age tokens (45k*$1.10=$49.5k) + 2 24/7 desks ($24.09k) + SOC push safety ops to $145.08k/mo (322.4% of $45k rev!) — unverified free minor social stays unviable'
        ),
        dict(
            sid='SEC-OPS-09',
            name='Adverse Shock 3: Credential ATO / Ransomware Breach + CERT-In 6h & GDPR 72h Crisis Response',
            regime='Adverse Cyber Incident',
            p_anchor='P06 S04 + Acute Breach Response Month',
            mau=250000, paying_orgs=1500, inst_orgs=45, rev_mo=float(p06['S04']['recognized_rev_monthly_usd']),
            report_rate=0.005, auto_filter=0.78, tickets_hr=16.0, l1_rate_hr=18.0, min_desks=1.0, l1_floor=3000.0,
            appeal_share=0.06, ip_disputes=60, appeals_hr=2.5, l2_rate_hr=44.0, l2_floor=2500.0,
            hash_nlp_mo=2400.0, kyb_new=250, kyb_unit=2.0, age_new=1800, age_unit=1.10,
            sec_eng_fte=2.5, eng_fte_mo=7500.0, pentest_bounty_mo=15000.0, ir_burst=95000.0,
            legal_retainer=45000.0, eaa_audit_mo=2000.0, escrow_gtv=0.0, scam_loss_rate=0.0,
            p06_ts_base=s04_ts, p10_sec_obs_base=scaled_sec_obs(250000), p12_eaa_base=eaa_qa_p12,
            diag='Acute IR + CERT-In 6h / GDPR 72h legal counsel + 1 24/7 desk spikes monthly safety cost to $196.27k (IBM 2025 avg global breach=$4.44M!)'
        ),
        dict(
            sid='SEC-OPS-10',
            name='Adverse Shock 4: Platform-MoR KYB/Dispute Ops Surge Without Clawback Double-Count (S09 Parity)',
            regime='Adverse MoR Fraud (PS04)',
            p_anchor='P06 S09 + P13 RWI-02/REC-05',
            mau=250000, paying_orgs=1500, inst_orgs=45, rev_mo=float(p06['S09']['recognized_rev_monthly_usd']),
            report_rate=0.008, auto_filter=0.75, tickets_hr=14.0, l1_rate_hr=18.0, min_desks=1.0, l1_floor=3500.0,
            appeal_share=0.10, ip_disputes=180, appeals_hr=2.0, l2_rate_hr=45.0, l2_floor=4500.0,
            hash_nlp_mo=3200.0, kyb_new=1200, kyb_unit=2.50, age_new=1800, age_unit=1.10,
            sec_eng_fte=3.0, eng_fte_mo=8000.0, pentest_bounty_mo=4000.0, ir_burst=0.0,
            legal_retainer=18000.0, eaa_audit_mo=2000.0, escrow_gtv=1004756.25, scam_loss_rate=0.012,
            p06_ts_base=s09_ts, p10_sec_obs_base=scaled_sec_obs(250000), p12_eaa_base=eaa_qa_p12,
            diag='Pooling $1.005M buyer escrow (PS04) adds KYB vetting + 1.2% incremental dispute ops reserve ($89.93k P14 safety Ops ALONGSIDE P06 S09 $170.71k payment/clawback loss — zero double-count)'
        ),
    ]

    rows = []
    for s in specs:
        tot_flags = s['mau'] * s['report_rate']
        human_flags = tot_flags * (1.0 - s['auto_filter'])
        l1_ticket_raw = (human_flags / s['tickets_hr']) * s['l1_rate_hr'] if s['tickets_hr'] else 0.0
        l1_desk_min = s['min_desks'] * HRS_PER_24X7_DESK_MO * s['l1_rate_hr']
        l1_cost = round(max(s['l1_floor'], l1_ticket_raw, l1_desk_min), 2)

        appeals_vol = tot_flags * s['appeal_share'] + s['ip_disputes']
        l2_raw = (appeals_vol / s['appeals_hr']) * s['l2_rate_hr'] if s['appeals_hr'] else 0.0
        l2_cost = round(max(s['l2_floor'], l2_raw), 2)

        kyb_age_tool_cost = round(
            s['hash_nlp_mo'] + s['kyb_new'] * s['kyb_unit'] + s['age_new'] * s['age_unit'], 2
        )
        soc_ir_cost = round(
            s['sec_eng_fte'] * s['eng_fte_mo'] + s['pentest_bounty_mo'] + s['ir_burst'], 2
        )
        legal_eaa_cost = round(s['legal_retainer'] + s['eaa_audit_mo'], 2)
        fraud_res_cost = round(s['escrow_gtv'] * s['scam_loss_rate'], 2)

        p14_total = round(
            l1_cost + l2_cost + kyb_age_tool_cost + soc_ir_cost + legal_eaa_cost + fraud_res_cost, 2
        )
        pct_rev = round((p14_total / s['rev_mo']) * 100.0, 2) if s['rev_mo'] > 0 else 0.0
        p14_delta_over_p06_p12 = round(p14_total - s['p06_ts_base'] - s['p12_eaa_base'], 2)
        all_in_with_p10_waf = round(p14_total + s['p10_sec_obs_base'], 2)

        rows.append({
            'scenario_id': s['sid'],
            'scenario_name': s['name'],
            'regime_or_shock': s['regime'],
            'upstream_anchor': s['p_anchor'],
            'mau_count': s['mau'],
            'paying_orgs': s['paying_orgs'],
            'institutional_contracts': s['inst_orgs'],
            'modeled_monthly_rev_usd': round(s['rev_mo'], 2),
            'monthly_reports_total': int(round(tot_flags)),
            'human_l1_reviews': int(round(human_flags)),
            'appeals_and_ip_cases': int(round(appeals_vol)),
            'l1_moderation_cost_usd': l1_cost,
            'l2_appeals_grievance_usd': l2_cost,
            'safety_ai_kyb_age_api_usd': kyb_age_tool_cost,
            'soc_appsec_ir_bounty_usd': soc_ir_cost,
            'privacy_counsel_eaa_audit_usd': legal_eaa_cost,
            'fraud_clawback_reserve_usd': fraud_res_cost,
            'p14_safety_gov_ops_total_usd': p14_total,
            'p14_pct_modeled_rev': pct_rev,
            'p06_ts_support_already_modeled_usd': round(s['p06_ts_base'], 2),
            'p10_waf_observability_in_infra_usd': round(s['p10_sec_obs_base'], 2),
            'p12_eaa_qa_share_in_qa_usd': round(s['p12_eaa_base'], 2),
            'net_delta_vs_p06_p12_baseline_usd': p14_delta_over_p06_p12,
            'all_in_security_safety_stack_usd': all_in_with_p10_waf,
            'diagnosis_and_cost_driver': s['diag'],
            'epistemic_status': 'D0 HYPOTHETICAL SAFETY/SECURITY OPS MODEL (Roblox 10-K 24% & IBM $4.44M external comparators; NexUP ticket rates & wages modeled)',
        })
    return rows


def compute_risk_tolerances():
    items = [
        dict(tid='RTOL-01', domain='CSAM / Child Exploitation Detection & NCMEC Filing',
             thresh='0 confirmed active CSAM tolerances; <1s sync automated ingestion hash block; human escalation <=24h in pilot (<15m once 24/7 SEC-OPS-04+ desks live) & 18 U.S.C. §2258A filing <=24h',
             owner='Trust & Safety Lead + Legal Counsel', lik=2, imp=5,
             ctrl='PhotoDNA/hash filter on ingestion + automated quarantine + isolated read-only T&S queue + hard <18 plaza barrier',
             resid='Encrypted E2EE DM evasion or synthetic adversarial distortion can bypass hash matching -> requires behavior + human escalation',
             val='Phase 15 synthetic EICAR/safe-hash upload isolation test (`STEST-06`) & UK Ofcom/Legal compliance review pre-pilot',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-02', domain='Minor (<18) Tracking, Behavioral Ads & Spend Gate (DPDP §9 / COPPA)',
             thresh='0 bytes third-party behavioral/ad telemetry; 0 unauthorized real-money minor purchases; fail-closed parental/LTI token check',
             owner='Data Protection Officer (DPO) + Auth Lead', lik=4, imp=5,
             ctrl='Account-level <18 cohort bit (`FLD08`), disabled analytics/ad SDK init on web/mobile, institutional LTI or verified VPC gate',
             resid='Age misrepresentation by self-declared >18 teenagers requires age-assurance calibration without leaking adult govt IDs',
             val='Phase 15 zero-beacon network inspector test (`STEST-08`) + Indian/US/UK minor-law counsel audit (`LGATE-01`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-03', domain='Active & Offline Staff Access Revocation Propagation (`SLO-04` / `O119`)',
             thresh='<5,000 ms end-to-end active session + voice SFU cutoff; 0 accepted offline queued edits from revoked org accounts (`HTTP 403`)',
             owner='Identity & Infrastructure Security Lead', lik=4, imp=5,
             ctrl='Short-lived persona JWT (`<=5m` TTL) + Redis/Valkey `revocation_epoch` broadcast + server CAS check on offline sync',
             resid='Local cache on already-loaded offline device leaves last viewed read frame visible briefly until network check/wipe fires',
             val='Phase 15 automated cross-region kill & offline tablet `STEST-04` (`EXP_B10` / `EXP_X05`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-04', domain='Creator Wasm/Script Sandbox & `WKWebView` Bridge Containment',
             thresh='0 cross-origin token/cookie reads; 0 SSRF secret hits; malicious loop halt <=50ms w/ 0 sibling room crashes',
             owner='NexEngine Runtime Security Lead', lik=4, imp=5,
             ctrl='No-ambient-authority Wasm/Luau capability sandbox (`CPU fuel/heap cap`) + strict CSP + opaque `postMessage` allowlist',
             resid='Zero-day browser WebGPU driver or JIT sandbox escape stays outside app control -> requires disabling risky unverified native features on high-trust rooms',
             val='Phase 15 host-isolated red-team fuzzing (`STEST-01` / `EXP_E09` / `EXP_B17`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-05', domain='Backup Restoration & Stale Revocation Regression (`O87` / `J35`)',
             thresh='0 reinstated banned users or ex-staff post-DR backup restore; automated pre-traffic WAL revocation replay 100% gate',
             owner='Site Reliability & Security Operations Lead', lik=3, imp=5,
             ctrl='Segregated immutable `revocation_wal` object archive replayed atomically BEFORE load balancer opens restored DB traffic',
             resid='Out-of-band external PSP/LTI token drift if external university rotated IdP keys during regional outage',
             val='Phase 15 Chaos DB-restore-to-prior-snapshot drill (`STEST-02` / `EXP_B18`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-06', domain='Cross-Jurisdictional Statutory Incident Reporting (`CERT-In 6h / GDPR 72h`)',
             thresh='Internal severity triage <=1h; CERT-In mandatory submission <=6h; GDPR Art 33 / DPDP Board <=72h',
             owner='Incident Commander (CISO / Founder Designate) + Legal', lik=3, imp=5,
             ctrl='Pre-scripted statutory filing playbooks + 180-day immutable NTP-synced logs + 24/7 on-call alert paging',
             resid='Multi-country false-alarm uncertainty at Hour 4 risks incomplete technical root-cause requiring staged follow-up filings',
             val='Phase 15 quarterly synthetic tabletop cyber incident drill (`STEST-09`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-07', domain='User Abuse Triage, Grievance (`48h` IN) & Appeal (`<=72h` Target) SLAs',
             thresh='Emergency Mute/Block/Exit <1s local; IN CPA E-Commerce Grievance Ack <=48h / Redress <=30d; DSA Art 20 human appeal <=72h target',
             owner='Trust & Safety Operations Manager + Grievance Officer', lik=4, imp=4,
             ctrl='Non-voice 1-tap `FB12` exit & global server-side `SVC05` mute, automated Statement of Reasons templates, distinct L2 appeal queue',
             resid='Coordinated raid/language spikes (`SEC-OPS-07`) can breach human <=72h appeal target without surge vendor elasticity',
             val='Phase 15 synthetic raid & appeal queue load simulation (`STEST-06/10`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-08', domain='Double-Billing, Webhook Spoofing & Fraudulent Job Deposit Block',
             thresh='0 accepted pay-to-work applicant deposits (`AP15`); 0 unverified HMAC webhooks settled; 0 duplicate charges per UUID key',
             owner='FinOps & Payments Security Lead', lik=4, imp=5,
             ctrl='PostgreSQL `UNIQUE(idempotency_key)`, raw-body HMAC verification, `GET /intents` pull verification, & NLP deposit-scam blocker',
             resid='Off-platform social engineering (luring users onto WhatsApp/Telegram) limits technical in-room prevention -> requires persistent friction warnings',
             val='Phase 15 Stripe/Razorpay local mock replay + scam-listing fuzzing (`STEST-03/06` / `EXP_I01-I02`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-09', domain='Multi-Tenant SQL/Object Storage Isolation (`AP05/14` Malls & Schools)',
             thresh='0 cross-tenant PII/CRM/student grade leaks across `AC01-11` roles; 100% failed cross-tenant fuzz attempts (`HTTP 403/404`)',
             owner='Backend Data Architecture Lead', lik=3, imp=5,
             ctrl='Postgres Row-Level Security (`tenant_id` claim) + signed per-prefix CDN URLs + segregated search indices',
             resid='Shared Redis/CDN misconfigured cache headers (`Vary/Cache-Control`) could leak adjacent preview metadata if mis-scoped',
             val='Phase 15 automated cross-tenant authorization fuzzer (`STEST-05` / `EXP_B11`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-10', domain='Account Takeover (ATO) & Privileged Admin Blast Radius (`AAL2/AAL3`)',
             thresh='100% staff/admin/creator payout mutations require phishing-resistant WebAuthn passkeys/FIDO2 (`AAL3`); 2-person approval on break-glass (`AC11`)',
             owner='Identity Security Lead', lik=5, imp=5,
             ctrl='Mandatory WebAuthn passkeys for all admin/creator payout/operator actions (NIST 800-63-4), session binding, zero SMS-only admin recovery',
             resid='Social engineering against L1 support reps to bypass recovery flows (`Discord 5CA support vendor precedent`) requires zero-PII vendor isolation',
             val='Phase 15 phishing-replay & fake recovery ticket social-engineering audit (`STEST-04`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-11', domain='Crypto-Shredded Account Erasure vs `7–10 yr` Financial Tax Lock (`O16/O86`)',
             thresh='Auth profile/avatar PII & encryption keys erased <=30d post-request while statutory invoice ledgers stay legally reconciled',
             owner='Privacy Engineering Lead + Tax Compliance Officer', lik=4, imp=4,
             ctrl='Envelope encryption per user PII vault (`SVC01`); erasure destroys user KMS sub-key while leaving immutable pseudonymized financial journal lines',
             resid='Invoice copies already transmitted to external merchant B2B ERP systems (`PS01`) remain subject to merchant controller retention',
             val='Phase 15 deletion & ledger integrity verification (`STEST-07`) + GDPR/DPDP counsel sign-off (`LGATE-02`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-12', domain='Unconsented Audio/Biometric/XR Surveillance & Shared-Phone Leaks',
             thresh='0 continuous voice/camera stream disk persistence; <500ms `FB12` local session purge; 0 unconsented XR iris/voiceprint capture',
             owner='Client Platform & Privacy Engineering Lead', lik=3, imp=5,
             ctrl='Ephemeral RAM SFU media + explicit OS hardware mic indicator + short rolling abuse-only ring buffer strictly gated by active report consent + BIPA opt-in exclusion',
             resid='Victim must tap report fast enough before rolling ring buffer drops unless abuse persists; screenshots still capture client screen externally',
             val='Phase 15 browser storage/IndexedDB inspection & mic hardware trace (`STEST-08` / `EXP_X07`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-13', domain='Accessibility Exclusion & Stale Venue Access Liability (`EAA 2025 / RI23`)',
             thresh='100% core safety, report, exit, & checkout flows WCAG 2.2 AA / EN 301 549 keyboard/screen-reader usable; stale venue >90d flagged',
             owner='Accessibility Lead + Product Compliance', lik=4, imp=4,
             ctrl='Semantic HTML DOM overlays mirroring WebGL actions, mandatory reduced-motion honors (`STA-10`), & `access_survey_timestamp` auto-banners',
             resid='Custom third-party creator 3D layouts may introduce unlabeled spatial objects unless automated publish-time nav-mesh lint enforces metadata',
             val='Phase 15 NVDA/VoiceOver/TalkBack & 5-button TV D-pad exit/report audit (`STEST-10` / `EXP_X10`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
        dict(tid='RTOL-14', domain='Creator Asset Withdrawal & Lease Shutdown Continuity (`O11/O117`)',
             thresh='0 silent Layer 4 tenant data wipes on expiry/withdrawal; >=30d export window (`>=60d` platform sunset); instant DMCA quarantine separate from valid exports',
             owner='Creator Ecosystem & Legal Operations Lead', lik=3, imp=4,
             ctrl='Versioned immutable `SHA-256` manifest locks (`SVC12`), five-layer ownership split (`L1–L4`), & pre-validated non-infringing substitute swap flow',
             resid='Lawful third-party IP/DMCA court takedown forces blocking disputed template geometry globally regardless of tenant inconvenience',
             val='Phase 15 lease-expiry & DMCA vs voluntary-sunset export simulation (`STEST-11`)',
             stat='PROVISIONAL TARGET — UNVALIDATED'),
    ]
    rows = []
    for it in items:
        score = it['lik'] * it['imp']
        rows.append({
            'tolerance_id': it['tid'],
            'risk_domain': it['domain'],
            'provisional_threshold_or_sla': it['thresh'],
            'accountable_owner': it['owner'],
            'likelihood_1_5': it['lik'],
            'impact_1_5': it['imp'],
            'inherent_risk_score': score,
            'primary_control_mechanism': it['ctrl'],
            'residual_risk_and_failure_mode': it['resid'],
            'validation_path_and_phase': it['val'],
            'epistemic_status': it['stat'],
        })
    return rows


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def main():
    ops_rows = compute_safety_ops_scenarios()
    tol_rows = compute_risk_tolerances()
    write_csv(DATA / 'security_ops_economics.csv', ops_rows)
    write_csv(DATA / 'risk_tolerances_and_thresholds.csv', tol_rows)
    print(f'Generated {len(ops_rows)} Phase 14 security/safety ops scenarios & {len(tol_rows)} provisional risk tolerances cleanly.')


if __name__ == '__main__':
    main()
