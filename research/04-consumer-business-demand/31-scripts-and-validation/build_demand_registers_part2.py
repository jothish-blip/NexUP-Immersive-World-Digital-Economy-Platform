#!/usr/bin/env python3
"""
Builds Part 2 of Phase 04 authoritative CSV datasets (29 normalized registers)
including WTP, retention, ecosystem A/B/C/D comparison, 17 regions + stratified countries
from Phase 02 217-economy dataset, India 17 segments, devices, accessibility,
28 public feedback items, non-user/negative evidence, 5-axis D0-D8 maturity,
105-case 20-dimension assessment & sensitivity prioritization, instruments, experiments,
60-question / 33-Phase01 question traceability, and freshness register.
"""
import csv
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
REPO_ROOT = os.path.abspath(os.path.join(ROOT, '..', '..'))
SCRATCH = '/Users/jothish/.gemini/antigravity/brain/57d0e072-cf67-442c-9923-ed440267985d/scratch'
DATASETS = os.path.join(ROOT, '28-datasets')
os.makedirs(DATASETS, exist_ok=True)


def write_csv(name, headers, rows):
    path = os.path.join(DATASETS, name)
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)
    print(f"  {name}: {len(rows)} rows")


print("Building Part 2 Phase 04 datasets...")

# 24. existing-expenditure-register.csv
exp_headers = ['exp_id','segment','currency','original_amount','period','geography','product_or_category','buyer','provider','payment_status','source_anchor','accessed','applicability','limitations','confidence']
exp_rows = [
    ['EXPND-01','Individual consumers (India rural)','INR','4122 (MPCE); ~42 (1.02% entertainment)','Monthly per capita','India (Rural)','Household consumption / Entertainment','Rural households','Retail / telecom / entertainment','Verified official spend','MoSPI HCES 2023-24 (Report 592)','2026-12-22','Hard discretionary ceiling for rural consumer subscriptions','Entertainment excl. telco recharge bundled in misc services','High'],
    ['EXPND-02','Individual consumers (India urban)','INR','6996 (MPCE); ~119 (1.70% entertainment)','Monthly per capita','India (Urban)','Household consumption / Entertainment','Urban households','Retail / OTT / entertainment','Verified official spend','MoSPI HCES 2023-24 (Report 592)','2026-12-22','Sets urban India consumer discretionary anchor','Per capita across all ages','High'],
    ['EXPND-03','Mobile telecom consumers (India)','INR','190.34','Monthly blended ARPU','India (Pan-India)','Wireless mobile + 29.38 GB/mo data','1,319M wireless subs','Jio / Airtel / Vi / BSNL','Verified regulatory filing','TRAI Performance Indicators Q.E. Sep 2026','2026-12-22','Shows real monthly data budget baseline','Blended across M2M & consumer SIMs','High'],
    ['EXPND-04','Digital consumers (US households)','USD','219 (actual itemized) vs 86 (guessed)','Monthly','United States','Consumer digital subscriptions','US households (n=1,000)','Various subscription providers','Verified self-reported audit','C+R Research 2022','2026-12-22','Illustrates subscription fatigue & 74% forgetting charges','2022 US recall sample','High'],
    ['EXPND-05','Social/gaming hosts','USD','3.99 / 7.99 / 29.99','Monthly','Global (USD)','Minecraft Realms (Core/Plus/Pro)','Gamers / friend groups','Microsoft / Mojang','Published active price','Shockbyte / Minecraft 2026','2026-12-23','Direct benchmark for private persistent space hosting','Non-game adults lack similar habit','High'],
    ['EXPND-06','Community / chat power users','USD','2.99 / 9.99 (or 29.99/99.99 yr)','Monthly / Annual','Global (USD)','Discord Nitro Basic / Full','Community members','Discord','Published active price','Discord official 2026','2026-12-23','Shows non-speculative identity/upload enhancement pricing','Small minority of 200M+ MAU convert','High'],
    ['EXPND-07','Virtual property residents (SL)','USD','4.00 to 166.00 (Mainland); 199.00 (Private Region + 349 setup)','Monthly (+ one-time setup)','Global (USD)','Second Life persistent land tier','Second Life residents & estates','Linden Lab','Published active price (Nov 2026)','Second Life Official Pricing','2026-12-23','Utility-backed space rental baseline','Aging niche (~35k-45k CCU)','High'],
    ['EXPND-08','Remote teams (virtual office)','USD','12.00 annual / 15.00 monthly per member','Per user / month','Global (USD)','Gather 2.0 (ended permanent free tier Sep 2025)','Remote companies','Gather','Published active price','Batch B C58 Gather','2026-12-22','Tests B2B willingness to pay vs dual-app Slack churn','Ended permanent free tier -> reduced casual adoption','High'],
    ['EXPND-09','Independent 3D / SaaS creators','USD','2310/yr (Unity Pro) | 1850/yr (UE >$10M non-game) | 528/yr (GMetri Pro)','Annual / Monthly','Global / India','3D creation & engine seats','Developers / Studios / Designers','Unity / Epic / GMetri','Published active price','Batches C & Wave 1-3','2026-12-22','Shows high pro tool WTP alongside free Godot/Blender ceiling','Nontechnical creators refuse $500-$2,300/yr tools','High'],
    ['EXPND-10','Schools / Universities','USD','36/user/yr (Minecraft Edu commercial) | 5000+/yr (Labster starting)','Annual','Global (USD)','Educational simulations & sandbox','Schools & Universities','Microsoft / Labster','Published institutional price','Batches A & Phase 03 X07','2026-12-22','Institutional budget levels','Discounted academic K-12 tiers lower than $36 commercial','High'],
    ['EXPND-11','Professional networking / recruiting','USD','39.99-89.99/mo (Career/All) | 119.99-159.99/mo (Sales Nav) | ~140-170/mo (Recruiter Lite)','Monthly','Global (USD)','LinkedIn Premium / Sales / Recruiter','Professionals & Recruiters','Microsoft / LinkedIn','Published active price ($2B+ Premium rev)','Batch D C123 LinkedIn','2026-12-22','Demonstrates verified B2B career/lead WTP','LinkedIn owns near-monopoly professional graph','High'],
    ['EXPND-12','XR Hardware (Global vs India)','USD / INR','Quest 3S $299.99; Quest 3 ₹53k-₹65k India import; Galaxy XR $1,799.99; Vision Pro $3,499','One-time hardware','US / Global / India','Standalone XR / MR headsets','Consumers & Enterprise','Meta / Samsung / Apple','Published retail + India import listings','Batch H S67-S69; Batch D C146/148/150','2026-12-22','Quest 3 in India equals ~3x average urban monthly salary','Excludes PC/GPU required for high-end PCVR','High'],
    ['EXPND-13','E-commerce returns loss (Comparator)','USD','849.9 billion (15.8% all-channel; 19.3% online)','Annual (2025)','United States','Retail merchandise returns','US Retailers & Consumers','Logistics / Reverse Supply Chain','Industry survey estimate','NRF / Happy Returns 2025','2026-12-23','Massive existing pain pool motivating fit/dimension tools','Total US macro retail pool — NOT addressable NexUP TAM','High'],
    ['EXPND-14','India UPI digital payments','INR','~314 lakh crore (~$3.8T) across >241.6B txns (~₹1,300 ATS)','FY 2025-26','India','Digital instant payments','Indian consumers & merchants','NPCI / 703 live banks','Official switch settlement','NPCI FY25-26 Statistics','2026-12-22','Proves zero payment-rail barrier for micro-txns','P2P & utility bills dominate; does NOT prove app WTP','High'],
]
write_csv('existing-expenditure-register.csv', exp_headers, exp_rows)

# 25. comparable-purchase-evidence.csv
cpe_headers = ['comp_purchase_id','organization_or_buyer','provider','currency','amount','period','geography','category','payment_status','source_anchor','limitations_for_nexup']
cpe_rows = [
    ['CPE-01','Global players / families','Roblox (FY2025 10-K)','USD','6788000000 bookings (127M DAU; 36.7M Q4 MUPs)','FY2025','Global','UGC virtual platform & IAP','Verified audited consolidated revenue/bookings (GAAP loss $1.07B)','Batch E SEC 10-K','Multi-product youth gaming; loss shows massive infra/safety cost'],
    ['CPE-02','Residents & creators','Second Life / Linden Lab','USD','~650000000 user-to-user transaction economy','Annual (2025 est.)','Global','Persistent virtual world & property','Operator-disclosed transaction volume','Wave 1 GamesBeat / Linden Lab','Aging core niche (~35k-45k CCU); gross != operator net revenue'],
    ['CPE-03','Global clients (71% US)','Upwork (FY2025 10-K)','USD','4028400000 GSV / 787800000 revenue (785k active clients)','FY2025','Global','Remote freelance marketplace','Verified audited SEC 10-K (18.7% take rate)','Wave 1 Upwork 10-K','Conventional 2D bidding marketplace; not immersive world'],
    ['CPE-04','Global SMB/consumer buyers','Fiverr (FY2025 20-F)','USD','430900000 revenue (3.1M buyers -13.6% YoY; $342/buyer)','FY2025','Global','Packaged gig marketplace','Verified Form 20-F (27.7% take rate)','Batch D C121 Fiverr','Shrinking buyer count masked by upmarket shift'],
    ['CPE-05','Global freelance buyers','Freelancer Ltd (FY2025 ASX)','AUD','881500000 GMV (-7.1% YoY) / 55300000 revenue','FY2025','Global','Freelance + Escrow.com','Verified ASX audited release (record A$2.2M NPAT)','Batch D C124 Freelancer','Escrow.com drove growth while freelance GMV slipped -2.3%'],
    ['CPE-06','Creators & solo businesses','Meshy (Jul 2026 Series B)','USD','>100000000 ARR (>15M users; ~$400M Series B at $1.5B val)','2026','Global','AI 3D mesh generation SaaS','Reported ARR at Series B financing','Batch C C184 Meshy','Strong creation WTP; RevenueCat flags faster churn on AI SaaS'],
    ['CPE-07','Fortnite players & Epic','Epic UEFN / Creative','USD','352000000 payouts (CY24); >1000000000 cumulative (Jun 26)','2024-2026','Global','Creator island engagement payouts','First-party annual review','Wave 1 & 3 Fortnite','81.6% of 70k creators earned <$100/yr'],
    ['CPE-08','Ofgem (UK Regulator)','MX Reality','GBP','600000','2023-2025','United Kingdom','Regulated substation & gas VR training','Public procurement contract award','Wave 2 Contracts Finder','Bespoke regulatory safety contract; not general consumer demand'],
    ['CPE-09','Swansea University','VR Curriculum Supplier','GBP','750000','2023','United Kingdom','Seven bespoke VR learning modules','Public procurement notice','Phase 02 UK1 / BX02','One-off curriculum award; renewal & outcomes unverified'],
    ['CPE-10','Enterprise & institutional XR buyers','ENGAGE XR (FY2025 & Liquidation)','EUR','1900000 FY25 rev (-43% YoY; €2.8M EBITDA loss)','FY2025 -> Sep 2026 liquid.','Ireland / US','Enterprise & edu VR platform','AIM regulatory filings & court liquidation','Batch B C62 ENGAGE XR','Proves non-renewal by single major customer can fatally collapse standalone edu/enterprise VR'],
    ['CPE-11','Global consumers & enterprise','Meta Reality Labs (FY2025 10-K)','USD','2210000000 revenue vs 19193000000 operating loss','FY2025','Global','VR/AR hardware & Horizon','Audited SEC 10-K segment','Batch D C148 / Batch E','Massive hardware subsidy & multi-billion burn despite Quest scale'],
    ['CPE-12','Concert/venue ticket buyers','Live Nation / Ticketmaster (FY2025)','USD','3100000000 Ticketmaster rev (346M fee tickets)','FY2025','US / Global','Live event primary/secondary ticketing','Audited parent disclosure','Batch D C128 Ticketmaster','DOJ March 2026 settlement capped fees at 15% at owned amphitheaters'],
    ['CPE-13','Travelers & hosts','Airbnb (FY2025 10-K)','USD','12200000000 rev / 91300000000 GBV (533M bookings)','FY2025','Global','Stays & Experiences booking','Audited SEC 10-K (15.5% host-only fee)','Batch D C130 Airbnb','Proves two-sided spatial stay liquidity in 2D web/mobile'],
    ['CPE-14','Language learners','Preply (Jan 2026 Series D)','USD','150000000 Series D ($1.2B valuation; EBITDA positive)','2026','Global','1:1 live online tutoring','Funding announcement citing EBITDA positivity','Batch D C181 Preply','33%->18% sliding tutor commission; ordinary 2D video succeeds'],
]
write_csv('comparable-purchase-evidence.csv', cpe_headers, cpe_rows)

# 26. willingness-to-pay-register.csv
wtp_headers = ['wtp_id','segment','comparable_spend_level','existing_free_alternatives','reasons_to_pay','reasons_to_refuse_payment','pricing_sensitivity','nexup_wtp_status','future_pricing_test_method']
wtp_rows = [
    ['WTP-01','Individual consumers (Global High-Income)','Moderate ($3-$15/mo gaming/Discord/SVOD; $86-$219/mo total subs)','YouTube, Instagram, free Roblox/VRChat, Shopify web','Curated private social storage/hosting, clear high-ticket purchase confidence, ad-free hobby clubs','41-43% SVOD churn; 85% reject brand worlds; zero paywall tolerance for shopping','High (free baseline expected)','UNKNOWN (D0)','DCE / CBC + Van Westendorp after qualitative wave'],
    ['WTP-02','Individual consumers (India / LMICs)','Very Low (~₹42/mo rural / ~₹119/mo urban entertainment MPCE; 71% OTT bundled)','YouTube, Instagram, WhatsApp, Jio-bundled OTT, UPI QR free','Exam/career-linked skilling (only if credible!), ₹5-₹49 micro-sachets, ad-free utility','Subscription fatigue, auto-pay/UPI fraud fear, ₹190.34 total telecom ceiling','Extreme (sachet / telco-bundle sensitive)','UNKNOWN (D0)','Separate INR sachet Gabor-Granger + UPI pilot'],
    ['WTP-03','Small Businesses & Micro-Merchants','Very Low upfront; pays transaction commission only after verified sale','WhatsApp Business, Google Maps, Instagram, marketplace listings','Lower COD RTO (30-37%+), zero-effort automated 3D/photo cards converting buyers','Fixed monthly rent for empty virtual storefronts; zero staff to update catalogs','Very High on fixed SaaS; Moderate on CPA/commission','UNKNOWN (D0)','Commission vs flat-fee field comparison (EXP-13)'],
    ['WTP-04','Mid-Market & National Retailers (E-Com / Real Estate / Venues)','Moderate-High ($100-$5,000+/mo SaaS or project fees for 3D/AR/Matterport/3DDV)','Standard 2D Shopify/Magento, static photos, AI model galleries','Documented conversion lift & 20-27% return drop on furniture/eyewear/real estate','Slow Core Web Vitals, high 3D SKU build cost, low mall traffic','Moderate (ROI payback driven)','UNKNOWN (D0)','ROI-calibrated B2B paid pilot (EXP-11)'],
    ['WTP-05','Industrial & Safety Enterprises','High ($10k-$600k+ institutional contracts where downtime/injury costly)','Siemens, Omniverse, LMS, physical training yards','Verified safety incident/travel reduction across >=3,000 workers, CAD clash detection','Pilot purgatory, per-seat pricing on shared headsets, CISO/GDPR blocks, vendor insolvency','Low on proven EHS ROI; High on unproven pilots','UNKNOWN (D0)','Enterprise buying-committee DCE & RFP discovery'],
    ['WTP-06','Universities & Vocational Institutes','Selective Annual ($5k+/yr Labster; £12k-£750k UK tenders)','PhET free sims, YouTube, physical labs, LMS','Solving scarce cadaver/wet/high-voltage lab access safely','Broken headset fleets, faculty prep time, vendor collapse (ENGAGE XR)','High (multi-year grant/budget caps)','UNKNOWN (D0)','Institutional tender & annual opex Gabor-Granger'],
    ['WTP-07','K-12 Schools','Near-Zero per-seat personal; tiny district budget (~$0-$36/user/yr)','Google Classroom, PhET, YouTube, textbooks','Only if Chromebook browser-native, curriculum-aligned & near-zero cost','Zero hardware/IT budgets; parent opt-outs; student cybersickness','Extreme','UNKNOWN (D0)','District procurement interviews (Group 12)'],
    ['WTP-08','Creators & Developers','Pays selectively for fast drafting (Meshy ARR) & pro engines; expects free entry','Blender (MIT/GPL), Godot (MIT), Three.js, Roblox Studio, UEFN','10x faster drafting, 80-88% take-home splits, wide paying buyer audience','Retroactive fee changes (Unity), 47% mobile store+world fee stacking, uncompensated discovery','High on base tools; tolerates rev-share on realized sales','UNKNOWN (D0)','Creator take-rate DCE (EXP-10 / Phase 05)'],
    ['WTP-09','Workers & Freelancers','Zero upfront subscription willingness; tolerates 10-18% commission ONLY if buyers exist','Upwork (18.7%), Freelancer (10%), LinkedIn Free, direct WhatsApp/UPI','Verified paying clients, Escrow.com-grade payment protection, fair dispute resolution','Upfront fees, uncompensated idle shifts, predatory "pay-to-bid" schemes','Extreme against upfront fees','UNKNOWN (D0)','Phase 05 worker settlement & take-home test'],
    ['WTP-10','Event Organizers & Property Operators','Pays per active booking/event ($12-$199/mo hosting or 40% event split)','Zoom Events, Cvent, Ticketmaster, Discord','Elastic pay-per-event venues or persistent studio utility with portable backups','Paying dead monthly rent on empty rooms or speculative land collapse (-89%/-95%)','High against idle fixed rent','UNKNOWN (D0)','Elastic usage vs fixed tier test (EXP-13)'],
]
write_csv('willingness-to-pay-register.csv', wtp_headers, wtp_rows)

# 27. pricing-model-evidence.csv (all 13 models from Section 20)
pm_headers = ['model_id','payment_model','real_world_comparators','documented_pricing_benchmarks','segments_accepting','segments_rejecting','key_commercial_risk_or_failure_mode']
pm_rows = [
    ['PM-01','Free ad-free baseline utility access','YouTube free, Shopify web storefronts, Google Maps, Roblox free entry','Free ($0) core access','All consumers, students, prospects','Operator bears compute/moderation burn (Rec Room lesson)','Must cover free-tier infra via converted payers or B2B without hurting UX'],
    ['PM-02','Optional consumer subscription','Discord Nitro ($2.99/$9.99), Roblox Plus ($4.99), Realms ($3.99-$29.99)','USD $2.99-$12.99/mo US; ₹5-₹49 sachets India','Active social/gaming/creator regulars','Non-gamers, India rural consumers, casual browsers','Deloitte 41-43% SVOD churn; RevenueCat 55% 3-day Day-0 trial cancellation'],
    ['PM-03','Business SaaS subscription','Gather 2.0 ($12-$15/seat/mo), GMetri ($44-$49/mo), Calendly ($10-$24/mo)','USD $12-$199/mo depending on seats/features','Active design studios, trainers, B2B teams','Micro-retailers (99.4% India MSME), seasonal hosts','Churn fast if empty traffic (American Apparel / Gather post-free tier)'],
    ['PM-04','Per-session / pay-per-use fee','Cloud GPU rendering, iTwin credits (Bentley), pay-per-exam','Usage credits / per-event pass','Episodic event hosts, seasonal campaigns','Daily casual users, continuous learners','Unpredictable billing scares budget-capped institutions'],
    ['PM-05','Per-user / per-seat enterprise fee','Unity Pro ($2,310/yr), LinkedIn Sales Nav ($120-$160/mo), Minecraft Edu ($36/yr)','USD $36-$2,310/seat/yr','Dedicated daily workstation/CAD/sales users','Shift-worker XR headsets (Gartner rigid-licensing failure!)','Blocks shared-headset factory/school deployments unless concurrent/floating'],
    ['PM-06','Physical commerce transaction commission','Amazon referral, Shopify Payments, TikTok Shop','2%-15% merchant commission','Micro-merchants preferring pay-on-success','High-volume omnichannel retailers protecting thin margins','Disintermediation ("showrooming" in 3D then buying direct) & return clawbacks'],
    ['PM-07','Booking / reservation commission','Airbnb (15.5% host-only), Booking.com (10-25%, avg 15%), Ticketmaster (~15% amphitheater cap)','10%-20% commission on confirmed booking','Hotels, tours, event promoters needing incremental demand','Venues with full organic demand; DOJ antitrust scrutiny on exclusives','Drip-fee customer anger & stale availability causing double-bookings'],
    ['PM-08','Creator marketplace commission','Fab (12% fee / 88% creator), Freelancer (10%), Upwork (18.7% avg), Fiverr (27.7% blended)','10%-30% marketplace fee (note Meta/Apple store fees stack to 30-47.5%!)','Pro asset/app sellers with high net take-home','Indie creators squeezed by stacked 47%+ store+world fees','High fees drive off-platform Gumroad/Booth/direct UPI deals (VRChat pattern)'],
    ['PM-09','Commercial hosting / compute pass-through','Second Life ($166-$199/mo regions), AWS/Azure cloud, Minecraft Realms Pro ($29.99)','USD $10-$200+/mo by capacity','Estates, persistent brand/university campuses, event hosts','Low-margin SMBs during off-peak empty periods','Idle always-on server burn vs serverless auto-sleep'],
    ['PM-10','Digital property usage / lease rights (non-speculative)','Second Life Mainland ($4-$166/mo), SL Estates','$4-$199/mo utility space tiers (zero resale promise)','Dedicated community clubs, persistent labs, studios','Mainstream non-gamers; speculators post-2022 crash','Abandoned ghost parcels if maintenance unpaid; shutdown wipeout distrust'],
    ['PM-11','Institutional annual licensing','Labster ($5,000+/yr starting), VictoryXR, University library SaaS','USD $3,000-$50,000+/yr per department','Universities, medical/vocational colleges, defense','K-12 public schools without capex/IT budgets','Single big client non-renewal risk (ENGAGE XR Sept 2026 liquidation!)'],
    ['PM-12','Enterprise custom contracts & SLAs','Ofgem (£600k), Swansea (£750k), Siemens Xcelerator, Omniverse Enterprise','USD/GBP $50k-$1M+ multi-year/tender awards','Industrial manufacturers, utilities, defense, major developers','SMBs and rapid self-serve SaaS buyers','12-18 month sales cycles & heavy custom engineering services dilution'],
    ['PM-13','Professional implementation services','Obsess / Emperia / agency custom virtual builds','Project fees ($15k-$250k+ historical brand builds)','Luxury brands, real estate launches lacking internal 3D staff','Scale-stage software margins','Agency-heavy revenue collapses when one-off brand hype fades'],
]
write_csv('pricing-model-evidence.csv', pm_headers, pm_rows)

# 28. retention-evidence-register.csv (Views 31 & 32 combined cleanly)
ret_headers = ['retention_id','domain_or_platform','metric_definition_and_unit','measured_benchmark','appropriate_nexup_activity_metric','post_novelty_behavior','source_anchor','limitations']
ret_rows = [
    ['RET-01','Mobile Games (GameAnalytics All Live)','D1 / D7 / D30 Cohort Retention','Median D1 ~22-26%, D7 ~3.4-4%, D30 ~0.7-0.8%; Top 25% D30 ~1.6-1.8%; Top 1% D30 ~13-15%','Opt-in social/gaming experiences only (NEVER use for shopping/real estate)','Steep hyperbolic decay after Day 1 without strong core loop','Batch E GameAnalytics 2024-26','Includes unoptimized hyper-casual titles lowering medians'],
    ['RET-02','Mobile Games (Paid UA Healthy Targets)','D1 / D7 / D30 Cohort Retention','Healthy targets: D1 35-40%, D7 18-22%, D30 8-10%','Benchmark for consumer entertainment worlds','Below ~3% D30 indicates broken core loop','Batch E AppAgent 2025-26','Industry heuristic target, not raw empirical census'],
    ['RET-03','Subscription Apps (RevenueCat 75k-115k+)','Trial cancel Day 0; 12-mo annual retention','55% of 3-day trials cancel Day 0; 12-mo retention 30.7% (traditional) vs 21.1% (AI apps — 30% faster churn!)','Optional subscriptions & AI NexEngine creator tiers','Extreme AI "try-and-discard" novelty decay','Wave 2 RevenueCat 2025-26','Mobile store subscriptions only'],
    ['RET-04','Consumer SVOD (Deloitte US n=3,518-3,595)','6-month paid cancellation & churn-and-return','41-43% overall 6-mo churn (2026); 57% Gen Z; 27% churn-and-return','Seasonal consumer passes & event tiers','Episodic subscription hopping around specific content drops','Batch E Deloitte 2025-26','US consumer media self-report'],
    ['RET-05','Roblox (FY2025 10-K)','DAU / Hours engaged / Q4 MUPs','127M avg DAU (Q4 144M), 2.7 hrs/DAU/day, 36.7M Q4 MUPs (+94% YoY)','Youth-led social & game UGC ecosystem','Sustained by massive friend graph & constant creator updates','Batch E Roblox 10-K','Multi-title platform; individual worlds churn fast'],
    ['RET-06','VRChat (Steam client only)','Concurrent users (CCU) & peak','79,593 all-time Steam peak (Feb 15, 2026); ~55k-69k monthly highs','Community social club & affinity hangouts','Maintained by desktop accessibility + curated friend-plus circles','Batch E SteamDB Feb 2026','Excludes Quest/standalone users; desktop helps stability'],
    ['RET-07','Second Life','Daily CCU & estimated MAU/tenure','~33k-38k daily median CCU (~48.8k peak Mar 2026); >14 yr avg tenure; ~1.15-1.45M est. MAU','Persistent resident life, creator estates & specialized clubs','Dedicated older core (>25/44+) stays despite tiny newcomer conversion','Batch E & Wave 1 SL','Community-tracked CCU inflated by idle/club bots'],
    ['RET-08','MOOCs / Online Education (Harvard/MIT edX)','6-year course completion & Year-1+ return','Vast majority fail to complete or return after Year 1 across 6 years','Cohort completion, delayed transfer score & repeat enrolled modules (NEVER DAU!)','Initial signup curiosity collapses rapidly without cohort/accreditation structure','Batch E Reich & Ruipérez-Valiente 2019','Pre-2020 edX data; exact % omitted pending PDF check'],
    ['RET-09','E-Commerce & DTC Verticals','365-day Repeat Purchase Rate (RPR)','General avg 15-30%; Furniture/Home 15-25%; Electronics 10-20%; Apparel 20-30%','Confident non-returned orders & repeat purchase at next natural occasion','>75% of repeat reorders occur within 90 days in consumable verticals; furniture multi-year','Batch E Shopify/Klaviyo blogs','Secondary vendor summaries; low-frequency furniture relies on AOV/returns, not DAU'],
    ['RET-10','Meta Quest Hardware (Youth & Adults)','Ownership vs usage frequency','US Teens (Piper Sandler Sp25): 31% own, ~60% seldom use, 4% daily; UK Adults (Ofcom 2026): 6% VR game','Browser/mobile parity mandatory — NEVER tie NexUP retention to VR HMD daily wear','Severe hardware shelfware effect once initial novelty fades','Batch E Ofcom/Pew/Piper Sandler','US teen & UK adult panels; Quest 3 retention higher per Meta self-report'],
    ['RET-11','Telehealth Post-COVID (US Commercial Claims)','Share of total medical claim lines','Stabilized at 4.7%-5.2% (2024-25), 62-68% behavioral health','Repeat appointment completion & clinical resolution','Forced pandemic trial reverted back to physical visits except behavioral/follow-up','Wave 2 FAIR Health / Trilliant','US commercial insurance scope'],
]
write_csv('retention-evidence-register.csv', ret_headers, ret_rows)

# 29. abandonment-reason-register.csv
abn_headers = ['abandon_id','actor_type','abandonment_trigger','documented_platform_or_study_examples','temporary_or_structural','preventability_via_product_design','evidence_source']
abn_rows = [
    ['ABN-01','Platform Operator / Market','Unsustainable operating, compute & moderation burn exceeding revenue','Rec Room (June 1, 2026 shutdown despite >150M players); Reality Labs ($19.19B FY25 loss)','Structural economic physics','High if serverless/on-demand room architecture + monetization precedes scale','Batch E Rec Room / Meta 10-K'],
    ['ABN-02','Platform / Enterprise Pivot','Corporate reprioritization or customer concentration killing service','Meta Workrooms (Feb 16, 2026 EOL); ENGAGE XR (Sep 2026 liquidation); AltspaceVR (2023); Hubs (2024); Spatial consumer (Jul 2026)','Structural vendor risk','Moderate (open export standards reduce user lock-in fear)','Batches A/B/E'],
    ['ABN-03','Consumer (Hardware/Body)','Headset weight, facial pressure, battery/update chores & cybersickness','60-95% HMD sickness, 5-15.6% dropout; Piper Sandler 60% teen owners seldom use; F01-F04','Structural human ergonomics','High via browser/mobile/desktop-first access (never mandate HMDs)','Saredakis 2020; Batch E F01-04'],
    ['ABN-04','Consumer (Empty World)','Arrival in deserted malls, empty lobbies, or ghost land plots after friends/hype leave','Decentraland F10; Horizon VR F07; American Apparel Second Life; Walmart Land','Structural social cold-start','High if single-user/dyad utilities anchor value before crowd arrives','Phase 03 S24; Batch E F07/F10'],
    ['ABN-05','Consumer (Safety & Privacy)','Embodied VR harassment, underage lobby flooding, biometric/age-check distrust & privacy fatigue','Freeman 2022 CSCW; VRChat Steam Mixed reviews F26; Roblox Age Check F22; Choi 2018','Structural social/privacy risk','Moderate-High via private-by-default rooms, zero stored biometrics, adult/minor split','Batch E F22/F26/F28'],
    ['ABN-06','Consumer / Worker (Friction & 2D Superiority)','Dual-app overhead alongside Slack/Teams/WhatsApp, slow 3D load, surveillance ("panopticon") anxiety','Gather vs Slack F12; Hacker News F13; Zoom audio preference F14; mobile thermal throttling','Structural UX speed tax','High ONLY when restricting 3D to workflows where spatial view beats 2D','Batch E F12-F14; Batch H §3.4'],
    ['ABN-07','Business / Merchant','High 3D catalog cost, buggy apparel physics, low incremental ROAS, Zillow/platform gatekeeping','Apparel SMBs deleting VTO widgets (F16); Zillow removing Matterport Oct 2025; Walmart Land closure','Structural business ROI filter','Moderate via lightweight AI/WebGL embeds inside merchant checkout','Batch B C91; Batch E F16; Wave 1'],
    ['ABN-08','Creator / Developer','Retroactive fee shocks, abrupt payout exclusions, anti-AI governance revolt, discovery starvation','Unity Runtime Fee trust break (F25); UEFN Nov 2025 cutoff (F24); VRChat Oct 2026 review bomb (F21)','Governance / trust rupture','Very High via transparent immutable fee rules, open export & genuine creator governance','Batches C/E F21-F25'],
]
write_csv('abandonment-reason-register.csv', abn_headers, abn_rows)

# 30. ecosystem-demand-hypotheses.csv (All 10 Phase 02 H1-H10 + 12 proposed benefits + 7 counterarguments!)
with open(os.path.join(REPO_ROOT, 'research/02-global-industry-application-discovery/23-datasets/ecosystem-value-hypotheses.csv'), encoding='utf-8') as f:
    h_rows = list(csv.DictReader(f))
eco_headers = ['item_id','item_type','topic_or_mechanism','proposition','strongest_supporting_precedent','strongest_counterargument_or_evidence','requires_single_persistent_world_D','achievable_via_connected_apps_C_or_A','phase04_verdict','test_experiment']
eco_out = []
h_eval = {
    'H1': ('Single sign-on & portable profile reduce repetitive onboarding','A/C (OAuth/Passkeys) solve login without forcing one avatar across clinic and game','No — cross-context avatar leaks privacy (P15)!','Yes (Approach A/C)','C beats D (context-isolated aliases > forced unified persona)','EXP-05 / EXP-16'),
    'H2': ('Friend list continuity lifts group attendance across activities','Discord/Roblox social graph drives co-play','Unwanted contact follows users across contexts; 85% reject brand mingling','No — opt-in invites work in C','Yes (Approach C)','Conditional C/D (strict opt-in invitations required)','EXP-02 / EXP-05'),
    'H3': ('Persistent rented studios/rooms reduce friction for recurring teams','Minecraft Realms ($7.99), Second Life estates ($650M), saved CAD rooms','Empty rooms burn hosting cost & feel abandoned; Workrooms/Gather attrition','Only for active multi-week builds/clubs','Mostly yes (saved C checkpoint or Realms-style room)','Conditional C/B (on-demand waking spaces > always-on rent)','EXP-06'),
    'H4': ('Walkable shared streets drive organic store discovery','Physical malls/high streets (historical analogy)','Virtual walking loses high-intent shoppers; search/links beat walking; deserted SL/Decentraland stores','Claimed ONLY by D — yet empirically WEAKEST','No (Approach A search + C cross-links outperform walking!)','CHALLENGED — do not gate high-intent flows behind walking','EXP-09'),
    'H5': ('Shared creator library & tools cut authoring cost across experiences','Epic Fab (88/12), Roblox UGC, Blender/glTF libraries','Conversion/QA/cleanup labor across incompatible scenes often erases savings','No — asset registry works across apps','Yes (Approach C common registry)','STRENGTHENED for Approach C (shared NexEngine asset registry)','EXP-10'),
    'H6': ('Co-located complementary firms bundle product + design + install','IKEA + TaskRabbit, Shopify + app partners','Providers fear disintermediation, platform dependency (Zillow/Matterport) & lead fees','No — direct partner API handoffs work better','Yes (Approach C partner handoffs)','CHALLENGED for D; Plausible via C API handoffs','EXP-05'),
    'H7': ('Unified skill portfolio & escrow labor exchange create work liquidity','Upwork ($4.03B GSV), LinkedIn ($19.8B), Fiverr','Ratings travel badly; thin local demand leaves idle shifts; BLS/Upwork work thrives in 2D','No — Upwork/LinkedIn prove 2D suffices','Yes (Approach A/C)','CHALLENGED for D; Defer full net-pay test to Phase 05','EXP-07'),
    'H8': ('Unified checkout, receipts & dispute queue across experiences','Stripe/Shopify Pay, NPCI UPI, Escrow.com (Freelancer)','Cross-firm refund confusion if platform obscures merchant accountability','No — hosted checkout + shared order ID works in A/C','Yes (Approach A/C)','STRENGTHENED for shared ledger (Approach C/A), NOT 3D world','EXP-05 / Phase 13'),
    'H9': ('Shared identity, voice, asset CDN & room runtime lower per-app fixed cost','Roblox Cloud, PlayCanvas/Unity Multiplayer Services','Always-on persistent world compute + moderation sank Rec Room & costs Roblox $1.15B/yr','No — on-demand shared cloud backend works in C','Yes (Approach C shared backend)','Approach C shared infra beats always-on D on low-occupancy unit cost','Phase 06 / 10'),
    'H10': ('Resumable project/learning progress across visits saves setup time','Saved Notion/Figma docs, Labster state, Blender files','Stale permissions or obsolete state can teach wrong lab steps (H10 Phase 02)','No — cloud checkpoints work in B/C','Yes (Approach B/C)','STRENGTHENED for saved checkpoints (B/C), conditional on version resets','EXP-04'),
}
for r in h_rows:
    hid = r['id']
    ev = h_eval[hid]
    eco_out.append([hid, 'Phase 02 Hypothesis', r['mechanism'], f"Compare {r['A_conventional']} vs {r['B_standalone']} vs {r['C_connected']} vs {r['D_persistent']}", ev[0], ev[1], ev[2], ev[3], ev[4], ev[5]])

# Add the 12 explicit Section 22 benefits & 7 counterarguments cleanly
sec22_items = [
    ['BEN-01','Section 22 Benefit (1/12)','Single unified identity','Reduces signup friction across multiple tools','SSO/OAuth (Google/Apple/UPI)','People separate personal/gaming/clinic/work identities; tracking fatigue (Choi 2018)','No','Yes (A/C SSO + context aliases)','Conditionally useful ONLY with strict compartmentalized aliases','EXP-05'],
    ['BEN-02','Section 22 Benefit (2/12)','Single avatar across environments','Expressive continuity & customization pride (ZEPETO/VRChat)','ZEPETO 20M MAU, VRChat','B2B meetings trigger self-consciousness & reject cartoon avatars (P15); non-gamers dislike avatars','No','Yes (optional per-app skin in C)','REJECT mandatory single avatar; make avatars optional & context-specific','EXP-05 / EXP-16'],
    ['BEN-03','Section 22 Benefit (3/12)','Single social network across activities','Turns acquaintances into co-shoppers/co-learners','Discord/Roblox social invites','Users explicitly do NOT want coworkers & family seeing casual/gaming activity','No','Yes (C opt-in group invites)','C opt-in circle sharing strictly safer than D global visibility','EXP-02'],
    ['BEN-04','Section 22 Benefit (4/12)','Portable personal belongings across experiences','Assets/wearables/notes retain value across contexts','Minecraft Marketplace, Roblox avatar items','Cross-game balance/aesthetic breaks; Ready Player Me shutdown 2026 shows portability risk','No','Yes (C open glTF/USD locker)','Moderate value in C open-format asset inventory','EXP-05'],
    ['BEN-05','Section 22 Benefit (5/12)','Shared payment & dispute infrastructure','1-click trusted checkout & unified refunds','Shopify Pay, UPI, Escrow.com','Refund/dispute liability between third-party merchants remains complex','No','Yes (A/C shared NexNodes checkout)','HIGH infrastructure value — zero requirement for 3D world UI','Phase 13'],
    ['BEN-06','Section 22 Benefit (6/12)','Shared creator tools (NexEngine)','Learn one toolset to build stores, lessons, games & spaces','Unreal/Unity/Blender/Roblox Studio multi-genre use','Domain needs diverge (medical anatomy != apparel CAD != game physics)','No','Yes (C modular NexEngine SDK)','HIGH value for unified creation engine independent of single world','EXP-10'],
    ['BEN-07','Section 22 Benefit (7/12)','Persistent personal & business spaces','Saved clubrooms, labs, showrooms','Second Life, Minecraft Realms','Always-on empty storefronts decay into ghost towns (American Apparel, Decentraland)','Conditional (only if spatial neighborhood matters)','Mostly yes (C on-demand rooms)','Keep spaces persistent on-demand (C), avoid idle public street sprawl','EXP-06'],
    ['BEN-08','Section 22 Benefit (8/12)','Seamless movement across edu, commerce & social','Combined lifestyle loop (learn -> buy -> hang out)','Roblox (games + events + Shopify 2025)','Context switching via instant browser URL/deep-link is 10x faster than virtual walking','No','Yes (C instant deep-links)','C deep-linking captures 95% of benefit without D movement drag','EXP-05 / EXP-09'],
    ['BEN-09','Section 22 Benefit (9/12)','Organic business discovery while exploring','Serendipitous foot traffic (Second Life / mall analogy)','Physical malls (weak digitally)','Search intent beats virtual strolling; 85% YouGov reject brand world mingling','Only claim unique to D — empirically weakest','No (A search/feeds beat D walking)','WEAK — never rely on virtual street wandering as merchant acquisition engine','EXP-09'],
    ['BEN-10','Section 22 Benefit (10/12)','Multi-activity economy in one platform','Lower friction switching from learning to earning to buying','Super-app precedent (WeChat/Grab in Asia, NOT West)','Super-apps succeed on mobile 2D convenience/UPI, NOT heavy 3D worlds; antitrust/lock-in fear','No','Yes (C linked mobile/web apps)','Mobile-first connected ecosystem (C) far more plausible than single 3D city (D)','EXP-05'],
    ['BEN-11','Section 22 Benefit (11/12)','Carry work & learning progress across visits','Resume interrupted work/training seamlessly','Figma, Notion, LMS checkpoints','Obsolete cached state confuses learners unless versioned cleanly','No','Yes (B/C cloud state)','HIGH utility value cleanly solved by NexNodes cloud state (C)','EXP-04'],
    ['BEN-12','Section 22 Benefit (12/12)','Same communities across different contexts','Club moves seamlessly from discussion to event to build','Discord communities launching co-op games','Only applies to tightly overlapping hobby/alumni groups; pro/personal clash otherwise','Conditional','Yes (C shared group launcher)','Moderate positive for opt-in social clubs only','EXP-05'],
    ['CNT-01','Section 22 Counterargument (1/7)','Identity separation preference','Users strictly separate professional, family, medical & casual identities','LinkedIn vs Instagram vs anonymous Reddit; P15 avatar lit','N/A (supports compartmentalization)','Contradicts unified D persona','Favors C separate profiles','CONFIRMED RISK — enforce isolated context profiles','EXP-16'],
    ['CNT-02','Section 22 Counterargument (2/7)','Preference for simpler specialized apps','People prefer 2-sec single-purpose apps over monolithic bloated super-clients','WhatsApp, Calendly, Web Almanac 2.3MB vs 1-15GB game apps','N/A','Contradicts heavy D client','Favors A/B/C','CONFIRMED RISK — browser-instant modular entry mandatory','EXP-05'],
    ['CNT-03','Section 22 Counterargument (3/7)','Rejection of persistent tracking','Biometric/spatial telemetry across life domains triggers fatigue & GDPR backlash','Choi 2018; AEPD biometric rules; Roblox Age Check F22','N/A','Contradicts unified D tracking','Favors privacy-segmented C/A','CONFIRMED RISK — build guest & strict telemetry minimization','EXP-16'],
    ['CNT-04','Section 22 Counterargument (4/7)','Virtual movement friction','Walking avatars down streets wastes minutes vs clicking a URL/search result','Google Search/Shopify 2-sec checkout; Decentraland desertion','N/A','Directly attacks D world travel','Favors instant links in A/B/C','CONFIRMED RISK — direct deep-link access must bypass travel','EXP-09'],
    ['CNT-05','Section 22 Counterargument (5/7)','Coworker/friend collision','Users do not want bosses/coworkers seeing personal avatars, purchases, or clubs','Hacker News "digital panopticon" rejection F13','N/A','Attacks single-world co-location','Favors isolated workspaces in A/C','CONFIRMED RISK — hard organizational boundaries required','EXP-16'],
    ['CNT-06','Section 22 Counterargument (6/7)','Individual tools suffice without whole world','Users want 3D seat check, IKEA AR, or safety lab without joining a metaverse','3DDV, IKEA Kreativ, Labster, Meshy commercial traction','N/A','Attacks mandatory world wrapper','Favors B/C modular tools','CONFIRMED — lead with standalone utility modules, never force full world','EXP-05'],
    ['CNT-07','Section 22 Counterargument (7/7)','Platform dependency discourages businesses','Merchants & devs refuse building on closed single-operator walled gardens','Zillow dropping Matterport; Spatial consumer exit; Unity fee shock','N/A','Attacks closed D lock-in','Favors open web standards in C','CONFIRMED — open glTF/OpenUSD portability & merchant-owned checkout needed','Phase 08/13'],
]
eco_out.extend(sec22_items)
write_csv('ecosystem-demand-hypotheses.csv', eco_headers, eco_out)

# 31. platform-alternative-comparison.csv (Section 22 Approaches A, B, C, D across ALL 20 criteria)
alt_headers = ['criterion_id','criterion_name','approach_A_conventional','approach_B_standalone_immersive','approach_C_connected_immersive','approach_D_persistent_world','leading_approach_on_criterion','evidence_rationale']
alt_criteria = [
    ['CRIT-01','Convenience','Very High (instant familiar clicks)','High (if WebGL/WebAR link <20MB)','High (shared auth + deep links)','Low-Moderate (world load & walking friction)','A','2D web/mobile wins raw speed & zero-friction habits'],
    ['CRIT-02','Accessibility (Devices & Disabilities)','Very High (WCAG 2.2, 2.3MB web, works on ₹7k Android)','Moderate (needs WebGL fallback; mobile OK if optimized)','Moderate (shared web shell + 2D fallback)','Low (heavy client, RAM/thermal throttle, XAUR gaps)','A','Budget Android DRAM squeeze & screen-reader gaps heavily favor A/C'],
    ['CRIT-03','Setup Time','Seconds (often already logged in)','10-45 seconds (browser 3D load)','15-60 seconds (SSO across tools)','Minutes-Hours (install, account, avatar, tutorial)','A','Every extra minute slashes conversion & triggers Day-0 drop-off'],
    ['CRIT-04','Learning Effort','Near zero (universal UI patterns)','Low (guided camera / pinch-zoom)','Low-Moderate (consistent HUD across modules)','High (3D locomotion, inventory, etiquette, SL weeks)','A','Sweller Cognitive Load & non-gamer friction penalize D'],
    ['CRIT-05','Social Value','High via existing WhatsApp/Discord','Low (isolated single-player viewer)','Moderate-High (opt-in group invites & shared links)','Highest *only* where curated community co-presence thrives','D (conditional) / A (habitual)','D wins on serendipitous club presence; A wins on daily contact'],
    ['CRIT-06','Communication Quality','High for text/docs/2D screen-share','Low (solo view)','High (spatial pointing + voice inside task)','High for embodied/audio nuance; Fatigue risk if webcam/avatar forced','C','Task-focused shared 3D canvas beats both blind calls and noisy public lobbies'],
    ['CRIT-07','Personalization','Moderate (static profiles/recs)','High (room/fit configuration)','High (portable preferences & context profiles)','Very High (avatars, homes, persistent builds)','D / C','Strongest emotional pull in social niches (Belk 2013); weaker in pro B2B'],
    ['CRIT-08','Continuity','Moderate (scattered browser tabs/files)','Low-Moderate (local or single-app save)','Very High (cloud state/checkpoints across workflow)','High (persistent space — yet vulnerable to clutter/outdated state)','C','C gives clean versioned project continuity without empty-room overhead'],
    ['CRIT-09','Economic Benefit (Net ROI)','Very High baseline (proven profitable models)','High in targeted niches (3DDV, IKEA, Ofgem, Meshy)','Highest Upside (reuses infra/assets across B2B/B2C modules)','Uncertain / High Burn (Roblox -$1.07B, Rec Room closure, Reality Labs -$19.2B)','C / A','Always-on persistent world fixed costs destroy unit margin at low occupancy'],
    ['CRIT-10','Privacy','Moderate-High (E2EE messaging, segmented apps)','High (no persistent cross-app avatar trail)','High *if* built with per-context aliases & minimal telemetry','Low by default (cross-domain social/spatial tracking fears)','B / A / C','Choi 2018 & AEPD biometric guidance reward strict compartmentalization'],
    ['CRIT-11','Trust (Safety, Redress, Solvency)','High on established brands/UPI/Escrow','High if linked to merchant checkout','High if merchant-accountable & transparent','Fragile (harassment, minor mixing, shutdowns, scam distrust)','A / C','Trust breaks fast when platform mixes kids/adults or locks in assets'],
    ['CRIT-12','Computing Cost (Operator & Client)','Minimal ($/user pennies)','Low-Moderate (burst GPU/CDN per session)','Moderate (elastic cloud rooms waking on demand)','Very High (always-on stateful servers + 24/7 voice moderation)','A','Rec Room shutdown proves continuous world compute + moderation costs kill scale'],
    ['CRIT-13','User Control','Moderate (fragmented data silos)','High (use only when needed, close tab)','Very High (direct jump, opt-in sharing, modular exit)','Low-Moderate (social obligations, forced travel, walled garden)','C / B','Preserving voluntary exit & zero forced avatar aligns with founder boundary F23'],
    ['CRIT-14','Switching Cost to Adopt','Zero (already adopted)','Very Low (click embedded viewer)','Low-Moderate (gradual module adoption)','Extreme (must abandon habits, bring friends & buy compatible gear)','A / B','Leading with B/C modules embedded in A flows minimizes switching wall'],
    ['CRIT-15','Content Availability','Practically infinite (entire web)','High for specific catalog/sims (needs merchant input)','High via shared NexEngine registry','Near zero at launch (cold-start empty world risk)','A','Empty Day-1 city guarantees bounce unless single-user utility modules lead'],
    ['CRIT-16','Business Participation','Universal (100% digital commerce)','High for embedded WebAR/CAD widgets','High if modular API integrates into Shopify/LMS/CAD','Very Low post-2022 hype (Walmart Land closed, American Apparel deserted)','A / C','Businesses pay for measurable conversion/training — NOT empty virtual real estate'],
    ['CRIT-17','Creator Participation','Massive (YouTube/Shopify/Upwork)','Moderate (specialist tools)','High (build once in NexEngine, deploy anywhere)','Skewed/Precarious (81.6% UEFN <$100; Roblox median $1.5k)','C / A','Modular reusable deployment widens buyer pool beyond single-world traffic'],
    ['CRIT-18','Repeat Usage','Highest daily habit (messaging/search)','Task-episodic (high relevance when triggered)','High across linked work/learning/commerce workflows','Bimodal: extreme for tiny loyal core (~35k SL), brutal D30 decay (~0.8%) for casuals','A / C','Sustainable retention matches real-world task cadence, not forced daily login'],
    ['CRIT-19','Independent Usefulness (at N=1)','100% useful immediately','100% useful immediately (viewer/lab/seat check)','100% useful immediately per module','Fails completely when rooms empty (cold-start trap)','A / B / C','Crucial survival test from Phase 03/04: each tool must justify itself at N=1'],
    ['CRIT-20','Network Effects','Strong per category leader','Weak (standalone tool)','Moderate-High (shared identity/asset reuse without spatial lock-in)','Strong *only* post-critical-mass; fatal negative spiral when sparse','A (incumbents) / C (achievable)','C builds multi-sided creator/buyer value steadily from N=1 without D\'s cold-start cliff'],
]
write_csv('platform-alternative-comparison.csv', alt_headers, alt_criteria)

# 32. geographic-demand-register.csv (All 17 subregions from Phase 02 RG01-RG17 reconciled with Phase 02 217-economy CSV + Batch H)
with open(os.path.join(REPO_ROOT, 'research/02-global-industry-application-discovery/23-datasets/geographic-coverage-register.csv'), encoding='utf-8') as f:
    rg_rows = list(csv.DictReader(f))
with open(os.path.join(REPO_ROOT, 'research/02-global-industry-application-discovery/23-datasets/geographic-evidence-expansion.csv'), encoding='utf-8') as f:
    geo217 = list(csv.DictReader(f))

# Map each of 217 ISO3/economies cleanly to one of the 17 regions (preserving exact Phase 02 rows!)
wb_to_17_special = {
    'IND':'South Asia','PAK':'South Asia','BGD':'South Asia','NPL':'South Asia','LKA':'South Asia','BTN':'South Asia','MDV':'South Asia','AFG':'South Asia',
    'USA':'North America','CAN':'North America','BMU':'North America',
    'AUS':'Australia and New Zealand','NZL':'Australia and New Zealand',
    'JPN':'East Asia','KOR':'East Asia','CHN':'East Asia','HKG':'East Asia','MAC':'East Asia','MNG':'East Asia','TWN':'East Asia','PRK':'East Asia',
    'IDN':'Southeast Asia','SGP':'Southeast Asia','MYS':'Southeast Asia','THA':'Southeast Asia','VNM':'Southeast Asia','PHL':'Southeast Asia','KHM':'Southeast Asia','LAO':'Southeast Asia','MMR':'Southeast Asia','BRN':'Southeast Asia','TLS':'Southeast Asia',
    'KAZ':'Central Asia','UZB':'Central Asia','KGZ':'Central Asia','TJK':'Central Asia','TKM':'Central Asia',
    'MEX':'Central America','CRI':'Central America','PAN':'Central America','GTM':'Central America','HND':'Central America','SLV':'Central America','NIC':'Central America','BLZ':'Central America',
    'BRA':'South America','ARG':'South America','CHL':'South America','COL':'South America','PER':'South America','ECU':'South America','BOL':'South America','PRY':'South America','URY':'South America','VEN':'South America','GUY':'South America','SUR':'South America',
    'FRA':'Western Europe','DEU':'Western Europe','NLD':'Western Europe','BEL':'Western Europe','AUT':'Western Europe','CHE':'Western Europe','LUX':'Western Europe','LIE':'Western Europe','MCO':'Western Europe',
    'GBR':'Northern Europe','IRL':'Northern Europe','SWE':'Northern Europe','NOR':'Northern Europe','DNK':'Northern Europe','FIN':'Northern Europe','ISL':'Northern Europe','EST':'Northern Europe','LVA':'Northern Europe','LTU':'Northern Europe','IMN':'Northern Europe','CHI':'Northern Europe','FRO':'Northern Europe','GRL':'North America',
    'ITA':'Southern Europe','ESP':'Southern Europe','PRT':'Southern Europe','GRC':'Southern Europe','HRV':'Southern Europe','SVN':'Southern Europe','SRB':'Southern Europe','BIH':'Southern Europe','MNE':'Southern Europe','MKD':'Southern Europe','ALB':'Southern Europe','MLT':'Southern Europe','AND':'Southern Europe','SMR':'Southern Europe','GIB':'Southern Europe',
    'POL':'Eastern Europe','CZE':'Eastern Europe','SVK':'Eastern Europe','HUN':'Eastern Europe','ROU':'Eastern Europe','BGR':'Eastern Europe','UKR':'Eastern Europe','BLR':'Eastern Europe','MDA':'Eastern Europe','RUS':'Eastern Europe',
    'MAR':'North Africa','EGY':'North Africa','TUN':'North Africa','DZA':'North Africa','LBY':'North Africa',
    'ARE':'Middle East','SAU':'Middle East','QAT':'Middle East','KWT':'Middle East','OMN':'Middle East','BHR':'Middle East','JOR':'Middle East','ISR':'Middle East','LBN':'Middle East','IRQ':'Middle East','IRN':'Middle East','SYR':'Middle East','YEM':'Middle East','PSE':'Middle East','TUR':'Middle East','GEO':'Eastern Europe','ARM':'Eastern Europe','AZE':'Middle East','CYP':'Southern Europe',
    'FJI':'Pacific island economies','PNG':'Pacific island economies','WSM':'Pacific island economies','TON':'Pacific island economies','VUT':'Pacific island economies','SLB':'Pacific island economies','NCL':'Pacific island economies','PYF':'Pacific island economies','GUM':'Pacific island economies','FSM':'Pacific island economies','KIR':'Pacific island economies','MHL':'Pacific island economies','NRU':'Pacific island economies','PLW':'Pacific island economies','TUV':'Pacific island economies','ASM':'Pacific island economies','MNP':'Pacific island economies',
}

def classify_17(row):
    iso = row['iso3']
    if iso in wb_to_17_special:
        return wb_to_17_special[iso]
    wb = row['region']
    if wb == 'Sub-Saharan Africa':
        return 'Sub-Saharan Africa'
    if wb == 'Latin America & Caribbean':
        return 'Caribbean'
    if wb == 'East Asia & Pacific':
        return 'Pacific island economies'
    if wb == 'Europe & Central Asia':
        return 'Eastern Europe'
    if wb == 'Middle East, North Africa, Afghanistan & Pakistan':
        return 'Middle East'
    if wb == 'South Asia':
        return 'South Asia'
    return 'North America'

from collections import defaultdict
reg_stats = defaultdict(list)
for row in geo217:
    reg_stats[classify_17(row)].append(row)

reg_batch_h = {
    'South Asia': ('~64.3% (India 958M AIU)', 'Findex ~79-80% acct (India 89-90%); e-com $65-66B', 'UPI dominance vs 30-37%+ COD RTO; 98% Indic languages; extreme price sensitivity (₹42-₹119 entertainment MPCE)', 'High mobile-first / Low desktop & HMD','Direct India + regional ITU/Findex'),
    'Southeast Asia': ('~82.9%', '~5-7% global e-com; strong mobile social commerce', 'Super-apps (Grab/GoTo/Shopee), cross-border QR, COD in rural ID/PH/VN, Android-first prepaid', 'High Android / Moderate broadband','Regional ITU/e-com + country DataReportal'),
    'East Asia': ('~90.1%', '~40%+ global e-com; EAP Findex 83% acct / 80% digital pmt', 'Avatar/VTuber normalization (ZEPETO 20M MAU, Cluster 35M attendees), strict ID verification, PIPA/local rules', 'Very High 5G/mobile/PC','Direct Japan/Korea/China evidence'),
    'Central Asia': ('~46%-92% (KG 92%, UZ 89%)', 'ECA Findex incl. Kazakhstan 87% acct', 'Fintech super-apps (Kaspi pattern), Russian/Turkic localization, prepaid mobile data', 'Moderate-High mobile / uneven fixed','Country DataReportal + WB Findex'),
    'Middle East': ('~76.1% (ITU Arab States 74%)', '~2-3% global e-com; extreme GCC vs non-GCC income gap', 'GCC: cards, high ARPU, bilingual RTL Arabic/English; Levant/Iraq: COD, cash & trust limits', 'Bimodal: Flagship GCC vs Budget non-GCC','Regional ITU + country WB'),
    'North Africa': ('~73.5%', 'MENA Findex 53% acct / 17% formal savings; sharp gender gap', 'COD legacy moving slowly to mobile wallets; Arabic/French localization; low-cost Android', 'Mobile prepaid / lower laptop','Regional Findex/DataReportal'),
    'Sub-Saharan Africa': ('~33%-45% (ITU Africa 42%)', '~1% global e-com; Findex 58% acct / 40% mobile money; LDC broadband 6.1% GNIpc', 'Mobile money (M-Pesa/MoMo) leapfrog; acute handset & data affordability barrier; power/connectivity gaps', 'Low-cost Android only; high mobile-data % GNIpc','ITU 2026 + GSMA 2026 + Findex 2025'),
    'Western Europe': ('~95.1%', '~15-18% global e-com (UK ~27% online); mature B2B XR', 'Cards/SEPA instant; strict GDPR/AI Act/biometric enforcement (AEPD guidance); skepticism of metaverse hype', 'High multi-device + fiber','Direct EU/AEPD/ITU/e-com'),
    'Eastern Europe': ('~70%-88%+', 'ECA excl. HIC Findex 78% acct / 69% digital pmt (Ukraine 88%)', 'Strong STEM/3D engineering talent pool; local language expectations; varied card/bank/sanction friction', 'High PC/desktop STEM base','Findex 2025 + DataReportal'),
    'Northern Europe': ('~93%-98% (NO/DK 99%, SE 98.3%)', 'Near-universal cashless & 5G/fiber', 'Zero COD; strong minor protection & GDPR standards; public-consultation transparency norms', 'Very High multi-device & gigabit','DataReportal + OECD/UNESCO'),
    'Southern Europe': ('~88%-92%', 'High mobile/urban; strong tourism & cultural heritage focus', 'GDPR compliance; growing digital wallets; 3DDV (Barcelona) & heritage XR interest despite lower GDP/capita than N/W Europe', 'High smartphone / moderate workstation','DataReportal + 3DDV case'),
    'North America': ('~93.3%', '~20-22% global e-com; highest $/buyer & Roblox/UEFN spend', 'Cards/Apple Pay; huge gaming UGC spend (Roblox/Fortnite) alongside 60% teen VR unused & 85% brand rejection; COPPA/antitrust scrutiny', 'High multi-device + ~31% teen VR ownership','Direct BLS, Pew, Piper Sandler, Deloitte, SEC'),
    'Central America': ('~80.0%', 'Strong remittance & growing Mexico e-com (15%+)', 'Cash/OXXO/COD receding gradually; Spanish localization; prepaid Android data limits', 'Prepaid mobile-first','Regional e-com + WB'),
    'South America': ('~75%-85% (BR 86.5%, AR 91%)', 'LATAM Findex 70% acct / 37% mobile money; Brazil ~50% LATAM e-com', 'Brazil Pix A2A rail slashing COD friction; strong mobile social commerce; Portuguese/Spanish localization', 'Mobile-first + growing fiber in metros','Findex 2025 + DataReportal'),
    'Caribbean': ('~65%-75% (JM 89.5%, TT 84.7%)', 'Island tourism & remittance economies', 'Multi-currency fragmentation, high island telecom costs, variable reliability', 'Mobile-dominant / uneven island bandwidth','DataReportal country snapshots'),
    'Australia and New Zealand': ('~96.1% (AU)', '~1.5% global e-com; high AOV & remote training need', 'Cashless cards; distance creates real remote-training/tele-inspection needs; high imported hardware prices', 'High smartphone + laptop + broadband','DataReportal + WB'),
    'Pacific island economies': ('~24%-82% (PNG 24.1%, WS 58.1%, NC 82%)', 'Small dispersed island markets; subsea/satellite reliance', 'Cash/remittance reliance, extreme cost per GB, offline/async necessity', 'Low-end prepaid Android + intermittent internet','ITU + DataReportal + Phase 02 RG17'),
}

geo_reg_headers = ['rg_id','region_name','phase02_economies_count','economies_with_2023_internet_data','median_2023_internet_pct','median_2023_gdp_ppp_usd','recent_2025_2026_internet_signal','findex_ecommerce_signal','trust_payment_cultural_profile','device_readiness_tier','evidence_source_scope']
geo_reg_rows = []
import statistics
for rg in rg_rows:
    rname = rg['region']
    members = reg_stats[rname]
    inets = [float(x['internet_pct']) for x in members if x['internet_pct'] not in ('','OPEN','NA')]
    gdps = [float(x['gdp_ppp_per_capita_current_international_dollars']) for x in members if x['gdp_ppp_per_capita_current_international_dollars'] not in ('','OPEN','NA')]
    med_inet = f"{statistics.median(inets):.1f}%" if inets else 'OPEN'
    med_gdp = f"{statistics.median(gdps):.0f}" if gdps else 'OPEN'
    bh = reg_batch_h[rname]
    geo_reg_rows.append([rg['id'], rname, len(members), len(inets), med_inet, med_gdp, bh[0], bh[1], bh[2], bh[3], bh[4]])
write_csv('geographic-demand-register.csv', geo_reg_headers, geo_reg_rows)

# 33. country-demand-evidence.csv (Stratified 42-country sample spanning ALL 17 regions & ALL 4 income brackets!)
target_isos = [
    'IND','BGD','PAK', # South Asia
    'IDN','VNM','PHL','SGP', # SEA
    'JPN','KOR','CHN', # East Asia
    'KAZ','UZB', # Central Asia
    'ARE','SAU','JOR', # Middle East
    'MAR','EGY', # North Africa
    'KEN','NGA','ZAF','ETH','RWA','UGA', # Sub-Saharan Africa (incl. Low Income!)
    'FRA','DEU', # Western Europe
    'POL','UKR', # Eastern Europe
    'SWE','GBR', # Northern Europe
    'ITA','ESP', # Southern Europe
    'USA','CAN', # North America
    'CRI','MEX', # Central America
    'BRA','ARG','COL', # South America
    'JAM', # Caribbean
    'AUS','NZL', # ANZ
    'FJI','PNG' # Pacific
]
geo_by_iso = {r['iso3']: r for r in geo217}
country_notes = {
    'IND': ('CMS:T 85.5% HH smartphone, 958M AIU 2025, UPI 241.6B txns, HCES ₹42/₹119 mo ent., COD RTO 30-37%+','Direct country evidence','Mobile-only Android (<20MB) + Indic localization mandatory'),
    'USA': ('BLS 22.4% telework, NRF 19.3% online returns ($849.9B), Pew 24% teen VR / Piper 60% unused, Roblox/UEFN core','Direct country evidence','High WTP for proven utility/games; strong adult metaverse fatigue'),
    'GBR': ('Ofcom 2026: 6% adult VR gaming (94% non-use); UK public tenders (£12k-£2M); ~27% retail online','Direct country evidence','Strong institutional safety procurement; low adult consumer VR'),
    'JPN': ('Cluster 2M+ DL / 35M+ cumulative attendees; strong VTuber/avatar culture; VIRNECT/Sony context','Direct country evidence','High mobile/avatar cultural openness for events & digital twins'),
    'KOR': ('Naver ZEPETO origin; VIRNECT KOSDAQ industrial XR; Samsung Galaxy XR launch market; ~28-29% e-com online','Direct country evidence','High 5G/avatar maturity; strict PIPA ID expectations'),
    'CHN': ('~35-40% global e-com; Findex 89% acct; strict regulatory & licensing walls (Roblox/Discord/IG blocked)','Direct country evidence','Massive super-app scale; severe foreign-platform regulatory barrier'),
    'BRA': ('~50% LATAM e-com; Pix instant A2A rail reducing COD; DataReportal 86.5%+ internet','Direct + regional evidence','Strong mobile social commerce & Portuguese localization opportunity'),
    'KEN': ('M-Pesa mobile money hub; Findex SSA 40% mobile money; acute handset & prepaid data cost constraints','Direct WB + regional GSMA','Must keep payloads ultra-light & mobile-money compatible'),
    'ETH': ('Low-income benchmark: 20.3% internet (2023), $3,063 GDP PPP; severe data affordability & power constraints','Phase 02 WB + ITU LIC','Inaccessible for rich 3D; only institutional/offline kiosks viable'),
    'UGA': ('Low-income benchmark: 9.3% internet (2023), $3,100 GDP PPP; GSMA LDC 6.1% GNIpc broadband gap','Phase 02 WB + ITU LIC','Structural telecom/handset affordability barrier precludes near-term B2C'),
    'PAK': ('Phase 02 2023 internet_pct OPEN (missing cell preserved!); 76.5 mobile/100; Telegram blocked','Phase 02 WB + Batch D','Missing direct 2023 internet stat preserved honestly as OPEN'),
}
cntry_headers = ['iso3','economy','sub_region_17','wb_income_group','p02_year','p02_internet_pct','p02_mobile_per100','p02_gdp_ppp_usd','p02_services_gdp_pct','p02_secure_servers_per_m','evidence_specificity','phase04_demand_notes_2025_2026','nexup_accessibility_implication']
cntry_rows = []
for iso in target_isos:
    r = geo_by_iso[iso]
    sub17 = classify_17(r)
    notes = country_notes.get(iso, (f"WB {r['income_snapshot']} benchmark; regional patterns per {sub17} in geographic-demand-register.csv", 'Phase 02 WB + Regional synthesis', 'Validate local payment rails, language & entry-device tier prior to launch'))
    cntry_rows.append([
        iso, r['economy'], sub17, r['income_snapshot'], r['year'],
        r['internet_pct'], r['mobile_per100'], r['gdp_ppp_per_capita_current_international_dollars'],
        r['services_gdp_pct'], r['secure_servers_per_million'],
        notes[1], notes[0], notes[2]
    ])
write_csv('country-demand-evidence.csv', cntry_headers, cntry_rows)

# 34. india-demand-register.csv (All 17 Section 24 segments + official evidence)
ind_headers = ['india_seg_id','segment_name','definition_and_context_note','device_and_connectivity_reality','language_and_literacy','payment_and_trust_reality','existing_spend_and_wtp_signal','key_opportunity_if_accessible','exclusion_or_failure_risk']
ind_rows = [
    ['IND-01','Metropolitan consumers','Govt HRA Class X (8 metros >=50L: Mumbai, Delhi, Bengaluru, Hyderabad, Ahmedabad, Chennai, Kolkata, Pune)','High 5G (570M pan-India 2026), midrange-premium phones, home fiber/Wi-Fi; top StatCounter metro traffic','Bilingual English + Indic comfortable; highest digital literacy','UPI native; high trust in Amazon/Flipkart/Zomato/Q-commerce; cyber fraud vigilance','Urban HCES MPCE ₹6,996 (~₹119/mo entertainment); higher AOV apparel/furniture/real estate','Real estate pre-sale walkthrough (AP01), furniture room-AR, metro ticket/event previews','Already saturated by Q-commerce & rich apps; high CAC'],
    ['IND-02','Tier-2 city consumers','Class Y / RBI Tier 2-3 (population ~50k-50L; distinguish HRA vs RBI vs Bain definitions!)','Strong 4G/5G smartphones (41 GB/mo Ericsson 2026); growing smart TV; 83.8% mobile web share','Strong regional Indic preference (57% urban prefer Indic, IAMAI-Kantar)','UPI fluent (~₹1,300 ATS), yet COD still high for unfamiliar merchants (30-37%+ RTO)','Growing e-retail ("Bharat" Tier-2/3+ = ~50% new Bain orders); fierce price comparison','Visual size/clearance checks cutting COD disputes; vernacular career upskilling','Distrust of unknown paid apps; free AVOD/telco bundle expectations'],
    ['IND-03','Tier-3 city consumers','Census Class II-III / Bain Tier-3+ (20k-99k; verify definition per study)','Budget Androids (4GB/64GB, 360x800 CSS viewport); prepaid data packs','Dominantly Indic languages (98% Indic content overall, IAMAI-Kantar)','COD heavily preferred over prepaid cards for new merchants; UPI P2P common','Price-sensitive; sachet ₹1-₹49 micro-payments; telco OTT bundles (71%)','Micro-merchant WhatsApp-link 3D product preview; local tutoring/exam prep','Thermal throttling on budget SoCs; storage exhaustion from >100MB apps'],
    ['IND-04','Small-town consumers','Census Class IV-V / RBI Semi-Urban (<50k / 10k-20k)','Older 4G budget phones; shared household handsets; patchy indoor signal','Indic script + voice preference; lower typing/CAD familiarity','High I4C cyber-fraud anxiety (₹22,495 Cr 2025); hesitant to install unfamiliar APKs','Extremely tight cashflow; mostly free ad-supported digital tools','Zero-install browser voice-guided visual product/service checks','Instant bounce if registration or >20MB download required'],
    ['IND-05','Rural communities','Census Rural / RBI <10,000 (548M rural AIU 57% of India AIU, IAMAI 2025)','Rural teledensity 61.30% vs 155.85% urban (TRAI Sep 2026); 51.6% rural women lack personal phone (CMS:T)','Indic voice/video > complex written menus','Strong UPI P2P among youth (99.5% of banking-capable 15-29), yet low formal card/auto-pay','Rural HCES MPCE ₹4,122 (~₹42/mo entertainment!) — ZERO consumer sub headroom','Offline-capable cooperative/agri/vocational visual aids via shared center/tutor','High risk of digital exclusion & household privacy breach on shared devices'],
    ['IND-06','Urban students','AISHE >4.46 Cr HEI students + urban UDISE+ schools','Personal budget-midrange smartphone + occasional college/home laptop; high 5G','English + regional bilingual','UPI frequent; family pays tuition/exam coaching (PhysicsWallah hybrid)','Willing to pay for exam/placement ROI ONLY (fled pure K-12 BYJU\'S)','Anatomy (Immersive Labz Cadaviz), engineering CAD, interview/lab prep in browser','Refuses heavy downloads on mobile data; fails if unaccredited'],
    ['IND-07','Rural students','Rural UDISE+ schools (~30-35% national school net deficit) & district colleges','Shared family phone; Bihar women 15+ mobile ownership 54% vs Kerala 85% (CMS:T 2025)','Strict regional Indic spoken/text needed','Family budget only; vulnerable to coaching scams','Near-zero standalone SaaS WTP; govt/CSR/college-lab subsidized only','Downloadable <20MB regional-language narrated practice modules','Headset/GPU apps exclude rural students almost completely'],
    ['IND-08','Independent young workers','PLFS youth (15-29): 9.9-10.2% UR; 23.5M projected gig workers by 2029-30 (NITI Aayog)','Smartphone-first; minimal personal GPU/PC ownership outside IT towns','Regional + basic English','Active UPI; self-employed gross ₹13,279/mo (women ₹5,497/mo, PLFS)','Zero capital for tools/equipment; vulnerable to ₹22,495 Cr scam ecosystem','Verified skill micro-tasks, vernacular client support, accessible entry portfolios','Unpaid bidding/waiting & lack of PC block 3D creation work without training centers'],
    ['IND-09','Local retailers','Unincorporated trade establishments (ASUSE 2025: 7.92 Cr total; >50% trade internet use)','Store smartphone only; WhatsApp Business + QR standee','Regional language + Hindi/English','UPI merchant QR universal; zero tolerance for SaaS lock-in','Unwilling to pay fixed monthly fees for virtual store hosting','1-click shareable product/dimension card sent via WhatsApp to cut RTO','Zero spare employee time to build/update 3D inventory (ASUSE owner-operated)'],
    ['IND-10','Small businesses & MSMEs','Udyam + UAP >10 Cr regs (Oct 30, 2026): 99.39-99.42% micro!','39.4% ASUSE internet use for operations (up from 26.7% in 2023-24); phone/basic PC','Indic + business English','Tight working capital; cautious of fintech/cyber complaints (+24.1% RB-IOS)','Micro firms spend near zero on advanced martech; small firms (0.54%) spend selectively','Simple browser equipment/product configurators & custom sign-off (DAX007/013)','SaaS churn fast if leads don\'t convert directly to cash orders'],
    ['IND-11','Educational institutions','>1,200-1,440 universities, 54,600+ colleges (AISHE), 14.71L schools (UDISE+)','64.7%-69.9% school computers / 63.5%-67.4% internet — ~30-35% deficit; uneven lab functionality','English HEIs / Indic K-12 & ITI','Long govt/trust procurement cycles; public GEM tender transparency','Selective lab budgets (AjnaLens 800+ ITI claims; Immersive Labz UP AYUSH demo)','Browser-based shared lab benches & medical/engineering models on lab PCs','Headset fleet breakage, MDM failure & budget scarcity'],
    ['IND-12','Coaching centres','Tier-1/2/3 JEE/NEET/govt-exam & skill academies (post-BYJU\'S hybrid shift)','Physical classrooms + hybrid WhatsApp/YouTube/app supplements','Bilingual Hindi/regional + English','Collects cash/UPI tuition fees; ruthless cost discipline post-2024 shakeout','Pays for tools proven to boost test scores/admissions in hybrid format','Interactive 3D science/anatomy visualizers embedded in classroom smartboards','Rejects slow standalone virtual campuses distracting from exam syllabus'],
    ['IND-13','Independent teachers','School teachers, home tutors & YouTube/Unacademy freelancers','Personal smartphone + budget laptop; home Wi-Fi or 4G hotspot','Regional Indic fluency essential','UPI/bank direct; zero desire to pay 20-30% commissions if WhatsApp+Meet works','Minimal personal tool budget (<₹200-₹500/mo unless brings students)','Zero-code 15-min lesson builder shareable as lightweight mobile web link','Abandons immediately if authoring takes hours or requires 3D skills'],
    ['IND-14','Training providers (Vocational / ITIs)','NSDC / state skilling centers, private trade academies','Center-owned PCs or shared XR stations (rarely student phones)','Indic voice-over mandatory','Govt grant / employer CSR funded; delayed invoice settlements','Moderate institutional capex where safety/equipment cost high','Guided hazard, electrical, welding & automotive assembly sequences (AP05)','Cannot replace mandatory hands-on physical trade exams'],
    ['IND-15','Skilled professionals','Architects, doctors, CAs, engineers, interior designers, 3D freelancers','Workstation PCs/laptops + fiber broadband in cities','English + regional client comms','Invoices/UPI/Escrow; high professional liability & confidentiality','Pays for Autodesk/SketchUp/Zoom/Calendly where directly billable','Client architectural/interior layout walkthrough links (AP01/13)','Rejects cartoon avatars for clinical/legal/CA advisories'],
    ['IND-16','Regional language users','98% consume Indic digital content (IAMAI-Kantar); 57% urban prefer Indic','Smartphone-dominant across all non-English strata','Must support Devanagari, Tamil, Telugu, Malayalam, Bengali, Marathi, Gujarati, Kannada, etc. script rendering + voice','Voice-assisted clarity builds massive trust vs opaque English legalese','Micro/sachet monetization only','Full Indic voice narration + localized visual UIs','English-only UX instantly locks out majority of Indian users'],
    ['IND-17','Low-cost smartphone users','₹6,000-₹12,000 ($70-$145) 4GB/64GB Androids (sub-$100 -59% YoY Q1 2026 DRAM squeeze)','360x800 viewport (#1 India 15.36%); Android 80.7%, Chrome >90%; 5-10 min thermal cliff','Indic mobile typing/voice','Prepaid 29.38 GB/mo budget; ₹190.34 blended ARPU','Zero storage/data tolerance for 500MB+ installs','<15-20MB progressive 2D/WebGL lite mode with zero forced install','Heavy 3D/VR crashes phone, heats battery, burns monthly data in 2 hrs'],
]
write_csv('india-demand-register.csv', ind_headers, ind_rows)

# 35. device-affordability-register.csv (All 19 Section 25 device/constraint tiers)
dev_aff_headers = ['device_id','device_or_constraint','market_footprint_2025_2026','price_and_hardware_specs','download_data_heat_limits','consumer_and_business_impact','required_nexup_design_accommodation']
dev_aff_rows = [
    ['DEV-01','Low-cost Android (<$145 / ₹6k-₹12k)','Dominant LMIC & rural India tier; sub-$100 crashed -59% YoY Q1 2026 on DRAM spike','4GB RAM / 64GB storage; Unisoc T7250 / Helio G81; passive cooling; 360x800 CSS viewport','Stutter cliff (60->20 FPS) in 5-10 min at 40-45°C; Chrome WebGL overhead; 64GB fills instantly','Must NEVER require 1GB+ install or unthrottled 3D shaders','2D progressive fallback + <20MB web payload + explicit 30 FPS cap'],
    ['DEV-02','Midrange smartphones ($150-$450)','India ASP crossed $302 Q1 2026; Global mass mobile tier (60.9% global / 83.8% India web traffic)','6-8GB RAM / 128-256GB; Snapdragon 6/7 / Dimensity; 90-120Hz OLED/LCD','Handles lightweight compressed glTF (Draco/KTX2) cleanly; heats on continuous WebXR','Primary mass target for browser 3D/AR product previews','Dynamic resolution scaling, Draco mesh compression, KTX2 textures'],
    ['DEV-03','Premium smartphones ($800+)','HIC mainstream (~28-31% global mobile iOS; flagship Android)','8-16GB RAM, LiDAR (iPhone Pro), hardware ray/neural acceleration','Sustains short rich AR/3D sessions; battery drain still noticeable','Enables IKEA Kreativ room erasure & smooth WebAR try-on','Optional enhanced fidelity tier; do NOT rely on LiDAR for core tasks'],
    ['DEV-04','Entry-level laptops (Chromebooks / Budget Windows)','Dominant in K-12 schools, Indian colleges & remote entry workers','4-8GB RAM, Intel Celeron/i3/Ryzen 3, shared eMMC/SSD, no discrete GPU','Struggles with heavy Unreal/desktop game clients; browser WebGL/WebGPU fine if LODs light','Enables student/teacher authoring & corporate browser links','Ensure smooth 30+ FPS in Chrome on 8GB integrated-GPU laptops'],
    ['DEV-05','Integrated graphics laptops (Ultrabooks / Business)','Standard corporate & university workforce machines (~76% desktop Windows)','8-16GB unified RAM, Intel Iris Xe / AMD Radeon / Apple M-series','M-series strong; older Intel iGPUs overheat/throttle running Immersed/Unreal (F05)','Zero-install browser rooms vastly beat native GPU-heavy apps','Auto-detect GPU tier & clamp shadow/post-processing costs'],
    ['DEV-06','Dedicated GPU desktops / laptops','Gamers, 3D creators, architects, engineers (~20-23% GDC/Steam core)','RTX/Radeon discrete VRAM >=8GB','High power; supports UE5.9 / Blender / Omniverse / full realism','Target exclusively for NexEngine heavy authoring & optional Ultra viewer','Reserve photoreal Ultra presets exclusively for capable GPUs'],
    ['DEV-07','macOS desktops / laptops','~16% global desktop web share (higher in Western design/dev agencies)','Apple Silicon M1-M5 unified memory','Strong WebGPU/Metal; historically neglected by Windows-only VR/DirectX worlds','Excluding macOS cuts off designers, agencies & many Western buyers','Web-first / cross-platform Metal-compatible rendering'],
    ['DEV-08','Windows desktops / laptops','~76% global desktop web share; dominant enterprise/gov/engineering OS','Broad span from legacy office PCs to RTX workstations','Enterprise IT blocks unsigned EXEs via AppLocker/MDM','Browser access avoids CISO native-binary vetoes','Browser primary; signed enterprise MSI/web only where mandated'],
    ['DEV-09','Smart Televisions','Growing living-room screen (India urban multi-device 31% IAMAI)','Low-RAM ARM TV SoCs, remote/D-pad input, passive 4K display','Zero 3D navigation ergonomics via D-pad remote','Suited for passive concerts/events/family viewing — NOT interactive 3D editing','Optional watch/cast view mode only'],
    ['DEV-10','Web Browsers (Chrome/Safari/Edge/Firefox)','Chrome ~69-70% global (>90% India), Safari ~16-22%','HTTP Archive median web page 2.3-2.5 MB; unoptimized GLBs add 2-10+ MB','Page loads >3-4s spike e-commerce bounce rates','Decisive adoption gate: click URL and see value in <5 sec','<2.5MB shell + streaming progressive LOD assets + WebGPU/WebGL2'],
    ['DEV-11','Standalone VR / MR Headsets (Quest 3/3S, Pico, Vision Pro, Galaxy XR)','Niche: 6% UK adult VR gaming; 31% US teen own (60% seldom use); 2025 shipments -12%','$299.99 (Quest 3S) to $1,799.99 (Galaxy XR) / $3,499 (Vision Pro); ₹53k-₹65k Quest 3 India','60-95% cybersickness risk, 45-60 min comfort wall, IPD gender bias (g=0.42)','Optional enhancement for hazardous VR training — FATAL if mandatory','Strict rule: VR HMD must ALWAYS remain optional, never required'],
    ['DEV-12','AR & AI Smart Glasses (2026 surge +70%+)','Fastest-growing XR segment 2026 (RayNeo, XREAL, Ray-Ban Meta)','Lightweight frames; micro-OLED display or audio/camera AI','Limited battery & thermal envelope; early ecosystem fragmentation','Signals long-term pivot away from bulky VR helmets toward everyday eyewear','Monitor lightweight companion view for Phase 12; avoid headset lock-in'],
    ['DEV-13','Shared Family Devices','51.6% rural Indian women lack own phone; 58% rural women users share (IAMAI/CMS:T)','Single shared Android phone per household','Zero persistent private login safety; storage shared across family photos/apps','Destroys privacy for health/advisory/commerce unless instant incognito exit exists','1-tap guest/private exit (O26/O29) + zero unencrypted local history'],
    ['DEV-14','Unstable / Intermittent Internet','Rural Global South, Pacific Islands, developing rural schools (30-35% India deficit)','Fluctuating 3G/4G packet loss; high latency','Continuous real-time multiplayer sync disconnects & drops learners mid-task','Kills mandatory always-online streaming worlds outside cities','Offline asset packs + resumable state checkpoints (O50 / EXP-14)'],
    ['DEV-15','Limited Device Storage','64GB base budget Androids after OS + WhatsApp + photos','~10-20GB free max','Fortnite 8-15GB & Genshin 25-40GB force uninstalling core apps; Roblox 1-2GB heavy','Instant refusal to install multi-GB native clients for occasional utility','Zero-install browser + strict <100MB cache cap'],
    ['DEV-16','Expensive / Metered Mobile Data','LDC mobile broadband median 6.1% GNIpc (vs 2% ITU target); India prepaid caps (~₹7/GB)','Daily 1-2 GB prepaid packs (India) or tiny MB bundles (SSA)','VRChat 100-500+ MB/hr burns entire daily/weekly allowance rapidly','Excludes rural/youth workers if streaming HD textures continuously','Low-bandwidth toggle + aggressive mesh/texture caching + 2D text mode'],
    ['DEV-17','Limited Digital Literacy','CMS:T Kerala word-proc 26.4%; first-time internet users; older adults','Relies on WhatsApp voice notes, icons & simple tap flows','3D camera orbiting, WASD & multi-window HUDs cause total confusion','Self-selection out -> requires on-site human aid unless dead simple','Guided click-next rails + Indic voice prompts + clean 2D forms'],
    ['DEV-18','Disabilities (Visual, Motor, Auditory, Cognitive)','~1.3B globally (16% WHO); >50% LMIC mobile-internet gap (GSMA)','Screen readers, switch/keyboard nav, captions, high contrast, single-pointer','Zero native DOM accessibility inside WebGL canvases (W3C XAUR)','Legal exclusion in public/edu tenders (WCAG 2.2) & moral failure','Parallel semantic HTML/WCAG 2.2 UI + full keyboard + captions'],
    ['DEV-19','Motion Sensitivity & Vestibular Limits','60-95% HMD symptoms; 5-15.6% dropout; general 3D camera sway nausea','Standard phone/desktop screens also trigger motion sickness on forced camera bob','Smooth locomotion, low FPS (<30), narrow FOV trigger acute nausea','Immediate session abandonment & conditioned aversion (F04)','Instant "Reduced Motion / Static Camera / 2D Plan" toggle on every view'],
]
write_csv('device-affordability-register.csv', dev_aff_headers, dev_aff_rows)

# 36. accessibility-barrier-register.csv
acc_headers = ['acc_id','barrier_domain','affected_population','standard_or_evidence_anchor','failure_in_conventional_3d','mandatory_mitigation_pattern','cost_and_phase_handoff']
acc_rows = [
    ['ACC-01','Visual / Blind & Low Vision','WHO 1.3B global disabled; screen-reader users','W3C WCAG 2.2 (SC 1.1.1, 2.4.11); XAUR 2021','WebGL/Unity/Unreal canvases lack semantic DOM trees; alt text missing on 3D scenes','Parallel semantic HTML companion panel describing geometry, dimensions, actions & audio transcripts','Moderate eng discipline (Phase 12/14)'],
    ['ACC-02','Motor & Dexterity Impairment','Users with tremors, single-hand, wheelchair/switch users','WCAG 2.2 SC 2.5.7 Dragging Movements & SC 2.5.8 Target Size; XAUR','6DoF dual-hand VR triggers & continuous drag-orbiting impossible without two-hand fine motor grip','Single-click camera presets, full keyboard tab nav, switch support & adjustable target sizes','Moderate UI engineering (Phase 12)'],
    ['ACC-03','Vestibular / Cybersickness','60-95% HMD users; females (g=0.42); migraine/motion sensitive','Saredakis 2020 (5-15.6% dropout); Stanney 2020 (IPD mismatch)','Forced head-bob, smooth joystick turn, sub-30 FPS stutter cause prolonged nausea','Teleport/instant snap transitions, high-contrast horizon, 2D static-card fallback','Low-Moderate UX toggle (Phase 11/12)'],
    ['ACC-04','Auditory & Speech Barriers','Deaf/hard-of-hearing, quiet/public commuters, non-verbal users','WCAG 2.2 captions; XAUR','Spatial voice-only rooms lock out deaf users & mute commuters completely','Real-time auto-captions, visual spatial alerts & full text-chat parity in all rooms','Low-Moderate (STT cost Phase 10/12)'],
    ['ACC-05','Cognitive & Neurodivergent Overload','ADHD, autism, high cognitive load learners','Sweller 1988; Parong/Mayer 2018; Teachers F19 sensory overload','Flashy particle clutter, simultaneous voices & unstructured 360° noise induce distress/poor recall','Calm-mode toggle, mute-all shortcut, pre-training scaffolding & linear step guide','Low design cost (Phase 07/08)'],
    ['ACC-06','Language, Script & Literacy','98% Indic content (IAMAI); RTL Arabic; low-literacy workers','MoSPI CMS:T; IAMAI-Kantar 2025','English-only UIs & broken complex Indic glyph shaping in 3D bitmap fonts','HarfBuzz/RTL native text rendering, regional voice narration, icon-backed flows','Moderate localization cost (Phase 12/17)'],
    ['ACC-07','Economic & Shared-Device Privacy','GSMA 3.1B usage gap; 51.6% rural Indian women no own phone; >50% LMIC disability gap','GSMA 2026; MoSPI CMS:T 2025','Heavy apps & persistent logged-in accounts expose private browsing/shopping on shared family phones','Ephemeral guest links, 1-click unseen exit, zero mandatory local storage','Low architecture discipline (Phase 07/14)'],
]
write_csv('accessibility-barrier-register.csv', acc_headers, acc_rows)

# 37. public-feedback-register.csv (Views 41, 42, 43 unified cleanly — exact 28 items F01-F28 from Batch E!)
txt_e = open(os.path.join(SCRATCH, 'demand_batch_e.md'), encoding='utf-8').read()
fb_headers = ['feedback_id','source_platform','source_url','pub_date','collection_date','relevant_product','participant_context','problem_category','paraphrased_observation','existing_workaround','sentiment','feedback_type','applicability','limitations']
fb_rows = []
for line in txt_e.splitlines():
    if line.startswith('| F') and '|' in line:
        parts = [p.strip() for p in line.split('|')[1:-1]]
        if len(parts) >= 11 and re.match(r'^F\d+$', parts[0]):
            fid, plat, url_cell, pub_dt, acc, prod, obs, pcat, wa, sent, lim = parts[:11]
            urls = re.findall(r'https?://[^\s\)|`>"\']+', url_cell)
            first_u = urls[0] if urls else 'OPEN'
            fb_type = 'Positive' if 'Positive' in sent and 'Negative' not in sent else ('Complaint' if 'Negative' in sent else 'Mixed / Comparative')
            ctx = 'Self-selected public online participant (zero PII recorded)'
            fb_rows.append([fid, plat, first_u, pub_dt, acc, prod, ctx, pcat, obs, wa, sent, fb_type, 'Qualitative theme discovery (NOT prevalence)', lim])
write_csv('public-feedback-register.csv', fb_headers, fb_rows)

# 38. non-user-research.csv (Section 27 taxonomy)
nu_headers = ['nonuser_id','rejection_segment','empirical_evidence_and_scale','affected_groups','severity','temporary_or_structural','potential_mitigation','mitigation_cost','remaining_uncertainty']
nu_rows = [
    ['NU-01','Never used immersive tech / sees no need','Ofcom 2026 UK adults 94% non-VR-gaming; Pew 2024 76% US teens never VR; YouGov 50% call metaverse irrelevant','Mainstream non-gamers, older adults, pragmatic buyers','Very High','Structural (value barrier)','Never pitch "virtual world" — embed instant 3D/AR utility inside normal web tasks','Moderate','Will non-gamers try embedded WebAR for high-cost buys?'],
    ['NU-02','Tried virtual worlds / VR & stopped','Piper Sandler Sp25 ~60% teen VR owners seldom use (4% daily); Horizon VR <200k MAU leak; Rec Room 150M+ shutdown','Early VR buyers, pandemic Zoom-fatigue experimenters','High','Mixed (ergonomic + content)','Browser/mobile first + real recurring non-novelty utility','High','What retention rate holds on non-headset 3D utilities?'],
    ['NU-03','Refuses avatars in work / daily life','Avatar lit P15 (B2B self-consciousness); Hacker News F13; Batch E F14 audio preference','Professionals, advisors, clinicians, executives','High','Structural (social norms)','Make avatars strictly optional; use clean video/voice/document presence','Low','Are photoreal/minimal cursor pointers accepted where cartoons fail?'],
    ['NU-04','Prefers conventional 2D apps (speed)','Web Almanac 2.3MB vs 1-15GB apps; RevenueCat freemium 2.1%; Gather dual-app fatigue F12','Time-pressed consumers, office teams, SMBs','Very High','Structural (convenience)','Only build 3D where spatial scale/sightline/clearance beats 2D','Low (strategic focus)','Where is exact speed vs accuracy crossover threshold?'],
    ['NU-05','Dislikes multiplayer / stranger lobbies','VRChat F08 public vs private split; Freeman 2022 CSCW; Pew/YouGov','Introverts, parents, women, neurodivergent users','High','Structural (social friction)','Private-by-default rooms + N=1 usefulness + zero forced public plaza','Moderate','Can private rooms foster discovery without public plaza spam?'],
    ['NU-06','Cannot afford suitable hardware / data','GSMA 3.1B usage gap; IDC India sub-$100 -59% YoY DRAM spike; Quest 3 = 3-4x India urban wage','India Tier-2/3/rural, LMIC youth, public schools','Very High','Structural (macro income)','<20MB web lite mode, offline bundles, 2D accessible parity','High','Can low-end budget Androids render smooth <20MB WebGL?'],
    ['NU-07','Prefers physical touch / human presence','FAIR Health 4.7-5.2% telehealth plateau; NRF apparel returns 24-30%+; India BYJU\'S->hybrid shift','Apparel/footwear shoppers, patients, K-12 parents, skilled trades','High','Permanent physical reality','Complement physical handoff (seat preview, room check, pre-lab); never replace touch','N/A (accept physical boundary)','Which categories cross "good enough online" threshold?'],
    ['NU-08','Rejects virtual property & recurring subs','Decentraland -89% / Sandbox -95% collapse; Deloitte 41-43% SVOD churn; C+R 74% forget charges','Value-conscious consumers, post-2022 skeptics, micro-SMBs','High','Structural (trust & ROI)','Free entry; utility-only space hosting/event rentals; zero crypto/land speculation','Low','Will non-creators pay any subscription for private virtual spaces?'],
    ['NU-09','Harassment, fraud & platform distrust','I4C India ₹22,495 Cr fraud; VRChat Mixed reviews F26; Roblox grooming F27; Workrooms/Rec Room wipeouts','Parents, women, Indian buyers, enterprise CISOs','Very High','Structural (safety & governance)','Escrow/redress, strict minor separation, zero biometrics, portable exports','Very High (T&S opex)','Cost of human moderation vs consumer fee tolerances'],
    ['NU-10','Businesses refusing virtual stores / pilots','85% YouGov consumers reject brand interaction; Walmart Land closed; Optum/Walmart exited telehealth; ENGAGE XR liquidated','Retail CMOs, enterprise CFOs, SMBs','Very High','Structural (ROI discipline)','Lead with proven cost/return-saving embedded tools (EXP-01/11), not virtual mall booths','Moderate','What payback period (<6-12 mo) unlocks SMB & mid-market budgets?'],
]
write_csv('non-user-research.csv', nu_headers, nu_rows)

# 39. negative-demand-evidence.csv (Views 45 & 46 unified cleanly)
neg_headers = ['neg_id','domain','finding_summary','contradicted_assumption','quantitative_anchor','source_anchor','implication_for_nexup']
neg_rows = [
    ['NEG-01','Platform economics & churn','Rec Room permanently shut down June 1, 2026 despite >150M lifetime players citing unsustainable compute/moderation costs','Assumed scale automatically generates self-sustaining platform unit economics','150M+ players -> June 1, 2026 permanent shutdown','Batch E Rec Room / GamesIndustry.biz','Never scale unmonetized persistent multiplayer capacity ahead of unit contribution'],
    ['NEG-02','Enterprise virtual offices','Meta permanently shut down Horizon Workrooms Feb 16, 2026 (deleting all rooms); Gather ended permanent free tier; Microsoft retired standalone Mesh Dec 2025','Assumed distributed teams want persistent 3D VR avatar offices replacing Zoom/Slack','$19.19B FY25 Reality Labs operating loss on $2.21B rev; Workrooms deleted','Batches B/D/E','Do NOT pitch generic 3D avatar virtual offices; embed spatial tools only for 3D design/twin tasks'],
    ['NEG-03','Speculative digital property','Decentraland (-89%) & The Sandbox (-95%) land floors collapsed into illiquidity; Sandbox parent cut >50% staff Aug 2025','Assumed digital land scarcity creates durable economic ecosystems without core utility','Floor 2.86->0.13 ETH (-95%); 1.73->0.18 ETH (-89%)','Wave 1 CoinGecko; Batch C C155','Reject speculative real estate completely; NexHousing must stand on pure non-speculative utility'],
    ['NEG-04','Brand virtual stores & malls','Walmart wound down Walmart Land / Universe of Play amid TINA.org child-ad complaints; YouGov found ~85% reject brand mingling in virtual worlds; American Apparel left SL','Assumed retail brands will finance persistent virtual storefronts for organic shoppers','~85% YouGov brand rejection; Walmart Land closed; 37%->0 in empty malls','Wave 1 Marketing Dive; Batch E YouGov; P03 S24','Shift immersive commerce from standalone virtual malls to embedded checkout/fit/assisted tools'],
    ['NEG-05','Education presence penalty','Makransky et al. (2019) & Parong/Mayer (2018) RCTs show unguided VR raises EEG cognitive load & reduces conceptual learning test scores vs 2D PC','Assumed higher 3D immersion automatically yields superior learning outcomes','n=52 EEG: higher presence (d=1.30), higher load (d=0.59), LOWER learning (d=0.80)','Wave 2 Makransky 2019 / Parong 2018','Use 3D strictly for spatial/procedural mastery paired with pre-training & instructor debrief'],
    ['NEG-06','Creator income inequality','UEFN 2024 review: ~81.6% of 70k creators earned <$100; Roblox RDC 2026 median DevEx only $1,500/yr among eligible cash-out participants','Assumed creator ecosystems naturally deliver broad middle-class incomes','UEFN 12,909/70,000 >=$100; Roblox median $1,500 vs top-10 avg $65.7M','Wave 1 & 3 Epic/Roblox','Be rigorously honest: never market NexEngine creation as guaranteed livelihood without buyer liquidity'],
    ['NEG-07','Immersive employment demand','Revelio Labs tracked an 81% collapse in monthly "metaverse" job postings in Apr-Jun 2022, pivoting to AI; ILO warns developing gig workers face "disruption without dividend"','-81% metaverse job crash; World Bank unpaid bidding depresses gig pay','ILO GenAI / Revelio Labs / World Bank','Batch H & Wave 1/2','Separate job-seeker income desire from verified employer willingness to pay for immersive work'],
    ['NEG-08','Consumer apparel VTO & telehealth','Apparel SMBs disable buggy 3D VTO widgets (F16) preferring static AI photos; FAIR Health telehealth plateaued at 4.7-5.2% US claims; Optum/Walmart exited virtual care','Assumed universal consumer preference for virtual try-on & virtual clinics across all categories','4.7-5.2% telehealth share; Optum/Walmart virtual exits','Batch E F16-F18; Wave 2 FAIR Health / Trilliant','Target rigid geometry/scale (furniture, eyewear, watches, engineering) — avoid soft apparel & clinical visits'],
    ['NEG-09','India paid edtech & consumer ceilings','BYJU\'S collapsed into NCLT insolvency ($22B->~0); 50k+ layoffs; HCES rural entertainment ~₹42/mo; I4C ₹22,495 Cr fraud; sub-$100 phones -59% YoY','Assumed booming smartphone ownership (~85.5% HH) converts readily to paid 3D consumer/K-12 apps','₹42/₹119 mo HCES ent.; 71% OTT bundled; 51.6% rural women no personal phone','Batch H MoSPI/I4C/IDC/BYJU\'S','Design ultra-lightweight mobile web (<20MB) anchored on B2B/institutional utility or micro-sachet rails'],
    ['NEG-10','VR hardware adoption & institutional fragility','ENGAGE XR liquidated Sept 2026 after 1 large client dropped; PTC sold Vuforia & ThingWorx; HoloLens 2 discontinued; 94% UK adults don\'t VR game; 60% US teen VR owners seldom use','Assumed VR headset ubiquity & steady multi-year B2B XR software renewals','ENGAGE XR €1.9M -> liquidation; Ofcom 94% non-VR; Piper 60% seldom use','Batches B/D/E','Eliminate VR headset dependency; validate multi-year customer diversification & portable exports'],
]
write_csv('negative-demand-evidence.csv', neg_headers, neg_rows)

# 40. demand-evidence-maturity.csv (5 separate axes D0-D8 for all 17 families + 4 NexUP systems + Integrated Ecosystem)
mat_headers = ['entity_id','entity_type','entity_name','problem_evidence_level','solution_evidence_level','payment_evidence_level','retention_evidence_level','nexup_specific_evidence_level','evidence_justification_and_limits']
mat_rows = [
    ['AP01','Application Family','Layout sign-off (Architecture/Real Estate)','D4','D5','D5','D4','D0','Birmingham GBP 2M BIM; Matterport $1.6B acq; Coban g>1.0; Zillow exit flags dependency; D0 NexUP'],
    ['AP02','Application Family','Equipment review (Engineering/Industrial)','D4','D5','D5','D5','D0','BMW Virtual Factory, Siemens/Omniverse, PTC CAD/PLM; Vuforia sale shows AR limits; D0 NexUP'],
    ['AP03','Application Family','Accessible preview & seat sightlines','D4','D5','D5','D4','D0','3DDV Secutix/FC Barcelona; Matterport hotels; accessibility scan upkeep unverified; D0 NexUP'],
    ['AP04','Application Family','Support triage (Parts/Repair)','D4','D4','D4','D4','D0','BLS $21.53/hr contact center; D365 Remote Assist EOL Dec 2026 favors lightweight photo/video; D0 NexUP'],
    ['AP05','Application Family','Assessed rehearsal (Edu & Hazardous Safety)','D4','D5','D5','D4','D0','Ofgem £600k, Swansea £750k, Labster $5k+, Immersive Labz; Makransky 2019 load caveat; D0 NexUP'],
    ['AP06','Application Family','Physical performance (Clinical/Tactile)','D3','D2','D4','D4','D0','FAIR Health 4.7-5.2% telehealth plateau & Optum exit prove physical touch stays primary; D0 NexUP'],
    ['AP07','Application Family','Record completion (Admin/Forms)','D2','D1','D4','D4','D0','Standard web portals + WCAG 2.2 strictly beat 3D avatar counters; zero D5 proof; D0 NexUP'],
    ['AP08','Application Family','Community gathering & persistent rooms','D4','D5','D5','D4','D0','VRChat 79.6k peak, SL $650M, Cluster 35M vs Rec Room/Workrooms/Altspace closures; D0 NexUP'],
    ['AP09','Application Family','Interactive publishing & AI/3D creation','D4','D5','D5','D4','D0','Roblox $1.5B DevEx, UEFN $352M, Meshy >$100M ARR, Fab 88/12 vs severe Pareto skew; D0 NexUP'],
    ['AP10','Application Family','Civic alternatives & planning','D4','D4','D4','D3','D0','Municipal planning/GIS spend exists; mandatory WCAG 2.2 written fallbacks; episodic use; D0 NexUP'],
    ['AP11','Application Family','Private consultation (Legal/Tax/Medical)','D3','D2','D4','D4','D0','Zoom/Calendly/LinkedIn spend massive; avatars & 3D rejected in sensitive B2B consults; D0 NexUP'],
    ['AP12','Application Family','Live performance & shared events','D4','D5','D5','D3','D0','Ticketmaster $3.1B, Cluster 35M, Fortnite concerts vs Wave VR retreat; high fixed burn; D0 NexUP'],
    ['AP13','Application Family','Custom fit & scale preview (Furniture/Eyewear/Maker)','D4','D5','D5','D4','D0','NRF 19.3% returns, VTO -27% returns, IKEA Kreativ, Shopify 3D vs cloth/shade limits; D0 NexUP'],
    ['AP14','Application Family','Group choice & social shopping','D3','D3','D3','D2','D0','Walmart Land shut down; 85% YouGov brand rejection; Roblox-Shopify margin unverified; D0 NexUP'],
    ['AP15','Application Family','Job preview & talent matching','D4','D3','D4','D3','D0','Upwork $4.03B, LinkedIn $19.8B vs -81% metaverse jobs; 3D preview vs 3-min video untested; D0 NexUP'],
    ['AP16','Application Family','Handoff planning (Logistics/Warehouse)','D4','D4','D4','D3','D0','BMW/Siemens planning twins active; live warehouse shift ops strictly stay in 2D WMS; D0 NexUP'],
    ['AP17','Application Family','Exhibit interpretation (Museums/Heritage)','D3','D4','D4','D2','D0','Cultural digitization grants exist; post-grant hosting churn & low repeat visits; D0 NexUP'],
    ['SYS-WORLD','Internal System','NexWorld (Persistent Shared World)','D4','D4','D4','D3','D0','Roblox/SL/VRChat prove gaming/niche social demand; generic mall/office worlds closed; D0 NexUP'],
    ['SYS-ENGINE','Internal System','NexEngine (Creation & Publishing Tools)','D4','D5','D5','D4','D0','Unity/Unreal/Roblox/Meshy prove huge tool demand; Pareto creator pay & fee trust limits; D0 NexUP'],
    ['SYS-HOUSING','Internal System','NexHousing (Virtual Property Admin)','D3','D5','D5','D4','D0','SL regions ($4-$199) & Realms ($3.99-$29.99) prove utility rent; crypto land crashed -89%/-95%; D0 NexUP'],
    ['SYS-NODES','Internal System','NexNodes (Identity/Payments/Sync/Integrations)','D4','D5','D5','D5','D0','Upwork/Escrow/Stripe/UPI/3DDV API prove strong transaction/escrow spine independent of 3D; D0 NexUP'],
    ['ECO-FULL','Integrated Vision','Approach D (All-in-One Persistent World vs C/A)','D3','D2','D2','D2','D0','No single all-domain consumer+B2B persistent world proven profitable at scale; Approach C favored; D0 NexUP'],
]
write_csv('demand-evidence-maturity.csv', mat_headers, mat_rows)

# 41. application-demand-assessment.csv & 42. opportunity-prioritization.csv & 43. prioritization-sensitivity.csv
# Evaluate ALL 105 cases (DAX001-DAX095 + DAX096-DAX105) across all 20 Section 28 dimensions!
with open(os.path.join(REPO_ROOT, 'research/02-global-industry-application-discovery/23-datasets/detailed-industry-applications.csv'), encoding='utf-8') as f:
    da_95 = list(csv.DictReader(f))
with open(os.path.join(REPO_ROOT, 'research/02-global-industry-application-discovery/23-datasets/application-family-relationships.csv'), encoding='utf-8') as f:
    afr_95 = {r['application_id']: r['application'] for r in csv.DictReader(f)}

# 20 ordinal dimensions (1=Low/Weak/Hard, 2=Moderate, 3=High/Strong/Easy, U=Unknown; for risk/barriers we store raw 1-3 where 3=HIGH barrier/burden, and invert cleanly when scoring attractiveness!)
# Format per AP family: 20 dims:
# d1_prob_exist, d2_prob_sev, d3_prob_freq, d4_existing_spend, d5_buyer_id, d6_buyer_auth, d7_wtp_evid,
# d8_alt_dissat, d9_imm_val, d10_soc_val, d11_pers_val, d12_eco_val, d13_repeat_use,
# d14_switch_barrier (3=high barrier), d15_dev_access (3=broadly accessible/web-lite, 1=heavy/narrow),
# d16_impl_burden (3=heavy burden), d17_creator_effort (3=heavy), d18_worker_opp (3=strong paid opp),
# d19_maint_cost (3=heavy), d20_evid_qual (3=high, 2=med, 1=low)
ap_dim_profiles = {
    'AP01': [3,3,2,3,3,3,3, 2,3,2,3,2,2, 2,2,2,2,3,2,2], # Layout sign-off (Category A/B)
    'AP02': [3,3,2,3,3,3,3, 2,3,2,3,2,3, 3,2,3,3,3,2,3], # Equipment review (Category A/B)
    'AP03': [3,2,2,3,3,2,2, 3,3,1,2,2,2, 2,3,2,2,2,2,2], # Accessible preview / seats (Category A/B)
    'AP04': [3,2,3,3,3,2,2, 2,2,1,2,2,3, 2,3,2,2,2,2,2], # Support triage (Category B/E)
    'AP05': [3,3,3,3,3,2,3, 2,2,2,2,2,3, 2,2,2,2,2,2,3], # Assessed rehearsal / safety (Category A/B)
    'AP06': [2,2,2,3,3,2,1, 1,1,1,1,1,2, 3,3,2,1,1,1,3], # Physical performance (Category E - conv sufficient)
    'AP07': [2,1,3,3,3,2,1, 1,1,1,1,1,3, 3,3,2,1,1,1,3], # Record completion (Category E - conv sufficient)
    'AP08': [2,2,3,2,2,2,2, 2,2,3,3,2,3, 3,2,2,2,1,3,2], # Community gathering (Category C)
    'AP09': [3,2,3,3,2,2,3, 2,3,2,3,3,3, 2,2,2,2,3,2,3], # Interactive publishing / AI creation (Category A/C)
    'AP10': [3,2,1,2,3,2,2, 2,3,2,2,1,1, 2,3,2,2,2,2,2], # Civic alternatives (Category B/C)
    'AP11': [2,2,3,3,3,3,1, 1,1,1,1,1,3, 3,3,2,1,1,1,3], # Private consultation (Category E)
    'AP12': [2,2,2,3,3,2,2, 2,2,3,1,2,2, 2,2,3,3,2,3,2], # Live performance (Category C/D)
    'AP13': [3,3,3,3,3,3,3, 3,3,1,2,2,2, 2,3,2,2,2,2,3], # Custom fit / furniture / eyewear (Category A/B)
    'AP14': [2,1,2,2,2,2,1, 1,2,2,1,1,1, 3,2,3,2,1,3,2], # Group social shopping (Category D/E)
    'AP15': [3,2,2,3,3,2,1, 2,2,1,1,2,2, 2,2,2,2,1,2,2], # Job preview (Category C)
    'AP16': [2,2,2,3,3,2,2, 1,2,2,2,1,2, 3,2,3,2,1,2,2], # Handoff planning (Category E/B)
    'AP17': [2,2,1,2,3,2,2, 2,3,2,2,1,1, 2,3,2,2,2,2,2], # Exhibit interpretation (Category C)
}

# Specific overrides for standout discovered / nuance-adjusted cases
case_overrides = {
    'DAX004': ([2,2,1,'U',2,2,'U', 2,2,1,1,1,1, 2,1,2,2,1,2,1], 'G'), # Mining/quarrying orientation (insufficient demand evidence)
    'DAX006': ([2,2,1,'U',2,2,'U', 2,2,1,1,1,1, 2,1,2,2,1,2,1], 'G'), # Extraction site restoration (insufficient evidence)
    'DAX009': ([2,1,1,'U',2,2,'U', 1,2,1,1,1,1, 2,2,2,2,1,2,1], 'G'), # Bakery centerpiece layout (insufficient commercial evidence)
    'DAX013': ([3,2,3,3,3,3,2, 2,1,1,1,1,2, 2,3,3,3,2,3,2], 'F'), # Apparel hem/garment fit (cloth-drape physics failure F16-18!)
    'DAX019': ([2,2,2,2,2,2,1, 2,2,1,1,1,2, 2,3,2,2,1,2,2], 'C'), # Chemical/paint color under screen lighting (shade mismatch F17)
    'DAX085': ([2,1,2,2,2,2,1, 1,1,1,1,1,2, 3,2,3,2,1,2,2], 'E'), # Haircut styling preview (tactile hair texture & live stylist beat 3D)
    'DAX088': ([1,1,1,'U',2,2,'U', 1,2,2,1,1,1, 2,2,2,2,1,2,1], 'G'), # Extraterritorial organizations exhibit (insufficient evidence)
    'DAX096': ([3,3,3,3,3,3,3, 3,3,1,1,2,2, 1,3,1,2,1,1,3], 'A'), # Eyewear/watch WebAR
    'DAX097': ([3,2,3,3,3,3,3, 2,3,1,2,1,3, 2,2,2,1,1,1,2], 'B'), # Multi-monitor MR workspace
    'DAX098': ([3,3,2,3,3,3,3, 3,3,2,3,2,2, 2,2,3,2,2,2,3], 'A'), # Hazardous energy substation VR (Ofgem)
    'DAX099': ([3,3,3,3,3,2,3, 3,3,1,2,3,3, 1,3,2,2,3,2,3], 'A'), # AI 3D authoring (Meshy)
    'DAX100': ([3,2,2,3,3,3,3, 3,3,1,2,2,2, 1,3,2,2,1,1,3], 'A'), # Stadium 3D seat selection (3DDV)
    'DAX101': ([3,3,3,3,3,2,3, 3,3,2,2,2,3, 2,2,2,2,2,2,2], 'B'), # Medical/AYUSH anatomy (Immersive Labz)
    'DAX102': ([2,2,3,2,2,2,2, 2,2,3,3,2,3, 3,2,2,2,1,3,2], 'C'), # Social belonging clubrooms (VRChat)
    'DAX103': ([3,3,2,3,3,3,3, 3,3,2,2,2,2, 2,3,2,2,2,2,3], 'A'), # Furniture room-scale AR (IKEA Kreativ)
    'DAX104': ([3,3,1,3,3,3,3, 3,3,1,2,2,1, 2,3,2,2,2,2,3], 'A'), # Real estate pre-visit walkthrough (Matterport)
    'DAX105': ([3,3,3,2,2,2,1, 2,2,2,2,2,2, 2,1,2,2,2,2,2], 'F'), # India regional vocational on budget phone (high affordability/hardware barrier F!)
}

ass_headers = [
    'case_id','ap_family','industry','specific_application','d01_prob_exist','d02_prob_sev','d03_prob_freq',
    'd04_existing_spend','d05_buyer_id','d06_buyer_auth','d07_wtp_evid','d08_alt_dissat','d09_imm_val',
    'd10_soc_val','d11_pers_val','d12_eco_val','d13_repeat_use','d14_switch_barrier','d15_dev_access',
    'd16_impl_burden','d17_creator_effort','d18_worker_opp','d19_maint_cost','d20_evid_qual','preliminary_category'
]
ass_rows = []
all_105_meta = []

for r in da_95:
    cid = r['id']
    ap = afr_95[cid]
    if cid in case_overrides:
        dims, cat = case_overrides[cid]
        dims = list(dims)
    else:
        dims = list(ap_dim_profiles[ap])
        if ap in ('AP01','AP02','AP13'):
            cat = 'A'
        elif ap in ('AP03','AP04','AP05','AP10'):
            cat = 'B'
        elif ap in ('AP08','AP09','AP12','AP15','AP17'):
            cat = 'C'
        elif ap in ('AP14',):
            cat = 'D'
        else:
            cat = 'E'
        if cid in ('DAX001','DAX002','DAX005'):
            cat = 'B'
    ass_rows.append([cid, ap, r['industry'], r['workflow'] + ': ' + r['specific_problem'][:65]] + dims + [cat])
    all_105_meta.append((cid, ap, r['industry'], r['specific_problem'][:65], dims, cat))

# Helper to compute mean skipping 'U' (never treating missing 'U' as zero!)
def mean_known(vals):
    known = [v for v in vals if isinstance(v, (int, float))]
    return sum(known) / len(known) if known else 1.0

def num_or_neutral(v, neutral=1.5):
    return float(v) if isinstance(v, (int, float)) else neutral

# Add DAX096..DAX105
extra_meta = [
    ('DAX096','AP13','IS47','Eyewear/watch/jewelry mobile WebAR fit check'),
    ('DAX097','AP08','IS62','Virtual multi-monitor workspace for remote travelers'),
    ('DAX098','AP05','IS35','Hazardous electrical substation & gas safety VR training'),
    ('DAX099','AP09','IS74','AI-assisted 3D mesh prototyping & low-poly web export'),
    ('DAX100','AP03','IS93','Interactive 3D stadium seat sightline checkout widget'),
    ('DAX101','AP05','IS85','Cadaver-free 3D anatomy & AYUSH clinical rehearsal'),
    ('DAX102','AP08','IS94','Private social belonging clubrooms for distant/neurodivergent groups'),
    ('DAX103','AP14','IS47','Room-scale furniture clearance & dyad placement AR'),
    ('DAX104','AP01','IS68','True-scale residential/commercial pre-lease walkthrough'),
    ('DAX105','AP05','IS85','Indic-language <20MB vocational micro-training on budget phones'),
]
for cid, ap, ind, desc in extra_meta:
    dims, cat = case_overrides[cid]
    ass_rows.append([cid, ap, ind, desc] + dims + [cat])
    all_105_meta.append((cid, ap, ind, desc, dims, cat))

write_csv('application-demand-assessment.csv', ass_headers, ass_rows)

# Build opportunity-prioritization.csv & prioritization-sensitivity.csv
# Explicit transparent scoring formula (documented in methodology & report!):
#   customer_attract = avg(d1, d2, d3, d8, d9, d13, d15)  [1.00 - 3.00]
#   business_attract = avg(d4, d5, d6, d7, (4-d16), (4-d19))
#   worker_attract   = avg(d18, (4-d14), d15)
#   creator_attract  = avg((4-d17), d9, d12)
#   commercial_pot   = 0.35*d4 + 0.35*d7 + 0.15*d13 + 0.15*(4-d16)
#   social_useful    = 0.40*d1 + 0.30*d10 + 0.30*d15
#   adoption_risk    = avg(d14, (4-d15), d16, d19)   [higher = HIGHER risk!]
#   baseline_composite = 0.25*customer_attract + 0.30*business_attract + 0.15*commercial_pot + 0.15*social_useful + 0.15*(4-adoption_risk)
prio_headers = [
    'case_id','ap_family','industry','opportunity_summary','preliminary_category',
    'customer_attractiveness','business_attractiveness','worker_attractiveness','creator_attractiveness',
    'company_commercial_potential','social_usefulness','adoption_risk','evidence_confidence',
    'baseline_score','baseline_rank','strongest_counterargument'
]
prio_raw = []
for cid, ap, ind, desc, d, cat in all_105_meta:
    # d is 0-indexed list of 20 dims; handle 'U' cleanly without treating 'U' as 0!
    cust = mean_known([d[0],d[1],d[2],d[7],d[8],d[12],d[14]])
    biz  = mean_known([d[3],d[4],d[5],d[6],(4-d[15]),(4-d[18])])
    wrk  = mean_known([d[17],(4-d[13]),d[14]])
    cre  = mean_known([(4-d[16]),d[8],d[11]])
    comm = 0.35*num_or_neutral(d[3]) + 0.35*num_or_neutral(d[6]) + 0.15*num_or_neutral(d[12]) + 0.15*(4-d[15])
    soc  = 0.40*num_or_neutral(d[0]) + 0.30*num_or_neutral(d[9]) + 0.30*num_or_neutral(d[14])
    risk = (d[13]+(4-d[14])+d[15]+d[18]) / 4.0
    conf_lbl = 'High' if d[19]==3 else ('Medium' if d[19]==2 else 'Low')
    base_sc = 0.25*cust + 0.30*biz + 0.15*comm + 0.15*soc + 0.15*(4.0-risk)
    prio_raw.append({
        'cid': cid, 'ap': ap, 'ind': ind, 'desc': desc, 'cat': cat,
        'cust': cust, 'biz': biz, 'wrk': wrk, 'cre': cre, 'comm': comm, 'soc': soc,
        'risk': risk, 'conf': conf_lbl, 'base': base_sc, 'd': d
    })

prio_sorted = sorted(prio_raw, key=lambda x: (-x['base'], x['cid']))
prio_rows = []
for rk, item in enumerate(prio_sorted, 1):
    cat_note = {
        'A':'Strong existing spend/problem — must still beat standalone WebAR/CAD/Meshy without mall bloat',
        'B':'Real problem — requires low friction & proof that 3D improves decisions over 2D',
        'C':'Promising niche — awaits direct user retention & willingness-to-pay tests',
        'D':'High novelty/branding skew — weak durable commercial justification',
        'E':'Existing 2D/physical alternatives faster, safer, and cheaper — recommend conventional route',
        'F':'Acute device, bandwidth, or affordability barrier blocks current deployment for target segment',
        'G':'Insufficient external evidence',
    }[item['cat']]
    prio_rows.append([
        item['cid'], item['ap'], item['ind'], item['desc'], item['cat'],
        f"{item['cust']:.2f}", f"{item['biz']:.2f}", f"{item['wrk']:.2f}", f"{item['cre']:.2f}",
        f"{item['comm']:.2f}", f"{item['soc']:.2f}", f"{item['risk']:.2f}", item['conf'],
        f"{item['base']:.2f}", rk, cat_note
    ])
write_csv('opportunity-prioritization.csv', prio_headers, prio_rows)

# Sensitivity across 5 distinct weight profiles
sens_headers = ['case_id','ap_family','preliminary_category','rank_baseline','rank_wtp_heavy','rank_access_india_heavy','rank_ecosystem_heavy','rank_low_risk_evid_heavy','max_rank_shift','stability_flag']
def rank_map(fn):
    ordered = sorted(prio_raw, key=lambda x: (-fn(x), x['cid']))
    return {it['cid']: i for i, it in enumerate(ordered, 1)}

r_base = rank_map(lambda x: x['base'])
r_wtp  = rank_map(lambda x: 0.15*x['cust'] + 0.40*x['biz'] + 0.35*x['comm'] + 0.05*x['soc'] + 0.05*(4-x['risk']))
r_acc  = rank_map(lambda x: 0.25*x['cust'] + 0.15*x['biz'] + 0.10*x['comm'] + 0.25*x['soc'] + 0.25*x['d'][14])
r_eco  = rank_map(lambda x: 0.20*x['cust'] + 0.20*x['biz'] + 0.30*((x['d'][9]+x['d'][10]+x['d'][11])/3.0) + 0.15*x['cre'] + 0.15*x['comm'])
r_risk = rank_map(lambda x: 0.15*x['cust'] + 0.25*x['biz'] + 0.35*(4-x['risk']) + 0.25*x['d'][19])

sens_rows = []
for item in prio_sorted:
    cid = item['cid']
    rks = [r_base[cid], r_wtp[cid], r_acc[cid], r_eco[cid], r_risk[cid]]
    shift = max(rks) - min(rks)
    stab = 'High sensitivity (weight-dependent)' if shift >= 25 else ('Moderate sensitivity' if shift >= 10 else 'Stable ranking')
    sens_rows.append([cid, item['ap'], item['cat'], rks[0], rks[1], rks[2], rks[3], rks[4], shift, stab])
write_csv('prioritization-sensitivity.csv', sens_headers, sens_rows)

# 44. primary-research-sampling-plan.csv (0 collected!)
samp_headers = ['cohort_id','cohort_name','method_type','planned_sample_range','sample_size_rationale','stratification_rules','exclusion_and_anti_bias_rules','execution_status','collected_responses']
samp_rows = [
    ['SMP-01','Individual consumers (General/Shoppers/Social)','Qualitative remote interview','12-18','Stop after 3 consecutive interviews with zero new problem codes','Age, budget Android vs laptop, >=30% non-gamers, metro/tier-2/3','Exclude XR vendors; ask past 90-day behaviour BEFORE mentioning 3D/NexUP','PENDING (Not Authorized)',0],
    ['SMP-02','Students, teachers & parents','Qualitative remote interview','12-18 (4-6 each)','Role-separated saturation across K-12/HEI/ITI','Public vs private, urban vs non-metro, shared device check','No under-18 interviews without formal ethics & verified guardian consent','PENDING (Not Authorized)',0],
    ['SMP-03','Workers & freelancers','Qualitative remote interview','12-18','Separate salaried remote, freelancers, tutors, unemployed youth','Upwork/Fiverr active vs offline/direct workers','Separate worker earnings desire from verified employer pay','PENDING (Not Authorized)',0],
    ['SMP-04','Creators & developers','Qualitative remote interview','12-16','Split nontechnical (teachers/SMBs) vs pro 3D/game devs','Unity/Unreal/Godot/WebGL vs Roblox/UEFN vs Canva/SMB','Exclude employees; measure real net earnings after costs/time','PENDING (Not Authorized)',0],
    ['SMP-05','Small businesses & retailers','Qualitative remote interview','12-16','Retail categories (apparel, furniture, eyewear, local trade)','Micro owner-operator vs multi-store omnichannel','Verify actual return/RTO logs & staff time before pitching 3D','PENDING (Not Authorized)',0],
    ['SMP-06','Enterprise & institutional buyers','Qualitative remote interview','8-12 (buying committees)','Must span champion + budget holder + IT/security/procurement veto','Manufacturing, L&D, universities, vocational institutes','Require veto-role participation (CISO/procurement), not innovation champions only','PENDING (Not Authorized)',0],
    ['SMP-07','Active & churned virtual world users','Qualitative remote interview','10-14 (oversample churn)','Diagnose post-novelty return vs abandonment mechanisms','Active >=1/mo vs stopped >=6 mos ago across SL/VRChat/Roblox/Workrooms','At least 50% churned users to avoid survivor bias','PENDING (Not Authorized)',0],
    ['SMP-08','Non-users & accessibility participants','Qualitative remote interview','10-14','Prevent tech-enthusiast & ableist sampling blind spots','Zero VR/avatar interest, screen-reader/motor/motion sensitive, shared phone','Include assistive-technology users evaluating 2D vs 3D fallback','PENDING (Not Authorized)',0],
    ['SMP-09','Representative consumer survey (per country/tier stratum)','Quantitative probability/weighted survey','500-600 per stratum (n=385 @ +-5% MOE x DEFF ~1.4)','n=z^2*p*(1-p)/e^2 at p=0.5, 95% CI, adjusted for design effect','Region, India Tier-1/2/3/rural (w/ phone/assisted supplement), age, gender','Attention check, speeder filter, >=25% non-users; NEVER treat convenience polls as representative','PENDING (Not Authorized)',0],
    ['SMP-10','Stated WTP / Discrete Choice (DCE / Van Westendorp)','Quantitative stated-choice survey','300-400 verified target buyers per currency/offer','Orme CBC guideline (n*t*a/c >= 500-1,000); separate INR vs USD vs GBP/EUR','Verified 90-day category buyers only; include explicit "None/Keep incumbent" opt-out','Stated preference carries hypothetical bias (1.5-3x high) — calibrate in paid pilot','PENDING (Not Authorized)',0],
]
write_csv('primary-research-sampling-plan.csv', samp_headers, samp_rows)

# 45. interview-question-bank.csv (All 17 groups from Section 29)
iq_headers = ['iq_id','interview_group','question_sequence','unbiased_behavioural_question','purpose_and_evidence_target','leading_trap_avoided']
iq_rows = [
    ['IQ-01','01 Individual Consumers','Part 1 (Past)','Walk me through the last time you returned an online item or abandoned checkout over size/fit uncertainty. What did it cost you?','Measure real problem frequency, return cost & workaround (D2-D4)','Avoids "Would you love 3D virtual shopping?"'],
    ['IQ-02','02 Students','Part 1 (Past)','Describe the last practical or spatial topic you struggled to learn remotely. What did you try, and did data or phone storage ever block you?','Identify learning friction & device constraints','Avoids "Would you use a VR classroom?"'],
    ['IQ-03','03 Teachers & Instructors','Part 1 (Past)','Walk me through preparing your last visual/practical lesson: how many minutes did prep take, and what happened to the last edtech tool you abandoned?','Quantify prep time burden & MDM/churn triggers','Avoids pitching custom 3D editors prematurely'],
    ['IQ-04','04 Parents & Guardians','Part 1 (Past)','Tell me about the last app or platform you blocked or deleted for your child, and which educational subscription you currently renew.','Identify safety vetoes & real household WTP','Never interview minors directly without guardian consent/ethics'],
    ['IQ-05','05 Workers (Salaried/Remote)','Part 1 (Past)','Describe the last remote meeting or design handoff where misunderstanding caused rework. How did your team resolve it?','Distinguish real spatial failure from routine Zoom fatigue','Avoids "Would you switch to avatar offices?"'],
    ['IQ-06','06 Freelancers','Part 1 (Past)','For your last completed paid project, how many hours went to unpaid pitching/revisions and what % went to fees/withdrawals?','Measure gross-to-net leakage & client dependency','Avoids conflating earning desire with buyer demand'],
    ['IQ-07','07 Nontechnical Creators','Part 1 (Past)','Tell me about the last website, store, or visual lesson you tried to build yourself. Where did you get stuck or pay someone else?','Test authoring ceiling before building NexEngine','Avoids assuming DIY creation succeeds'],
    ['IQ-08','08 Software & 3D Developers','Part 1 (Past)','On your last published 3D/web project, what took the most unexpected debugging hours, and why did you choose that engine?','Capture toolchain switching costs & lock-in fears','Avoids assuming developers leave Godot/Three.js'],
    ['IQ-09','09 Small Business Owners','Part 1 (Past)','Walk me through your last three failed online customer inquiries or COD returns. Who updates your catalog right now and how many minutes a week?','Measure real catalog labor & RTO pain','Avoids pitching monthly virtual store rent blindly'],
    ['IQ-10','10 Retailers & Merchants','Part 1 (Past)','What are your exact return rates by category, and if you tested 3D/AR or live video, what happened to margin and page speed after 90 days?','Audit actual merchant economics & script-bloat risks','Avoids trusting vendor case-study hype'],
    ['IQ-11','11 Enterprise Buyers','Part 1 (Past)','Walk through your last >$10k software/training contract from problem to signature, naming every stakeholder who held veto power (CISO/Legal/CFO).','Map true buying committee & pilot-purgatory killers','Avoids stopping at innovation-lab champions'],
    ['IQ-12','12 Educational Institutions','Part 1 (Past)','Recall an educational software or VR purchase that was NOT renewed after year one. What metric or operational failure killed it?','Capture institutional churn causes (ENGAGE XR lesson)','Avoids counting one-off grants as recurring SaaS'],
    ['IQ-13','13 Training Providers','Part 1 (Past)','Compare completion and practical exam pass rates between your last video cohort and hands-on workshop cohort. Where is simulation allowed?','Verify physical accreditation boundaries','Avoids assuming virtual replaces practical licensing'],
    ['IQ-14','14 Existing Virtual World Users','Part 1 (Past)','Think of the last time you logged into a virtual world voluntarily. What triggered it, and what would you lose if it shut down tomorrow?','Isolate true retention triggers & non-speculative value','Avoids vanity registration counts'],
    ['IQ-15','15 Former Virtual World Users','Part 1 (Past)','Think back to the month you stopped using [platform]. Was it friends leaving, setup fatigue, nausea, harassment, cost, or nothing useful left?','Diagnose post-novelty churn honestly','Never dismiss churn as "lack of user education"'],
    ['IQ-16','16 Non-Users & Rejectors','Part 1 (Reaction)','When you see 3D/avatar-based tools for shopping or meetings, what immediately makes you say no, and what current tool works better for you?','Validate structural rejection & Approach A strength','Avoids pressuring rejectors to validate 3D'],
    ['IQ-17','17 Accessibility Participants','Part 1 (Past)','Walk me through the last interactive website or 3D/video service that blocked you independently. What fallback let you finish the task?','Identify hard WCAG/XAUR & vestibular failures','Avoids treating accessibility as late cosmetic polish'],
]
write_csv('interview-question-bank.csv', iq_headers, iq_rows)

# 46. survey-question-bank.csv
sq_headers = ['sq_id','module','question_text','response_options','bias_control_note','target_analysis']
sq_rows = [
    ['SQ-01','S1 Screening','Which primary device do you personally use most often for online tasks?','Budget Android (<4GB) | Mid Android (4-8GB) | Flagship | Shared family phone | Integrated laptop | GPU PC | VR headset | Don\'t know','Non-leading hardware inventory','Segment device capability floor'],
    ['SQ-02','S2 Incidence','In the past 90 days, how often did you return or abandon an online purchase because you could not judge its size, fit, or appearance?','Never | Once | 2-3 times | Monthly+ | Weekly+','Exact 90-day behavioural recall (no hypotheticals)','Problem frequency baseline (D2)'],
    ['SQ-03','S2 Spend','Over the past 12 months, how much did you personally spend on digital subscriptions or apps in this category (in local currency)?','Zero/Free only | Band 1 | Band 2 | Band 3 | Paid by employer/school | Prefer not to say','Currency-localized; distinguishes payer vs user','Existing expenditure (D4)'],
    ['SQ-04','S3 Exposure','What is your past experience with 3D virtual worlds or VR platforms?','Never heard | Heard, never tried | Tried & stopped | Few times/yr | Monthly | Weekly+','Neutral past exposure check','Quantify non-user & churn rates'],
    ['SQ-05','S3 Abandonment','If you tried a virtual world or VR headset and stopped, what were your top 3 reasons?','Hardware/cost | Motion sickness | Slow/battery | Friends left | Empty spaces | Safety/harassment | Privacy | Simpler 2D faster | Price | Shutdown | Other','Randomized non-judgmental list','Rejection & churn prevalence'],
    ['SQ-06','S4 Ecosystem A/B/C/D','For [specific task], which neutrally described option (effort/install/privacy disclosed) would you actually choose tomorrow?','Opt A (2D web link) | Opt B (Embedded 3D viewer) | Opt C (Connected 3D apps) | Opt D (Single persistent world) | None / physical visit','Effort & download size disclosed fairly; randomized A-D order','Test Approach D vs C/B/A preference'],
    ['SQ-07','S4 Identity Split','How comfortable are you using the same profile/avatar across work, learning, shopping, and socializing with friends?','1 Strongly prefer separate -> 5 Strongly prefer single | Would not use an avatar','Explicit avatar opt-out included','Test H1/BEN-01 identity conflict'],
    ['SQ-08','S5 B2B Veto','In your organization, who can block or reject a new software/training tool purchase even if team members like it?','CISO/IT Security | Legal/Privacy | CFO/Finance | Procurement | Union/Compliance | Line Manager | None','Captures buying committee veto structure','Map institutional adoption bottlenecks'],
    ['SQ-09','WTP-DCE','Choice task: Select Preferred Offer vs Opt-Out across Format (2D/B/C/D), Load (<20MB/500MB), Privacy (Guest/Aliased/Unified), Remedy & Local Price','Profile 1 | Profile 2 | Neither (stay with existing free/current tool)','Mandatory opt-out prevents forced WTP','Calibrate tradeoff utilities & price elasticity'],
]
write_csv('survey-question-bank.csv', sq_headers, sq_rows)

# 47. concept-testing-register.csv & 48. future-experiment-register.csv
ct_headers = ['concept_id','concept_pair_or_route','target_segment','neutral_card_summary','disclosed_friction_and_cost','success_signal','disproof_signal']
ct_rows = [
    ['CT-01','Approach A (2D web) vs B (WebAR viewer) vs D (Virtual mall)','Online shoppers (SEG-A06)','Compare standard retail product page vs instant 3D/AR room/face viewer vs walkable persistent virtual mall','A: 2MB/0s; B: 15MB/5s no login; D: 500MB/login/walk','B/D achieves higher confident non-returned orders after asset cost','A matches net orders or D drops conversion >10%'],
    ['CT-02','Approach A (Annotated 2D) vs B/C (3D pre-trained lab) vs D (Campus world)','Students & trainees (SEG-A01/B04)','Compare video+annotated guide vs desktop/mobile 3D lab with 5-min pre-training vs multiplayer virtual campus','Disclose load time, device needs & setup steps','3D/C outperforms A on 7-day delayed practical transfer test','A equals/beats 3D transfer or cognitive load/nausea harms recall'],
    ['CT-03','Approach C (Connected modular apps) vs D (Single persistent world)','Multi-role users (SEG-A03/B01)','Compare direct linked tools (SSO + portable assets/receipts, separate aliases) vs unified walkable persistent world','Disclose privacy boundaries & navigation time','D creates extra unscheduled value outweighing friction/privacy loss','Users strongly prefer C direct jumps + identity separation'],
    ['CT-04','Elastic per-event/on-demand space vs Fixed monthly digital property','SMBs & event hosts (SEG-D03/11)','Compare paying only when room/event active vs ongoing monthly rent on persistent virtual storefront','Disclose exact hosting/maintenance hours','Predictable recurring utility renewal without speculative appreciation','Fixed monthly spaces abandoned within 90 days'],
]
write_csv('concept-testing-register.csv', ct_headers, ct_rows)

fe_headers = ['exp_id','comparison_title','research_question','hypothesis','null_competing_explanation','segment','existing_alternative','primary_success_metric','failure_stop_metric','sample_rationale','min_fidelity','decision_affected','target_phase']
fe_rows = [
    ['EXP-01','Conventional vs immersive shopping','Does 3D/AR/VR shopping beat photo+video on confident non-returned orders?','Fit/dimension clarity lifts net kept orders','Extra load/latency cuts conversion without lowering returns','SEG-A06','Shopify/Amazon 2D checkout','Net kept order rate per visitor','Conversion drops >=10% or net margin worse','n>=400/arm (80% power, ~8pp delta)','A/B/C parity prototypes','Commerce strategy (AP13/14)','13 / 17'],
    ['EXP-02','Individual vs shared shopping','Does co-browsing beat link-sharing in WhatsApp/chat for joint buys?','Shared 3D shelf cuts coordination friction','Scheduling & shared-login friction delays checkout','SEG-A04/06','WhatsApp link + group chat','48h joint order completion & returns','2D chat+link matches at lower minutes','n>=80 dyads/arm','Click-parity shared shelf','Group shopping priority','07 / 13'],
    ['EXP-03','2D vs 3D learning transfer','Does scaffolded 3D rehearsal beat annotated 2D video on 7-14d physical transfer?','Spatial manipulation aids procedural recall','Extraneous cognitive load harms conceptual transfer (Makransky 2019)','SEG-A01/B04','Annotated video + diagram','Delayed 7-14d practical test score','2D equals/beats 3D at lower time/cost','n>=60-100/arm (0.5 SD, 80% power)','Pre-trained 3D vs parity 2D','Edu/training roadmap','04 / 15'],
    ['EXP-04','One-time vs persistent learning','Does a persistent cohort workshop beat resettable lab checkpoints?','Saved room artifacts cut multi-week resume friction','Stale clutter confuses learners across sessions','SEG-A01/B03','Saved file checkpoint / LMS','Minutes to resume accurately at Day 7','Resettable checkpoints equal/beat persistence','n>=50 learners/arm (3+ weeks)','Multi-week cohort sandbox','NexWorld/NexHousing persistence','07 / 08'],
    ['EXP-05','Independent vs interconnected apps (A/B/C/D)','Does D add measurable value beyond C connected deep-links across multi-step tasks?','Shared persistent co-presence adds net completed actions','C SSO + deep links deliver >=90% value at 20% cost/risk','SEG-A03/12','Independent apps / C links','Cross-task completion & privacy opt-outs','C matches/beats D net outcome & preference','n>=100/arm','Clickable A/B/C/D flows','Core architecture choice','07 / 15 / 17'],
    ['EXP-06','Private vs shared virtual spaces','Do users return voluntarily to persistent rooms vs ephemeral calls/folders?','Place attachment sustains voluntary returns','Empty-room decay kills return after Week 2','SEG-A12/B01','Discord voice / ephemeral link','Unprompted repeat visits Day 14 & Day 30','Ephemeral links match repeat utility','n>=40 groups/arm (4 weeks)','Working lightweight rooms','NexHousing personal/club space','07 / 09'],
    ['EXP-07','Virtual employment vs existing remote work','Do workers earn equal/higher net hourly pay after prep/idle/fees in NexUP vs Upwork/Zoom?','Spatial clarity enables premium remote support/advisory','Idle queue & setup overhead erode hourly receipts','SEG-B02/06/07','Upwork / Zoom / WhatsApp support','Net hourly receipts incl. search/idle/disputes','Net hourly < incumbent comparator','n>=30 workers/role (paid pilot)','Simulated paid pilot workflow','Worker viability (Phase 05)','05 / 06'],
    ['EXP-08','High realism vs lightweight graphics','Does photorealism change real decision accuracy vs optimized/stylized/2D on budget phones?','Photoreal lighting/materials change sign-off accuracy','Budget Androids throttle/crash erasing accuracy gains','SEG-A14/B09','Lightweight GLB / 2D fallback','Task error rate + budget Android dropout','Lightweight/2D matches accuracy w/ higher completion','n>=60/tier','3-4 fidelity test scenes','Graphics/cross-platform budgets','11 / 12'],
    ['EXP-09','Direct navigation vs free exploration','Do high-intent visitors complete more actions via deep links vs walking districts?','Walking triggers unplanned secondary conversions','Forced walking causes >15% bounce of high-intent visitors','SEG-A03/06','Direct URL deep link','Primary completion % + net unplanned conversions','Walking loses >15% high-intent traffic','n>=150/arm','Same venue, randomized entry','NexWorld navigation model','07'],
    ['EXP-10','Creator templates vs specialist dev','Can nontechnical teachers/SMBs publish error-free spaces faster via templates than hiring pros?','Modular templates cut publish time 5x','Bugs, asset scaling & QA rework consume saved hours','SEG-C08/11','Canva/Shopify or Fiverr artist','Hours to accepted defect-free publish','Owner hours + defect cost >= freelancer','n>=25 creators/arm','Template prototype editor','NexEngine nontechnical scope','08'],
    ['EXP-11','Business storefront vs conventional catalogue','Does a persistent 3D store generate positive incremental net contribution vs catalogue?','Live 3D showcase lifts margin via higher AOV/lower returns','Zero incremental sales at higher build/staffing overhead','SEG-D04/06','Standard Shopify web catalogue','60-90d net contribution minus asset/staff cost','Contribution margin < control catalogue','Real merchant SKU split test','Live embedded store vs control','Business demand & pricing','06 / 13'],
    ['EXP-12','Free access vs paid access','What % convert to paid plans when free 2D/3D alternatives stay available?','Genuine utility sustains paid conversion past Day 30','Conversion sits far below unit infra + support cost','SEG-A03/C10/D03','Free incumbents (YouTube/Blender/Web)','Verified paid conversion & 60/90d renewal','Unit contribution < support + compute cost','Disclosed refundable paid pilot','Live MVP utility module','Pricing model viability','06 / 17'],
    ['EXP-13','Subscription vs transaction-based pricing','Does flat recurring fee or per-outcome commission yield higher retention & fairness under low occupancy?','Outcome commission aligns incentives for low-traffic SMBs','Commissions leak off-platform; flat fees churn in slow months','SEG-D01/03/10','Shopify flat fee vs Upwork commission','90d active retention & off-platform leakage','Churn or leakage collapses margin','Paired merchant cohorts (90d)','Billing pilot (Phase 06/17)','Revenue model design','06 / 09'],
    ['EXP-14','India low-bandwidth & offline resumption','Does <20MB progressive bundle + offline resume retain budget Android rural learners?','Lightweight offline packs unlock Tier-3/rural completion','Shared-device & low literacy still cause rapid abandonment','SEG-A14/IND-07','YouTube downloaded video + WhatsApp','Task completion % & MB consumed on ₹8k phone','>20% crash/thermal fail or < completion of YouTube','n>=60 budget Android testers','<20MB web + offline bundle','India accessibility scope','11 / 12'],
    ['EXP-15','Accessibility parity audit (WCAG/XAUR)','Can screen-reader/keyboard/motion-sensitive users complete tasks independently via semantic fallback?','Companion WCAG 2.2 panel preserves parity','3D canvas dependencies still block independent completion','SEG-A13','Accessible 2D HTML web portal','Independent task completion without helper','Any core step inaccessible via keyboard/SR','n>=15 diverse AT testers','Semantic 2D+3D build','Accessibility compliance gate','12 / 14'],
    ['EXP-16','Identity compartmentalization & safe exit','Do separate work/personal aliases & unseen exit raise comfort vs single world persona?','Isolated aliases cut privacy refusal significantly','Users still reject persistent platforms on principle','SEG-A03/14/B01','Separate conventional apps','Refusal rate & privacy comfort score','Single-persona equal/preferred (unlikely)','n>=80 participants','Auth & alias flow prototype','Identity & safety architecture','07 / 14'],
]
write_csv('future-experiment-register.csv', fe_headers, fe_rows)

# 49. validation-requirements.csv
val_headers = ['val_id','decision_gate','required_direct_evidence_level','minimum_threshold_to_proceed','fail_condition_to_reject_or_pivot','target_phase']
val_rows = [
    ['VAL-01','Advance any consumer subscription model','D7 -> D8 (Verified real payment & 60/90d renewal)','Net contribution margin > infra + CAC + support under zero-growth sensitivity','90d renewal fails to clear unit infra+support cost or Day-0 trial cancels >60%','06 / 17'],
    ['VAL-02','Advance any B2B retail/immersive commerce module','D7 -> D8 (Paid merchant pilot + audited return/margin log)','Positive incremental net kept orders after 3D modeling & integration cost','Static photos/2D beat or tie 3D viewer on contribution margin (EXP-01/11)','06 / 13 / 17'],
    ['VAL-03','Advance Approach D continuous shared world beyond Approach C','D6 (Controlled A/B/C/D behavioral trial EXP-05/09)','D produces statistically & practically significant net task gain over C without harming exclusion/privacy','C connected modules equal/beat D or high-intent users bounce from forced walking','07 / 15 / 17'],
    ['VAL-04','Launch any NexUP employment/earner program','D6/D7 (Paid pilot time-motion & settlement audit EXP-07)','Verified positive median net hourly pay (incl. search/prep/idle/fees) >= incumbent local benchmark','Median net pay drops below local comparator or depends on worker recruitment','05 / 06'],
    ['VAL-05','Deploy India Tier-2/3/rural & educational programs','D6 (Field test EXP-14 + EXP-03)','Smooth operation on 4GB/64GB ₹8k Android (<20MB) AND positive delayed transfer vs 2D video','Thermal throttling, bandwidth >50MB/hr, or inferior recall vs annotated video','04 / 12 / 15'],
    ['VAL-06','Enterprise / Institutional procurement launch','D7 (Signed multi-year pilot conversion w/ buying committee)','Passing CISO/GDPR/DPDP/WCAG 2.2 audits AND >1 diversified anchor client renewing Year 2','Stalls in pilot purgatory or relies on single-client concentration (ENGAGE XR failure)','09 / 14 / 16'],
]
write_csv('validation-requirements.csv', val_headers, val_rows)

# 50. unresolved-demand-questions.csv (ALL 33 Phase 01 Phase-04 questions + newly identified Phase 04 unresolved questions!)
with open(os.path.join(REPO_ROOT, 'research/01-founder-vision-platform-definition/15-datasets/unresolved-research-questions.csv'), encoding='utf-8') as f:
    p01_q4 = [r for r in csv.DictReader(f) if r['Phase'] == '04']
uq_headers = ['uq_id','origin','question','secondary_research_finding_summary','remaining_primary_gap','assigned_instrument_or_experiment','handoff_phase']
uq_rows = []
for r in p01_q4:
    qid = r['ID']
    uq_rows.append([
        qid, f"Phase 01 ({r['Origin']})", r['Question'],
        'Secondary context collected (no direct NexUP user trial authorized in Phase 04)',
        'Requires direct authorized participant observation, prototype pilot, or Phase 05-14 technical/economic audit',
        'Interview Guide / Survey S2-S4 / EXP-01..EXP-16', '04-Primary / 05-14'
    ])
new_uq = [
    ['P04-UQ01','Phase 04 Desk Research','What exact % of target Indian & global consumers prefer Approach C connected browser tools vs Approach D persistent world after seeing real download & effort disclosures?','Desk research strongly favors Approach C/B utility over D cold-start worlds; quantitative stated split unmeasured','Quantitative preference split and live abandonment after disclosing 2MB/15MB/500MB effort unreported','SMP-09 (Survey S4) / EXP-05','04-Primary / 07'],
    ['P04-UQ02','Phase 04 Desk Research','What verified net contribution lift (conversion gain minus return drop minus 3D asset maintenance cost) occurs in furniture/eyewear/custom retail?','Vendor Shopify/IKEA numbers suffer self-selection bias; academic VTO cites up to -27% returns','Independent randomized merchant A/B margin & asset-maintenance payback telemetry missing','SMP-05 / EXP-01 / EXP-11','06 / 13'],
    ['P04-UQ03','Phase 04 Desk Research','Do learners retain procedural skills better in scaffolded browser 3D than annotated 2D video at 7-14 day delayed physical assessment?','Meta-analyses show g=0.38-0.54 overall yet Makransky 2019 shows cognitive load penalty','Pre-registered 7-14 day delayed physical-task transfer RCT vs annotated 2D video missing','SMP-02 / EXP-03 / EXP-04','04-Primary / 15'],
    ['P04-UQ04','Phase 04 Desk Research','What real net hourly earnings remain for virtual workers/tutors/3D assistants after unpaid prep, idle waiting, data costs & disputes?','World Bank/ILO warn unpaid time slashes effective gig pay; Revelio -81% metaverse jobs','Paid pilot full time-log accounting (prep, idle waiting, disputes, data cost) missing','SMP-03 / EXP-07','05 / 06'],
    ['P04-UQ05','Phase 04 Desk Research','Will non-creators voluntarily pay recurring rent/subscriptions for private spaces or clubrooms without speculative resale appreciation?','Second Life shows niche utility ($4-$199/mo); crypto land crashed -89%/-95%; SVOD churn 41-43%','DCE & live hosting retention testing elastic pay-per-event vs monthly rent without resale upside missing','SMP-10 / EXP-06 / EXP-12 / EXP-13','06 / 09'],
    ['P04-UQ06','Phase 04 Desk Research','Can <20MB WebGL/2D fallback modules avoid the 5-10 min thermal stutter cliff on ₹7k-₹10k budget Android devices in India?','IDC sub-$100 -59% YoY; 4GB passive SoCs throttle heavily on WebGL','Field device benchmark testing battery, heat, load failure & FPS on ₹7k-₹10k Androids missing','SMP-08 / EXP-08 / EXP-14','11 / 12'],
    ['P04-UQ07','Phase 04 Desk Research','How does the post-June 2026 Rec Room / Feb 2026 Workrooms / Sept 2026 ENGAGE XR shakeout affect enterprise buyer trust toward startup XR vendors?','Three high-profile closures within 8 months severely sharpen vendor-solvency & lock-in scrutiny','Enterprise buying-committee vetting of vendor solvency, escrow & open-export contractual clauses missing','SMP-06 / Survey S5 / EXP-16','09 / 14 / 16'],
]
uq_rows.extend(new_uq)
write_csv('unresolved-demand-questions.csv', uq_headers, uq_rows)

# 51. research-freshness-register.csv (Section 36)
fr_headers = ['fresh_id','topic_or_metric','last_verified_date','volatility_rating','revalidation_cadence','trigger_events_requiring_immediate_recheck','source_baseline']
fr_rows = [
    ['FR-01','Smartphone DRAM pricing & sub-$100 Android affordability (India/Global)','2026-12-22','High','Quarterly (every 3 months)','AI data-center memory squeeze relief or new OEM price floors','IDC Q1 2026 / GSMA 2026'],
    ['FR-02','Competitor closures, M&A & VR/mobile pivots (Meta Horizon, Spatial, ENGAGE XR, PTC)','2026-12-22','High','Quarterly (every 3 months)','Vuforia/Teams Immersive April 2027 EOL dates; HoloLens Dec 2027 EOL; ByondXR/Rove status updates','Phase 04.00 Batches A-D'],
    ['FR-03','Creator payout rules & splits (Roblox DevEx 18+, UEFN In-Island V-Bucks, Fab)','2026-12-22','High','Semi-annually','Epic Feb 2027 V-Bucks 100%->50% promo change; Roblox DevEx rate/policy shifts','Batches A/B/C'],
    ['FR-04','India telecom ARPU, data usage, UPI volume & cyber-fraud figures','2026-12-22','Moderate-High','Quarterly / Semi-annually','TRAI quarterly PI PDFs; MoSPI PLFS 2026 digital-platform experimental series; NPCI monthly tables','Batch H TRAI/NPCI/MoSPI'],
    ['FR-05','AI 3D generation tools (Meshy ARR/quality, Cube 3D, World Labs) & AI backlash','2026-12-22','Very High','Quarterly','Rapid topology/LOD improvements OR creator/platform policy bans','Batch C C180/184; Batch E F21'],
    ['FR-06','Lightweight XR/AI smart glasses vs bulky VR headset shipments','2026-12-22','High','Semi-annually','Apple/Meta/Samsung/Android XR 2027 hardware launches','IDC / Counterpoint 2026'],
    ['FR-07','Privacy, minor-protection & digital competition regulation (DPDP India, GDPR, TikTok/Discord bans, DOJ Live Nation)','2026-12-22','High','Semi-annually','DPDP Rules enforcement milestones; Live Nation structural antitrust remedy rulings','Batches D/H'],
    ['FR-08','Peer-reviewed human psychology & cognitive load baselines (SDT, CAMIL, cybersickness)','2026-12-22','Low-Moderate','Annually','Major post-2025 HMD-generation clinical/edu meta-analyses','Batch E P1-P20'],
]
write_csv('research-freshness-register.csv', fr_headers, fr_rows)

# 52. future-phase-traceability.csv (Handoffs to Phases 05 through 19)
ft_headers = ['trace_id','target_phase','phase_name','key_phase04_findings_handed_off','specific_questions_or_tests_assigned','critical_constraint_to_preserve']
ft_rows = [
    ['FPT-01','05','Digital economy and employment','Worker supply ≠ employer budget; World Bank unpaid bidding; ILO GenAI exposure; Roblox $1.5k median / UEFN 81.6% <$100; Upwork 18.7% / Fiverr 27.7%','Model full gross-to-net worker pay incl. search, prep, idle shifts, fees, FX & disputes (`EXP-07`)','Never extrapolate creator top-decile earnings as livable wages'],
    ['FPT-02','06','Business models and financial research','Rec Room June 2026 shutdown & Roblox $1.07B net loss expose compute+moderation burn; India ₹42/₹119 HCES ent. cap; Deloitte 41-43% churn; RevenueCat 30% faster AI churn','Stress-test zero-growth/low-occupancy unit margin; compare flat subscription vs outcome commission (`EXP-11/12/13`)','Never finalize pricing or claim commercial viability prior to paid pilots'],
    ['FPT-03','07','NexWorld','Approach C connected deep-links beat forced walkable Approach D for task efficiency; empty-world cold start & adult/minor mixing kill retention','Test direct deep-link entry vs walking (`EXP-09`), A/B/C/D cross-task (`EXP-05`), private-by-default group retention (`EXP-06`)','Every experience must provide N=1 usefulness when strangers are absent'],
    ['FPT-04','08','NexEngine','Unity Runtime Fee trust crash; Meshy >$100M ARR proves fast drafting demand; VRChat AI review bomb; nontechnical teachers/SMBs lack 30+ min prep bandwidth','Test <30-min nontechnical authoring (`EXP-10`), open glTF/OpenUSD exports & AI mesh auto-retopo/LOD QA','Never lock creators into non-exportable proprietary worlds or change fees retroactively'],
    ['FPT-05','09','NexHousing','Second Life $4-$199 utility rent works vs Decentraland -89% / Sandbox -95% speculative crash; Workrooms/Rec Room wipes ruined user trust; elastic event rentals promising','Design non-speculative lease/storage/event-rental terms with graceful expiry & asset export guarantees (`EXP-06`)','Zero reliance on NFT/land appreciation or continuous recruitment'],
    ['FPT-06','10','NexNodes','India UPI 241.6B txns vs ₹22,495 Cr fraud; 51.6% rural women shared phones; Choi privacy fatigue; AEPD biometrics; interrupted rural connectivity','Architect context-isolated aliases (`EXP-16`), offline state checkpoints (`EXP-14`), zero biometric lock-in, serverless sleeping rooms','No forced single cross-life public profile; keep idle cloud costs near zero'],
    ['FPT-07','11','Graphics and performance','HTTP Archive 2.3MB median web vs 2-10MB unoptimized GLBs; 5-10 min budget Android thermal stutter cliff; Makransky photoreal cognitive overload','Benchmark visual fidelity vs actual decision accuracy & thermal/battery cost (`EXP-08`) across budget Android & integrated laptops','Optimize clarity and frame stability over unnecessary photorealism'],
    ['FPT-08','12','Cross-platform technology','StatCounter 83.8% India mobile (`360x800`), 60.9% global mobile; IDC sub-$100 -59% DRAM crunch; Ofcom 94% UK non-VR; WHO 16% disability & W3C XAUR/WCAG 2.2','Build browser-first <20MB progressive 2D/3D parity (`EXP-14/15`), semantic accessibility DOM & Indic rendering','VR headsets must NEVER be mandatory; full WCAG 2.2 2D parity required'],
    ['FPT-09','13','Real-world integration','NRF 19.3% online returns; India COD RTO 30-37%+; Zillow dropped Matterport Oct 2025; Ticketmaster DOJ 15% cap; FAIR Health telehealth plateau 4.7-5.2%','Design merchant-owned checkout & receipt reconciliation (`EXP-01`), dated scan verification & cancellation liability (`AP03/13`)','Focus on rigid-scale retail/venues/custom build; avoid clinical telehealth & soft apparel gimmicks'],
    ['FPT-10','14','Security, safety and governance','Freeman 2022 embodied VR abuse; Roblox Age Check & TINA.org child-ad backlash; India ₹22,495 Cr cyber-fraud & DPDP Act; GDPR/AEPD; CISO vetoes','Engineer minor/adult separation, personal bubbles, verifiable consent, grievance redress & enterprise SOC2/DPA controls','Cannot launch open voice spaces without funded safety moderation'],
    ['FPT-11','15','Technology selection and experiments','WebGPU/Three.js/PlayCanvas vs Godot MIT vs Unreal 5.9 ($10M non-game free) vs Unity ($2,310/yr); GDC 23% custom engine warning','Execute controlled benchmark trials (`EXP-03/05/08`) on existing web/game engines BEFORE writing custom engine code','Keep stack selection open until controlled benchmark trials finish'],
    ['FPT-12','16','Engineering team and funding','ENGAGE XR €1.9M liquidation; Meta $19.2B loss; Rec Room 150M+ failure; GDC 28-33% developer layoffs','Scope staged low-burn capital plan avoiding premature massive always-on server/moderation headcount','Do not fund full persistent-world capex ahead of D7/D8 commercial proof'],
    ['FPT-13','17','MVP and product development','Category A/B candidates (WebAR rigid retail/furniture, 3D seat/venue preview, CAD layout sign-off, hazardous safety training, AI-lite asset prep) vs rejected malls/virtual offices','Run authorized primary interviews (SMP-01..08) & controlled pilots (`EXP-01/03/05/11`) before selecting final MVP wedge','Do NOT choose MVP or lock pricing inside Phase 04'],
    ['FPT-14','18','Founder study','Phase 04 study guide & 15-question assessment created; status remains NOT STARTED','Founder reviews Phase 04 study guide, attempts assessment personally & records genuine progress','Never auto-award founder learning credit'],
    ['FPT-15','19','Final research consolidation','All 60 Q&As, 5-axis D0-D8 maturity, 130 competitor dispositions & 655 Phase 04 URLs audited','Consolidate validated primary outcomes with technical/financial outputs at program end','Keep desk secondary evidence visibly separate from future primary proof'],
]
write_csv('future-phase-traceability.csv', ft_headers, ft_rows)

print("Completed Part 2 Phase 04 datasets cleanly!")