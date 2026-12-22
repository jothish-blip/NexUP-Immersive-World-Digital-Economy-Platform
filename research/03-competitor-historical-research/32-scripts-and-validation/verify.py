"""Offline validation, crosswalk, and deterministic atlas. Run from Phase 03."""
import csv, re, collections, datetime
from pathlib import Path as P
D=P('29-datasets')
E=P('30-evidence')
C=P('04-case-studies')
def table(p):
 with p.open(newline='') as f:
  h,*r=csv.reader(f,strict=True)
 assert len(set(h))==len(h) and len(r)==len(set(map(tuple,r))) and r,p
 for x in r:assert len(x)==len(h) and (p.name=='landing.csv' or all(i.strip() for i in x)),(p,x)
 return [dict(zip(h,x)) for x in r]
def lines(i):return (E/f'brief-{i}.txt').read_text().splitlines()
def unique(rows,k):
 out={x[k]:x for x in rows}
 assert len(rows)==len(out),k
 return out
def count(rows,k):return dict(sorted(collections.Counter(x[k] for x in rows).items()))
data={p.stem:table(p) for p in sorted(D.glob('*.csv'))}
u=unique(data['universe'],'candidate')
name={k:v['name'] for k,v in u.items()}
src=[E/'references.csv',*sorted(C.glob('sources-*.csv'))]
a=[x for f in src for x in table(f)]
byid=unique(a,'id')
unique(a,'url')
for x in a:
 assert x['url'].startswith(('https://','http://')),x['id']
 assert datetime.date.fromisoformat(x['accessed'])<=datetime.date(2026,12,22)
 x['band']=x['confidence'].lower().split()[0]
assert set(count(a,'band'))=={'high','medium','low'}
landing=table(E/'landing.csv')
assert set(unique(landing,'candidate'))==set(u)
ids=set(byid)|set(unique(landing,'id'))
for k,rows in data.items():
 for x in rows:
  for field,valid in [('candidate',u),('candidates',u),('sources',ids)]:
   if field in x:assert set(x[field].split())<=set(valid),(k,x)
  if 'phase' in x:assert all(4<=int(n)<=17 for n in x['phase'].split())
assert len(u)==130 and all(x['evidence']=='Scoped source' for x in u.values())
assert [x['prompt'] for x in data['intake']]==lines(15)
assert len(unique(data['intake'],'number'))==172
assert set(unique(data['specialization'],'candidate'))=={c for c in u if u[c]['tier']=='2'}
assert all('reviewed' in x['basis'] for x in data['specialization'])
q=unique(data['comparisons'],'id')
assert len(q)==23
assert {c for c in u if u[c]['tier']=='1'}<=set(' '.join(x['candidates'] for x in q.values()).split())
p2=next(P('..').glob('02-*'))/'23-datasets'
p2sources=unique(table(p2/'source-evidence-register.csv'),'id')
for x in table(p2/'commercial-purchase-evidence.csv'):assert x['record'] in ids|set(p2sources)
assert set(' '.join(x['founder'] for x in data['novelty']).split())==set(unique(table(next(P('..').glob('01-*/15*/founder-requirements-register.csv'))),'ID'))
assert all(x['class'] in 'ABCDEFGH' for x in data['novelty'])
assert len(lines(39))==40
for f in [*C.glob('*.md'),*P('34-final-reports').glob('*.md'),*P('33-founder-study').glob('*.md')]:
 for code in re.findall(r'\b[WXYZSTPRUVL]\d+[a-z]?\b',f.read_text()):
  assert code in ids,(f,code)
eco=data['economics']
for x in eco:int(x['amount'])
rb={x['measure']:int(x['amount']) for x in eco if x['period']=='FY2025' and x['candidate']=='C19'}
assert rb['Revenue']-rb['Total costs and expenses']==rb['Operating result']
assert rb['Total costs and expenses']-sum(rb[x] for x in ('Cost of revenue','Developer exchange','Infrastructure and trust'))==2394034000
timeline=data['timeline']
assert timeline==sorted(timeline,key=lambda x:x['date'])
links=lambda paths:' · '.join(f'[{p.stem}](../{p})' for p in paths)
views="""universe intake
universe
universe
timeline
timeline architecture
timeline
timeline comparisons
timeline outcomes
universe outcomes
comparisons
comparisons continuity
architecture
architecture
architecture specialization
architecture
comparisons specialization
comparisons exchange
comparisons
comparisons exchange
exchange
economics
economics
comparisons economics
economics
economics
continuity
exchange economics
exchange handoffs
exchange
handoffs
handoffs
handoffs comparisons
handoffs specialization
comparisons networks
conflicts
conflicts
comparisons conflicts
evidence
outcomes
outcomes
outcomes
outcomes
networks
networks
universe comparisons
comparisons
comparisons specialization
comparisons
comparisons architecture
novelty
novelty
novelty
novelty networks
novelty
scenarios
conflicts
evidence
evidence
conflicts continuity
novelty scenarios""".splitlines()
reports=['founder-findings','history','../README','history','history','../04-case-studies/systems','history','history','business-and-participation','systems-and-trade','systems-and-trade','business-and-participation','business-and-participation','business-and-participation','systems-and-trade','systems-and-trade','business-and-participation']+['systems-and-trade']*4+['founder-findings','founder-findings','business-and-participation','business-and-participation','founder-findings','../33-founder-study/guide','../33-founder-study/assessment','audit','completion']
assert len(views)==len(lines(33))==60 and len(reports)==len(lines(38))==30
index=['# Logical views and provenance','All local CSVs use UTF-8 and a header. Import identifiers and dates as text. OPEN or an absent measure means unknown. Candidate C numbers join universe. Sources are space-separated keys in the partitions below. L numbers reference the discovery log only. Candidate lists and F requirement lists use spaces. Q numbers identify comparisons. Timeline rows use date, organization and event together. Financial records use candidate, reporting scope, period and measure. Other observation tables use their complete row where the subject repeats. Phase numbers are future questions only.','## Source register','Union these partitions by id. Published is a date, period or explicit unknown. Accessed records review date. Confidence is limited to the stated claim. Filter by verification and limitations before reuse. Refresh changing availability, terms and withdrawal policies before reliance. The [landing log](../30-evidence/landing.csv) preserves attempts, including failed or unrelated redirects. It has no evidentiary priority over reviewed sources.',links(src),'## Data views','The brief labels below map to shared tables. In comparisons use world_social for NexWorld, engine_creation for NexEngine, housing_state for NexHousing and nodes_trust for NexNodes. In timeline use formation events for founding. For funding, filter measure to Financing. For monetary comparisons preserve scope, period, basis and unit. Filter outcomes by classification. Read sources and cases for qualifiers.']
for i,(label,names) in enumerate(zip(lines(33),views),1):
 for n in names.split():assert n in data or n=='evidence'
 index.append(f'{i}. '+label+' → '+('Source register above' if names=='evidence' else ' · '.join(f'[{n}]({n}.csv)' for n in names.split())))
index+=['## Report crosswalk','Read the case material alongside each cross-cutting report. The [main page](../README.md) links every case.']
for i,(label,n) in enumerate(zip(lines(38),reports),1):index.append(f'{i}. [{label}](../34-final-reports/{n}.md)')
(D/'index.md').write_text('\n\n'.join(index)+'\n')
panels=[]
def panel(key,fields,caption='',rows=None):
 rows=data[key] if rows is None else rows
 fs=fields.split()
 assert rows
 def fmt(x,k):
  v=x[k].replace('|','/').replace('\n',' ')
  return name.get(v,v) if k=='candidate' else v
 body=[' | '.join(fs).replace('_',' '),' | '.join(['---']*len(fs))]+[' | '.join(fmt(x,k) for k in fs) for x in rows]
 panels.append(f'[Source](../29-datasets/{key}.csv) · {caption}\n\n'+'\n'.join('| '+x+' |' for x in body))
def bars(values,caption):
 assert min(values.values())>=0 and max(values.values())>0
 panels.append(caption+'\n\n~~~text\n'+'\n'.join(f'{k:<26} '+('█'*round(v*30/max(values.values())))+f' {v:,}' for k,v in values.items())+'\n~~~')
panel('timeline','date organization event sources','Milestones include announcements.')
panel('timeline','date organization implication','Selected transitions.',[x for x in timeline if x['sources'].split()[0] in 'S32 S20 S19 W01 W46 W03 T04 W18'.split()])
bars(count(data['universe'],'tier'),'Universe · research units per depth tier')
bars(count(data['universe'],'category'),'Universe · primary class, A direct to H future. See README.')
panel('timeline','date organization event sources','Formation and venture origins only.',[x for x in timeline if x['sources'] in ('W20','W41','X01','X14','S17','S14 S15') and x['date'] in ('1999','2004','2011','2012','2013','2014')])
panel('timeline','organization date event limit','Selected product families.',sorted((x for x in timeline if any(w in x['organization'] for w in ('Roblox','Microsoft','Epic','Labster'))),key=lambda x:x['organization']))
panel('economics','period scope unit amount basis','Financing events only. Read currencies separately.',sorted([x for x in eco if x['measure']=='Financing'],key=lambda x:x['period']))
bars({x['scope']+' '+x['period']:int(x['amount']) for x in eco if x['measure']=='Revenue' and x['basis']=='Consolidated'},'Economics · recognized consolidated USD. Neither platform audience nor comparable product sales.')
panel('economics','scope period measure amount unit basis','Definitions differ. No ranking.',[x for x in eco if x['unit']!='USD' and x['unit'] not in ('EUR','KRW')])
panel('continuity','candidate observable retention_gap','Why audience metrics cannot establish return.')
panel('exchange','candidate recipient condition risk','Costs borne after participation.')
panel('exchange','candidate rate_or_price sources','Rates use different bases.')
panel('exchange','payer candidate recipient','Read left to right. Transfers may be conditional.')
panel('architecture','candidate structure state','Object that must survive.')
panel('architecture','candidate documented_boundary access','Limits are specific to the documented activity.')
panel('networks','starter beneficiary feedback_hypothesis negative_loop','Supply → beneficiary → possible feedback and reversal.')
panel('networks','candidate cold_start test','First useful action → test.')
panel('outcomes','candidate classification mechanism other_explanation','Event-level evidence.')
panel('outcomes','event candidate classification sources','Published schedules included, ordered by date.',sorted([x for x in data['outcomes'] if x['classification'] in ('Closure notice','Retirement','Retirement notice','Support ended')],key=lambda x:x['event']))
panel('comparisons','route housing_state burden_or_rejection','Control and continuity risk.')
panel('handoffs','case provider_record_needed failure recovery_to_test','Controls are proposed.')
panel('comparisons','route world_social engine_creation housing_state nodes_trust','W / E / H / N functional analogues. Some are requirements to test.')
panel('novelty','capability class increment_to_test copy_risk','Letter is a judgment, never a score.')
panel('scenarios','actor change leading_signal phase','Conditional possibilities.')
bars(count(a,'band'),'Source register · confidence for scoped claims, first word normalized. No market-confidence inference.')
assert len(panels)==len(lines(35))==25
P('31-diagrams-and-charts/atlas.md').write_text('# Evidence atlas\n\n[Data guide](../29-datasets/index.md) · Bars normalized to each panel maximum. Exact labels govern. Tables are comparison matrices.\n\n'+'\n\n'.join(f'## {i:02} · {title}\n\n{body}' for i,(title,body) in enumerate(zip(lines(35),panels),1))+'\n')
print('Data', {k:len(v) for k,v in data.items()})
print('Register',len(a),'confidence',count(a,'band'),'dates',count(a,'accessed'))
print('Primary',count(data['universe'],'category'),'tiers',count(data['universe'],'tier'),'dispositions',count(data['intake'],'disposition'))
print('Outcomes',count(data['outcomes'],'classification'),'regional',count(data['universe'],'regional_search'))
print('CSV',len(list(P().rglob('*.csv'))),'Markdown',len(list(P().rglob('*.md'))),'visuals',len(panels))

external='X10 Z179 Z40 Z50 W44 W17 W38 W24 W23 Y04 Y08 S10 S22 S15 S24'.split()
assert set(external)<=set(byid)
print('Selected external reporting, regulatory and independent study records',len(external))
print('Operation open',sum(r['status']=='Current operation OPEN' for r in u.values()))
for r in u.values():
 v=byid[r['sources']]
 assert (r['checked'],r['source_period'],r['public_record'])==(v['accessed'],v['published'],v['claim'])
answers=P('34-final-reports/founder-findings.md').read_text()
assert re.findall(r'^## [0-9]+\. (.+)$',answers,re.M)==lines(39)
for row in data['intake']:
 assert row['candidate'] in u
assert len(set(row['candidate'] for row in data['intake'] if row['disposition']=='Individual'))==116
assert sum(r['evidence'] in ('Named deployment','Reported deployment') for r in data['handoffs'])==5
assert len(list(C.glob('*.md')))==11
assert sum(int(r['prior_major']!=r['reviewed_major']) for r in table(p2/'occupation-classification-corrections.csv'))==15
assert sum(r['internet_pct']!='OPEN' for r in table(p2/'geographic-evidence-expansion.csv'))==180
print('Answer sequence, disclosure dates, source joins and corrective counts checked')
assert sum(x['unit'] in ('USD','EUR','KRW') for x in eco)==30
assert len(a)==213 and len(timeline)==67
assert len(list(P().rglob('*.csv')))==26
assert sum(r['status']=='Current operation OPEN' for r in u.values())==99
assert count(a,'band')=={'high':65,'medium':144,'low':4}
assert count(data['intake'],'disposition')=={'Alias':6,'Category lead only':50,'Individual':116}
