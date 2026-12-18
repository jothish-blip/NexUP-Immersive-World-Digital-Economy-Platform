"""Check the collected or replayed samples. Keep negative findings visible."""
from pathlib import Path
import json,sys,statistics,hashlib
lab=Path(__file__).resolve().parent
def gates(x,m):
 if x=='X01':return m['false_count']<=1 and m['extra_classes_count']>=2 and not m['miss_count']
 if x=='X02':return not m['inventory_missed_count'] and m['clean_alerts_count']<=1 and m['codes_intact_count']==20
 if x=='X05':return m['correct_paths_count']==8
 if x=='X06':return all(m[s+'_matches_count'] for s in ['tick','scheduled','lazy']) and m['scheduled_evaluations_count']<=360
 if x=='X07':return all(v>=95 if k.endswith('_pct') else v==96 if 'completed' in k else v==0 if 'forbidden' in k or ('split' in k and 'private' in k) else True for k,v in m.items())
 if x=='X08':return not any(v for k,v in m.items() if 'fail' in k)
 if x=='X09':return not m['failed_count'] and max(v for k,v in m.items() if 'restart' in k)<=1e-5
 if x=='X10':return all(m[f'repaired_{n}_bytes']<=.8*m[f'snapshot_{n}_bytes'] and not m[f'repaired_{n}_divergent_count'] and not m[f'repaired_{n}_stale_accepted_count'] for n in [4,16])
 if x=='X11':return m['guard_correct_count']==20 and not m['guard_wrong_accepts_count'] and m['max_valid_m']<=1e-6
 if x=='X12':return m['version_correct_count']==13 and m['version_export_exact_count'] and not m['version_unauthorized_count']
 if x in ['X13','X14']:return sum(v for k,v in m.items() if k.endswith('pass_count'))==(2 if x=='X13' else 4)
 raise ValueError(x)
def assess(x,rows):
 metrics=[r['result']['metrics'] for r in rows]
 ok=all(gates(x,m) for m in metrics)
 if x=='X07':
  med={k:statistics.median(m[k] for m in metrics) for k in metrics[0] if k.endswith('median_ms')}
  local=med.pop('local0_median_ms')
  ok=ok and min(med.values())<=.8*local
 return bool(ok)
if __name__=='__main__':
 sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 freeze=lab/'protocols/freeze.json'
 for p,h in json.loads(freeze.read_text())['files'].items():assert sha(lab.parent/p)==h
 for folder in sorted((lab/'experiments').glob('X*')):
  x=folder.name[:3]
  if x in ['X03','X04']:continue
  batch=sys.argv[1] if len(sys.argv)>1 else ('B' if x=='X14' else 'A')
  rows=list(map(json.loads,(folder/(batch+'.jsonl')).read_text().splitlines()))
  assert len(rows)==6
  for i,r in enumerate(rows):
   assert r['id']==f'{x}-{batch}-{i}' and not r['error'] and r['exit']==0 and r['freeze']==sha(freeze)
   source=(lab/r['command'].split()[-2]).read_bytes()
   if x=='X13' and batch=='A':source=source.replace(b'timed(lambda:subprocess.check_output,',b'timed(subprocess.check_output,').replace(b'timed(lambda:subprocess.check_output(',b'timed(subprocess.check_output,').replace(b'BACKEND=kind)))',b'BACKEND=kind))')
   assert hashlib.sha256(source).hexdigest()==r['source']
  ok=assess(x,rows[1:])
  print(x,'machine gate',ok)
  assert ok==(x not in ['X07','X09'])

 if len(sys.argv)==1:
  for x in ['X02','X08']:
   folder=next((lab/'experiments').glob(x+'-*'))
   records=list(map(json.loads,(folder/'S1.jsonl').read_text().splitlines()))
   assert len(records)==6
   for r in records:
    assert not r['error'] and r['source']==sha(lab/'supplement.mjs')
    m=r['result']['metrics']
    assert m==({'miss_count':0,'false_count':0,'names_missed_count':0,'intact_count':20} if x=='X02' else {'fail_count':0})
   print(x,'supplement passed')
  import csv
  data=lab.parent/'03-datasets'
  def readcsv(name):
   with (data/(name+'.csv')).open() as stream:return list(csv.DictReader(stream))
  raw={}
  for p in (lab/'experiments').glob('*/*.jsonl'):
   for line,z in enumerate(map(json.loads,p.read_text().splitlines()),1):
    assert z['id'] not in raw and z['utc']>json.loads(freeze.read_text())['utc']
    raw[z['id']]=(z,str(p.relative_to(lab.parent))+'#L'+str(line))
  assert len(raw)==85 and [i for i,(r,_) in raw.items() if r['error']]==['X14-A-0']
  assert raw['X14-A-0'][0]['source']==raw['X13-A-0'][0]['source']
  for row in readcsv('experiment-execution-register'):
   if row['status']=='Blocked':continue
   z,path=raw[row['ID']]
   assert row['artifact']==path and row['source_sha256']==z['source']
  expected={(i,k):(v,path) for i,(z,path) in raw.items() if z['phase']=='measured' for k,v in z['result']['metrics'].items()}
  for row in readcsv('benchmark-result-dataset'):
   assert expected.pop((row['run'],row['metric']))==(float(row['value']),row['artifact'])
  assert not expected
  print('Execution and measurement lineage verified')
