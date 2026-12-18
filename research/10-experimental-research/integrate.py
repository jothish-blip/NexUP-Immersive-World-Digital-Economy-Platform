from desktop import *
def together():
 metrics={};audit={}
 for kind in ['json','sqlite']:
  path=tmp/kind;s=scene(8);p=policy();p['grants']['b']=5
  events=[['bonus',3,'add',5],['rate',8,'rate',2]]
  initial=dict(value=0,version=1,seen=[],lit=False)
  world=advance(0,5,'scheduled',initial,events)[0]
  assert allowed(p,'b','lab',1,1)
  change(s,[1,7,44]);shared=[[0,0] for _ in range(8)]
  merge(shared,[7,1,44])
  s.update(shared=shared,world=world,private=dict(note='synthetic-private',ref=frame()),policy=p)
  store(path,kind,s)
  del s,p,world,shared
  start=clock();s=load(path,kind)
  s['world']=advance(5,10,'scheduled',s['world'],events)[0]
  s['policy'].update(grants={},rev=2)
  denied=not allowed(s['policy'],'b','lab',3,1)
  if not denied:change(s,[2,7,88])
  stale=place(dict(s['private']['ref'],map=2))
  public=json.loads(encode(dict(shared=s['shared'],world=s['world'])))
  private=place(s['private']['ref']) if allowed(s['policy'],'a','lab',3,2) else None
  ms=(clock()-start)/1e6
  reference=scene(8);reference['objects'][7]['xyz'][0]=44
  expected=dict(shared=[[0,0]]*7+[[1,44]],world=dict(value=17,version=2,seen=['bonus','rate'],lit=False))
  isolated=False
  try:unpack(pack(s).replace('lamp','bad',1))
  except ValueError:isolated=load(path,kind)['rev']==1
  correct=public==expected and s['objects']==reference['objects'] and private==[3,1] and s['private']==dict(note='synthetic-private',ref=frame()) and s['policy']==dict(owner='a',tenant='lab',grants={},rev=2)
  leak='synthetic-private' in encode(public) or set(public)!=set(expected)
  audit[kind]=dict(public=public,expected=expected,private=private,denied=denied,isolated=isolated,stale=stale,restored=s)
  metrics[kind+'_recovery_ms']=ms;metrics[kind+'_leak_count']=int(leak)
  metrics[kind+'_pass_count']=int(correct and denied and isolated and stale is None and not leak)
 return result(metrics,audit=audit)
def clients():
 logs={};metrics={}
 for client in ['lesson','motion']:
  for kind in ['json','sqlite']:
   key=client+'_'+kind
   out,ms=timed(lambda:subprocess.check_output([sys.executable,'-B',client+'.py'],env=dict(os.environ,BACKEND=kind)))
   logs[key]=x=json.loads(out)
   metrics[key+'_ms']=ms;metrics[key+'_pass_count']=int(x['ok'] and not (tmp/'dataset').exists())
   metrics[key+'_bytes']=len(encode(x['reference']))
 return result(metrics,logs=logs)
print(encode(together() if sys.argv[1]=='X13' else clients()))
