# Source Evidence Verification, Independence & Provenance Notes

[Master Source Register (655 URLs)](../28-datasets/source-evidence-register.csv) · [Phase 03 References](../../03-competitor-historical-research/30-evidence/references.csv)

---

## Active correction for economic use · 23 December 2026

Join the [correction table](provenance-corrections.csv) to the [historical register](../28-datasets/source-evidence-register.csv) one to one on source_id. For downstream economic analysis the correction governs publisher, URL, date, scope and admissibility. Keep the original row for traceability. A destination host may be a distributor or a forum. OPEN means unknown. Do not infer authorship from a hostname or restore legacy confidence from a successful redirect.

The targeted check requested the first response from all 630 original grounding links without following the destination automatically. The HTTP 302 Location fields yielded 600 links to 591 distinct destination strings. Nine repeated destinations reference the first matching source ID. Even distinct addresses may share underlying evidence. Thirty requests returned HTTP 404. The remaining 25 original URLs bypassed this check. Across both sets there were 616 distinct nonempty destination strings. This invalidates reuse of the historical headline counts below as proof of independence.

| Status | Rows | Economic use |
|---|---:|---|
| Page reviewed | 20 | Retain only the reviewed scope. One repeats a destination |
| Related publication | 7 | Use support_url for the narrower observation only. Includes alternative evidence for two HTTP 404s, 599 and 621 |
| Prior review | 7 | Exact URL matches with the [Phase 03 source register](../../03-competitor-historical-research/29-datasets/index.md). The suffix identifies the reviewed record |
| Withhold | 2 | NPCI page content unavailable in retrieval and Ofgem mirror chronology in doubt |
| Destination only | 567 | Redirect recovered. Original content, publisher attribution and claim remain unverified here |
| Direct baseline | 24 | Existing direct or DOI reference outside the focused checks |
| Unresolved | 28 | No destination or reviewed substitute |

Checked records the reconciliation date. Prior reviews retain their own access dates. For the new page and related-publication checks, access was on 23 December 2026. Publication period may identify only a table vintage. The support URL may differ from the redirect when a fuller study or more relevant public record was found. This does not identify where an expired redirect once led. To repeat a transport check use a single ordinary GET to the original grounding URL, record status and the Location header, then compare destination strings before manual review. Destination changes over time remain possible.

The Roblox median for the year to December 2024 (167) and the later Phase 03 W37 window have different reference periods. Fiverr's linked exhibit (506) is a results announcement. Upwork's active clients (620) are purchasers. Neither is a wage sample. Retain a country-bounded age observation for 621 and exclude the former global share. Use 611 only as a forecast. The UK procurement search for 619 did not verify the three historical award amounts through original notices.

## Historical baseline · retained as recorded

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
