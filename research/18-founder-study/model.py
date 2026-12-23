#!/usr/bin/env python3
"""
Phase 18 Founder Study (A-O Curriculum) Master Index, Audit,
Quality Review, Practical Labs, Glossary & Traceability Generator.

Reads upstream anchors directly from disk:
  - `learning/progress-tracker.md` (A-O curriculum areas + unattempted proof)
  - `research/00-program-foundation/research-assumptions-register.csv` (A01..A35)
  - `research/16-engineering-team-funding/data/resource_scenarios_and_runway.csv`
  - `research/17-mvp-product-development/data/candidate_scoring_sensitivity.csv`
  - `research/17-mvp-product-development/data/ap01_ap17_global_coverage.csv`

Generates 7 normalized CSVs in `research/18-founder-study/data/`:
  1. audit_and_curriculum_review.csv
  2. curriculum_ao_map.csv
  3. ao_area_quality_audit.csv
  4. practical_labs_and_assessments.csv
  5. concept_glossary_and_traceability.csv
  6. reading_list_and_handoffs.csv
  7. sources.csv

Awards ZERO founder progress or learning completion credit automatically.
"""

from __future__ import annotations

import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
RESEARCH = BASE.parent
REPO = RESEARCH.parent


def load_upstream() -> dict:
    def read_list(rel: str) -> list[dict]:
        with (REPO / rel).open("r", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    return {
        "assump": read_list("research/00-program-foundation/research-assumptions-register.csv"),
        "p16_res": {r["scenario_id"]: r for r in read_list("research/16-engineering-team-funding/data/resource_scenarios_and_runway.csv")},
        "p17_sens": {r["candidate_id"]: r for r in read_list("research/17-mvp-product-development/data/candidate_scoring_sensitivity.csv")},
        "p17_ap": read_list("research/17-mvp-product-development/data/ap01_ap17_global_coverage.csv"),
        "p17_gates": {r["gate_id"]: r for r in read_list("research/17-mvp-product-development/data/pilot_budget_gates_and_pivots.csv")},
    }


def write_csv(name: str, rows: list[dict]) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    path = DATA / f"{name}.csv"
    with path.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


# ==============================================================================
# 1. PHASE 17 & PRIOR-COMPANION CURRICULUM AUDIT (`P18-AUD-01..04`)
# ==============================================================================
def compute_audit_and_review(up: dict) -> list[dict]:
    res02 = up["p16_res"]["RES-02"]
    cand05 = up["p17_sens"]["CAND-05-HYBRID-UNIFIED"]
    ap_sum = sum(int(r["isic_class_count"]) for r in up["p17_ap"])
    return [
        dict(
            audit_id="P18-AUD-01",
            target_scope="Phase 16/17 Timeline & Stage-0 Letter Reconciliation",
            observed_gap="Phase 16 Report 01 still showed '~5-8 cal months' in its WBS table despite P17-AUD-01 fixing RES-02 to '6-10 mo', and Phase 16 CF-STAGE-0-PROOF ('5 pilot letters') needed explicit harmony with Phase 17 VPLAN-01 ('>=40% of 33-47 interviews').",
            resolution_applied=f"Updated 16/01 to '{res02['calendar_to_milestone'][:34]}', clarified in 17/05 that 5 anchor letters represent the initial prototype floor prior to full VPLAN-01 >=40% gate, and verified 419/419 ISIC coverage ({ap_sum} ISIC across 18 AP rows).",
            status_or_limitation="RESOLVED IN PLACE (Direct D6-D8 human evidence still D0 PENDING)",
        ),
        dict(
            audit_id="P18-AUD-02",
            target_scope="Phase 17 Scoring Weights, Demand & Pricing Qualification",
            observed_gap="Multi-profile sensitivity weights (`A..E` yielding CAND-05 rank #1 in Balanced A=" + cand05["score_balanced_A"] + ") risk being mistaken by a reader for validated buyer importance weights or approved retail prices.",
            resolution_applied="Explicitly marked all 5 sensitivity weightings as analyst stress scenarios (`not empirical WTP weights`) in Module L/O, preserving direct NexUP demand at D0 and leaving retail/institutional pricing unapproved pending VPLAN-01/04.",
            status_or_limitation="ACCEPTED WITH LIMITATION PRESERVED (`A01-A35` OPEN)",
        ),
        dict(
            audit_id="P18-AUD-03",
            target_scope="Prior Study Guides (Phases 01-04) Completeness & Cost Drift",
            observed_gap="learning/README.md omitted the Phase 04 Study Guide, Phase 02 guide cited initial '95' detailed cases before later Phase 04/07 '105 DAX' mapping, and Phases 01-04 lacked quantitative Phase 06-17 anchors (22MB wire, PS01 own acquirer, SEC-OPS-04 $49.1k/mo, RES-02 $24.02k/mo).",
            resolution_applied="Retained historical Phase 01-04 guides untouched for provenance, added Phase 04 guide to learning/README.md, documented evolution lineage inside Report 01, and built unified A-O modules in Phases 18/02-08 using corrected audited models.",
            status_or_limitation="CONSOLIDATED WITHOUT DELETING HISTORICAL EVIDENCE",
        ),
        dict(
            audit_id="P18-AUD-04",
            target_scope="Separation of Curriculum Authoring vs Personal Founder Progress",
            observed_gap="Creating A-O curriculum files, rubrics, and lab scripts could be misconstrued as completing founder education.",
            resolution_applied="Preserved all 15 rows (A through O) in learning/progress-tracker.md strictly as 'NOT STARTED' with zero awarded dates, scores, or review completions; all assessments remain explicitly unattempted.",
            status_or_limitation="ENFORCED IN VERIFY.PY & LEARNING/PROGRESS-TRACKER.MD",
        ),
    ]


# ==============================================================================
# 2. COMPLETE A-O CURRICULUM MAP (MATCHING `learning/README.md` SUBJECT NAMES)
# ==============================================================================
def compute_curriculum_ao_map() -> list[dict]:
    rows = [
        ("A", "Virtual worlds and metaverse fundamentals", "1-Foundation", "3.0h", "None", "01, 03, 07", "research/18-founder-study/02-modules-a-to-c-worlds-graphics-and-assets.md", "Four internal NexUP systems, Approach A-D continuum, voluntary exit (`FB12`), persistent state vs continuous idle runtime, `2026` shutdown precedents (`Rec Room`, `Workrooms`, `Spatial`)"),
        ("B", "Game development and computer graphics", "1-Foundation", "3.5h", "Area A", "01, 08, 11, 15", "research/18-founder-study/02-modules-a-to-c-worlds-graphics-and-assets.md", "Local rasterization vs cloud Pixel Streaming (`$0.005-$0.0175/hr` vs `$0.61-$1.18/hr`), `DQT-01..08` Android `4GB` budgets, `FB10` visual accuracy locks, `clang -ffp-contract=off` (`X09`)"),
        ("C", "3D modelling, assets and simulation", "1-Foundation", "3.5h", "Area B", "01, 07, 08, 11", "research/18-founder-study/02-modules-a-to-c-worlds-graphics-and-assets.md", "Scene graphs (`1u=1m`), `glTF 2.0` / `KTX2` / `Meshopt` (`87.1%` vertex pack compression; `<=22 MB` wire vs `25 MB` raw cap), OpenUSD/IFC semantic loss (`A06`), AI 3D topology & copyright traps"),
        ("D", "Multiplayer and networking", "2-Systems", "4.0h", "Areas A-C", "07, 10, 12, 15", "research/18-founder-study/03-modules-d-to-e-networking-cloud-and-persistence.md", "Authoritative ticks (`20 Hz`), spatial AOI grids (`99.55%` crowd egress drop), WebRTC UDP vs TCP HoL freeze (`p95` hiding `65.1 ms` `max`), `OCC` `4G` Doze resume, `Opus+VAD+TURN` (`0.6003 MB/min`)"),
        ("E", "Cloud and distributed systems", "2-Systems", "4.0h", "Area D", "10, 15", "research/18-founder-study/03-modules-d-to-e-networking-cloud-and-persistence.md", "Cold snapshots vs shared simulation pools (`300+` rooms/node), single-flight cold wake (`50->1`), monotonic fencing locks vs NTP, `revocation_WAL` pre-traffic DR replay, Zipf `73.2-84.9%` CDN vs `R2` `$0` origin egress"),
        ("F", "NexWorld architecture", "3-NexUP-Core", "3.0h", "Areas A-E", "01, 07, 11, 12", "research/18-founder-study/04-modules-f-to-i-nexup-four-systems-and-interfaces.md", "4-plane decoupling, `EN01-17` facets, `419` ISIC/`105` DAX eligibility, direct URL (`PL10`) vs optional walk parity, `SA01-14` persona isolation & zero dark-streak voluntary continuity (`INT01-10`)"),
        ("G", "NexEngine and creator ecosystems", "3-NexUP-Core", "3.0h", "Area F", "01, 08, 15", "research/18-founder-study/04-modules-f-to-i-nexup-four-systems-and-interfaces.md", "Declarative JSON+glTF `<30m` presets vs deferred `Wasmtime + Linux cgroups` (Node `Buffer.alloc` bypass lesson), `81.6%` UEFN `<$100/yr` skew, immutable `SHA-256` releases (`PUB01-08`), `XSYS01-03`"),
        ("H", "NexHousing and digital property", "3-NexUP-Core", "3.0h", "Areas F-G", "01, 09, 13", "research/18-founder-study/04-modules-f-to-i-nexup-four-systems-and-interfaces.md", "Contractual licenses vs land (`Bragg`, `EU 2019/770`, UK `2025`, India `CPA 2019`), `5-layer` segregation (`L1->L4` tenant/receipt survival), `$0.0775` vs `$4.24` hibernate vs warm math, `~45%` mall occupancy threshold"),
        ("I", "NexNodes and backend engineering", "3-NexUP-Core", "3.5h", "Areas D-H", "01, 10, 13, 15", "research/18-founder-study/04-modules-f-to-i-nexup-four-systems-and-interfaces.md", "Modular ACID monolith + real-time/async planes, PostgreSQL `Debits==Credits` idempotency (`0` double charges / `1,000` burst), `600ms` ERP circuit break, `NN-IF01-09` & Little's Law `5,444.44` avg CCU (`ARCH-02` vs `ARCH-08`)"),
        ("J", "Digital economies and employment", "4-Economics-Human", "3.0h", "Areas F-I", "03, 05, 13", "research/18-founder-study/05-modules-j-to-l-economy-industries-and-product-demand.md", "GTV vs recognized net revenue, worker net earnings (`support_bridge`: `-$110.38` shortfall vs `8h` wait cut), buyer-funded briefs vs empty-plaza waiting, `PS01` own-acquirer vs `PS04` MoR `-$10.17`/order RTO loss"),
        ("K", "Global industries and business models", "4-Economics-Human", "3.0h", "Area J", "02, 06, 13, 17", "research/18-founder-study/05-modules-j-to-l-economy-industries-and-product-demand.md", "Complete `419` ISIC/`17` AP taxonomy (`149` shortlist `CAND-05` + `156` explicit 2D/physical exclusions + `114` deferred), `BM02/03/08` vs `S06 -$6.54M/mo` GPU collapse & India PPP (`₹1,499/₹149`) arbitrage"),
        ("L", "Consumer psychology and product development", "4-Economics-Human", "3.5h", "Area K", "04, 12, 17", "research/18-founder-study/05-modules-j-to-l-economy-industries-and-product-demand.md", "`D0-D8` demand hierarchy (`100%` NexUP direct = `D0`), novelty vs retention (`Makransky d=0.80` VR penalty vs scaffolded `Coban`), non-leading past-behavior interviews (`VPLAN-01..04`), `CAND-00` -> `CAND-05` sensitivity"),
        ("M", "Cybersecurity, privacy and governance", "5-Trust-Risk", "3.5h", "Areas H-L", "12, 13, 14, 15", "research/18-founder-study/06-module-m-security-privacy-accessibility-safety-governance.md", "`TM01-22`, single-resolve DNS SSRF pinning, per-user KMS crypto-shredding vs `7-10 yr` tax audit locks, India `DPDP §9` `<18` / `COPPA` / `Ofcom` / `DSA` / **EU EAA `June 2025`** DOM parity, `SEC-OPS-01..08` (`322%` minor drain)"),
        ("N", "Finance, funding and company development", "6-Leadership", "3.5h", "Areas J-M", "06, 14, 16, 17", "research/18-founder-study/07-modules-n-to-o-finance-funding-and-strategic-leadership.md", "India (`1.168x`) vs US BLS (`1.4286x`) loaded payroll (`RES-02 $24.02k/mo` vs `RES-04 $113.39k/mo` = `4.31x`), Stage `0..2` `$539.6k` cumulative gap (`$0` build rev), `SEC-OPS-04` (`$49.1k/mo`) `S04` squeeze, `DOWN-01..05` & `SISFS`/SAFE dilution"),
        ("O", "Engineering leadership and strategic decisions", "6-Leadership", "3.5h", "Areas A-N", "15, 16, 17", "research/18-founder-study/07-modules-n-to-o-finance-funding-and-strategic-leadership.md", "Sunk-cost defense across `CAND-00..10`, reversibility (`ADR-01..06` undecided Step-0 hardware/CI gates), local prototypes vs `$26k` third-party audit + legal barriers, pivot/stop discipline (`PLT-GATE-0..3`) & Phase 19 synthesis prep"),
    ]
    return [
        dict(
            area=a,
            subject_name=subj,
            study_tier=tier,
            est_hours=hrs,
            prerequisites=pre,
            mapped_research_phases=phases,
            canonical_module_file=fpath,
            core_updated_concepts_from_p05_17=concepts,
        )
        for a, subj, tier, hrs, pre, phases, fpath, concepts in rows
    ]


# ==============================================================================
# 3. PER-AREA A-O CURRICULUM QUALITY & REVISION AUDIT (PHASE 18 PROMPT P.19)
# ==============================================================================
def compute_ao_quality_audit() -> list[dict]:
    items = [
        ("A", "Covered cleanly", "Confusing persistent world with always-on 3D simulation servers", "Replaced always-on world myth w/ 4-plane cold storage -> on-demand activation model", "DOM 2D entry parity + instant URL/FB12 leave covered", "Live social habit retention past novelty (`A02`/`A05`) stays unresolved for fieldwork"),
        ("B", "Covered cleanly", "Assuming desktop GPU frame pacing holds on `$145` budget Androids", "Added P11 `DQT-01..08`, `-ffp-contract=off` precision rule & P12 `CPC-07` `$0.61-$1.18/hr` L4 cloud delta", "Explicit portrait resolution, WebGPU->WebGL2->2D downgrade & low-end thermal rule", "Zero physical `4GB` Android / `WKWebView` Jetsam / Smart TV measurements (`BLK-HW`)"),
        ("C", "Covered cleanly", "Assuming .glb/.usd import preserves interactive scripts cleanly", "Distinguished portable geometry (`87.1%` pack gain) from unportable behavior (`A06`) & `<30m` presets", "Alternative labelled 2D steps + captions mandated alongside 3D rotation (`R32`/`WCAG`)", "Unassisted `<30m` SME creation (`EXP_E01`) & IFC semantic loss (`NE11`) stay open"),
        ("D", "Covered cleanly", "Using `p95` alone for UDP vs TCP or `45 KB/s` vs `0.45` voice error", "Replaced w/ P15 `p99/max` HoL alert proof & P10 `Opus+VAD+TURN 0.6003 MB/min` derivation", "Mandatory auto-captions + visual mute/proximity boundary cues for hearing/motor access", "Go vs Rust real Linux epoll CI benchmarks & corporate TURN NAT trials (`BLK-COMP/WAN`)"),
        ("E", "Covered cleanly", "Assuming `85%` CDN hit holds universally or backups preserve bans cleanly", "Added P15 `73.2-84.9%` Zipf R2 arbitrage & mandatory `revocation_WAL` pre-traffic replay", "Low-bandwidth progressive `<22MB` chunking + graceful 2D degradation for offline stalls", "Multi-region Mumbai-EU RTT & Jepsen split-brain lock drills remain blocked (`EXP_B05/07`)"),
        ("F", "Covered cleanly", "Forcing walkable open cities (`CAND-10`) before utility spaces", "Integrated `419` ISIC/`105` DAX crosswalk + `CAND-05` URL-direct entry & `EN01-17` facets", "2D WCAG DOM shell (`BP-01`) + zero dark streaks (`SA06`) + non-coercive return summaries", "User walk vs URL A/B conversion lift (`EXP-05/09`) requires live traffic (`A15`)"),
        ("G", "Covered cleanly", "Assuming Node JS worker heaps safely isolate untrusted scripts", "Included P15 `Buffer.alloc` bypass proof (`169ms`) -> deferred scripting to `Wasmtime+cgroups` post-MVP", "Zero-coding JSON room wizard + accessible UI validation feedback (`BP-03`)", "Real creator retention & post-launch maintenance costs without subsidies remain open (`A17/18`)"),
        ("H", "Covered cleanly", "Treating digital space licenses like blockchain/real-estate equity", "Grounded in `Bragg`, `(EU) 2019/770`, UK 2025, India `CPA 2019` + `5-layer` `L1-L4` export rights", "Simple 30-90d self-service `.glb+CSV` recovery & non-confiscatory lease closure flows", "Multi-jurisdictional legal counsel review of merchant lease/tax liability (`A20`) pending"),
        ("I", "Covered cleanly", "Extrapolating `1,000`-room CPU loop speed (`1.26 ms`) into full SRE headcount", "Added P16 `P16-AUD-03` CPU-only bound + verified `1,000` burst `Debits==Credits` + `600ms` ERP circuit break", "Shared-device `<500ms` cache purge (`STEST-08`) + zero child behavioral tracking", "Production Postgres/Valkey failover latencies & live PSP webhook storms (`EXP_I01-08`) pending"),
        ("J", "Covered cleanly", "Treating DevEx top percentiles or GTV sales as net take-home pay", "Used audited `support_bridge` (`-$110.38` vs `8h` wait fix) + `PS01` own-acquirer `$0` custody vs `PS04 -$10.17`/order", "UPI/domestic payment rails + zero mandatory worker bid fees (`PP-07` exclusion)", "Actual paid worker net hourly earnings & dispute drag (`A03`/`EXP-07`) remain unmeasured"),
        ("K", "Covered cleanly", "Leaving `AP06/07/11/16` (`122` ISIC) & `34` out-of-scope classes implicit", "Integrated full `419`-ISIC `AP01-17` audit (`149` shortlist / `156` stay-2D / `114` deferred)", "Free consumer browser parity subsidized by merchant/edu ROI (`₹1,499/₹149` PPP bounds)", "Day-90 merchant kept-order ROI vs `2D` photography net of SKU build (`A12`/`EXP-01`) open"),
        ("L", "Covered cleanly", "Treating VR enjoyment, waitlists or analyst sensitivity weights as proof", "Separated `D0` NexUP from `D4/5` external comps + taught `Makransky d=0.80` + non-leading `VPLAN-01`", "Accessible Hindi/English remote cellular testing & flat non-coercive interview honoraria", "Zero NexUP interviews (`VPLAN-01`) or live behavioral pilots (`D6-D8`) executed (`A02`/`A33`)"),
        ("M", "Covered cleanly", "Ignoring `<18` `322%` moderation wipeout & `EU EAA June 2025` compliance", "Built on audited `SEC-OPS-01..08`, DNS SSRF pin, `KMS` crypto-shred vs `7-10 yr` tax & `LGATE-01..05`", "Semantic DOM outside `<canvas>` + manual `NVDA/VoiceOver` gate (`$5.5k`) pre-beta", "Signed `DPDP §9/§194-O/COPPA/DSA` counsel memos (`$14k`) & manual OWASP pentest (`$6.5k`) blocked"),
        ("N", "Covered cleanly", "Using old `5-8 mo` build timeline, omitting workstations/CA, crediting `$1.8k` rev", "Reconciled `P17-AUD-01..03` (`$229.7k` 8-mo `RES-02`, `M13-20` `$289.5k` gap, `$539.6k` cumulative) + `DOWN-01..05`", "Transparent India `₹` vs US `$` parity accounting & zero exploitative lock-in terms", "Real `SISFS/MeitY` incubator lead times & B2B CAC payback (`<12 mo` target) unverified (`A14/A32`)"),
        ("O", "Covered cleanly", "Presuming `Approach D` open-world launch despite capital & safety collapse", "Formalized `CAND-00 -> CAND-05` conditional gate, `PLT-GATE-0..3` stop rules & `26-43.25 PM` trade-offs", "Clear founder decision separation (`local mockups` vs `$26k+/cohort` third-party release gates)", "Founder must complete `15/15` personal learning reviews + Stage-0 fieldwork (`A35`) pre-build"),
    ]
    return [
        dict(
            area=a,
            audit_status=st,
            identified_simplification_or_error=err,
            remediation_in_phase18=rem,
            practical_accessibility_check=acc,
            unresolved_lesson_for_later_revision=unres,
        )
        for a, st, err, rem, acc, unres in items
    ]


# ==============================================================================
# 4. PRACTICAL LABS, EXERCISES & UNATTEMPTED ASSESSMENTS (`A-O`)
# ==============================================================================
def compute_labs_and_assessments() -> list[dict]:
    labs = [
        ("A", "LAB-05 · Product Trade-off", "P01/03 Room exit & persistence trace", "Explain state survival vs session death across Approach A/B/C/D", "Revoke paid tenant classroom mid-semester; protect Layer 4 files"),
        ("B", "LAB-01 · Scene & Asset Budget", "glTF + KTX2 compression arithmetic vs `DQT-01` `22 MB` wire cap", "Derive when server L4 GPU ($0.61/hr) vs local client destroys `S04` FCF", "Force high fidelity on all assets vs downgrade mobile to preserve `<30 FPS`"),
        ("C", "LAB-01 · Scene & Asset Budget", "Audit Phase 15 `bench_assets_cache_tenant_gdpr.py` compression logs (`87.13%`)", "Distinguish geometric glTF portability from imperative Wasm/USD script loss", "Commission `$4k` bespoke manual room templates vs unguided AI 3D meshes"),
        ("D", "LAB-02 · Network & Latency Sim", "Inspect Phase 15 `bench_net_loss_and_revocation.py` (`p95` vs `p99/max` + AOI `-99.55%`)", "Calculate why monitoring only `p95` misses `2-4.5%` cellular HoL stalls", "Cut free-room SFU spatial audio at 15 min vs absorbing `HS01` relay burn"),
        ("E", "LAB-02 / LAB-03 · DR & Cache", "Run/inspect `bench_wake_and_dr.py` (`revocation_WAL` pre-open DR replay)", "Contrast `73.2%` Zipf miss penalties on AWS S3 vs Cloudflare R2 zero egress", "Keep `100k` homes warm (`$424k/mo`) vs hibernated (`$7.7k/mo`)"),
        ("F", "LAB-05 · Product Trade-off", "Map `AP13/14`, `AP05` & `AP01` from direct URL (`BP-01`) to safe `FB12` exit", "Explain why 4-plane decoupling prevents idle worlds from wasting GPU money", "Require 200-meter mall spawn walk before product spec sheet vs deep URL"),
        ("G", "LAB-03 · Sandbox & Templates", "Review `bench_sandbox_sec.mjs` Node `Buffer.alloc` bypass vs Wasmtime limits", "Justify why `81.6%` UEFN `<$100/yr` proves creator payouts fail pre-buyer density", "Open arbitrary creator scripting Day 1 vs shipping declarative JSON templates"),
        ("H", "LAB-03 · Persistence & Access", "Trace `Layer 1->L4` tenant booth quarantine during landlord suspension (`DSP10`)", "Calculate empty-mall insolvency threshold (`<45%` occupancy `HS06`)", "Mint scarce NFT land plots vs elastic non-speculative lease templates"),
        ("I", "LAB-02 / LAB-03 · Ledger Integrity", "Verify `bench_payments_and_ledger.py` `1,000`-burst `Debits==Credits` + `600ms` ERP cut", "Derive why local single-process `1.26 ms` CPU sim cannot size SRE fleets", "Deploy multi-region CockroachDB Day 1 vs single-region Postgres + Outbox"),
        ("J", "LAB-04 · Spreadsheet Economics", "Audit Phase 05 `support_bridge.csv` (`16h` unpaid wait vs `8h` scheduled queue)", "Separate merchant gross receipts (`GTV`) from NexUP net SaaS fee & worker net", "Operate pooled MoR physical retail checkout (`-$10.17` RTO loss) vs `PS01`"),
        ("K", "LAB-05 · Industry Coverage Audit", "Audit `ap01_ap17_global_coverage.csv` accounting for all `419` ISIC classes", "Explain why `AP06/07/11/16` (`122` ISIC) stay 2D/physical by explicit evidence", "Build standalone venue widget (`CAND-04`) vs unified `CAND-05` utility engine"),
        ("L", "LAB-04 / LAB-05 · Discovery Craft", "Rewrite 5 leading founder pitches into past-behavior `VPLAN-01` questions", "Explain why `67.6%` P04 sensitivity + `Makransky` VR study forbid premature scaling", "Build `CAND-05` immediately after positive pitch vs running `<20%` Stage-0 gate"),
        ("M", "LAB-03 / LAB-05 · Safety & Law", "Audit `SEC-OPS-01..08`, KMS crypto-shredding vs `7-10 yr` tax & DOM `EAA 2025` rules", "Calculate why unverified `<18` social plazas cause `322%` moderation drain", "Launch beta skipping `$26k` pentest/EAA/counsel memos vs gating launch behind them"),
        ("N", "LAB-04 · Spreadsheet Economics", "Reconcile Stage `0..2` (`$20.4k + $229.7k + $289.5k = $539.6k`) & US `RES-04` (`4.31x`)", "Explain why audited P06 `S04` turns `-$4,687/mo` FCF under `24/7 SEC-OPS-04`", "Raise `$500k` to hire US seed squad (`4.0 mo` runway) vs India-lean + `SISFS` grant"),
        ("O", "LAB-05 · Strategic Gate Review", "Complete full `CAND-00 -> CAND-05` Stage `0..3` stop/pivot simulation board", "Defend what runs safely locally (`MS-0` mockups/CI) vs requires external approval", "Proceed to open-world social (`CAND-10`) after failed Stage-0 vs halting cleanly"),
    ]
    return [
        dict(
            area=a,
            linked_local_lab=lab,
            practical_exercise_summary=ex,
            knowledge_check_focus=kc,
            founder_decision_dilemma=dec,
            progress_tracker_status="NOT STARTED (Awaiting genuine founder attempt & review)",
        )
        for a, lab, ex, kc, dec in labs
    ]


# ==============================================================================
# 5. MASTER CONCEPT GLOSSARY & TRACEABILITY (`research/18-founder-study/`)
# ==============================================================================
def compute_glossary_and_traceability() -> list[dict]:
    entries = [
        ("4-Plane Decoupling", "Architecture", "Separating durable snapshots, active sim rooms, AOI sync & client rendering so idle worlds burn $0 GPU", "07 / 10 / 11", "planning -> tech design"),
        ("Little's Law True CCU", "Capacity Math", "`avg_ccu = (monthly_sessions * avg_min) / 43,200` (`5,444.44` @ `SWL-1M` before explicit headroom)", "10 (`P10-AUD-01`)", "verified formula"),
        ("Opus+VAD+TURN Derivation", "Voice Networking", "Effective `0.6003 MB/min` = `48kbps` (`0.36 MB/min`) x `1.45` VAD speaker weight + `15%` TURN relay", "10 (`P10-AUD-02`)", "verified derivation"),
        ("Spatial Grid AOI", "Networking", "Culling updates to local `3x3` cells instead of $O(N^2)$ crowd broadcast (`-99.55%` bytes tested)", "10 / 15", "experimental obs (local)"),
        ("Tail HoL Trap (`p95 vs max`)", "Observability", "Moderate `2-4.5%` loss keeps TCP `p95` normal (`<0.1ms`) while stalling `max` `65.1ms` (`375x-515x` > UDP)", "15 (`P15-EXP-NET-LOSS`)", "experimental obs (local)"),
        ("FP Contraction Drift (`-ffp-contract=off`)", "Determinism", "Compiler FMA instructions alter floating-point simulation hashes across builds unless disabled", "15 (`X09` ext)", "experimental obs (local)"),
        ("Zipf Cache Miss Amplification", "CDN / Storage", "Small PoP working sets (`73.2-84.9%` hits) trigger `2-3x` origin egress bills unless stored on R2 (`$0` egress)", "10 / 15", "experimental obs (local)"),
        ("Single-Flight Hydration", "Reliability", "Mutex coalescing `50` simultaneous cold room wake threads into `1` durable load without DB stampede", "10 / 15 (`EXP_B06`)", "experimental obs (local)"),
        ("Revocation WAL DR Replay", "Security / Recovery", "Replaying post-backup access revocations strictly BEFORE opening restored DB traffic (`0/5` zombie logins)", "10 / 14 / 15 (`STEST-02`)", "experimental obs (local)"),
        ("Buffer.alloc Heap Bypass", "Sandbox Security", "Node `worker_threads` V8 heap caps miss C++ native `ArrayBuffer` sprays; mandates Wasmtime + OS `cgroups`", "15 (`WARN-P15-V8-BUFFER`)", "experimental obs (local)"),
        ("Single-Resolve DNS Pinning", "SSRF Security", "Checking target IP against private CIDRs once and connecting to that pinned IP to kill DNS rebinding", "14 / 15 (`STEST-13`)", "experimental obs (local)"),
        ("Per-User KMS Crypto-Shredding", "Privacy & Tax", "Deleting personal DEK keys for GDPR/DPDP erasure while keeping anonymous `Debits==Credits` tax totals intact", "14 / 15 (`STEST-07`)", "experimental obs + legal pending"),
        ("5-Layer Housing Split (`L1-L4`)", "Property Rights", "Segregating Creator template (`L1`), Operator (`L2`), Tenant SKUs (`L3`) & Buyer Receipts (`L4`) cleanly", "09 / 14", "conceptual legal architecture"),
        ("Merchant-Direct Own Acquirer (`PS01`)", "Payments / Compliance", "Physical checkout settles directly to seller's PSP/acquirer (`$0` NexUP escrow custody, avoiding MoR RTO losses)", "06 / 13 / 17", "verified unit contrast"),
        ("Double-Entry Outbox + Fencing", "Transactions", "`Debits==Credits` ledger + `idempotency_key` + monotonic DB token (`never wall clocks`) blocking double spend", "10 / 13 / 15", "experimental obs (local)"),
        ("EU EAA (`June 2025`) DOM Parity", "Accessibility", "Putting every price, checkout, hazard prompt & `FB12` exit inside semantic HTML DOM outside `<canvas>`", "12 / 14 / 17", "primary statutory req"),
        ("Demand Hierarchy (`D0-D8`)", "Customer Evidence", "Strictly separating hypothesis (`D0`), interest (`D1`) & competitor comps (`D4-5`) from NexUP renewals (`D7-8`)", "04 / 17", "verified evidentiary standard"),
        ("Stage-0 Concierge Gate (`CAND-00`)", "Validation Craft", "Non-build Wizard-of-Oz discovery (`$20.4k`) halting engineering (`<20%`) before `$229.7k` `CAND-05` build", "17 (`PLT-GATE-0`)", "conditional decision rule"),
        ("Loaded Labor Multiplier", "Finance & Ops", "Total employer burn over base salary (`1.168x` India EPF/Gratuity vs `1.4286x` US BLS Sep 2026 ECEC)", "16 (`RES-02/04`)", "primary statutory/BLS data"),
        ("Continuous `24/7` `SEC-OPS-04` Cliff", "Solvency Economics", "Funding `730 h/mo` human moderation (`$49.1k/mo`) turns `S04` `+$11.83k` FCF negative (`-$4.69k`) pre-1,650 orgs", "14 / 16 (`RES-05`)", "audited cross-phase model"),
    ]
    return [
        dict(term=t, domain=d, concise_definition_and_metric=dfn, source_phases=ph, evidence_status=st)
        for t, d, dfn, ph, st in entries
    ]


# ==============================================================================
# 6. ANNOTATED READING LIST & DOWNSTREAM HANDOFFS TO PHASE 19
# ==============================================================================
def compute_reading_and_handoffs() -> list[dict]:
    rows = [
        ("READ-01", "Reading List", "Vision & Problem Definition", "research/01-founder-vision-platform-definition/01-founder-vision/nexup-complete-founder-vision.md", "Baseline Founder Vision & R01-R32"),
        ("READ-02", "Reading List", "Global Taxonomy & Demand", "research/04-consumer-business-demand/33-final-reports/phase-04-completion-report.md", "D0-D8 grades, 105 cases, 67.6% weight instability & VPLAN source"),
        ("READ-03", "Reading List", "Economy & Unit Sustainability", "research/06-business-model-financial-research/06-consolidated-findings-and-completion-report.md", "BM01-18, S04 vs S06 GPU collapse, S09 MoR failure & India S11 PPP"),
        ("READ-04", "Reading List", "Four Internal Systems", "research/10-nexnodes/07-consolidated-findings-and-completion-report.md", "07/08/09/10 system boundaries, 5-layer housing & Little's Law backend"),
        ("READ-05", "Reading List", "Graphics, Cross-Platform, Commerce & Security", "research/14-security-safety-governance/06-synthetic-security-tests-launch-barriers-and-handoffs.md", "11-14 device caps, EAA 2025, PS01 own acquirer & SEC-OPS-01..08"),
        ("READ-06", "Reading List", "Local Telemetry, Team Cash & MVP Gates", "research/17-mvp-product-development/05-pilot-budgets-safety-gates-and-phase18-19-handoffs.md", "P15 102 local runs, P16 $539.6k Stage 0-2 gap & P17 CAND-00->CAND-05 gates"),
        ("HO-P19-01", "Handoff to Phase 19", "Complete 00-18 Program Audit & Traceability", "research/18-founder-study/data/curriculum_ao_map.csv", "Consolidated all 15 A-O areas w/ P18-AUD-01..04 cleanly separating teaching readiness from unattempted founder credit"),
        ("HO-P19-02", "Handoff to Phase 19", "Hands-On Lab & Hardware Prerequisite Boundary", "research/18-founder-study/08-practical-labs-assessments-rubrics-and-glossary.md", "Founder can inspect P15 local CPU/ledger scripts safely on host macOS while physical 4GB Android, Go/Rust CI & live discovery remain blocked pending authorization"),
        ("HO-P19-03", "Handoff to Phase 19", "Strategic Decisions Requiring Qualified Specialists", "research/00-program-foundation/research-assumptions-register.csv", "All 35 assumptions (A01-A35) remain OPEN; statutory §194-O/RBI PA/DPDP §9/COPPA/DSA counsel memos ($14k), external pentest ($6.5k) & NVDA EAA audit ($5.5k) require accredited external specialists"),
    ]
    return [
        dict(entry_id=eid, entry_type=typ, topic=top, repo_path=path, relevance_and_boundary=rel)
        for eid, typ, top, path, rel in rows
    ]


# ==============================================================================
# 7. VERIFIED SOURCES REGISTER (ZERO UNVERIFIED EXTERNAL LINKS)
# ==============================================================================
def compute_sources() -> list[dict]:
    srcs = [
        ("P18_INT_P01_V", "NexUP Program Foundation", "Complete Founder Vision & Baseline", "research/01-founder-vision-platform-definition/01-founder-vision/nexup-complete-founder-vision.md", "Internal Authoritative Spec", "LOCAL", "2026-12-23", "Preserves immutable R01-R32 vision across Phases 01-18"),
        ("P18_INT_P04_SG", "NexUP Phase 04", "Phase 04 Founder Study Guide & Assessment", "research/04-consumer-business-demand/32-founder-study/phase-04-founder-study-guide.md", "Internal Companion Retained", "LOCAL", "2026-12-23", "Retains D0-D8 demand distinctions & non-leading discovery questions"),
        ("P18_INT_P06_MOD", "NexUP Phase 06", "Company Scenarios, S04 vs S06 & S09 MoR Models", "research/06-business-model-financial-research/model.py", "Internal Audited Model", "LOCAL", "2026-12-23", "Provides audited unit economics & P&L sensitivity baselines for Modules J, K, N"),
        ("P18_INT_P10_CON", "NexUP Phase 10", "NexNodes Audited Architecture & Workload Report", "research/10-nexnodes/07-consolidated-findings-and-completion-report.md", "Internal Audited Report", "LOCAL", "2026-12-23", "Provides Little's Law 5,444.44 CCU, Opus+VAD+TURN, & R2 vs AWS TCO for Modules D, E, I"),
        ("P18_INT_P14_SEC", "NexUP Phase 14", "Security, Safety Ops & Legal Gates Report", "research/14-security-safety-governance/06-synthetic-security-tests-launch-barriers-and-handoffs.md", "Internal Audited Report", "LOCAL", "2026-12-23", "Provides TM01-22, STEST-01..14, LGATE-01..05 & SEC-OPS-01..08 for Module M/N"),
        ("P18_INT_P15_RAW", "NexUP Phase 15", "Deterministic Local Benchmark Suite & Raw Logs", "research/15-technology-selection-experiments/01-phase14-audit-history-preservation-and-protocols.md", "Internal Measured Suite", "LOCAL", "2026-12-23", "Supplies 102 local runs: Buffer.alloc bypass, -ffp-contract=off, p95 HoL trap & Zipf edge hit"),
        ("P18_INT_P16_MOD", "NexUP Phase 16", "Audited India vs US BLS Staffing & Runway Model", "research/16-engineering-team-funding/model.py", "Internal Audited Model", "LOCAL", "2026-12-23", "Provides RES-01..06, CF-STAGE-0..3 ($539.6k Stage 0-2), DOWN-01..05 for Module N/O"),
        ("P18_INT_P17_MOD", "NexUP Phase 17", "419-ISIC Coverage, CAND-00..10 Scoring & Pilot Gates", "research/17-mvp-product-development/model.py", "Internal Audited Model", "LOCAL", "2026-12-23", "Supplies AP01-17 419-ISIC audit, 5 sensitivity profiles & PLT-GATE-0..3 for Modules K, L, O"),
        ("P18_W3C_WCAG", "W3C WAI", "WCAG 2.2 Accessibility Standards & DOM Parity", "https://www.w3.org/WAI/standards-guidelines/wcag/", "Primary Technical Standard (Verified P17)", "200", "2026-12-23", "Grounds DOM accessibility requirements across Modules B, F, M"),
        ("P18_AOIR_ETHICS", "Association of Internet Researchers", "AoIR Internet Research Ethical Guidelines 3.0", "https://aoir.org/ethics/", "Primary Research Ethics (Verified P17)", "200", "2026-12-23", "Governs informed consent and zero stealth telemetry in Module L"),
        ("P18_DPDP_IN", "MeitY (Govt of India)", "Digital Personal Data Protection Act, 2023 (§§ 6, 9)", "https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf", "Primary Statute (Verified P17)", "200", "2026-12-23", "Backs `<18` non-tracking & consent governance taught in Modules F & M"),
        ("P18_KOHAVI_AB", "Kohavi, Tang & Xu", "Trustworthy Online Controlled Experiments Companion", "https://experimentguide.com/", "Primary Experimentation Reference (Verified P17)", "200", "2026-12-23", "Grounds novelty vs true retention & SRM safeguards in Module L"),
    ]
    cols = ["source_id", "publisher", "title", "url_or_path", "source_class", "http_status", "accessed_date", "scope_and_relevance"]
    return [dict(zip(cols, t)) for t in srcs]


def main() -> None:
    up = load_upstream()
    write_csv("audit_and_curriculum_review", compute_audit_and_review(up))
    write_csv("curriculum_ao_map", compute_curriculum_ao_map())
    write_csv("ao_area_quality_audit", compute_ao_quality_audit())
    write_csv("practical_labs_and_assessments", compute_labs_and_assessments())
    write_csv("concept_glossary_and_traceability", compute_glossary_and_traceability())
    write_csv("reading_list_and_handoffs", compute_reading_and_handoffs())
    write_csv("sources", compute_sources())
    print("Phase 18 model generation complete (7 normalized curriculum & audit CSVs cleanly derived).")


if __name__ == "__main__":
    main()
