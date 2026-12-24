# Report 05 — Immersive Commerce, Education and Entertainment Demand Research (Corrected v2)

> **Evidence Rigor Audit (`P21-CORR-08`):** Audited Shopify's `+94%` 3D conversion benchmark against `Visuality.fr`'s selection-bias critique (`SRC21-45/46`), replaced vendor marketing figures (`89%`) with peer-reviewed meta-analytic STEM effect sizes (`Hedges' g ≈ 0.40–0.78`, `SRC21-48`), and separated Event Organizers (`COM-05`) from `$0` free promotional concert crowds (`SRC21-17`).
> **Dataset Reference:** [commerce_edu_events_demand.csv](../data/commerce_edu_events_demand.csv)

---

## 1. Real-World Shopping & Dimensional Commerce (Section 9 Audit)

### Separating Validated Promise From Marketing Lore
- **What the Shopify `+94%` Figure Actually Shows (`SRC21-45 / SRC21-46`):** Originating in Shopify's 2022 product changelog, merchant cohort comparisons linked interactive `3D/AR` product previews with up to `+94%` higher conversion vs static photography. However, independent technical review (`Visuality.fr`, `SRC21-46`) identifies **four critical confounders**:
  1. *Severe selection bias:* Opt-in `Shopify Plus` brands selling furniture/home decor/eyewear inherently gain more from 3D than average stores.
  2. *Inline 360 rotation vs AR conflation:* Cannot attribute gains cleanly to full virtual scenes vs crisp 1-tap spin on existing product pages.
  3. *Simultaneous page upgrades:* Merchants adding 3D frequently upgrade photography, ad spend, and copywriting simultaneously.
  4. *Lack of peer-reviewed causal audits:* Exact baseline controls remain unpublished—meaning **`NexUP` MUST run its own controlled `2D vs 1-Click 3D vs Plaza` A/B trials (`INST-05`, Phase 17 `VPLAN-03`)** rather than budgeting `2x` uplift automatically.
- **Popularized "IKEA 40% Return Drop" Anecdotes:** Circulate widely in AR retail summaries without isolated audited IKEA financial proof—retained strictly as qualitative direction requiring merchant return-cost verification (`EXP-01`).
- **Checkout & Mobility Rule:** Across India (`Meesho 284M buyers`, `UPI 80%+`, `SRC21-35`) and SEA (`~25%` video commerce within `$185B–$226B` e-commerce, `SRC21-36`), buyers reject detours through walking virtual malls (`CEE-03`) and demand **zero-login direct URL previews** paired with **Merchant-Direct checkout (`PS01`, `92%` merchant funds retained)** (`COM-03`).

---

## 2. Education, STEM Virtual Labs & Institutional Procurement (Section 10 Audit)

- **Peer-Reviewed Efficacy (`SRC21-48`):** Independent meta-analyses (`Frontiers in Education` & `Frontiers in Psychology`, 2025) find **moderate-to-substantial positive learning gains (`pooled Hedges' g ≈ 0.40 to 0.78`)** when interactive virtual lab simulations are **blended directly into structured instructor-guided coursework** (`UNESCO ~269M` global tertiary enrollment pool, `SRC21-54`).
- **Commercial Reality vs. Consumer Wishful Thinking:**
  - `g ≈ 0.40–0.78` proves institutional B2B value where physical labs face safety hazards, broken equipment, or cadaver/reagent scarcity—**NOT spontaneous consumer Saturday entertainment**.
  - Free open simulations (`PhET`) prevent charging K-12 schools merely for basic HTML5 math sliders (`CEE-05`); NexUP's sustainable pricing power (`\$22/seat/yr` GEO-HI -> `\$3.30/seat` GEO-LMI PPP, `82%` Base logo retention `COM-04`) depends on **multi-user collaborative lab hardware + mandatory `Canvas/Moodle LTI SSO` + `<30 min` instructor prep (`A17`)**.

---

## 3. Event Organizers, Venues & Specialized Consulting (Section 11 Audit)

- **Organizers vs. Attendees (`COM-05 / SEG-04`):** `Fortnite Travis Scott` (`12.3M CCU`, `SRC21-17`) proves huge audience spectacle when an existing game client subsidizes free admission. Paid event organizer demand (`virtual conferences, workshops, ticketed fan VIP rooms, museum showcases`) commands an estimated **`~\$520/yr` net hosting/ticketing take (`GEO-HI Base`)**, leaving **`~84.6%` of gross ticket/sponsor proceeds directly with organizers/artists** while provisioning an **`8%` refund/cancellation reserve** for audio lag or no-shows.
- **High-Ticket Previews (`CEE-07/08`):** Hotel room, stadium sightline, and architectural CAD consults convert cleanly when embedded next to existing booking/proposal links, contrasting sharply with *Horizon Workrooms*' failure on routine daily meetings (`SRC21-37/39`).


---

## 4. Virtual Shopping Models A, B & C + Vertical Comparison (`Section 3 Integration`)

Added cleanly inside [`commerce_edu_events_demand.csv`](../data/commerce_edu_events_demand.csv) (`CEE-09..CEE-12`), three distinct retail delivery architectures produce drastically different economic outcomes:

| Shopping Model | Conversion & Adoption Mechanism | Industry Benchmarks (`Verified Caveats`) | Verdict for NexUP (`Stage 1 -> 4`) |
|---|---|---|---|
| **Model A: Direct 3D Showrooms Embedded on Web/WhatsApp** (`CEE-09`) | Zero login; opens interactive `<22 MB` SKU inspection inside existing merchant store & hands off cleanly to `Stripe / Razorpay / UPI` (`PS01`) | `NRF 2025` `19.3%` US online returns (`\$849.9B` retail total, `SRC21-64`); `Shopify` cohort lift (`w/ Visualty bias caveat`, `SRC21-45/46`); `Threekit` `+66%` auto/CPQ eng (`SRC21-67`); `Matterport` `3x` dwell (`SRC21-66`) | **HIGHEST CONSUMER & MERCHANT VALUE:** Primary Day-1 B2B wedge (`COM-03`, `53.7%` margin) |
| **Model B: Full Walking Multi-Store 3D Shopping Malls** (`CEE-10`) | Shopper enters avatar hub & walks corridors between stores | Documented Web3/VR mall closures; **`TikTok Shop` (`SRC21-65`) shows `>50%` of 2026 buyers convert via direct searchable `"Shop"` tabs**, proving shoppers prioritize fast search over scenic wandering | **UNSUITABLE DAY-1 GATEWAY:** Keep optional Stage 3–4 curated district ONLY *after* standalone store links work |
| **Model C: Social Co-Shopping Environments** (`CEE-11`) | Invited `2–4` friends, spouse, or remote interior advisor join a shared private 3D showroom link | Booming mobile social commerce (`\$64B->\$112B+` TikTok Shop; `~25%` SEA video commerce `SRC21-36`), yet synchronous avatar mall co-shopping stalls on everyday staples | **SELECTIVE HIGH-TICKET ADD-ON:** Works strictly via instant 1-link invite inside **Furniture, Weddings, Real Estate & Auto** |

### Industry Vertical Performance (`CEE-12`)
- **Furniture & Interior Design:** High reverse-freight damage/return cost justifies pre-buy millimeter room-scale 3D previews and live interior co-browsing (`IKEA / Matterport 31%` faster close pattern, `SRC21-66`; pending isolated NexUP A/B test `EXP-01`).
- **Automobiles:** Over `90%` pre-dealer research occurs `1–6` months ahead (`Threekit` `+66%` interactive engagement / higher trim attach rates, `SRC21-67`)—strong fit for dealer 3D trim links (`\$20k–\$60k+` AOV absorbs SaaS effortlessly).
- **Apparel & Fashion:** Faces highest global returns (**`24%–30%+` NRF online apparel; `>50%` sizing failures, `26%` bracketing**, `SRC21-64`), *yet* shoppers demand **AI body-fit / fabric drape try-on inside 2D web checkout** rather than slow 3D boutique walking.
- **Tourism & Hospitality:** Hotel suites, wedding venues, and stadium sightlines gain clear pre-booking clarity via static baked 3D walkthroughs (`Matterport` `62%–63%` buyer preference, `SRC21-66`).
- **Commodity Electronics & Staples:** Spec sheets (`RAM, camera sensor`), price-sort, and verified reviews outperform generic 3D renders on conversion margin.

---

## 5. Education Deployments vs. Experimental Demos (`Section 4 Integration`)

Updated cleanly across `CEE-04/05/13` and academic sources `SRC21-58/59/70..73`:
- **Regularly Deployed Commercial Systems vs. Experimental Demos:** Unlike one-off grant-funded single-headset research demos that stall once study hardware leaves campus, **deployed products win institutional renewal ONLY through browser/Chromebook ubiquity + LTI gradebook automation**:
  - **`PhET` (`SRC21-70`, Price Ceiling):** `250M+` annual runs across `50M` unique learners/yr (`1.9B+` cumulative runs, `120–130+` languages) completely free (`\$0` HTML5). Blocks any basic single-user physics/math simulator from charging K-12 schools.
  - **`Labster` (`SRC21-71 / 72`, Higher-Ed Chemistry/Biotech/Physics):** Deployed commercially across `3,000+` institutions (`6M+` students); seminal *Nature Biotechnology* RCT (`doi:10.1038/nbt.2955`) proved **`+76%` standalone and `+101%` blended learning outcomes**, corroborated by `2025 Frontiers Hedges' g 0.40–0.78` (`SRC21-48`).
  - **Medical & Anatomy Learning (`BMC Medical Education 2024`, `SRC21-73`):** Peer-reviewed meta- and regression analysis confirms **statistically significant higher spatial anatomy scores & learner satisfaction vs 2D slides** when software overcomes physical cadaver scarcity, balanced against licensing and prep time constraints (`CAMIL` scaffolding `SRC21-58`).
  - **Vocational & Industrial Engineering (`CEE-13`):** Skilled-trades/safety VR & desktop simulations succeed strictly inside employer/polytechnic certification cohorts where dangerous HVAC/electrical/factory gear costs `5x–20x` more than seat licenses (`COM-04` `82%` Base retention once IT/LTI approved).

---

## 6. Entertainment, Concerts, Theatres & Cinema (`Section 6 Integration`, `CEE-06/14`)

- **Occasional Mega-Spectacles vs. Recurring Cohorts:** *Fortnite* (`12.3M CCU`, `SRC21-17`) proves massive concurrent curiosity at `\$0` ticket price funded by IP brand marketing; conversely, *Wave XR* pivoted away from pure consumer VR concerts toward `YouTube/Twitch/gaming` broadcasts due to tight standalone VR reach, while *Eventbrite* behavioral surveys note virtual attendees join mainly to eliminate travel/ticket expense (~50% cited travel elimination in remote workshops).
- **Virtual Cinema & Theatres (`Bigscreen Beta SRC21-76`):** *SteamCharts* tracking shows `2,436` all-time Steam peak yet **routine daily/weekly peaks of only `~50–150` concurrent users** on PC (`plus standalone Meta Quest users`), confirming solo movie watchers overwhelmingly pick **`>1B` 4K Smart TVs (`Netflix 315M+ paid`, `SRC21-50`)** while 3D theatres retain **niche scheduled group watch-parties & intimate paid creator Q&As (`COM-05`, `~84.6%` host take after `8%` audio/cancellation reserve)**.
