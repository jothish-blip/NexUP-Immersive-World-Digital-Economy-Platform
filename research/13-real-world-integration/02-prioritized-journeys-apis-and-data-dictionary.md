# 02 · Prioritized Journeys, Counterexamples, Partner API Contracts, and Data Dictionary

**Phase 13 · 23 December 2026 · Evidence-Ranked Real-World Journeys (`JR01..JR14`), Interoperability Schemas (`API01–API08`) & Minimal PII Dictionary (`FLD01–FLD16`).** Separates verified `D4/D5` market comparators (`Shopify/Autodesk/Swansea/IKEA/Fab`) from zero NexUP-specific validation (`D0`), embeds mandatory counterexamples per journey, and defines exact online price-lock + webhook flows across **Shopify GraphQL, ONDC/Beckn, Cal.com, LTI 1.3 AGS, and PSP APIs**.

[14 Ranked Journeys CSV](data/prioritized_journeys_and_counterexamples.csv) · [Partner Contracts & Data Dictionary CSV](data/partner_contracts_and_data_dictionary.csv) · [Sources `RW06–RW21, RW33`](data/sources.csv)

---

## 1. Real-World Event, Webhook & Idempotent Checkout Sequence (`Mermaid Diagram 1`)

```mermaid
sequenceDiagram
  autonumber
  actor Buyer as Buyer (Desktop / TV -> Phone)
  participant NW as NexWorld / NexNodes API
  participant ERP as Merchant ERP / Shopify / ONDC (`SLO-06 3s`)
  participant PSP as System Browser & PSP (`Acquirer / Connect`)

  Buyer->>NW: Browse 3D SKU / Approve Millimeter Spec (`FLD05`)
  NW->>ERP: `POST /inventory/lock` (`qty, ttl=300s` `API02`)
  alt ERP Unreachable (`>3s Timeout`)
    ERP-->>NW: Circuit Open (`FAIL06`)
    NW-->>Buyer: Degrade cleanly to 'Verify Stock Directly at Merchant'
  else Hold Confirmed & Cart Synced Across Devices
    ERP-->>NW: `hold_token + verified_price_minor`
    Note over Buyer,NW: Offline device drafts cart ONLY (NO offline payment queue! STA-05)
    Buyer->>NW: Click Pay Online -> `POST /checkout/prepare` (`API03`)
    NW->>ERP: Live Re-Price & Stock Check + Tax Jurisdiction (`FLD04`)
    alt Price or Stock Changed Since Draft (`HTTP 409`)
      ERP-->>NW: Delta Notice -> Prompt Fresh Buyer Confirmation (`FAIL04`)
    else Quote Valid Online
      NW-->>Buyer: Mint Fresh UUID `idempotency_key` -> Open System Browser (`XP29`)
      Buyer->>PSP: Complete UPI / Card / Apple Pay (`PS01/03`)
      PSP->>NW: Signed Raw-Byte HMAC Webhook (`Stripe/Razorpay Sig` `RW17`)
      NW->>NW: Deduplicate `UNIQUE(psp_event_id)` + Active `GET /intents/:id`
      NW->>ERP: Emit Outbox `FULFILL_CONFIRMED` (`track promised_ship_by_utc RW24`)
    end
  end
```

---

## 2. Prioritized Journey Highlights & Required Counterexamples (`prioritized_journeys_and_counterexamples.csv`)

Every candidate below reflects **external comparable demand (`D2–D5`) ONLY** — never proven NexUP willingness to pay (`D0`):
1. **Top Evidence Tier (`D4/D5`: `JR01–JR04`):** `JR01` custom-fit furnishings & apparel (`AP13/14`: clear physical return/fit problem; mitigated by mobile swatch/color limits & `<₹1k` India zero-referral ceiling), `JR02` institutional hazardous/vocational training (`AP05`: `Swansea £750k / UK MOD / LTI 1.3 AGS`), `JR03` B2B CAD/BIM revision reviews (`AP01/02`: `$149/seat`, desktop-first), and `JR04` commissioned B2B 3D brief contracts (`AP09`: `$300` milestone split, avoiding `$1,500/yr` royalty tail risk).
2. **Conditional / Niche Integration Tier (`D3–D4`: `JR05–JR10`):** `JR05` Tier-2 hardware warranty triage (`AP04` CRM escalation; counterexample: annotated WhatsApp photos win simple calls), `JR06` timestamped venue/hotel access previews (`AP03/12` strict `access_survey_timestamp`), `JR07` pre-lease malls paired ONLY with existing traffic (`A19`), `JR08` assisted household co-buying, `JR09` public zoning w/ EAA HTML tables (`AP10`), and `JR10` 1-on-1 live advisory (`AP11` IAP-exempt under `3.1.3(d)`).
3. **Excluded or Strict `2D`-Only Tier (`D0–D3`: `JR11–JR14`):** `JR11` pre-hire tours (keep lightweight/anti-scam), `JR12` logistics dispatch (`95%` `2D` WMS/GIS wins), `JR13` clinical/vet scheduling (`2D` calendar handoff ONLY — zero 3D medical diagnosis risk `DAX067`), and `JR14` tax/banking/KYC/gambling self-exclusion (`100%` `2D` WCAG HTML `AP07` + `34` unmapped ISICs).

---

## 3. Standardized Interoperability Protocols & Data Minimization (`partner_contracts_and_data_dictionary.csv`)

- **Retail & Commerce APIs (`Shopify RW12` vs `ONDC RW09`):** `Shopify Storefront GraphQL` provides synchronous SKU reads + external `checkoutUrl` redirects (`ideal for PS01 Merchant-Direct`); `ONDC / Beckn` relies on asynchronous `search/on_search -> select -> init -> confirm` callbacks + decoupled logistics participants (`ideal for unbundled Indian MSME/delivery reach post-RSF verification`). **Neither protocol permits NexUP 3D room scripts to alter merchant catalog prices or tax rates locally (`API01`).**
- **Booking & Education Standards (`Cal.com v2` & `1EdTech LTI 1.3 AGS` `RW33`):** `API02/06` use `300–600s` booking slot holds and OAuth2/JWT `LineItem/Score` posts with offline rural school queues (`STA-09`) backed by `3s` LMS timeouts.
- **Sixteen Strict Data-Minimization & Consent Rules (`FLD01–FLD16`):** Never share `NexWorld` public avatars with external couriers (`FLD01`); never store raw card PANs, plaintext bank secrets, exact home GPS coordinates (`use ISO billing country/postal for tax FLD04`), or buyer facial photos (`FLD05`); enforce India **DPDP `§9` (<18 verifiable guardian token & zero behavioral ads `FLD08`)**; and segregate `escrow_funds_liability` cleanly from platform revenue (`FLD14`).