"""Change one fixture path, leave all oracles and actions intact."""
from collect import *
def isolated():
 source=(here/'challenge.py').read_text()
 assert source.count("tmp/'swap'")==1
 return source.replace("tmp/'swap'","tmp/('swap'+str(corrupt))")
if __name__=='__main__':
 label,version=sys.argv[1:]
 assert label.isalnum() and version in ('parent','r1')
 out=here/label;out.mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory() as t:
  dst=build(Path(t),version=='r1')
  meta=dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),version=version,sources=hashes(dst),origin=sha(here/'challenge.py'),isolation=sha(here/'isolate.py'))
  script=dst/'challenge.py';script.write_text(isolated());meta['harness']=sha(script)
  with (out/'isolated.json').open('x') as f:json.dump(meta,f,indent=2)
  with (out/'isolated.jsonl').open('x') as f:subprocess.run([sys.executable,'-B','challenge.py'],cwd=dst,env=dict(os.environ,LAB_TMP=t),stdout=f,check=True)
