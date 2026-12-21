"""Execute in a disposable tree and keep the raw trials under a new label."""
import tempfile,subprocess,sys,os,json,hashlib,shutil,datetime
from pathlib import Path
here=Path(__file__).resolve().parent
lab=here.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def build(root,correct):
 dst=root/lab.name
 dst.mkdir()
 for p in lab.iterdir():
  if p.is_file() and p.suffix in ['.py','.json','.mjs','.md']:shutil.copy(p,dst)
 shutil.copytree(lab/'protocols',dst/'protocols')
 (root/'03-datasets').mkdir()
 shutil.copy(lab.parent/'03-datasets/experimental-protocol-register.csv',root/'03-datasets')
 for p in (lab/'experiments').glob('X*'):(dst/'experiments'/p.name).mkdir(parents=True)
 if correct:
  from revise import apply
  apply(dst)
 return dst
def hashes(dst):
 return {p.name:sha(p) for p in sorted(dst.iterdir()) if p.is_file()}
if __name__=='__main__':
 label,version,action=sys.argv[1:]
 assert label.isalnum() and version in ('parent','r1') and action in ('edge','suite')
 folder=here/label;folder.mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory() as tmp:
  dst=build(Path(tmp),version=='r1')
  env=dict(os.environ,LAB_TMP=tmp,LAB_NODE_ROOT=os.environ.get('LAB_NODE_ROOT',str(lab)))
  meta=dict(version=version,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),sources=hashes(dst),harness=sha(here/'challenge.py'),collector=sha(here/'collect.py'))
  with (folder/(action+'.json')).open('x') as f:json.dump(meta,f,indent=2)
  if action=='edge':
   shutil.copy(here/'challenge.py',dst)
   with (folder/'cases.jsonl').open('x') as f:
    subprocess.run([sys.executable,'-B','challenge.py'],cwd=dst,env=env,stdout=f,check=True)
  else:
   for batch,ids in [(label,'X05 X06 X12 X10 X02 X11 X01 X08 X07 X09 X13 X14'),('S1'+label,'X02 X08')]:
    proc=subprocess.run([sys.executable,'-B','run.py',batch,*ids.split()],env=env,cwd=dst,capture_output=True,text=True)
    for p in sorted((dst/'experiments').glob('*/'+batch+'.jsonl')):
     dest=folder/(p.parent.name[:3]+'-'+p.name)
     with dest.open('xb') as out:out.write(p.read_bytes())
     print(dest.name,len(dest.read_text().splitlines()),flush=True)
    if proc.returncode:raise RuntimeError(proc.stderr)
    if 'Expecting value' in proc.stdout:print(proc.stdout[-500:])
