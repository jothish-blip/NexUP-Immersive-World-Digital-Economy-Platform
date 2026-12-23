# 02 · Integrated Multi-Domain Research Report & Unified 4-System Architecture

## 1. Fixed Founder Vision & Four Internal Product Boundaries (`Phase 01 -> Phase 18`)

The founder's long-term vision ([Baseline](../00-program-foundation/founder-vision-baseline.md) & [`R01–R32`](../01-founder-vision-platform-definition/01-founder-vision/nexup-complete-founder-vision.md)) commits NexUP to pursuing a persistent, interconnected, cross-device `3D` world where people socialize, learn, create, work, run businesses, and leave freely while keeping physical fulfillment and legitimate earnings real. The commitment to explore this vision is settled; every implementation choice, market wedge, price, and stack remains strictly conditional on evidence.

```mermaid
flowchart TB
    subgraph Client ["NexWorld Client Presentation Layer (Browser Web-First CAD-01 + EAA 2D Parity)"]
        URL["Direct Deep URL (`PL10` Zero Mandatory Walk)"] <--> DOM["Semantic DOM Overlay (`WCAG 2.2 AA`: Cart, Syllabus, Mute, `FB12` Exit)"]
        RENDER["Client GPU Rasterizer (`Babylon` or `Three` UNDECIDED `ADR-01`: `<=22 MB` Wire `OPT-03`)"] <--> DOM
    end
    subgraph Core ["Four-System Authority & Data Plane"]
        ENG["NexEngine (`L1` Creator): JSON+glTF `<30m` Presets -> Immutable `SHA-256` Bundles (`Wasmtime` Deferred)"]
        HOU["NexHousing (`L2/L3` Rights): `5-Layer` Contractual Leases, `11-Role` RBAC, Cold Hibernate (`$0.0775/home`)"]
        NOD["NexNodes (`L4` Authority): `<=5m` JWT + `revocation_WAL`, `PO/LTI 1.3`, `Debits==Credits` Outbox, `600ms` ERP Break"]
    end
    subgraph Ext ["Physical World Settlement ($0 Custody Pre-PMF)"]
        PA["Merchant's Own Acquirer (`PS01` Stripe/Razorpay P2M — Seller Bears RTO & Tax)"]
        LMS["University Canvas / Moodle (`PS07` LTI 1.3 Grade Passback — `0` Child Tracking)"]
    end
    ENG -->|"INT01/XSYS01 Immutable Asset"| NOD
    HOU -->|"NXH-IF01..05 Lease/Offboard"| NOD
    DOM -->|"BP-04/05 AOI UDP vs HTTPS Tcp"| NOD
    NOD -->|"R2 Zero-Egress CDN"| RENDER
    NOD -->|"Idempotent Webhook / OAuth2"| PA
    NOD -->|"LTI 1.3 Signed Score"| LMS
```

- **`NexWorld` (`Phase 07`):** User-facing persistent world (`EN01–17` facets) built on **`4-plane` decoupling** (`cold state` vs `pooled simulation` vs `spatial AOI sync` vs `client rendering`), deep links coexisting with optional world traversal, zero compulsive dark streaks (`SA06`), and `1`-tap `FB12` voluntary exit.
- **`NexEngine` (`Phase 08`):** Creation pipeline normalizing `glTF 2.0` (`1u=1m`, `KTX2/Meshopt`), starting with `<30`-minute declarative JSON presets while deferring third-party imperative code cleanly to `Wasmtime + Linux cgroups` (`ADR-03`, avoiding custom C++ engine ruin).
- **`NexHousing` (`Phase 09`):** Non-speculative contractual space licenses across US/EU/UK/India law enforcing strict **`5-layer` (`L1->L4`) isolation** so suspended mall operators (`DSP10`) cannot wipe innocent merchant storefronts or `L4` buyer receipts (`30–90` day open `.glb + CSV` export).
- **`NexNodes` (`Phase 10`):** Exclusively **internal** backend (`SVC01–18`, `NN-IF01–09`) separating strong transactional Postgres ACID (`monotonic fencing locks`, `Debits==Credits` idempotency, `revocation_WAL` pre-open replay) from `3×3` AOI spatial movement (`WebRTC UDP`) and zero-egress object storage (`Cloudflare R2`).

---

## 2. Integrated Synthesis Across All `12` Researched Domains

| Research Domain | Reconciled Desk, Empirical & Local Telemetry Record (`Phases 02–18`) | Limits, Negative Evidence & Open Blockers |
|---|---|---|
| **Global Sectors (`P02/07/17`)** | All **`419` ISIC classes** (`88` divisions, `17 APs`, `105 DAX`) accounted for: **`149`** shortlisted (`AP01/02/05/13/14` -> `CAND-05`), **`156`** explicitly kept physical/`2D` (`AP06/07/11/16 + 34`), **`114`** deferred (`AP03/04/08/09/10/12/15/17`). | All `419` Phase 02 incremental grades remain **`Low`** confidence. |
| **Competitors (`P03/04`)** | `130` entries resolved (`79` full + `17` limited + `6` geo operating; `3` unavailable). External winners specialize (`3DDV`, `Labster`, Shopify AR). | `2026` shutdowns/exits (`Workrooms`, `Rec Room`, `ENGAGE XR`, `Spatial`, `HoloLens 2`, `Mesh`) expose retention & infra fragility. |
| **Consumer & Business Demand (`P04/17`)** | Strongest `D4–D5` external comps exist in rigid-SKU fit (`20–27%` return drop), CAD sign-off (`£2M` Birmingham), & hazardous labs (`Swansea £750k`, `Labster`). | `94%` UK adults non-VR; `85%` brand-world reject; `0.7%` mobile game D30; **NexUP direct demand = `D0` everywhere**. |
| **Work & Earnings (`P05/13`)** | Scheduled remote support, commissioned B2B packs & accredited instruction work conceptually ONLY around funded buyer problems (`support_bridge +\$85.35` @ `8h` wait). | Unpaid lobby waiting (`16h -> -\$110.38`) & creator income skew (`81.6%` UEFN `<\$100/yr`; Roblox `\$1,500/yr` median) invalidate passive earnings. |
| **Property & Commerce (`P06/09/13`)** | **`PS01` own acquirer (`\$0` custody)** + `PS07` institutional invoicing preserve gross margin; non-speculative hosting aligns with `Second Life`/`Gather` utility. | Pooled retail MoR (`S09/RWI-02 -\$10.17/order`), `<₹1,000` IN shopping (`-\$0.36`), Web3 land (`-89%/-95%`), & malls `<45%` fill fail (`A19/20`). |
| **Devices & Cross-Platform (`P11/12/15`)** | Browser Web Core (`CAD-01`, `\$0` Store tax) avoids `Apple 3.1.1`/`XP29` `WKWebView` Apple Pay blocks & `CPC-03` dual-native burn (`+\$73.8k/mo`); compressed `<=22 MB` local client saves `35×–67×` over cloud GPU. | `0` physical `<\$145` `4GB` Android (`DQT-01`), iOS `WKWebView` Jetsam, Smart TV D-pad, or cellular `4G` runs executed (`BLK-HW-ANDROID-IOS-TV`). |
| **Security, EAA & Governance (`P14/15`)** | Local telemetry verified `7/7` DNS SSRF blocks, `1,000`-burst `Debits==Credits`, `revocation_WAL` (`0/5` zombies), & `KMS` shredding (`5000==5000`). **EU EAA June 2025** mandates DOM parity outside `<canvas>`. | Open `<18` social causes `322.41%` T&S cost (`SEC-OPS-08`); external OWASP pentest (`\$6.5k`), EAA (`\$5.5k`), & tri-jurisdictional counsel (`\$14k`) blocked (`LGATE`). |
| **Team & Capital (`P16/17`)** | `20`-domain WBS (`26.0–43.25 PM` build). `RES-00` (`\$144/mo` existing HW) -> `RES-02` (`5.5 Total FTE`, `\$24.02k/mo`, `M5–12` `\$226.2k` dedup build; `4.31×` leaner than US BLS `RES-04 \$113.39k/mo`). | Audited Stage `0–2` (`M1–20`) cash = **`\$536,142.96`** w/ pilot rev, OR **`\$665,673.36`** `@ \$0` rev (`\$669.2k` pre-dedup) — exceeding `\$500k` pre-seed without `SISFS`/prepaid pilots. |
