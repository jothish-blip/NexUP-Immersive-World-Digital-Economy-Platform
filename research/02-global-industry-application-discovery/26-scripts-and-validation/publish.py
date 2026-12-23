from pathlib import Path as P
import csv,re,collections
D=P('23-datasets')
def rows(s):return [x.split('|') for x in s.strip().splitlines()]
def get(n):return list(csv.reader(next(D.glob(n+'*.csv')).open()))[1:]
def write(p,s):
 p=P(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s.strip()+'\n')
F='28-final-reports/'
def report(i,s):
 name=names[i-1];p=('27-founder-study/' if i==14 else F)+name+'.md'
 write(p,'# '+name.replace('-',' ').replace('nexup','NexUP').capitalize().replace('Nexup','NexUP').replace('phase 02','Phase 02')+'\n\n[Discovery index](../README.md) · [Registers](../23-datasets/dictionary.md) · [Sources](../23-datasets/source-evidence-register.csv)\n\n'+s)
names="""nexup-global-industry-and-application-research global-economic-opportunity-landscape immersive-application-opportunity-catalogue real-world-economic-integration-blueprint global-employment-and-income-opportunities global-creator-and-developer-opportunities global-business-participation-opportunities nexup-four-system-opportunity-map cross-industry-capability-blueprint high-potential-application-candidates conditional-and-long-term-opportunities unsuitable-and-low-value-applications commercial-evidence-and-demand-gaps phase-02-founder-study-guide phase-02-research-coverage-audit phase-02-completion-report""".split()
write('01-methodology/method.md',"""# Scope, evidence and decision rules

[Phase index](../README.md) · [Source register](../23-datasets/source-evidence-register.csv)

## Units

Classify the supplier's economic activity, then separately identify the worker, job, human purpose, purchasing relationship and point of failure. A school commissioning an exhibit can involve education, publishing and design, yet there is only one purchase. Never sum those activity links into market size. A screening row is an analytical proposition. No observation of a NexUP user is implied.

Select ISIC Rev. 4 (UN1, UN2) for a closed, reproducible frame with published definitions, accessible machine-readable labels and a US bridge. Retrieve every code as text. Check parentage. Locate the inclusion and exclusion notes by PDF page and class number rather than redistributing long definitions in the table. Read each class factor with the division constraint and independent test in the division notebook. One principal comparison per class prevents inflated app counts. Another application can still apply. Unknown cases remain in the denominator.

Direct potential means geometry or a shared decision is central to the identified subtask. Supporting means indirect enablement. Conditional requires a particular workflow, asset or user constraint. Limited means the extra step or physical component dominates. No clear value means an incumbent resolves the decision or harm is disproportionate. Insufficient evidence reserves heterogeneous residuals. These judgments reflect interpretation of activity scope, not surveyed outcomes. The code-level task notes and division tests were authored separately from the extraction scripts. A fresh reviewer should recode blind to the initial grade and log disagreements.

## Edition ledger and exclusions

| Record | Applicability and actions |
|---|---|
| UN3 | Rev. 5 explanatory notes were endorsed in 2024. The October 2024 correspondence note describes class splits and joins. Rev. 4 is deliberately historical. Recode with the official concordance before combining newer estimates. |
| US1, US2 | Import the 2017 US NAICS to Rev. 4 bridge. The 2022 manual schedules 2022 reference use in the US and Canada and 2023 in Mexico. No assumption of row equivalence. |
| EU | NACE Rev. 2 published in 2006 covers the earlier European period. Rev. 2.1 adopted October 2022 applies from 2025. Check transition by statistical series. |
| NIC | India's NIC 2025 was released 18 November 2025 aligned to ISIC 5. Do not transplant old subclasses. Local series rollout is unresolved. |
| AU | ANZSIC 2006 Revision 2.0 correspondence page dated 26 June 2013 lists both directions to Rev. 4. Check Australian and NZ releases separately. |
| IL1, ON, ES, INCO | ISCO-08 volume published May 2012 is the workforce backbone. O*NET 31.1 is listed for December 2026. ESCO 1.2.1 extends ISCO levels. Indian NCO 2015 aligns to ISCO-08. These provide task and local vocabulary leads. Only ISCO major groups are inventoried here. |

Only US1 was imported at bridge-row depth. Other systems are edition reviews. Their complete regional row counts, transition dates by series and all other national concordances remain unmeasured. Scope differs from a census of national subclasses. Crosswalk stars retain partial links. US zero is an aggregate placeholder. XW24 and XW46 refer to group 012, XW75 to 014 and XW191 to 331 as indicated by titles. Never apportion group links across children without evidence. Strip spreadsheet whitespace and restore leading zeros. Multiple US codes can share one target and one US code may intersect several targets. A repeated code with different scope notes is meaningful.

## Decision protocol

Immersion grades run from A, strong evidence that spatial interaction is hard to replace, through B, meaningful task enhancement, C, contingent on constraints, D, optional social engagement, E, conventional route favored, F, physical presence essential and G, evidence insufficient. Reserve G for defined applications with an unresolved judgment. Unspecified class tasks stay OPEN upstream. An asset viewer and a persistent world are different interventions.

Commercial dimensions use 1 for weak or burdened, 2 for plausible but narrow, 3 for recurring potential and 4 for a direct consequential benefit. Technical ratings use 1 for substantial unresolved dependencies, 2 for bounded scope with integration risk, 3 for familiar tasks with controls and 4 for simple delivery. These are editorial comparisons. No weights or aggregate score. All have high commercial uncertainty. Technical dependencies use E essential, B beneficial, O optional, N unnecessary and U undetermined for the proposed activity, including budget controls. Security and accessibility obligations apply to all actual handling of data even where no digital intervention is proposed.

Spending levels are 0 absent, 1 theoretical, 2 related expenditure including comparable paid labor, 3 comparable immersive purchase, 4 close commercial adoption with relevant outcomes and 5 verified NexUP commitment. Evidence confidence is independent of appeal. Raw public sources remain attributable to their publishers. Recheck redistribution terms before external release. The WDI snapshot reports a refresh after the analysis date. Use the historical observations with that caveat and re-fetch before decision. No historical completion date is inferred from repository metadata.""")
reviews={d:(p,t) for d,p,t in (x.split('|') for x in P('24-evidence/division-tests.txt').read_text().splitlines())}
assert len(reviews)==88
tax={r[0]:r for r in get('global-ind')}
screen=get('industry-class-s')
notebook=['# Division notebook','[Phase index](../README.md) · [Method](../01-methodology/method.md) · [Tests](../23-datasets/immersion-necessity-assessment.csv)','All proposed purchase paths below are hypotheses. Use ISIC codes to retrieve official scope and exclusions. Follow each AP reference for payer, technical dependencies, worker, incumbent and commercial evidence. Each test deliberately includes a lower-cost comparator or a limit on inference.']
for key,n,w,z,ap,src,conf in get('industry-div'):
 buyer,test=reviews[key[2:]]
 notebook.extend(['## '+key+' · '+n, buyer+'. '+w+'. '+z+'.',test,'| ISIC class and scope | Decision factor and reason | Screen | Route |','|---|---|---|---|'.join(['',''])])

 cells=[f'| {c} · {tax[c][3]} | {x} · {extra[-1]} | {k} | {a} |' for c,k,x,_,a,*extra in screen if c.startswith(key)]
 notebook=notebook[:-2]+[notebook[-2]+'\n'+notebook[-1]+'\n'+'\n'.join(cells)]
write('04-industry-investigations/divisions.md','\n\n'.join(notebook))
report(1,"""## What warrants further investigation

Start with decisions in which people disagree about a physical arrangement, need to practise a consequential action or cannot inspect something directly. The decisive question is whether changing the view or acting together prevents a real mistake. A life-size lobby is an expensive detour for someone checking a refund.

The strongest leads for evidence collection are layout sign-off, equipment review, custom fit and assessed rehearsal. A museum exhibit offers an illuminating comparison because access and understanding may matter even when a visitor never pays. These are test candidates. No technology, price, target industry or first product has been selected.

## What changed after looking beyond the examples

A packaging converter may need to see whether a label crosses a fold. An inland ferry customer may need to understand a boarding transition. A joiner may care about the route to a room as much as the room itself. A public consultation might need several views of a proposed crossing. These examples broaden discovery beyond virtual shops. For all four the underlying benefit might also be delivered with cheap annotated images. H12 is partially supported at idea discovery only.

Seven of the seventeen activity families have at least related spending signals. Five of these are only occupational comparators. Two UK award notices carry more direct information about purchasing. Neither shows returns or adoption of NexUP. No record supports assuming platform demand.

## How to use the research

Read the [division notebook](../04-industry-investigations/divisions.md), then the [application catalogue](immersive-application-opportunity-catalogue.md) and [candidate tests](high-potential-application-candidates.md). Check the [evidence atlas](../25-diagrams-and-charts/atlas.md) before comparing counts. The unit of evidence may be one occupational wage observation, one award, a classification entry or a hypothesis. They answer different questions.

The initial research covers every canonical division through a bounded decision and countercase. It does not establish global practice, historical development, affordability or purchasing behavior in every division. Keep those distinctions visible when presenting the vision to future colleagues.""")
report(2,"""## Economic landscape

Goods pass through production, specification, distribution and use. The site of physical production can be a weak immersive candidate while an upstream design decision is promising. A mill needs physical samples for texture. An interior buyer might still benefit from checking pattern repeat across corners. Recording those separately avoids dismissing textiles or endorsing an entire sector.

Services divide along a different line. In a confidential consultation, the record, authority and follow-up can matter more than shared space. In a spatial review, misunderstanding a boundary is part of the problem. In a support community, the primary value might be a trusted group. Existing contacts can make moving platforms more costly than any benefit from a shared room.

Public bodies, cooperatives, families and volunteers introduce beneficiaries who may never pay. A consultation can be justified by wider access and more useful objections. An unpaid household demonstration may be valuable with no realistic revenue mechanism. Matched budgeting and evidence of benefit are separate requirements.

## Overlooked activity

[Small operations](../23-datasets/overlooked-industry-register.csv) includes 22 founder prompts plus funeral services, packaging conversion, inland ferry access and instrument repair. These are analytical leads from the activity frame. A tailor may already resolve a preference with one pinned image. A workshop building repeated variants might amortize a model. An instrument repairer needs sound and physical inspection. In a memorial gathering restricted access may matter far more than a detailed room.

Test device ownership, data budget, who updates inventory, how customers discover a small operator and the cost of a remote helper. Compare a shared catalogue maintained by a cooperative with one scene per merchant. Reject adoption where unpaid upkeep falls to family members or shifts trade to an intermediary without incremental value.

Read the [geographic review](../15-geographic-research/regions.md) before applying a global comparison locally.""")
report(3,"""A family groups cases that share the same decision and test. Scores are independent of spending. Each negative control remains visible.

"""+'\n\n'.join(f'## {r[0]} · {r[1]} ({a[5]})\n\n{r[2]} face a possible problem. {r[3]}. {r[4]}. Compare with {a[2].lower()}. Target **{a[3].lower()}** while measuring {a[4].lower()}. {a[6]}.\n\nPotential commissioning party — {r[5]}. Evidence lead — {r[9]}. This link supports context only unless the payment ledger states otherwise.' for r,a in zip(get('immersive'),get('immersion'))))
report(4,"""## A receipt is a promise with an owner

Walk a furniture order through five checkpoints. The showroom presents a proposed configuration. The merchant verifies the actual SKU and stock. The customer approves price and address in private. The carrier confirms physical custody. Finally the customer accepts or opens a return. A beautiful model can be accurate while inventory is stale. Keep the choice, accepted order, payment, shipment and refund as distinct states.

For a seat or hotel room the operator owns capacity and the precise unit offered. A preview should expose its date and substitutions. On timeout check the existing request before retrying. A booking code proves a reservation within its terms. It cannot prove attendance or accessibility. The unresolved issue is who pays if a room differs from the one shown.

For work and education, distinguish application, enrollment, delivered activity, accepted evidence and funds received. A signed submission alone does not establish competence, fair pay or lawful eligibility. A verified identity grant should convey only the role and scope needed by the receiving organization.

## Commercial and failure boundary

The [23 handoffs](../23-datasets/real-world-integration-opportunities.csv) identify an authoritative provider and fallback for each. Treat that provider as the proposed first complaint owner for performance. The original charging party must be identified separately for refunds. NexUP should own failures of its representation and escalation path. Never promise compensation on another party's behalf. Before commercial testing, obtain terms for access, freshness, revocation, disputes and reconciliation. A merchant, employer or institutional buyer could pay for support if avoided errors exceed integration and service costs.

Dated disclosures, a private status page and an accessible appeal should survive closing the world. Ordinary checkout, scheduling, support and payment systems remain the base case. The incremental claim is better preparation or fewer avoidable mismatches before the handoff. See panels 09 and 10 of the [atlas](../25-diagrams-and-charts/atlas.md).""")
report(5,"""## Jobs, roles and income

IL1 groups jobs by work performed. A museum might employ a teacher, designer and technician, each with a different task. [Ten major groups](../23-datasets/global-occupation-taxonomy.csv) are screened. The 436 unit groups have no independent census here. The armed forces group is deliberately restricted to non-operational administration. O*NET, ESCO and Indian NCO are follow-up vocabularies, not additional employment counts.

The [28 work paths](../23-datasets/employment-income-opportunities.csv) include remote roles such as interpretation, asset production and facilitation. A technician can review a model remotely but needs local evidence for a repair. A field worker could plan with colleagues without moving work online. Test professionals and managers against existing calls and specialist tools, clerical work against forms, craft roles against samples and operational roles against supervised practice. Preserve keyboard, caption, low-bandwidth and non-voice options in each comparison.

## Who pays for time

For a support shift, the network would buy resolution capacity. Log preparation, queue time, case time, follow-up and rejected cases. Compare an hourly guarantee with payment per resolved case. The latter can encourage premature closure. For a commissioned creator, separate paid milestones from unpaid pitches, revisions, library fees and device upgrades. A license may pay repeatedly, but maintenance and support can also recur. For teaching, split preparation, delivery, assessment and learner support. A seat sold is not proof of retained learning.

Use cleared pay less worker outlays divided by all committed hours, including waiting. Count equipment, connectivity, software, tax review and currency costs. Separately charge the business for staff training, customer acquisition, verification, support and disputed work. IL2 motivates the worker-cost test. BL4, BL7, BL8, BL9, BL10 and BL11 are US occupational comparisons. They are neither offers nor expected earnings here.

Phase 05 should trace service triage, teaching, interpreting, model revision stewardship and access review. They offer inspectable outputs and expose different disputes. Verify real job availability by region, employment status, credentials, accessibility and cross-border settlement. Challenge fake listings, stolen portfolios, discriminatory selection and uncompensated AI correction. Reject a pathway if dependence on subsidies, recruitment or speculation disguises a lack of paying beneficiaries.""")
report(6,"""## Who can build what

A household could annotate an object from a template. A small merchant could change variants in a catalog without creating geometry. A designer or studio would handle measured plans, assemblies and attributed models. A developer would be needed where a simulation, inventory connector or version migration can fail. Distinguish content editing from permission to publish. The [authoring register](../23-datasets/creator-developer-opportunities.csv) includes negative controls for activities better served without a scene.

Use a packaging commission as a test. Get permission for source drawings. Convert the net to a folded representation, let the buyer examine hidden labels and compare against a paper proof. Verify scale and rights before signing off. Charge time for updating a new carton size, checking a language variant and retiring outdated artwork. Compare total effort per approved variant. If a physical proof remains quicker, the creator opportunity collapses.

Templates could reduce repeated layout and translation work. Assisted generation might supply drafts, subject to rights, measurement and quality checks. It cannot grant a license or confirm a physical fit. Test current CAD, editing and simulation tools before custom interfaces. Phase 08 should measure failed imports, revisions, author learning time, attribution, accessible output, export fidelity and support burden. Keep license income, commissioned labor and distribution shares distinct.""")
report(7,"""## Buying logic and alternatives

The [27 model comparisons](../23-datasets/business-model-register.csv) separate the paying party from the activity. A venue might rent space, license media, sell admission and receive sponsorship on the same evening. Only one guest attends. Sales, royalties and staff pay are different allocations. Count incremental gross profit after returns and support, not the sum of related transfers.

A startup might test manually. A small operator may rely on owner time, and a medium firm may need training and inventory access. A multinational needs role administration and regional review. A university needs pedagogical evidence. A research organization needs model provenance. Training providers need reusable content. Government and nonprofits need an inclusive route and defensible spending. The [enterprise register](../23-datasets/enterprise-institutional-opportunities.csv) connects fourteen purchase tests to budget owners.

A plausible buying sequence is problem owner → budget owner → procurement and technical review → accessibility and privacy review → accountable sign-off → support and renewal. Validate this sequence locally. Compare extending existing tools, purchasing a hosted service and commissioning a bespoke application. A shared platform might reduce repeated publishing and identity work. A single buyer may instead require specialist control, predictable integration and the ability to leave.

## Human participation

The [activity register](../23-datasets/human-activity-register.csv) links recurring tasks and occasions to the necessity matrix. Frequency triggers describe when a need might arise. No observed usage frequency is available. Existing group tools already carry trusted contacts. A shared object could make a design critique easier while a private document is often better read alone.

For [social cases](../23-datasets/social-community-opportunities.csv), distinguish an artifact people return to from a one-time gathering. A language group might come back for partners and feedback with little need for realistic avatars. Optional expression can help turn-taking, but unwanted visibility can silence participants. Keep help, blocking and exit free. Compare member-funded rooms with free participation and institutional sponsorship. Paid access can undermine inclusion. Test repeat participation after novelty, privacy failures and the ongoing cost of moderation.""")

def fmt(x):return '—' if x in ('OPEN','OUTSIDE') else f'{float(x):.1f}'
country={r[1]:r for r in get('country-') if r[3]=='2023'}
write('15-geographic-research/regions.md',"""# Geography and access

[Research index](../README.md) · [Raw comparison rows](../23-datasets/country-evidence-register.csv) · [India](india.md)

One purposive country per founder region, chosen for geographic spread, contrasting connectivity and plausible workflows. Region labels are the requested working strata. No population weighting or extrapolation. The UK contributes separate procurement cases and is outside the 17-country indicator sample.

The five numbers below are national observations for 2023, not regional estimates. In order they are internet users as a share of population (WB), mobile subscriptions per 100 (WDI1), services share of GDP (WDI2), modeled participation in the labor force ages 15+ (WDI3) and fixed broadband subscriptions per 100 (WDI4). Dashes indicate missing values. Scenarios and tests are inferences.

| Region | Sample | Internet % | Mobile | Services % | Labor % | Fixed | Test |
|---|---|---:|---:|---:|---:|---:|---|
"""+'\n'.join('| '+' | '.join([reg,country[k][2],*[fmt(country[k][j]) for j in [4,6,7,8,9]],case+' · '+test])+' |' for _,reg,k,case,test in get('geographic-coverage'))+"""

The India and Kenya samples suggest testing a low-data route before requiring live sessions. Sweden and Australia offer contrasting high internet-use observations. Even there, aggregate access cannot indicate headset availability, willingness to attend or the proportion of firms able to update assets. In Fiji the unusually high subscription count appears in the [same World Bank series republished by FRED](https://fred.stlouisfed.org/series/ITCELSETSP2FJI). This is dependent corroboration of a transcription, not independent validation. Exclude it from readiness comparisons. No subscriptions series measures unique users.

The 2020 and 2023 snapshots allow checking sensitivity to year. Differences can include revisions and measurement changes. Do not infer growth in immersive demand from them. The internet extract advertises an update timestamp of 16 December 2026, later than the session date. It is retained transparently for inspection. Refresh this series before any decision.

For each region seek local handset and shared-device profiles, prepaid cost relative to income, actual connection interruptions, merchant digitization, language preferences and accessible local support. Observe an accepted payment, reversal and worker withdrawal with permission before assuming payment fit. Compare private and family decision-making locally. Review regional restrictions on data, work and consumer remedies. These dimensions lack comparable direct measures in this sample. Recheck underserved communities independently of national averages.""")
write('15-geographic-research/india.md',"""# India · Who can actually complete the task?

[MoSPI CMS Telecom release](https://mospi.gov.in/sites/default/files/press_release/Final_press%20release_CMS_T.pdf) · [Eight segment tests](../23-datasets/india-opportunity-register.csv)

IN1 covers January–March 2025. About 85.5% of households had a smartphone. Among people aged 15–29, recent internet use was reported at 92.7% rural and 95.7% urban. Neither figure means every learner controls a suitable phone. The 99.5% UPI ability figure refers to young people reporting online banking ability. It cannot establish transaction frequency, willingness to pay or reliable refunds. Do not subtract youth reach from all-age World Bank figures collected in another year.

In a metro studio, compare client sign-off with current CAD review. In a tier-2 repair network, measure whether a technician can identify an appliance revision with an annotated picture. In a tier-3 family store, check whether a customer can privately complete a purchase on a shared device. For a small-town tuition centre compare a local-language narrated clip with a downloadable interactive model. A rural cooperative could compare offline parcel annotations at meetings without continuous voice. These labels define sampling contexts, not observed city tier effects.

Young workers need evidence of actual selection, paid time and withdrawal after expenses. Independent interpreters need control of sensitive conversations and a way to challenge rejected work. A vocational institution needs practical assessment even when the rehearsal is digital. Recruit across languages and test both script rendering and spoken comprehension. Record handset age, memory, data-plan cost, optional use of a family phone and the ability to recover a pending payment. Prefer the lighter workflow if it retains decision quality.

NIC 2025 aligns to ISIC Rev. 5. The Indian NCO 2015 follows ISCO-08. Keep the establishment activity, worker role and local trading practice separately coded. A home-based tailor may combine making, retail and unpaid family work. An establishment count cannot tell us how many people would buy creation tools.""")
report(8,"""## NexWorld

Test shared attention rather than forced walking. A planner can compare two views with residents, an instructor can pause a shared task and a performer can respond to an audience. In each case allow a direct link to the action, an equivalent lightweight route, audience choice, blocking and exit. A personal errand may end faster outside the world. Preserve accepted decisions where useful and discard private gestures when a session ends.

## NexEngine

A measured room needs surveyed coordinates, an assembly needs versioned parts and a lesson needs an interaction with a correct outcome. Import and preview must preserve intended meaning. Compare labelled objects, undo, scale checks and limited templates with existing authoring tools. Realistic textures cannot repair a wrong dimension. Inspect licensing, update costs, captioning and accessible editing.

## NexHousing

The [25 space cases](../23-datasets/virtual-environment-opportunities.csv) describe who can allow entry and what changes. A private home may benefit from durable guest rules. A university needs roster expiry, a shared business venue needs separate tenants, and a festival booth can disappear after the event. Use direct access by default for an isolated order or a brief consultation. Hosting a session never automatically requires a property market.

Compare temporary inclusion in the service with a recurring managed space. Rental makes sense to investigate only when someone values scheduled exclusive use or avoids maintaining an environment. A subscription needs repeat use, predictable upkeep and a named steward. Compare the cost of simple member templates with specialist reconstruction of a venue. Test revocation, eligible export, conflicts between host and author, accessibility and shutdown before assigning tenure.

## NexNodes

Bound each action by a current permission. Distinguish content versions, transient presence, occupancy, confirmed orders and external delivery records. A shared review may need only the accepted annotations retained. A settlement needs authoritative status and escalation even if the world is unavailable. Model storage, voice, peak crowd, asset transfer and moderation costs independently. Use degraded views when service is poor, never ambiguous success acknowledgments.

The four mapping tables and [technical screen](../23-datasets/technical-dependency-screening.csv) show candidate roles. A direct form could work outside NexUP altogether. An early comparison can use an existing viewer or paper proof. Synchronized audiences, cross-organization permissions and continuous operation require later capacity and failure evidence. No technology has been selected.""")
report(9,"""## Reuse the decision mechanism

The [capability matrix](../23-datasets/cross-industry-capability-matrix.csv) associates eight reusable functions with application families. Counts are candidate links. They do not establish that every mapped industry requires a function. A retailer and manufacturer may participate in the same decision.

* A door swing, pump access envelope and delivery route all benefit from a common coordinate frame if measurements are reliable. An annotation should include version, viewpoint, author and outstanding objection. Each industry still needs a responsible person to approve it.
* A booking, grant and license share permission and expiry questions. Their issuers and remedies differ. Do not reuse a ticket receipt as authority to export a model.
* Rehearsal and recruitment can share demonstrations while requiring different evidence. Ability to pass a simulated task cannot substitute for fair selection.
* A community and concert can share audience controls. A recurring club needs persistent relationships, while a concert needs time-limited access and handling of failed admission.

Compare shared tools with separate existing products. A reusable service earns its maintenance cost only when avoided integration and repeated content work exceed adaptation, support, privacy review and migration. Measure time to update the second use case, defects after changes and the cost of withdrawing one organization without disturbing others. The decision to share must remain reversible.""")
report(10,"""## Investigation shortlist

Admission requires a specific decision error, a measurable comparator, a plausible accountable buyer and either related expenditure or an otherwise inaccessible view. No quota or weighted rank. Review strength of purpose separately from evidence of payment.

| Candidate | Why inspect | Most informative adverse result |
|---|---|---|
| AP01 layout sign-off | UK2 shows procurement of survey and modeling. Compare late changes detected by clients using a shared walkthrough versus the same plans in an existing viewer. | A practitioner already identifies every material clash or update labor exceeds avoided changes. |
| AP02 equipment review | BL4 documents paid drafting expertise. Compare service clearance understanding with supplier CAD. | Proprietary models cannot be shared or technicians judge equally well from sections. |
| AP13 custom fit | BL7 supports adjacent design labor. Compare dimension approval with measured sketches and samples across repeated variants. | Physical fittings and revisions stay unchanged. |
| AP05 assessed rehearsal | UK1 records a comparable purchase. AC raises the possibility that greater presence worsens understanding. Compare delayed independent performance and teacher effort. | Equal or worse outcomes, access loss or repeated preparation by instructors. |
| AP17 exhibit interpretation | A concealed or fragile object could be examined from an otherwise inaccessible angle. Check comprehension against annotated photographs. | Rights block use or the educational effect disappears outside novelty. |

AP17 is a social-value comparison with no identified purchase in this study. AP05 remains conditional despite unusually relevant procurement evidence. No application receives grade A. Triage and accessible previews deserve further evidence before moving onto this list. The full register remains active and no MVP has been selected.""")
report(11,"""## Conditions that could reverse the screen

AP03 depends on updated access facts, AP04 on revision-specific assets, AP05 on independent transfer, AP09 on repeatable publishing, AP10 on inclusive participation, AP15 on fair representation and AP16 on coordination that is more than a timetable. If maintaining the model costs more than the errors avoided, stop or reduce fidelity.

AP08, AP12 and AP14 are optional engagement enhancements. Compare an established community, a stream and shared links before investing in migration. The economic benefit disappears if only first visits increase.

| Scenario | What survives | What to recheck |
|---|---|---|
| Competitor closes or enters | People still need a reliable decision | Portability, incumbent pricing and support commitments |
| VR uptake stalls | Shared manipulation on ordinary screens | Whether avatars or headsets add any gain |
| Mobile hardware improves | Lower local delivery burden is possible | Heat, battery, older devices and assistive input |
| Cloud or network prices change | A dated local model still explains a layout | Stream versus local cost, edge latency and peak demand |
| Recession | Avoiding expensive rework remains a buyer motive | Procurement freezes and free alternatives |
| Automated creation accelerates | Someone still owns rights and verifies accuracy | Hidden review time, displaced paid work and correction costs |
| New regional rules | Needs may persist while permitted implementation changes | Data locality, accessibility and professional responsibility |
| People prefer short visits | Direct access remains valuable | Recurring-room and advertising assumptions |

Use the [five scenario records](../23-datasets/emerging-opportunity-register.csv) for indicators and stop conditions. The [freshness register](../23-datasets/research-freshness-register.csv) is per application. Recheck terms and hardware before each decision, review costs when suppliers change, and refresh national series on release. No launch year is forecast.""")
report(12,"""## Low-value routes

AP07 covers status checks, claims intake, routine enrollment and repeat payment. A searchable private form already supplies a clear record. Moving through a world can add load time, expose confidential information and impede keyboard access. Test the time to obtain a correct receipt and recover from failure before considering more elaborate interaction.

AP11 covers confidential document-led advice. A secure call, written scope and explicit action log may outperform avatars. Reclassify a specific task only if joint manipulation changes the decision. Separate advice from regulated professional performance.

AP06 covers sensory or physical acceptance. Food quality, comfort, actual patient examination, repair and physical skill remain tied to the world outside the display. Offer orientation only where it changes a decision. Simulated performance carries no claim of professional competence.

## Other reasons to decline

Do not intensify gambling or promote regulated goods through immersive incentives. Do not expose sensitive facility or household details merely to populate a scene. Do not infer ability from device quality. A low-volume shop may have no way to recover content production costs. A social room may be less safe than an existing private group.

The [negative ledger](../23-datasets/negative-findings-register.csv) includes every application, including the shortlist. Failure of one route never excludes an entire industry.""")
report(13,"""## What people have demonstrably bought

The [Swansea award](https://www.find-tender.service.gov.uk/Notice/019812-2023) records a contract concluded 11 July 2023 for a university-led VR learning project. The notice reports £750,000 excluding VAT. That is a procurement value for a bespoke scope. Do not infer the disbursed sum, average module price, renewal demand, profitability or learning success. It supports level 3 for AP05.

The [Birmingham framework](https://www.find-tender.service.gov.uk/Notice/007174-2024/PDF) published 6 March 2024 reports £2 million excluding VAT for surveying and building information modeling. This is level 2 adjacent procurement for AP01. Framework value does not establish actual utilization, immersive delivery or a budget available to NexUP.

Five further level 2 comparisons are deliberately weaker. AP02 uses drafting, AP04 support, AP09 animation, AP12 event planning and AP13 interior design. The relevant BLS wage records show compensated occupations, without showing procurement of these applications. In particular, an organizer's wage says nothing about audience demand. Excluding wage-only comparisons leaves two applications with procurement evidence and one with comparable immersive purchasing.

## Decision record

The remaining seven theoretical benefits and three cases without positive evidence belong below a purchasing signal. Levels 4 and 5 are empty. Even for the awarded learning contract, the [independent learning comparison](https://doi.org/10.1016/j.learninstruc.2017.12.007) warns against using presence as a proxy for performance. No study directly tests the awarded product here.

Phase 04 should document incumbent expenditure, repeat behavior, non-users, refusal reasons, authority to spend and alternatives. Phase 06 should compare incremental receipts with asset preparation, staffing, integration, cloud use, support, fraud, rights and refunds. Evaluate low participation and a provider exit. A large classification count has no place in a revenue forecast.""")

report(14,"""## Reading sequence

Start with this guide. Read the division notebook for IS31, IS71, IS85 and IS95. Open panels 03, 07, 09, 12 and 18 in the atlas. Compare the purchase evidence with the negative cases. Attempt the assessment without consulting the answers. This companion supports future study in areas J through O. Only the founder can supply personal study evidence.

## 1 · Follow one order through the economy

A customer wants a cabinet that fits an alcove. A workshop makes it, a designer prepares the drawing, a retailer may sell it and a carrier delivers it. Four businesses can participate in one purchase. An industry describes the principal kind of activity a business performs. A subsector is a narrower part of that activity. An occupation describes the work a person does. The same designer could work for a joiner, a retail chain or a software firm.

Look up IS3100. Start broad with manufacturing, then follow division 31, group 310 and class 3100. The code says nothing about how many workshops need immersive tools. A crosswalk helps compare classification systems. When one entry corresponds to part of several others, adding the rows inflates the opportunity.

## 2 · Ask what the customer is trying to avoid

The customer fears a cabinet that fits the alcove but cannot pass through the stairwell. Today a tape measure and sketch might suffice. A proposed viewer would make the route visible, including turns and door swings. A wrong measurement can defeat both methods. Compare the same verified dimensions in a drawing and a shared model. Ask which detects an obstruction, how long the explanation takes, who needs assistance and how much authoring was required. Check the delivered result with permission.

The household gets functional storage. The workshop benefits if fewer items require rework. The workshop may be the better payer if it bears redelivery costs. A merchant might instead use a free drawing tool. A tailor can face similar misunderstandings, but fabric feel and fit need different evidence. Reuse the ability to mark an objection. Never assume that one model of physical accuracy works everywhere.

## 3 · Trace the money

Household → workshop → materials, maker, delivery and possible service fee

Workshop → accepted design milestone → designer compensation

Workshop → failed fit → return, repair or replacement

The gross order is a single amount. Subtract refunds, materials, direct labor, shipping and payment expenses before asking what remains for a tool. Count preparation and updating the scene. The worker calculates cleared earnings less their own costs over every committed hour, including waiting. NexUP might receive a fee under a future arrangement. Its own hosting, integration, moderation, support and losses remain to be paid. A commission depends on a transaction. A subscription depends on renewal. A license depends on rights to use content. None is guaranteed.

A useful test is whether avoided remakes multiplied by cost per remake exceed the extra service and setup cost. If no remakes are avoided, that justification fails. If the customer pays while the workshop saves, ask why the customer would agree. Never count a seller receipt and the same customer payment twice.

## 4 · Learn to challenge a promising result

A university can buy a VR course, instructors can enjoy teaching it and students can feel present, yet students can perform worse later. UK1 establishes a procurement. AC studies a separate lab simulation. Neither evaluates NexUP. Ask for a comparison against a strong conventional lesson, including learners who could not use the equipment. Compare later performance on a different task, teacher effort and accessibility. Actual practical qualification remains the institution's responsibility.

Now contrast parcel tracking. A buyer wants to know where a package is. A status page and a reliable complaint route already answer much of that question. An animated delivery depot risks showing unsupported certainty. A low immersive grade can be an important discovery.

## 5 · Separate demand from attention

Interest is a favorable reaction. Demand requires evidence that somebody chooses to act under realistic constraints. Willingness to pay needs a payer prepared to sacrifice money or budget. A paid pilot can still fail to renew. A working team asks the user about a recent incident, the budget owner about actual spending and the operator about continuing support. A beneficiary may never control the budget. In an organization, a sponsor may like the proposal while procurement rejects its privacy or support terms.

Market size describes a broad spending pool. Obtainable revenue depends on eligible buyers, reach, switching, retention and the portion earned by the platform. A worldwide count of occupations is not a sales forecast. Before choosing a direction ask what remains useful if headsets stay uncommon, a competitor adds the same feature or cloud prices rise.

## Glossary

| Term | Meaning |
|---|---|
| ISIC and ISCO | Classification of activities and classification of jobs |
| Workflow | The steps between a need and an accepted result |
| Incumbent | The alternative people already use |
| Counterfactual | What would happen without the proposed change |
| Incremental value | Improvement beyond the best credible alternative after added costs |
| Fidelity | Whether relevant details are represented accurately |
| Persistence | Information or relationships surviving a visit |
| Switching cost | Work, risk and expense of leaving the current method |
| Unit economics | Receipts and costs for one defined unit of activity |
| Confounder | Another explanation for an apparent effect |
| Sensitivity | Whether the conclusion changes with an assumption |
| Reconciliation | Matching independent records to resolve discrepancies |

## Knowledge and decision assessment

1. Classify a museum hiring an independent animator. Identify the buyer, final audience and two distinct economic activities.
2. Explain why a labor statistic, a public award and a customer payment occupy different evidence levels.
3. Draw the failed cabinet order. Who bears rework if a designer used an obsolete plan?
4. Evaluate a shared shopping trip when a private reorder takes seconds.
5. Decide whether a virtual workshop should continue after participants leave. Which records survive and who may retrieve them?
6. Pick two classes from different sections. Define a reusable capability and one fact that would prevent reuse.
7. A training buyer offers to fund content but cannot provide outcome data. What can this establish? What should the founder decline to claim?

Review standard. Name a real comparator, separate users from payers, show the failure route and identify evidence that could overturn your answer. Distinguish a museum service from media production, an award from measured benefit and optional engagement from necessary interaction. In the cabinet example the contract and accepted version matter. Where those facts are missing, leave responsibility open. Keep the original attempt, correction and reviewer feedback. [Learning tracker](../../../learning/progress-tracker.md).""")
report(15,"""## Coverage and limits

| Level | Examined / frame | What counts |
|---|---:|---|
| A | 766 / 766 | 21 sections, 88 divisions, 238 groups and 419 classes in ISIC Rev. 4 |
| B | 419 / 419 | Each has a decision factor, division countercase and provisional disposition. 34 remain insufficiently specified. |
| C | 88 / 88 | Division workflow, purchase scenario, incumbent or adverse case, linked classes and a proposed test. Industry-specific empirical validation remains open. |
| D | 17 / 17 | Deduplicated decision families in this screen, including negative controls. No denominator for all possible applications exists. |
| E | 8 / 8 | Reuse hypotheses derived from those families, with overlapping footprints. |

The 108 brief prompts have [lookup routes](../24-evidence/brief-coverage.txt) to one or more illustrative divisions. They mix sectors, activities, ownership forms and customer groups. A route is a starting point rather than a statistical equivalence. Informal, nonmarket and small-business examples also use the human and overlooked registers.

The US correspondence contains 1,655 rows and 422 distinct ISIC targets across classes and groups. A group mapping remains a group mapping. Non-US systems received edition review. Full subclass concordances and local implementation histories remain open. No permanent exclusion follows from a low screen.

Occupation coverage is 10/10 ISCO major groups and 28 possible roles, not a unit group census. Country indicators cover 17 national samples in 17 requested regions. Regional applications are inferred. Two UK notices are additional case evidence. No rise in a national indicator demonstrates NexUP demand.

## Reconciliation with the approved inputs

The review of Phase 01 found 24 requirements, 12 interpretation records, 16 proposed extensions, 12 hypotheses, 27 stakeholder categories, 35 journeys, 17 environment facets, 10 value flows, 19 work models, 19 integration cases, 25 conflicts, 124 questions and 16 diagrams. Zero question rows carry lead phase 02. No unanswered record was promoted to answered. The [requirement bridge](../23-datasets/future-phase-traceability.csv) maps all 24 directions to one illustrative outcome and later test.

F19 and T19 are addressed by canonical coverage and a geographic gap review. H12 and shared assumption A01 remain partially investigated. The screen identified tasks beyond founder examples but additional customer value remains unverified. F24 preserves the prohibition on premature product commitments.

Phase 01's completion document states 14 December 2026. The checkout records commit b7df772 with 21 December 2026 metadata. These can describe different events and the latter is later than the original reported session date. There is insufficient evidence for changing the report date. The historical report and personal learning tracker are unchanged.

## Evidence boundaries

The records separate official classifications, public purchasing, observed labor compensation, historical indicators, experiments and analytical scenarios. Only the first five supply external facts. The division notes are analytical tests, including in regulated fields. Named buyers, histories, local costs, prices, regional payment availability, legal duties and device readiness are unknown unless explicitly supported. No outreach, product test, independent peer review or software deployment was performed.""")

ops=rows("""Project milestone|Architect invites client|Signed drawings and survey|Clash objections|Asynchronous pins|Supplier approval|Revisions and repository access
Equipment order|Vendor invites maintainer|Part revision|Clearance decision|Small live review|Proprietary design restrictions|Geometry conversion
First visit|Venue posts preview|Surveyed route|Unit timestamp|Solo or assistant|Current accessible alternative|Resurvey after changes
Support exception|Agent escalates photo|Model identifier|Case status|Two-way pointing|Privacy during home support|Variant churn
Course cycle|Faculty assigns scenario|Approved rubric|Attempt record|Small supervised cohort|Learning validity and permissions|Scenario updates
Physical need|Worker schedules visit|Provider terms|Appointment only|No shared world|Real inspection|Travel still needed
Routine status|Applicant requests receipt|Authoritative ledger|Receipt only|Direct form|Sensitive data|Extra navigation
Recurring group|Host invites members|Group rules|Grants and artifacts|Moderated meeting|Abuse and migration|Ongoing staffing
Content release|Studio licenses interaction|Author rights|Versions and withdrawals|Independent playback|Portability|Reader compatibility
Consultation period|Agency invites residents|Approved public maps|Feedback history|Live and written|Exclude no offline residents|Interpreters and moderation
Case review|Client commissions advice|Private brief|Consent and follow-up|Secure call|Confidentiality|Professional review
Performance date|Organizer lists event|Program and ticket|Admission proof|Concurrent audience|Rights and latency|Peak traffic
Custom order|Maker collects measurements|Dimensioned spec|Agreed variant|Solo or co-review|Accuracy and body privacy|Variant authoring
Joint purchase|Merchant shares shortlist|Current product feed|Private order|Invited group|Pressure and price disclosure|Catalog sync
Hiring cycle|Employer shares role|Accurate job scope|Applicant opt-in|Asynchronous preview|Selection bias|Role refresh
Shift change|Dispatch lead assigns crew|Approved site plan|Handoff exceptions|Time-sensitive team|Stale site data|Shift synchronization
Exhibit season|Curator publishes object|Collection permissions|Interpretation version|Group or solo|Cultural rights|Capture and preservation""")
write('21-internal-system-mapping/operations.md',"""# Application operating conditions

[Application catalogue](../28-final-reports/immersive-application-opportunity-catalogue.md) · [Dependencies](../23-datasets/technical-dependency-screening.csv)

One proposed route per AP family. Read the trigger as an event that could produce demand, never as a measured frequency. In each case the sponsor must authorize expense and demonstrate successful completion versus the existing channel. Grant only the stated audience access. Keep public artefacts separate from private payments and dispute records. Treat all reported task states as provisional until accepted by the responsible organization.

| Family | Trigger | Acquisition route | Input authority | State to retain | Interaction | Barrier | Recurring cost |
|---|---|---|---|---|---|---|---|
"""+'\n'.join('| AP%02d | '%i+' | '.join(r)+' |' for i,r in enumerate(ops,1))+"""

For an asynchronous review a static view, version ID and a comment thread can be enough. A coordinated movement exercise needs responsive updates and agreed state. A live crowd raises peak bandwidth, moderation and recovery requirements even if each person does little. A data-light route should preserve the action and confirmation rather than reproduce every visual feature. Compare input effort, tail delays, abandoned sessions and total spend per verified outcome. Where an existing form or physical service wins, the listed state belongs to that provider and need not be copied into NexUP.

A one-off author may need a paid assisted setup. Repeat operators may need trained internal editors. Compare time spent making the first asset against updating the tenth, including licensing and access review. Expiry must cover temporary grants and cached versions. Keep a private way to dispute external actions without returning to the scene.""")
stages="""Method|Edition review and decision protocol|Check revision dates before reuse
Industry frame|766 nodes and US bridge|Other national row bridges deferred
Workforce|10 major groups and 28 work paths|Local task and wage evidence
Screening|419 class reasons and 88 division tests|34 residual workflow gaps
Business|27 model comparisons|Confirm incumbent budgets
Human|32 activity prompts|Observe task frequency
Applications|17 decision families|Check overlap with existing tools
Integration|23 handoffs|Review provider terms
Income|Worker pay and time model|Verify net earnings
Creation|Asset and rights review|Time maintenance
Environment|25 use cases|Review tenure and exit
Social|18 group motives|Observe voluntary return
Institutional|14 purchase tests|Confirm authority to buy
Geography|17 samples plus India review|Local affordability and language tests
Overlooked|26 cases|Validate operating constraints
Emerging|Five scenarios|Refresh adoption assumptions
Alternatives|17 countercases|Compare incumbent performance
Commercial|Spending levels and dimensions|Confirm repeat purchase
Technical|19 dimensions per family|Measure device costs
Reuse|Eight shared capabilities|Check marginal integration work
Evidence|Source limitations and adverse findings|Refresh uncertain dates
Founder and consolidation|Guide and decision exercises|Personal study pending""".splitlines()
write('progress.md',"""# Phase 02 progress register

[Phase index](README.md) · [Audit](28-final-reports/phase-02-research-coverage-audit.md) · [Validation scripts](26-scripts-and-validation/README.md)

The preparation stage has closed for review. Collection is bounded to the cited records. Analytical registers are populated and structural verification is recorded in the completion report. No ongoing job, external commitment or collection blocker. Remaining issues below are research handoffs, independent of the founder's commitment.

| Stage | Topic | Completed review material | Remaining evidence |
|---|---|---|---|
"""+'\n'.join(f'| 02.{i:02} | '+s.replace('|',' | ')+' |' for i,s in enumerate(stages,1))+"""

Resume at founder review of the adverse cases and the definition of an acceptable comparator. If a source changes, refresh its dependent table, then rerun the integrity checks. The founder subsequently authorized Phase 03.""")
write('26-scripts-and-validation/README.md',"""# Reproduction and source handling

Run at the Phase 02 directory in a disposable copy with Python 3.10 or later and PyMuPDF. Curl is used only for missing UN or Census files. No API key or paid service is needed. The bundled public data snapshots support offline recalculation. The report and validation scripts regenerate derived documents. Review local edits first.

```sh
python3 -B 26-scripts-and-validation/inventory.py
python3 -B 26-scripts-and-validation/analyze.py
python3 -B 26-scripts-and-validation/publish.py
python3 -B 26-scripts-and-validation/check.py
```

The source register lists the exact WDI requests. WB corresponds to internet.json. WDI1–4 correspond to the four files named after their indicator codes. Replace a snapshot only after checking release dates, schema, missing countries and definitions. OUTSIDE marks a year outside the extraction for those four indicators. The Census workbook is read as XML with no macro execution. Source rows hold the original partial markers. The UN PDF supplies scope references. Printed and PDF page numbers differ. Inspect the matching class heading if a page contains several references.

Screening notes contain a division, decision, constraint and ordered sequence of class factors. The first letter codes direct (b), conditional (c), limited (l), physical limitation (f), supporting (s), no additional value (n) or unresolved (u). Class reasons follow the same official order. Never reorder, change editions or insert a class without manually checking every affected alignment. The Python lists are authored judgments and examples, not synthetic interviews. Chart and dictionary regeneration reads the authoritative CSVs. The progress register and index are local editorial records.

Keep original attribution and file notices. This local research copy grants no additional redistribution rights. Consult each publisher before external distribution. No third-party source is represented as endorsing NexUP.""")
write('README.md',"""# Phase 02 · Global industry and application discovery

**NexUP Global Immersive World and Digital Economy Research** · ACCEPTED FOR PROGRESSION

[Start with the synthesis](28-final-reports/nexup-global-industry-and-application-research.md) · [Progress](progress.md) · [Charter](phase-02-research-charter.md) · [Program](../README.md)

The screen compares a task with a simpler alternative. A positive class result does not establish demand for a world. Four families warrant close investigation of spatial benefit, seven depend on operating conditions and no case clears the strongest necessity threshold. Commercial validation remains open.

## Investigation records

- [Method, editions and rating rules](01-methodology/method.md)
- [Division notebook with all 419 class reasons](04-industry-investigations/divisions.md)
- [Regional comparison](15-geographic-research/regions.md) and [India](15-geographic-research/india.md)
- [Operating conditions](21-internal-system-mapping/operations.md)
- [Data dictionary and all 45 registers](23-datasets/dictionary.md)
- [Evidence register](23-datasets/source-evidence-register.csv) and [brief checklist](24-evidence/brief-coverage.txt)
- [Twenty chart and diagram panels](25-diagrams-and-charts/atlas.md)
- [Reproduction](26-scripts-and-validation/README.md)

## Consolidated reading order

"""+'\n'.join(f'{i}. [{n.replace("-"," ").replace("nexup","NexUP")}]('+('27-founder-study/' if i==14 else F)+n+'.md)' for i,n in enumerate(names,1)))
report(16,"""**Original review baseline** · 14 December 2026

The screen covers the complete selected ISIC Rev. 4 frame. Read the [coverage audit](phase-02-research-coverage-audit.md) for denominators, exclusions, the earlier date discrepancy and the F19/T19/H12 reconciliation. The cases are comparative research hypotheses. Evidence gaps prevent any claim of universal coverage, validated demand, technical feasibility or profitability.

## Findings

- 419 of 419 classes screened across 88 divisions. Direct 67, supporting 20, conditional 142, limited 89, no clear additional value 67 and insufficient evidence 34.
- 10 ISCO major groups, 27 business model examples, 32 human activity prompts and 17 distinct candidate problems and application families.
- 23 handoffs, 28 work opportunities, 17 creator assessments including three no-scene controls, 25 spaces, 18 social cases and 14 organizational tests.
- 17 country samples across 17 geographic strata. The UK supplies additional procurement evidence. 26 overlooked cases including four additions to the brief, and five emerging scenarios.
- Four meaningful enhancements, seven conditional, three optional, two conventional and one physical. No strong necessity finding. Six related expenditure comparisons, one comparable immersive award and zero verified NexUP payments.
- Investigate layout review, equipment access, custom fit, assessed practice and inaccessible exhibits. Retain simpler routes for transactions, confidential records and physical acceptance. Shared annotations, permissions and provider handoffs recur. See [system implications](nexup-four-system-opportunity-map.md).
- 27 Markdown documents, 45 CSVs, 30 source records including one dependent republication, 20 visualization panels. References are scoped. Independent commercial and local industry reviews remain outstanding.

## Review boundary

The local change set contains 87 new paths and nine edits. The validation run resolved 790 internal links and checked 3,340 unique named identifiers. Checks cover identity and parent relationships, class and division coverage, payment and immersion totals, register links, chart inputs, internal documentation links and reproducibility. These checks cannot verify judgment quality or generalize the external samples. The [study guide](../27-founder-study/phase-02-founder-study-guide.md) contains exercises. No personal progress was entered.

Founder review is pending. Phase 03 was subsequently authorized. No outreach, expenditure, implementation, commit or push.

## Directory tree

```text
research/02-global-industry-application-discovery/
├── README.md
├── phase-02-research-charter.md
├── progress.md
├── 01-methodology/
├── 04-industry-investigations/
├── 15-geographic-research/
├── 21-internal-system-mapping/
├── 23-datasets/
├── 24-evidence/
├── 25-diagrams-and-charts/
├── 26-scripts-and-validation/
├── 27-founder-study/
└── 28-final-reports/
```""")

import sys
sys.path.insert(0,"26-scripts-and-validation")
import labor_geo
labor_geo.publish()

correction="""

## Corrective review · 22 December 2026

Read the [findings](28-final-reports/phase-02-corrective-findings.md) and [final coverage audit](28-final-reports/phase-02-final-coverage-audit.md) for the current scope. Original inventory figures above describe the first pass. We added 95 detailed cases, reviewed 45 occupational assignments and compared 217 economies. No verified NexUP purchase. Phase 03 authorized. Founder review remains open.
"""
for path in ["README.md","progress.md","28-final-reports/phase-02-completion-report.md","28-final-reports/phase-02-research-coverage-audit.md","28-final-reports/commercial-evidence-and-demand-gaps.md","27-founder-study/phase-02-founder-study-guide.md"]:
 with open(path,"a") as f:
  f.write(correction.replace("(28-", "(../28-") if "/" in path else correction)
  if path.startswith("27"):
   f.write("""
Exercise. Trace IEV001 to its case and family. Which observation is specific to a task, and what still requires a buyer? Explain why a duty code is conditional, why GXIND cannot price a workstation and how H10 could lose to a shared file.

Answer key. The occupation describes a task. A buyer must confirm frequency and cost. Job titles hide responsibilities, national connectivity conceals equipment budgets, and a saved file can restore context without maintaining an always-on world.
""")
