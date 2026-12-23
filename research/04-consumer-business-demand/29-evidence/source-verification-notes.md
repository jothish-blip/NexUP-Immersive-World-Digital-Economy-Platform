# Source Evidence Verification, Independence & Provenance Notes

[Master Source Register (655 URLs)](../28-datasets/source-evidence-register.csv) · [Phase 03 References](../../03-competitor-historical-research/30-evidence/references.csv)

---

## 1. Source Scale & Independence Breakdown (Accessed `2026-12-22` & `2026-12-23`)

- **Total Unique Phase 04 External URLs:** **655** (distinct from the **213** Phase 03 URLs preserved via reconciliation).
- **Total Independent Source Groups:** **505** overall; **428 genuinely independent non-vendor groups** across **560 non-first-party URLs**:
  - `Independent external publication`: 443 URLs
  - `First party / vendor`: 95 URLs (strictly flagged for vendor bias!)
  - `Official government / regulator`: 42 URLs (`MoSPI`, `RBI`, `NPCI`, `TRAI`, `MoE`, `MSME`, `I4C`, `BLS`, `DOJ`, `AEPD`)
  - `Independent academic`: 35 URLs (incl. **21 canonical DOI links** covering 23 academic citations in psychology, education RCTs, cybersickness, VTO)
  - `Multilateral / standards body`: 22 URLs (`ITU`, `GSMA` / `World Bank`, `ILO`, `UNESCO`, `OECD`, `WHO`, `W3C`)
  - `Industry association / body`: 9 URLs (`NRF`, `FICCI–EY`, `GSMA`, `GDC`)
  - `Commercial analyst / analytics`: 6 URLs (`IDC`, `Gartner`, `Counterpoint`, `Trilliant Health`, `RevenueCat`)
  - `First party (audited filing)`: 3 URLs (`SEC 10-K/20-F` — `Roblox`, `Upwork`, `Meta`, `Fiverr` via EDGAR/IR)

## 2. Verbatim Grounding URL & Date Integrity Policy

1. **Zero Fabricated URLs:** Every search citation URL (`630` Vertex AI Search grounding redirects, `21` canonical `doi.org` links, `4` canonical direct URLs such as `https://www.w3.org/TR/WCAG22/` and `https://cybercrime.gov.in`) is stored **verbatim** as retrieved from `search_web` without manually guessing clean publisher slugs.
2. **Exact Chronology:** Batches A–D, E, and H were verified on `2026-12-22`; Waves 1–3 supplementary checks (`NRF`, `Makransky`, `Coban`, `CoinGecko`, `Second Life`, `Upwork 10-K`, `ILO`, `UEFN`, `GDC`, `RevenueCat`, `UK Tenders`, `BLS`, `FAIR Health`, `3DDV`) were accessed `2026-12-23`.
3. **Syndication Deduplication:** Multiple press articles summarizing a single filing (e.g., *Rec Room* closure, *MoSPI CMS:T 2025*, *Ofcom 2026*) share `independent_group_id` tracking and are never counted as independent statistical replications.
4. **Explicit Discrepancy & Gap Logs:** Secondary-recap edge cases (TRAI prepaid vs. postpaid ARPU snippet anomaly, IAMAI–Kantar offline base mismatch, ByondXR/OneRare/Rove stale vs. live domains, unverified secondary "38% US adults VR" citation excluded from primary counts) are flagged transparently rather than smoothed over.
