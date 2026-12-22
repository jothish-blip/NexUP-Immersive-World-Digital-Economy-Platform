"""Author-coded research tables. Run from the phase directory with Python 3.10+."""
import csv,re,json,collections,os
from pathlib import Path as P
D=P('23-datasets')
E=P('24-evidence')
def rows(s):return [l.split('|') for l in s.strip().splitlines()]
def read(n):return list(csv.reader((D/(n+'.csv')).open()))[1:]
def save(n,h,r):
 h=h.split('|')
 with (D/(n+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(h)
  for a in r:
   assert len(a)==len(h),(n,a,len(h))
   w.writerow(a)
def tab(n,k,h,r):save(n,'id|'+h,[[k+str(i).zfill(2),*a] for i,a in enumerate(r,1)])
taxonomy=read('global-industry-taxonomy')
T={r[2]:r[3] for r in taxonomy}
# Each entry represents a distinct decision. Six flags are Q1-Q6, then alternatives, incremental outcome, burden and verdict.
apps=rows("""Layout sign-off|Designer and occupant|Plans hide crossing conflicts|Walk a proposed room and mark blocked paths|YYYYYS|Marked plans or BIM viewer|Fewer late revisions|Survey drift and model labor|B|Joint sightlines can expose conflicting clearances before commitment|Architect practice|Drafter|Building shell|1|2|3|WEN|BL4|21|2413331
Equipment review|Engineer and technician|Maintenance space omitted|Rotate approved assembly and compare envelopes|YYSSSY|CAD viewer or sample|Avoid interface rework|Version control and secrecy|B|Spatial interference matters but standard CAD may tie|Equipment supplier|Technical artist|Simplified assembly|7|3|3|WEN|BL4|21|2413321
Accessible preview|Traveler and host|Photos omit route continuity|Inspect turns and compare dated dimensions|YSSSYS|Floor map or direct inquiry|Rule out unsuitable visits|Stale dimensions and false assurance|C|Useful only with verified routes and direct booking|Venue operator|Access guide|Dated venue|8|5|5|EN|XA|10|3322232
Support triage|Owner and agent|Part names misunderstood|Point together at model revision before a callout|SYSYNY|Photo chat or service visit|Reduce misidentified parts|Catalogue upkeep|C|A labelled photo may already settle the query|Service network|Support agent|Parts board|5|5|5|EN|BL8|11|3423232
Assessed rehearsal|Trainee and tutor|Real practice scarce|Repeat actions and review decisions in a scenario|SYSYSY|Video or supervised practice|Transfer to a different task|Instruction design and distraction|C|A funded example exists but presence may hurt learning|Training institution|Instructor|Practice lab|2|2|2|WEN|UK1 AC|12|3423332
Physical performance|Practitioner and client|Need actual handling or sensation|Preview appointment then defer to trained provider|SNNNSN|Site visit and physical sample|Set expectations only|False confidence|F|Touch or actual work determines acceptance|Service provider|Practitioner|Preparation card|9|7|7|N|UN2|00|1111111
Record completion|Applicant and administrator|Need status or correction|Consider a virtual counter alongside a form|NNNNNN|Accessible form or phone|No clear incremental gain|Navigation and private data|E|Receipt and identity checks dominate room presence|Administrator|Case worker|Direct form|4|4|4|N|XA|00|1111111
Community gathering|Members and facilitator|Remote rituals lose context|Return to a group place with shared artifacts|SYYYSN|Chat or local club|Voluntary continuity|Moderation and network migration|D|Group norms can matter more than geometry|Association|Moderator|Club room|5|2|5|WHN|XA|11|3212342
Interactive publishing|Artist and audience|Static edition hides behavior|Release a manipulable work with version history|YSYSSY|Existing editor or hosted viewer|Reusable licensed experience|Review and compatibility|C|Value depends on author time and repeat distribution|Studio|Animator|Versioned scene|2|3|2|EN|BL9|12|2334322
Civic alternatives|Resident and planner|Proposals conceal local effects|Compare public alternatives and record objections|YYSSYS|Maps and accessible hearing|More specific objections|Sampling bias and upkeep|C|Exclude no resident who needs written participation|Municipality|Planner|Public model|1|2|4|WEN|XA|11|3312432
Private consultation|Adviser and client|Complex brief needs discussion|Review a private document in a meeting room|NYNSNN|Secure call and documents|Context for unusual disputes|Confidentiality and setup|E|Document trails usually carry the decision|Practice|Adviser|Private session|2|4|4|N|XA|00|1211111
Live performance|Performer and audience|Distant audience lacks participation|Stage audience cues in a moderated event|SYNYYS|Stream or in-person seat|Collective response|Audio delay and rights|D|A broadcast already serves passive viewers|Promoter|Performer|Stage|2|5|5|WHEN|BL10|11|3234322
Custom fit|Maker and purchaser|Variant misunderstood before fabrication|Configure dimensions and approve a view|YSSSYS|Samples or annotated photographs|Reduce corrections|Measurement error and capture time|B|Compare constraints before irreversible work. Feel still requires sampling|Workshop|Designer|Parametric sample|7|5|7|EN|BL7|12|3423322
Group choice|Household and seller|Preferences hard to combine|Share shortlisted items then leave for private checkout|SYSYSN|Shared links and cart|Faster agreement|Social pressure and privacy|D|Only useful if coordination dominates ordering|Merchant|Demonstrator|Shared shelf|5|5|5|WN|BL8|10|2211322
Job preview|Applicant and supervisor|Worksite expectations differ|Visit a representative task before applying|SSNSYS|Job video or paid visit|Identify mismatch|Bias and accessibility|C|Never infer competence from device fluency|Employer|Recruiter|Workplace sample|1|4|4|EN|IL2|11|2322222
Handoff planning|Dispatcher and crew|Access conflicts between teams|Plan shared movement and mark custody changes|YYYSNY|Schedule board or route map|Avoid conflicting movements|Rapid obsolescence|C|Only exceptional handoffs justify spatial overhead|Logistics operator|Coordinator|Transfer area|8|3|8|WEN|UN2|11|1332222
Exhibit interpretation|Curator and group|Fragile objects cannot travel|Explore an annotated reconstruction together|YSSSYS|Photography and museum visit|Explain hidden relations|Digitization and cultural permissions|B|Useful for inaccessible views if reconstruction uncertainty is visible|Museum|Curator|Exhibition|2|2|3|WEN|BL9|11|3324332
Unspecified specialty|Local practitioner|Workflow variation unknown|Seek a concrete task before modeling|??????|Existing local method|Unknown|Discovery cost|G|Residual classes need interviews before an application claim|Unknown|Local expert|Undetermined|9|9|9|?|UN2|00|0000000""")
# Last entry is a gap marker excluded from application totals.
gap=apps.pop()
def A(i):return f'AP{int(i):02}'
def O(i):return 'OC'+str(i)
tab('immersive-application-register','AP','application|participants|problem|proposed_experience|payer|worker|asset|systems|source|confidence',[[r[0],r[1],r[2],r[3],*r[10:13],r[16],r[17],'Low for incremental value'] for r in apps])
save('immersion-necessity-assessment','application|Q1_to_Q6|Q7_alternative|Q8_target|Q9_burden|verdict|Q10_reason',[[A(i),*r[4:10]] for i,r in enumerate(apps,1)])
reasons={d:r for d,*r in rows((E/'class-reasons.txt').read_text())}
notes=rows((E/'screening-notes.txt').read_text())
assignment="""01 10|02 10|03 16|05 5|06 10|07 10|08 13|09 15|10 13|11 14|12 7|13 13|14 13|15 13|16 1|17 13|18 9|19 7|20 13|21 7|22 2|23 1|24 2|25 2|26 2|27 1|28 2|29 2|30 2|31 13|32 13|33 4|35 10|36 10|37 10|38 16|39 10|41 1|42 10|43 1|45 4|46 2|47 14|49 3|50 16|51 3|52 16|53 7|55 3|56 1|58 9|59 9|60 12|61 5|62 9|63 9|64 7|65 11|66 11|68 3|69 11|70 11|71 1|72 17|73 14|74 13|75 6|77 2|78 15|79 3|80 15|81 1|82 12|84 10|85 5|86 5|87 3|88 11|90 12|91 17|92 7|93 3|94 8|95 4|96 13|97 7|98 8|99 10"""
primary=dict(r.split() for r in assignment.split('|'))
categories=dict(b='Direct potential',s='Supporting potential',c='Conditional potential',l='Limited potential',f='Limited potential',n='No clear additional value',u='Insufficient evidence')
div=[];screen=[];subs=[];workflow=[];maps=[];cov=[]
for d,w,z,decisions in notes:
 ids=[c for c in T if c.startswith(d) and len(c)==4]
 app=A(primary[d]);div.append(['IS'+d,T[d],w,z,app,'UN2','Low'])
 assert len(ids)==len(decisions.split(','))
 workflow.append(['WF'+d,'IS'+d,w,app,z])
 assert len(ids)==len(reasons[d])
 for c,x,reason in zip(ids,decisions.split(','),reasons[d]):
  k=x[0];test=x[1:]
  target={'n':'AP07','f':'AP06','u':'OPEN'}.get(k,app)
  subs.append(['SS'+c,'IS'+c,'WF'+d,test])
  screen.append(['IS'+c,categories[k],test,z,target,'Low','UN2',reason])
  if target!='OPEN':maps.append([target,'IS'+c,'WF'+d])
 cov.append(['IS'+d,len(ids),len(ids),sum(r[0].startswith('IS'+d) and r[4]=='OPEN' for r in screen),'Reviewed'])
save('industry-division-research','industry|scope|decision|countercase|application|source|confidence',div)
save('industry-coverage-matrix','industry|classes|screened|unresolved_fit|status',cov)
save('industry-subsector-register','id|industry|workflow|specific_test',subs)
save('industry-class-screening','industry|potential|decision_factor|division_constraint|comparison_route|confidence|source|analyst_rationale',screen)
save('business-workflow-register','id|industry|decision|application|constraint',workflow)
save('application-industry-mapping','application|industry|workflow',maps)

oc=rows("""Armed forces occupations|0|Restricted work|Public administration only|Exclude operational activity|84|7|Out of scope
Managers|1|Approve resources and compare plans|Meeting and budget sheets|Coordinate reviewers and track decisions|70|1|Test remote approvals
Professionals|2|Teach or design models|Studio and specialist editor|Explain assumptions to clients|71|1|Remote draft and local verification
Technicians and associate professionals|3|Annotate site observations|Site and measuring equipment|Refer uncertainty to supervisor|33|4|Remote triage with local inspection
Clerical support workers|4|Verify records|Office and forms|Private case handoff|82|7|Digital work but weak immersion case
Service and sales workers|5|Guide selection|Shop and catalogue|Clarify variants with buyers|47|14|Remote assistance only
Skilled agricultural forestry and fishery workers|6|Coordinate harvest|Field and map|Seasonal planning with crews|01|10|Planning only
Craft and related trades workers|7|Make to specification|Workshop and samples|Agree dimensions with buyer|31|13|Remote sign-off and physical making
Plant and machine operators and assemblers|8|Move goods|Depot and equipment|Coordinate shifts and handoffs|52|16|Physical operation remains
Elementary occupations|9|Clean or carry|Premises and physical tools|Receive instructions from lead|81|6|Briefing only""")
save('global-occupation-taxonomy','id|isco08_major|occupation|source',[[O(r[1]),r[1],r[0],'IL1'] for r in oc])
save('occupation-industry-mapping','occupation|industry',[[O(r[1]),'IS'+r[5]] for r in oc])
save('occupational-task-register','occupation|task|workplace_tools|communication|scope|application|alternative|outcome_test',[[O(r[1]),*r[2:5],r[7],A(r[6]),apps[int(r[6])-1][5],apps[int(r[6])-1][6]] for r in oc])
save('application-occupation-mapping','application|occupation|role',[[A(i),O(r[13]),r[11]] for i,r in enumerate(apps,1)])
work=rows("""Sales representative|14|5|Match product variant|Merchant|Order match|Shift plus commission|BL8
Support agent|4|4|Interpret fault description|Service firm|Resolved ticket|Hours|BL8
Teacher|5|2|Explain model|School|Assessed exercise|Salary|UK1
Trainer|5|2|Review rehearsal|Employer|Demonstrated transfer|Session|UK1
Tutor|5|2|Give targeted feedback|Family|Independent solution|Session|OPEN
Consultant|11|2|Analyze brief|Client|Accepted memo|Project|OPEN
Receptionist|7|4|Route inquiries|Venue|Correct referral|Hours|BL8
Guide|17|5|Interpret collection|Museum|Delivered tour|Session|OPEN
Event organizer|12|3|Coordinate attendance|Promoter|Event log|Project|BL10
Digital architect|1|2|Plan room|Institution|Plan accepted|Project|BL4
Interior designer|13|2|Specify finish|Household|Signed sample|Project|BL7
3D artist|9|2|Model asset|Studio|Licensed handoff|License|BL9
Application developer|9|2|Implement interaction|Publisher|Acceptance tests|Milestone|OPEN
Simulation creator|5|2|Author exercise|College|Expert review|Contract|UK1
Avatar designer|8|2|Create expression set|Community|Rights clearance|License|BL9
Clothing designer|13|2|Draft garment|Tailor|Fitting review|Royalty|OPEN
Environment builder|1|3|Prepare scene|Venue|Scale check|Project|BL4
Community manager|8|1|Set member norms|Association|Member feedback|Salary|OPEN
Moderator|8|3|Review abuse|Operator|Appeal audit|Shift|OPEN
Translator|17|2|Localize exhibit|Curator|Language review|Per work|BL11
Interpreter|10|2|Enable multilingual meeting|Agency|Participant confirmation|Hour|BL11
Business administrator|7|4|Reconcile orders|Firm|Matched receipts|Salary|OPEN
Property administrator|3|3|Verify unit access|Landlord|Grant log|Management fee|OPEN
Content creator|9|2|Produce interactive edition|Publisher|Reader acceptance|Revenue share|BL9
Entertainer|12|2|Perform|Organizer|Performance log|Appearance|OPEN
Independent adviser|11|2|Review custom requirements|Client|Signed deliverable|Own practice|OPEN
Access reviewer|3|3|Compare virtual and surveyed path|Venue|Discrepancy log|Visit and report|OPEN
Model steward|2|3|Reconcile outdated versions|Equipment owner|Revision audit|Retainer|BL4""")
tab('employment-income-opportunities','WK','role|application|occupation|skill_output|payer|verification|possible_pay_basis|comparator',[[r[0],A(r[1]),O(r[2]),*r[3:]] for r in work])
models=rows("""Business to consumer|47|14|Buyer pays for useful choice|Sale|Returns
Business to business|28|2|Plant buys equipment review|Supply agreement|Integration
Business to government|42|10|Agency buys accessible consultation|Tender|Procurement delays
Peer exchange|47|14|Peer buys used item|Resale|Condition disputes
Direct producer|31|13|Household orders fitted table|Deposit and balance|Measurement error
Subscription|62|9|Team retains authoring access|Renewal|Churn
Marketplace|47|14|Seller pays for matching|Listing|Thin local supply
Professional services|71|1|Client buys design|Milestones|Liability
Rental|77|3|Visitor buys temporary use|Daily rent|Availability
Leasing|68|3|Tenant controls a unit|Periodic rent|Exit rights
Licensing|58|9|Publisher buys usage rights|Royalty|Rights audit
Franchise|56|5|Branch buys consistent induction|Franchise dues|Localization
Agency|79|3|Traveler uses intermediary|Agency fee|Stale inventory
Commission|45|14|Dealer rewards conversion|Sale share|Mis-selling
Usage based|63|9|Author buys processing|Meter|Unexpected spend
Transaction based|66|7|Merchant processes order|Per event|Fraud
Advertising|73|12|Sponsor buys attention|Placement|Privacy
Creator support|90|12|Fans support performer|Patronage|Unstable audience
Freemium|62|9|Power user buys export|Upgrade|Free support burden
Enterprise contract|70|1|Firm standardizes review|Service contract|Access integration
Education|85|5|Institution buys rehearsal|Course provision|Outcome proof
Membership|94|8|Member gets group continuity|Dues|Network migration
Cooperative|01|10|Growers share planning|Pooled contributions|Seasonal capacity
Nonprofit|88|11|Donor funds advice|Grant|Eligibility
Public service|84|10|Public budget supports residents|Appropriation|Exclusion
Contractor|74|13|Maker commissions draft|Project fee|Revisions
Shared public collection|91|17|Consortium funds access|Cost sharing|Stewardship""")
tab('business-model-register','BM','model|industry|application|payer_and_value|revenue_basis|cost_or_barrier',[[a,'IS'+b,A(c),d,e,f] for a,b,c,d,e,f in models])
activities=rows("""Learn concepts|5|Course|lesson
Work together|1|Meeting|revision
Find work|15|Job board|vacancy
Shop|14|Catalogue|purchase
Socialize|8|Chat|informal
Meet friends|8|Call|invitation
Meet strangers|8|Forum|introduction
Join community|8|Club|meeting
Attend institution|3|Campus tour|first visit
Attend event|12|Stream|event
Travel|3|Guidebook|trip
Plan|16|Dispatch board|shift
Design|1|Sketch|approval
Create|9|Editor|release
Practise|5|Workshop|exercise
Experiment safely|5|Supervised model|trial
Explore|17|Gallery|visit
Compare products|13|Swatches|order
Seek help|4|Phone|incident
Consult|11|Secure call|case
Participate in culture|17|Museum|exhibition
Recreation|12|Local play|gathering
Manage space|3|Property portal|turnover
Organize activities|16|Calendar|event
Collaborate|2|CAD|revision
Teach|5|Classroom|lesson
Receive training|5|Mentoring|onboarding
Manage business|7|Ledger|shift
Access public services|10|Hearing|proposal
Personal development|5|Self study|practice
Leisure|8|Video|free time
Provide unpaid care|6|Home visit|care need""")
tab('human-activity-register','HA','objective|application|current_method|frequency_trigger',[[a,A(b),c,d] for a,b,c,d in activities])
for name,key,idx in [('industry-problem-register','PR',2),('consumer-needs-register','CN',6),('business-needs-register','BN',9)]:
 tab(name,key,'application|candidate|comparator',[[A(i),r[idx],r[5]] for i,r in enumerate(apps,1)])
integ=rows("""Product catalogue|14|SKU|Merchant catalogue|List correct variant|Listing receipt|Correct feed
Availability|14|Stock date|Seller stock system|Confirm availability|Stock response|Refresh
Inventory|16|Bin ID|Warehouse|Reserve quantity|Pick confirmation|Release
Purchase|13|Order|Seller ledger|Accept sale|Order receipt|Reverse
Delivery|16|Shipment|Carrier|Transfer custody|Delivery proof|Trace
Return|4|Case ID|Merchant|Collect item|Credit record|Escalate
Ticket|12|Seat|Venue|Admit|Scan|Reissue
Reservation|3|Slot|Operator|Hold capacity|Booking code|Release
Appointment|11|Time|Practice|Attend|Check-in|Reschedule
Hotel|3|Room type|Hotel|Provide stay|Allocation|Relocate
Travel|3|Itinerary|Carrier|Travel|Boarding|Rebook
Attendance|12|Pass|Promoter|Enter event|Gate log|Refund review
Enrollment|5|Learner|Registrar|Join class|Roster|Reassign
Professional session|11|Brief|Practice|Deliver review|Report|Second review
Application|15|Consent|Employer|Consider candidate|Application ID|Withdraw
Paid task|9|Work ID|Client|Accept release|Approval|Adjudicate
Compensation|9|Statement|Payroll|Pay worker|Cleared funds|Reconcile
Customer support|4|Device revision|Repair shop|Dispatch|Service record|Reopen
Membership|8|Member ID|Club|Grant rights|Roster|Appeal
Business verification|14|Entity ID|Registry|Verify seller|Scope record|Suspend
Identity|7|Role claim|Credential issuer|Verify role|Current grant|Revoke
Communication|2|Decision ID|Firm|Approve change|Minutes|Reconfirm
Accessibility discrepancy|3|Dated route|Venue|Correct access facts|Survey|Remove stale preview""")
tab('real-world-integration-opportunities','RI','inside_action|application|minimum_data|provider_authority|fulfilment|confirmation|fallback',[[a,A(b),*z] for a,b,*z in integ])
spaces=rows("""Home|8|Resident|Invitation|Personal artifacts
Apartment|3|Landlord|Viewing|Unit changes
Shared residence|8|Residents|Mutual|Guest limits
Shopping centre|14|Operator|Public|Tenant directory
Store|14|Merchant|Public|Stock feed
Office|1|Firm|Staff|Decision log
Coworking|8|Members|Timed|Roster
School|5|School|Roster|Class work
University|5|Faculty|Course|Versions
Laboratory|5|Instructor|Supervised|Practice state
Training site|15|Employer|Trainees|Role examples
Simulated hospital|5|Faculty|Supervised|Approved cases
Consultation room|11|Practice|Private|Delete session
Event venue|12|Organizer|Pass|Date
Auditorium|12|Host|Ticket|Captions
Concert hall|12|Promoter|Ticket|Rights
Exhibition centre|17|Curator|Timed|Stands
Museum|17|Museum|Public|Attribution
Sports ground|3|Club|Visitor|Routes
Factory model|2|Operator|Cleared|Equipment version
Showroom|13|Maker|Public|Variants
Pop-up|14|Trader|Timed|Expiry
Public plaza|10|Agency|Public|Proposals
Private group|8|Association|Member|Community rules
Depot|16|Dispatcher|Crew|Shift plan""")
tab('virtual-environment-opportunities','VE','space|application|controller|grant|maintenance_driver',[[a,A(b),*z] for a,b,*z in spaces])
social=rows("""Friendship|8|Shared memories|Location privacy
Family|8|Shared routines|Minor safety
Distant partners|8|Rituals|Coercive presence
Community|8|Shared projects|Exclusion
Shopping|14|Joint approval|Hide cart
Learning|5|Peer practice|No public grades
Entertainment|12|Collective response|Crowd abuse
Professional network|15|Referrals|Credential fraud
Club|8|Scheduled activities|Gatekeeping
Language exchange|8|Conversation practice|Voice consent
Cultural exchange|17|Shared interpretation|Respect custodians
Creation|9|Coauthor revisions|Attribution
Support group|11|Continuity|Confidentiality
Networking event|12|Introductions|Unwanted contact
Public discussion|10|Participation|Intimidation
Hobby group|13|Shared projects|Imitation
Private celebration|12|Occasion|Guest control
International team|1|Recurring decisions|Time zones""")
tab('social-community-opportunities','SC','activity|application|return_hypothesis|risk_or_boundary',[[a,A(b),c,d] for a,b,c,d in social])
enterprise=rows("""Recruitment|15|HR|Realistic expectation
Onboarding|15|Operations|Independent orientation
Training|5|Faculty|Delayed transfer
Sales demo|2|Sales|Qualified decision
Remote collaboration|1|Project lead|Fewer revisions
Product visualization|13|Merchandising|Lower returns
Design review|1|Engineering|Fewer late changes
Customer care|4|Support|First contact resolution
Planning|16|Logistics|Fewer missed slots
Conference|12|Events|Useful follow-up
Exhibition|17|Outreach|Comprehension
Partner communication|2|Procurement|Fewer specification errors
Knowledge transfer|5|Learning lead|Unaided performance
Business development|14|Commercial team|Repeat profitable orders""")
tab('enterprise-institutional-opportunities','EI','workflow|application|budget_owner|purchase_test',[[a,A(b),c,d] for a,b,c,d in enterprise])

geo=rows("""South Asia|IND|Local tutoring|Test regional language downloads on shared handsets
Southeast Asia|IDN|Island travel|Check last-mile transfers and local confirmations
East Asia|JPN|Component review|Check supplier confidentiality and script labels
Central Asia|KAZ|Remote equipment service|Compare asynchronous images outside coverage
Middle East|JOR|Venue preview|Test Arabic right-to-left navigation and guest privacy
North Africa|MAR|Craft demonstration|Compare bilingual photo commissions and payment failures
Sub-Saharan Africa|KEN|Collective marketing|Test prepaid data limits and shared-device privacy
Western Europe|FRA|Design approval|Check accessible alternatives and consent
Eastern Europe|POL|Supplier handoff|Test multilingual revision review
Northern Europe|SWE|Public planning|Compare public records and offline objections
Southern Europe|ITA|Cultural interpretation|Review rights and visitor language
North America|USA|Support triage|Check technician time and inaccessible controls
Central America|CRI|Accessible tourism|Verify live capacity and seasonal closures
South America|BRA|Remote consultation|Test Portuguese captions and provider credentials
Caribbean|JAM|Performance access|Check music rights and interrupted settlement
Australia and New Zealand|AUS|Regional instruction|Test bandwidth outside metropolitan campuses
Pacific island economies|FJI|Visitor preparation|Test intermittent connections and provider-led updates""")
wb=json.load(open(E/'internet.json'))[1]
country=[]
for region,iso,case,limit in geo:
 for yr in ('2020','2023'):
  r=next(x for x in wb if x['countryiso3code']==iso and x['date']==yr)
  country.append([iso+yr,iso,r['country']['value'],yr,r['value'] if r['value']!=None else 'OPEN','WB'])
save('country-evidence-register','id|country_code|country|year|internet_users_pct|source',country)
tab('geographic-coverage-register','RG','region|sample|hypothetical_workflow|local_test',geo)
india=rows("""Metro|Design studio|Model revision cost|Compare CAD handoff|1
Tier 2|Independent technician|Cataloguing effort|Compare annotated photos|4
Tier 3|Family merchant|Device sharing|Separate cart from public demo|14
Small town|Local tutor|Preparation time|Compare narrated clips|5
Rural|Cooperative|Intermittent network|Offline map then group review|10
Young worker|First job applicant|Phone ownership and privacy|Accessible workplace preview|15
Educational institution|Vocational instructor|Assessment validity|Supervised transfer check|5
Independent professional|Language interpreter|Confidentiality and pay|Compare secure call|11""")
tab('india-opportunity-register','IN','segment|participant|barrier|test|application',[[*r[:-1],A(r[-1])] for r in india])
small=rows("""Independent tailor|13|Alteration misunderstanding|Pinned photo
Small clothing shop|14|Fast stock turnover|Chat catalogue
Jeweler|13|Reflective finish|Physical sample
Furniture workshop|1|Clearance dispute|Dimension sketch
Repair shop|4|Wrong model|Photo tag
Tuition centre|5|Limited devices|Printed diagram
Music teacher|5|Audio latency|Recorded exercise
Independent instructor|5|Preparation burden|Video lesson
Craft collective|17|Attribution|Curated gallery
Small manufacturer|2|Tooling mismatch|CAD export
Local tour operator|3|Outdated routes|Dated map
Independent consultant|11|Private files|Secure call
Freelance designer|1|Repeated revision|Shared sketch
Local event producer|12|Attendance uncertainty|Stream
Neighborhood service provider|4|Dispatch uncertainty|Phone
Traditional artist|9|Unlicensed copying|Watermarked folio
Regional language educator|5|Caption availability|Local audio
Home business|14|Location exposure|Private order form
Family shop|14|Unpaid hosting|Catalogue
Independent technician|4|Compatibility|Serial lookup
Skilled joiner|13|Incorrect dimensions|Measured template
Grower cooperative|10|Seasonal scheduling|Paper map
Funeral service|12|Privacy in shared mourning|Restricted stream
Packaging converter|13|Fold misalignment|Physical mock-up
Inland ferry operator|3|Boarding access|Staff confirmation
Instrument repairer|4|Tone impossible to inspect visually|Local audition""")
tab('overlooked-industry-register','SM','case|application|barrier|simpler_option',[[a,A(b),c,d] for a,b,c,d in small])
future=rows("""Near|1|Viewer already possible|Reliable low-cost imports|Clients annotate|Avoided revisions cover cleanup|UK2|Existing BIM may suffice|Revisions per project|Simple markup ties
Medium|4|Manual parts catalogue|Assisted model conversion|Shops share revisions|Maintenance gets cheaper|BL8|Photo chat cheap|Verified coverage|Stock churn outruns updates
Long|12|Bounded sessions|Lower audio delay and local compute|Audience returns after novelty|Rights and distribution affordable|BL10|A stream serves passive viewers|Repeat paid attendance|Rights unavailable
Highly uncertain|8|Separate clubs possible|Portable permissions across devices|Groups migrate together|Sustained moderation funding|XA|Incumbent contacts stay elsewhere|Voluntary repeat cohorts|Users prefer private chat
Medium|5|Commissioned modules|Accessible rehearsal tools|Faculty assess transfer|Reuse covers preparation|UK1|AC|Delayed performance|Learning falls""")
tab('emerging-opportunity-register','EM','horizon|application|present|technology|behavior|economics|lead|countercase|indicator|stop',[[r[0],A(r[1]),*r[2:]] for r in future])
tech=rows("""BENEUBEBOEBEEMEEEEB
BENEUBEBBEBBEMEEEEB
BENOUBNNOBEEEMEEEEB
OBNEUNEBBEBEEMEEEEB
BEBEBBEBOEBBEMEEEEE
NNNNNNNNNNENNNNNENN
NNNNNENNNEENEEMEENN
OBEBNBEBOEBNEMEEEEE
BENBUEBBEOBNEEEE EEE
BENBNBEBOEBBEMEEEEE
NNNBNONBNEEBEEMEEBN
BBEEOBEEEEE BEEEEEEE
BENBNBNNEEBBEMEEEEE
OBNBNBEBBEBEEMEEEEE
OBNNNONNNBENEMEEEBB
BENBNBEBBEBEEMEEEEE
BENBNBEBBEBBE MEEEEE""".replace(' ','').replace('M','B'))
# 19 ordered dimensions. Inspect codes before writing.
dimensions='visual asset avatar live physics state concurrency voice sync device bandwidth integration security identity privacy moderation accessibility compute_budget content_budget'.split()
for i,(t,) in enumerate(tech,1):assert len(t)==len(dimensions),(i,t,len(t))
save('technical-dependency-screening','application|'+'|'.join(dimensions),[[A(i),*t] for i,(t,) in enumerate(tech,1)])
alt=rows("""Viewer|File preparation|Shared revision|Nonexpert controls
CAD|Specialist training|Existing engineering record|Client access
Map|Survey|Quick lookup|Vertical obstacles
Photo chat|Agent time|Installed messenger|Variant ambiguity
Course platform|Instructor time|Established roster|Passive observation
Visit|Travel|Direct inspection|Distance
Form|Low data cost|Receipt|Unclear exceptions
Chat|Moderation|Existing contacts|Little shared context
Editor|Training|Existing libraries|Portability
Hearing|Staff time|Official record|Travel
Secure call|Appointment|Established provider|No shared depth
Stream|Rights|Broad distribution|Little participation
Sample|Fabrication|Touch|Iteration delay
Shared links|Minimal|Familiar contacts|Independent views
Job board|Recruitment|Listing liquidity|Thin context
Route map|Maintenance|Dispatch integration|Missing clearances
Museum visit|Travel|Provenance|Limited handling""")
save('existing-alternatives-register','application|incumbent|cost|advantage|limit',[[A(i),*r] for i,r in enumerate(alt,1)])
save('negative-findings-register','application|risk|fallback|why',[[A(i),r[7],r[5],r[9]] for i,r in enumerate(apps,1)])
# Consumer business worker creator platform social feasibility
save('preliminary-commercial-screening','application|consumer|business|worker|creator|platform|social|technical|uncertainty|buyer|switch_trigger|maintenance|revenue_candidate',[[A(i),*r[19],'High',r[10],r[6],r[7],fee] for i,(r,fee) in enumerate(zip(apps,'Review license|Vendor seats|Venue subscription|Service contract|Course license|None|None|Member support|Distribution fee|Public contract|None|Admission share|Author tool|Merchant service|Employer contract|Site license|Curatorial contract'.split('|')),1)])
paid={1:['2','University of Birmingham','Survey and BIM framework','GBP 2m framework value','UK','2024-03-06','UK2','No immersive requirement or verified drawdown'],5:['3','Swansea University','Seven VR learning modules','GBP 750k notice value','UK','2023-07-11','UK1','Bespoke curriculum. No realized payment or outcomes inferred']}
for i,k in [(2,'BL4'),(4,'BL8'),(9,'BL9'),(12,'BL10'),(13,'BL7')]:
 paid[i]=['2','US employers in comparator occupation',{2:'Drafting',4:'Customer service',9:'Animation',12:'Event planning',13:'Interior design'}[i]+' adjacent labor','See wage comparator','US','2025-05',k,'Paid occupation only. No software purchase inferred']
save('willingness-to-pay-evidence','application|level|buyer|purchase|value_basis|country|date|source|scope_limit|confidence',[[A(i),*paid.get(i,['0' if i in (6,7,11) else '1',r[10],'OPEN','OPEN','OPEN','OPEN','OPEN',r[9]]),'Low transfer'] for i,r in enumerate(apps,1)])
creator=rows("""Model survey|Measured plans|Scale|CAD
Assembly author|Supplier drawings|Revision|CAD
Route annotation|Site survey|Access change|Photo editor
Parts callouts|Catalogue|SKU change|Diagram tool
Scenario logic|Instructor rubric|Outcome drift|Simulator
No scene|Direct referral|Stale listing|Directory
No scene|Accessible status|Form changes|Form builder
Group template|Member art|Consent withdrawal|Room editor
Interactive narrative|Original media|License expiry|Game editor
Proposal alternatives|Public map|Consultation close|GIS
No scene|Private agenda|Delete notes|Call tool
Stage cues|Performance rights|Rights window|Streaming tools
Parametric variants|Measurements|Material change|CAD
Shared shelf|Stock feed|Stockouts|Storefront
Job sample|Role brief|Role changes|Video editor
Depot annotation|Approved layout|Shift change|Planning tools
Interpretation|Collection rights|Attribution|Photogrammetry""")
tab('creator-developer-opportunities','CR','application|craft|input|maintenance|existing_tool',[[A(i),*r] for i,r in enumerate(creator,1)])
for j,s in enumerate(('nexworld','nexengine','nexhousing','nexnodes')):
 out=[]
 for i,r in enumerate(apps,1):
  needed='WEHN'[j] in r[16]
  z=[[r[1],r[3],r[12]],creator[i-1][:3],[r[12],r[10],'Invite and revoke after event unless ongoing membership'],[r[3],r[7],r[5]]][j]
  out.append([A(i),'Candidate' if needed else 'Omit',*z] if needed else [A(i),'Omit','Direct access','No separate subsystem','No tenure assumed'])
 save(s+'-opportunity-mapping','application|scope|'+['participants|interaction|space','asset_work|data|change','space|operator|grant','service_intent|cost_driver|integration_comparator'][j],out)
caps=rows("""Shared markup|1 2 4 10 16|Versioned coordinates|Incorrect scale
Accessible wayfinding|1 3 10 17|Dated path|Stale survey
Permissioned rooms|8 12|Revocable audience|Group abuse
Content licensing|5 9 12 17|Rights history|Withdrawal
Configuration|2 13 14|Variant rules|Invalid options
Practice feedback|5 15|Rubric|Misleading transfer
Private handoff|3 4 13 14|Provider receipt|Duplicate action
Group coordination|8 10 12 14 16|Audience and timing|Network friction""")
caprows=[]
for k,indices,dep,lim in caps:
 aa=[A(i) for i in indices.split()];sel=[r for r in maps if r[0] in aa]
 caprows.append([k,' '.join(aa),len(set(r[1] for r in sel)),len(set(r[2] for r in sel if primary[r[2][2:]] in indices.split())),dep,lim,'Low'])
tab('cross-industry-capability-matrix','CP','capability|applications|classes|division_workflows|dependency|limit|confidence',caprows)

sources=rows("""UN1|https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_english_structure.txt|ISIC Rev 4 English structure|UNSD|2008 edition|Global|Classification|Complete hierarchy and labels|No demand evidence
UN2|https://unstats.un.org/unsd/publication/seriesm/seriesm_4rev4e.pdf|International Standard Industrial Classification Rev 4|UNSD|2008|Global|Classification|Activity definitions and exclusions|Historical scope
UN3|https://unstats.un.org/unsd/classifications/Meetings/UNCEISC2024_2nd/Session_6_Bk_2_Technical_Note.pdf|Rev 4 to Rev 5 correspondence note|UNSD|2024-10-25|Global|Classification|Rev 5 notes endorsed 2024. Complex correspondence|No local adoption timetable
US1|https://www.census.gov/naics/concordances/2017_NAICS_to_ISIC_4.xlsx|NAICS 2017 to ISIC 4|US Census Bureau|2017 edition|USA|Crosswalk|Partial and whole links|Cannot apply to 2022 unchanged
US2|https://www.census.gov/naics/reference_files_tools/2022_NAICS_Manual.pdf|NAICS manual|US Census Bureau|2022 edition|North America|Classification|Preface gives reference years|Local programs may differ
EU|https://ec.europa.eu/eurostat/web/nace/|NACE overview|Eurostat|2022 adoption|Europe|Classification|Rev 2.1 from 2025|Series differ
NIC|https://mospi.gov.in/sites/default/files/press_release/Press_Note_NIC_2025.pdf|NIC 2025 release|MoSPI|2025-11-18|India|Classification|Alignment with ISIC 5|Rollout by series unknown
AU|https://www.abs.gov.au/statistics/classifications/australian-and-new-zealand-standard-industrial-classification-anzsic/2006-revision-2-0/correspondences|ANZSIC 2006 revision 2 correspondences|ABS|2013-06-26|Australia NZ|Classification|Two ISIC 4 bridge directions listed|No row-level import
IL1|https://www.ilo.org/publications/international-standard-classification-occupations-2008-isco-08-structure|ISCO 08 structure and group definitions|ILO|2012-05-10|Global|Workforce|10 major groups and 436 units|Only major groups screened
IL2|https://www.ilo.org/resource/role-digital-labour-platforms-transforming-world-work-0|Role of digital labour platforms|ILO|2021-06-01|Global|Workforce|Worker equipment and operating expense exposure|No local wage estimate
ON|https://www.onetcenter.org/db_releases.html|Database releases|O*NET Resource Center|2026-12|USA|Workforce|31.1 listed for December|No task code import
ES|https://esco.ec.europa.eu/en/classification/occupation_main|Occupations|European Commission|2025-12-10|Europe|Workforce|ESCO 1.2.1 uses ISCO hierarchy|Not local employment totals
INCO|https://dge.gov.in/dge/sites/default/files/2022-07/National_Classification_of_Occupations_Vol_I-2015.pdf|NCO volume I|Directorate General of Employment|2015|India|Workforce|Foreword states ISCO alignment|No assumed identical codes
WB|https://api.worldbank.org/v2/country/IND;IDN;JPN;KAZ;JOR;MAR;KEN;FRA;POL;SWE;ITA;USA;CRI;BRA;JAM;AUS;FJI/indicator/IT.NET.USER.ZS?date=2020:2024&format=json&per_page=500|Individuals using Internet|World Bank WDI|2020 and 2023 observations|17 countries|Connectivity|Internet use population shares|Revisable API. Metadata timestamp later than client date
IN1|https://mospi.gov.in/sites/default/files/press_release/Final_press%20release_CMS_T.pdf|CMS Telecom|MoSPI|2025-05-29|India|Connectivity|Household and youth indicators|Different denominators and self-report
UK1|https://www.find-tender.service.gov.uk/Notice/019812-2023|Seven VR learning modules|Swansea University|2023-07-11|UK|Training|Award and procurement value sections II and V|Outcome and disbursement unknown
UK2|https://www.find-tender.service.gov.uk/Notice/007174-2024/PDF|Survey and BIM framework|University of Birmingham|2024-03-06|UK|Design|Award sections II and V|Framework value is not drawdown
AC|https://researchprofiles.ku.dk/da/publications/adding-immersive-virtual-reality-to-a-science-lab-simulation-caus/|VR presence and learning experiment|Makransky Terkildsen and Mayer|2019-04|University sample|Education|52 learners. Greater presence accompanied worse learning|Single comparison
XA|https://www.w3.org/TR/xaur/|XR Accessibility User Requirements|W3C|2021-08-25|Global|Access|Alternative controls matter|Working group note only
BL4|https://www.bls.gov/ooh/architecture-and-engineering/drafters.htm|Drafters|US BLS|May 2025 reference|USA|Employment|Median USD 68090 annually|US occupation only. No specific task or platform rate
BL7|https://www.bls.gov/ooh/arts-and-design/interior-designers.htm|Interior designers|US BLS|May 2025 reference|USA|Employment|Median USD 67190 annually|US occupation only. No specific task or platform rate
BL8|https://www.bls.gov/ooh/office-and-administrative-support/customer-service-representatives.htm|Customer service representatives|US BLS|May 2025 reference|USA|Employment|Median USD 21.53 hourly|US occupation only. No specific task or platform rate
BL9|https://www.bls.gov/ooh/arts-and-design/multimedia-artists-and-animators.htm|Special effects artists and animators|US BLS|May 2025 reference|USA|Employment|Median USD 102030 annually|US occupation only. No specific task or platform rate
BL10|https://www.bls.gov/ooh/business-and-financial/meeting-convention-and-event-planners.htm|Meeting and event planners|US BLS|May 2025 reference|USA|Employment|Median USD 61160 annually|US occupation only. No specific task or platform rate
BL11|https://www.bls.gov/ooh/media-and-communication/interpreters-and-translators.htm|Interpreters and translators|US BLS|May 2025 reference|USA|Employment|Median USD 60170 annually|US occupation only. No specific task or platform rate""")
tab('contradictory-evidence-register','CE','application|positive_lead|counterweight|test',rows("""AP05|UK1|AC|Separate purchase from learning outcome
AP01|UK2|BL4|Existing design expertise could suffice
AP03|IN1|XA|Phone access does not ensure usable navigation
AP09|BL9|IL2|Net receipts after preparation and tools
AP08|WB|XA|Connectivity cannot establish inclusion"""))
gaps=rows("""Class fit and missing local variants|03|Identify alternatives by sample market
Demand and nonusers|04|Observe repeated behavior versus incumbent
Worker economics|05|Verify paid hours and waiting
Margins and refund liability|06|Reconcile actual invoices
Recurring voluntary presence|07|Compare return with ordinary group chat
Author effort|08|Time updates after a version change
Space rights|09|Test expiry and asset recovery
Synchronization|10|Measure stale state
Fidelity|11|Compare task errors by rendering cost
Device exclusion|12|Measure assisted completion and data spend
Provider authority|13|Match missing and duplicate outcomes
Regional law and abuse|14|Qualified review by jurisdiction
Feasibility|15|Independent benchmark
Capacity|16|Obtain budget evidence
Prioritization|17|Compare deferral
Founder learning|18|Personal demonstration
Consolidation|19|Review unresolved evidence""")
tab('research-gap-register','G','gap|phase|test',gaps)
save('research-freshness-register','application|durable_need|payer_dependency|market_signal|trend_assumption|technical_dependency|review_trigger|regulatory_review|future_scenario',[[A(i),r[2],r[10],paid.get(i,['OPEN'])[0],'No adoption trend assumed',r[7],'Before decision or change of provider rights costs or device mix','Phase 14',r[6]] for i,r in enumerate(apps,1)])
links='08 08 03 08 14 13 09 08 16 01 13 03 14 04 13 09 05 12 10 03 03 11 08 07'.split()
p1=next(P('..').glob('01-*/15-datasets'))
fr=list(csv.reader((p1/'founder-requirements-register.csv').open()))[1:]
save('future-phase-traceability','requirement|application|finding|next_phase|test',[[r[0],'AP'+i,apps[int(i)-1][9],p,r[-3]] for r,i,p in zip(fr,links,'03 07 07 14 04 08 08 09 10 10 13 13 06 05 06 08 04 07 03 11 12 14 07 17'.split())])


indicators=['IT.CEL.SETS.P2','NV.SRV.TOTL.ZS','SL.TLF.CACT.ZS','IT.NET.BBND.P2']
series=[]
for i,k in enumerate(indicators,1):
 raw=json.load(open(E/(k+'.json')))[1]
 assert all(x['indicator']['id']==k for x in raw)
 series.append({x['countryiso3code']:x['value'] for x in raw})
 sources.append(['WDI'+str(i),'https://api.worldbank.org/v2/country/all/indicator/'+k+'?date=2023&format=json&per_page=400',raw[0]['indicator']['value'],'World Bank WDI','2023','Global','Country indicator','Historical observation in sample','Not evidence of demand or device readiness'])
sources.append(['FRED','https://fred.stlouisfed.org/series/ITCELSETSP2FJI','Mobile subscriptions in Fiji','St Louis Fed FRED','2023 observation','Fiji','Data republication','361.04864 per 100','Same World Bank series. Not independent'])
save('source-evidence-register','id|url|title|issuer_or_author|publication_or_period|geography|domain|scoped_claim|limitation|accessed|type|independence|verification|confidence',[[*r,'2026-12-14','experiment' if r[0]=='AC' else 'institutional source','Same series as WDI1' if r[0]=='FRED' else 'Buyer record' if r[0].startswith('UK') else 'External to NexUP','Content reviewed','Medium for scoped use'] for r in sources])
save('country-evidence-register','id|country_code|country|year|internet_users_pct|source|mobile_per100|services_gdp_pct|labor_participation_15plus_pct|fixed_per100',[[*r,*[(s.get(r[1]) if s.get(r[1])!=None else 'OPEN') if r[3]=='2023' else 'OUTSIDE' for s in series]] for r in country])

import sys
sys.path.insert(0,"26-scripts-and-validation")
import labor_geo
labor_geo.tables()
