"""Targeted offline checks only. Run python3 -B verify.py from Phase 05."""
import csv, math, re, collections
from urllib.parse import unquote, urlparse
from pathlib import Path
import model
P=Path(__file__).resolve().parent
R=P.parent
def rows(p):
    with p.open(newline='') as f:
        h,*body=csv.reader(f,strict=True)
    assert body and len(set(h))==len(h),p
    assert all(len(r)==len(h) for r in body),p
    return [dict(zip(h,r)) for r in body]
def unique(rs,key):
    index={r[key]:r for r in rs}
    assert len(index)==len(rs),key
    return index
def check(a,b):
    assert math.isclose(float(a),float(b),abs_tol=.001),(a,b)
def prior(pattern):
    return rows(next(R.glob(pattern)))
data={p.stem:rows(p) for p in model.D.glob('*.csv')}
for name,records in data.items():
    assert all(v.strip() for r in records for v in r.values()),name
    assert len(set(tuple(r.values()) for r in records))==len(records),name
    if 'id' in records[0]:unique(records,'id')
sources=unique([r for k,v in data.items() if k.startswith('sources-') for r in v],'id')
assert len(unique(list(sources.values()),'url'))==55
assert all(urlparse(r['url']).scheme=='https' and 'grounding-api' not in r['url'] and r['accessed']=='2026-12-23' for r in sources.values())
wx=unique(prior('02-*/23-*/employment-economics-register.csv'),'id')
gx=unique(prior('02-*/23-*/geographic-evidence-expansion.csv'),'id')
tasks=unique(prior('04-*/28-*/application-demand-assessment.csv'),'case_id')
older=unique([r for p in [*R.glob('03-*/04-*/sources-*.csv'),*R.glob('03-*/30-*/references.csv')] for r in rows(p)],'id')
cases=set()
for k,rs in data.items():
    for r in rs:
        for field in ['case_id','phase04','phase04_task_anchor']:
            if field in r:
                assert r[field] in tasks,r
                cases.add(r[field])
        for field in ['path','worker_path']:
            if field in r:assert r[field] in wx
        if 'phase03_comparator' in r:assert r['phase03_comparator'] in older
        for field in ['sources','benchmark']:
            if field in r:
                assert set(r[field].split())<=set(sources)|{'OPEN'},(k,r)
                if field=='sources' and r[field]=='OPEN':assert r['id']=='JOB21'
assert len(cases)==36
for a in data['access']:
    g=gx[a['phase02_gx']]
    for field,source,places in zip(list(a)[3:6],['internet_pct','fixed_per100','gdp_ppp_per_capita_current_international_dollars'],[2,2,0]):
        check(a[field],round(float(g[source]),places))
old=unique(prior('04-*/28-*/source-evidence-register.csv'),'source_id')
corr=unique(prior('04-*/29-*/provenance-corrections.csv'),'source_id')
assert set(old)==set(corr) and len(old)==655
links=[v for k,v in corr.items() if 'grounding-api-redirect' in old[k]['url']]
assert len(links)==630 and collections.Counter(r['redirect_http'] for r in links)=={'302':600,'404':30}
assert len({x['destination_url'] for x in links if x['redirect_http']=='302'})==591
assert sum(r['status']=='Unresolved' for r in links)==28
for k,r in corr.items():
    other=r['same_destination_as']
    if other!='NONE':assert corr[other]['destination_url']==r['destination_url']
    if r['status'].startswith('Prior review '):assert r['status'].split()[-1] in older
assert corr['P04-SRC-619']['status']==corr['P04-SRC-131']['status']=='Withhold'
trades=data['transactions']
assert len(trades)==72 and len(data['worker_income'])==42 and len(data['support_bridge'])==12
for r in trades:
    x={k:float(v) for k,v in r.items() if k not in ('model','scenario','merchant_min_orders','platform_min_orders','min_fee_per_order','max_fee_per_order')}
    check(x['gtv'],x['orders']*x['customer_per_order'])
    check(x['customer_net'],x['gtv']-x['refunds'])
    check(x['customer_net'],x['merchant_after_platform']+x['platform_revenue'])
    check(x['merchant_after_platform'],sum(x[k] for k in 'worker_gross creator_gross fulfilment other_content merchant_result merchant_fixed'.split()))
    check(x['platform_revenue'],sum(x[k] for k in 'processor fraud_loss infrastructure support_moderation platform_result platform_fixed'.split()))
    check(x['joint_surplus'],x['merchant_result']+x['platform_result'])
    if r['scenario']=='middle':assert x['platform_result']<0
for r in data['worker_income']:
    x={k:float(v) for k,v in r.items() if k not in ['structure','path','scenario','benchmark']}
    check(x['gross'],sum(x[k] for k in 'fee fx disputes equipment connection training_cost acquisition reserve net'.split()))
    check(x['all_hours'],sum(x[k] for k in x if k.endswith('_h')))
    check(x['net_hourly'],x['net']/x['all_hours'])
    if r['scenario']=='zero' and 'payroll' not in r['structure']:assert x['gross']==0 and x['net']<0
for x in data['support_bridge']:
    if x['resolutions']=='80':
        check(x['both_sides_residual'],{'1':-110.3795,'0.5':85.3477,'2':-501.8341}[x['search_wait_factor']])
for fname,generated in [('transactions',[model.case(r,k) for r in data['cases'] for k in model.conditions]),
                        ('worker_income',[model.worker(r,k) for r in data['work_inputs'] for k in model.workstates])]:
    for x,y in zip(data[fname],generated):
        for k,v in y.items():assert str(round(v,4) if isinstance(v,float) else v)==x[k],(fname,k)
assert len(re.findall(r'^\d+\. \*\*', (P/'phase-05-consolidated-findings.md').read_text(),re.M))==17
docs=list(P.glob('*.md'))
for p in docs:
    for code in re.findall(r'\b(?:[EJP]\d{2}|DAX\d{3})\b',p.read_text()):
        assert code in sources or code in tasks,(p,code)
for pat in ['README.md','00-*/research-roadmap.md','00-*/research-status.md','02-*/README.md','03-*/README.md','04-*/README.md','04-*/29-*/source-verification-notes.md','04-*/33-*/phase-04-completion-report.md','04-*/33-*/phase-04-research-coverage-audit.md']:
    docs.append(next(R.glob(pat)))
docs.append(R.parent/'README.md')
total=0
for p in docs:
    for s in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if s.startswith(('https:','http:','#','mailto:')):continue
        assert (p.parent/unquote(s.split('#')[0])).exists(),(p,s)
        total+=1
assert 'NOT STARTED' in next(R.glob('06-*/README.md')).read_text()
print('Validated',len(sources),'sources,',len(cases),'distinct DAX tasks,',len(data),'tables,',total,'local links')
print('Provenance overlay, prior keys, worker net, settlement, sensitivity and support bridge checks passed.')

