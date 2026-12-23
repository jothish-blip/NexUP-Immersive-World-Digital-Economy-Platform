#!/usr/bin/env python3
"""
Phase 16 Engineering Team, Capability Effort, Staged Cash-Flow, Burn & Funding Model.

Dynamically reconciles:
  - Phase 06 financial scenarios (S01-S04, S11, S13)
  - Phase 12 multi-platform QA/store burden (CPC-01 vs CPC-03 vs CPC-07)
  - Phase 14 costed Trust & Safety / AppSec operations (SEC-OPS-01..05)
  - Phase 15 benchmarked stack choices & P16-AUD-01..03 corrections
  - Sourced compensation & statutory multipliers (US BLS May 2025/Sep 2026 ECEC; India Bengaluru + EPF/Gratuity)

Strictly separates:
  1. One-time capital / procurement / audit setup costs
  2. Recurring fixed monthly payroll, overhead, insurance & compliance burn
  3. Capacity/growth-scaled variable & T&S spend (SEC-OPS, voice, CDN, CAC)

Generates 8 normalized CSVs in `research/16-engineering-team-funding/data/`:
  1. audit_and_phase15_reconciliation.csv
  2. work_breakdown_and_effort.csv
  3. roles_and_hiring_sequence.csv
  4. resource_scenarios_and_runway.csv
  5. staged_cashflow_and_downside.csv
  6. funding_sources_and_dilution.csv
  7. risks_contingency_and_p17_handoffs.csv
  8. sources.csv
"""

from __future__ import annotations

import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
RESEARCH = BASE.parent

# Verified External Payroll, Currency & Procurement Constants (Dec 2026 Research)
INR_PER_USD = 85.0                 # Consistent with Phase 06 S11 & Phase 13/14 parity
US_BLS_SWE_MEDIAN_USD_YR = 135980.0  # US BLS OEWS May 2025 Software Developers median annual wage
US_BLS_ECEC_BENEFIT_MULT = round(1.0 / 0.70, 4)  # BLS ECEC Sep 2026 Private industry wages 70.0% / benefits 30.0% -> 1.4286x
IN_STATUTORY_BURDEN_MULT = 1.168   # India employer 12% EPF on ~50% basic (6%) + 4.81% gratuity (~2.4%) + 8.4% health/leave/payroll admin

# Benchmarked Procurement & Insurance Midpoints (One-Time vs Annual)
INCORP_IN_DELAWARE_USD = 2000.0    # India Pvt Ltd DPIIT / Stripe Atlas US C-Corp $500 + legal filings
FOUR_DEVICE_LAB_USD = 1500.0       # Budget Android 4GB + base iPhone + mid Windows iGPU + Android TV stick
PENTEST_MVP_USD = 6500.0           # Manual multi-tenant SaaS + API + webhook pentest (sourced $3.5k-$15k)
WCAG_EAA_AUDIT_USD = 5500.0        # Manual NVDA/VoiceOver assistive screen-reader SaaS audit ($3k-$8k tier)
LEGAL_COUNSEL_TRI_JUR_USD = 14000.0  # Initial India (§194-O/RBI/DPDP) + US (COPPA) + EU (DSA/EAA) written memos
PRE_SEED_INSURANCE_MO_USD = 200.0  # ~$2,400/yr startup Cyber/Tech E&O/CGL pre-seed bundle
SEED_INSURANCE_MO_USD = 375.0      # ~$4,500/yr Cyber+E&O+GL + $1M D&O post-seed board coverage
WORKSTATIONS_CAPEX_5FTE_USD = 6300.0  # 4.5 active technical hires x $1,400 workstation laptop+monitor CapEx (P17-AUD-02)
RECRUITING_ONBOARDING_USD = 1800.0    # Background checks, contractor placement & onboarding admin fee (P17-AUD-02)
CA_STATUTORY_RETAINER_MO_USD = 400.0  # India Pvt Ltd GST/TDS/ROC bookkeeping + payroll compliance retainer (P17-AUD-02)


def load_upstream_anchors() -> dict:
    p06_path = RESEARCH / "06-business-model-financial-research" / "data" / "company_scenarios.csv"
    p14_path = RESEARCH / "14-security-safety-governance" / "data" / "security_ops_economics.csv"
    p12_path = RESEARCH / "12-cross-platform-technology" / "data" / "platform_cost_and_complexity_scenarios.csv"
    p06 = {r["scenario_id"]: r for r in csv.DictReader(p06_path.open(encoding="utf-8"))}
    p14 = {r["scenario_id"]: r for r in csv.DictReader(p14_path.open(encoding="utf-8"))}
    p12 = {r["scenario_id"]: r for r in csv.DictReader(p12_path.open(encoding="utf-8"))}
    return {"p06": p06, "p14": p14, "p12": p12}


def write_csv(name: str, rows: list[dict]) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    path = DATA / f"{name}.csv"
    with path.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})


# ==============================================================================
# 1. PHASE 15 AUDIT & CROSS-PHASE BUDGET RECONCILIATION
# ==============================================================================
def compute_audit_reconciliation(up: dict) -> list[dict]:
    s01_opex = float(up["p06"]["S01"]["corp_opex_monthly_usd"])
    s02_opex = float(up["p06"]["S02"]["corp_opex_monthly_usd"])
    s03_opex = float(up["p06"]["S03"]["corp_opex_monthly_usd"])
    s04_fcf = float(up["p06"]["S04"]["free_cash_flow_monthly_usd"])
    sec03_tot = float(up["p14"]["SEC-OPS-03"]["p14_safety_gov_ops_total_usd"])
    sec04_delta = float(up["p14"]["SEC-OPS-04"]["net_delta_vs_p06_p12_baseline_usd"])
    cpc01_qa = float(up["p12"]["CPC-01"]["ci_qa_device_lab_usd_mo"])
    cpc03_tot = float(up["p12"]["CPC-03"]["total_platform_burden_usd_mo"])

    return [
        dict(
            audit_id="P16-AUD-01",
            target_scope="Phase 15 ADR Pre-16 Payroll & Procurement Placeholders",
            phase15_claim="ADR-01/03/06 handoffs quoted provisional estimates (~$14k-$24k/mo devs, ~$250k-$450k/yr saved, $25k-$60k pentest/legal)",
            verified_reconciliation=f"Repaired & superseded cleanly via sourced benchmarks: US BLS May 2025 SWE median ${US_BLS_SWE_MEDIAN_USD_YR:,.0f}/yr x {US_BLS_ECEC_BENEFIT_MULT} ECEC = $194,257/yr loaded vs Bengaluru product startup ₹18-35 LPA (x{IN_STATUTORY_BURDEN_MULT} EPF/Gratuity = $2.1k-$4.0k/mo loaded)",
            impact_on_phase16="Eliminates un-sourced Phase 15 dollar placeholders and grounds both India-lean ($17.4k/mo MVP) and US-funded ($115k/mo) burn trajectories",
        ),
        dict(
            audit_id="P16-AUD-02",
            target_scope="Phase 06 Early OpEx (S01-S04) vs Phase 14 Continuous SEC-OPS Squeeze",
            phase15_claim="Phase 15 Report 04 compared $92k/mo SWL-1M SRE vs $3.8k compute/RAM without checking whether S01 ($25k), S02 ($45k) & S03 ($72k) afford engineers + SEC-OPS",
            verified_reconciliation=f"Reconciled exact shortfall: P06 S02 (${s02_opex:,.0f}/mo) & S03 (${s03_opex:,.0f}/mo) vs P14 SEC-OPS-03 (${sec03_tot:,.2f}/mo) leaves minimal cash for non-India devs; SEC-OPS-04 delta (+${sec04_delta:,.2f}/mo) flips S04 FCF (+${s04_fcf:,.2f}/mo) negative (-${sec04_delta - s04_fcf:,.2f}/mo)",
            impact_on_phase16="Mandates staged India-anchored core hiring early + keeping Day-1 MVP gated to closed B2B/LTI cohorts (delaying SEC-OPS-04 24/7 consumer desks)",
        ),
        dict(
            audit_id="P16-AUD-03",
            target_scope="Phase 15 Pure CPU Worker Packing (`P15-EXP-LANG-PACK`) vs SRE Staffing",
            phase15_claim="Phase 15 measured 1,000 rooms (<1.8 ms p95 in C++/Node) in local CPU loops and marked Go/Rust BLOCKED",
            verified_reconciliation="Explicitly qualified inside Phase 15 Report 02 & reconciled here: pure CPU loop excludes epoll socket serialization, collision physics & DB locks; Go/Rust stays open until CI IO test",
            impact_on_phase16="Phase 16 does NOT hire specialized Rust/C++ optimization engineers Day-1; budgets 1 Go/Systems generalist alongside TypeScript Web/API devs",
        ),
        dict(
            audit_id="P16-AUD-04",
            target_scope="Phase 12 Surface Expansion Penalty (`CPC-01` vs `CPC-03`) Reconciliation",
            phase15_claim="ADR-01 selected Open Web PWA (`CPC-01`) over Dual Native Mobile (`CPC-03`) citing QA complexity",
            verified_reconciliation=f"Verified exact cost delta: CPC-01 carries ${cpc01_qa:,.0f}/mo CI/QA vs CPC-03 ${cpc03_tot:,.2f}/mo total platform burden (+$73.8k/mo store IAP + dual QA/eng tax)",
            impact_on_phase16="Proves why a lean 4.5-6 FTE MVP team CANNOT support iOS WKWebView + Android APK + TV simultaneously without starving runway",
        ),
    ]


# ==============================================================================
# 2. COMPLETE 20-DOMAIN WORK BREAKDOWN STRUCTURE & EFFORT RANGES (PERSON-MONTHS)
# ==============================================================================
WBS_ITEMS = [
    # (id, domain, systems, reuse_leverage, pms_proto_founder, pms_mvp_lo, pms_mvp_hi, pms_pilot_add, pms_prod_add, pms_vision_add, critical_path, dep_note)
    ("WBS-01", "NexWorld Persistent Discovery & Portal Navigation", "NexWorld + NexNodes", "MIT/Apache-2.0 Web Shell + URL routing", "1.5", 1.5, 2.5, 1.5, 4.0, 12.0, "CRITICAL_PATH", "Depends on WBS-05 Identity & WBS-10 WebGL/WebGPU Scene Loader"),
    ("WBS-02", "NexEngine Declarative Authoring & Shop/Lab Templates", "NexEngine", "Reuse Blender/glTF presets + JSON schema (NO Day-1 coding IDE)", "2.0", 2.5, 4.0, 3.0, 8.0, 24.0, "CRITICAL_PATH", "Template wizard precedes custom Wasmtime scripting (deferred to WBS-02B)"),
    ("WBS-03", "NexHousing Virtual Spaces, Leases & Layer 1-4 Permissions", "NexHousing + NexNodes", "PostgreSQL RLS + state machine (NO blockchain land mint)", "1.0", 1.5, 2.5, 2.0, 5.0, 14.0, "CRITICAL_PATH", "Depends on WBS-05 RBAC & WBS-09 Postgres Ledger"),
    ("WBS-04", "NexNodes Core Orchestration & Hibernated Room Wake", "NexNodes", "Docker Compose + SQLite/Postgres early (defer K8s/Agones until >10k DAU)", "1.5", 1.5, 2.5, 2.0, 6.0, 18.0, "CRITICAL_PATH", "Single-flight cache & Cloudflare R2 zero-egress storage adapter"),
    ("WBS-05", "Shared Identity, Persona Compartments & LTI 1.3 SSO", "NexNodes + All", "Reuse Keycloak/OIDC Apache-2.0 + institutional LTI SSO (<18 gate)", "0.5", 1.5, 2.0, 1.5, 3.0, 8.0, "CRITICAL_PATH", "Must support revocation_epoch + non-tracking <18 session bit"),
    ("WBS-06", "UX / 2D-3D Hybrid Interface & Storefront Flows", "NexWorld + Commerce", "Standard React/HTML Tailwind DOM overlay + CSS parity", "1.5", 2.0, 3.0, 2.0, 5.0, 12.0, "CRITICAL_PATH", "Decoupled DOM overlay keeps WCAG keyboard escape clean (EU EAA)"),
    ("WBS-07", "3D Asset & Content Pipeline (glTF / KTX2 / Meshopt / LODs)", "NexEngine + CDN", "Reuse Khronos glTF-Transform / Meshopt / KTX2 OSS CLI tools", "1.0", 1.5, 2.5, 2.0, 4.0, 14.0, "CRITICAL_PATH", "Immutable SHA-256 asset hashing required by P15 Cache finding"),
    ("WBS-08", "Cross-Device Web Shell & Responsive Mobile Optimization", "Client (Web Only MVP)", "Browser-only Chrome/Safari/Firefox Day-1 (DEFER native iOS/Android/TV)", "0.5", 1.0, 2.0, 2.0, 5.0, 16.0, "HIGH_RISK", "Subject to Phase 17 Step-0 4GB Android & iOS WKWebView device gate"),
    ("WBS-09", "Transactional APIs, Idempotent Orders & Double-Entry Ledger", "NexNodes + Finance", "PostgreSQL ACID Outbox + Double-Entry + Fencing Locks (P15 tested)", "1.0", 2.0, 3.0, 2.0, 4.0, 10.0, "CRITICAL_PATH", "Enforces Debits==Credits, idempotency_key & KYB quarantine gates"),
    ("WBS-10", "Graphics Renderer Abstraction (Babylon.js vs Three.js)", "Client 3D Core", "Reuse Babylon.js Apache-2.0 / Three.js MIT (ZERO custom C++ engine)", "2.0", 2.0, 3.5, 2.5, 6.0, 18.0, "CRITICAL_PATH", "Renderer locked conditionally only after Step-0 mobile thermal run"),
    ("WBS-11", "Multiplayer Spatial Grid & State Sync (WebRTC DataChannel)", "NexWorld + NexNodes", "Reuse WebRTC UDP + spatial AOI cell delta sync + WS fallback", "1.5", 1.5, 2.5, 2.0, 6.0, 16.0, "CRITICAL_PATH", "P15 AOI grid (-99.55% crowd bytes) + p99/max tail observability"),
    ("WBS-12", "Spatial Audio Voice SFU & Proximity Quota Enforcement", "NexNodes Audio", "Reuse Cloudflare Realtime ($0.05/GB) early / Self-host LiveKit later", "0.25", 0.75, 1.5, 1.0, 3.0, 8.0, "HIGH_COST_DRIVER", "Needs strict DTX/VAD + duration caps on non-paying rooms (HS01)"),
    ("WBS-13", "Observability, Cost Circuit Breakers & Analytics Warehouse", "NexNodes Data", "Reuse OpenTelemetry + Prometheus + ClickHouse + Grafana Apache-2.0", "0.25", 0.75, 1.25, 1.5, 3.0, 8.0, "REQUIRED_OPS", "Tracks p99/max lag + unit $/session budgets without user_id labels"),
    ("WBS-14", "AppSec, Wasm Sandbox, DNS-Pinned SSRF & KMS Shredding", "Security / Platform", "Declarative templates Day-1; defer custom Wasmtime UGC past MVP", "0.5", 1.0, 2.0, 2.0, 5.0, 12.0, "RELEASE_GATE", "Pre-traffic revocation_wal DR replay + manual external pentest"),
    ("WBS-15", "Automated QA, Replay Harness & 4-Device Hardware Test Bench", "QA / Release Eng", "Reuse P15 CI scripts + physical 4-device budget rig (~$1.5k)", "0.5", 1.0, 1.5, 1.5, 4.0, 10.0, "RELEASE_GATE", "Expands cleanly if desktop MSIX/DMG added post-PMF (P12 CPC-04)"),
    ("WBS-16", "SRE, Deployments, Backups & Incident Runbooks", "Ops / Infrastructure", "Simple single-region OCI/R2 Compose early (NO multi-AZ K8s MVP)", "0.5", 0.75, 1.5, 1.5, 4.5, 14.0, "REQUIRED_OPS", "Prevents over-staffing $92k/mo SRE fleet pre-10k DAU"),
    ("WBS-17", "Accessibility Compliance (WCAG 2.2 AA & EU EAA June 2025)", "UI / Legal Gate", "DOM overlay UI + external vendor manual NVDA/VoiceOver audit", "0.25", 0.5, 1.0, 1.0, 2.5, 6.0, "STATUTORY_GATE", "Manual screen-reader sign-off mandatory prior to EU/institutional deals"),
    ("WBS-18", "Trust, Safety, Abuse Triage & Legal Takedown Tooling", "T&S / Governance", "Hash ingest block (YARA/PhotoDNA-API) + L1-L4 queue + 48h IN Grievance", "0.25", 0.5, 1.0, 1.5, 4.0, 14.0, "STATUTORY_GATE", "Must avoid non-school minor plazas until 24/7 L1 seats funded (SEC-OPS)"),
    ("WBS-19", "Real-World Commerce (PS01 Stripe/Razorpay Webhooks & ERP)", "Integrations", "Merchant-Direct webhooks + canonical GET + 600ms timeout degrade", "0.5", 1.25, 2.0, 2.0, 4.0, 10.0, "CRITICAL_PATH", "Connect/Route splits strictly gated behind IN/US/EU counsel sign-off"),
    ("WBS-20", "Creator Support, Demand Research & Business Ops Onboarding", "Product / Ops / GTM", "Manual founder-led B2B concierge onboarding for first 25 orgs + 2 inst", "0.5", 1.0, 1.5, 2.0, 5.0, 12.0, "GTM_VALIDATION", "Validates D6-D8 merchant WTP & <30-min template usability (EXP_E01/I09)"),
]


def compute_wbs() -> list[dict]:
    rows = []
    for item in WBS_ITEMS:
        wid, dom, sys_s, reuse, f_pm, m_lo, m_hi, p_add, pr_add, vis_add, cp, note = item
        rows.append(dict(
            wbs_id=wid,
            capability_domain=dom,
            nexup_systems=sys_s,
            oss_or_managed_leverage=reuse,
            founder_learning_proto_pm=float(f_pm),
            narrow_mvp_pm_low=m_lo,
            narrow_mvp_pm_high=m_hi,
            closed_pilot_add_pm=p_add,
            prod_growth_add_pm=pr_add,
            long_term_vision_add_pm=vis_add,
            total_cumulative_high_pm=round(m_hi + p_add + pr_add + vis_add, 2),
            critical_path_flag=cp,
            dependency_and_deferral_note=note,
        ))
    return rows


# ==============================================================================
# 3. ROLES, HIRING SEQUENCE, SALARY EVIDENCE & SPECIALIST MATRIX
# ==============================================================================
def compute_roles() -> list[dict]:
    # BLS US SWE loaded = 135,980 * 1.4286 = $194,257/yr = ~$16,188/mo
    us_mid_loaded = round((US_BLS_SWE_MEDIAN_USD_YR / 12.0) * US_BLS_ECEC_BENEFIT_MULT, 2)
    def in_usd_mo(lpa_inr: float) -> float:
        return round(((lpa_inr * 100000.0) / 12.0 / INR_PER_USD) * IN_STATUTORY_BURDEN_MULT, 2)

    roles = [
        ("ROLE-01", "Founder / Technical Product Architect", "Wave 0 (Immediate)", "Founder-operator (full-stack prototype, research specs & B2B pilot sales)", 0.0, 0.0, 0.0, "Sweat equity / minimal stipend in Bootstrapped mode; converts to modest salary only post-Seed", "Single point of failure; must avoid building unvalidated features ahead of D6 customer proof"),
        ("ROLE-02", "Senior TypeScript + WebGL/WebGPU Engineer", "Wave 1 (MVP Core)", "5+ yrs TS + Babylon.js/Three.js + DOM accessibility + asset LOD streaming", 32.0, in_usd_mo(32.0), round(us_mid_loaded * 1.10, 2), "Fractional specialist contractor ~$55-$120/hr for shader/perf spikes", "CRITICAL: Owns <22MB mobile web frame rate & UI keyboard EAA escape"),
        ("ROLE-03", "Full-Stack Commerce, Ledger & LTI Engineer", "Wave 1 (MVP Core)", "3-5 yrs Node/TS + Postgres ACID ledgers + Stripe/Razorpay webhooks + OIDC/LTI", 24.0, in_usd_mo(24.0), us_mid_loaded, "Contract SaaS/payment specialist early if scope fixed", "Owns PS01 Merchant-Direct idempotency, tenant RLS & PII crypto-shredding"),
        ("ROLE-04", "Backend Systems, Netcode & Infra Engineer (Go/Postgres/WebRTC)", "Wave 1 (MVP Core)", "4+ yrs Go/Systems + WebRTC DataChannel/SFU + Postgres + Linux containers/OCI", 30.0, in_usd_mo(30.0), round(us_mid_loaded * 1.12, 2), "Cross-train w/ fractional SRE (~$3k/mo) pre-seed", "Owns stateful spatial rooms, revocation_epoch cutoff & Cloudflare R2/OCI routing"),
        ("ROLE-05", "Technical 3D Artist & QA / Device Bench generalist", "Wave 1 (MVP Core)", "3+ yrs Blender/glTF/KTX2 optimization + shop/lab templates + 4-device testing", 16.0, in_usd_mo(16.0), round(us_mid_loaded * 0.72, 2), "Per-pack fixed-fee 3D template vendor ($1.5k-$4k/pack) in Bootstrapped", "Prevents multi-MB raw texture bloat & runs physical 4GB Android / browser matrix checks"),
        ("ROLE-06", "AppSec, DevSecOps & Release Hardening Engineer", "Wave 2 (Pilot Readiness)", "4+ yrs cloud/Wasmtime/cgroups hardening, CI secrets & backup revocation drills", 28.0, in_usd_mo(28.0), round(us_mid_loaded * 1.08, 2), "Fractional vCISO + external penetration test vendor ($6,500 fixed)", "Cannot skip prior to multi-tenant commercial customer onboarding"),
        ("ROLE-07", "Manual Accessibility / WCAG-EAA QA & Support Specialist", "Wave 2 (Pilot Readiness)", "2-4 yrs NVDA/VoiceOver QA, cross-browser matrix & B2B merchant onboarding concierge", 12.0, in_usd_mo(12.0), round(us_mid_loaded * 0.60, 2), "External manual WCAG/EAA audit vendor ($3k-$8k) + founder onboarding first 25 orgs", "Blocks EU EAA June 2025 & university LTI procurement if omitted"),
        ("ROLE-08", "Trust & Safety Operations Lead + L1/L2 Review Desk (730h 24/7 at Growth)", "Wave 3 (Public/Scale Only)", "Multilingual moderation escalation, 48h India Grievance Officer & DSA Art 20 appeals", 10.0, in_usd_mo(10.0), round(us_mid_loaded * 0.48, 2), "Outsourced BPO shift desks ONLY with zero vendor access to unredacted PII (Discord 5CA lesson)", "DEFER 24/7 730h/mo shift cost ($11.7k-$36.1k/mo SEC-OPS-04/05) until adult B2B scale pays for it"),
        ("ROLE-09", "External Legal / CA / Tax & Privacy Counsel (IN + US + EU)", "Wave 2-3 (External Retainer)", "India §194-O/RBI PA/DPDP Rule 10, US COPPA/BIPA, EU DSA/GDPR/EAA formal sign-offs", 0.0, 0.0, 0.0, "External fixed-fee legal memos ($14k initial tri-jurisdiction; $2k-$8.5k/mo ongoing SEC-OPS)", "MANDATORY RELEASE BLOCKER for paid Connect payouts & any <18 non-school entry"),
        ("ROLE-10", "Rust / C++ Distributed World & Graphics Specialist", "Wave 4 (Post-PMF >50k CCU)", "6+ yrs Rust/Wasmtime/SIMD physics + Kubernetes/Agones multi-region fleets", 42.0, in_usd_mo(42.0), round(us_mid_loaded * 1.35, 2), "Deferred cleanly by P15 ADR-02 until Go hits GC stalls >15ms or >50k CCU", "Premature Day-1 hiring destroys runway before product-market fit exists"),
    ]
    out = []
    for r in roles:
        rid, title, wave, skill, in_lpa, in_usd, us_usd, ext_alt, crit = r
        out.append(dict(
            role_id=rid,
            role_title=title,
            hiring_wave=wave,
            core_skills_and_deliverables=skill,
            india_base_cash_lpa=in_lpa,
            india_loaded_monthly_usd=in_usd,
            us_bls_loaded_monthly_usd=us_usd,
            contractor_or_external_alternative=ext_alt,
            critical_risk_and_gating_rule=crit,
        ))
    return out


# ==============================================================================
# 4. RESOURCE & HIRING SCENARIOS RECONCILED TO PHASE 06, 12 & 14
# ==============================================================================
def compute_resource_scenarios(roles_list: list[dict], up: dict) -> list[dict]:
    rmap = {r["role_id"]: r for r in roles_list}
    in_r2 = rmap["ROLE-02"]["india_loaded_monthly_usd"]
    in_r3 = rmap["ROLE-03"]["india_loaded_monthly_usd"]
    in_r4 = rmap["ROLE-04"]["india_loaded_monthly_usd"]
    in_r5 = rmap["ROLE-05"]["india_loaded_monthly_usd"]
    in_r6 = rmap["ROLE-06"]["india_loaded_monthly_usd"]
    in_r7 = rmap["ROLE-07"]["india_loaded_monthly_usd"]
    us_r2 = rmap["ROLE-02"]["us_bls_loaded_monthly_usd"]
    us_r3 = rmap["ROLE-03"]["us_bls_loaded_monthly_usd"]
    us_r4 = rmap["ROLE-04"]["us_bls_loaded_monthly_usd"]
    us_r5 = rmap["ROLE-05"]["us_bls_loaded_monthly_usd"]
    us_r6 = rmap["ROLE-06"]["us_bls_loaded_monthly_usd"]

    s02 = float(up["p14"]["SEC-OPS-02"]["p14_safety_gov_ops_total_usd"])
    sec03 = float(up["p14"]["SEC-OPS-03"]["p14_safety_gov_ops_total_usd"])
    sec04 = float(up["p14"]["SEC-OPS-04"]["p14_safety_gov_ops_total_usd"])
    p12_eaa_s04 = float(up["p14"]["SEC-OPS-04"]["p12_eaa_qa_share_in_qa_usd"])
    s04_rev = float(up["p06"]["S04"]["recognized_rev_monthly_usd"])
    s04_fcf = float(up["p06"]["S04"]["free_cash_flow_monthly_usd"])
    sec04_delta = float(up["p14"]["SEC-OPS-04"]["net_delta_vs_p06_p12_baseline_usd"])

    specs = [
        dict(
            scenario_id="RES-00-MINIMAL",
            scenario_name="Founder-Only Existing-Hardware Minimal Exploration Prototype",
            team_composition="1.0 FTE Founder ($0 cash draw) using existing laptop/phone + free OSS tools (no paid contractors/hubs)",
            fte_headcount=1.0,
            one_time_setup_usd=0.0,  # Existing personal computer/phone; optional $1.5k bench deferred cleanly to device test stage
            monthly_payroll_and_contract_usd=0.0,
            monthly_cloud_tools_usd=50.0,  # Domain + minimal static/sandbox edge hosting only
            monthly_insurance_legal_secops_usd=25.0,  # Consent form / privacy notice templates only ($0 multi-tenant SaaS)
            monthly_sm_gtm_usd=50.0,  # Local discovery call / transport micro-spend
            contingency_15pct_usd=18.75,
            reconciled_upstream_anchor="Zero-Build Safe Desk/Local Prototype Floor (Pre-Hardware Bench & Pre-Incorporation)",
            calendar_to_mvp_months="Non-commercial research prototype & initial safe discovery interviews only",
            viability_verdict="MINIMUM SAFE EXPLORATION ENVELOPE: ~$143.75/mo ($1,725/yr @ $0 rev) using existing laptop/phone; preserves personal runway prior to paid vendor/hardware commitments",
        ),
        dict(
            scenario_id="RES-01",
            scenario_name="Bootstrapped Solo Founder + Micro-Contractors (Proof & Lab Bench)",
            team_composition="1.0 Founder ($0 cash draw) + fractional 3D template/UI contract bundle (~$2,200/mo)",
            fte_headcount=1.0,
            one_time_setup_usd=INCORP_IN_DELAWARE_USD + FOUR_DEVICE_LAB_USD,  # $3,500 ($2k Incorp + $1.5k 4-device bench)
            monthly_payroll_and_contract_usd=2200.0,
            monthly_cloud_tools_usd=280.0,
            monthly_insurance_legal_secops_usd=PRE_SEED_INSURANCE_MO_USD + 600.0,  # Replaces full SEC-OPS-01 ($3,025) w/ $800 consent/ins pre-SaaS
            monthly_sm_gtm_usd=400.0,
            contingency_15pct_usd=round((2200 + 280 + 800 + 400) * 0.15, 2),
            reconciled_upstream_anchor="Stage 0 Concierge ($800/mo legal/ins replaces SEC-OPS-01 $3,025 during $0 public SaaS)",
            calendar_to_mvp_months="9-14 mo (Prototype / D6 pilot only; NOT commercial multi-tenant launch)",
            viability_verdict="FEASIBLE FOR PROOF + BENCH ONLY: $4,232/mo burn + $3.5k setup; CANNOT fund $26k external pentest/EAA/counsel release gates cleanly without grant or angel pre-seed",
        ),
        dict(
            scenario_id="RES-02",
            scenario_name="Lean India-Anchored Multidisciplinary Squad (Narrow Web MVP Core)",
            team_composition="5.5 Total FTE = 1.0 Founder ($1.8k draw) + 4.0 FTE (ROLE-02..05) + 0.5x ROLE-06 AppSec (4.5 hired)",
            fte_headcount=5.5,
            one_time_setup_usd=INCORP_IN_DELAWARE_USD + FOUR_DEVICE_LAB_USD + PENTEST_MVP_USD + WCAG_EAA_AUDIT_USD + LEGAL_COUNSEL_TRI_JUR_USD + WORKSTATIONS_CAPEX_5FTE_USD + RECRUITING_ONBOARDING_USD,  # $37,600 standalone ($34,100 net after Stage 0!)
            monthly_payroll_and_contract_usd=round(1800.0 + in_r2 + in_r3 + in_r4 + in_r5 + 0.5 * in_r6, 2),
            monthly_cloud_tools_usd=850.0,
            monthly_insurance_legal_secops_usd=PRE_SEED_INSURANCE_MO_USD + 1850.0 + CA_STATUTORY_RETAINER_MO_USD,  # $1,850 counsel + 0.5x ROLE-06 ($1.6k) FULLY absorb SEC-OPS-01 ($3,025) + $200 ins + $400 CA!
            monthly_sm_gtm_usd=2500.0,
            contingency_15pct_usd=0.0,  # calculated below
            reconciled_upstream_anchor="P06 S01 ($25k OpEx) + Full SEC-OPS-01 Absorbed (ROLE-06 $1.61k AppSec + $1.85k Counsel) + $400 CA (5.5 Total FTE)",
            calendar_to_mvp_months="6-10 mo (26-43.25 PM / 4.5 active builders = 5.8-9.6 mo ideal; ~7-11.5 mo w/ 20% Brooks ramp)",
            viability_verdict="LEADING LEAN MVP ENVELOPE: 5.5 Total FTE @ $24,015.61/mo; standalone setup $37,600 ($34,100 incremental post-Stage 0)",
        ),
        dict(
            scenario_id="RES-03",
            scenario_name="Closed Commercial Launch Pod (India Eng/QA + SEC-OPS-03 Compliance + Pilot GTM)",
            team_composition="7.0 Effective FTE = 1.0 Founder ($2.4k) + 4.0 Eng/Art (ROLE-02..05) + 1.0 QA/A11y (ROLE-07) + ~1.0 AppSec/T&S in SEC-OPS-03",
            fte_headcount=7.0,
            one_time_setup_usd=INCORP_IN_DELAWARE_USD + FOUR_DEVICE_LAB_USD + PENTEST_MVP_USD + WCAG_EAA_AUDIT_USD + LEGAL_COUNSEL_TRI_JUR_USD + WORKSTATIONS_CAPEX_5FTE_USD + RECRUITING_ONBOARDING_USD + 4400.0,  # $42,000 standalone ($3,000 incremental post-Stage 1!)
            monthly_payroll_and_contract_usd=round(2400.0 + in_r2 + in_r3 + in_r4 + in_r5 + in_r7, 2),
            monthly_cloud_tools_usd=1850.0,
            monthly_insurance_legal_secops_usd=round(SEED_INSURANCE_MO_USD + sec03 + CA_STATUTORY_RETAINER_MO_USD, 2),
            monthly_sm_gtm_usd=10000.0,
            contingency_15pct_usd=0.0,
            reconciled_upstream_anchor=f"P06 S03 ($28.7k rev / $72k OpEx) + P14 SEC-OPS-03 (${sec03:,.2f}/mo covers AppSec+T&S, 0 double-count) + CA ($400)",
            calendar_to_mvp_months="7-10 mo MVP + 3-6 mo commercial ramp (120 B2B orgs target)",
            viability_verdict="REVEALS S02/S03 FUNDING GAP (P16-AUD-02): Adding mandatory SEC-OPS-03 compliance + CA retainer + S&M ($52,002.56/mo) requires Seed/grant reserve pre-120 orgs",
        ),
        dict(
            scenario_id="RES-04",
            scenario_name="US / Western Loaded Seed Core (Exact Same 5.5 FTE Build @ BLS Wage Parity)",
            team_composition="5.5 Total FTE = 1.0 Founder ($9k/mo) + 4.5 US BLS Loaded Eng/Art/AppSec",
            fte_headcount=5.5,
            one_time_setup_usd=45000.0,  # US Delaware legal, pentest, VPAT, SOC2 prep
            monthly_payroll_and_contract_usd=round(9000.0 + us_r2 + us_r3 + us_r4 + us_r5 + 0.5 * us_r6, 2),
            monthly_cloud_tools_usd=2200.0,
            monthly_insurance_legal_secops_usd=round(SEED_INSURANCE_MO_USD + 6500.0, 2),
            monthly_sm_gtm_usd=8000.0,
            contingency_15pct_usd=0.0,
            reconciled_upstream_anchor="US BLS May 2025 ($135,980) x 1.4286 ECEC vs Phase 06 S12 ($418k/mo high-WTP cohort)",
            calendar_to_mvp_months="5-8 mo build; $500k YC-style check lasts ~4.0 months post-setup!",
            viability_verdict="HIGH-BURN RISK FOR UNVALIDATED DEMAND: Requires $2.5M-$3.5M priced Seed before Day-1 demand proof (D6-D8) exists",
        ),
        dict(
            scenario_id="RES-05",
            scenario_name="Growth Scale Organization (Reconciling Exact Phase 06 S04 + P14 SEC-OPS-04 + Seed D&O)",
            team_composition="P06 S04 R&D+G&A excl EAA QA ($187k-$2,125=$184,875) + COGS/Infra/CapEx/Tax ($97,482) + SEC-OPS-04 ($49,110) + Seed Ins ($375) + S&M ($135k)",
            fte_headcount=20.0,
            one_time_setup_usd=65000.0,  # Incremental Stage-3 SOC2 Type II prep + ~15 FTE expansion laptops/setup (non-overlapping w/ Stage 0-2)
            monthly_payroll_and_contract_usd=round(187000.0 - p12_eaa_s04, 2),  # Deduct $2,125 p12_eaa_qa_share so SEC-OPS-04 does NOT double-count EAA QA!
            monthly_cloud_tools_usd=round(9157.08 + 65702.70 + 15233.94 + 4050.0 + 3337.90, 2),  # Infra + Creator COGS + Proc + CapEx + Tax = $97,481.62
            monthly_insurance_legal_secops_usd=round(SEED_INSURANCE_MO_USD + sec04, 2),  # $375 Seed D&O/Cyber + $49,110 SEC-OPS-04 = $49,485
            monthly_sm_gtm_usd=135000.0,  # Exact P06 S04 S&M
            contingency_15pct_usd=0.0,
            reconciled_upstream_anchor=f"Exact Zero-Diff Match to CF-STAGE-3-GROWTH ($466,841.62/mo): Deducted $2,125 EAA QA overlap & synced $375 Seed D&O!",
            calendar_to_mvp_months="Month 21-32 growth tier (1,500 orgs, 45 inst)",
            viability_verdict="EXACT SOLVENCY BOUNDARY ($0.00 DIFF VS CF-STAGE-3): Reconciled P06 S04 + P14 SEC-OPS-04 + $375 D&O gives -$5,061.62/mo FCF -> needs >1,650 orgs",
        ),
        dict(
            scenario_id="RES-06",
            scenario_name="External Agency / Dev Shop MVP Build (Anti-Pattern Comparator)",
            team_composition="Zero internal engineers + External studio ($75-$115/hr x 4 FTEs) + PM + QA agency",
            fte_headcount=5.0,
            one_time_setup_usd=INCORP_IN_DELAWARE_USD + FOUR_DEVICE_LAB_USD + PENTEST_MVP_USD + WCAG_EAA_AUDIT_USD + LEGAL_COUNSEL_TRI_JUR_USD,
            monthly_payroll_and_contract_usd=58000.0,  # ~640 hrs/mo @ ~$90/hr blended studio
            monthly_cloud_tools_usd=1200.0,
            monthly_insurance_legal_secops_usd=PRE_SEED_INSURANCE_MO_USD + 2500.0,
            monthly_sm_gtm_usd=2500.0,
            contingency_15pct_usd=0.0,
            reconciled_upstream_anchor="Sourced studio rate range vs internal permanent core team retention",
            calendar_to_mvp_months="5-7 mo build followed by severe IP/debug handover stall",
            viability_verdict="NOT RECOMMENDED AS CORE BUILDER: High cash burn (~$73.8k/mo w/ contingency) + high rework/lock-in risk when agency contract ends; limit externals strictly to 3D asset packs/pentests",
        ),
    ]

    out = []
    for sp in specs:
        sub = sp["monthly_payroll_and_contract_usd"] + sp["monthly_cloud_tools_usd"] + sp["monthly_insurance_legal_secops_usd"] + sp["monthly_sm_gtm_usd"]
        # RES-05 already represents S04 full-company steady-state operating structure; show 0% extra contingency in baseline RES-05 vs 15% on startup pods RES-01..04/06
        cont = 0.0 if sp["scenario_id"] == "RES-05" else round(sub * 0.15, 2)
        tot_mo = round(sub + cont, 2)
        cap_12m = round(sp["one_time_setup_usd"] + 12.0 * tot_mo, 2)
        runway_on_500k = round(max(0.0, (500000.0 - sp["one_time_setup_usd"]) / tot_mo), 2)
        out.append(dict(
            scenario_id=sp["scenario_id"],
            scenario_name=sp["scenario_name"],
            team_composition=sp["team_composition"],
            fte_headcount=sp["fte_headcount"],
            one_time_setup_usd=sp["one_time_setup_usd"],
            monthly_payroll_contract_usd=sp["monthly_payroll_and_contract_usd"],
            monthly_cloud_tools_usd=sp["monthly_cloud_tools_usd"],
            monthly_compliance_ins_secops_usd=sp["monthly_insurance_legal_secops_usd"],
            monthly_gtm_usd=sp["monthly_sm_gtm_usd"],
            monthly_15pct_contingency_usd=cont,
            total_monthly_gross_burn_usd=tot_mo,
            total_12mo_zero_rev_cash_need_usd=cap_12m,
            runway_mo_on_500k_preseed=runway_on_500k,
            calendar_to_milestone=sp["calendar_to_mvp_months"],
            reconciled_upstream_anchor=sp["reconciled_upstream_anchor"],
            viability_verdict=sp["viability_verdict"],
        ))
    return out


# ==============================================================================
# 5. STAGED CASH FLOW, MILESTONE RUNWAY & DOWNSIDE SENSITIVITY STRESS CASES
# ==============================================================================
def compute_staged_cashflow(res_list: list[dict], up: dict) -> list[dict]:
    rmap = {r["scenario_id"]: r for r in res_list}
    res02_burn = rmap["RES-02"]["total_monthly_gross_burn_usd"]
    res02_setup = rmap["RES-02"]["one_time_setup_usd"]  # $37,600 standalone
    # Dedup Stage 1 incremental CapEx cleanly when chained after Stage 0 ($3,500 already spent on Incorp+4-device lab!)
    stage1_inc_capex = round(res02_setup - rmap["RES-01"]["one_time_setup_usd"], 2)  # $34,100.00!
    res03_burn = rmap["RES-03"]["total_monthly_gross_burn_usd"]
    res05_burn = rmap["RES-05"]["total_monthly_gross_burn_usd"]  # $466,841.62 exact sync!
    s02_rev = float(up["p06"]["S02"]["recognized_rev_monthly_usd"])  # $3,665
    s03_rev = float(up["p06"]["S03"]["recognized_rev_monthly_usd"])  # $28,717.6
    s04_rev = float(up["p06"]["S04"]["recognized_rev_monthly_usd"])  # $461,780
    sec04_delta = float(up["p14"]["SEC-OPS-04"]["net_delta_vs_p06_p12_baseline_usd"])
    cpc07_infra_delta = 219382.80  # CPC-07 vs CPC-01 exact P12 delta
    stage0_cum = round(rmap["RES-01"]["one_time_setup_usd"] + 4 * rmap["RES-01"]["total_monthly_gross_burn_usd"], 2)
    stage1_cum_dedup = round(stage1_inc_capex + 8.0 * res02_burn, 2)  # $226,224.88
    stage2_pilot_rev_mid = round((s02_rev + s03_rev) / 2.0, 2)  # $16,191.30
    stage2_cum_with_rev = round(3000.0 + 8.0 * (res03_burn - stage2_pilot_rev_mid), 2)  # $289,490.08
    stage2_cum_zero_rev = round(3000.0 + 8.0 * res03_burn, 2)  # $419,020.48

    cases = [
        # Staged Timeline (Months 1-32 under India-Anchored RES-00/01/02/03/05 path)
        dict(
            flow_id="CF-STAGE-0-PROOF",
            stage_or_shock="Stage 0: Founder Prototype, Concierge & Hardware Bench (Months 1-4 · $0 Rev)",
            gross_receipts_gtv_mo_usd=0.0,
            recognized_net_rev_mo_usd=0.0,
            recurring_cash_burn_mo_usd=rmap["RES-01"]["total_monthly_gross_burn_usd"],
            one_time_milestone_capex_usd=rmap["RES-01"]["one_time_setup_usd"],
            net_monthly_cash_delta_usd=-rmap["RES-01"]["total_monthly_gross_burn_usd"],
            cumulative_cash_needed_over_stage_usd=stage0_cum,  # $20,428.00
            milestone_exit_gate="RES-01 ceiling incl. $2k Incorp + $1.5k bench (or $143.75/mo RES-00 existing-HW mode); VPLAN-01 >=40% commit + Step-0 CI",
        ),
        dict(
            flow_id="CF-STAGE-1-MVP",
            stage_or_shock="Stage 1: Narrow Web MVP Build (Months 5-12 = 8-mo mid · RES-02 · Dedup CapEx $34.1k · $0 Rev)",
            gross_receipts_gtv_mo_usd=0.0,
            recognized_net_rev_mo_usd=0.0,
            recurring_cash_burn_mo_usd=res02_burn,
            one_time_milestone_capex_usd=stage1_inc_capex,  # Deducts $3,500 already bought in Stage 0! ($226,224.88 net vs $229,724.88 standalone)
            net_monthly_cash_delta_usd=-res02_burn,
            cumulative_cash_needed_over_stage_usd=stage1_cum_dedup,
            milestone_exit_gate="8-mo build ($226,224.88 inc. post-Stage 0; $229,724.88 standalone) + OWASP ($6.5k), EAA ($5.5k), counsel ($14k), laptops ($6.3k), recruit ($1.8k)",
        ),
        dict(
            flow_id="CF-STAGE-2-PILOT",
            stage_or_shock="Stage 2: Closed PS01 + LTI Pilot Cohort (Months 13-20 = 8 mo · S02->S03 Transition)",
            gross_receipts_gtv_mo_usd=275400.0,
            recognized_net_rev_mo_usd=stage2_pilot_rev_mid,
            recurring_cash_burn_mo_usd=res03_burn,
            one_time_milestone_capex_usd=3000.0,  # ROLE-07 laptop + onboarding only (ZERO duplicate Stage-1 legal/pentest/lab!)
            net_monthly_cash_delta_usd=round(stage2_pilot_rev_mid - res03_burn, 2),
            cumulative_cash_needed_over_stage_usd=stage2_cum_with_rev,
            milestone_exit_gate="Dedup M1-20 cumulative w/ midpoint pilot rev = $536,142.96 ($20,428 + $226,224.88 + $289,490.08)",
        ),
        dict(
            flow_id="CF-STAGE-3-GROWTH",
            stage_or_shock="Stage 3: Commercial Expansion (Months 21-32 · Synced RES-05 == P06 S04 + SEC-OPS-04 + Seed D&O)",
            gross_receipts_gtv_mo_usd=4901250.0,
            recognized_net_rev_mo_usd=s04_rev,
            recurring_cash_burn_mo_usd=res05_burn,  # EXACT $466,841.62 == RES-05 (0.00 diff! Adds $375 Seed D&O cleanly; deducts $2,125 EAA QA overlap in RES-05)
            one_time_milestone_capex_usd=65000.0,  # Incremental SOC2 Type II + ~15 FTE expansion laptops/setup (distinct from Stages 0-2)
            net_monthly_cash_delta_usd=round(s04_rev - res05_burn, 2),  # Exact -$5,061.62/mo!
            cumulative_cash_needed_over_stage_usd=round(65000.0 + 12.0 * max(0.0, res05_burn - s04_rev), 2),
            milestone_exit_gate="Exact 0-diff match w/ RES-05 ($466,841.62/mo; FCF -$5,061.62/mo); needs >~1,660 paying orgs to fund 24/7 SEC-OPS-04 + D&O cleanly",
        ),
        # Explicit Downside & Complete Zero-Revenue Sensitivity Stress Cases
        dict(
            flow_id="DOWN-00-STAGE0-2-ZERO-REV",
            stage_or_shock="Zero-Rev Stress Stages 0-2 (Full 20 Mo @ $0 Revenue · Dedup vs Unadjusted $669.2k)",
            gross_receipts_gtv_mo_usd=0.0,
            recognized_net_rev_mo_usd=0.0,
            recurring_cash_burn_mo_usd=round((stage0_cum + stage1_cum_dedup + stage2_cum_zero_rev) / 20.0, 2),  # $33,283.67/mo avg
            one_time_milestone_capex_usd=round(rmap["RES-01"]["one_time_setup_usd"] + stage1_inc_capex + 3000.0, 2),  # $40,600 true dedup M1-20 CapEx
            net_monthly_cash_delta_usd=-round((stage0_cum + stage1_cum_dedup + stage2_cum_zero_rev) / 20.0, 2),
            cumulative_cash_needed_over_stage_usd=round(stage0_cum + stage1_cum_dedup + stage2_cum_zero_rev, 2),  # $665,673.36 dedup ($669,173.36 pre-dedup)
            milestone_exit_gate=f"True dedup M1-20 $0-rev cash = ${round(stage0_cum + stage1_cum_dedup + stage2_cum_zero_rev, 2):,.2f} (pre-dedup $669,173.36 less $3,500 dup setup)",
        ),
        # Explicit Downside Shock Cases
        dict(
            flow_id="DOWN-01-ZERO-REV-12M",
            stage_or_shock="Downside 1: Zero Revenue for Full 12 Months (India RES-02 vs US RES-04 Comparison)",
            gross_receipts_gtv_mo_usd=0.0,
            recognized_net_rev_mo_usd=0.0,
            recurring_cash_burn_mo_usd=res02_burn,
            one_time_milestone_capex_usd=res02_setup,
            net_monthly_cash_delta_usd=-res02_burn,
            cumulative_cash_needed_over_stage_usd=rmap["RES-02"]["total_12mo_zero_rev_cash_need_usd"],  # vs US ~$1.42M!
            milestone_exit_gate=f"India RES-02 requires ${rmap['RES-02']['total_12mo_zero_rev_cash_need_usd']:,.0f}/12mo vs US RES-04 ${rmap['RES-04']['total_12mo_zero_rev_cash_need_usd']:,.0f}/12mo ({round(rmap['RES-04']['total_12mo_zero_rev_cash_need_usd']/rmap['RES-02']['total_12mo_zero_rev_cash_need_usd'], 2)}x more capital)",
        ),
        dict(
            flow_id="DOWN-02-SLOW-ADOPTION",
            stage_or_shock="Downside 2: Slow B2B Traction (50% S03 Rev = $14.36k/mo + 2x Sales Cycle Delay)",
            gross_receipts_gtv_mo_usd=137700.0,
            recognized_net_rev_mo_usd=round(s03_rev * 0.5, 2),
            recurring_cash_burn_mo_usd=res03_burn,
            one_time_milestone_capex_usd=0.0,
            net_monthly_cash_delta_usd=round((s03_rev * 0.5) - res03_burn, 2),
            cumulative_cash_needed_over_stage_usd=round(12 * (res03_burn - s03_rev * 0.5), 2),
            milestone_exit_gate="Extends cash deficit by +$172k/yr under India pod; requires pausing ROLE-06/07 expansion & reverting to RES-02 burn",
        ),
        dict(
            flow_id="DOWN-03-REG-TS-SURGE",
            stage_or_shock="Downside 3: Legal Delay (4 mo freeze) + Early Public Minor Surge Triggering SEC-OPS-04 Early",
            gross_receipts_gtv_mo_usd=0.0,
            recognized_net_rev_mo_usd=s02_rev,
            recurring_cash_burn_mo_usd=round(res03_burn + (sec04_delta + 18000.0), 2),
            one_time_milestone_capex_usd=25000.0,  # Additional legal defense / audit remediation
            net_monthly_cash_delta_usd=round(s02_rev - (res03_burn + sec04_delta + 18000.0), 2),
            cumulative_cash_needed_over_stage_usd=round(25000.0 + 4 * (res03_burn + sec04_delta + 18000.0 - s02_rev), 2),
            milestone_exit_gate="Demonstrates why unverified public minor social launch MUST stay gated by LGATE-01/07 until funded",
        ),
        dict(
            flow_id="DOWN-04-GPU-FALLBACK",
            stage_or_shock="Downside 4: Mobile WebGPU Fails -> Forced 10% AWS L4 Cloud Streaming Rescue (P12 CPC-07)",
            gross_receipts_gtv_mo_usd=4901250.0,
            recognized_net_rev_mo_usd=s04_rev,
            recurring_cash_burn_mo_usd=round(s04_rev - float(up["p06"]["S04"]["free_cash_flow_monthly_usd"]) + cpc07_infra_delta, 2),
            one_time_milestone_capex_usd=0.0,
            net_monthly_cash_delta_usd=round(float(up["p06"]["S04"]["free_cash_flow_monthly_usd"]) - cpc07_infra_delta, 2),
            cumulative_cash_needed_over_stage_usd=round(6 * abs(float(up["p06"]["S04"]["free_cash_flow_monthly_usd"]) - cpc07_infra_delta), 2),
            milestone_exit_gate="Bankrupts any <$2M Seed runway in <6 months if hardware fails -> validates 2D HTML progressive fallback over server GPUs",
        ),
        dict(
            flow_id="DOWN-05-DUAL-NATIVE",
            stage_or_shock="Downside 5: Premature iOS + Android Native Wrappers Before PMF (P12 CPC-03 +$73.8k/mo)",
            gross_receipts_gtv_mo_usd=275400.0,
            recognized_net_rev_mo_usd=s03_rev,
            recurring_cash_burn_mo_usd=round(res03_burn + 73806.78, 2),
            one_time_milestone_capex_usd=12000.0,
            net_monthly_cash_delta_usd=round(s03_rev - (res03_burn + 73806.78), 2),
            cumulative_cash_needed_over_stage_usd=round(12000.0 + 12 * (res03_burn + 73806.78 - s03_rev), 2),
            milestone_exit_gate="Confirms ADR-01 Web-First strict lock: native Play + iOS Store bloat adds ~$898k/yr burn pre-PMF",
        ),
    ]
    return cases


# ==============================================================================
# 6. FUNDING SOURCES, CREDITS, EQUITY DILUTION & ELIGIBILITY MATRIX
# ==============================================================================
def compute_funding_sources() -> list[dict]:
    return [
        dict(
            funding_id="FND-01",
            capital_source="Bootstrapped + Prepaid Annual B2B/University Pilots (PS01 / PS07)",
            instrument_and_region="Customer revenue prepayments (0% debt, 0% equity) — India + Global",
            nominal_amount_range_usd="$0-$100,000+ (scales strictly w/ paid customer traction)",
            headline_dilution_or_cost="0.0% equity dilution; $0 interest; highest early sales burden",
            key_eligibility_and_restrictions="Requires genuine working browser-3D proof & buyer trust before invoicing (`no D6-D8 evidence exists yet!`)",
            what_it_funds_vs_excludes="Can fund RES-01 micro-contract proof & cloud ops ONLY; insufficient alone pre-traction to pay $30k+ legal/pentest/24-7 T&S",
            verification_source="Phase 06 P06_S02/S13 & Phase 13 PS01/PS07",
        ),
        dict(
            funding_id="FND-02",
            capital_source="Startup India Seed Fund Scheme (SISFS — DPIIT Govt of India)",
            instrument_and_region="Up to ₹20L Grant + up to ₹50L Convertible Debenture — India (via Incubators)",
            nominal_amount_range_usd="~$23,500 Grant + ~$58,800 Conv. Debt (~$82.3k total @ ₹85/$)",
            headline_dilution_or_cost="0% grant dilution; debenture interest <= repo rate, <=60m tenure, <=12m moratorium",
            key_eligibility_and_restrictions="DPIIT recognized, incorporated <=2 yrs, >=51% Indian promoter shareholding, <₹10L prior govt monetary support, approved incubator screening",
            what_it_funds_vs_excludes="PoC validation, device lab ($1.5k), initial compliance & 3-5 mo India RES-02 burn; competitive incubator timeline (3-6 mo approval lag!)",
            verification_source="P16_SISFS (seedfund.startupindia.gov.in HTTP 200)",
        ),
        dict(
            funding_id="FND-03",
            capital_source="MeitY SAMRIDH & TIDE 2.0 Software Product Programs (India)",
            instrument_and_region="Matching accelerator grant/co-investment (up to ₹40L SAMRIDH; EiR/grant TIDE 2.0) — India",
            nominal_amount_range_usd="~$12,000-$47,000 (@ ₹85/$; SAMRIDH 1:1 matching accelerator condition)",
            headline_dilution_or_cost="Non-dilutive grant / incubator equity (~2-8% depending on specific accelerator cohort)",
            key_eligibility_and_restrictions="DPIIT tech startup w/ ready PoC/MVP registered under Indian Companies Act + cohort admission via approved accelerator/IIT-IIM incubator",
            what_it_funds_vs_excludes="Bridges PoC-to-pilot GTM, cloud/device validation & customer acquisition; 1:1 SAMRIDH match requires co-investor or revenue cash",
            verification_source="P16_MEITY_GOV (meity.gov.in HTTP 200) & MeitY cohort guidelines",
        ),
        dict(
            funding_id="FND-04",
            capital_source="Cloud Startup Credits (AWS Activate / Google Cloud Startup / NVIDIA Inception)",
            instrument_and_region="Non-cash compute/GPU service vouchers (1-2 yr expiry) — Global",
            nominal_amount_range_usd="$1,000-$5,000 Bootstrap (AWS Founders) -> $100k-$350k Venture-Backed",
            headline_dilution_or_cost="0.0% dilution; 100% vendor lock-in hazard upon 12-24 mo credit expiry cliff",
            key_eligibility_and_restrictions="Bootstrapped Founders tier grants $1k-$5k; $100k AWS Portfolio / $200k-$350k GCP Scale tiers REQUIRE existing institutional VC/accelerator backing!",
            what_it_funds_vs_excludes="Offsets cloud compute/DB testing ONLY; STRICTLY EXCLUDES staff salaries, Stripe fees, legal counsel, $1.5k physical phones, & human moderation",
            verification_source="P16_AWS_ACTIVATE & P16_GCP_STARTUP & P16_NVIDIA_INC (HTTP 200)",
        ),
        dict(
            funding_id="FND-05",
            capital_source="Accelerator / Pre-Seed Post-Money SAFE (YC Standard & Carta Benchmarks)",
            instrument_and_region="Post-money SAFE ($125k for 7% + $375k uncapped MFN OR $10M cap Carta median)",
            nominal_amount_range_usd="$250,000 - $1,000,000 pre-seed raise",
            headline_dilution_or_cost="7.0% fixed + MFN future conversion (~9-14% blended @ $500k) OR ~2.5%-10% @ $10M cap BEFORE Seed option pool",
            key_eligibility_and_restrictions="Carta State of Pre-Seed shows 92-95% of pre-seed uses post-money SAFEs; Angel Tax Sec 56(2)(viib) repealed in India eff. Apr 1, 2025",
            what_it_funds_vs_excludes="Funds ~12-18 mo of India RES-02/03 lean pod + ALL Stage-1 legal/pentest/EAA gates; lasts ONLY ~4.3 mo under US BLS RES-04!",
            verification_source="P16_YC_DEAL / P16_YC_SAFE (HTTP 200) & Carta / India Finance Act 2024",
        ),
        dict(
            funding_id="FND-06",
            capital_source="Priced Seed Equity Round (Carta Private Markets Median Benchmark)",
            instrument_and_region="Preferred Equity ($16M median US pre-money; lower median in India-only SaaS)",
            nominal_amount_range_usd="$2,000,000 - $4,000,000 Seed round",
            headline_dilution_or_cost="~18.0% headline priced round dilution (Carta median), stacking to ~22-30% cumulative w/ converted Pre-Seed SAFE + 10-15% ESOP pool",
            key_eligibility_and_restrictions="Requires validated D6-D8 pilot cohort revenue (`EXP_I09` paid retention) — raising Seed pre-proof causes severe dilution or rejection",
            what_it_funds_vs_excludes="Funds 18-24 mo global/hybrid engineering + 24/7 SEC-OPS-04 scaling + enterprise procurement (S04 -> S13 expansion)",
            verification_source="Carta State of Private Markets (search grounded; HTTP 403 WAF documented) & P16_INDIA_BUDGET",
        ),
    ]


# ==============================================================================
# 7. RISKS, CONTINGENCIES & PHASE 17 DEVELOPMENT APPROVAL PREREQUISITES
# ==============================================================================
def compute_risks_and_handoffs(res_list: list[dict], cf_list: list[dict]) -> list[dict]:
    return [
        dict(
            gate_or_risk_id="P16-RSK-01",
            category="Capital / Burn Mismatch",
            trigger_or_bottleneck="Hiring US-rate full-time squad (RES-04 $115k/mo) or native iOS+Android+TV (DOWN-05 +$74k/mo) before validating Phase 04/17 merchant willingness to pay",
            financial_or_schedule_impact="Burns $500k pre-seed cash in ~4.3 months leaving $0 runway for GTM iteration or 24/7 Trust & Safety compliance",
            mitigation_and_stage_rule="Enforce Stage 0 Founder/Micro proof ($3.8k/mo) -> Stage 1 India-anchored RES-02 ($21.6k/mo) strictly on open Web/PWA (CPC-01)",
            phase17_gate_requirement="BLOCK Phase 17 production sprint until written funding source OR founder runway covers RES-02 + $29.5k release gates",
        ),
        dict(
            gate_or_risk_id="P16-RSK-02",
            category="Security, Safety & Legal Under-Budgeting",
            trigger_or_bottleneck="Launching open consumer/minor plazas before funding continuous 24/7 730h/mo SEC-OPS-04 desks ($49.1k/mo) & IN/US/EU counsel memos ($14k)",
            financial_or_schedule_impact="Flips P06 S04 +$11.83k/mo FCF negative (-$4.69k/mo) AND triggers DPDP §9 / COPPA / RBI PA statutory enforcement exposure",
            mitigation_and_stage_rule="Lock Phase 17 Day-1 MVP strictly to adult B2B PS01 Merchant-Direct + university LTI 1.3 SSO (SEC-OPS-01/02/03 only)",
            phase17_gate_requirement="MANDATORY PRE-LAUNCH GATE: External pentest ($6.5k) + WCAG/EAA audit ($5.5k) + IN/US/EU legal memos ($14k) completed & clean",
        ),
        dict(
            gate_or_risk_id="P16-RSK-03",
            category="Cloud Credit Cliff & Architecture Drift",
            trigger_or_bottleneck="Assuming $100k AWS Activate credits subsidize high-egress S3/Pixel Streaming or unthrottled free voice rooms indefinitely",
            financial_or_schedule_impact="Upon credit expiry (12-24 mo), AWS L4 GPU streaming (`DOWN-04 +$219k/mo`) or S3 cache miss (`$4.5k-$7.7k/mo`) causes acute cash cliff",
            mitigation_and_stage_rule="Design on client-rendered WebGPU/WebGL2 + Cloudflare R2 zero-egress + hard voice quotas from Commit 1",
            phase17_gate_requirement="MANDATORY STEP-0 GATE: Physical 4-device budget Android/iOS thermal & memory test (`$1.5k lab`) before committing MVP engine",
        ),
        dict(
            gate_or_risk_id="P16-RSK-04",
            category="Founder Learning vs Commercial Delivery Conflation",
            trigger_or_bottleneck="Treating founder's personal self-study hours (learning/progress-tracker.md) as equivalent to production engineering velocity",
            financial_or_schedule_impact="Underestimates integration/QA/rework overhead (~25-35% of WBS effort) & creates Schedule Optimism Bias",
            mitigation_and_stage_rule="Separate ~16.5 PM Stage-0 Founder learning/prototype sharply from ~22-37 PM cross-functional MVP & Pilot delivery",
            phase17_gate_requirement="Phase 17 MVP scope MUST freeze strictly to declarative templates (`WBS-02`), zero custom Wasmtime arbitrary scripts Day-1",
        ),
        dict(
            gate_or_risk_id="P16-RSK-05",
            category="Single-Point Specialist Bottlenecks",
            trigger_or_bottleneck="Over-relying on 1 WebGL+Netcode hero OR outsourcing core architecture cleanly to a $58k/mo studio (RES-06)",
            financial_or_schedule_impact="Post-contract debugging stalls & knowledge loss when agency rolls off; broken shader/memory leaks halt merchant pilots",
            mitigation_and_stage_rule="Retain core TypeScript/WebGL + Commerce + Go/Infra ownership internally; use fixed-fee externals ONLY for 3D packs, pentest, EAA & law",
            phase17_gate_requirement="Require documented architecture runbooks, automated `verify.py`/CI tests & shared PR review before commercial pilot admission",
        ),
    ]


# ==============================================================================
# 8. VERIFIED SOURCES REGISTER (DEC 23, 2026 ACCESS + CURL STATUS LOGGED)
# ==============================================================================
def compute_sources() -> list[tuple]:
    return [
        ("P16_YC_DEAL", "Y Combinator", "Y Combinator Standard Deal ($125k 7% + $375k MFN SAFE)", "https://www.ycombinator.com/deal", "Primary Accelerator Terms", "200", "2026-12-23", "Verified $500k Standard Deal mechanics & equity dilution calculation"),
        ("P16_YC_SAFE", "Y Combinator", "YC Post-Money SAFE Financing Documents", "https://www.ycombinator.com/safe#downloads", "Primary Legal Standard", "200", "2026-12-23", "Post-money SAFE dilution & valuation cap standard mechanics"),
        ("P16_SISFS", "DPIIT (Govt of India)", "Startup India Seed Fund Scheme (SISFS) Guidelines", "https://seedfund.startupindia.gov.in/", "Primary Govt Grant Portal", "200", "2026-12-23", "Up to Rs 20L PoC grant + Rs 50L convertible debenture; <=2 yr entity, >=51% Indian ownership"),
        ("P16_MEITY_GOV", "MeitY (Govt of India)", "Ministry of Electronics & IT SAMRIDH / TIDE 2.0 Portal", "https://www.meity.gov.in/", "Primary Govt Ministry Portal", "200", "2026-12-23", "SAMRIDH 1:1 up to Rs 40L accelerator match & TIDE 2.0 EiR/prototype support"),
        ("P16_INDIA_BUDGET", "Ministry of Finance (India)", "India Union Budget & Finance (No. 2) Act 2024 Angel Tax Repeal", "https://www.indiabudget.gov.in/", "Primary Sovereign Portal", "200", "2026-12-23", "Section 56(2)(viib) Angel Tax abolished for all investor classes eff. Apr 1 2025"),
        ("P16_AWS_ACTIVATE", "Amazon Web Services", "AWS Activate Startup Credits Program", "https://aws.amazon.com/startups/", "Primary Cloud Program Terms", "200", "2026-12-23", "$1k-$5k Founders bootstrap tier vs up to $100k VC-backed Portfolio credits"),
        ("P16_GCP_STARTUP", "Google Cloud", "Google for Startups Cloud Program", "https://cloud.google.com/startup", "Primary Cloud Program Terms", "200", "2026-12-23", "Up to $200k Scale / $350k AI-first 2-yr credits requiring funded equity validation"),
        ("P16_NVIDIA_INC", "NVIDIA Corporation", "NVIDIA Inception Program for Startups", "https://www.nvidia.com/en-us/startups/", "Primary Ecosystem Program", "200", "2026-12-23", "Hardware SDK discounts & GPU partner benefits (no direct cash salary coverage)"),
        ("P16_DO_HATCH", "DigitalOcean", "DigitalOcean Hatch Startup Program", "https://www.digitalocean.com/startups", "Primary Infrastructure Program", "200", "2026-12-23", "Simple early-stage droplet/DB credit baseline vs hyperscale lock-in"),
        ("P16_IRS_FICA", "US Internal Revenue Service", "Topic No. 751 — Social Security and Medicare Withholding Rates (FICA)", "https://www.irs.gov/taxtopics/tc751", "Primary US Statutory Payroll Tax", "200", "2026-12-23", "Mandatory 7.65% US employer FICA baseline inside total employment burden"),
        ("P16_SBA_COST", "US Small Business Administration", "Calculate Your Startup Costs Guide", "https://www.sba.gov/counseling/plan-your-business/#startup-costs", "Primary Official Guide", "200", "2026-12-23", "Methodology separating one-time setup vs recurring operational burn & contingency"),
        ("P16_STRIPE_ATLAS", "Stripe Inc.", "Stripe Atlas Incorporation & Tax Filing Schedule", "https://stripe.com/in/atlas", "Primary Incorporation Tariff", "200", "2026-12-23", "Standardized $500 Delaware C-Corp incorporation & EIN filing cost benchmark"),
        ("P16_DE_CORP", "State of Delaware", "Delaware Division of Corporations Fee Schedule", "https://corp.delaware.gov/fee/", "Primary Statutory Filing Tariff", "200", "2026-12-23", "Official US corporate filing & annual franchise fee structure"),
        ("P16_VOUCH", "Vouch Insurance", "Vouch Startup Cyber, Tech E&O & D&O Insurance Platform", "https://www.vouch.us/", "Primary Commercial Insurance Benchmark", "200", "2026-12-23", "Pre-seed Cyber/E&O/GL (~$1.2k-$2.5k/yr) & Seed D&O bundles (~$2.5k-$5k/yr)"),
        ("P16_W3C_EVAL", "W3C Web Accessibility Initiative", "Evaluating Web Accessibility Overview & Methodology", "https://www.w3.org/WAI/test-evaluate/", "Primary Accessibility Standard", "200", "2026-12-23", "Confirms automated scans insufficient; manual assistive testing required (WGAG/EAA)"),
        ("P16_OWASP_WSTG", "OWASP Foundation", "OWASP Web Security Testing Guide", "https://owasp.org/projects/web-security-testing-guide", "Primary Security Audit Standard", "200", "2026-12-23", "Scope benchmark underpinning manual SaaS penetration testing quotes ($3.5k-$15k)"),
        ("P16_SO_SURVEY", "Stack Overflow", "Stack Overflow Developer Survey — Work & Compensation Sections", "https://survey.stackoverflow.co/2024/work", "Industry Compensation Survey", "200", "2026-12-23", "Cross-geography software role distribution & remote engineering benchmarks"),
        ("P16_BLS_SOFT", "US Bureau of Labor Statistics", "Occupational Outlook Handbook: Software Developers May 2025 ($135,980/yr)", "https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm", "Primary US Govt Wage Survey (Search Grounded; curl 403 WAF)", "403_WAF_SEARCH_GROUNDED", "2026-12-23", "Verified May 2025 US Software Developer median wage $135,980/yr (May 2024 $133,080)"),
        ("P16_BLS_ECEC", "US Bureau of Labor Statistics", "Employer Costs for Employee Compensation (Sep 2026 — 70% Wages / 30% Benefits)", "https://www.bls.gov/news.release/ecec.nr0.htm", "Primary US Govt Employer Burden (Search Grounded; curl 403 WAF)", "403_WAF_SEARCH_GROUNDED", "2026-12-23", "Released Dec 16 2026: private wages $33.17/hr (70.0%) vs benefits $14.22/hr (30.0%) -> 1.4286x mult"),
        ("P16_CARTA_PRESEED", "Carta Inc.", "Carta State of Pre-Seed & State of Private Markets Benchmarks", "https://carta.com/data/state-of-pre-seed-q2-2024/", "Primary Cap-Table Dataset (Search Grounded; curl 403 WAF)", "403_WAF_SEARCH_GROUNDED", "2026-12-23", "92-95% SAFE adoption, $10M-$15M pre-seed caps, $16M US Seed pre-money, ~18% Seed dilution"),
        ("P16_IN_SALARY_PARITY", "Levels.fyi / India Hiring Guides + P06 S11", "Bengaluru Startup Product Engineer Salary & EPF/Gratuity Norms (2025-2026)", "research/06-business-model-financial-research/data/company_scenarios.csv", "Grounded Market Benchmark + Repo INR Parity", "LOCAL_PLUS_GROUNDED", "2026-12-23", "Mid/Senior Bengaluru product startup Rs 16-35+ LPA + 12% EPF/Gratuity (1.168x) @ INR 85/USD"),
    ]


def to_source_dicts(tuples: list[tuple]) -> list[dict]:
    cols = ["source_id", "publisher", "title", "url", "source_class", "http_status", "accessed_date", "scope_and_relevance"]
    return [dict(zip(cols, t)) for t in tuples]


def main() -> None:
    up = load_upstream_anchors()
    audit = compute_audit_reconciliation(up)
    wbs = compute_wbs()
    roles = compute_roles()
    res = compute_resource_scenarios(roles, up)
    cf = compute_staged_cashflow(res, up)
    fnd = compute_funding_sources()
    rsk = compute_risks_and_handoffs(res, cf)
    srcs = to_source_dicts(compute_sources())

    write_csv("audit_and_phase15_reconciliation", audit)
    write_csv("work_breakdown_and_effort", wbs)
    write_csv("roles_and_hiring_sequence", roles)
    write_csv("resource_scenarios_and_runway", res)
    write_csv("staged_cashflow_and_downside", cf)
    write_csv("funding_sources_and_dilution", fnd)
    write_csv("risks_contingency_and_p17_handoffs", rsk)
    write_csv("sources", srcs)

    print("Phase 16 model generation complete (8 CSVs cleanly derived from upstream S01-S04/SEC-OPS/CPC & BLS/India benchmarks).")


if __name__ == "__main__":
    main()
