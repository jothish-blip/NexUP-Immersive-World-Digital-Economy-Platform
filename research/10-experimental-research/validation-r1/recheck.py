"""Repeat unchanged boundary probes, recording explicit write rejections too."""
from collect import *
def extended():
 source=(here/'boundaries.py').read_text()
 old="for owner in ['a','b']:d.store(d.tmp/'policy','json',dict(schema=2,rev=2,owner=owner))"
 new="""for owner in ['a','b']:
  try:d.store(d.tmp/'policy','json',dict(schema=2,rev=2,owner=owner))
  except ValueError as exc:emit('X12-refusal',str(exc))"""
 assert old in source
 return source.replace(old,new)
if __name__=='__main__':
 target=here/sys.argv[1];assert sys.argv[1].isalnum()
 target.mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory() as t:
  dst=build(Path(t),True)
  prog=extended()
  with (target/'boundaries.json').open('x') as f:json.dump(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),sources=hashes(dst),harness=hashlib.sha256(prog.encode()).hexdigest()),f,indent=2)
  with (target/'boundaries.jsonl').open('x') as f:
   subprocess.run([sys.executable,'-B','-c',prog],cwd=dst,env=dict(os.environ,LAB_TMP=t,PYTHONPATH=str(here)),stdout=f,check=True)
