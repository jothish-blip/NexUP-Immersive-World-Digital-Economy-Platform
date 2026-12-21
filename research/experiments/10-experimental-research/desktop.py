"""Research fixtures only. All identities, coordinates and transactions are synthetic."""
import os,sys,time,math,statistics,resource,json,hashlib,sqlite3,random,subprocess,copy,concurrent.futures
from pathlib import Path
tmp=Path(os.environ['LAB_TMP'])
clock=time.perf_counter_ns
def timed(f,*args):
 t=clock();v=f(*args);return v,(clock()-t)/1e6
def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':'))
def digest(x):return hashlib.sha256(encode(x).encode()).hexdigest()
def result(metrics,**raw):
 return dict(metrics=metrics,peak_native=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,**raw)
def pack(x):return encode([digest(x),x])
def unpack(s):
 check,x=json.loads(s)
 if digest(x)!=check or x['schema'] not in (1,2):raise ValueError('hash or schema')
 if x['schema']==1:x['objects']=x.pop('items');x['schema']=2
 return x
def scene(n):
 return dict(schema=2,rev=0,objects=[dict(id=i,parent=(i-1)//2 if i else None,xyz=[i,i%5,-i],rotation=[0,0,0,1],tag='lamp',owner='group'+str(i%3)) for i in range(n)])
def store(path,kind,v):
 if kind=='sqlite':
  with sqlite3.connect(path) as db:
   db.execute('CREATE TABLE IF NOT EXISTS versions (r INTEGER PRIMARY KEY,body TEXT)')
   db.execute('INSERT INTO versions VALUES (?,?)',(v['rev'],pack(v)))
  db.close()
 else:
  pending=path.with_suffix('.pending')
  pending.write_text(pack(v));pending.replace(path)
def load(path,kind,version=None):
 if kind=='sqlite':
  db=sqlite3.connect(path)
  try:s=db.execute('SELECT body FROM versions ORDER BY r DESC LIMIT 1' if version is None else 'SELECT body FROM versions WHERE r='+str(int(version))).fetchone()[0]
  finally:db.close()
 else:s=path.read_text()
 return unpack(s)
def change(s,e):
 if e[0]!=s['rev']+1:return False
 s['objects'][e[1]]['xyz'][0]=e[2];s['rev']=e[0];return True
def restore(path,kind):
 if kind in ('json','sqlite'):return load(path,kind)
 s=load(path,'json')
 for e in json.loads(path.with_suffix('.tail').read_text()):
  if not change(s,e):raise ValueError('revision gap')
 return s
def state():
 details=[]
 for n in [32,1024]:
  events=[[i+1,i%n,10000+i] for i in range(32)]
  truth=scene(n)
  for i in range(32):truth['objects'][i]['xyz'][0]=10000+i
  truth['rev']=32
  for kind in ['json','sqlite','events','hybrid']:
   path=tmp/(kind+str(n));base=scene(n)
   def savehistory():
    for rev in range(33):
     if rev:change(base,events[rev-1])
     if kind=='sqlite':store(path,kind,base)
     elif kind=='json':store(path if rev==32 else tmp/(path.name+'_'+str(rev)),kind,base)
     elif rev==(16 if kind=='hybrid' else 0):store(path,'json',base)
    if kind in ['events','hybrid']:path.with_suffix('.tail').write_text(encode(events[16 if kind=='hybrid' else 0:]))
   _,save=timed(savehistory)
   restored,lat=timed(restore,path,kind)
   cold,coldms=timed(subprocess.check_output,[sys.executable,'-B',__file__,'restore',str(path),kind])
   size=sum(p.stat().st_size for p in tmp.glob(path.name+'*'))
   ids=[o['id'] for o in restored['objects']]
   if kind=='sqlite':
    db=sqlite3.connect(path);db.execute('UPDATE versions SET body=? WHERE r=32',('incomplete',));db.close()
    previous=load(path,kind,31)
   else:
    path.with_suffix('.pending').write_text('{"uncommitted"')
    previous=load(tmp/(path.name+'_31'),'json') if kind=='json' else load(path,'json')
    if kind!='json':
     for e in json.loads(path.with_suffix('.tail').read_text())[:-1]:change(previous,e)
   exact=restored==truth and cold.decode().strip()==digest(truth)
   duplicate=not change(restored,events[-1]) and restored==truth
   wins=sum(change(restored,e) for e in [[33,0,66],[33,0,67]])
   recovered=restore(path,kind)==truth
   oldscene=scene(n);oldscene['schema']=1;oldscene['items']=oldscene.pop('objects')
   checks=[]
   for payload in [pack(truth).replace('lamp','bad',1),pack(dict(truth,schema=3))]:
    try:unpack(payload);checks.append(False)
    except ValueError:checks.append(True)
   expected31=copy.deepcopy(truth);expected31['objects'][31]['xyz'][0]=31;expected31['rev']=31
   ok=all([exact,duplicate,wins==1,recovered,previous==expected31,all(checks),unpack(pack(oldscene))==scene(n),unpack(pack(truth))==truth])
   details.append(dict(n=n,kind=kind,correct=ok,sha256=digest(truth),missing=n-len(set(ids)),duplicates=len(ids)-len(set(ids)),restore_ms=lat,save_ms=save,bytes=size,restart_ms=coldms,prior=previous==expected31,interrupted=recovered,duplicate_refused=duplicate,accepted_race=wins,rejected=checks))
 metrics={'correct_paths_count':sum(x['correct'] for x in details)}
 for x in details[4:]:
  for k in ['bytes','save_ms','restore_ms','restart_ms']:metrics[x['kind']+'_'+k]=x[k]
 return result(metrics,paths=details)
def advance(start,end,mode,base,events):
 # resource increases per second, rate changes at an event, trigger adds a bonus once
 s=copy.deepcopy(base)
 todo=sorted({e[0]:e for e in events if start<e[1]<=end}.values(),key=lambda e:e[1])
 slots={e[1]:e for e in todo}
 ticks=range(start+1,end+1) if mode=='tick' else sorted(set(slots)|{end})
 prev=start
 for t in ticks:
  s['value']+=(t-prev)*s['version'];prev=t
  if t in slots:
   key,_,op,k=slots[t];s['seen'].append(key)
   if op=='rate':s['version']=k
   else:s['value']+=k
  s['lit']=s['value']>=1000
 return s,len(ticks)
def rules():
 events=[['user',5,'add',10],['grant',700,'add',25],['upgrade',1800,'rate',2],['spend',3000,'add',-15]]
 events+= [events[1]];events[1],events[3]=events[3],events[1]
 base=dict(value=0,version=1,seen=[],lit=False)
 expected=dict(value=5420,version=2,lit=True,seen=['user','grant','upgrade','spend'])
 trace={};metrics={}
 for mode in ['pause','tick','scheduled','lazy']:
  def perform():
   if mode=='pause':return base,0
   if mode=='lazy':return advance(0,3600,mode,base,events)
   one,n=advance(0,1200,mode,base,events)
   two,m=advance(1200,3600,mode,json.loads(encode(one)),events)
   return two,n+m
  (s,n),elapsed=timed(perform)
  prior=advance(0,1200,'tick',base,events)[0]
  recovery,rt=timed(advance,1200,3600,mode,prior,events) if mode!='pause' else ((base,0),None)
  trace[mode]=dict(output=s,return_ms=rt,missed=len(set(expected['seen'])-set(s['seen'])),duplicates=len(s['seen'])-len(set(s['seen'])))
  metrics.update({mode+'_evaluations_count':n,mode+'_ms':elapsed,mode+'_matches_count':int(s==expected and recovery[0]==expected)})
 return result(metrics,events=events,trace=trace,expected=expected)
def privacy():
 fixtures=[];full=[];names=[]
 for j in range(10):
  for altered in [False,True]:
   x={'diagnostic':{'code':'E'+str(j),'frame':j},'retention':'short'}
   if altered:
    if j<4:x['diagnostic']['field'+str(j)]=7
    elif j<7:x['diagnostic']['frame']=str(j)
    else:x['retention']='long'
   fixtures.append(dict(pair=j,altered=altered,export=x))
   names.append(set(x['diagnostic'])!={'code','frame'})
   full.append(names[-1] or type(x['diagnostic']['frame'])!=int or x['retention']!='short' or type(x['diagnostic']['code'])!=str)
 return result(dict(names_missed_count=names[1::2].count(False),inventory_missed_count=full[1::2].count(False),clean_alerts_count=sum(full[::2]),codes_intact_count=sum(v['export']['diagnostic']['code']=='E'+str(v['pair']) for v in fixtures)),fixtures=fixtures,inventory=full,names=names)

def policy():
 return dict(owner='a',tenant='lab',grants={},rev=1)
def allowed(p,user,org,now,rev,mode='version'):
 if org!=p['tenant']:return False
 if mode=='role':return user in ('a','b','c')
 if mode=='version' and rev!=p['rev']:return False
 return user==p['owner'] or (user in p['grants'] and (mode=='acl' or p['grants'][user]>now))
def rights():
 # Ordered oracle independent of the four evaluated policy functions
 tests=[('create','a','lab',0,1,True),('stranger','b','lab',0,1,False),('grant','b','lab',1,2,True),
 ('tenant','b','other',2,2,False),('expire','b','lab',5,2,False),('revoke','b','lab',6,3,False),
 ('offline','b','lab',7,2,False),('transfer','a','lab',7,4,False),('newOwner','c','lab',8,4,True),
 ('conflict','c','lab',8,3,False),('recover','d','lab',9,5,True),('oldAccount','c','lab',10,5,False),
 ('restore','d','lab',11,5,True)]
 metrics={};audit={}
 for mode in ['role','acl','attributes','version']:
  p=policy();log=[];lat=[]
  for label,user,org,now,v,expect in tests:
   if label=='grant':p.update(grants={'b':5},rev=2)
   if label=='revoke':p.update(grants={},rev=3)
   if label=='transfer':p.update(owner='c',rev=4)
   if label=='recover':p.update(owner='d',rev=5)
   if label=='restore':
    store(tmp/mode,'json',dict(schema=2,rev=p['rev'],policy=p));p=load(tmp/mode,'json')['policy']
   answer,ms=timed(allowed,p,user,org,now,v,mode);lat.append(ms)
   log.append(dict(case=label,request=[user,org,now,v],policy=copy.deepcopy(p),allowed=answer,expected=expect))
  audit[mode]=log
  metrics.update({mode+'_unauthorized_count':sum(e['allowed'] and not e['expected'] for e in log),mode+'_correct_count':sum(e['allowed']==e['expected'] for e in log),mode+'_median_us':statistics.median(lat)*1000,mode+'_export_exact_count':int(p==dict(owner='d',tenant='lab',grants={},rev=5))})
 return result(metrics,audit=audit)
def merge(client,event):
 i,v,pos=event
 if client[i][0]>=v:return False
 client[i]=[v,pos];return True
def sync():
 logs=[];metrics={}
 for count in [4,16]:
  edits=[(i,i%count,(i//2)%8,2*i) for i in range(1,121)]
  authority=[[0,0] for _ in range(8)];history=[];seen=set()
  for event in edits+edits[-3:]:
   rev,who,obj,pos=event
   if rev in seen:continue
   seen.add(rev);merge(authority,event[2:3]+(rev,pos))
   if rev==60:
    store(tmp/'authority','json',dict(schema=2,rev=rev,objects=authority))
    authority=load(tmp/'authority','json')['objects']
   history.append(copy.deepcopy(authority))
  oracle=[[0,0] for _ in range(8)]
  for rev,who,obj,pos in edits:oracle[obj]=[rev,pos]
  assert authority==oracle
  for mode in ['snapshot','delta','repaired']:
   clients=[[[0,0] for _ in range(8)] for _ in range(count)]
   queue=[];sent=drop=duplicate=0;lag=[]
   for rev,who,obj,pos in edits:
    if mode=='snapshot' and rev%5:continue
    payload=[[i,*s] for i,s in enumerate(history[rev-1])] if mode=='snapshot' else [[obj,rev,pos]]
    for k in range(count):
     if k==0 and 80<=rev<=118:continue
     sent+=len(encode(payload))
     if (rev+k)%11==0 or (k==1 and rev==120):drop+=1;continue
     delay=(rev*7+k)%9
     queue.append((rev+delay,k,rev,payload))
     if rev%7==0:
      queue.append((rev+delay+1,k,rev,payload));duplicate+=1;sent+=len(encode(payload))
   ignored=bad=0
   for tick,k,rev,payload in sorted(queue):
    for e in payload:
     prior=clients[k][e[0]][0]
     if merge(clients[k],e):
      bad+=int(prior>=e[1]);lag.append(tick-rev)
     else:ignored+=1
   initial=sum(v!=authority for v in clients)
   t=clock()
   if mode!='delta':
    packet=[[i,*s] for i,s in enumerate(authority)]
    for v in clients:
     sent+=len(encode(packet))
     for e in packet:merge(v,e)
   elapsed=(clock()-t)/1e6
   lost=sum(v!=authority for v in clients)
   key=mode+'_'+str(count)+'_'
   metrics.update({key+'bytes':sent,key+'divergent_count':lost,key+'stale_accepted_count':bad,key+'before_repair_count':initial,key+'repair_ms':elapsed})
   logs.append(dict(mode=mode,n=count,dropped=drop,duplicated=duplicate,ignored=ignored,logical_delay_ticks=lag,final=clients,expected=authority,accepted=len(seen)))
 return result(metrics,delivery=logs,edits=edits)
def place(x):
 if x['site']!='A' or x['id']!=7 or x['ref']!='door' or x['map']!=3 or x['revision']!=2 or not x['present'] or x['confidence']<.8:return None
 return project(x)
def project(x):
 a=x['angle'];u,v=x['point']
 return [round(x['offset']+u*math.cos(a)-v*math.sin(a),12),round(u*math.sin(a)+v*math.cos(a),12)]
def frame():
 return dict(id=7,site='A',map=3,revision=2,ref='door',present=True,confidence=.9,angle=0,point=[2,1],offset=1)
def continuity():
 rows=[]
 for device in range(2):
  for j,change_ in enumerate([{},dict(point=[4,1],revision=1),dict(map=2),dict(site='B'),dict(id=8),dict(ref='window'),dict(confidence=.4),dict(present=False),dict(point=[4,1]),dict(offset=5)]):
   x=dict(frame(),angle=device*math.pi/2);x.update(change_)
   expect=j in (0,8,9)
   ideal=[(5 if j==9 else 1)+(-1 if device else x['point'][0]),x['point'][0] if device else 1]
   bare=project(x) if x['id']==7 else None
   v=place(x)
   rows.append(dict(input=x,expected=ideal if expect else None,baseline=bare,guard=v,error_m=math.dist(v,ideal) if v and expect else None))
 return result(dict(bare_wrong_accepts_count=sum(x['baseline']!=None and not x['expected'] for x in rows),guard_wrong_accepts_count=sum(x['guard']!=None and not x['expected'] for x in rows),guard_correct_count=sum(x['expected']==x['guard'] for x in rows),max_valid_m=max(x['error_m'] or 0 for x in rows),record_bytes=len(encode(frame()))),cases=rows)

if __name__=='__main__':
 if sys.argv[1]=='restore':
  print(digest(restore(Path(sys.argv[2]),sys.argv[3])));sys.exit()
 method={'X02':privacy,'X05':state,'X06':rules,'X10':sync,'X11':continuity,'X12':rights}
 print(encode(method[sys.argv[1]]()))

