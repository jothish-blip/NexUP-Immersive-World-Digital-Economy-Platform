"""Run after analyze.py, from the Phase 02 root. No network access."""
from pathlib import Path as P
import csv,collections,re,hashlib,json
D=P('23-datasets')
def read(p):
 with p.open(newline='') as f:
  r=list(csv.reader(f,strict=True))
 assert len(set(r[0]))==len(r[0]) and all(len(x)==len(r[0]) for x in r),p
 assert len(set(tuple(x) for x in r[1:]))==len(r)-1,p
 return r[0],r[1:]
t={p.stem:read(p) for p in sorted(D.glob('*.csv'))}
def get(n):return t[next(x for x in t if x.startswith(n))][1]
def count(n,i):return collections.Counter(r[i] for r in get(n))
taxonomy=get('global-ind')
assert count('global-ind',5)==dict(section=21,division=88,group=238,**{'class':419})
codes={r[0] for r in taxonomy}
assert all(r[4] in codes|{'ROOT'} for r in taxonomy)
screen=get('industry-class-s')
assert {r[0] for r in screen}=={r[0] for r in taxonomy if r[5]=='class'} and len(screen)==419
assert len(get('industry-division'))==88
allids=set()
for n,(h,rs) in t.items():
 if h[0]=='id':
  for r in rs:
   assert r[0] not in allids,(n,r[0])
   allids.add(r[0])
for n,(h,rs) in t.items():
 for r in rs:
  for k,v in zip(h,r):
   if k in ('application','applications','source','industry','workflow','occupation','comparison_route','parent','positive_lead'):
    if (k,n) in [('workflow','enterprise-institutional-opportunities'),('occupation','global-occupation-taxonomy'),('application','immersive-application-register')]:continue
    assert set(v.split())<=allids|{'OPEN','ROOT'},(n,k,v)
assert set(r[0] for r in get('application-ind'))==set(r[0] for r in get('immersive'))
for n in ['technical','preliminary','willing','immersion','nexworld','nexengine','nexhousing','nexnodes','existing-alt','negative','research-fresh']:
 assert {r[0] for r in get(n)}=={r[0] for r in get('immersive')} and len(get(n))==17
assert len(get('future-phase'))==24
print(len(t),'tables',len(allids),'unique named IDs')
chart=[]
def bars(title,method,c):
 peak=max(c.values())
 chart.append('## '+title+'\n\n'+method+'\n\n```text\n'+'\n'.join(f'{k:35} {v:4}  '+('█'*max(1,round(24*v/peak)) if v else '') for k,v in c.items())+'\n```')
def arrows(title,method,rr):
 chart.append('## '+title+'\n\n'+method+'\n\n'+'\n'.join('- '+' → '.join(x) for x in rr))
bars('01 · ISIC hierarchy','Rows by level, from broad activity to class.',count('global-ind',5))
bars('02 · Coverage','Reviewed units. Denominators are 766, 419, 88, 17 and 8 respectively.',dict(Inventory=len(taxonomy),Screen=len(screen),Divisions=len(get('industry-division')),Applications=len(get('immersion')),Capabilities=len(get('cross-ind'))))
bars('03 · Class links per application','Count distinct mapped class rows. 34 open cases are outside this chart.',count('application-ind',0))
arrows('04 · Occupational role','Illustrative role to application and ISCO family.',[[r[2],r[0],r[1]] for r in get('application-occ')])
bars('05 · Activities','Human objectives by comparison route.',count('human-',2))
bars('06 · Models','Business model examples by comparison route.',count('business-model',2))
bars('07 · Immersion','A through G include zero observations.',{k:count('immersion',5)[k] for k in 'ABCDEFG'})
bars('08 · Industry evidence confidence','Class-level confidence in incremental value.',count('industry-class-s',5))
arrows('09 · Exchange','Model to proposed payer relationship to income basis.',[[r[1],r[4],r[5]] for r in get('business-model')])
arrows('10 · Fulfilment','Intent through provider to proof. A failure takes the final route.',[[r[1],r[4],r[6],'if missing, '+r[7]] for r in get('real-world')])
arrows('11 · Creation','Source to authoring task and maintenance trigger.',[[r[3],r[2],r[4]] for r in get('creator-')])
arrows('12 · Compensation','Possible payer to role, verification and proposed pay basis.',[[r[5],r[1],r[6],r[7]] for r in get('employment-income')])
bars('13 · Spaces','Proposed environments by grant.',count('virtual-',4))
arrows('14 · System matrix','Each row lists only candidate responsibilities. W world, E creation, H property, N operations.',[[r[0],r[1],r[8]] for r in get('immersive')])
bars('15 · Reuse','Distinct class links per capability. Overlap is intentional.',{r[1]:int(r[3]) for r in get('cross-ind')})
bars('16 · Geography','World Bank internet users as percent of population in 2023. Rounded for display. One sample per region.',{r[2]:round(float(r[4])) for r in get('country-') if r[3]=='2023' and r[4]!='OPEN'})
bars('17 · Positive and adverse screens','Distribution of preliminary class assessments, separate from proof of payment.',count('industry-class-s',1))
bars('18 · Spending evidence','Highest recorded level per application.',{str(i):count('willing',1)[str(i)] for i in range(6)})
bars('19 · Gaps','Application-level commercial uncertainty.',count('preliminary',8))
arrows('20 · Research dependencies','Gaps to assigned review and evidence test.',[[r[1],'Phase '+r[2],r[3]] for r in get('research-gap')])
assert len(chart)==20
p=P('25-diagrams-and-charts');p.mkdir(exist_ok=True)
(p/'atlas.md').write_text('# Evidence atlas\n\n[Discovery index](../README.md) · [Data](../23-datasets/dictionary.md)\n\nBars use 24 cells at each panel maximum. Numbers govern. Arrows show sequence or association as captioned. No count measures demand.\n\n'+'\n\n'.join(chart)+'\n')
dic="""# Relational guide

[Discovery index](../README.md) · [Sources](source-evidence-register.csv)

Import all fields as UTF-8 text to preserve leading zeros. The first field is the key unless otherwise specified. Application-industry and application-occupation use the first two columns. All IDs are case sensitive. IS prefixes denote ISIC Rev. 4 nodes including leading zeros. Parent ROOT terminates hierarchy. Industry, workflow, application, occupation and requirement point to the inventory, workflow register, application register, occupation taxonomy and Phase 01 F register respectively. Space-separated lists in applications or source fields represent multiple links. Country sample is ISO alpha-3 and joins country_code. Each year is a separate observation. Source IDs point to the evidence register. OPEN means unresolved. OUTSIDE marks indicators outside the 2020 collection. For the country table mobile_per100, services_gdp_pct, labor_participation_15plus_pct and fixed_per100 join WDI1, WDI2, WDI3 and WDI4 respectively. The source WB is for internet reach. Whole denotes absence of a partial marker in the Census correspondence. Nonapplicable subsystems are Omit. All narrative comparisons are hypotheses except source facts.

Fields use their header meanings in the entity's context. ID is a stable row key. Code and edition denote the original classification. Counts and level numbers are nonnegative integers, country observations decimal percentages, dates ISO or stated reference periods, and other descriptive fields free text. Low means analytical inference without outcome validation. Medium means supported within a scoped observation only. For WTP levels, technology codes and commercial ratings see [method](../01-methodology/method.md). Q1 through Q6 are three-dimensional necessity, co-presence, return, simultaneous response, realism and manipulation in order. Y signals relevant, S situational and N unnecessary. Q7–10 record comparator, target, burden and reason. Comparison routes are the closest test, including negative controls. No indication of demand is implicit.

Refresh official inputs only after version and license review. Keep source codes intact, inspect changed relationships before updating mappings, preserve assigned identifiers by appending new cases and never sorting source arrays in place. Run inventory, analysis and validation from the phase root. Revisit contrasting evidence before regrading. Never carry a payment level to a new buyer without evidence.

| Table | Rows | Ordered fields |
|---|---:|---|
"""
for n,(h,r) in t.items():dic+=f'| [{n}]({n}.csv) | {len(r)} | '+', '.join(h)+' |\n'
(D/'dictionary.md').write_text(dic)
print('Verdicts',count('immersion',5),'Payment',count('willing',1),'Screen',count('industry-class-s',1))
print('Crosswalk',len(get('industry-classification-c')),len(set(x[1] for x in get('industry-classification-c'))),len(set(x[4] for x in get('industry-classification-c'))))
print('Sources',len(get('source-')),len(chart),'charts')
import os
from urllib.parse import unquote
for f in P('24-evidence').glob('*.json'):json.loads(f.read_text())
assert len(screen)==len(set(r[-1] for r in screen))
assert len(get('industry-classification-c'))==1655
assert len(get('industry-subsector'))==419
assert len(get('application-ind'))+sum(r[4]=='OPEN' for r in screen)==419
assert {tuple((a,c)) for c,k,t,z,a,*_ in screen if a!='OPEN'}=={tuple(r[:2]) for r in get('application-ind')}
assert len(get('global-occ'))==10
assert {r[0] for r in get('future-phase')}=={r[0] for r in read(next(P('..').glob('01-*/15-datasets/founder-requirements-register.csv')))[1]}
assert len({r[1] for r in get('country-')})==17
assert len(get('technical')[0])==20
assert all(set(r[1:])<=set('EBONU') for r in get('technical'))
assert all(len(r[1])==6 and set(r[1])<=set('YSN') for r in get('immersion'))
assert all(r[1] in '0123' for r in get('willing'))
assert all(r[7] in allids|{'OPEN'} for r in get('willing'))
assert all(r[-1] in allids|{'OPEN'} for r in get('employment-income'))
assert all(set(r[2].split())<=allids for r in get('cross-ind'))
assert {r[2] for r in get('geographic-coverage')}=={r[1] for r in get('country-')}
assert len(P('24-evidence/brief-coverage.txt').read_text().splitlines())==108
assert len(re.findall('^## IS[0-9]{2} ',P('04-industry-investigations/divisions.md').read_text(),re.M))==88
assert len(list(P('28-final-reports').glob('*.md')))==17
refs=0
for f in P('../..').rglob('*.md'):
 if '.git' in f.parts:continue
 for target in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if target.startswith(('https:','http:','mailto:','#')):continue
  assert (f.parent/unquote(target.split('#')[0])).exists(),(f,target)
  refs+=1
for i in range(4,20):assert 'NOT STARTED' in next(P('..').glob(f'{i:02}-*/README.md')).read_text()
assert P('../../learning/progress-tracker.md').read_text().count('| NOT STARTED |')==15
print('Resolved links',refs,'Phase documents',len(list(P('.').rglob('*.md'))))

assert len(t)==55
assert len(get('detailed'))==len(get('industry-specific'))==len(get('application-family'))==95
assert len(set(r[1] for r in get('detailed')))==88 and len(set(r[2] for r in get('detailed')))==91
assert {r[0] for r in get('application-family')}=={r[0] for r in get('detailed')}
assert {(r[0],r[1],r[2]) for r in get('industry-specific')}=={(r[24],r[1],r[2]) for r in get('detailed')}
assert {r[1] for r in get('application-family')}=={r[0] for r in get('immersive')}
assert len(get('occupation-class'))==45 and count('occupation-class',4)['OPEN']==4
assert len(get('employment-eco'))==28 and len(get('geographic-evidence'))==217
for x in ['ecosystem-c','cross-industry-n','ecosystem-v']:
 assert {r[0] for r in get(x)}=={'H'+str(i) for i in range(1,11)}
assert len(get('commercial-p'))==16
