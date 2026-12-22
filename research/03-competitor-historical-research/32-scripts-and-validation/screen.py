"""Reconcile the founder's list with unique research units, preserving unknowns."""
import csv
from pathlib import Path as P
E=P('30-evidence')
D=P('29-datasets')
def write(name,fields,rows):
 with (D/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(fields.split())
  w.writerows(rows)
brief=(E/'brief-15.txt').read_text().splitlines()
extra=dict(zip([173,174,175,177,179,180,181,182,183,184,186,187,188,189],'Cluster|VIVERSE|Rove|VIRNECT|Ready Player Me|Frame|Preply|Calendly|Fab|Meshy|Immersive Labz|Metadome|GMetri|8i'.split('|')))
alias={44:1,61:12,66:62,99:20,100:22,166:4}
examples={8:173,18:174,28:183,34:30,35:6,41:38,45:42,46:19,47:43,54:52,64:180,72:186,73:67,74:69,80:76,81:75,82:79,83:140,84:19,92:85,93:90,104:101,112:184,113:183,117:12,118:56,119:114,120:129,125:181,126:142,127:121,132:91,133:79,134:182,135:122,145:138,151:147,152:148,153:146,157:186,158:188,159:187,160:154,161:177,167:1,168:1,169:67,170:55,171:11,172:165}
pages={r['candidate']:r for r in csv.DictReader(open(E/'landing.csv'))}
profiles={14:'T01',57:'T02',179:'Z179',91:'S43',1:'W01',9:'W05',10:'W18',11:'W38',15:'S23',19:'W03',20:'W03',21:'W09',22:'W53',23:'W11',29:'W48',30:'W14',39:'W23',48:'S01',49:'X02',55:'S04',56:'S04',62:'S36',65:'X07',75:'X10',78:'W26',85:'S05',94:'S29',95:'S31',96:'S30',122:'S16',129:'X15',154:'S14',162:'S21',163:'S22',165:'S19'}
status={14:'Sunset scheduled 2023',57:'Retirement scheduled 2026',179:'Shutdown scheduled 2026',10:'Closure scheduled 2026-06-01',11:'VR plan revised March 2026',15:'Hosted support ended 2024',55:'Retired 2025',56:'Events GA 2025',75:'Historical brand work',162:'Year-end 2008 closure announced',163:'2015 shutdown announced',165:'Historical experiment'}
rows=[]
for line in (E/'scope.txt').read_text().splitlines():
 n,ct,host,org,why=line.split(' ',4)
 i=int(n)
 c='C'+n
 name=brief[i-1].rstrip('.') if i<=172 else extra[i]
 match=pages[c]['verification']=='Page only' and i not in (10,15,16,40,49,55,56,57,62,70,116,121,122,123,143,149,150,156,163,184)
 evidence='Scoped source' if i in profiles else 'Page lead' if match else 'Unresolved'
 region='India' if i in (154,155,156,186,187,188) else {173:'Japan',174:'Taiwan',177:'South Korea'}.get(i,'Outside regional subset')
 rows.append([c,name,org.replace('_',' '),ct[0],ct[1],why,region,status.get(i,'Current operation OPEN'),evidence,profiles.get(i,'L'+n)])
write('intake','number prompt candidate disposition',[[i,s,'C'+str(alias.get(i,examples.get(i,i))),'Alias' if i in alias else 'Category lead only' if i in examples else 'Individual'] for i,s in enumerate(brief,1)])
assert len(set(r[0] for r in rows))==len(rows)==130 and len(brief)==172
print('Intake',len(brief),'unique units',len(rows),'additional',len(extra))
def load(path):
 with path.open() as f:return list(csv.DictReader(f))
supplement={}
for label in ('enterprise','extra','tools','substitutes'):
 path=P('04-case-studies')/('sources-'+label+'.csv')
 if path.exists():
  for r in load(path):supplement[r['subject']]=r
spec=load(D/'specialization.csv')
for r in spec:
 v=supplement.get(r['candidate'])
 if v:
  r['sources']='L'+r['candidate'][1:]+' '+v['id']
  r['basis']='Source reviewed within scope'
  r['incumbent_route']=v['claim']
write('specialization',' '.join(spec[0]),[r.values() for r in spec])
records={r['candidate']:r['sources'].split()[-1] for r in spec}
records.update({k:v['id'] for k,v in supplement.items()})
status.update({1:'Published November 2026 fee schedule',9:'World persistence documentation reviewed',19:'Operations documented FY2025',21:'Creator programme page reviewed',22:'Editor documentation reviewed',23:'Realms terms reviewed',29:'July 2026 update reported',30:'Server documentation reviewed',39:'Studio payment guidance reviewed',48:'Foundation documentation reviewed',49:'Game Maker documentation reviewed',65:'Institutional offer reviewed',85:'2025 customer rollout reported',122:'Operations documented FY2025',129:'2024 partner portfolio reported',154:'Institutional offering reviewed',40:'Shutdown scheduled 2008',71:'Capabilities and team acquisition announced 2024',26:'Support policy changed',75:'Acquisition agreement announced 2025'})
for r in rows:
 c=r[0]
 if c in records and not records[c].startswith('L'):
  r[-2:]=['Scoped source',records[c]]
 r[7]=status.get(int(c[1:]),r[7])
 if c=='C75':r[-1]='X12'
 if c=='C1':r[-1]='W02'
 if c=='C29':r[-1]='W22'
 if c=='C39':r[-1]='W15'
 if c=='C85':r[-1]='S07'
 if c=='C23':r[-1]='W12'
 if c=='C57':r[-1]='T02'
# Attach the published basis for each status to the primary screen.
refs={x['id']:x for p in [E/'references.csv',*P('04-case-studies').glob('sources-*.csv')] for x in load(p)}
for row in rows:
 v=refs[row[-1]]
 row.extend([v['accessed'],v['published'],v['claim']])
write('universe','candidate name organization_lead category tier reason regional_search status evidence sources checked source_period public_record',rows)
