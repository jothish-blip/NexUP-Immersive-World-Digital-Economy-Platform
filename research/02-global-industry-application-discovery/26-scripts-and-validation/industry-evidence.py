"""Regenerate division evidence and the application hierarchy offline from the phase root."""
from pathlib import Path
import csv, io, zipfile, collections, re, hashlib

D = Path('23-datasets')
E = Path('24-evidence')
def read(stem):
    with (D/(stem+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))
def write(stem, header, records):
    fields = header.split()
    assert all(len(r)==len(fields) and all(r) for r in records)
    with (D/(stem+'.csv')).open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(fields)
        writer.writerows(records)

onet = zipfile.ZipFile(E/'onet.zip')
cbp = zipfile.ZipFile(E/'cbp22.zip')
assert onet.testzip() is None and cbp.testzip() is None
def tab(name):
    with onet.open('db_30_0_text/'+name+'.txt') as f:
        rows=csv.reader(io.TextIOWrapper(f,encoding='utf-8-sig'),delimiter='\t')
        next(rows)
        yield from rows

titles = {r[1]:r[0] for r in tab('Occupation Data')}
tasks = collections.defaultdict(list)
for r in tab('Task Statements'):
    tasks[r[0]].append(r)
pressure = {r[0]:r for r in tab('Work Context')
            if r[2:5]==['Time Pressure','CXP','5'] and r[10]=='N'}
tools = collections.defaultdict(list)
for r in tab('Technology Skills'):
    tools[r[0]].append(r)
with cbp.open(cbp.namelist()[0]) as f:
    us = {r['naics']:r for r in csv.DictReader(io.TextIOWrapper(f))
          if r['lfo']=='-' and r['naics'].isdigit()}
bridge = read('industry-classification-crosswalk')
tax = {r['id']:r['activity_scope'] for r in read('global-industry-taxonomy')}
families = {r['id']:r for r in read('immersive-application-register')}
alts = {r['application']:r for r in read('immersion-necessity-assessment')}
subs = {r['industry']:r for r in read('industry-subsector-register')}
divisions = {r['industry']:r for r in read('industry-division-research')}
requirements = """Scaled plan with optional walk|Signed revision|Reviewer comments|Viewer and dimension provenance
Rotatable assembly|Model version|Asynchronous engineer review|CAD import and unit checks
Optional first person route|Dated route only|Solo with contact fallback|Accessible floor plan and date stamp
Photos before depth|Support ticket|Pair optional|Call overlay and catalog link
Screen rehearsal first|Consent-based assessment only|Assessor feedback|Scenario editor and independent scoring
Physical encounter|None|Direct encounter|Appointment only
No immersion|Transaction record|Private assistance optional|Accessible form
Optional meeting space|Opt-in membership|Peer exchange|Moderation and low bandwidth chat
Interactive object|Edition history|Editorial review|Web viewer and rights tracking
Map before walkthrough|Public revision log|Asynchronous consultation|Georeferenced layers and accessible comments
No immersion required|Minimal case record|Private conversation|Controlled call access
Stream before shared scene|Ephemeral|Live audience|Captions and moderation
Optional scaled model|Approved specification|Customer review|Material references with tolerances
Shared board first|Decision list|Group input|Separate votes and private checkout
Optional site preview|Current site version|Solo with questions|Captioned media
Optional route model|Shift snapshot|Team confirmation|Dated overlay and change alert
Optional 3D object|Curated edition|Solo or facilitated|Licensed model and description""".splitlines()
evidence,apps,links=[],[],[]
notes=collections.defaultdict(list)
for i,line in enumerate((E/'application-judgments.txt').read_text().splitlines(),1):
    cls,prefix,num,people,buyer,trial,creator,result,fee,objection,issue=line.split('|')
    div,sub,ap='IS'+cls[:2],'IS'+cls,'AP'+num
    aid,eid=f'DAX{i:03}',f'IEV{i:03}'
    title,=[t for t in titles if t.startswith(prefix)]
    soc=titles[title]
    words=set(re.findall('[a-z]{5,}',(trial+' '+result+' '+people).lower()))
    task=max(tasks[soc], key=lambda r:(len(words.intersection(re.findall('[a-z]+',r[2].lower()))),r[3]=='Core'))
    override={'2100':'1812','2620':'7407','2910':'16433','5110':'9643' if num=='05' else '9649','5621':'1088','8610':'1843','8542':'6273'}
    if cls in override:
        task=next(x for x in tasks[soc] if x[1]==override[cls])
    pressure_row=pressure.get(soc,['OPEN']*14)
    tech=max(tools[soc],key=lambda r:(r[5]=='Y',r[4]=='Y'),default=['OPEN']*6)
    choices=[r for r in bridge if r['industry']==sub and r['naics2017'] in us]
    if cls=='8411': choices=[]
    preferred={'3020':'336510','6512':'524126','9311':'711310'}
    if cls in preferred: choices=[x for x in choices if x['naics2017']==preferred[cls]]
    if choices:
        b=min(choices,key=lambda r:(r['naics_part']!='whole',r['isic_part']!='whole',r['naics2017']))
        n=us[b['naics2017']]
        payroll=[b['id'],b['naics2017'],b['title'],b['naics_part'],b['isic_part'],n['est'],n['emp'],n['emp_nf'],n['ap'],n['ap_nf']]
        context=f"US {payroll[1]} · {payroll[2]} ({payroll[0]}) recorded {int(n['est']):,} employer establishments and USD {int(n['ap']):,} thousand annual payroll in 2022."
    else:
        payroll=['OPEN']*10
        context="No suitable code match to an employer series in this extract. Spending remains open."
    evidence.append([eid,div,sub,soc,title,task[1],task[2],task[3] or 'OPEN',task[5],task[6],tech[3],tech[1],pressure_row[5],pressure_row[6],pressure_row[12],*payroll,'US','2026-12-21','Analyst role match. Local incidence and causal problem OPEN'])
    alt=alts[ap]
    imm,state,social,system=requirements[int(num)-1].split('|')
    if cls in ('7020','5110','8220','8610') and num=='05':
        imm,system='Voice or video first','Accessible role-play and synthetic script'
    if cls=='8230':
        imm,state,social,system='Optional venue model','Event plan','Organizer review','Dated floor plan'
    gate='Validate with '+buyer+' against '+alt['Q7_alternative']+'. Include '+alt['Q9_burden'].lower()+' and obtain a costed buyer decision.'
    problem='Risk to verify · '+issue
    competitor={'01':'BIM viewer / Autodesk','03':'Matterport','05':'AjnaLens or Labster for specialized instruction only','08':'Teams','09':'Unity','11':'Teams','12':'YouTube','13':'IKEA Kreativ for furnishing only','14':'WhatsApp','15':'Transfr'}.get(num,'OPEN')
    if num=='13' and div not in ('IS31','IS74'): competitor='OPEN'
    if num=='05' and cls in ('7020','8220','5110','8610'): competitor='Teams'
    apps.append([aid,div,sub,subs[sub]['id'],subs[sub]['workflow'],'PR'+num,problem,trial,people,people.split(" and ")[0],buyer,title,creator,tax[sub],alt['Q7_alternative'],competitor,imm,state,social,result,system,people if cls=="9810" else buyer,fee,gate,eid,objection,'OPEN for observed incidence, incremental effect and price','Low'])
    links.append([aid,ap,eid,subs[sub]['id'],subs[sub]['workflow'],'PR'+num,trial])
    rate=pressure_row[5]
    indicator=(f'{rate}% daily time pressure ({pressure_row[12]})' if rate!='OPEN' else 'daily time pressure unresolved')
    notes[div].append(f"""### {aid} · {tax[sub]} ({sub})

**Evidence {eid}.** {context} The occupational analogue is {title} ({soc}). O*NET task {task[1]} reads “{task[2]}” The occupational context includes {tech[3].lower()} as a technology example and {indicator}. Verify both with the actual workforce.

**Risk to verify.** {issue}.

**Decision to test.** {people} · {trial}. Start with {alt['Q7_alternative'].lower()}. {imm}. Preserve only what the decision needs ({state.lower()}). {social}. Ask the proposed buyer ({buyer}) to test “{result}” and include the work of the {creator.lower()} in a {fee} scenario.

**Reason to stop.** {objection}. {gate} The [{ap} family](../23-datasets/immersive-application-register.csv) provides context only.
""")

assert set(notes)==set(divisions) and len(notes)==88
assert {r[1] for r in links}==set(families) and len(set(r[7] for r in apps))==len(apps)
assert all(r[2][:-2]==r[1] and r[1]=='IS'+r[4][2:] for r in apps)
problem_map={x['id']:x['application'] for x in read('industry-problem-register')}
assert all(problem_map[r[5]]==r[1] for r in links)
assert all(a[0]==l[0] and a[24]==e[0]==l[2] for a,l,e in zip(apps,links,evidence))
write('industry-specific-evidence-register','id division industry onet_soc role task_id task_statement task_type task_date task_origin technology_category technology_example pressure_daily_pct sample_n pressure_date crosswalk naics2017 industry_proxy naics_scope isic_scope establishments_2022 employment_2022 employment_noise payroll_thousand_usd_2022 payroll_noise geography accessed qualification',evidence)
write('detailed-industry-applications','id division industry subindustry workflow family_problem specific_problem proposed_experience user customer buyer worker_analogue creator business alternative competing_route_to_check immersion persistence interaction physical_outcome technical_requirement beneficiary revenue_hypothesis commercial_requirement evidence_id counterargument uncertainty confidence',apps)
write('application-family-relationships','application_id application evidence_id subindustry workflow family_problem specific_application',links)
models="""crop sales|timber contracts|farm output sales|coal supply|commodity contracts|ore offtake|quarry sales|field service fees
bakery orders|beverage distribution|regulated wholesale|textile orders|tailoring fees|leather goods sales|joinery contracts|packaging supply|print runs|refined product supply|paint wholesale|pharmaceutical supply|moulded parts supply|stone orders|cast parts supply|fabrication contract|hardware sales|fixture supply|component sales|vehicle orders|rolling stock tender|cabinet order|instrument sale|repair fee
power tariffs|water tariffs|sewerage charges|collection contract|remediation contract|construction milestone billing|infrastructure tender|installation fee|garage bill|dealer margin|retail margin|rail fares|ferry fares|air fares|storage charges|per parcel fee|room nights|catering per guest
publishing royalties|production commission|airtime sponsorship|service subscription|software project|hosting fees|banking fees|insurance premiums|adjustment fee|agency commission|professional fee|consulting retainer|architectural fee|research grant|campaign fee|design fee|practice fees
equipment hire|placement fees|tour packages|guard contracts|landscape maintenance|administrative outsourcing or exhibition fee|public budget|tuition or public funding|care reimbursement|residential fees|grant or service contract|performance fee|admissions or subsidy|regulated gaming proceeds|facility hire|dues|repair fees|appointment fees|domestic wages|own use without sale|member contributions""".replace('\n','|').split('|')
assert len(models)==len(notes)
groups=collections.defaultdict(list)
for r in read('global-industry-taxonomy'):
    if r['level']=='group':groups[r['parent']].append(r['activity_scope'])
doc="""# Division evidence and detailed application decisions

[Division screen](divisions.md) · [Evidence rows](../23-datasets/industry-specific-evidence-register.csv) · [Application rows](../23-datasets/detailed-industry-applications.csv) · [Family links](../23-datasets/application-family-relationships.csv)

## Evidence boundary

The source archives were collected on 21 December 2026. The synthesis was completed on 22 December. Each case separates occupational evidence, industry activity and a proposed buyer decision. Use the class screen for remaining class differences. These purposively selected workflows do not represent a division or measure problem prevalence.

* **ON30** · [National Center for O*NET Development, O*NET® 30.0 Database](https://www.onetcenter.org/db_releases.html), August 2025, [local archive](../24-evidence/onet.zip). Occupation Data, Task Statements, Technology Skills and Work Context. Used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O*NET® is a trademark of USDOL/ETA. Selected, joined and annotated here. The occupational task is documented. The class association is analytical and may describe a downstream user. Task selection favors lexical overlap and core tasks with manual overrides. A technology example prioritized as in demand illustrates a digital alternative. Its adoption rate is unknown. Daily time pressure is category 5 of the CXP scale with suppressed rows excluded. Read the sample size and vintage before using it as a worker constraint. It cannot establish the cause of delay.
* **CBP22** · [US Census Bureau, 2022 County Business Patterns national file](https://www2.census.gov/programs-surveys/cbp/datasets/2022/cbp22us.zip), [local archive](../24-evidence/cbp22.zip). National legal-form total per selected NAICS code, joined using US1. A whole correspondence is preferred, then lower code order with explicit overrides for rail production, insurance and sports. No collections-agency proxy for general government. A star flags partial coverage. The employer count and payroll belong to the proxy industry alone. Never sum repeated proxies or attribute a whole industry's payroll to the proposed task. Retain original noise flags. Public, own-account and household work can be absent. These administrative estimates and occupational observations are independent contextual inputs with high confidence in extracted values and low transfer confidence.
* **Judgments** · [Case inputs](../24-evidence/application-judgments.txt) contain the selected class, occupational prefix, family, participants, payer, action, content role, target, fee basis, objection and proposed problem. Buyer models are illustrative. Each target is an unresolved potential customer problem. Objections are plausible constraints, not measured failure rates. Compare the cost of production, updates and staff assistance with avoided mistakes. No specific organization has verified the problem, committed a purchase or shown immersion necessary in these rows. See [commercial review](../28-final-reports/commercial-evidence-and-demand-gaps.md) for neighboring evidence. Named competing routes are leads for Phase 03, with exact workflow parity open.
* **Transfer** · GXUSA and GXIND in the [geography table](../23-datasets/geographic-evidence-expansion.csv) show about 94% and 60% internet use in 2023 respectively. For India retain a printable or assisted path for site reviews, compressed offline copies for teaching and telephone fallback for transactions. Test local language, access, wages and buyer authority separately. These national averages cannot describe individual businesses. Reproduce with `python3 -B 26-scripts-and-validation/industry-evidence.py` after generating the base tables.
"""
for (div,d),model in zip(divisions.items(),models):
    assert groups[div]
    doc+=f"""
## {div} · {d['scope']}

**Activities** · {' · '.join(groups[div])}

**Economic setting** · {model}. {d['decision']}. {d['countercase']}.

"""+'\n'.join(notes[div])
Path('04-industry-investigations/industry-evidence.md').write_text(doc)
print(len(notes),'divisions',len(evidence),'cases',len(set(r[2] for r in apps)),'classes',sum(x[15]!='OPEN' for x in evidence),'CBP matches',sum(x[12]!='OPEN' for x in evidence),'pressure metrics',len(set(x[3] for x in evidence)),'occupations')
