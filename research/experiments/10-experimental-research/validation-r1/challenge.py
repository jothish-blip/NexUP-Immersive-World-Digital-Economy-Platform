"""Black-box oracles. Same program before and after. No data from benchmark gates."""
import desktop as d
import json,sys,math,subprocess,os,itertools,sqlite3,time,statistics
from pathlib import Path
tmp=Path(os.environ['LAB_TMP'])
base=dict(value=0,version=1,seen=[],lit=False)
A=['A',3,'add',5];B=['B',3,'add',7]
def safe(x):
 if isinstance(x,float) and not math.isfinite(x):return str(x)
 if isinstance(x,(list,tuple)):return list(map(safe,x))
 if isinstance(x,dict):return {k:safe(v) for k,v in x.items()}
 return x
def check(i,expect,fn):
 try:v=safe(fn())
 except Exception as e:v={'exception':type(e).__name__,'detail':str(e).replace(str(tmp),'TMP')}
 print(json.dumps(dict(id=i,expected=expect,actual=v,passed=v==expect),allow_nan=False),flush=True)
def denied(fn):
 try:return fn()
 except (ValueError,sqlite3.IntegrityError):return 'rejected'
def step(events,mode='scheduled',state=base,start=0,end=5):
 return d.advance(start,end,mode,state,events)[0]
def view(s):return [s['value'],s['seen'],s['version']]
def checkpoint():
 return step([['A',7,'add',5]],state=step([A]),start=5,end=10)
def publish(p,items):
 if hasattr(d,'publish'):d.publish(p,d.scene(2),items)
 else:
  d.store(p,'json',d.scene(2));p.with_suffix('.tail').write_text(json.dumps(items))
def history(items):
 p=tmp/'ledger';publish(p,[[1,0,123]])
 p.with_suffix('.tail').write_text(items)
 return denied(lambda:d.restore(p,'events')['objects'][0]['xyz'][0])
check('X06-V01',[17,['A','B'],1],lambda:view(step([A,B])))
check('X06-V02',[15,['A'],1],lambda:view(checkpoint()))
check('X05-V03','rejected',lambda:history('[[1,0,999]]'))
check('X11-V04',None,lambda:d.place(dict(d.frame(),confidence=math.nan)))
check('X11-V05',None,lambda:d.place(dict(d.frame(),offset=math.nan)))
def permutations(mode):
 outcomes=[]
 for events in itertools.permutations([A,B,['C',3,'rate',4],['D',3,'rate',2]]):
  if view(step(events,mode))!=[19,['A','B','C','D'],2]:outcomes.append(view(step(events,mode)))
 return len(outcomes)
for mode in ['tick','lazy','scheduled']:check('X06-order-'+mode,0,lambda:permutations(mode))
check('X06-out-of-order',[17,['C','A'],1],lambda:view(step([A,['C',1,'add',7]])))
check('X06-conflict','rejected',lambda:denied(lambda:step([A,['A',4,'add',6]])))
check('X06-cross-conflict','rejected',lambda:denied(lambda:step([['A',7,'rate',5]],state=step([A]),start=5,end=10)))
check('X06-late','rejected',lambda:denied(lambda:step([['Z',2,'add',8]],state=step([A]),start=5,end=10)))
check('X06-replay',[15,['A'],1],lambda:view(step([A,A],state=step([A]),start=5,end=10)))
check('X06-rule-version','rejected',lambda:denied(lambda:step([['Q',3,'rule-v3',2]])))
def restart(kind):
 p=tmp/('restart'+kind);s=step([A])
 d.store(p,kind,dict(schema=2,rev=1,world=s))
 if kind=='sqlite':
  db=sqlite3.connect(p);db.execute("UPDATE versions SET body='truncated'");db.close()
 else:p.with_suffix('.pending').write_text('partial')
 code="""import desktop as d,sys,json
w=d.load(d.Path(sys.argv[1]),sys.argv[2])['world']
s=d.advance(5,10,'scheduled',w,[['A',7,'add',5],['R',8,'rate',3]])[0]
print(json.dumps([s['value'],s['seen'],s['version']]))"""
 return json.loads(subprocess.check_output([sys.executable,'-B','-c',code,str(p),kind]))
for kind in ['json','sqlite']:check('X06-restart-'+kind,[19,['A','R'],3],lambda:restart(kind))
for name,data in [('missing','[]'),('truncated','[[1'),('duplicate','[[1,0,123],[1,0,123]]'),('gap','[[2,0,123]]'),('conflict','[[1,0,123],[1,0,999]]'),('extra','[[1,0,123],[2,0,123]]'),('corrupt','bad')]:
 check('X05-'+name,'rejected',lambda:history(data))
def swap(corrupt):
 p=tmp/'swap';publish(p,[[1,0,123]])
 if corrupt:p.write_text(p.read_text().replace('lamp','fish'))
 else:d.store(p,'json',d.scene(3))
 return denied(lambda:d.restore(p,'events'))
for c in [False,True]:check('X05-snapshot-'+str(c),'rejected',lambda:swap(c))
check('X05-schema','rejected',lambda:denied(lambda:d.unpack(d.pack(dict(d.scene(1),schema=4)))))
check('X05-negative-index',False,lambda:d.change(d.scene(2),[1,-1,7]))
check('X05-stale',False,lambda:d.change(d.scene(2),[0,0,7]))
def interrupt(kind):
 p=tmp/('i'+kind);d.store(p,kind,d.scene(2))
 if kind=='json':p.with_suffix('.pending').write_text('partial')
 else:
  db=sqlite3.connect(p);db.execute("insert into versions values(1,'bad')");db.close()
 return d.load(p,kind)==d.scene(2)
for kind in ['json','sqlite']:check('X05-interrupt-'+kind,True,lambda:interrupt(kind))
for name,v in dict(posinf={'point':[math.inf,1]},neginf={'point':[0,-math.inf]},angle={'angle':math.nan},offset={'offset':math.inf},overflow={'point':[1e308,0],'offset':1e308},conf={'confidence':1.1},negative={'confidence':-.1},bool={'confidence':True},text={'confidence':'1'},missing={'point':None},string={'point':['1',0]},short={'point':[0]},long={'point':[1,2,3]},flag={'present':1},schema={'schema':2},frame={'axes':'left'},map={'map':2},revision={'revision':1},obj={'id':8},site={'site':'B'},ref={'ref':None}).items():
 check('X11-'+name,None,lambda:d.place(dict(d.frame(),**v)))
for k in ['angle','point','ref','confidence','id','site','revision','offset','present','map']:
 check('X11-missing-'+k,None,lambda:d.place({i:v for i,v in d.frame().items() if i!=k}))
check('X11-valid',[3,1],lambda:d.place(d.frame()))
check('X11-project',None,lambda:d.project(dict(d.frame(),angle=math.inf)))
def update(e):
 c=[[3,40]];ok=d.merge(c,e)
 return [ok,c]
for name,e in [('equal',[0,3,99]),('duplicate',[0,3,40]),('stale',[0,1,33]),('negative',[-1,4,1]),('invalid',[0,4,math.nan]),('badrev',[0,True,5]),('type',[0,'4',4]),('short',[0,4])]:
 check('X10-'+name,[False,[[3,40]]],lambda:update(e))
def reconnect(retry):
 c=[[0,0],[0,0]]
 for e in [[0,3,4],[0,2,1]]+([[0,3,4],[1,4,8]] if retry else []):d.merge(c,e)
 return c==[[3,4],[4,8]]
check('X10-lost-repair',False,lambda:reconnect(False))
check('X10-reconnect',True,lambda:reconnect(True))
p=dict(d.policy(),grants={'b':5})
for name,args in [('stale',(p,'a','lab',1,0)),('revoked',(d.policy(),'b','lab',1,1)),('tenant',(p,'a','other',1,1)),('expiry',(p,'b','lab',5,1)),('invalid',(p,'a','lab',math.nan,1)),('bool',(p,'a','lab',1,True)),('badgrant',(dict(p,grants={'b':math.inf}),'b','lab',3,1)),('missing',({},'a','lab',1,1)),('mode',(p,'a','lab',1,0,'unknown'))]:
 check('X12-'+name,False,lambda:d.allowed(*args))
def race():
 shared=tmp/'policy';wins=0
 for owner in ['a','b']:
  try:d.store(shared,'sqlite',dict(schema=2,rev=2,policy=dict(p,rev=2,owner=owner)));wins+=1
  except sqlite3.IntegrityError:pass
 return [wins,d.load(shared,'sqlite')['policy']['owner']]
check('X12-conflict',[1,'a'],race)
def load_bad():
 return denied(lambda:d.unpack(d.pack(dict(d.scene(2),objects=[{'id':-1}]))))
check('X13-invalid','rejected',load_bad)
def integrated():
 result=json.loads(subprocess.check_output([sys.executable,'-B','integrate.py','X13']))
 a,b=result['audit'].values()
 return [a['public']==b['public'],all(z['isolated'] and z['denied'] and z['stale']==None for z in [a,b]),all('synthetic-private' not in json.dumps(z['public']) and 'policy' not in json.dumps(z['public']) for z in [a,b])]
check('X13-swap-isolation-projection',[True]*3,integrated)
def contract(kind):
 lines=[{'op':'put','v':2,'data':{'private':1}},{'op':'get','v':1}]
 return list(map(json.loads,subprocess.check_output([sys.executable,'-B','provider.py'],env=dict(os.environ,BACKEND=kind),input=''.join(json.dumps(x)+'\n' for x in lines),text=True).splitlines()))
for k in ['json','sqlite']:check('X14-version-'+k,['version','missing'],lambda:contract(k))
def equal_history(kind,j):
 folder=tmp/(kind+str(j));folder.mkdir();p=folder/'state'
 states=[];s=d.scene(32)
 for rev in range(33):
  if rev:s['objects'][rev-1]['xyz'][0]=10000+rev-1
  s['rev']=rev;states.append(json.loads(json.dumps(s)))
 start=time.perf_counter_ns()
 if kind=='log':publish_equal(p,states)
 else:
  for i,v in enumerate(states):d.store(p if kind=='sqlite' else folder/str(i),kind,v)
 mid=time.perf_counter_ns()
 if kind=='log':
  if hasattr(d,'timeline'):actual=d.timeline(p)
  else:
   actual=[d.load(p,'json')]
   for e in json.loads(p.with_suffix('.tail').read_text()):
    current=json.loads(json.dumps(actual[-1]))
    if not d.change(current,e):raise ValueError()
    actual.append(current)
 else:actual=[d.load(p if kind=='sqlite' else folder/str(i),kind,i) for i in range(33)]
 stop=time.perf_counter_ns()
 return dict(kind=kind,trial=j,bytes=sum(f.stat().st_size for f in folder.iterdir()),save_ms=(mid-start)/1e6,read_all_ms=(stop-mid)/1e6,exact=actual==states)
def publish_equal(p,states):
 events=[[i+1,i,10000+i] for i in range(32)]
 if hasattr(d,'publish'):d.publish(p,states[0],events)
 else:
  d.store(p,'json',states[0]);p.with_suffix('.tail').write_text(json.dumps(events))
for j in range(6):
 for kind in ['json','sqlite','log']:
  raw=equal_history(kind,j)
  print(json.dumps(dict(id=f'X05-retain-{kind}-{j}',expected=True,actual=raw['exact'],passed=raw['exact'],measurements=raw)),flush=True)
