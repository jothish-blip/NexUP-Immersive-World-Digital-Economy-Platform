"""Correct existing Phase 02 occupational links and extend country evidence from checked snapshots."""
from pathlib import Path
import csv,json,collections
D=Path('23-datasets')
E=Path('24-evidence')
def read(n):
 with (D/(n+'.csv')).open(newline='') as f:return list(csv.reader(f))
def dump(n,h,rs):
 with (D/(n+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(h)
  for r in rs:
   assert len(r)==len(h),(n,r)
   w.writerow(r)
def parse(s):return [x.split('|') for x in s.splitlines()]
units={r[0]:r[1:] for r in parse("""3118|Draughtspersons|185|Draw from dimensions or sketches|Check engineering approval separately
2166|Graphic and multimedia designers|135|Create interactive audiovisual assets|Use software development if chiefly coding
5113|Travel guides|248|Accompany a tour and explain features|Does not qualify an accessibility assessor
4222|Contact centre information clerks|236|Answer client queries in a service queue|Technical troubleshooting may require 3512
2424|Training and staff development professionals|161|Design and evaluate workplace instruction|Verify teaching setting and learner age
4225|Enquiry clerks|237|Handle information requests on a case|Exclude benefit adjudication
2164|Town and traffic planners|134|Compare proposed land use and routes|Meeting facilitation alone differs
2421|Management and organization analysts|160|Review organizational workflows|Regulated professional advice needs a separate code
2659|Other performing artists|179|Perform a live variety act|Classify musicians and actors separately
2163|Product and garment designers|134|Design a manufactured variant|Room decoration is 3432
5242|Sales demonstrators|261|Demonstrate products|Contract negotiation may change classification
3333|Employment agents and contractors|212|Match candidates to vacancies|In-house personnel policy may fit 2423
4323|Transport clerks|241|Coordinate the timing of goods transfer|Exclude actual vehicle operation
2621|Archivists and curators|171|Select and preserve collection items|Basic visitor tours differ
2330|Secondary education teachers|151|Teach school subjects|Only for secondary teaching
2359|Other teaching professionals|156|Provide supplementary tutoring|Check subject and institution
4226|Receptionists general|237|Welcome and route visitors|Distinguish from queue support
3332|Conference and event planners|212|Coordinate venue and suppliers|Exclude performance itself
3432|Interior designers and decorators|223|Plan interior appearance|Technical construction drawings differ
2512|Software developers|165|Design and implement software|Course authoring alone does not imply coding
2432|Public relations professionals|162|Manage communications with a member community|Personnel direction or abuse review differs
2643|Translators interpreters and linguists|176|Translate text or interpret speech|Separate written and live preparation
4110|General office clerks|231|Record and reconcile routine orders|Specialized payment accounting differs
3334|Real estate agents and property managers|213|Administer physical leases|Pure virtual access administration is unresolved
3112|Civil engineering technicians|182|Compare measured paths with plans|Does not authorize compliance certification
OPEN|Unassigned|OPEN|Duties do not establish a unique occupation|Collect leading duties before coding""")}
apcodes='3118 2166 5113 4222 2424 OPEN 4225 OPEN 2166 2164 2421 2659 2163 5242 3333 4323 2621'.split()
wkcodes='5242 4222 2330 2424 2359 2421 4226 5113 3332 2166 3432 2166 2512 2424 2166 2163 2166 2432 OPEN 2643 2643 4110 OPEN 2166 2659 2421 3112 3118'.split()
# OPEN roles use a clearly scoped example instead of guessing from titles alone
conditions={'AP06':'Example only: hands-on practitioner varies across occupations. Remove unsupported generic link.','AP08':'No dedicated unit established for abuse moderation. Do not infer service work from venue.','WK19':'Mixed enforcement and abuse review. Check primary responsibilities locally.','WK23':'Only use 3334 for physical tenancy management. Virtual permissions alone unresolved.','WK10':'Digital scene maker. Physical building design would be 2161.','WK18':'Communication remit only. No confirmed line management.','WK01':'Demonstration only. For commercial representation assess 3322.','WK28':'Technical drawing correction only. Registry administration differs.'}
training=parse("""Presentation coaching and SKU access|demo rehearsal|shift queue|mis-selling|commission disclosure
Product training and headset|revision lookup|queue gaps|automated scripts|audit disputed resolutions
Teaching credential and classroom|marking design|class cancellation|automated feedback|protect learner evidence
Instructional design and simulator|scenario testing|course gaps|automated drills|pay preparation
Subject mastery and tablet|prepare practice|absences|AI tutoring|cancellation policy
Process analysis and secure PC|scope review|client delay|report generation|written acceptance
Triage training and phone|update contacts|standby|chatbots|paid idle time
Local expertise and audio|verify route|late guests|audio guide|access and consent
Coordination and scheduling tools|supplier calls|event delays|calendar software|cancellation fees
Scene design and editor|asset conversion|client approval|generated drafts|style rights
Materials training and design software|sample checks|fit visits|design suggestions|paid revisions
Modelling and graphics workstation|cleanup|market listing|asset generation|license limits
Engineering and test devices|integration|test approval|code assistance|maintenance contract
Learning design and authoring tool|expert briefing|assessment cycles|scenario generation|review responsibility
Rigging and model editor|likeness review|approval|generated faces|withdrawal process
Pattern design and CAD|prototype|fitting schedule|automated patterns|reuse rights
Scene assembly and workstation|scale check|venue approval|auto layout|credit and handoff
Communication and group console|policy briefing|on-call gaps|message drafting|coverage limits
Safety review and private terminal|policy updates|case queue|automated flags|wellbeing and appeal
Language mastery and translation memory|glossary work|approval|machine translation|pay correction time
Live interpretation and headset|briefing|standby|speech translation|voice consent
Order training and ledger access|balance check|pending payments|reconciliation bots|restrict access
Grant training and admin console|identity checks|support queue|auto expiry|scope delegation
Editorial training and editor|rights review|approval|draft automation|author consent
Performance training and audio gear|rehearsal|late show|synthetic performance|recording rights
Advisory skills and secure laptop|unpaid proposal|client feedback|proposal drafting|agreed scope
Survey literacy and measuring tools|travel planning|site access|automatic comparisons|liability boundary
Drawing control and CAD|source verification|change queue|version matching|signoff limits""")

risks=parse("""Model storage|range updates|ordinary video sells equally well
Secure calls|repair tickets|manuals resolve cases faster
Learner records|new cohorts|school lacks devices
Simulation hosting|refresher training|practical assessment still required
Classrooms|weekly lessons|learners prefer messaging
Document controls|new engagements|client restricts files
Booking integration|daily enquiries|existing portal suffices
Audio relay|group bookings|venue already offers recordings
Attendance checks|seasonal conferences|attendance uncertain
Asset conversion|design revisions|CAD already accepted
Material library|new rooms|physical samples needed
Rendering|new campaigns|stock assets cheaper
Build infrastructure|maintenance|existing stack sufficient
Scenario QA|process changes|validation too costly
Rights screening|seasonal launches|weak repeat purchases
Fit testing|collections|returns continue
Scene hosting|refits|scans become stale
Abuse handling|member questions|forum works
Reviewer support|incident queue|escalation cost
String QA|new releases|machine translation adequate
Voice relay|multilingual meetings|telephone adequate
Ledger reconciliation|billing cycles|duplicates accounting
Permission audit|tenant changes|existing directory works
Distribution|new editions|uncertain audience
Live streaming|repeat shows|ticket sales uncertain
Secure storage|scope changes|confidentiality
Survey reconciliation|site changes|must inspect physically
Version control|engineering changes|existing lifecycle system""")
keys='local-IT.NET.USER.ZS IT.CEL.SETS.P2 IT.NET.BBND.P2 local-NY.GDP.PCAP.PP.CD local-SE.TER.ENRR SL.TLF.CACT.ZS NV.SRV.TOTL.ZS local-IT.NET.SECR.P6'.split()
def tables():
 ox=[];wx=[]
 src={r[0]:r for r in read('source-evidence-register')[1:]}
 apps={r[0]:r for r in read('immersive-application-register')[1:]}
 for n,cs,orig,col in [('application-occupation-mapping',apcodes,'17852945212275182',1),('employment-income-opportunities',wkcodes,'5422224532222222313224322233',3)]:
  h,*rs=read(n)
  assert len(rs)==len(cs)==len(orig)
  for i,(r,c,o) in enumerate(zip(rs,cs,orig)):
   rid=r[0];r[col]='OPEN' if c=='OPEN' else 'OC'+c[0]
   ox.append(['OX'+rid,rid,r[2 if col==1 else 1],'OC'+o,r[col],*(('OPEN','OPEN') if c=='OPEN' else (c[:2],c[:3])),c,*units.get(c,['OPEN']*4),conditions.get(rid,'Conditional on stated duty')])
   if col==3:
    b={2:'BL8',9:'BL10',11:'BL7',12:'BL9',20:'BL11',21:'BL11',28:'BL4'}.get(i+1,'OPEN')
    r[-1]=b
    tr,pre,wait,auto,prot=training[i]
    wx.append(['WX'+rid[2:],rid,r[1],r[2],r[4],tr,'OPEN — candidate host '+r[5],apps[r[2]][2],r[5],r[7],r[6],units[c][0] if c in units else 'OPEN',b,('US May 2025 '+src[b][2]+' — '+src[b][7]) if b!='OPEN' else 'OPEN','Local pay, FX and benefits OPEN','OPEN — check supervision, scheduling and own-account status',pre,wait,'Check unreimbursed data, travel and equipment share for '+tr,*risks[i],auto,prot])
  dump(n,h,rs)
 dump('occupation-classification-corrections','id origin role prior_major reviewed_major submajor minor unit equivalent pdf_page duty boundary qualification'.split(),ox)
 dump('employment-economics-register','id path role application capability training_equipment employer customer_or_users possible_payer possible_pay_basis verification comparable_unit benchmark occupation_only geographic_variation employment_status preparation_time_unknown waiting_time_unknown worker_expenses platform_expenses recurrence_trigger refusal_risk automation_exposure protection'.split(),wx)
 countries=json.loads((E/'local-income.json').read_text())[1]
 series=[]
 for k in keys:
  meta,data=json.loads((E/(k+'.json')).read_text())
  assert meta['pages']==1 and all(x['date']=='2023' and x['indicator']['id']==k.replace('local-','') for x in data)
  series.append({x['countryiso3code']:x['value'] for x in data if x['value'] is not None})
 rows=[['GX'+x['id'],x['id'],x['name'],x['region']['value'].strip(),x['incomeLevel']['value'].strip() or 'OPEN','2023',*[s.get(x['id'],'OPEN') for s in series]] for x in countries if x['region']['id'] not in ('NA','') and x['region']['value']!='Aggregates']
 dump('geographic-evidence-expansion','id iso3 economy region income_snapshot year internet_pct mobile_per100 fixed_per100 gdp_ppp_per_capita_current_international_dollars tertiary_gross_pct participation_15plus_pct services_gdp_pct secure_servers_per_million'.split(),rows)

def append(p,s):
 p=Path(p)
 p.write_text(p.read_text().split('\n## Corrective review')[0].rstrip()+'\n\n## Corrective review · '+s.strip()+'\n')
def publish():
 from statistics import median
 h,*rs=read('geographic-evidence-expansion')
 def summarize(i):
  out=[]
  for group in sorted(set(x[i] for x in rs)):
   sample=[x for x in rs if x[i]==group]
   cells=[]
   for j in (6,8,9,10,11):
    vals=[float(x[j]) for x in sample if x[j]!='OPEN']
    cells.append(f'{median(vals):,.1f} ({len(vals)})' if vals else 'OPEN')
   out.append('| '+' | '.join([group,str(len(sample)),*cells])+' |')
  return '\n'.join(out)
 append('15-geographic-research/regions.md',f"""coverage by region and income

The [expanded 2023 comparison](../23-datasets/geographic-evidence-expansion.csv) retains all {len(rs)} economies with a geographic region in the [World Bank snapshot](../24-evidence/workforce-and-geography.md), including territories. The earlier 17 cases are illustrations. Region and income are separate views of the same rows. Each cell gives the unweighted economy median and observed count. Each measure drops its own missing values. Small economies carry equal weight. Income group uses the downloaded classification, which can differ from the observation year's group.

| Stratum | Economies | Internet users % | Fixed lines / 100 | Output per person PPP $ | Gross tertiary % | Participation 15+ % |
|---|---:|---:|---:|---:|---:|---:|
{summarize(3)}
{summarize(4)}

A larger gap between internet reach and fixed subscriptions warrants testing interrupted mobile sessions. Those measures have different denominators, so subtraction cannot identify mobile-only households. Compare completion on a shared phone, a campus machine and private hardware within each market. Gross enrolment can exceed 100% and cannot identify paying students. Participation misses the job mix, so interview workers in the specific trade.

Before comparing regions, pair similar output levels across different access conditions and contrast cities within each economy. Obtain household spending and device inventories, jitter tests, local payment and refund records, merchant software use, language preferences, privacy review and evidence of repeat immersive use. These remain OPEN where local sources are absent. Server concentration and services output cannot establish business digitization or consumer expectations.""")
 append('15-geographic-research/india.md',"""a rural phone session and a workshop purchase

**National business evidence.** In [ASUSE 2023–24, statement 16](../24-evidence/workforce-and-geography.md), 26.7% of surveyed-sector establishments used the internet for entrepreneurial purposes during the reference year. The estimates were 17.9% rural and 37.0% urban, 21.7% for own-account establishments and 58.5% for hired-worker establishments. These are two overlapping breakdowns. Applying either pair to all registered manufacturers would exceed the survey scope. For a small workshop, first verify whether anyone can maintain a digital catalogue. An employee who updates it between orders incurs real time costs even when the owner supplies the device.

**State evidence.** In CMS Telecom 2025 table 5, the rural female 15–24 panel reports mobile phone with mobile data at 92.4% in Kerala and 98.9% in Bihar, with phone Wi-Fi at 7.6% and 0.3% respectively. These describe the reported portable access mix among recent users in this panel. They cannot estimate all households' connectivity or demonstrate a meaningful state difference without sampling errors. Test narrated instructions after network loss with Malayalam and Hindi speakers and recruit additional local language groups independently.

**District and local evidence remains open.** No district adoption counts or employer commitments were established. Sample a metro design client and a tier-2 training provider separately from a tier-3 independent repairer, a small-town traditional merchant and a rural producer group. In each catchment include non-users and people who abandoned onboarding. Compare a student borrowing a college lab device with one paying for mobile data. Record replacement cost relative to household discretionary spending and whether another family member loses access. Compare downloadable exercises with supervised practice on the same assessment.

For a merchant, track whether a payment attempt settles, who reconciles a reversal and how long funds remain unavailable. For a small manufacturer compare an annotated photo against an interactive part check using wrong-part orders and operator minutes. Pay local translators and model maintainers for preparation and corrections in any proposed trial. Track paid repeat orders after assistance ends, including provider support costs. No demand estimate follows from these proposed tests.""")
 append('28-final-reports/global-employment-and-income-opportunities.md',"""classify the job by its main duty

The [classification audit](../23-datasets/occupation-classification-corrections.csv) follows all 17 application roles and 28 work paths from prior major group through the [ILO hierarchy](../24-evidence/workforce-and-geography.md). The first two, three and four digits identify sub-major, minor and unit groups. A drafter preparing drawings fits 3118. Accompanying a visitor and explaining a route fits 5113. Surveying a physical access route requires a separate duty review. The two support links now share 4222 for customer information. Escalate technical diagnosis for recoding. AP06, AP08, WK19 and WK23 remain unresolved. Every other match depends on the assumed primary task. Verify with job descriptions and time diaries before counting workers.

The [economics register](../23-datasets/employment-economics-register.csv) links each WK path to proposed users, potential payers, costs and refusal risks. Payers may hire through intermediaries. Record contracting entity and service recipient separately. US occupational comparisons are contextual, with no conversion to gig rates. OPEN also applies to all unmeasured durations, cost amounts, local terms and booking frequencies. Interview buyers who declined and workers whose submissions failed before estimating earnings or retention.""")
if __name__=='__main__':
 tables()
 publish()
