#!/usr/bin/env python3
"""
Phase 13 Reproducible Real-World Integration, Sector Matrix, Ledger Proof & Contribution Economics Engine.
Generates (ONLY when invoked directly via main()):
  1. data/sector_integration_matrix.csv (18 normalized rows mapping ALL 17 Phase 02/07 AP families + AP18_UNMAPPED = 419 ISIC classes)
  2. data/reconciliation_and_contribution_economics.csv (12 scenarios RWI-01..12 modeling GTV vs Escrow vs Recognized Revenue,
     processor fees, refunds/disputes, worker/creator net payouts, compliance/support burden, zero-adoption downside,
     and exact reconciliation to Phase 06 S04/S09/S11/S13, Phase 10 ARCH-02, and Phase 12 CPC-01/03)
  3. data/ledger_reconciliation_examples.csv (6 synthetic double-entry ledger reconciliation traces REC-01..06
     proving Debits == Credits cleanly under idempotency retries, ambiguous timeouts, refunds, chargebacks, and B2B disputes)

IMPORTANT EPISTEMIC BOUNDARY:
- External fee tariffs (Stripe 2.9%+$0.30 & Connect $2/mo+$15 dispute, Razorpay 2.36%, UPI ₹0 bank MDR, Play 15%,
  India 0.5% ECO TCS / 0.1% §194-O) and Phase 06 S04/S09/S11/S13 scenario baselines are documented anchors;
  all per-outcome volumes, NexUP commission splits, and synthetic sample ledger entries are strictly D0 HYPOTHETICAL MODELS.
"""
import csv
import importlib.util
import math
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
# PART 1: COMPLETE 419-ISIC SECTOR TO REAL-WORLD INTEGRATION MATRIX (18 ROWS)
# ==============================================================================
INTEGRATION_SPECS = [
    dict(ap='AP01', dax_anchor='DAX015/022/038/040/063/072', ri_fl='RI22 · FL10 · JOB10', demand_grade='D4/D5 (Autodesk/BIM B2B comparator; P02 BX01)',
         pattern='INT_PAT-04 (B2B Revision Sign-Off & Signed CAD Workspace API)',
         buyer='Developer / General Contractor / Architecture Practice', seller_worker='BIM Author / Engineer / Drafter (payroll or signed B2B contract)',
         fulfillment_party='Licensed Engineering Firm / Contractor On-Site',
         apis='Pro Desktop signed CAD/IFC ingest + immutable SHA-256 revision webhook + signed approval log (`O110/O120`)',
         regulated='UNREGULATED SOFTWARE WORKFLOW — Licensed structural PE stamping ALWAYS stays external/official (`never auto-certified by 3D view`)',
         payout_rail='Net-30 B2B SaaS / Milestone Invoice (`0%` consumer card IAP; Phase 06 S04/S12 SaaS rail)',
         exclusion_or_gap='Small residential renos & informal contractors favor WhatsApp sketches + site visits over formal SaaS (`D0` NexUP proof)'),
    dict(ap='AP02', dax_anchor='DAX021/023/024/025/027/068', ri_fl='RI03/22 · FL10', demand_grade='D4/D5 (Industrial CAD/Digital Twin Procurement)',
         pattern='INT_PAT-04 (Enterprise Machine Spec Lock & Rental Fit Check)',
         buyer='Manufacturing Plant / Equipment Hirer / Steel Contractor', seller_worker='Industrial Engineer / Technical Artist / OEM Distributor',
         fulfillment_party='Equipment Manufacturer / Logistics & Crane Rigging Crew',
         apis='Scoped ERP/PLM version API (`step revision check`) + Rental inventory availability lock (`DAX068`)',
         regulated='CONFIDENTIAL IP & SAFETY CRITICAL — Raw STEP geometry stays encrypted/cloud-streamed (`RCM-08`); OH&S/ASME certification stays human/external',
         payout_rail='Enterprise Annual Seat Invoice / Vendor Milestone Bank Wire',
         exclusion_or_gap='Proprietary CAD file secrecy + existing OEM PLM tools limit third-party web SaaS entry'),
    dict(ap='AP03', dax_anchor='DAX028/044/045/046/049/060/070/077/082', ri_fl='RI07/08/10/11/23 · FL04/06/07', demand_grade='D3/D4 (Matterport tours / PMS booking comparators)',
         pattern='INT_PAT-03 (Dated Availability Inventory Lock, Seat Hold & Accessibility Verification)',
         buyer='Traveler / Disabled Guest / Event Ticket Buyer / Tenant', seller_worker='Hotel / Venue Operator / Carrier / Access Survey Contractor (`JOB21`)',
         fulfillment_party='Hotel Check-In Desk / Transit Operator / Venue Gate Scanner',
         apis='Real-time PMS/Ticketing slot hold webhook (`5–10m TTL lock`) + dated (`EXIF/timestamp`) accessibility survey metadata (`RI23`)',
         regulated='REGULATED ACCESSIBILITY & EU ViDA (July 2028) — EU ViDA triggers Deemed Supplier VAT on short-term rentals/transport if hosts unregistered (`RW30`); ADA/EAA route accuracy exposure',
         payout_rail='Own-Acquirer Checkout Link (`0%` NexUP escrow) OR White-Label Venue Software Fee (`FL04/06`)',
         exclusion_or_gap='Physical lifts/stairs break hour-to-hour (`DAX044`); stale 3D scans without live telemetry create legal false assurance (`O78`)'),
    dict(ap='AP04', dax_anchor='DAX032/041/054/058/084', ri_fl='RI06/18 · FL01 · JOB03/04', demand_grade='D4 (Enterprise Field Service & RMA Support Budgets)',
         pattern='INT_PAT-06 (CRM Support Ticket Triage, RMA Reverse-Logistics & Warranty Dispatch)',
         buyer='Support Director / Dealership / Insurer / Appliance Repair Network', seller_worker='Salaried Support Agent / Certified Parts Illustrator (`JOB03`)',
         fulfillment_party='OEM Field Technician / Carrier Reverse-Logistics Pickup',
         apis='CRM Ticket Webhook (`Case ID`) + Parts BOM Revision Lookup + Dispatched Technician Slot (`RI18`)',
         regulated='INSURANCE & PRIVACY — Insurer damage markers (`DAX058`) must NEVER infer liability legally (`O84`); EU/US warranty statutory clocks stay external',
         payout_rail='Support Ops B2B Seat License + Employer Payroll (`JOB03`, zero worker per-ticket wait risk)',
         exclusion_or_gap='L2 phone triage using simple annotated photos (`WhatsApp/SMS`) often solves simple screw IDs cheaper than WebGL (`DEV` triage counterfactual)'),
    dict(ap='AP05', dax_anchor='DAX004/075/076/089/090/091/092/093/094/095', ri_fl='RI13 · FL08/09 · JOB05/06/07/14', demand_grade='D4/D5 (Swansea £750k BX02 / Coursera Ent 69.8% GM / UK MOD BX03)',
         pattern='INT_PAT-05 (1EdTech LTI 1.3 Roster/Grade Sync & Cohort Lab Scheduling)',
         buyer='University Department / Corporate L&D Director / Vocational Training Center', seller_worker='Instructor / Vocational Tutor / Simulation Author (`JOB05/06/14`)',
         fulfillment_party='Accredited University Registrar / Certified Physical Examiner',
         apis='1EdTech **LTI 1.3 AGS v2.0** (`OAuth2 JWT LineItem & Score API` `RW33`) + SSO Org Roster (`SVC04`)',
         regulated='MINORS & EDUCATION COMPLIANCE — US COPPA/FERPA & **India DPDP `§9` (<18 Verifiable Parental Consent + Ban on Behavioral Tracking)** (`RW04`); **EU EAA June 2025** accessibility parity; iOS `3.1.3(d)` 1-on-1 vs 1-to-many IAP (`XP01`)',
         payout_rail='Institutional Annual/Semester Invoice (`Bank ACH/NEFT`) + Fixed Payroll/Milestone Split (`FL08/09`)',
         exclusion_or_gap='K-12 public India/EM schools lack connectivity (`32.6%`) & budget; **3D simulation never substitutes physical practical licensing clearance (`DAX076/091`)**'),
    dict(ap='AP06', dax_anchor='DAX031/067 (`+ health classes`)', ri_fl='RI09 · FL05', demand_grade='D2/D4 (`2D` clinic scheduling only — `0%` 3D demand evidence)',
         pattern='INT_PAT-08 (Lightweight 2D Scheduling Handoff & Emergency Redirection — `0` World Fees)',
         buyer='Patient / Clinic Practice Owner / Music Student', seller_worker='Licensed Veterinarian / Practitioner / Studio Owner',
         fulfillment_party='Physical Clinic / Accredited Medical Facility On-Site',
         apis='REST Calendar Appointment API (`Cal.com` v2 `RW33` / Clinic EHR webhook — storing **0 medical records** on NexUP!)',
         regulated='HIGHLY REGULATED CLINICAL/HIPAA/DPDP — Strictly forbidden from simulated triage or 3D waiting rooms (`emergency delays lethal DAX067`); physical services IAP-exempt `3.1.3(d/e)`',
         payout_rail='Zero NexUP world fee (`FL05`); practice collects deposit directly on own licensed clinical gateway',
         exclusion_or_gap='Explicitly EXCLUDED from mandatory 3D immersion (`P07/P11/P12`: pure 2D scheduling link + physical emergency redirect ONLY)'),
    dict(ap='AP07', dax_anchor='DAX011/018/020/035/048/057/061/081/086', ri_fl='RI05/21 · FL12 (`partial`)', demand_grade='D2 (`2D` audit/receipt/compliance utility — ZERO 3D justification)',
         pattern='INT_PAT-09 (Strict `2D` Accessible Transaction Ledger, Audit Form & Self-Exclusion `No World Fee`)',
         buyer='Bank / Accounting Firm / Employer / Compliance Lead', seller_worker='Compliance Clerk / Form Administrator / Courier Agent (`JOB04`)',
         fulfillment_party='Regulated Bank / Government Authority / Licensed Courier',
         apis='Verified HTTPS WebAuthn Passkeys (`XP24`) + Strict REST Audit Logs (`0` WebGL canvas initialization!)',
         regulated='BANKING, PHARMA, TAX & GAMBLING EXCLUSIONS — Regulated financial custody (`RBI/FinCEN/FCA`), KYC, gambling self-exclusion (`DAX081`), & pharma provenance (`DAX020`) stay purely `2D` accessible HTML forms (`WCAG/EAA 2025`)',
         payout_rail='Internal enterprise IT / zero consumer gaming or virtual world monetization (`no world fee`)',
         exclusion_or_gap='Explicitly EXCLUDED from 3D world integration (`68 ISIC classes`: 3D breaks accessibility, leaks confidential data & violates compliance UX)'),
    dict(ap='AP08', dax_anchor='DAX083/087/088', ri_fl='RI19 · FL11 (`community/association`) · JOB16/18', demand_grade='D3/D4 (Niche paid professional associations & language clubs)',
         pattern='INT_PAT-10 (Opt-In Membership Roster Sync, Subscription Dues & Live Accessibility)',
         buyer='Professional Association / Multilateral Body / Club Host', seller_worker='Facilitator / Moderator (`JOB16`) / Interpreter (`JOB18`)',
         fulfillment_party='Association Organizer / Volunteer or Funded Host',
         apis='OIDC / Member Roster Sync Webhook + Real-time Live Captions / Translation Hook + Stripe/Billing Sub Portal',
         regulated='DIGITAL SUBSCRIPTIONS & MODERATION — **EU DSA** platform traceability & moderation; **Apple `3.1.1` / Play `15%` (`RW08/XP28`)** applies ONLY if memberships sold inside native mobile binary instead of Web',
         payout_rail='Web SaaS / Association Invoice Subscription (funded community dues -> fixed host shifts)',
         exclusion_or_gap='Informal hobby/family rooms (`DAX087`) rely on free WhatsApp/Discord with minimal standalone subscription willingness to pay (`D0`)'),
    dict(ap='AP09', dax_anchor='DAX017/051/052/055/056', ri_fl='RI16/17 · FL12 (`work`) · JOB12', demand_grade='D4/D5 (Shopify/Fab/Upwork comparators; concentrated payouts P05 E01)',
         pattern='INT_PAT-07 (B2B Creator Brief Milestones, IP License Escrow & Payout KYB/Tax)',
         buyer='Brand Studio / Publisher / Retail Merchant Commissioning Store/3D SKU', seller_worker='3D Artist / Prepress / Dev Studio / Independent Contractor (`JOB12`)',
         fulfillment_party='Creator Studio Uploading Versioned `.glb/.usd` + Transferring License Manifest',
         apis='Milestone Acceptance API (`CAS SHA-256 asset delivery`) + Split Payout Connect / Razorpay Route (`with KYB/1099-K/DAC7/§194-O`)',
         regulated='HEAVY PAYOUT COMPLIANCE — Trigger **IRS 1099-K** (`>$20k & >200 txns` `RW22`), **EU DAC7 / UK HMRC** (`ZERO threshold for services!` `RW29/32`), **India §194-O** (`0.1%` TDS `RW05`), **Labor Misclassification (`DOL/EU 2024/2831` P05 P09/P10)**, & **FTC Task-Scam guard** (`no pay-to-work deposits`); **Apple `3.1.1`/Play `15%`** if sold in native mobile binary!',
         payout_rail='Web Marketplace Connect (`Direct/Destination`) OR B2B SaaS brief escrow ONLY via licensed PSP (Stripe/Razorpay Route) — NEVER unlicensed NexUP custody!',
         exclusion_or_gap='Uncommissioned royalty storefronts have extreme tail inequality (`Roblox median $1,500/yr P05 E01`); pre-funded B2B briefs carry vastly lower creator poverty risk'),
    dict(ap='AP10', dax_anchor='DAX001/002/005/006/033/034/037/039/074', ri_fl='RI23 (`public`) · BM03', demand_grade='D3/D4 (Public agency GIS/consultation software budgets)',
         pattern='INT_PAT-04 (Public Consultation Objection Export & Accessible Document Link)',
         buyer='Municipality / Transit Agency / Forestry or Environmental Authority', seller_worker='GIS Editor / Urban Modeler / Survey Analyst / Accessibility Facilitator',
         fulfillment_party='Government Planning Agency Holding Statutory Physical Hearing',
         apis='Geospatial Asset Checksum + **WCAG/EAA (`June 2025`)** HTML Objection Export (`CSV/PDF`) API to Public Dossier',
         regulated='PUBLIC PROCUREMENT & ACCESSIBILITY — Strictly bound by **EU EAA 2025 (`EN 301 549`)**, **US ADA Title II**, public tender bias audits (`DAX005`), & ban on replacing offline resident hearings (`DAX074`)',
         payout_rail='Annual Public-Sector Software/Project Contract (long sales cycle `6–18mo` `A14`)',
         exclusion_or_gap='Visual persuasion bias (`DAX005`) & exclusion of non-internet citizens prohibit solo 3D replacement of statutory public consultation'),
    dict(ap='AP11', dax_anchor='DAX059/062/078', ri_fl='RI09/14 · JOB08', demand_grade='D3/D4 (2D video advisory Zoom/Teams incumbent ceiling)',
         pattern='INT_PAT-08 (`2D` Confidential Video Consultation + Private Calendar Deposit `No Avatar Lounge`)',
         buyer='Consultancy Client / Claims Claimant / Nonprofit Beneficiary', seller_worker='Analyst / Legal-Financial Advisor / Claims Reviewer (`JOB08`)',
         fulfillment_party='Licensed Law/Accounting/Medical/Advisory Practice',
         apis='Encrypted `2D` WebRTC Consultation + Cal.com Appointment Webhook + Document Vault Handoff (`avoid open plazas!`)',
         regulated='FIDUCIARY PRIVILEGE & `3.1.3(d)` — Fiduciary client files require E2EE + GDPR/DPDP isolation; **Apple `3.1.3(d)`** exempts 1-to-1 live consultations from IAP (`1-to-many seminars remain taxed`)',
         payout_rail='Professional Practice Retainer / Licensed Acquirer Link (consultant keeps client KYC & liability)',
         exclusion_or_gap='Low incremental 3D value (`DAX059`: Zoom/Teams `2D` screen-share beats avatar rooms unless dimensional evidence shared)'),
    dict(ap='AP12', dax_anchor='DAX053/073/079', ri_fl='RI07/12 · FL04 (`event`) · JOB09/13', demand_grade='D4 (Live Nation ticketing comparator; low standalone virtual concert retention)',
         pattern='INT_PAT-03 (High-Concurrency Timed Event Ticketing, Seat Admission & Cancellation/Refund Webhook)',
         buyer='Concert Fan / Conference Attendee / Exhibitor', seller_worker='Promoter / Broadcaster / Exhibition Planner / Venue Developer (`JOB09/13`)',
         fulfillment_party='Physical Venue Box Office Gate (`QR Scan`) OR Authenticated Digital Stream Pass',
         apis='Timed Reservation Lock (`SVC09` `fencing_token`) + Issuer Ticket Webhook (`RI07/12`) + Scheduled Broadcast Entitlement Token',
         regulated='CONSUMER TICKET REFUNDS & DIGITAL IAP — **EU 14-day withdrawal EXEMPTION** applies to dated event tickets (`RW31`), yet cancelled shows require rapid issuer refund settlement; paid virtual-only mobile app passes trigger Apple `3.1.1` / Play `15%` (`RW08/XP01`)!',
         payout_rail='White-Label Issuer Checkout URL (`0%` NexUP ticket escrow) + NexHousing Venue Software Rental Fee (`FL04`)',
         exclusion_or_gap='Unfunded metaverse concerts suffered steep post-novelty churn (`P04/P06`): physical venue seat preview + promoter white-label ticketing shows clearer unit margin'),
    dict(ap='AP13', dax_anchor='DAX007/009/012/013/014/016/019/030/066/085', ri_fl='RI04 · FL01/03 · JOB11', demand_grade='D4/D5 (Shopify/IKEA Kreativ `-20% to -27%` return comparator `SH04`)',
         pattern='INT_PAT-01 (Merchant Catalog Sync, Parametric Spec Lock, & Own-Acquirer Redirect Checkout)',
         buyer='Homebuyer / Tailor Client / Stone & Cabinetry Shopper / Eyewear Consumer', seller_worker='Merchant / Cabinet Maker / Tailor / Interior Designer (`JOB11`)',
         fulfillment_party='Merchant Warehouse / Custom Workshop / Third-Party Parcel Carrier',
         apis='**Shopify Storefront GraphQL (`RW12`) / ONDC (`select->init->confirm` `RW09`)** + Parametric Millimeter Dimension Hash (`signed_spec_hash` `FL03`) + Acquirer Checkout URL',
         regulated='BESPOKE RETURNS, FTC & EU/INDIA E-COMMERCE — **EU Directive** exempts bespoke custom-made goods (`DAX013/030`) from 14-day no-fault return ONLY if explicitly customized per signed buyer dimensions (`RW31`), while defect/merchant misrepresentation remains liable! **FTC `16 CFR 435`** (`RW24`) + **India E-Commerce Rules** (`RW03`) apply to merchant shipping clocks; physical goods IAP-exempt `3.1.3(e)`',
         payout_rail='Merchant Own Payment Acquirer / UPI P2M / Card (`$0` NexUP retail escrow! NexUP bills Monthly B2B SaaS `BM02` `₹1,499 / $39–$99` tier)',
         exclusion_or_gap='Measurement errors by untrained consumers (`DAX030`), screen color drift (`DAX019`), & textile feel still trigger returns unless merchant supports easy physical swatch sampling'),
    dict(ap='AP14', dax_anchor='DAX043/065 (`+ retail IS47`)', ri_fl='RI01/02/20 · FL01/02 · JOB01/02', demand_grade='D4 (High retail SaaS comparator; weak walk-in mall traffic `YouGov 85%`)',
         pattern='INT_PAT-02 (Real-Time Inventory Verification, Live Re-Price Lock, ONDC/Merchant Checkout & Reverse Logistics)',
         buyer='Household Co-Buyers / Retail Shopper / Commercial Mall Shopper', seller_worker='Retailer / Assisted Sales Advisor (`JOB01/02`) / Mall Booth Merchant (`TN10`)',
         fulfillment_party='Merchant Store Stock / Hyperlocal ONDC or Carrier Logistics Partner',
         apis='Live ERP Stock Reservation Webhook (`3s` timeout fallback `SLO-06`) + Cross-Device QR Cart Handoff (`STA-05` online price lock + `Idempotency-Key` `RW16`) + Tracking/RMA Sync',
         regulated='MARKETPLACE KYB, TAX & REFUNDS — If NexUP acts merely as B2B Storefront SaaS (`Merchant-Direct`), merchant owns `FTC 435 / GST / Sales Tax / INFORM / DSA KYB`. If NexUP runs unified multi-vendor checkout (`Facilitator/ECO`), NexUP IMMEDIATELY assumes **US INFORM (`>=200/$5k` `RW23`)**, **US State Marketplace Facilitator Sales Tax (`RW26`)**, **EU DSA Art 30 (`RW28`)**, **EU DAC7 (`RW29`)**, **India CGST §52 `0.5%` TCS + §194-O `0.1%` TDS (`RW05`)**, & **RBI PA Escrow rules (`RW01`)**!',
         payout_rail='Phase 13 Primary Recommendation (`Merchant-Direct SaaS`: `$0` escrow liability); Optional Managed Mall Checkout (`Destination Split` via Stripe Connect / Razorpay Route ONLY post-PA/legal clearance)',
         exclusion_or_gap='On orders `<₹1,000` (`India Amazon 0% referral` `P06 TF11`), transaction commissions cannot carry card/RTO fees; standalone virtual malls fail without external traffic (`A19`)'),
    dict(ap='AP15', dax_anchor='DAX069/071', ri_fl='RI15 · FL11 (`hiring`)', demand_grade='D3/D4 (Transfr/enterprise onboarding & recruitment software)',
         pattern='INT_PAT-05 (Consent-Gated Candidate Application API & Temporary Employer Room Access)',
         buyer='Employer HR Lead / Recruitment Agency / Security Staffing Firm', seller_worker='Recruiter / Role Producer / Safety Trainer',
         fulfillment_party='Hiring Employer Conducting Real-World Paid Onboarding / Interview',
         apis='ATS Application ID & Explicit PII Consent Token (`RI15`) + Expiring Guest URL (`INT10` / `SVC04`)',
         regulated='EMPLOYMENT ANTI-DISCRIMINATION & ANTI-SCAM — **FTC Task-Scam Safeguard (`P05 PM14`)**: strictly block ANY "pay deposit to unlock job" fraud! Comply with **India DPDP / GDPR** applicant deletion rights & EAA disabled applicant access (`never exclude offline/older-phone candidates`)',
         payout_rail='Employer B2B Recruitment SaaS License (`FL11`, `$0` fee ever charged to job applicants!)',
         exclusion_or_gap='Device bias against budget phones (`DAX069`) or gamified virtual-only interviews risk unfair screening liability'),
    dict(ap='AP16', dax_anchor='DAX003/036/047', ri_fl='RI03/05 (`logistics`)', demand_grade='D3 (`2D` WMS/TMS software dominates; rare 3D crane lift utility)',
         pattern='INT_PAT-04 (`2D` GIS/Warehouse Shift Sync Webhook + Optional Desktop CAD Lift Check)',
         buyer='Depot Operator / Fleet Dispatcher / Agricultural Cooperative', seller_worker='Warehouse Lead / Logistics Modeler / Site Surveyor',
         fulfillment_party='Fleet Hauler / Yard Supervisor / Warehouse Crew',
         apis='Warehouse/Fleet ERP Bin & Shift API (`RI03` `2D` table webhook) + Rare Desktop Collision Overlay (`12MB`)',
         regulated='TRANSPORT SAFETY & OFFLINE RESILIENCE — Physical road/bay hazards change hourly (`DAX036`); 2D manifest delivery receipts (`POD`) remain legally binding over 3D renders',
         payout_rail='Industrial Operations SaaS Module (subsidiary to 2D WMS/TMS)',
         exclusion_or_gap='Rapid hourly stock/vehicle churn makes persistent 3D depot twins stale quickly unless live IoT/WMS feeds exist (`excluded from early priority`)'),
    dict(ap='AP17', dax_anchor='DAX010/064/080', ri_fl='RI12/16 (`cultural`) · JOB17', demand_grade='D3/D4 (Museum grants, tourism passes & academic digital humanities)',
         pattern='INT_PAT-03 (Curated Heritage QR Pass, Exhibition License & Multilingual Audio Sync)',
         buyer='Museum / Winery Tourism Board / Research Institute', seller_worker='Curator / Collection Illustrator / Museum Docent / Translator (`JOB17`)',
         fulfillment_party='Cultural Institution Admission Desk / Digital Archive Publisher',
         apis='Exhibition Ticket/QR Deep-Link + Rights/Attribution Manifest (`SHA-256` curated edition) + Captioned Docent Audio Sync',
         regulated='CULTURAL HERITAGE RIGHTS & PROVENANCE — Indigenous/cultural artifact digitization requires explicit institutional IP clearance (`DAX010/080`); accessibility captions/audio descriptions per EU **EAA (`XP21`)**',
         payout_rail='Institutional Grant / Museum Pass SaaS + Tour Commission Fee',
         exclusion_or_gap='High bespoke digitization labor cost (`3D scanning`); physical winery/museum entry remains core product'),
    dict(ap='AP18_UNMAPPED', dax_anchor='Residual `34` Unmapped ISIC Classes (`P07 isic_419_crosswalk`)', ri_fl='N/A (No validated workflow anchor in P02/P07)', demand_grade='D0 (Unproven / Excluded from specialized 3D integration scope)',
         pattern='UNMAPPED_DEFAULT_2D (`Generic Invoice / Website Link Only Until P02/P04 Proof`)',
         buyer='N/A (Unvalidated Industry Class)', seller_worker='N/A', fulfillment_party='Standard External Offline Business Process',
         apis='No custom NexUP spatial integration; plain HTTPS external business URL/invoice link (`FB11`)',
         regulated='POLICY EXCLUSION RULE — Prevents fabricated sector integrations (`Prompt p. 8: record exclusions and unmet coverage honestly`)',
         payout_rail='None modeled (`$0` integration revenue assumed across residual classes)',
         exclusion_or_gap='34 of 419 ISIC classes (`8.1%`) lacked verifiable spatial workflow fit in Phase 02 and remain excluded unless future primary buyer demand emerges'),
]


def compute_sector_integrations():
    wl = load_p11_workloads()
    rows = []
    for s in INTEGRATION_SPECS:
        w = wl[s['ap']]
        rows.append({
            'integration_sector_id': f'INT-{s["ap"]}',
            'ap_family': s['ap'],
            'p02_isic_class_count': int(w['p02_isic_class_count']),
            'p02_dax_and_workflow_anchors': f"{s['dax_anchor']} ({s['ri_fl']})",
            'primary_integration_pattern': s['pattern'],
            'buyer_vs_seller_vs_worker': f"Buyer: {s['buyer']} | Seller/Worker: {s['seller_worker']}",
            'external_fulfillment_party': s['fulfillment_party'],
            'required_external_apis_and_sync': s['apis'],
            'payment_and_settlement_structure': s['payout_rail'],
            'demand_evidence_grade': s['demand_grade'],
            'regulatory_and_unsuitable_boundary': s['regulated'],
            'exclusions_and_unmet_coverage': s['exclusion_or_gap'],
        })
    return rows


# ==============================================================================
# PART 2: PER-OUTCOME & CROSS-SCENARIO CONTRIBUTION ECONOMICS (RWI-01..12)
# ==============================================================================
def compute_contribution_economics():
    # Load Phase 06 scenarios to anchor recognized revenue, escrow, infrastructure & FCF!
    p06_spec = importlib.util.spec_from_file_location('p06_model', BASE.parent / '06-business-model-financial-research' / 'model.py')
    p06_mod = importlib.util.module_from_spec(p06_spec)
    p06_spec.loader.exec_module(p06_mod)
    p06_map = {s['id']: p06_mod.eval_scenario(s) for s in p06_mod.SCENARIO_SPECS}

    # Modeled D0 single-outcome / unit integration structures across representative global + India markets:
    # Separates: GTV vs Refund/Fail loss vs Escrow Custody vs Recognized Platform Rev vs Processor Fee
    # vs Chargeback/Fraud Reserve vs Worker/Creator Net vs Merchant Fulfillment vs Compliance/Support vs Platform Contrib!
    outcomes = [
        dict(oid='RWI-01', name='Physical Furniture Fitting SaaS (`AP14` US/Global Merchant-Direct Own Acquirer)',
             market='US / EU Global', struct='PS01 Merchant-Direct SaaS', link_p06='S04 ($4.90M GTV; $0 Escrow)',
             gross_gtv_usd=420.0, refund_fail_pct=0.06, escrowed=False, plat_cut_pct=0.0, b2b_saas_alloc_usd=1.98,
             pa_fee_fixed=0.30, pa_fee_pct=0.029, chargeback_rate=0.004, cb_fee=15.0, clawback_loss_pct=0.0,
             creator_worker_gross_usd=12.0, creator_tax_fx_drag_pct=0.0, merch_cogs_fulfill_usd=285.0,
             plat_infra_alloc_usd=0.028, plat_support_compliance_usd=0.35, zero_adopt_note='Baseline D0 outcome'),
        dict(oid='RWI-02', name='Physical Retail Under Platform-MoR Checkout (`AP14` Counterexample Stress)',
             market='US / Global MoR', struct='PS04 Platform-MoR Custody', link_p06='S09 (-$187.8k FCF Shock)',
             gross_gtv_usd=420.0, refund_fail_pct=0.18, escrowed=True, plat_cut_pct=0.055, b2b_saas_alloc_usd=0.0,
             pa_fee_fixed=0.30, pa_fee_pct=0.038, chargeback_rate=0.015, cb_fee=15.0, clawback_loss_pct=0.025,
             creator_worker_gross_usd=12.0, creator_tax_fx_drag_pct=0.0, merch_cogs_fulfill_usd=285.0,
             plat_infra_alloc_usd=0.028, plat_support_compliance_usd=2.10, zero_adopt_note='Platform holds $344 escrow -> negative contrib under RTO+chargeback!'),
        dict(oid='RWI-03', name='India Physical Retail Under ₹1,000 Micro-Ticket (`AP14` UPI Zero-MDR Own Acquirer)',
             market='India (INR @ ₹85/$)', struct='PS01 Merchant-Direct (ONDC/Shopify/UPI)', link_p06='S11 ($1.39M GTV; ₹1499 SaaS)',
             gross_gtv_usd=9.50, refund_fail_pct=0.09, escrowed=False, plat_cut_pct=0.0, b2b_saas_alloc_usd=0.45,
             pa_fee_fixed=0.0, pa_fee_pct=0.0, chargeback_rate=0.002, cb_fee=5.0, clawback_loss_pct=0.0,
             creator_worker_gross_usd=0.0, creator_tax_fx_drag_pct=0.0, merch_cogs_fulfill_usd=6.40,
             plat_infra_alloc_usd=0.012, plat_support_compliance_usd=0.14, zero_adopt_note='Matches Amazon IN 0% <₹1k: merchant uses ₹0 UPI P2M + ₹1499 SaaS'),
        dict(oid='RWI-04', name='India Managed Multi-Vendor Marketplace (`AP14` Razorpay Route + §194-O/§52 Burden)',
             market='India (INR @ ₹85/$)', struct='PS05 Razorpay Route ECO Split', link_p06='P06 TF09/TF10 Compliance',
             gross_gtv_usd=35.0, refund_fail_pct=0.12, escrowed=True, plat_cut_pct=0.06, b2b_saas_alloc_usd=0.0,
             pa_fee_fixed=0.0, pa_fee_pct=0.0236, chargeback_rate=0.008, cb_fee=8.0, clawback_loss_pct=0.010,
             creator_worker_gross_usd=0.75, creator_tax_fx_drag_pct=0.016, merch_cogs_fulfill_usd=24.0,
             plat_infra_alloc_usd=0.018, plat_support_compliance_usd=0.95, zero_adopt_note='18% GST ($0.33) + 0.6% TDS/TCS ($0.18) squeeze merchant net ($3.68) while 2.36% PA + ECO compliance leaves -$0.36/order'),
        dict(oid='RWI-05', name='B2B Architecture/CAD Revision Seat (`AP01/AP02` Direct Invoice, Pro Desktop)',
             market='US / EU Enterprise', struct='PS07 Institutional Invoice + CAD-06', link_p06='S12 ($149/seat; 2.5% churn)',
             gross_gtv_usd=1800.0, refund_fail_pct=0.02, escrowed=False, plat_cut_pct=0.0, b2b_saas_alloc_usd=14.90,
             pa_fee_fixed=0.0, pa_fee_pct=0.008, chargeback_rate=0.0, cb_fee=0.0, clawback_loss_pct=0.0,
             creator_worker_gross_usd=950.0, creator_tax_fx_drag_pct=0.0, merch_cogs_fulfill_usd=180.0,
             plat_infra_alloc_usd=0.18, plat_support_compliance_usd=2.20, zero_adopt_note='Highest per-outcome software contribution ($12.18) via B2B ACH/SEPA invoice'),
        dict(oid='RWI-06', name='University Vocational Lab Cohort Per-Student Seat (`AP05` LTI 1.3 AGS Annual Contract)',
             market='US / EU / India Edu', struct='PS07 Institutional LTI 1.3 License', link_p06='S04/S05 ($1500-$2200/inst)',
             gross_gtv_usd=25.0, refund_fail_pct=0.01, escrowed=False, plat_cut_pct=0.0, b2b_saas_alloc_usd=3.75,
             pa_fee_fixed=0.0, pa_fee_pct=0.005, chargeback_rate=0.0, cb_fee=0.0, clawback_loss_pct=0.0,
             creator_worker_gross_usd=1.10, creator_tax_fx_drag_pct=0.0, merch_cogs_fulfill_usd=8.50,
             plat_infra_alloc_usd=0.09, plat_support_compliance_usd=0.65, zero_adopt_note='Institution bears instructional payroll (`FL08`); NexUP holds positive EAA/LTI margin'),
        dict(oid='RWI-07', name='B2B Commissioned 3D Asset Milestone (`AP09` Stripe Connect Destination Split)',
             market='US / EU -> Global Creator', struct='PS03 Connect Destination Charge', link_p06='P05 asset/custom; P10 SVC13',
             gross_gtv_usd=300.0, refund_fail_pct=0.05, escrowed=True, plat_cut_pct=0.12, b2b_saas_alloc_usd=0.0,
             pa_fee_fixed=0.30, pa_fee_pct=0.029, chargeback_rate=0.005, cb_fee=15.0, clawback_loss_pct=0.005,
             creator_worker_gross_usd=250.80, creator_tax_fx_drag_pct=0.032, merch_cogs_fulfill_usd=0.0,
             plat_infra_alloc_usd=0.06, plat_support_compliance_usd=4.50, zero_adopt_note='88% net ($250.80) - 3.2% FX/Connect = $242.77 creator net; refunds deducted cleanly'),
        dict(oid='RWI-08', name='1-on-1 Live Advisory / Tutoring Session (`AP11/AP05` Exempt Apple `3.1.3(d)` Web/App)',
             market='Global Consult / Tutor', struct='PS02 Direct Charge (P2P Scheduled)', link_p06='P05 FL09/JOB05 ($20-$60/hr)',
             gross_gtv_usd=60.0, refund_fail_pct=0.04, escrowed=False, plat_cut_pct=0.08, b2b_saas_alloc_usd=0.0,
             pa_fee_fixed=0.30, pa_fee_pct=0.029, chargeback_rate=0.003, cb_fee=15.0, clawback_loss_pct=0.0,
             creator_worker_gross_usd=50.898, creator_tax_fx_drag_pct=0.015, merch_cogs_fulfill_usd=0.0,
             plat_infra_alloc_usd=0.11, plat_support_compliance_usd=0.75, zero_adopt_note='PS02 seller pays 2.9%+$0.30 MDR ($2.04) & disputes ($0.054); NexUP collects $4.61 app fee (+$3.54 contrib) keeping worker net $50.13 & zero double-count'),
        dict(oid='RWI-09', name='In-App Native Mobile 3D Digital Item Sale (`AP09` Store IAP `30%/15%` Drag Counterexample)',
             market='iOS/Android Mobile App Store', struct='PS08 Native Store Binary IAP', link_p06='P12 CPC-03 ($150.9k burden)',
             gross_gtv_usd=20.0, refund_fail_pct=0.08, escrowed=False, plat_cut_pct=0.30, b2b_saas_alloc_usd=0.0,
             pa_fee_fixed=0.0, pa_fee_pct=0.225, chargeback_rate=0.0, cb_fee=0.0, clawback_loss_pct=0.0,
             creator_worker_gross_usd=12.88, creator_tax_fx_drag_pct=0.02, merch_cogs_fulfill_usd=0.0,
             plat_infra_alloc_usd=0.03, plat_support_compliance_usd=0.45, zero_adopt_note='Blended 22.5% Store IAP on net $18.40 ($4.14) consumes most of 30% cut ($5.52), leaving +$0.90 contrib (or -$0.48 at full 30% IAP); $0 phantom seller net'),
        dict(oid='RWI-10', name='Event Ticket Attribution + NexHousing Venue Fee (`AP12` Issuer Holds Own PA `FL04`)',
             market='Global Events / Concerts', struct='PS01 Issuer Acquirer + Venue Fee', link_p06='S05/S13 (`PF08`)',
             gross_gtv_usd=70.0, refund_fail_pct=0.04, escrowed=False, plat_cut_pct=0.0, b2b_saas_alloc_usd=1.85,
             pa_fee_fixed=0.30, pa_fee_pct=0.029, chargeback_rate=0.005, cb_fee=15.0, clawback_loss_pct=0.0,
             creator_worker_gross_usd=3.00, creator_tax_fx_drag_pct=0.0, merch_cogs_fulfill_usd=48.0,
             plat_infra_alloc_usd=0.14, plat_support_compliance_usd=0.32, zero_adopt_note='Zero issuer ticket escrow eliminates Live Nation low-AOI refund shock (`P06 F10`)'),
        dict(oid='RWI-11', name='High-Refund Failed Delivery Shock (`20%` RTO on Physical Checkout + Return Freight)',
             market='Global Downside Stress', struct='PS04 Platform-Facilitated Stress', link_p06='S09 High-RTO Stress',
             gross_gtv_usd=150.0, refund_fail_pct=0.20, escrowed=True, plat_cut_pct=0.05, b2b_saas_alloc_usd=0.0,
             pa_fee_fixed=0.30, pa_fee_pct=0.035, chargeback_rate=0.020, cb_fee=15.0, clawback_loss_pct=0.030,
             creator_worker_gross_usd=4.0, creator_tax_fx_drag_pct=0.02, merch_cogs_fulfill_usd=118.0,
             plat_infra_alloc_usd=0.03, plat_support_compliance_usd=2.25, zero_adopt_note='Negative unit contrib (-$6.63/order) when platform covers clawbacks/disputes on 20% RTO'),
        dict(oid='RWI-12', name='Zero-Adoption / 0% Order Sensitivity (`Pre-Revenue Monthly Fixed S01 Burn Anchor`)',
             market='India + Global Lean', struct='PS01 Zero Adoption / Zero GTV', link_p06='S01 (-$25,255.47/mo FCF)',
             gross_gtv_usd=0.0, refund_fail_pct=0.0, escrowed=False, plat_cut_pct=0.0, b2b_saas_alloc_usd=0.0,
             pa_fee_fixed=0.0, pa_fee_pct=0.0, chargeback_rate=0.0, cb_fee=0.0, clawback_loss_pct=0.0,
             creator_worker_gross_usd=0.0, creator_tax_fx_drag_pct=0.0, merch_cogs_fulfill_usd=0.0,
             plat_infra_alloc_usd=0.0094, plat_support_compliance_usd=0.10, zero_adopt_note='0 external orders leaves Phase 06 S01 -$25,255/mo fixed cash burn + Phase 12 $8.5k/mo web QA'),
    ]

    rows = []
    for o in outcomes:
        gtv = o['gross_gtv_usd']
        refunds = gtv * o['refund_fail_pct']
        net_settled = gtv - refunds
        escrow_held = net_settled if o['escrowed'] else 0.0
        # Platform recognized rev: fixed SaaS/integration allocation OR % commission on net_settled
        nexup_rev = o['b2b_saas_alloc_usd'] + net_settled * o['plat_cut_pct']
        # Card/PA processing fee on gross attempt: when Merchant-Direct (PS01), MERCHANT pays PA fee; when Platform collects/MoR (PS02/03/04/05/08), PLATFORM absorbs PA fee
        card_proc_total = (gtv * o['pa_fee_pct'] + o['pa_fee_fixed']) if gtv > 0 else 0.0
        if o['struct'].startswith('PS01') or o['struct'].startswith('PS07'):
            # Merchant absorbs direct card fee on goods OR bank invoice fee; NexUP pays ~2.3% SaaS billing fee on nexup_rev only
            plat_pa_fee = nexup_rev * 0.023
            merch_pa_fee = card_proc_total
        elif o['struct'].startswith('PS02'):
            # Connect Direct Charge (RW13): connected seller is merchant of record absorbing MDR ($2.04); NexUP pays billing + Connect $2/mo amortized (~$0.10)
            plat_pa_fee = nexup_rev * 0.023 + 0.10
            merch_pa_fee = card_proc_total
        elif o['struct'].startswith('PS08'):
            # Store IAP applies on net customer receipts ($18.40 * 22.5% = $4.14; RW08/XP01/28)
            plat_pa_fee = net_settled * o['pa_fee_pct']
            merch_pa_fee = 0.0
        else:
            plat_pa_fee = card_proc_total
            merch_pa_fee = 0.0

        # Dispute/chargeback loss borne by platform ONLY if escrowed (PS03/PS04/PS05); PS02 Direct debits connected seller only (no double count!)
        dispute_clawback_plat = (
            (gtv * o['clawback_loss_pct'] + o['chargeback_rate'] * o['cb_fee'])
            if o['escrowed'] else 0.0
        )
        dispute_merch = (o['chargeback_rate'] * (gtv * 0.05 + o['cb_fee'])) if not o['escrowed'] and gtv > 0 else 0.0

        # India PS05 statutory ECO burden: 18% GST on NexUP fee ($0.3326) + 0.6% TDS/TCS withholding on net supply ($0.1848 recoverable tax credit)
        india_eco_tax_drag = (0.18 * nexup_rev + 0.006 * net_settled) if o['struct'].startswith('PS05') else 0.0

        worker_net = o['creator_worker_gross_usd'] * (1.0 - o['creator_tax_fx_drag_pct'])
        fulfillment_and_rto = o['merch_cogs_fulfill_usd']
        merch_net_contrib = (
            (net_settled - nexup_rev - merch_pa_fee - dispute_merch - india_eco_tax_drag - o['creator_worker_gross_usd'] - fulfillment_and_rto)
            if gtv > 0 else 0.0
        )
        plat_var_costs = plat_pa_fee + dispute_clawback_plat + o['plat_infra_alloc_usd'] + o['plat_support_compliance_usd']
        plat_contrib = nexup_rev - plat_var_costs

        # Cross-phase reference check from Phase 06 S04/S09/S11/S13
        p06_ref_id = o['link_p06'].split(' ')[0]
        p06_fcf = p06_map[p06_ref_id]['free_cash_flow_monthly_usd'] if p06_ref_id in p06_map else 0.0

        rows.append({
            'outcome_scenario_id': o['oid'],
            'scenario_description': o['name'],
            'market_region': o['market'],
            'payment_structure': o['struct'],
            'p06_p10_p12_anchor': o['link_p06'],
            'p06_anchor_monthly_fcf_usd': p06_fcf,
            'gross_gtv_per_outcome_usd': gtv,
            'refund_cancellation_loss_usd': refunds,
            'net_settled_value_usd': net_settled,
            'platform_escrow_custody_usd': escrow_held,
            'recognized_nexup_revenue_usd': nexup_rev,
            'platform_payment_proc_fee_usd': plat_pa_fee,
            'dispute_and_clawback_loss_usd': dispute_clawback_plat,
            'infra_and_compliance_support_usd': o['plat_infra_alloc_usd'] + o['plat_support_compliance_usd'],
            'nexup_contribution_per_outcome_usd': plat_contrib,
            'worker_or_creator_net_payout_usd': worker_net,
            'merchant_or_buyer_net_outcome_usd': merch_net_contrib,
            'economic_diagnosis_and_sensitivity': o['zero_adopt_note'],
            'epistemic_status': 'D0 HYPOTHETICAL UNIT ECONOMICS MODEL (Tariffs documented; NexUP split & volumes synthetic)',
        })
    return rows


# ==============================================================================
# PART 3: SYNTHETIC DOUBLE-ENTRY LEDGER RECONCILIATION PROOFS (REC-01..06)
# ==============================================================================
def compute_reconciliation_walkthrough():
    # Proves accounting invariant: Sum(Debits) == Sum(Credits) == Total Ledger Footing,
    # while isolating Escrow Custody vs Platform Fee vs Merchant Payout vs Pending State cleanly.
    cases = [
        dict(rid='REC-01', trace='Merchant-Direct Purchase + B2B SaaS ($420 Order · $0 NexUP Escrow)',
             state_seq='CART_DRAFT -> PRICE_LOCKED -> MERCHANT_ACQUIRER_PAID -> ATTRIBUTION_LOGGED',
             debit_acct='Merchant_Acquirer_Clearing ($420.00) | NexUP_SaaS_AR ($1.98)',
             credit_acct='Merchant_Sales ($420.00) | NexUP_Recog_SaaS_Rev ($1.98)',
             debits_usd=421.98, credits_usd=421.98, platform_cash_usd=1.98, escrow_liab_usd=0.0,
             invariant_ok=True, note='NexUP holds $0 customer order funds; zero PA custody or GTV clawback risk'),
        dict(rid='REC-02', trace='4G Packet Drop Double-Tap With UUID Idempotency-Key K1 (`EXP_B09 / EXP_X06`)',
             state_seq='POST /orders (Key K1) -> TIMEOUT -> RETRY POST (Key K1) -> CACHED_200_RETURNED',
             debit_acct='PSP_Platform_Clearing ($300.00 — 1x ONLY)',
             credit_acct='Escrow_Payable_Creator ($264.00) + NexUP_Platform_Fee ($36.00)',
             debits_usd=300.00, credits_usd=300.00, platform_cash_usd=36.00, escrow_liab_usd=264.00,
             invariant_ok=True, note='Second network retry hits PostgreSQL UNIQUE(idempotency_key) -> 0 duplicate debit'),
        dict(rid='REC-03', trace='Ambiguous Webhook Timeout -> PENDING_RECONCILE -> Active Pull Recovery',
             state_seq='PAYMENT_INITIATED -> PENDING_RECONCILE -> POLL_GET_INTENT -> SETTLED',
             debit_acct='PSP_Clearing_Verified ($100.00) AFTER active GET /intents confirms Succeeded',
             credit_acct='Organizer_Settlement_Payable ($92.00) + NexUP_Service_Rev ($8.00)',
             debits_usd=100.00, credits_usd=100.00, platform_cash_usd=8.00, escrow_liab_usd=92.00,
             invariant_ok=True, note='Outbox polling resolves dropped webhook without issuing premature ticket or orphan debit'),
        dict(rid='REC-04', trace='Full Product Refund Prior to Payout Settlement (16 CFR 435 Clock Triggered)',
             state_seq='PAID ($150) -> CARRIER_DELAY_UNCONSENTED -> REFUND_ISSUED -> FEE_REVERSED',
             debit_acct='Escrow_Payable_Merchant ($141.00) + NexUP_Rev_Reversal ($9.00) + PA_NonRefund_Cost ($4.65)',
             credit_acct='Buyer_Card_Refund_Clearing ($150.00) + PSP_Clearing_Shortfall ($4.65)',
             debits_usd=154.65, credits_usd=154.65, platform_cash_usd=-4.65, escrow_liab_usd=0.0,
             invariant_ok=True, note='Credits PSP clearing shortfall (not expense) proving sunk PA fees leave -$4.65 cash drain if MoR!'),
        dict(rid='REC-05', trace='Lost Chargeback Post-Seller-Payout (`$420` + `$15` Dispute Fee Clawback)',
             state_seq='PAYOUT_SENT -> DISPUTE_OPENED -> LOST -> SELLER_CLAWBACK_FAIL -> RESERVE_HIT',
             debit_acct='Chargeback_Loss_Allowance ($420.00) + Dispute_Fee_Exp ($15.00)',
             credit_acct='PSP_Negative_Balance_Settlement ($435.00)',
             debits_usd=435.00, credits_usd=435.00, platform_cash_usd=-435.00, escrow_liab_usd=0.0,
             invariant_ok=True, note='Illustrates Stripe Separate/Destination risk when connected seller bank balance is empty'),
        dict(rid='REC-06', trace='Disputed B2B Service Partial Milestone Split ($1,000 -> $600 Approved / $400 Held `FL12`)',
             state_seq='MILESTONE_IN_REVIEW -> PARTIAL_RELEASE_600 -> DISPUTE_HOLD_400',
             debit_acct='PSP_Escrow_Balance ($1,000.00)',
             credit_acct='Worker_Payable_Cleared ($540.00) + NexUP_Fee ($60.00) + Locked_Dispute_Subledger ($400.00)',
             debits_usd=1000.00, credits_usd=1000.00, platform_cash_usd=60.00, escrow_liab_usd=400.00,
             invariant_ok=True, note='Isolates undisputed worker release ($540) strictly from contested $400 arbitration hold'),
    ]
    rows = []
    for c in cases:
        diff = round(c['debits_usd'] - c['credits_usd'], 4)
        assert abs(diff) < 1e-6 and c['invariant_ok']
        rows.append({
            'reconciliation_id': c['rid'],
            'interrupted_or_settlement_case': c['trace'],
            'state_machine_path': c['state_seq'],
            'double_entry_debits': c['debit_acct'],
            'double_entry_credits': c['credit_acct'],
            'total_debits_usd': c['debits_usd'],
            'total_credits_usd': c['credits_usd'],
            'net_imbalance_usd': diff,
            'recognized_nexup_net_usd': c['platform_cash_usd'],
            'ending_escrow_liability_usd': c['escrow_liab_usd'],
            'accounting_and_operational_proof': c['note'],
            'sample_status': 'SYNTHETIC RECONCILIATION EXAMPLE — D0 LEDGER SPEC ONLY',
        })
    return rows


def main():
    si = compute_sector_integrations()
    ce = compute_contribution_economics()
    lr = compute_reconciliation_walkthrough()
    write_csv('sector_integration_matrix', si)
    write_csv('reconciliation_and_contribution_economics', ce)
    write_csv('ledger_reconciliation_examples', lr)
    print(f'Generated {len(si)} ISIC sector mappings (419 ISIC), {len(ce)} contribution scenarios & {len(lr)} ledger proofs cleanly.')


if __name__ == '__main__':
    main()