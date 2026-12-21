"""R1 replacements loaded inside the temporary desktop module by revise.py."""
import math,copy,json,hashlib
def finite(x):
 return type(x) in (int,float) and abs(x)<=1.7976931348623157e308 and math.isfinite(x)
def index(x):return type(x) is int and x>=0
def label(x):return type(x) is str and bool(x.strip())
def valid_ledger(s):
 seen=s['seen'];ledger=s.get('ledger',{})
 if type(seen)!=list or not all(map(label,seen)) or type(ledger)!=dict or len(set(seen))!=len(seen) or set(ledger)!=set(seen):return False
 if not index(s.get('until',0)) or not index(s['version']) or type(s['value'])!=int or type(s['lit'])!=bool:return False
 return all(type(v)==list and len(v)==2 and v[0] in ('add','rate') and type(v[1])==int for v in ledger.values())
def advance(start,end,mode,base,events):
 if not index(start) or not index(end) or end<start or mode not in ('scheduled','tick','lazy'):raise ValueError('interval')
 s=copy.deepcopy(base)
 if not valid_ledger(s) or s.get('until',0)!=start:raise ValueError('checkpoint')
 ledger=s.setdefault('ledger',{})
 todo={}
 for record in events:
  if type(record) not in (list,tuple) or len(record)!=4:raise ValueError('event')
  key,t,op,k=record
  if not label(key) or not index(t) or type(k)!=int or op not in ('rate','add') or (op=='rate' and k<0):raise ValueError('operation')
  if t>end:continue
  if key in ledger:
   if ledger[key]!=[op,k]:raise ValueError('conflicting replay')
   continue
  if t<=start:raise ValueError('late event needs historical replay')
  if key in todo and todo[key][1:]!=[op,k]:raise ValueError('conflicting ID')
  todo[key]=[min(t,todo[key][0]) if key in todo else t,op,k]
 slots={}
 for key,(t,op,k) in sorted(todo.items()):slots.setdefault(t,[]).append((key,op,k))
 ticks=range(start+1,end+1) if mode=='tick' else sorted(set(slots)|({end} if end>start else set()))
 prev=start
 for t in ticks:
  s['value']+=(t-prev)*s['version'];prev=t
  for key,op,k in slots.get(t,[]):
   if op=='rate':s['version']=k
   else:s['value']+=k
   ledger[key]=[op,k];s['seen'].append(key)
  s['lit']=s['value']>=1000
 s['until']=end
 return s,len(ticks)
def world_view(s):
 return {k:s[k] for k in ('value','version','lit','seen')}
def unpack(s):
 try:
  checksum,x=json.loads(s)
  if type(x)!=dict or digest(x)!=checksum or type(x['schema'])!=int or x['schema'] not in (1,2) or not index(x['rev']):raise ValueError('envelope')
  if x['schema']==1:x['objects']=x.pop('items');x['schema']=2
  if 'world' in x and not valid_ledger(x['world']):raise ValueError('world')
  if 'objects' in x:
   if type(x['objects'])!=list:raise ValueError('objects')
   for i,o in enumerate(x['objects']):
    if type(o)==list and len(o)==2 and index(o[0]) and finite(o[1]):continue
    if type(o)!=dict or not index(o['id']) or o['id']!=i or type(o['xyz'])!=list or len(o['xyz'])!=3 or not all(map(finite,o['xyz'])):raise ValueError('object')
  return x
 except (TypeError,KeyError,IndexError,OverflowError) as exc:raise ValueError('schema') from exc
def change(s,e):
 if type(e) not in (tuple,list) or len(e)!=3:return False
 v,i,pos=e
 if not index(v) or v!=s['rev']+1 or not index(i) or i>=len(s['objects']) or not finite(pos):return False
 o=s['objects'][i]
 if not isinstance(o,dict) or o.get('id')!=i:return False
 o['xyz'][0]=pos;s['rev']=v
 return True
def publish(path,snapshot,events):
 # Immutable generation. Publish tail before making its checked descriptor visible.
 s=unpack(pack(snapshot));base=copy.deepcopy(s)
 for event in events:
  if not change(s,event):raise ValueError('invalid sequence')
 data=encode(events).encode()
 base['history']=dict(format=1,count=len(events),end=s['rev'],final=digest(s),sha256=hashlib.sha256(data).hexdigest())
 tail=path.with_suffix('.tail')
 if path.exists():
  if path.read_text()!=pack(base):raise ValueError('generation exists')
 pending=tail.with_suffix('.staging')
 pending.write_bytes(data);pending.replace(tail)
 store(path,'json',base)
def checked(path):
 try:
  s=load(path,'json');h=s.pop('history')
  raw=path.with_suffix('.tail').read_bytes()
  if h['format']!=1 or h['sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('history digest')
  events=json.loads(raw)
  if type(events)!=list or h['count']!=len(events) or h['end']!=s['rev']+len(events):raise ValueError('history count')
  out=copy.deepcopy(s)
  for e in events:
   if not change(out,e):raise ValueError('history sequence')
  if h['final']!=digest(out):raise ValueError('history outcome')
  return s,events,out
 except (KeyError,TypeError,OSError) as exc:raise ValueError('missing or invalid history') from exc
def timeline(path):
 s,events,_=checked(path);rows=[copy.deepcopy(s)]
 for e in events:change(s,e);rows.append(copy.deepcopy(s))
 return rows
def restore(path,kind):
 if kind in ('json','sqlite'):return load(path,kind)
 if kind not in ('events','hybrid'):raise ValueError('unknown store')
 return checked(path)[2]
def frame():
 return dict(schema=1,axes='XY',id=7,site='A',map=3,revision=2,ref='door',present=True,confidence=.9,angle=0,point=[2,1],offset=1)
def project(x):
 if type(x)!=dict or set(x)!=set(frame()) or type(x['schema'])!=int or x['schema']!=1 or x['axes']!='XY':return None
 if type(x['point'])!=list or len(x['point'])!=2 or not all(map(finite,x['point']+[x['angle'],x['offset'],x['confidence']])) or not 0<=x['confidence']<=1:return None
 a=x['angle'];u,v=x['point']
 try:
  y=[round(x['offset']+u*math.cos(a)-v*math.sin(a),12),round(u*math.sin(a)+v*math.cos(a),12)]
  return y if all(map(finite,y)) else None
 except (OverflowError,ValueError):return None
def place(x):
 y=project(x)
 if y is None or x['confidence']<.8:return None
 for k in ['id','site','ref','map','revision','present']:
  v=frame()[k]
  if type(x[k])!=type(v) or x[k]!=v:return None
 return y
def merge(client,event):
 if type(event) not in (tuple,list) or len(event)!=3:return False
 i,v,pos=event
 if not index(i) or i>=len(client) or not index(v) or not finite(pos) or client[i][0]>=v:return False
 client[i]=[v,pos];return True
def allowed(p,user,org,now,rev,mode='version'):
 if type(p)!=dict or not all(map(label,[user,org,p.get('tenant'),p.get('owner')])) or org!=p['tenant']:return False
 if not index(rev) or not index(p.get('rev')) or not finite(now) or now<0 or mode not in ('version','acl','attributes','role'):return False
 grants=p.get('grants')
 if type(grants)!=dict or not all(label(k) and finite(v) and v>=0 for k,v in grants.items()):return False
 if mode=='role':return user in ('a','b','c')
 if mode=='version' and rev!=p['rev']:return False
 return user==p['owner'] or (user in grants and (mode=='acl' or grants[user]>now))
# R1b additions
_prior_store=store
def store(path,kind,v):
 if kind=='json' and path.exists() and ('policy' in v or 'owner' in v):
  prior=load(path,kind)
  if not index(v.get('rev')) or v['rev']!=prior['rev']+1:raise ValueError('policy revision conflict')
 return _prior_store(path,kind,v)
def world_view(s,internal=False):
 result={k:s[k] for k in ('value','version','lit','seen')}
 if not internal:result['seen']=[i for i in s['seen'] if i in ('bonus','rate')]
 return result
