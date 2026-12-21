"""Run from any directory with python3 -B audit.py. Never rewrites samples."""
from collect import *
from revise import apply
from isolate import isolated
from recheck import extended
import csv,statistics,functools
sys.path.insert(0,str(lab))
from verify import assess
data=lab.parent/'03-datasets'
@functools.lru_cache(maxsize=None)
def records(p):return list(map(json.loads,p.read_text().splitlines()))
def rows(name):
 with (data/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def validate():
 subprocess.run([sys.executable,'-B','verify.py'],cwd=lab,check=True)
 original={};expect={};trials={};versions={}
 for version in ['pre','post','final']:
  with tempfile.TemporaryDirectory() as t:
   dst=build(Path(t),False)
   if version!='pre':apply(dst,initial=version=='post')
   versions[version]=hashes(dst)
 for version in ['pre','trial','post','final']:
  root=here/version
  for file in root.glob('*.json'):
   if 'setup-failure' in file.name:continue
   meta=json.loads(file.read_text())
   expected=versions['post' if version=='trial' else version]
   # Two narrative files changed during migration. Authenticate their
   # recorded digests against the baseline inventory, then compare all code.
   with (lab.parents[1]/'00-program-foundation/repository-migration-register.csv').open() as stream:
    baseline={r['Original file path']:r['Original SHA256'] for r in csv.DictReader(stream)}
   recorded=meta['sources'].copy()
   for doc in ('README.md','research-charter.md'):
    assert recorded.pop(doc)==baseline['research/10-experimental-research/'+doc]
    expected.pop(doc,None)
   assert recorded==expected,file
   if file.stem=='boundaries':h=sha(here/'boundaries.py') if version=='post' else hashlib.sha256(extended().encode()).hexdigest()
   elif file.stem=='isolated':h=hashlib.sha256(isolated().encode()).hexdigest()
   elif version=='pre' and file.stem=='suite':
    # This early launch recorded a work-in-progress challenge file. No challenge
    # was executed by suite. Check the benchmark sources and collector instead.
    h=hashlib.sha256((here/'challenge.py').read_text().split('def permutations')[0].encode()).hexdigest()
   else:h=sha(here/'challenge.py')
   assert meta['harness']==h,file
   if 'collector' in meta:assert meta['collector']==sha(here/'collect.py')
  for p in sorted(root.glob('X*.jsonl')):
   x,b=p.stem.split('-');a=records(p)
   assert len(a)==6
   for i,z in enumerate(a):
    assert z['id']==f'{x}-{b}-{i}' and z['experiment']==x and z['phase']==('warmup' if i==0 else 'measured')
    assert z['source']==versions[version][z['command'].split()[-2]]
    assert z['freeze']==sha(lab/'protocols/freeze.json') and not z['error'] and z['exit']==0
    assert z['id'] not in trials
    trials[z['id']]=z
    if i:
     for k,v in z['result']['metrics'].items():expect[(z['id'],k)]=(v,str(p.relative_to(here))+'#L'+str(i+1))
   if b.startswith('S1'):
    assert all(z['result']['metrics']==({'miss_count':0,'false_count':0,'names_missed_count':0,'intact_count':20} if x=='X02' else {'fail_count':0}) for z in a)
   else:assert assess(x,a[1:])==(x not in ('X07','X09'))
  for p in root.glob('*.jsonl'):
   if p.name not in ('cases.jsonl','isolated.jsonl'):continue
   a=records(p)
   assert len(a)==105 and len({v['id'] for v in a})==105
   if not original:original={z['id']:z['expected'] for z in a}
   assert original=={z['id']:z['expected'] for z in a}
   assert all(z['passed']==(z['expected']==z['actual']) for z in a)
   assert sum(z['passed'] for z in a)==dict(pre=51,trial=104,post=105,final=105)[version]
 assert len(trials)==252 and len(expect)==4920
 for z in rows('r1-benchmark-values'):
  assert expect.pop((z['run'],z['metric']))==(float(z['value']),z['location'])
 assert not expect
 for z in rows('r1-executions'):
  v=trials.pop(z['ID'])
  assert v['source']==z['source'] and v['utc']==z['UTC'] and v['wall_ms']==float(z['wall_ms'])
 assert not trials
 for z in rows('r1-benchmark-comparison'):
  for label in ['parent','pre','post','final']:
   p=here/z[label+'_path']
   values=[v['result']['metrics'][z['metric']] for v in records(p)[1:]]
   assert statistics.median(values)==float(z[label+'_median'])
 print('Verified 252 trials, 4920 measurements, matched regression oracles and all median comparisons.')
if __name__=='__main__':
 validate()
 for name,h in json.loads((here/'evidence-sha256.json').read_text()).items():assert sha(lab.parent/name)==h,name
 print('Evidence manifest verified.')
