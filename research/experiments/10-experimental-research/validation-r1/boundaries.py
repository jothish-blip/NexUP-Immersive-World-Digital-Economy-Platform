"""Inspect failure boundaries outside the fixed regression count."""
from collect import *
if __name__=='__main__' and len(sys.argv)==2:
 label=sys.argv[1];assert label.isalnum()
 target=here/label;target.mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory() as t:
  dst=build(Path(t),True)
  with (target/'boundaries.json').open('x') as f:json.dump(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),sources=hashes(dst),harness=sha(Path(__file__))),f,indent=2)
  with (target/'boundaries.jsonl').open('x') as f:
   subprocess.run([sys.executable,'-B',__file__],cwd=dst,env=dict(os.environ,LAB_TMP=t,PYTHONPATH=str(dst)),stdout=f,check=True)
elif __name__=='__main__':
 import desktop as d
 def emit(key,v):print(json.dumps(dict(id=key,observed=v)))
 p=d.tmp/'committed'
 d.publish(p,d.scene(2),[[1,0,123]])
 saved=p.with_suffix('.tail').read_bytes()
 def position():
  try:return d.restore(p,'events')['objects'][0]['xyz'][0]
  except ValueError:return 'rejected'
 p.with_suffix('.staging').write_bytes(b'partial')
 emit('X05-partial-staging',position())
 p.with_suffix('.tail').unlink()
 emit('X05-missing-file',position())
 p.with_suffix('.tail').write_bytes(saved.replace(b'123',b'999'))
 emit('X05-same-length-edit',position())
 # Deliberate control: a writer can regenerate both the data and checksum.
 q=d.tmp/'replacement'
 d.publish(q,d.scene(2),[[1,0,999]])
 p.write_bytes(q.read_bytes())
 emit('X05-replaced-pair',position())
 for key,events in [('missing',[[2,0,12]]),('duplicated',[[1,0,3],[1,0,3]]),('conflict',[[1,0,3],[1,0,9]])]:
  try:d.publish(d.tmp/key,d.scene(2),events);v='accepted'
  except ValueError:v='rejected'
  emit('X05-ingest-'+key,v)
 peers=[[[5,10]],[[5,99]]]
 for c in peers:d.merge(c,[0,5,10])
 emit('X10-equal-split',peers)
 for c in peers:d.merge(c,[0,6,10])
 emit('X10-new-authority',peers)
 # A single JSON slot is last-write-wins, unlike the SQLite uniqueness control.
 for owner in ['a','b']:d.store(d.tmp/'policy','json',dict(schema=2,rev=2,owner=owner))
 emit('X12-equal-json',d.load(d.tmp/'policy','json')['owner'])
 emit('X11-unobserved-move',d.place(dict(d.frame(),point=[8,1])))
 w=d.advance(0,5,'scheduled',dict(value=0,version=1,seen=[],lit=False),[['private-id',2,'add',1]])[0]
 emit('X13-public-event-ids',d.world_view(w))
