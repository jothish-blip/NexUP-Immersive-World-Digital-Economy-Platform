"""Run from a disposable copy. Never overwrite a collection."""
import sys,os,json,resource,time,datetime,hashlib,subprocess,tempfile,shutil,platform
from pathlib import Path
root=Path(__file__).resolve().parent
freeze=json.loads((root/'protocols/freeze.json').read_text())
hashfile=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for p,h in freeze['files'].items():
 if hashfile(root.parent/p)!=h:raise SystemExit('Protocol changed: '+p)
batch=sys.argv[1]
assert batch.isalnum()
for x in sys.argv[2:]:
 folder=next((root/'experiments').glob(x+'-*'))
 out=folder/(batch+'.jsonl')
 js=batch.startswith('S1') or x in ['X01','X08']
 src=root/('supplement.mjs' if batch.startswith('S1') else 'hosts.mjs' if js else 'advanced.py' if x in ['X07','X09'] else 'integrate.py' if x in ['X13','X14'] else 'desktop.py')
 cmd=['node' if js else 'python3','-B',src.name,x] if not js else ['node',src.name,x]
 with out.open('x') as fp:
  for j in range(6):
   row=dict(id=x+'-'+batch+'-'+str(j),experiment=x,phase='warmup' if not j else 'measured',seed=504,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),command=' '.join(cmd),source=hashfile(src),freeze=hashfile(root/'protocols/freeze.json'),env='M5-005',platform=platform.platform(),python=platform.python_version(),error='')
   with tempfile.TemporaryDirectory() as tmp:
    if js:
     for name in ['package.json','package-lock.json']:shutil.copy(root/name,tmp)
     shutil.copy(src,tmp)
     os.symlink(Path(os.environ.get('LAB_NODE_ROOT',root)).resolve()/'node_modules',Path(tmp)/'node_modules',target_is_directory=True)
    before=resource.getrusage(resource.RUSAGE_CHILDREN)
    start=time.perf_counter_ns()
    try:
     proc=subprocess.run(cmd,cwd=tmp if js else root,capture_output=True,text=True,env=dict(os.environ,LAB_TMP=tmp,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',VECLIB_MAXIMUM_THREADS='1'),timeout=90)
     row['exit']=proc.returncode
     row['stderr']=proc.stderr.replace(tmp,'TEMP')
     try:
      row['result']=json.loads(proc.stdout)
      if proc.returncode:row['error']='process failed'
     except Exception as exc:
      row['stdout']=proc.stdout
      row['error']=str(exc)
    except subprocess.TimeoutExpired as exc:row.update(error='90 s timeout',stdout=str(exc.stdout),stderr=str(exc.stderr))
    after=resource.getrusage(resource.RUSAGE_CHILDREN)
    row.update(wall_ms=(time.perf_counter_ns()-start)/1e6,cpu_ms=1000*((after.ru_utime-before.ru_utime)+(after.ru_stime-before.ru_stime)))
   print(json.dumps(row,separators=(',',':')),file=fp,flush=True)
   if row['error']:
    print(x,row['error'],row['stderr'][-650:])
    break
   if j==5:print(x,row['result']['metrics'],flush=True)

