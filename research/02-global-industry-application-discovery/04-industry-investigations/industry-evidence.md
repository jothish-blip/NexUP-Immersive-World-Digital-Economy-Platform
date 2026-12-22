# Division evidence and detailed application decisions

[Division screen](divisions.md) · [Evidence rows](../23-datasets/industry-specific-evidence-register.csv) · [Application rows](../23-datasets/detailed-industry-applications.csv) · [Family links](../23-datasets/application-family-relationships.csv)

## Evidence boundary

The source archives were collected on 21 December 2026. The synthesis was completed on 22 December. Each case separates occupational evidence, industry activity and a proposed buyer decision. Use the class screen for remaining class differences. These purposively selected workflows do not represent a division or measure problem prevalence.

* **ON30** · [National Center for O*NET Development, O*NET® 30.0 Database](https://www.onetcenter.org/db_releases.html), August 2025, [local archive](../24-evidence/onet.zip). Occupation Data, Task Statements, Technology Skills and Work Context. Used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O*NET® is a trademark of USDOL/ETA. Selected, joined and annotated here. The occupational task is documented. The class association is analytical and may describe a downstream user. Task selection favors lexical overlap and core tasks with manual overrides. A technology example prioritized as in demand illustrates a digital alternative. Its adoption rate is unknown. Daily time pressure is category 5 of the CXP scale with suppressed rows excluded. Read the sample size and vintage before using it as a worker constraint. It cannot establish the cause of delay.
* **CBP22** · [US Census Bureau, 2022 County Business Patterns national file](https://www2.census.gov/programs-surveys/cbp/datasets/2022/cbp22us.zip), [local archive](../24-evidence/cbp22.zip). National legal-form total per selected NAICS code, joined using US1. A whole correspondence is preferred, then lower code order with explicit overrides for rail production, insurance and sports. No collections-agency proxy for general government. A star flags partial coverage. The employer count and payroll belong to the proxy industry alone. Never sum repeated proxies or attribute a whole industry's payroll to the proposed task. Retain original noise flags. Public, own-account and household work can be absent. These administrative estimates and occupational observations are independent contextual inputs with high confidence in extracted values and low transfer confidence.
* **Judgments** · [Case inputs](../24-evidence/application-judgments.txt) contain the selected class, occupational prefix, family, participants, payer, action, content role, target, fee basis, objection and proposed problem. Buyer models are illustrative. Each target is an unresolved potential customer problem. Objections are plausible constraints, not measured failure rates. Compare the cost of production, updates and staff assistance with avoided mistakes. No specific organization has verified the problem, committed a purchase or shown immersion necessary in these rows. See [commercial review](../28-final-reports/commercial-evidence-and-demand-gaps.md) for neighboring evidence. Named competing routes are leads for Phase 03, with exact workflow parity open.
* **Transfer** · GXUSA and GXIND in the [geography table](../23-datasets/geographic-evidence-expansion.csv) show about 94% and 60% internet use in 2023 respectively. For India retain a printable or assisted path for site reviews, compressed offline copies for teaching and telephone fallback for transactions. Test local language, access, wages and buyer authority separately. These national averages cannot describe individual businesses. Reproduce with `python3 -B 26-scripts-and-validation/industry-evidence.py` after generating the base tables.

## IS01 · Crop and animal production, hunting and related service activities

**Activities** · Growing of non-perennial crops · Growing of perennial crops · Plant propagation · Animal production · Mixed farming · Support activities to agriculture and post-harvest crop activities · Hunting, trapping and related service activities

**Economic setting** · crop sales. Grower and extension adviser compare site plans before committing scarce land. Field observation and seasonal yield still decide. Compare a marked map and travel cost.

### DAX001 · Growing of rice (IS0112)

**Evidence IEV001.** No suitable code match to an employer series in this extract. Spending remains open. The occupational analogue is Farmers, Ranchers, and Other Agricultural Managers (11-9013.00). O*NET task 21377 reads “Position and regulate plant irrigation systems, and program environmental and irrigation control computers.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Parcel plans omit elevation differences.

**Decision to test.** Grower and irrigation adviser · Check plot boundaries with a contour overlay. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Water cooperative) to test “Altered field allocation” and include the work of the survey technician in a seasonal workshop scenario.

**Reason to stop.** Elevation errors reverse flow assumptions. Validate with Water cooperative against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS02 · Forestry and logging

**Activities** · Silviculture and other forestry activities · Logging · Gathering of non-wood forest products · Support services to forestry

**Economic setting** · timber contracts. Forester and contractor align restoration zones across ownership boundaries. Seasonal imagery can miss recent loss. Verify stands locally before allocating crews.

### DAX002 · Silviculture and other forestry activities (IS0210)

**Evidence IEV002.** US 113110 · Timber Tract Operations (XW79) recorded 477 employer establishments and USD 247,657 thousand annual payroll in 2022. The occupational analogue is Foresters (19-1032.00). O*NET task 195 reads “Monitor contract compliance and results of forestry activities to assure adherence to government regulations.” The occupational context includes geographic information system as a technology example and 0.60% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** A canopy proposal crosses property boundaries.

**Decision to test.** Landowner and contractor · Compare canopy loss proposals across parcel edges. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Forestry association) to test “Boundary dispute resolved” and include the work of the gis editor in a planning retainer scenario.

**Reason to stop.** Seasonal imagery hides recent loss. Validate with Forestry association against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS03 · Fishing and aquaculture

**Activities** · Fishing · Aquaculture

**Economic setting** · farm output sales. Cooperative compares landing schedules with processing space. Real water conditions and catch quality require local checks.

### DAX003 · Freshwater aquaculture (IS0322)

**Evidence IEV003.** No suitable code match to an employer series in this extract. Spending remains open. The occupational analogue is First-Line Supervisors of Farming, Fishing, and Forestry Workers (45-1011.00). O*NET task 23340 reads “Assign tasks such as feeding and treatment of animals, and cleaning and maintenance of animal quarters.” The occupational context includes project management software as a technology example and 39.57% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** A collection vehicle cannot turn at the pond.

**Decision to test.** Fish farmer and hauler · Mark access pinch points for collection vehicles. Start with schedule board or route map. Optional route model. Preserve only what the decision needs (shift snapshot). Team confirmation. Ask the proposed buyer (Pond operator) to test “Fewer inaccessible pickups” and include the work of the site surveyor in a yard review scenario.

**Reason to stop.** Road conditions change. Validate with Pond operator against Schedule board or route map. Include rapid obsolescence and obtain a costed buyer decision. The [AP16 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS05 · Mining of coal and lignite

**Activities** · Mining of hard coal · Mining of lignite

**Economic setting** · coal supply. Site manager briefs new personnel on approved visitor areas. Use controlled induction material. No operational model or substitute for supervision.

### DAX004 · Mining of hard coal (IS0510)

**Evidence IEV004.** US 212113 · Anthracite Mining (XW108) recorded 53 employer establishments and USD 59,953 thousand annual payroll in 2022. The occupational analogue is Mining and Geological Engineers, Including Mining Safety Engineers (17-2151.00). O*NET task 3569 reads “Prepare technical reports for use by mining, engineering, and management personnel.” The occupational context includes computer aided design cad software as a technology example and 15.97% daily time pressure (08/2018). Verify both with the actual workforce.

**Risk to verify.** Visitors arrive unfamiliar with permitted spaces.

**Decision to test.** Visitor and educator · Rehearse visitor orientation on a fictional site. Start with video or supervised practice. Screen rehearsal first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Mine museum) to test “Independent visitor orientation” and include the work of the educator in a course license scenario.

**Reason to stop.** Physical supervision still required. Validate with Mine museum against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS06 · Extraction of crude petroleum and natural gas

**Activities** · Extraction of crude petroleum · Extraction of natural gas

**Economic setting** · commodity contracts. Operator reviews public infrastructure proposals with communities. Keep sensitive facility detail out. Consultation cannot establish physical performance.

### DAX005 · Extraction of crude petroleum (IS0610)

**Evidence IEV005.** US 211120 · Crude Petroleum Extraction (XW103) recorded 3,973 employer establishments and USD 10,449,305 thousand annual payroll in 2022. The occupational analogue is Petroleum Engineers (17-2171.00). O*NET task 3582 reads “Specify and supervise well modification and stimulation programs to maximize oil and gas recovery.” The occupational context includes computer aided design cad software as a technology example and 11.64% daily time pressure (08/2020). Verify both with the actual workforce.

**Risk to verify.** Residents cannot compare landscape effects.

**Decision to test.** Resident and facilitator · Compare public landscape alternatives. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Operator outreach office) to test “Better understood objections” and include the work of the landscape artist in a consultation commission scenario.

**Reason to stop.** Visual persuasion may bias views. Validate with Operator outreach office against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS07 · Mining of metal ores

**Activities** · Mining of iron ores · Mining of non-ferrous metal ores

**Economic setting** · ore offtake. Planner compares restoration plans at closure. A smooth landscape image can conceal contamination. Require independent site records.

### DAX006 · Mining of iron ores (IS0710)

**Evidence IEV006.** US 212210 · Iron Ore Mining (XW109) recorded 26 employer establishments and USD 528,811 thousand annual payroll in 2022. The occupational analogue is Mining and Geological Engineers, Including Mining Safety Engineers (17-2151.00). O*NET task 3569 reads “Prepare technical reports for use by mining, engineering, and management personnel.” The occupational context includes computer aided design cad software as a technology example and 15.97% daily time pressure (08/2018). Verify both with the actual workforce.

**Risk to verify.** Restoration drawings mix survey dates.

**Decision to test.** Steward and resident · Compare dated contours of restored land. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Land rehabilitation authority) to test “Clearer restoration feedback” and include the work of the survey analyst in a review contract scenario.

**Reason to stop.** Requires independent monitoring. Validate with Land rehabilitation authority against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS08 · Other mining and quarrying

**Activities** · Quarrying of stone, sand and clay · Mining and quarrying n.e.c.

**Economic setting** · quarry sales. Quarry supplier explains source and finish to a buyer. Samples determine texture and grade. Generic commodity orders gain little.

### DAX007 · Quarrying of stone, sand and clay (IS0810)

**Evidence IEV007.** US 212311 · Dimension Stone Mining and Quarrying (XW117) recorded 395 employer establishments and USD 317,032 thousand annual payroll in 2022. The occupational analogue is Stonemasons (47-2022.00). O*NET task 8767 reads “Shape, trim, face and cut marble or stone preparatory to setting, using power saws, cutting equipment, and hand tools.” The occupational context includes accounting software as a technology example and 25.86% daily time pressure (08/2025). Verify both with the actual workforce.

**Risk to verify.** The chosen grain runs across a seam.

**Decision to test.** Stone buyer and fabricator · Rotate slab orientation before cutting. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Quarry showroom) to test “Fewer disputed finishes” and include the work of the material photographer in a design add-on scenario.

**Reason to stop.** Physical swatch still decisive. Validate with Quarry showroom against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS09 · Mining support service activities

**Activities** · Support activities for petroleum and natural gas extraction · Support activities for other mining and quarrying

**Economic setting** · field service fees. Service buyer scopes contractor work before mobilization. Remote planning cannot verify current site conditions.

### DAX008 · Support activities for petroleum and natural gas extraction (IS0910)

**Evidence IEV008.** US 213111 · Drilling Oil and Gas Wells (XW134) recorded 2,008 employer establishments and USD 5,405,172 thousand annual payroll in 2022. The occupational analogue is Petroleum Engineers (17-2171.00). O*NET task 3582 reads “Specify and supervise well modification and stimulation programs to maximize oil and gas recovery.” The occupational context includes computer aided design cad software as a technology example and 11.64% daily time pressure (08/2020). Verify both with the actual workforce.

**Risk to verify.** A visitor cannot verify entrance access.

**Decision to test.** Contractor and coordinator · Preview visitor facilities and accessible entrances. Start with job video or paid visit. Optional site preview. Preserve only what the decision needs (current site version). Solo with questions. Ask the proposed buyer (Field contractor) to test “Fewer unsuitable assignments” and include the work of the site illustrator in a induction budget scenario.

**Reason to stop.** Restricted information rules. Validate with Field contractor against Job video or paid visit. Include bias and accessibility and obtain a costed buyer decision. The [AP15 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS10 · Manufacture of food products

**Activities** · Processing and preserving of meat · Processing and preserving of fish, crustaceans and molluscs · Processing and preserving of fruit and vegetables · Manufacture of vegetable and animal oils and fats · Manufacture of dairy products · Manufacture of grain mill products, starches and starch products · Manufacture of other food products · Manufacture of prepared animal feeds

**Economic setting** · bakery orders. Processor presents a batch to wholesale buyers and checks packaging constraints. Taste and freshness resist simulation. Test samples against display cost.

### DAX009 · Manufacture of bakery products (IS1071)

**Evidence IEV009.** US 311811 · Retail Bakeries (XW258) recorded 8,979 employer establishments and USD 2,900,219 thousand annual payroll in 2022. The occupational analogue is Bakers (51-3011.00). O*NET task 20819 reads “Check products for quality, and identify damaged or expired goods.” The occupational context includes spreadsheet software as a technology example and 61.71% daily time pressure (07/2015). Verify both with the actual workforce.

**Risk to verify.** A centrepiece blocks the place settings.

**Decision to test.** Customer and decorator · Compare centerpiece size to table dimensions. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Bakery) to test “Approved cake dimensions” and include the work of the catalog editor in a design deposit scenario.

**Reason to stop.** Taste remains offline. Validate with Bakery against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS11 · Manufacture of beverages

**Activities** · Manufacture of beverages

**Economic setting** · beverage distribution. Producer compares a branded display with the distributor before print. Sensory judgment and age restrictions weaken consumer promotion.

### DAX010 · Manufacture of wines (IS1102)

**Evidence IEV010.** US 312130 · Wineries (XW288) recorded 4,494 employer establishments and USD 3,691,497 thousand annual payroll in 2022. The occupational analogue is Food Scientists and Technologists (19-1012.00). O*NET task 7494 reads “Inspect food processing areas to ensure compliance with government regulations and standards for sanitation, safety, quality, and waste management.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Guests cannot locate heritage collection points.

**Decision to test.** Visitor and guide · Compare collection routes through a heritage property. Start with photography and museum visit. Optional 3D object. Preserve only what the decision needs (curated edition). Solo or facilitated. Ask the proposed buyer (Winery tourism office) to test “More accurate visit planning” and include the work of the local historian in a tour fee scenario.

**Reason to stop.** Exclude product promotion. Validate with Winery tourism office against Photography and museum visit. Include digitization and cultural permissions and obtain a costed buyer decision. The [AP17 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS12 · Manufacture of tobacco products

**Activities** · Manufacture of tobacco products

**Economic setting** · regulated wholesale. Compliance manager reviews product records. Avoid promotional immersion and unnecessary exposure.

### DAX011 · Manufacture of tobacco products (IS1200)

**Evidence IEV011.** US 312230 · Tobacco Manufacturing (XW291) recorded 133 employer establishments and USD 965,285 thousand annual payroll in 2022. The occupational analogue is Compliance Officers (13-1041.00). O*NET task 21447 reads “Evaluate applications, records, or documents to gather information about eligibility or liability issues.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Product records become hard to retrieve.

**Decision to test.** Auditor and supplier · Keep controlled records searchable in plain forms. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Compliance lead) to test “Traceable audit trail” and include the work of the forms designer in a no world fee scenario.

**Reason to stop.** Reject promotional immersion. Validate with Compliance lead against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS13 · Manufacture of textiles

**Activities** · Spinning, weaving and finishing of textiles · Manufacture of other textiles

**Economic setting** · textile orders. Mill and buyer inspect pattern alignment before cutting. Use a swatch for feel and colour. Repeated geometry may justify digital previews.

### DAX012 · Manufacture of carpets and rugs (IS1393)

**Evidence IEV012.** US 314110 · Carpet and Rug Mills (XW304) recorded 225 employer establishments and USD 1,353,129 thousand annual payroll in 2022. The occupational analogue is Textile Knitting and Weaving Machine Setters, Operators, and Tenders (51-6063.00). O*NET task 14164 reads “Inspect products to ensure that specifications are met and to determine if machines need adjustment.” The occupational context includes spreadsheet software as a technology example and 49.99% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** A carpet motif disappears beneath furniture.

**Decision to test.** Designer and buyer · Inspect motif scale beneath furniture. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Rug dealer) to test “Fewer scale mismatches” and include the work of the textile artist in a catalog subscription scenario.

**Reason to stop.** Screen color unreliable. Validate with Rug dealer against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS14 · Manufacture of wearing apparel

**Activities** · Manufacture of wearing apparel, except fur apparel · Manufacture of articles of fur · Manufacture of knitted and crocheted apparel

**Economic setting** · tailoring fees. Tailor and customer choose alterations from a draft. Avoid retaining body scans. Verify fit at a physical fitting.

### DAX013 · Manufacture of wearing apparel, except fur apparel (IS1410)

**Evidence IEV013.** US 315220 · Men's and Boys' Cut and Sew Apparel Manufacturing (XW323) recorded 421 employer establishments and USD 436,204 thousand annual payroll in 2022. The occupational analogue is Tailors, Dressmakers, and Custom Sewers (51-6052.00). O*NET task 12175 reads “Fit and study garments on customers to determine required alterations.” The occupational context includes word processing software as a technology example and 78.80% daily time pressure (08/2020). Verify both with the actual workforce.

**Risk to verify.** Clients interpret hem length differently.

**Decision to test.** Customer and tailor · Mark hem preference on a generic figure. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Alteration shop) to test “Agreed alterations” and include the work of the garment designer in a commission quote scenario.

**Reason to stop.** No body scan or fit guarantee. Validate with Alteration shop against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS15 · Manufacture of leather and related products

**Activities** · Tanning and dressing of leather; manufacture of luggage, handbags, saddlery and harness; dressing and dyeing of fur · Manufacture of footwear

**Economic setting** · leather goods sales. Designer compares accessories against use context. Durability and comfort require handling.

### DAX014 · Manufacture of luggage, handbags and the like, saddlery and harness (IS1512)

**Evidence IEV014.** US 316992 · Women's Handbag and Purse Manufacturing (XW334) recorded 76 employer establishments and USD 101,916 thousand annual payroll in 2022. The occupational analogue is Shoe and Leather Workers and Repairers (51-6041.00). O*NET task 14065 reads “Dye, soak, polish, paint, stamp, stitch, stain, buff, or engrave leather or other materials to obtain desired effects, decorations, or shapes.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A rigid item will not fit the bag.

**Decision to test.** Traveler and maker · Test rigid items against bag envelope. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Bag studio) to test “Wrong-size returns avoided” and include the work of the modeler in a custom order scenario.

**Reason to stop.** Flexible fabric changes fit. Validate with Bag studio against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS16 · Manufacture of wood and of products of wood and cork, except furniture; manufacture of articles of straw and plaiting materials

**Activities** · Sawmilling and planing of wood · Manufacture of products of wood, cork, straw and plaiting materials

**Economic setting** · joinery contracts. Joiner checks custom work with a builder before fabrication. Wrong measurements waste stock. Compare a dimensioned sketch and site survey.

### DAX015 · Manufacture of builders' carpentry and joinery (IS1622)

**Evidence IEV015.** US 321214 · Truss Manufacturing (XW345) recorded 856 employer establishments and USD 2,169,956 thousand annual payroll in 2022. The occupational analogue is Cabinetmakers and Bench Carpenters (51-7011.00). O*NET task 12211 reads “Verify dimensions or check the quality or fit of pieces to ensure adherence to specifications.” The occupational context includes computer aided design cad software as a technology example and 38.67% daily time pressure (07/2015). Verify both with the actual workforce.

**Risk to verify.** Two planned doors collide.

**Decision to test.** Joiner and builder · Review conflicting door swings. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Joinery shop) to test “Fewer onsite remakes” and include the work of the drafter in a project fee scenario.

**Reason to stop.** Rough opening may differ. Validate with Joinery shop against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS17 · Manufacture of paper and paper products

**Activities** · Manufacture of paper and paper products

**Economic setting** · packaging supply. Converter checks a package proof with the purchaser. Flat specifications suffice for commodity sheets.

### DAX016 · Manufacture of corrugated paper and paperboard and of containers of paper and paperboard (IS1702)

**Evidence IEV016.** US 322211 · Corrugated and Solid Fiber Box Manufacturing (XW371) recorded 1,052 employer establishments and USD 5,522,325 thousand annual payroll in 2022. The occupational analogue is Packaging and Filling Machine Operators and Tenders (51-9111.00). O*NET task 3142 reads “Attach identification labels to finished packaged items, or cut stencils and stencil information on containers, such as lot numbers or shipping destinations.” The occupational context includes spreadsheet software as a technology example and 62.54% daily time pressure (07/2017). Verify both with the actual workforce.

**Risk to verify.** Printed instructions fold out of sight.

**Decision to test.** Printer and brand owner · Fold label artwork around corners. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Carton converter) to test “Fewer obscured labels” and include the work of the packaging designer in a proof fee scenario.

**Reason to stop.** A paper mockup can win. Validate with Carton converter against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS18 · Printing and reproduction of recorded media

**Activities** · Printing and service activities related to printing · Reproduction of recorded media

**Economic setting** · print runs. Printer obtains approval before producing a run. A PDF proof covers flat media. Physical proof remains useful for color.

### DAX017 · Printing (IS1811)

**Evidence IEV017.** US 323117 · Books Printing (XW393) recorded 385 employer establishments and USD 1,029,916 thousand annual payroll in 2022. The occupational analogue is Printing Press Operators (51-5112.00). O*NET task 19430 reads “Start presses and pull proofs to check for ink coverage and density, alignment, and registration.” The occupational context includes document management software as a technology example and 84.65% daily time pressure (08/2020). Verify both with the actual workforce.

**Risk to verify.** Curvature distorts a signed flat proof.

**Decision to test.** Brand owner and printer · Publish curved surface proofs for sign-off. Start with existing editor or hosted viewer. Interactive object. Preserve only what the decision needs (edition history). Editorial review. Ask the proposed buyer (Print studio) to test “Fewer proof cycles” and include the work of the prepress artist in a service fee scenario.

**Reason to stop.** Color proof remains physical. Validate with Print studio against Existing editor or hosted viewer. Include review and compatibility and obtain a costed buyer decision. The [AP09 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS19 · Manufacture of coke and refined petroleum products

**Activities** · Manufacture of coke oven products · Manufacture of refined petroleum products

**Economic setting** · refined product supply. Buyer verifies contracted specifications at receipt. An environment does little for assay or reconciliation.

### DAX018 · Manufacture of refined petroleum products (IS1920)

**Evidence IEV018.** US 324110 · Petroleum Refineries (XW395) recorded 153 employer establishments and USD 8,812,320 thousand annual payroll in 2022. The occupational analogue is Petroleum Pump System Operators, Refinery Operators, and Gaugers (51-8093.00). O*NET task 14309 reads “Signal other workers by telephone or radio to operate pumps, open and close valves, and check temperatures.” The occupational context includes spreadsheet software as a technology example and 34.85% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** Receipts lose transaction references.

**Decision to test.** Account clerk and buyer · Keep receipt matching in enterprise records. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Refinery procurement) to test “Corrected invoices” and include the work of the data steward in a no world fee scenario.

**Reason to stop.** No geometric decision. Validate with Refinery procurement against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS20 · Manufacture of chemicals and chemical products

**Activities** · Manufacture of basic chemicals, fertilizers and nitrogen compounds, plastics and synthetic rubber in primary forms · Manufacture of other chemical products · Manufacture of man-made fibres

**Economic setting** · paint wholesale. Supplier communicates approved product information to a buyer. Use official data sheets for specifications. No process advice.

### DAX019 · Manufacture of paints, varnishes and similar coatings, printing ink and mastics (IS2022)

**Evidence IEV019.** US 325510 · Paint and Coating Manufacturing (XW429) recorded 1,142 employer establishments and USD 3,020,072 thousand annual payroll in 2022. The occupational analogue is Painters, Construction and Maintenance (47-2141.00). O*NET task 11514 reads “Apply paint, stain, varnish, enamel, or other finishes to equipment, buildings, bridges, or other structures, using brushes, spray guns, or rollers.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Lighting changes apparent colour.

**Decision to test.** Specifier and customer · Compare finishes under disclosed lighting assumptions. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Coatings supplier) to test “Fewer unsuitable samples ordered” and include the work of the material artist in a display service scenario.

**Reason to stop.** No pigment guarantee. Validate with Coatings supplier against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS21 · Manufacture of basic pharmaceutical products and pharmaceutical preparations

**Activities** · Manufacture of pharmaceuticals, medicinal chemical and botanical products

**Economic setting** · pharmaceutical supply. Institution checks supplier documentation and packaging identity. Never infer efficacy from realistic rendering.

### DAX020 · Manufacture of pharmaceuticals, medicinal chemical and botanical products (IS2100)

**Evidence IEV020.** US 325411 · Medicinal and Botanical Manufacturing (XW424) recorded 754 employer establishments and USD 2,788,829 thousand annual payroll in 2022. The occupational analogue is Pharmacists (29-1051.00). O*NET task 1812 reads “Maintain records, such as pharmacy files, patient profiles, charge system files, inventories, control records for radioactive nuclei, or registries of poisons, narcotics, or controlled drugs.” The occupational context includes medical software as a technology example and 83.21% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** Product codes are misread from imagery.

**Decision to test.** Buyer and compliance lead · Keep product identifiers in verified text. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Purchasing office) to test “Auditable purchase” and include the work of the record editor in a no world fee scenario.

**Reason to stop.** Do not infer efficacy. Validate with Purchasing office against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS22 · Manufacture of rubber and plastics products

**Activities** · Manufacture of rubber products · Manufacture of plastics products

**Economic setting** · moulded parts supply. Engineer reviews component interfaces with a customer before tooling. Tolerance and material behavior require real tests.

### DAX021 · Manufacture of plastics products (IS2220)

**Evidence IEV021.** US 326111 · Plastics Bag and Pouch Manufacturing  (XW451) recorded 352 employer establishments and USD 2,339,325 thousand annual payroll in 2022. The occupational analogue is Molding, Coremaking, and Casting Machine Setters, Operators, and Tenders, Metal and Plastic (51-4072.00). O*NET task 10174 reads “Measure and visually inspect products for surface and dimension defects to ensure conformance to specifications, using precision measuring instruments.” The occupational context includes spreadsheet software as a technology example and 39.13% daily time pressure (07/2016). Verify both with the actual workforce.

**Risk to verify.** A casing fouls the adjoining part.

**Decision to test.** Customer engineer and maker · Check housing envelope against mating part. Start with cad viewer or sample. Rotatable assembly. Preserve only what the decision needs (model version). Asynchronous engineer review. Ask the proposed buyer (Molding shop) to test “Fewer conflicting interfaces” and include the work of the cad author in a design review scenario.

**Reason to stop.** Material distortion needs tests. Validate with Molding shop against CAD viewer or sample. Include version control and secrecy and obtain a costed buyer decision. The [AP02 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS23 · Manufacture of other non-metallic mineral products

**Activities** · Manufacture of glass and glass products · Manufacture of non-metallic mineral products n.e.c.

**Economic setting** · stone orders. Architect reviews material layout in a room. Light and scale may mislead. Confirm finish with a sample.

### DAX022 · Cutting, shaping and finishing of stone (IS2396)

**Evidence IEV022.** US 327991 · Cut Stone and Stone Product Manufacturing (XW491) recorded 2,134 employer establishments and USD 2,047,006 thousand annual payroll in 2022. The occupational analogue is Stone Cutters and Carvers, Manufacturing (51-9195.03). O*NET task 12615 reads “Verify depths and dimensions of cuts or carvings to ensure adherence to specifications, blueprints, or models, using measuring instruments.” The occupational context includes spreadsheet software as a technology example and 55.04% daily time pressure (07/2015). Verify both with the actual workforce.

**Risk to verify.** A slab joint crosses a cutout.

**Decision to test.** Installer and client · Slide slab seams across openings. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Stone workshop) to test “Accepted countertop layout” and include the work of the surface designer in a quotation service scenario.

**Reason to stop.** Each slab differs. Validate with Stone workshop against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS24 · Manufacture of basic metals

**Activities** · Manufacture of basic iron and steel · Manufacture of basic precious and other non-ferrous metals · Casting of metals

**Economic setting** · cast parts supply. Foundry and designer examine proposed shape before sampling. Geometry review cannot certify metallurgy.

### DAX023 · Casting of iron and steel (IS2431)

**Evidence IEV023.** US 331210 · Iron and Steel Pipe and Tube Manufacturing from Purchased Steel (XW499) recorded 260 employer establishments and USD 2,061,740 thousand annual payroll in 2022. The occupational analogue is Foundry Mold and Coremakers (51-4071.00). O*NET task 12050 reads “Clean and smooth molds, cores, and core boxes, and repair surface imperfections.” The occupational context includes computer aided design cad software as a technology example and 48.43% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** The proposed casting differs from the sample.

**Decision to test.** Drafter and buyer · Overlay external shape revisions before sampling. Start with cad viewer or sample. Rotatable assembly. Preserve only what the decision needs (model version). Asynchronous engineer review. Ask the proposed buyer (Foundry) to test “Fewer rejected drawings” and include the work of the cad author in a review retainer scenario.

**Reason to stop.** No material certification. Validate with Foundry against CAD viewer or sample. Include version control and secrecy and obtain a costed buyer decision. The [AP02 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS25 · Manufacture of fabricated metal products, except machinery and equipment

**Activities** · Manufacture of structural metal products, tanks, reservoirs and steam generators · Manufacture of weapons and ammunition · Manufacture of other fabricated metal products; metalworking service activities

**Economic setting** · fabrication contract. Fabricator aligns a contractor drawing with space constraints. No production instructions or safety certification. Check dimensions with qualified staff.

### DAX024 · Manufacture of structural metal products (IS2511)

**Evidence IEV024.** US 332311 · Prefabricated Metal Building and Component Manufacturing (XW539) recorded 799 employer establishments and USD 1,937,492 thousand annual payroll in 2022. The occupational analogue is Structural Metal Fabricators and Fitters (51-2041.00). O*NET task 10036 reads “Verify conformance of workpieces to specifications, using squares, rulers, and measuring tapes.” The occupational context includes office suite software as a technology example and 42.98% daily time pressure (08/2024). Verify both with the actual workforce.

**Risk to verify.** A connection overlaps another assembly.

**Decision to test.** Fabricator and site engineer · Compare connection volumes to surrounding space. Start with cad viewer or sample. Rotatable assembly. Preserve only what the decision needs (model version). Asynchronous engineer review. Ask the proposed buyer (Steel contractor) to test “Fewer geometry conflicts” and include the work of the detailer in a bid service scenario.

**Reason to stop.** Approved drawings govern. Validate with Steel contractor against CAD viewer or sample. Include version control and secrecy and obtain a costed buyer decision. The [AP02 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS26 · Manufacture of computer, electronic and optical products

**Activities** · Manufacture of electronic components and boards · Manufacture of computers and peripheral equipment · Manufacture of communication equipment · Manufacture of consumer electronics · Manufacture of measuring, testing, navigating and control equipment; watches and clocks · Manufacture of irradiation, electromedical and electrotherapeutic equipment · Manufacture of optical instruments and photographic equipment · Manufacture of magnetic and optical media

**Economic setting** · hardware sales. Integrator compares device placement and usability with procurement. A demonstration cannot verify accuracy or compatibility.

### DAX025 · Manufacture of computers and peripheral equipment (IS2620)

**Evidence IEV025.** US 334111 · Electronic Computer Manufacturing (XW694) recorded 224 employer establishments and USD 1,651,689 thousand annual payroll in 2022. The occupational analogue is Computer Hardware Engineers (17-2061.00). O*NET task 7407 reads “Design and develop computer hardware and support peripherals, including central processing units (CPUs), support logic, microprocessors, custom integrated circuits, and printers and disk drives.” The occupational context includes development environment software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A connector cannot be reached.

**Decision to test.** IT buyer and technician · Review rear connector clearance inside enclosure. Start with cad viewer or sample. Rotatable assembly. Preserve only what the decision needs (model version). Asynchronous engineer review. Ask the proposed buyer (Computer integrator) to test “Fewer return visits” and include the work of the cad author in a integration service scenario.

**Reason to stop.** Does not verify compatibility. Validate with Computer integrator against CAD viewer or sample. Include version control and secrecy and obtain a costed buyer decision. The [AP02 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS27 · Manufacture of electrical equipment

**Activities** · Manufacture of electric motors, generators, transformers and electricity distribution and control apparatus · Manufacture of batteries and accumulators · Manufacture of wiring and wiring devices · Manufacture of electric lighting equipment · Manufacture of domestic appliances · Manufacture of other electrical equipment

**Economic setting** · fixture supply. Facilities team checks equipment envelopes against available space. Electrical installation and inspection remain on site.

### DAX026 · Manufacture of electric lighting equipment (IS2740)

**Evidence IEV026.** US 335110 · Electric Lamp Bulb and Part Manufacturing (XW725) recorded 63 employer establishments and USD 154,046 thousand annual payroll in 2022. The occupational analogue is Lighting Technicians (27-4015.00). O*NET task 22679 reads “Match light fixture settings, such as brightness and color, to lighting design plans.” The occupational context includes office suite software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A fixture obstructs a seated view.

**Decision to test.** Designer and occupant · Inspect obstruction and glare by viewpoint. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Lighting showroom) to test “Fewer fixture relocations” and include the work of the lighting artist in a design fee scenario.

**Reason to stop.** Measured illumination still needed. Validate with Lighting showroom against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS28 · Manufacture of machinery and equipment n.e.c.

**Activities** · Manufacture of general-purpose machinery · Manufacture of special-purpose machinery

**Economic setting** · component sales. Equipment buyer reviews a proposed layout with maintenance staff. Buyer needs verified clearance and site survey. Compare supplier CAD before a hosted room.

### DAX027 · Manufacture of other pumps, compressors, taps and valves (IS2813)

**Evidence IEV027.** US 332911 · Industrial Valve Manufacturing (XW574) recorded 458 employer establishments and USD 2,457,739 thousand annual payroll in 2022. The occupational analogue is Industrial Machinery Mechanics (49-9041.00). O*NET task 11822 reads “Record repairs and maintenance performed.” The occupational context includes spreadsheet software as a technology example and 22.30% daily time pressure (08/2021). Verify both with the actual workforce.

**Risk to verify.** Maintenance space is inaccessible.

**Decision to test.** Maintenance planner and vendor · Check access envelope in approved layout. Start with cad viewer or sample. Rotatable assembly. Preserve only what the decision needs (model version). Asynchronous engineer review. Ask the proposed buyer (Plant manager) to test “Lower relocation cost” and include the work of the engineering drafter in a vendor seat scenario.

**Reason to stop.** Proprietary files unavailable. Validate with Plant manager against CAD viewer or sample. Include version control and secrecy and obtain a costed buyer decision. The [AP02 family](../23-datasets/immersive-application-register.csv) provides context only.

### DAX090 · Manufacture of other pumps, compressors, taps and valves (IS2813)

**Evidence IEV090.** US 332911 · Industrial Valve Manufacturing (XW574) recorded 458 employer establishments and USD 2,457,739 thousand annual payroll in 2022. The occupational analogue is Industrial Machinery Mechanics (49-9041.00). O*NET task 11815 reads “Repair or maintain the operating condition of industrial production or processing machinery or equipment.” The occupational context includes spreadsheet software as a technology example and 22.30% daily time pressure (08/2021). Verify both with the actual workforce.

**Risk to verify.** Similar equipment variants are confused.

**Decision to test.** New technician and supervisor · Identify approved equipment variants in a mock workshop. Start with video or supervised practice. Screen rehearsal first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Equipment vendor) to test “Fewer mistaken identifications” and include the work of the product trainer in a training contract scenario.

**Reason to stop.** Static catalog may tie. Validate with Equipment vendor against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS29 · Manufacture of motor vehicles, trailers and semi-trailers

**Activities** · Manufacture of motor vehicles · Manufacture of bodies (coachwork) for motor vehicles; manufacture of trailers and semi-trailers · Manufacture of parts and accessories for motor vehicles

**Economic setting** · vehicle orders. Fleet buyer tests configuration against passengers and loads. Test drive and inspection determine physical acceptance.

### DAX028 · Manufacture of motor vehicles (IS2910)

**Evidence IEV028.** US 336111 · Automobile Manufacturing (XW747) recorded 171 employer establishments and USD 12,764,875 thousand annual payroll in 2022. The occupational analogue is Automotive Engineers (17-2141.02). O*NET task 16433 reads “Conduct automotive design reviews.” The occupational context includes computer aided design cad software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Boarding dimensions omit mobility aids.

**Decision to test.** Fleet buyer and rider · Compare wheelchair space and boarding geometry. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Fleet operator) to test “Shortlist suitable vehicles” and include the work of the vehicle designer in a fleet review scenario.

**Reason to stop.** Real transfers must be observed. Validate with Fleet operator against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS30 · Manufacture of other transport equipment

**Activities** · Building of ships and boats · Manufacture of railway locomotives and rolling stock · Manufacture of air and spacecraft and related machinery · Manufacture of military fighting vehicles · Manufacture of transport equipment n.e.c.

**Economic setting** · rolling stock tender. Transport designer checks passenger movement in a mock-up. Certified engineering and physical testing remain separate.

### DAX029 · Manufacture of railway locomotives and rolling stock (IS3020)

**Evidence IEV029.** US 336510 · Railroad Rolling Stock Manufacturing (XW790) recorded 211 employer establishments and USD 2,074,934 thousand annual payroll in 2022. The occupational analogue is Mechanical Engineers (17-2141.00). O*NET task 1418 reads “Provide feedback to design engineers on customer problems or needs.” The occupational context includes computer aided design cad software as a technology example and 9.14% daily time pressure (08/2024). Verify both with the actual workforce.

**Risk to verify.** A carriage aisle narrows at a bend.

**Decision to test.** Passenger panel and planner · Review proposed carriage circulation. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Transit authority) to test “More usable feedback” and include the work of the access modeler in a review contract scenario.

**Reason to stop.** Mock-up needed for reach. Validate with Transit authority against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS31 · Manufacture of furniture

**Activities** · Manufacture of furniture

**Economic setting** · cabinet order. Household and maker agree furniture size before cutting. Room measurements and comfortable seating need physical confirmation.

### DAX030 · Manufacture of furniture (IS3100)

**Evidence IEV030.** US 337110 · Wood Kitchen Cabinet and Countertop Manufacturing (XW801) recorded 6,118 employer establishments and USD 4,853,916 thousand annual payroll in 2022. The occupational analogue is Cabinetmakers and Bench Carpenters (51-7011.00). O*NET task 12211 reads “Verify dimensions or check the quality or fit of pieces to ensure adherence to specifications.” The occupational context includes computer aided design cad software as a technology example and 38.67% daily time pressure (07/2015). Verify both with the actual workforce.

**Risk to verify.** A cabinet cannot clear the stairs.

**Decision to test.** Household and maker · Check a cabinet through stair bends before sign-off. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Cabinet shop) to test “Avoid redelivery” and include the work of the furniture designer in a design deposit scenario.

**Reason to stop.** Bad measurements defeat preview. Validate with Cabinet shop against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS32 · Other manufacturing

**Activities** · Manufacture of jewellery, bijouterie and related articles · Manufacture of musical instruments · Manufacture of sports goods · Manufacture of games and toys · Manufacture of medical and dental instruments and supplies · Other manufacturing n.e.c.

**Economic setting** · instrument sale. Specialist maker previews a commission with the customer. A shop can lose money modeling low-value one-off items.

### DAX031 · Manufacture of musical instruments (IS3220)

**Evidence IEV031.** US 339992 · Musical Instrument Manufacturing (XW866) recorded 615 employer establishments and USD 695,542 thousand annual payroll in 2022. The occupational analogue is Musical Instrument Repairers and Tuners (49-9063.00). O*NET task 11871 reads “Compare instrument pitches with tuning tool pitches to tune instruments.” The occupational context includes analytical or scientific software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A recording conceals the feel of an instrument.

**Decision to test.** Musician and retailer · Defer instrument selection to audition. Start with site visit and physical sample. Physical encounter. Preserve only what the decision needs (none). Direct encounter. Ask the proposed buyer (Music shop) to test “Correct appointment” and include the work of the catalog editor in a no world fee scenario.

**Reason to stop.** Tone is decisive. Validate with Music shop against Site visit and physical sample. Include false confidence and obtain a costed buyer decision. The [AP06 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS33 · Repair and installation of machinery and equipment

**Activities** · Repair of fabricated metal products, machinery and equipment · Installation of industrial machinery and equipment

**Economic setting** · repair fee. Technician and client identify the equipment revision before dispatch. Remote orientation can reduce repeat visits. Never claim visual checks replace repair.

### DAX032 · Repair of machinery (IS3312)

**Evidence IEV032.** US 811212 · Computer and Office Machine Repair and Maintenance (XW1547) recorded 4,675 employer establishments and USD 1,697,116 thousand annual payroll in 2022. The occupational analogue is Industrial Machinery Mechanics (49-9041.00). O*NET task 11815 reads “Repair or maintain the operating condition of industrial production or processing machinery or equipment.” The occupational context includes spreadsheet software as a technology example and 22.30% daily time pressure (08/2021). Verify both with the actual workforce.

**Risk to verify.** A technician brings the wrong variant.

**Decision to test.** Owner and field technician · Point to equipment variant before dispatch. Start with photo chat or service visit. Photos before depth. Preserve only what the decision needs (support ticket). Pair optional. Ask the proposed buyer (Repair network) to test “First visit resolves issue” and include the work of the parts illustrator in a service license scenario.

**Reason to stop.** Model revision may be wrong. Validate with Repair network against Photo chat or service visit. Include catalogue upkeep and obtain a costed buyer decision. The [AP04 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS35 · Electricity, gas, steam and air conditioning supply

**Activities** · Electric power generation, transmission and distribution · Manufacture of gas; distribution of gaseous fuels through mains · Steam and air conditioning supply

**Economic setting** · power tariffs. Utility discusses proposed public works with residents. Publish only approved public context. Actual supply depends on real assets.

### DAX033 · Electric power generation, transmission and distribution (IS3510)

**Evidence IEV033.** US 221111 · Hydroelectric Power Generation (XW142) recorded 552 employer establishments and USD 508,017 thousand annual payroll in 2022. The occupational analogue is Electrical Engineers (17-2071.00). O*NET task 20730 reads “Investigate customer or public complaints to determine the nature and extent of problems.” The occupational context includes computer aided design cad software as a technology example and 26.25% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** Residents dispute easement boundaries.

**Decision to test.** Residents and planning team · Compare views of proposed public easements. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Public utility) to test “Specific public comments” and include the work of the gis analyst in a consultation contract scenario.

**Reason to stop.** Omit sensitive infrastructure. Validate with Public utility against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS36 · Water collection, treatment and supply

**Activities** · Water collection, treatment and supply

**Economic setting** · water tariffs. Water authority explains service-area expansion in a meeting. Customer billing and water quality results need accessible records.

### DAX034 · Water collection, treatment and supply (IS3600)

**Evidence IEV034.** US 221310 · Water Supply and Irrigation Systems (XW153) recorded 4,430 employer establishments and USD 3,002,986 thousand annual payroll in 2022. The occupational analogue is Water and Wastewater Treatment Plant and System Operators (51-8031.00). O*NET task 928 reads “Collect and test water and sewage samples, using test equipment and color analysis standards.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A service map leaves edge addresses ambiguous.

**Decision to test.** Residents and facilitator · Review public service-area proposals. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Municipal utility) to test “Clearer consultation responses” and include the work of the map designer in a engagement contract scenario.

**Reason to stop.** Quality requires independent tests. Validate with Municipal utility against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS37 · Sewerage

**Activities** · Sewerage

**Economic setting** · sewerage charges. Municipality schedules disruption notices with affected households. An accessible street map can outperform a detailed model.

### DAX035 · Sewerage (IS3700)

**Evidence IEV035.** US 221320 · Sewage Treatment Facilities (XW155) recorded 562 employer establishments and USD 414,866 thousand annual payroll in 2022. The occupational analogue is Water and Wastewater Treatment Plant and System Operators (51-8031.00). O*NET task 928 reads “Collect and test water and sewage samples, using test equipment and color analysis standards.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Residents miss a temporary notice.

**Decision to test.** Resident and road coordinator · Publish temporary street notices with text alternatives. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Utility) to test “Fewer misdirected trips” and include the work of the map editor in a no world fee scenario.

**Reason to stop.** Short closure defeats build cost. Validate with Utility against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS38 · Waste collection, treatment and disposal activities; materials recovery

**Activities** · Waste collection · Waste treatment and disposal · Materials recovery

**Economic setting** · collection contract. Collector coordinates pickup areas with property managers. Site signage and licensed treatment remain decisive.

### DAX036 · Collection of non-hazardous waste (IS3811)

**Evidence IEV036.** US 562111 · Solid Waste Collection (XW1399) recorded 10,761 employer establishments and USD 15,461,157 thousand annual payroll in 2022. The occupational analogue is Refuse and Recyclable Material Collectors (53-7081.00). O*NET task 19932 reads “Make special pickups of recyclable materials, such as food scraps, used oil, discarded computers, or other electronic items.” The occupational context includes analytical or scientific software as a technology example and 50.35% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** A parked vehicle blocks collection.

**Decision to test.** Collector and building manager · Compare loading bay access with bin positions. Start with schedule board or route map. Optional route model. Preserve only what the decision needs (shift snapshot). Team confirmation. Ask the proposed buyer (Property operator) to test “Fewer failed pickups” and include the work of the site illustrator in a site contract scenario.

**Reason to stop.** Temporary obstructions. Validate with Property operator against Schedule board or route map. Include rapid obsolescence and obtain a costed buyer decision. The [AP16 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS39 · Remediation activities and other waste management services

**Activities** · Remediation activities and other waste management services

**Economic setting** · remediation contract. Land steward shares before-and-after restoration proposals. Require measured outcomes before claims of recovery.

### DAX037 · Remediation activities and other waste management services (IS3900)

**Evidence IEV037.** US 562910 · Remediation Services (XW1407) recorded 5,852 employer establishments and USD 6,713,014 thousand annual payroll in 2022. The occupational analogue is Environmental Scientists and Specialists, Including Health (19-2041.00). O*NET task 15220 reads “Provide scientific or technical guidance, support, coordination, or oversight to governmental agencies, environmental programs, industry, or the public.” The occupational context includes geographic information system as a technology example and 2.65% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** An outdated terrain image misleads reviewers.

**Decision to test.** Resident and environmental reviewer · Compare historic and proposed public land surfaces. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Restoration sponsor) to test “Better informed consultation” and include the work of the gis editor in a project fee scenario.

**Reason to stop.** Rendering cannot verify recovery. Validate with Restoration sponsor against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS41 · Construction of buildings

**Activities** · Construction of buildings

**Economic setting** · construction milestone billing. Builder and occupants walk proposed rooms before sign-off. BIM viewers already show geometry. Test whether non-experts catch costly late changes.

### DAX038 · Construction of buildings (IS4100)

**Evidence IEV038.** US 236115 · New Single-Family Housing Construction (except For-Sale Builders) (XW157) recorded 59,568 employer establishments and USD 15,139,468 thousand annual payroll in 2022. The occupational analogue is Construction Managers (11-9021.00). O*NET task 3318 reads “Inspect or review projects to monitor compliance with building and safety codes or other regulations.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A clearance conflict emerges after approval.

**Decision to test.** Tenant and contractor · Inspect clearances before accepting plans. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Developer) to test “Lower variation count” and include the work of the bim author in a project seat scenario.

**Reason to stop.** Existing BIM may suffice. Validate with Developer against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

### DAX091 · Construction of buildings (IS4100)

**Evidence IEV091.** US 236115 · New Single-Family Housing Construction (except For-Sale Builders) (XW157) recorded 59,568 employer establishments and USD 15,139,468 thousand annual payroll in 2022. The occupational analogue is Occupational Health and Safety Specialists (19-5011.00). O*NET task 11063 reads “Recommend measures to help protect workers from potentially hazardous work methods, processes, or materials.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A trainee misreads a sign.

**Decision to test.** New worker and trainer · Recognize approved site signs in fictional surroundings. Start with video or supervised practice. Screen rehearsal first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Building contractor) to test “Independent sign comprehension” and include the work of the site educator in a induction fee scenario.

**Reason to stop.** No substitution for onsite instruction. Validate with Building contractor against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS42 · Civil engineering

**Activities** · Construction of roads and railways · Construction of utility projects · Construction of other civil engineering projects

**Economic setting** · infrastructure tender. Public planner compares route impacts in consultation. Display uncertainties and preserve accessible written objections.

### DAX039 · Construction of roads and railways (IS4210)

**Evidence IEV039.** US 237310 · Highway, Street, and Bridge Construction (XW171) recorded 9,202 employer establishments and USD 28,345,235 thousand annual payroll in 2022. The occupational analogue is Civil Engineers (17-2051.00). O*NET task 19608 reads “Design or engineer systems to efficiently dispose of chemical, biological, or other toxic wastes.” The occupational context includes computer aided design cad software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Pedestrians cannot compare crossing visibility.

**Decision to test.** Seated traveler and engineer · Compare proposed crossing views. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Transport agency) to test “More specific access concerns” and include the work of the gis technician in a consultation fee scenario.

**Reason to stop.** Offline voices excluded. Validate with Transport agency against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS43 · Specialized construction activities

**Activities** · Demolition and site preparation · Electrical, plumbing and other construction installation activities · Building completion and finishing · Other specialized construction activities

**Economic setting** · installation fee. Trades coordinate interfaces during fit-out. Record changes after each trade. A stale model can cause rework.

### DAX040 · Plumbing, heat and air-conditioning installation (IS4322)

**Evidence IEV040.** US 238220 · Plumbing, Heating, and Air-Conditioning Contractors (XW188) recorded 109,601 employer establishments and USD 82,235,079 thousand annual payroll in 2022. The occupational analogue is Plumbers, Pipefitters, and Steamfitters (47-2152.00). O*NET task 23476 reads “Anchor steel supports from ceiling joists to hold pipes in place.” The occupational context includes accounting software as a technology example and 35.21% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** Two trades reserve the same ceiling space.

**Decision to test.** Trades and site manager · Highlight competing ceiling space in revisions. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Building contractor) to test “Reduced coordination rework” and include the work of the building drafter in a project license scenario.

**Reason to stop.** As-built deviation. Validate with Building contractor against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS45 · Wholesale and retail trade and repair of motor vehicles and motorcycles

**Activities** · Sale of motor vehicles · Maintenance and repair of motor vehicles · Sale of motor vehicle parts and accessories · Sale, maintenance and repair of motorcycles and related parts and accessories

**Economic setting** · garage bill. Dealer and service team check vehicle choice or replacement item. Exact identification beats appearance. Compare a searchable parts list.

### DAX041 · Maintenance and repair of motor vehicles (IS4520)

**Evidence IEV041.** US 811111 · General Automotive Repair (XW1533) recorded 84,101 employer establishments and USD 19,210,879 thousand annual payroll in 2022. The occupational analogue is Automotive Service Technicians and Mechanics (49-3023.00). O*NET task 23526 reads “Estimate costs of vehicle repair.” The occupational context includes internet browser software as a technology example and 51.66% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** A damage report omits the panel side.

**Decision to test.** Vehicle owner and service agent · Identify panel location and revision. Start with photo chat or service visit. Photos before depth. Preserve only what the decision needs (support ticket). Pair optional. Ask the proposed buyer (Dealership) to test “Correct intake routing” and include the work of the parts editor in a support contract scenario.

**Reason to stop.** Serial lookup easier. Validate with Dealership against Photo chat or service visit. Include catalogue upkeep and obtain a costed buyer decision. The [AP04 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS46 · Wholesale trade, except of motor vehicles and motorcycles

**Activities** · Wholesale on a fee or contract basis · Wholesale of agricultural raw materials and live animals · Wholesale of food, beverages and tobacco · Wholesale of household goods · Wholesale of machinery, equipment and supplies · Other specialized wholesale · Non-specialized wholesale trade

**Economic setting** · dealer margin. Distributor demonstrates a product range before a buyer places a bulk order. Repeat commodity purchases need stock and price first.

### DAX042 · Wholesale of agricultural machinery, equipment and supplies (IS4653)

**Evidence IEV042.** US 423820 · Farm and Garden Machinery and Equipment Merchant Wholesalers (XW927) recorded 7,451 employer establishments and USD 7,785,884 thousand annual payroll in 2022. The occupational analogue is Farm Equipment Mechanics and Service Technicians (49-3041.00). O*NET task 13749 reads “Reassemble machines and equipment following repair, testing operation and making adjustments, as necessary.” The occupational context includes spreadsheet software as a technology example and 28.06% daily time pressure (08/2025). Verify both with the actual workforce.

**Risk to verify.** An implement cannot clear a gate.

**Decision to test.** Dealer and grower · Check implement width against property gates. Start with cad viewer or sample. Rotatable assembly. Preserve only what the decision needs (model version). Asynchronous engineer review. Ask the proposed buyer (Distributor) to test “Fewer unsuitable orders” and include the work of the equipment illustrator in a sales service scenario.

**Reason to stop.** Farm inspection remains. Validate with Distributor against CAD viewer or sample. Include version control and secrecy and obtain a costed buyer decision. The [AP02 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS47 · Retail trade, except of motor vehicles and motorcycles

**Activities** · Retail sale in non-specialized stores · Retail sale of food, beverages and tobacco in specialized stores · Retail sale of automotive fuel in specialized stores · Retail sale of information and communications equipment in specialized stores · Retail sale of other household equipment in specialized stores · Retail sale of cultural and recreation goods in specialized stores · Retail sale of other goods in specialized stores · Retail sale via stalls and markets · Retail trade not in stores, stalls or markets

**Economic setting** · retail margin. Household compares items with a companion before private checkout. Keep direct reorder and avoid leaking purchase history. Verify stock at source.

### DAX043 · Retail sale of electrical household appliances, furniture, lighting equipment and other household articles in specialized stores (IS4759)

**Evidence IEV043.** US 442110 · Furniture Stores (XW1014) recorded 22,286 employer establishments and USD 9,905,306 thousand annual payroll in 2022. The occupational analogue is Retail Salespersons (41-2031.00). O*NET task 694 reads “Greet customers and ascertain what each customer wants or needs.” The occupational context includes document management software as a technology example and 20.32% daily time pressure (08/2018). Verify both with the actual workforce.

**Risk to verify.** Household members disagree on placement.

**Decision to test.** Household and adviser · Agree placement in shared room then order privately. Start with shared links and cart. Shared board first. Preserve only what the decision needs (decision list). Group input. Ask the proposed buyer (Furniture retailer) to test “More suitable selections” and include the work of the catalog designer in a assisted sale scenario.

**Reason to stop.** Data exposure and setup. Validate with Furniture retailer against Shared links and cart. Include social pressure and privacy and obtain a costed buyer decision. The [AP14 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS49 · Land transport and transport via pipelines

**Activities** · Transport via railways · Other land transport · Transport via pipeline

**Economic setting** · rail fares. Passenger or dispatcher checks transfer constraints before travel. Live status and ticketing are more important during disruption.

### DAX044 · Passenger rail transport, interurban (IS4911)

**Evidence IEV044.** US 487110 · Scenic and Sightseeing Transportation, Land (XW1136) recorded 709 employer establishments and USD 361,309 thousand annual payroll in 2022. The occupational analogue is Railroad Conductors and Yardmasters (53-4031.00). O*NET task 10707 reads “Record departure and arrival times, messages, tickets and revenue collected, and passenger accommodations and destinations.” The occupational context includes spreadsheet software as a technology example and 28.41% daily time pressure (07/2013). Verify both with the actual workforce.

**Risk to verify.** A platform change adds steps.

**Decision to test.** Transfer passenger and assistant · Preview level changes on a dated map. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Station manager) to test “Fewer missed connections” and include the work of the access guide in a operator contract scenario.

**Reason to stop.** Live lift status needed. Validate with Station manager against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS50 · Water transport

**Activities** · Sea and coastal water transport · Inland water transport

**Economic setting** · ferry fares. Operator shows boarding or cargo constraints to a customer. Weather and actual terminal access need fresh updates.

### DAX045 · Sea and coastal passenger water transport (IS5011)

**Evidence IEV045.** US 483112 · Deep Sea Passenger Transportation (XW1110) recorded 86 employer establishments and USD 1,315,158 thousand annual payroll in 2022. The occupational analogue is Captains, Mates, and Pilots of Water Vessels (53-5021.00). O*NET task 23802 reads “Direct courses and speeds of ships, based on specialized knowledge of local winds, weather, water depths, tides, currents, and hazards.” The occupational context includes office suite software as a technology example and 47.41% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** A passenger cannot verify the boarding route.

**Decision to test.** Traveler and ferry operator · Compare approved boarding paths. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Port authority) to test “Fewer unsuitable bookings” and include the work of the access guide in a operator contract scenario.

**Reason to stop.** Conditions vary hourly. Validate with Port authority against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS51 · Air transport

**Activities** · Passenger air transport · Freight air transport

**Economic setting** · air fares. Traveler previews an unfamiliar terminal or seat. Carrier controls actual assignment. Connection anxiety may be better served by directions.

### DAX046 · Passenger air transport (IS5110)

**Evidence IEV046.** US 481111 · Scheduled Passenger Air Transportation (XW1101) recorded 1,787 employer establishments and USD 40,063,984 thousand annual payroll in 2022. The occupational analogue is Flight Attendants (53-2031.00). O*NET task 9649 reads “Assist passengers entering or disembarking the aircraft.” The occupational context includes spreadsheet software as a technology example and 67.65% daily time pressure (08/2021). Verify both with the actual workforce.

**Risk to verify.** The approach to a reserved seat is too narrow.

**Decision to test.** Passenger and booking staff · Compare seat approach paths for assigned cabin. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Airline) to test “More accurate seat choices” and include the work of the cabin modeler in a booking add-on scenario.

**Reason to stop.** Aircraft swaps invalidate view. Validate with Airline against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

### DAX092 · Passenger air transport (IS5110)

**Evidence IEV092.** US 481111 · Scheduled Passenger Air Transportation (XW1101) recorded 1,787 employer establishments and USD 40,063,984 thousand annual payroll in 2022. The occupational analogue is Flight Attendants (53-2031.00). O*NET task 9643 reads “Determine special assistance needs of passengers, such as small children, the elderly, or persons with disabilities.” The occupational context includes spreadsheet software as a technology example and 67.65% daily time pressure (08/2021). Verify both with the actual workforce.

**Risk to verify.** An agent misunderstands a passenger request.

**Decision to test.** Trainee and assessor · Role-play a passenger accessibility request. Start with video or supervised practice. Voice or video first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Airline) to test “Better service communication” and include the work of the service trainer in a training seat scenario.

**Reason to stop.** No certification from role-play. Validate with Airline against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS52 · Warehousing and support activities for transportation

**Activities** · Warehousing and storage · Support activities for transportation

**Economic setting** · storage charges. Warehouse lead coordinates loading bays and transfer routes. Existing routing tools win for routine dispatch. Check clearance in person.

### DAX047 · Warehousing and storage (IS5210)

**Evidence IEV047.** US 493110 · General Warehousing and Storage (XW1174) recorded 15,416 employer establishments and USD 57,121,709 thousand annual payroll in 2022. The occupational analogue is Stockers and Order Fillers (53-7065.00). O*NET task 23887 reads “Provide assistance or direction to other stockroom, warehouse, or storage yard workers.” The occupational context includes word processing software as a technology example and 17.17% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** Two shifts claim a staging bay.

**Decision to test.** Warehouse lead and dispatcher · Resolve staging area overlaps before a shift. Start with schedule board or route map. Optional route model. Preserve only what the decision needs (shift snapshot). Team confirmation. Ask the proposed buyer (Depot operator) to test “Fewer blocked collections” and include the work of the layout analyst in a site license scenario.

**Reason to stop.** Rapid stock movement. Validate with Depot operator against Schedule board or route map. Include rapid obsolescence and obtain a costed buyer decision. The [AP16 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS53 · Postal and courier activities

**Activities** · Postal activities · Courier activities

**Economic setting** · per parcel fee. Customer specifies a handoff and follows delivery. Do not expose household locations or add steps to tracking.

### DAX048 · Courier activities (IS5320)

**Evidence IEV048.** US 492110 · Couriers and Express Delivery Services (XW1172) recorded 11,667 employer establishments and USD 40,746,551 thousand annual payroll in 2022. The occupational analogue is Couriers and Messengers (43-5021.00). O*NET task 7016 reads “Sort items to be delivered according to the delivery route.” The occupational context includes spreadsheet software as a technology example and 74.26% daily time pressure (07/2016). Verify both with the actual workforce.

**Risk to verify.** Delivery evidence is split across conversations.

**Decision to test.** Recipient and agent · Route delivery disputes through receipt history. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Carrier) to test “Traceable case” and include the work of the forms designer in a no world fee scenario.

**Reason to stop.** Scene adds no custody proof. Validate with Carrier against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS55 · Accommodation

**Activities** · Short term accommodation activities · Camping grounds, recreational vehicle parks and trailer parks · Other accommodation

**Economic setting** · room nights. Traveler checks a particular room type against mobility needs. An indicative model can misrepresent the assigned room. Require dated facts and direct booking.

### DAX049 · Short term accommodation activities (IS5510)

**Evidence IEV049.** US 721191 · Bed-and-Breakfast Inns (XW1518) recorded 2,464 employer establishments and USD 352,477 thousand annual payroll in 2022. The occupational analogue is Lodging Managers (11-9081.00). O*NET task 1116 reads “Inspect guest rooms, public areas, and grounds for cleanliness and appearance.” The occupational context includes spreadsheet software as a technology example and 58.09% daily time pressure (07/2017). Verify both with the actual workforce.

**Risk to verify.** A booked room differs from advertised access.

**Decision to test.** Guest and receptionist · Compare verified room type with mobility needs. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Hotel) to test “Reduce room reassignment” and include the work of the property photographer in a venue subscription scenario.

**Reason to stop.** Unexpected substitution. Validate with Hotel against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS56 · Food and beverage service activities

**Activities** · Restaurants and mobile food service activities · Event catering and other food service activities · Beverage serving activities

**Economic setting** · catering per guest. Organizer confirms service space with a venue. Actual taste and availability need direct confirmation. Simple menus are cheaper.

### DAX050 · Event catering (IS5621)

**Evidence IEV050.** US 722320 · Caterers (XW1524) recorded 13,046 employer establishments and USD 4,266,783 thousand annual payroll in 2022. The occupational analogue is Food Service Managers (11-9051.00). O*NET task 1088 reads “Review work procedures and operational problems to determine ways to improve service, performance, or safety.” The occupational context includes office suite software as a technology example and 41.06% daily time pressure (08/2025). Verify both with the actual workforce.

**Risk to verify.** Queues block seating.

**Decision to test.** Organizer and caterer · Check queues against proposed seating. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Venue) to test “Fewer late stand moves” and include the work of the event designer in a planning service scenario.

**Reason to stop.** Guest counts change. Validate with Venue against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS58 · Publishing activities

**Activities** · Publishing of books, periodicals and other publishing activities · Software publishing

**Economic setting** · publishing royalties. Publisher commissions an interactive explanation for readers. Rights and editorial maintenance may cost more than the title earns.

### DAX051 · Book publishing (IS5811)

**Evidence IEV051.** US 511130 · Book Publishers (XW1180) recorded 2,440 employer establishments and USD 6,309,100 thousand annual payroll in 2022. The occupational analogue is Editors (27-3041.00). O*NET task 1777 reads “Read copy or proof to detect and correct errors in spelling, punctuation, and syntax.” The occupational context includes graphics or photo imaging software as a technology example and 66.77% daily time pressure (07/2017). Verify both with the actual workforce.

**Risk to verify.** A static drawing obscures internal relationships.

**Decision to test.** Learner and editor · Rotate an annotated mechanical drawing inside a lesson. Start with existing editor or hosted viewer. Interactive object. Preserve only what the decision needs (edition history). Editorial review. Ask the proposed buyer (Publisher) to test “Improved independent explanation” and include the work of the technical illustrator in a edition license scenario.

**Reason to stop.** Static diagrams may teach better. Validate with Publisher against Existing editor or hosted viewer. Include review and compatibility and obtain a costed buyer decision. The [AP09 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS59 · Motion picture, video and television programme production, sound recording and music publishing activities

**Activities** · Motion picture, video and television programme activities · Sound recording and music publishing activities

**Economic setting** · production commission. Production crew rehearses camera and venue decisions with a client. Color and sound depend on equipment. Seat inventories belong to venues.

### DAX052 · Motion picture, video and television programme production activities (IS5911)

**Evidence IEV052.** US 512110 · Motion Picture and Video Production (XW1186) recorded 17,683 employer establishments and USD 13,657,220 thousand annual payroll in 2022. The occupational analogue is Producers and Directors (27-2012.00). O*NET task 22515 reads “Plan details such as framing, composition, camera movement, sound, and actor movement for each shot or scene.” The occupational context includes video creation and editing software as a technology example and 72.82% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** Actors collide in a planned shot.

**Decision to test.** Director and crew · Rehearse blocking before studio hire. Start with existing editor or hosted viewer. Interactive object. Preserve only what the decision needs (edition history). Editorial review. Ask the proposed buyer (Production company) to test “Reduced setup time” and include the work of the scene artist in a production fee scenario.

**Reason to stop.** Camera model mismatch. Validate with Production company against Existing editor or hosted viewer. Include review and compatibility and obtain a costed buyer decision. The [AP09 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS60 · Programming and broadcasting activities

**Activities** · Radio broadcasting · Television programming and broadcasting activities

**Economic setting** · airtime sponsorship. Producer tests participation in a live programme. Bandwidth and moderation complicate a broadcast that already reaches passive viewers.

### DAX053 · Television programming and broadcasting activities (IS6020)

**Evidence IEV053.** US 515120 · Television Broadcasting (XW1201) recorded 2,206 employer establishments and USD 14,476,913 thousand annual payroll in 2022. The occupational analogue is Broadcast Technicians (27-4012.00). O*NET task 4024 reads “Set up and operate portable field transmission equipment outside the studio.” The occupational context includes spreadsheet software as a technology example and 29.98% daily time pressure (08/2019). Verify both with the actual workforce.

**Risk to verify.** Remote viewers cannot participate.

**Decision to test.** Host and audience · Invite audience responses into moderated studio. Start with stream or in-person seat. Stream before shared scene. Preserve only what the decision needs (ephemeral). Live audience. Ask the proposed buyer (Broadcaster) to test “Repeat live participation” and include the work of the stage designer in a sponsorship scenario.

**Reason to stop.** Broadcast alone is simpler. Validate with Broadcaster against Stream or in-person seat. Include audio delay and rights and obtain a costed buyer decision. The [AP12 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS61 · Telecommunications

**Activities** · Wired telecommunications activities · Wireless telecommunications activities · Satellite telecommunications activities · Other telecommunications activities

**Economic setting** · service subscription. Network operator prepares staff to recognize device locations. Keep private infrastructure confidential. Diagrams often suffice.

### DAX054 · Wired telecommunications activities (IS6110)

**Evidence IEV054.** US 517311 · Wired Telecommunications Carriers (XW1205) recorded 28,758 employer establishments and USD 55,667,317 thousand annual payroll in 2022. The occupational analogue is Telecommunications Equipment Installers and Repairers, Except Line Installers (49-2022.00). O*NET task 11657 reads “Adjust or modify equipment to enhance equipment performance or to respond to customer requests.” The occupational context includes spreadsheet software as a technology example and 37.57% daily time pressure (07/2017). Verify both with the actual workforce.

**Risk to verify.** A caller misidentifies a device.

**Decision to test.** Subscriber and agent · Match visible customer equipment to catalog picture. Start with photo chat or service visit. Photos before depth. Preserve only what the decision needs (support ticket). Pair optional. Ask the proposed buyer (Carrier) to test “Correct service appointment” and include the work of the device illustrator in a support contract scenario.

**Reason to stop.** Simple photo sufficient. Validate with Carrier against Photo chat or service visit. Include catalogue upkeep and obtain a costed buyer decision. The [AP04 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS62 · Computer programming, consultancy and related activities

**Activities** · Computer programming, consultancy and related activities

**Economic setting** · software project. Development team reviews interactive behavior with a customer. Issue trackers and screen sharing outperform meetings for small changes.

### DAX055 · Computer programming activities (IS6201)

**Evidence IEV055.** US 541511 · Custom Computer Programming Services (XW1320) recorded 68,038 employer establishments and USD 132,731,403 thousand annual payroll in 2022. The occupational analogue is Software Developers (15-1252.00). O*NET task 21662 reads “Analyze user needs and software requirements to determine feasibility of design within time and cost constraints.” The occupational context includes data base user interface and query software as a technology example and 12.52% daily time pressure (08/2025). Verify both with the actual workforce.

**Risk to verify.** A client signs off on the wrong interaction.

**Decision to test.** Client and developer · Review interactive behavior before accepting release. Start with existing editor or hosted viewer. Interactive object. Preserve only what the decision needs (edition history). Editorial review. Ask the proposed buyer (Development studio) to test “Fewer misunderstood changes” and include the work of the interaction designer in a milestone fee scenario.

**Reason to stop.** Existing review link sufficient. Validate with Development studio against Existing editor or hosted viewer. Include review and compatibility and obtain a costed buyer decision. The [AP09 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS63 · Information service activities

**Activities** · Data processing, hosting and related activities; web portals · Other information service activities

**Economic setting** · hosting fees. Publisher or host syndicates a spatial exhibit. Indexing and general news rarely need a room. Verify rights and source integrity.

### DAX056 · Data processing, hosting and related activities (IS6311)

**Evidence IEV056.** US 518210 · Data Processing, Hosting, and Related Services (XW1212) recorded 17,539 employer establishments and USD 83,193,910 thousand annual payroll in 2022. The occupational analogue is Computer Systems Analysts (15-1211.00). O*NET task 20950 reads “Troubleshoot program and system malfunctions to restore normal functioning.” The occupational context includes content workflow software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** An exhibit exceeds the visitor device budget.

**Decision to test.** Curator and hosting engineer · Compare asset load tiers before exhibition. Start with existing editor or hosted viewer. Interactive object. Preserve only what the decision needs (edition history). Editorial review. Ask the proposed buyer (Publisher) to test “Lower failed starts” and include the work of the asset optimizer in a metered delivery scenario.

**Reason to stop.** Viewer alone can support this. Validate with Publisher against Existing editor or hosted viewer. Include review and compatibility and obtain a costed buyer decision. The [AP09 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS64 · Financial service activities, except insurance and pension funding

**Activities** · Monetary intermediation · Activities of holding companies · Trusts, funds and similar financial entities · Other financial service activities, except insurance and pension funding activities

**Economic setting** · banking fees. Account holder needs an accurate private record and accessible explanations. Immersive financial decisions raise privacy and distraction concerns. Preserve regulated channels.

### DAX057 · Other monetary intermediation (IS6419)

**Evidence IEV057.** US 522110 · Commercial Banking (XW1227) recorded 83,288 employer establishments and USD 154,229,863 thousand annual payroll in 2022. The occupational analogue is Tellers (43-3071.00). O*NET task 2553 reads “Enter customers' transactions into computers to record transactions and issue computer-generated receipts.” The occupational context includes office suite software as a technology example and 33.13% daily time pressure (08/2018). Verify both with the actual workforce.

**Risk to verify.** A transaction dispute lacks a usable receipt.

**Decision to test.** Account holder and support · Keep receipts and disputes private and searchable. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Bank) to test “Reduced transaction ambiguity” and include the work of the forms designer in a no world fee scenario.

**Reason to stop.** Exposure of confidential data. Validate with Bank against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS65 · Insurance, reinsurance and pension funding, except compulsory social security

**Activities** · Insurance · Reinsurance · Pension funding

**Economic setting** · insurance premiums. Policyholder documents a damage claim for an assessor. Staged imagery can mislead. Preserve independent verification and accessible forms.

### DAX058 · Non-life insurance (IS6512)

**Evidence IEV058.** US 524126 · Direct Property and Causality Insurance Carriers (XW1259) recorded 12,721 employer establishments and USD 61,201,017 thousand annual payroll in 2022. The occupational analogue is Claims Adjusters, Examiners, and Investigators (13-1031.00). O*NET task 21419 reads “Review police reports, medical treatment records, medical bills, or physical property damage to determine the extent of liability.” The occupational context includes spreadsheet software as a technology example and 61.67% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** Damage location is ambiguous.

**Decision to test.** Claimant and adjuster · Mark disputed damage location on a neutral outline. Start with photo chat or service visit. Photos before depth. Preserve only what the decision needs (support ticket). Pair optional. Ask the proposed buyer (Insurer) to test “Fewer ambiguous reports” and include the work of the diagram author in a case service scenario.

**Reason to stop.** Never infer cause from view. Validate with Insurer against Photo chat or service visit. Include catalogue upkeep and obtain a costed buyer decision. The [AP04 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS66 · Activities auxiliary to financial service and insurance activities

**Activities** · Activities auxiliary to financial service activities, except insurance and pension funding · Activities auxiliary to insurance and pension funding · Fund management activities

**Economic setting** · adjustment fee. Intermediary organizes evidence for regulated counterparties. Sensitive decisions need auditable records. A scene can help locate disputed damage only.

### DAX059 · Risk and damage evaluation (IS6621)

**Evidence IEV059.** US 524291 · Claims Adjusting (XW1264) recorded 4,554 employer establishments and USD 3,438,272 thousand annual payroll in 2022. The occupational analogue is Claims Adjusters, Examiners, and Investigators (13-1031.00). O*NET task 21419 reads “Review police reports, medical treatment records, medical bills, or physical property damage to determine the extent of liability.” The occupational context includes spreadsheet software as a technology example and 61.67% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** Evidence accounts conflict.

**Decision to test.** Claimant and reviewer · Discuss conflicting evidence in a private annotated call. Start with secure call and documents. No immersion required. Preserve only what the decision needs (minimal case record). Private conversation. Ask the proposed buyer (Assessment agency) to test “Agreed review scope” and include the work of the document editor in a consultation fee scenario.

**Reason to stop.** Secure call sufficient. Validate with Assessment agency against Secure call and documents. Include confidentiality and setup and obtain a costed buyer decision. The [AP11 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS68 · Real estate activities

**Activities** · Real estate activities with own or leased property · Real estate activities on a fee or contract basis

**Economic setting** · agency commission. Agent and tenant eliminate unsuitable sites before travel. Actual dimensions and legal rights require independent checks.

### DAX060 · Real estate activities on a fee or contract basis (IS6820)

**Evidence IEV060.** US 531210 · Offices of Real Estate Agents and Brokers (XW1277) recorded 165,585 employer establishments and USD 34,262,728 thousand annual payroll in 2022. The occupational analogue is Real Estate Sales Agents (41-9022.00). O*NET task 2447 reads “Compare a property with similar properties that have recently sold to determine its competitive market price.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A listing omits the approach route.

**Decision to test.** Tenant and agent · Compare unit approach and room dimensions. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Agency) to test “Avoid unsuitable visits” and include the work of the tour author in a listing fee scenario.

**Reason to stop.** Inspection still needed. Validate with Agency against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS69 · Legal and accounting activities

**Activities** · Legal activities · Accounting, bookkeeping and auditing activities; tax consultancy

**Economic setting** · professional fee. Adviser reviews confidential records with a client. Secure document exchange is faster and easier to audit than an avatar meeting.

### DAX061 · Accounting, bookkeeping and auditing activities; tax consultancy (IS6920)

**Evidence IEV061.** US 541211 · Offices of Certified Public Accountants (XW1304) recorded 55,642 employer establishments and USD 56,088,368 thousand annual payroll in 2022. The occupational analogue is Accountants and Auditors (13-2011.00). O*NET task 21521 reads “Develop, implement, modify, and document recordkeeping and accounting systems, making use of current computer technology.” The occupational context includes accounting software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A filing lacks an attachment.

**Decision to test.** Taxpayer and adviser · Use secure document checklist for filings. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Accounting firm) to test “Complete submissions” and include the work of the forms designer in a no world fee scenario.

**Reason to stop.** Forms already capture evidence. Validate with Accounting firm against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS70 · Activities of head offices; management consultancy activities

**Activities** · Activities of head offices · Management consultancy activities

**Economic setting** · consulting retainer. Manager coordinates a distributed review of organizational change. A room may distract from agreements that need a written owner.

### DAX062 · Management consultancy activities (IS7020)

**Evidence IEV062.** US 541611 · Administrative Management and General Management Consulting Services (XW1324) recorded 97,678 employer establishments and USD 97,024,854 thousand annual payroll in 2022. The occupational analogue is Management Analysts (13-1111.00). O*NET task 7282 reads “Document findings of study and prepare recommendations for implementation of new systems, procedures, or organizational changes.” The occupational context includes content workflow software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Stakeholders cannot compare reporting structures.

**Decision to test.** Client team and facilitator · Review organizational alternatives on shared board. Start with secure call and documents. No immersion required. Preserve only what the decision needs (minimal case record). Private conversation. Ask the proposed buyer (Consultancy) to test “Fewer disputed assignments” and include the work of the facilitator in a workshop fee scenario.

**Reason to stop.** Written decisions dominate. Validate with Consultancy against Secure call and documents. Include confidentiality and setup and obtain a costed buyer decision. The [AP11 family](../23-datasets/immersive-application-register.csv) provides context only.

### DAX093 · Management consultancy activities (IS7020)

**Evidence IEV093.** US 541611 · Administrative Management and General Management Consulting Services (XW1324) recorded 97,678 employer establishments and USD 97,024,854 thousand annual payroll in 2022. The occupational analogue is Management Analysts (13-1111.00). O*NET task 7276 reads “Gather and organize information on problems or procedures.” The occupational context includes content workflow software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A vague brief produces scope drift.

**Decision to test.** Manager and colleague · Practise clarifying an ambiguous client request. Start with video or supervised practice. Voice or video first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Consultancy) to test “Clearer written scope” and include the work of the facilitator in a facilitated session scenario.

**Reason to stop.** Video practice may suffice. Validate with Consultancy against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS71 · Architectural and engineering activities; technical testing and analysis

**Activities** · Architectural and engineering activities and related technical consultancy · Technical testing and analysis

**Economic setting** · architectural fee. Architect and client resolve access conflicts before approval. A signed survey remains necessary. Compare an existing model viewer with joint markup.

### DAX063 · Architectural and engineering activities and related technical consultancy (IS7110)

**Evidence IEV063.** US 541310 · Architectural Services (XW1308) recorded 22,619 employer establishments and USD 17,507,832 thousand annual payroll in 2022. The occupational analogue is Architects, Except Landscape and Naval (17-1011.00). O*NET task 20483 reads “Develop final construction plans that include aesthetic representations of the structure or details for its construction.” The occupational context includes graphics or photo imaging software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Seated users cannot see proposed signage.

**Decision to test.** Client and architect · Inspect alternate circulation plans from seated viewpoints. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Design practice) to test “Fewer post-approval changes” and include the work of the bim author in a studio license scenario.

**Reason to stop.** Model viewer offers similar value. Validate with Design practice against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS72 · Scientific research and development

**Activities** · Research and experimental development on natural sciences and engineering · Research and experimental development on social sciences and humanities

**Economic setting** · research grant. Researchers explain models to collaborators across institutions. Visual persuasion can exceed supporting evidence. Preserve assumptions and consent.

### DAX064 · Research and experimental development on natural sciences and engineering (IS7210)

**Evidence IEV064.** US 541713 · Research and Development in Nanotechnology (XW1333) recorded 2,269 employer establishments and USD 26,245,313 thousand annual payroll in 2022. The occupational analogue is Environmental Scientists and Specialists, Including Health (19-2041.00). O*NET task 1520 reads “Analyze data to determine validity, quality, and scientific significance and to interpret correlations between human activities and environmental effects.” The occupational context includes geographic information system as a technology example and 2.65% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** An uncertain contour appears exact.

**Decision to test.** Researchers and reviewers · Explore terrain uncertainty with alternative views. Start with photography and museum visit. Optional 3D object. Preserve only what the decision needs (curated edition). Solo or facilitated. Ask the proposed buyer (Institute) to test “Interpret uncertainty correctly” and include the work of the data illustrator in a project grant scenario.

**Reason to stop.** False precision. Validate with Institute against Photography and museum visit. Include digitization and cultural permissions and obtain a costed buyer decision. The [AP17 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS73 · Advertising and market research

**Activities** · Advertising · Market research and public opinion polling

**Economic setting** · campaign fee. Agency tests proposed store layouts with participants. A virtual study may recruit a biased sample and overstate real behavior.

### DAX065 · Advertising (IS7310)

**Evidence IEV065.** US 541810 · Advertising Agencies (XW1337) recorded 14,962 employer establishments and USD 20,528,652 thousand annual payroll in 2022. The occupational analogue is Advertising and Promotions Managers (11-2011.00). O*NET task 21220 reads “Conduct research on consumer opinions and buying habits, and identify target audiences for products, services, or technologies.” The occupational context includes spreadsheet software as a technology example and 57.13% daily time pressure (08/2018). Verify both with the actual workforce.

**Risk to verify.** Display placement biases feedback.

**Decision to test.** Consumer panel and researcher · Compare display placements with independent feedback. Start with shared links and cart. Shared board first. Preserve only what the decision needs (decision list). Group input. Ask the proposed buyer (Brand) to test “Validate placement decisions” and include the work of the merchandise designer in a study fee scenario.

**Reason to stop.** Panel behavior may not transfer. Validate with Brand against Shared links and cart. Include social pressure and privacy and obtain a costed buyer decision. The [AP14 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS74 · Other professional, scientific and technical activities

**Activities** · Specialized design activities · Photographic activities · Other professional, scientific and technical activities n.e.c.

**Economic setting** · design fee. Designer presents alternatives before undertaking custom production. Signed briefs and samples still govern. Test revision time rather than likes.

### DAX066 · Specialized design activities (IS7410)

**Evidence IEV066.** US 541410 · Interior Design Services (XW1316) recorded 16,333 employer establishments and USD 3,478,984 thousand annual payroll in 2022. The occupational analogue is Interior Designers (27-1025.00). O*NET task 1735 reads “Confer with client to determine factors affecting planning of interior environments, such as budget, architectural preferences, purpose, and function.” The occupational context includes graphics or photo imaging software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Adjacent finishes clash.

**Decision to test.** Client and designer · Sign off on finish combinations in context. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Design practice) to test “Fewer disputed choices” and include the work of the material illustrator in a design revision fee scenario.

**Reason to stop.** Samples remain essential. Validate with Design practice against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS75 · Veterinary activities

**Activities** · Veterinary activities

**Economic setting** · practice fees. Clinic explains an approved care concept to owners. Do not substitute simulated observation for examination.

### DAX067 · Veterinary activities (IS7500)

**Evidence IEV067.** US 541940 · Veterinary Services (XW1349) recorded 34,000 employer establishments and USD 22,726,283 thousand annual payroll in 2022. The occupational analogue is Veterinarians (29-1131.00). O*NET task 4107 reads “Treat sick or injured animals by prescribing medication, setting bones, dressing wounds, or performing surgery.” The occupational context includes document management software as a technology example and 60.70% daily time pressure (08/2020). Verify both with the actual workforce.

**Risk to verify.** Remote advice delays an examination.

**Decision to test.** Owner and practitioner · Route appointment requests to physical examinations. Start with site visit and physical sample. Physical encounter. Preserve only what the decision needs (none). Direct encounter. Ask the proposed buyer (Clinic) to test “Appropriate referral” and include the work of the forms designer in a no world fee scenario.

**Reason to stop.** Model cannot supply exam. Validate with Clinic against Site visit and physical sample. Include false confidence and obtain a costed buyer decision. The [AP06 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS77 · Rental and leasing activities

**Activities** · Renting and leasing of motor vehicles · Renting and leasing of personal and household goods · Renting and leasing of other machinery, equipment and tangible goods · Leasing of intellectual property and similar products, except copyrighted works

**Economic setting** · equipment hire. Renter compares equipment or venue needs against a catalogue. Current availability and damage terms matter more than presentation for standard items.

### DAX068 · Renting and leasing of other machinery, equipment and tangible goods (IS7730)

**Evidence IEV068.** US 532411 · Commercial Air, Rail, and Water Transportation Equipment Rental and Leasing (XW1295) recorded 642 employer establishments and USD 757,966 thousand annual payroll in 2022. The occupational analogue is Counter and Rental Clerks (41-2021.00). O*NET task 689 reads “Receive orders for services, such as rentals, repairs, dry cleaning, and storage.” The occupational context includes office suite software as a technology example and 42.68% daily time pressure (08/2019). Verify both with the actual workforce.

**Risk to verify.** A hired unit cannot enter the site.

**Decision to test.** Renter and counter staff · Compare equipment footprint against entrance. Start with cad viewer or sample. Rotatable assembly. Preserve only what the decision needs (model version). Asynchronous engineer review. Ask the proposed buyer (Equipment hirer) to test “Fewer unusable rentals” and include the work of the technical artist in a rental add-on scenario.

**Reason to stop.** Live unit availability matters. Validate with Equipment hirer against CAD viewer or sample. Include version control and secrecy and obtain a costed buyer decision. The [AP02 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS78 · Employment activities

**Activities** · Activities of employment placement agencies · Temporary employment agency activities · Other human resources provision

**Economic setting** · placement fees. Employer shows workplace tasks before candidates apply. Avoid automated selection and expensive hardware gates. Verify actual working conditions.

### DAX069 · Activities of employment placement agencies (IS7810)

**Evidence IEV069.** US 561311 · Employment Placement Agencies (XW1360) recorded 7,030 employer establishments and USD 13,419,408 thousand annual payroll in 2022. The occupational analogue is Human Resources Specialists (13-1071.00). O*NET task 18861 reads “Interpret and explain human resources policies, procedures, laws, standards, or regulations.” The occupational context includes spreadsheet software as a technology example and 14.58% daily time pressure (08/2019). Verify both with the actual workforce.

**Risk to verify.** Applicants cannot judge mobility demands.

**Decision to test.** Candidate and recruiter · Preview workplace movement before applying. Start with job video or paid visit. Optional site preview. Preserve only what the decision needs (current site version). Solo with questions. Ask the proposed buyer (Agency) to test “Fewer expectation mismatches” and include the work of the role producer in a employer contract scenario.

**Reason to stop.** Bias against older devices. Validate with Agency against Job video or paid visit. Include bias and accessibility and obtain a costed buyer decision. The [AP15 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS79 · Travel agency, tour operator, reservation service and related activities

**Activities** · Travel agency and tour operator activities · Other reservation service and related activities

**Economic setting** · tour packages. Agent coordinates a group itinerary with travelers of different mobility. Booking errors and current restrictions require direct provider checks.

### DAX070 · Tour operator activities (IS7912)

**Evidence IEV070.** US 561520 · Tour Operators (XW1377) recorded 2,533 employer establishments and USD 1,459,476 thousand annual payroll in 2022. The occupational analogue is Travel Guides (39-7012.00). O*NET task 13155 reads “Plan tour itineraries, applying knowledge of travel routes and destination sites.” The occupational context includes web page creation and editing software as a technology example and 38.16% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** A scheduled stop is inaccessible.

**Decision to test.** Travel group and guide · Compare route obstacles across scheduled stops. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Tour provider) to test “Fewer access surprises” and include the work of the local guide in a tour planning fee scenario.

**Reason to stop.** Weather and closures. Validate with Tour provider against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS80 · Security and investigation activities

**Activities** · Private security activities · Security systems service activities · Investigation activities

**Economic setting** · guard contracts. Facility manager reviews public visitor orientation with contractors. Avoid operational exposure. Limit study to public information or administrative work.

### DAX071 · Private security activities (IS8010)

**Evidence IEV071.** US 561612 · Security Guards and Patrol Services (XW1382) recorded 10,659 employer establishments and USD 23,438,885 thousand annual payroll in 2022. The occupational analogue is Security Guards (33-9032.00). O*NET task 20894 reads “Lock doors and gates of entrances and exits to secure buildings.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A candidate misunderstands reception duties.

**Decision to test.** Applicant and supervisor · Preview public reception duties only. Start with job video or paid visit. Optional site preview. Preserve only what the decision needs (current site version). Solo with questions. Ask the proposed buyer (Visitor services) to test “More informed application” and include the work of the trainer in a onboarding fee scenario.

**Reason to stop.** Exclude operational detail. Validate with Visitor services against Job video or paid visit. Include bias and accessibility and obtain a costed buyer decision. The [AP15 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS81 · Services to buildings and landscape activities

**Activities** · Combined facilities support activities · Cleaning activities · Landscape care and maintenance service activities

**Economic setting** · landscape maintenance. Site manager and contractor scope work before a visit. A tour may reduce quoting trips but cannot certify conditions.

### DAX072 · Landscape care and maintenance service activities (IS8130)

**Evidence IEV072.** US 561730 · Landscaping Services (XW1389) recorded 117,109 employer establishments and USD 38,522,453 thousand annual payroll in 2022. The occupational analogue is Landscape Architects (17-1012.00). O*NET task 19597 reads “Collaborate with architects or related professionals on whole building design to maximize the aesthetic features of structures or surrounding land and to improve energy efficiency.” The occupational context includes graphics or photo imaging software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** Seasonal growth blocks a path.

**Decision to test.** Client and landscaper · Compare planting design across seasons. Start with marked plans or bim viewer. Scaled plan with optional walk. Preserve only what the decision needs (signed revision). Reviewer comments. Ask the proposed buyer (Grounds contractor) to test “Better understood proposal” and include the work of the landscape artist in a design contract scenario.

**Reason to stop.** Uncertain growth. Validate with Grounds contractor against Marked plans or BIM viewer. Include survey drift and model labor and obtain a costed buyer decision. The [AP01 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS82 · Office administrative, office support and other business support activities

**Activities** · Office administrative and support activities · Activities of call centres · Organization of conventions and trade shows · Business support service activities n.e.c.

**Economic setting** · administrative outsourcing or exhibition fee. Service team handles administrative tasks or prepares a live exhibition. Only exceptions with spatial ambiguity may warrant a scene. Protect private records.

### DAX073 · Organization of conventions and trade shows (IS8230)

**Evidence IEV073.** US 561920 · Convention and Trade Show Organizers (XW1394) recorded 6,147 employer establishments and USD 4,033,345 thousand annual payroll in 2022. The occupational analogue is Meeting, Convention, and Event Planners (13-1121.00). O*NET task 1209 reads “Consult with customers to determine objectives and requirements for events, such as meetings, conferences, and conventions.” The occupational context includes spreadsheet software as a technology example and 74.28% daily time pressure (07/2016). Verify both with the actual workforce.

**Risk to verify.** Stands constrict visitor flow.

**Decision to test.** Organizer and exhibitor · Test crowd circulation around stands. Start with stream or in-person seat. Optional venue model. Preserve only what the decision needs (event plan). Organizer review. Ask the proposed buyer (Event agency) to test “Fewer late booth changes” and include the work of the exhibition designer in a show fee scenario.

**Reason to stop.** Planning tools already exist. Validate with Event agency against Stream or in-person seat. Include audio delay and rights and obtain a costed buyer decision. The [AP12 family](../23-datasets/immersive-application-register.csv) provides context only.

### DAX094 · Activities of call centres (IS8220)

**Evidence IEV094.** US 561421 · Telephone Answering Services (XW1365) recorded 1,086 employer establishments and USD 1,795,259 thousand annual payroll in 2022. The occupational analogue is Customer Service Representatives (43-4051.00). O*NET task 18565 reads “Confer with customers by telephone or in person to provide information about products or services, take or enter orders, cancel accounts, or obtain details of complaints.” The occupational context includes spreadsheet software as a technology example and 72.93% daily time pressure (08/2022). Verify both with the actual workforce.

**Risk to verify.** An interrupted call loses escalation details.

**Decision to test.** Agent and mock caller · Role-play an interrupted delivery escalation. Start with video or supervised practice. Voice or video first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Support firm) to test “Correct referral and case record” and include the work of the trainer in a quality coaching budget scenario.

**Reason to stop.** No physical cues required. Validate with Support firm against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS84 · Public administration and defence; compulsory social security

**Activities** · Administration of the State and the economic and social policy of the community · Provision of services to the community as a whole · Compulsory social security activities

**Economic setting** · public budget. Public body invites comment on public proposals with accessible alternatives. Do not require an avatar for benefits. Validate representation across languages.

### DAX074 · General public administration activities (IS8411)

**Evidence IEV074.** No suitable code match to an employer series in this extract. Spending remains open. The occupational analogue is Urban and Regional Planners (19-3051.00). O*NET task 19776 reads “Develop plans for public or alternative transportation systems for urban or regional locations to reduce carbon output associated with transportation.” The occupational context includes computer aided design cad software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A plan obscures the view from street level.

**Decision to test.** Residents and planner · Invite public comments at alternative viewpoints. Start with maps and accessible hearing. Map before walkthrough. Preserve only what the decision needs (public revision log). Asynchronous consultation. Ask the proposed buyer (Municipality) to test “Fewer misunderstood proposals” and include the work of the gis technician in a public contract scenario.

**Reason to stop.** Cannot replace offline consultation. Validate with Municipality against Maps and accessible hearing. Include sampling bias and upkeep and obtain a costed buyer decision. The [AP10 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS85 · Education

**Activities** · Pre-primary and primary education · Secondary education · Higher education · Other education · Educational support activities

**Economic setting** · tuition or public funding. Teacher checks independent understanding after a demonstration. Protect minors and measure transfer after novelty. Some exercises need supervised equipment.

### DAX075 · Technical and vocational secondary education (IS8522)

**Evidence IEV075.** US 611410 · Business and Secretarial Schools (XW1416) recorded 110 employer establishments and USD 54,370 thousand annual payroll in 2022. The occupational analogue is Career/Technical Education Teachers, Postsecondary (25-1194.00). O*NET task 6446 reads “Observe and evaluate students' work to determine progress, provide feedback, and make suggestions for improvement.” The occupational context includes office suite software as a technology example and 11.40% daily time pressure (08/2019). Verify both with the actual workforce.

**Risk to verify.** A learner misses an assembly conflict.

**Decision to test.** Apprentice and teacher · Identify spatial assembly conflicts then explain independently. Start with video or supervised practice. Screen rehearsal first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Vocational center) to test “Transfer on supervised task” and include the work of the instructor in a course license scenario.

**Reason to stop.** Presence may distract. Validate with Vocational center against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

### DAX089 · Higher education (IS8530)

**Evidence IEV089.** US 611210 · Junior Colleges (XW1414) recorded 695 employer establishments and USD 2,083,767 thousand annual payroll in 2022. The occupational analogue is Engineering Teachers, Postsecondary (25-1032.00). O*NET task 5755 reads “Supervise undergraduate or graduate teaching, internship, and research work.” The occupational context includes computer based training software as a technology example and 12.63% daily time pressure (08/2019). Verify both with the actual workforce.

**Risk to verify.** A student cannot explain moving parts.

**Decision to test.** Undergraduate and lecturer · Explain a moving assembly from alternative views. Start with video or supervised practice. Screen rehearsal first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Engineering faculty) to test “Transfer to unfamiliar diagram” and include the work of the course modeler in a curriculum license scenario.

**Reason to stop.** Animation can overload attention. Validate with Engineering faculty against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

### DAX095 · Cultural education (IS8542)

**Evidence IEV095.** US 611610 · Fine Arts Schools (XW1424) recorded 15,991 employer establishments and USD 2,323,136 thousand annual payroll in 2022. The occupational analogue is Art, Drama, and Music Teachers, Postsecondary (25-1121.00). O*NET task 6273 reads “Plan, evaluate, and revise curricula, course content, course materials, and methods of instruction.” The occupational context includes computer based training software as a technology example and 13.42% daily time pressure (08/2019). Verify both with the actual workforce.

**Risk to verify.** A student misjudges foreshortening.

**Decision to test.** Art student and tutor · Compare object silhouettes through rotating viewpoints. Start with video or supervised practice. Screen rehearsal first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Studio school) to test “Independent proportion judgment” and include the work of the teaching artist in a tuition module scenario.

**Reason to stop.** Physical media require touch. Validate with Studio school against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS86 · Human health activities

**Activities** · Hospital activities · Medical and dental practice activities · Other human health activities

**Economic setting** · care reimbursement. Institution commissions supervised staff communication practice. No diagnosis or treatment in simulation. Compare clinical education outcomes separately.

### DAX076 · Hospital activities (IS8610)

**Evidence IEV076.** US 622110 · General Medical and Surgical Hospitals (XW1458) recorded 6,048 employer establishments and USD 433,471,015 thousand annual payroll in 2022. The occupational analogue is Registered Nurses (29-1141.00). O*NET task 1843 reads “Consult and coordinate with healthcare team members to assess, plan, implement, or evaluate patient care plans.” The occupational context includes business intelligence and data analysis software as a technology example and 42.46% daily time pressure (08/2021). Verify both with the actual workforce.

**Risk to verify.** Shift details are lost in conversation.

**Decision to test.** Staff and educator · Practise shift communication with fictional cases. Start with video or supervised practice. Voice or video first. Preserve only what the decision needs (consent-based assessment only). Assessor feedback. Ask the proposed buyer (Teaching hospital) to test “Better handoff comprehension” and include the work of the faculty reviewer in a institution license scenario.

**Reason to stop.** No clinical performance inferred. Validate with Teaching hospital against Video or supervised practice. Include instruction design and distraction and obtain a costed buyer decision. The [AP05 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS87 · Residential care activities

**Activities** · Residential nursing care facilities · Residential care activities for mental retardation, mental health and substance abuse · Residential care activities for the elderly and disabled · Other residential care activities

**Economic setting** · residential fees. Family and provider compare accommodation or visit options. Resident privacy and safeguarding outweigh marketing reach. Care stays physical.

### DAX077 · Residential care activities for the elderly and disabled (IS8730)

**Evidence IEV077.** US 623311 · Continuing Care Retirement Communities (XW1464) recorded 5,506 employer establishments and USD 16,422,581 thousand annual payroll in 2022. The occupational analogue is Healthcare Social Workers (21-1022.00). O*NET task 260 reads “Refer patient, client, or family to community resources to assist in recovery from mental or physical illness and to provide access to services such as financial assistance, legal aid, housing, job placement or education.” The occupational context includes project management software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** The common room is inaccessible.

**Decision to test.** Family and coordinator · Check common area access without real resident imagery. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Residence) to test “Fewer unsuitable visits” and include the work of the access reviewer in a facility service scenario.

**Reason to stop.** No assurance of care quality. Validate with Residence against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS88 · Social work activities without accommodation

**Activities** · Social work activities without accommodation for the elderly and disabled · Other social work activities without accommodation

**Economic setting** · grant or service contract. Support organization schedules a private appointment with a client. No exposure of sensitive identities. Accessible phone or in-person support may win.

### DAX078 · Other social work activities without accommodation (IS8890)

**Evidence IEV078.** US 624110 · Child and Youth Services (XW1467) recorded 14,284 employer establishments and USD 9,113,099 thousand annual payroll in 2022. The occupational analogue is Social and Human Service Assistants (21-1093.00). O*NET task 3753 reads “Provide information or refer individuals to public or private agencies or community services for assistance.” The occupational context includes spreadsheet software as a technology example and 51.08% daily time pressure (08/2020). Verify both with the actual workforce.

**Risk to verify.** An applicant cannot attend a referral appointment.

**Decision to test.** Applicant and counselor · Offer voluntary private remote appointments. Start with secure call and documents. No immersion required. Preserve only what the decision needs (minimal case record). Private conversation. Ask the proposed buyer (Nonprofit) to test “Successful referral” and include the work of the access facilitator in a grant support scenario.

**Reason to stop.** Phone may offer better privacy. Validate with Nonprofit against Secure call and documents. Include confidentiality and setup and obtain a costed buyer decision. The [AP11 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS90 · Creative, arts and entertainment activities

**Activities** · Creative, arts and entertainment activities

**Economic setting** · performance fee. Performer and audience share a live performance. Rights, audio delay and moderation matter. Compare with streaming and attendance.

### DAX079 · Creative, arts and entertainment activities (IS9000)

**Evidence IEV079.** US 711110 · Theater Companies and Dinner Theaters (XW1476) recorded 3,503 employer establishments and USD 2,511,626 thousand annual payroll in 2022. The occupational analogue is Actors (27-2011.00). O*NET task 7657 reads “Introduce performances and performers to stimulate excitement and coordinate smooth transition of acts during events.” The occupational context includes web page creation and editing software as a technology example and 69.06% daily time pressure (07/2017). Verify both with the actual workforce.

**Risk to verify.** Audience choices arrive too late.

**Decision to test.** Performers and viewers · Let a moderated audience select scene cues. Start with stream or in-person seat. Stream before shared scene. Preserve only what the decision needs (ephemeral). Live audience. Ask the proposed buyer (Promoter) to test “Repeat ticketed participation” and include the work of the stage artist in a event share scenario.

**Reason to stop.** Rights costs and delay. Validate with Promoter against Stream or in-person seat. Include audio delay and rights and obtain a costed buyer decision. The [AP12 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS91 · Libraries, archives, museums and other cultural activities

**Activities** · Libraries, archives, museums and other cultural activities

**Economic setting** · admissions or subsidy. Curator opens fragile collections to distant visitors. Digital access may miss material detail. Record provenance and accessibility.

### DAX080 · Museums activities and operation of historical sites and buildings (IS9102)

**Evidence IEV080.** US 712110 · Museums (XW1496) recorded 5,442 employer establishments and USD 3,850,927 thousand annual payroll in 2022. The occupational analogue is Curators (25-4012.00). O*NET task 18641 reads “Plan and organize the acquisition, storage, and exhibition of collections and related materials, including the selection of exhibition themes and designs, and develop or install exhibit materials.” The occupational context includes spreadsheet software as a technology example and 5.23% daily time pressure (08/2018). Verify both with the actual workforce.

**Risk to verify.** A fragile object cannot be turned.

**Decision to test.** Student and curator · Explore hidden sides of a fragile artifact. Start with photography and museum visit. Optional 3D object. Preserve only what the decision needs (curated edition). Solo or facilitated. Ask the proposed buyer (Museum) to test “Improved object interpretation” and include the work of the collection illustrator in a commission scenario.

**Reason to stop.** Cultural permissions. Validate with Museum against Photography and museum visit. Include digitization and cultural permissions and obtain a costed buyer decision. The [AP17 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS92 · Gambling and betting activities

**Activities** · Gambling and betting activities

**Economic setting** · regulated gaming proceeds. Operator manages exclusion requests. Do not intensify gambling or use immersive engagement incentives.

### DAX081 · Gambling and betting activities (IS9200)

**Evidence IEV081.** US 713210 · Casinos (except Casino Hotels) (XW1502) recorded 342 employer establishments and USD 3,627,453 thousand annual payroll in 2022. The occupational analogue is Gambling Managers (11-9071.00). O*NET task 7191 reads “Monitor staffing levels to ensure that games and tables are adequately staffed for each shift, arranging for staff rotations and breaks and locating substitute employees as necessary.” The occupational context includes spreadsheet software as a technology example and 34.29% daily time pressure (08/2023). Verify both with the actual workforce.

**Risk to verify.** An exit request takes too many steps.

**Decision to test.** Visitor and staff · Keep exclusion requests immediate and private. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Operator) to test “Completed exit request” and include the work of the forms designer in a no world fee scenario.

**Reason to stop.** Engagement conflicts with purpose. Validate with Operator against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS93 · Sports activities and amusement and recreation activities

**Activities** · Sports activities · Other amusement and recreation activities

**Economic setting** · facility hire. Venue and visitors prepare for group recreation. Training skill and actual attendance are separate outcomes. Preserve physical access.

### DAX082 · Operation of sports facilities (IS9311)

**Evidence IEV082.** US 711310 · Promoters of Performing Arts, Sports, and Similar Events with Facilities (XW1485) recorded 4,178 employer establishments and USD 4,909,228 thousand annual payroll in 2022. The occupational analogue is Recreation Workers (39-9032.00). O*NET task 2390 reads “Supervise and coordinate the work activities of personnel, such as training staff members and assigning work duties.” The occupational context includes office suite software as a technology example and 23.13% daily time pressure (07/2017). Verify both with the actual workforce.

**Risk to verify.** Seat geometry hides a blind spot.

**Decision to test.** Spectator and venue staff · Compare seating sightlines against requirements. Start with floor map or direct inquiry. Optional first person route. Preserve only what the decision needs (dated route only). Solo with contact fallback. Ask the proposed buyer (Venue) to test “Fewer access complaints” and include the work of the venue modeler in a venue contract scenario.

**Reason to stop.** Audience obstruction. Validate with Venue against Floor map or direct inquiry. Include stale dimensions and false assurance and obtain a costed buyer decision. The [AP03 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS94 · Activities of membership organizations

**Activities** · Activities of business, employers and professional membership organizations · Activities of trade unions · Activities of other membership organizations

**Economic setting** · dues. Association convenes members across locations. Text and voice meetings avoid exposure of sensitive affiliations. Preserve voluntary anonymity.

### DAX083 · Activities of professional membership organizations (IS9412)

**Evidence IEV083.** US 813920 · Professional Organizations (XW1603) recorded 6,590 employer establishments and USD 8,515,440 thousand annual payroll in 2022. The occupational analogue is Training and Development Specialists (13-1151.00). O*NET task 94 reads “Present information with a variety of instructional techniques or formats, such as role playing, simulations, team exercises, group discussions, videos, or lectures.” The occupational context includes spreadsheet software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A mentoring session loses context.

**Decision to test.** Mentors and members · Return to a saved demonstration with peers. Start with chat or local club. Optional meeting space. Preserve only what the decision needs (opt-in membership). Peer exchange. Ask the proposed buyer (Professional association) to test “Repeat voluntary mentoring” and include the work of the facilitator in a member dues scenario.

**Reason to stop.** Existing networks dominate. Validate with Professional association against Chat or local club. Include moderation and network migration and obtain a costed buyer decision. The [AP08 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS95 · Repair of computers and personal and household goods

**Activities** · Repair of computers and communication equipment · Repair of personal and household goods

**Economic setting** · repair fees. Repair shop triages faults before requesting a visit. A model may identify an item but handling confirms the defect. Compare ordinary photos.

### DAX084 · Repair of household appliances and home and garden equipment (IS9522)

**Evidence IEV084.** US 811412 · Appliance Repair and Maintenance  (XW1565) recorded 5,411 employer establishments and USD 918,325 thousand annual payroll in 2022. The occupational analogue is Home Appliance Repairers (49-9031.00). O*NET task 13793 reads “Talk to customers or refer to work orders to establish the nature of appliance malfunctions.” The occupational context includes spreadsheet software as a technology example and 37.14% daily time pressure (08/2018). Verify both with the actual workforce.

**Risk to verify.** Equipment dimensions prevent transport.

**Decision to test.** Resident and technician · Compare appliance footprint before transport. Start with photo chat or service visit. Photos before depth. Preserve only what the decision needs (support ticket). Pair optional. Ask the proposed buyer (Repair shop) to test “Avoid second visits” and include the work of the parts illustrator in a service contract scenario.

**Reason to stop.** Physical diagnosis required. Validate with Repair shop against Photo chat or service visit. Include catalogue upkeep and obtain a costed buyer decision. The [AP04 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS96 · Other personal service activities

**Activities** · Other personal service activities

**Economic setting** · appointment fees. Local service business helps a customer communicate a preference. Repeat bookings need speed. Sensitive rituals and body data require participant control.

### DAX085 · Hairdressing and other beauty treatment (IS9602)

**Evidence IEV085.** US 812111 · Barber Shops (XW1575) recorded 7,363 employer establishments and USD 897,934 thousand annual payroll in 2022. The occupational analogue is Hairdressers, Hairstylists, and Cosmetologists (39-5012.00). O*NET task 636 reads “Cut, trim and shape hair or hairpieces, based on customers' instructions, hair type, and facial features, using clippers, scissors, trimmers and razors.” The occupational context includes operating system software as a technology example and 49.13% daily time pressure (07/2016). Verify both with the actual workforce.

**Risk to verify.** Client and stylist mean different cuts.

**Decision to test.** Client and stylist · Compare generic style references without facial capture. Start with samples or annotated photographs. Optional scaled model. Preserve only what the decision needs (approved specification). Customer review. Ask the proposed buyer (Salon) to test “Agreed style brief” and include the work of the illustrator in a consultation add-on scenario.

**Reason to stop.** Actual texture differs. Validate with Salon against Samples or annotated photographs. Include measurement error and capture time and obtain a costed buyer decision. The [AP13 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS97 · Activities of households as employers of domestic personnel

**Activities** · Activities of households as employers of domestic personnel

**Economic setting** · domestic wages. Household arranges domestic help through trusted contacts. Giving strangers a home model is disproportionate to scheduling needs.

### DAX086 · Activities of households as employers of domestic personnel (IS9700)

**Evidence IEV086.** No suitable code match to an employer series in this extract. Spending remains open. The occupational analogue is Maids and Housekeeping Cleaners (37-2012.00). O*NET task 9564 reads “Keep storage areas and carts well-stocked, clean, and tidy.” The occupational context includes web page creation and editing software as a technology example and 53.16% daily time pressure (08/2020). Verify both with the actual workforce.

**Risk to verify.** An appointment time is disputed.

**Decision to test.** Household and worker · Keep appointment and references in private messages. Start with accessible form or phone. No immersion. Preserve only what the decision needs (transaction record). Private assistance optional. Ask the proposed buyer (Household) to test “Confirmed service time” and include the work of the scheduler in a no world fee scenario.

**Reason to stop.** Private layout exposure. Validate with Household against Accessible form or phone. Include navigation and private data and obtain a costed buyer decision. The [AP07 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS98 · Undifferentiated goods- and services-producing activities of private households for own use

**Activities** · Undifferentiated goods-producing activities of private households for own use · Undifferentiated service-producing activities of private households for own use

**Economic setting** · own use without sale. Household shares a repair or care skill among relatives. A service may have social value without a plausible payer. Preserve offline practice.

### DAX087 · Undifferentiated goods-producing activities of private households for own use (IS9810)

**Evidence IEV087.** No suitable code match to an employer series in this extract. Spending remains open. The occupational analogue is Craft Artists (27-1012.00). O*NET task 9252 reads “Develop concepts or creative ideas for craft objects.” The occupational context includes web page creation and editing software as a technology example and daily time pressure unresolved. Verify both with the actual workforce.

**Risk to verify.** A relative cannot attend a demonstration.

**Decision to test.** Family members · Share an optional craft demonstration. Start with chat or local club. Optional meeting space. Preserve only what the decision needs (opt-in membership). Peer exchange. Ask the proposed buyer (No established buyer) to test “Successful skill exchange” and include the work of the volunteer in a nonmarket scenario.

**Reason to stop.** Messages or local practice suffice. Validate with No established buyer against Chat or local club. Include moderation and network migration and obtain a costed buyer decision. The [AP08 family](../23-datasets/immersive-application-register.csv) provides context only.

## IS99 · Activities of extraterritorial organizations and bodies

**Activities** · Activities of extraterritorial organizations and bodies

**Economic setting** · member contributions. International institution facilitates multilingual consultation. Time zones, interpretation, safety and institutional mandates may favor asynchronous submissions.

### DAX088 · Activities of extraterritorial organizations and bodies (IS9900)

**Evidence IEV088.** No suitable code match to an employer series in this extract. Spending remains open. The occupational analogue is Interpreters and Translators (27-3091.00). O*NET task 9326 reads “Follow ethical codes that protect the confidentiality of information.” The occupational context includes office suite software as a technology example and 72.01% daily time pressure (08/2021). Verify both with the actual workforce.

**Risk to verify.** Delegates interpret a shared exhibit differently.

**Decision to test.** Delegates and interpreter · Convene an interpreted workshop with shared artifacts. Start with chat or local club. Optional meeting space. Preserve only what the decision needs (opt-in membership). Peer exchange. Ask the proposed buyer (Multilateral body) to test “Better understood decisions” and include the work of the interpreter in a meeting contract scenario.

**Reason to stop.** Asynchronous submissions more inclusive. Validate with Multilateral body against Chat or local club. Include moderation and network migration and obtain a costed buyer decision. The [AP08 family](../23-datasets/immersive-application-register.csv) provides context only.
