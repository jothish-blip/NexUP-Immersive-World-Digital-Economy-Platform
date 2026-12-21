from desktop import *
import numpy as np
def predict(task):
 i,x,centers,delay=task
 if i==47 and delay>=0:raise RuntimeError('synthetic unavailable')
 if delay>0:time.sleep(delay/1000)
 t=clock()
 label=int(np.argmin(np.sum((np.asarray(centers)-x[:3])**2,axis=1)))
 return label,(clock()-t)/1e6
def inference():
 rng=np.random.default_rng(504)
 centers=[rng.normal(v,.3,(30,3)).mean(axis=0).tolist() for v in np.eye(3)*3]
 samples=[rng.normal(np.eye(3)[i%3]*3,.45).tolist()+[10000+i] for i in range(96)]
 metrics={};logs={}
 for mode,n in [('local',0),('single',1),('split',1),('pool',2)]:
  pool=concurrent.futures.ProcessPoolExecutor(n) if n else None
  if pool:list(pool.map(predict,[(0,samples[0][:3],centers,0)]*n))
  for delay in ([0,2] if n else [-1]):
   id=mode+str(max(0,delay));rows=[];start=clock()
   for i,x in enumerate(samples):
    task=(i,x[:3] if mode=='split' else x,centers,delay)
    t=clock();fallback=False
    try:y,ms=pool.submit(predict,task).result() if pool else predict(task)
    except RuntimeError:
     y,ms=predict((i,x,centers,-1));fallback=True
    flags=[i%7!=0,i%11!=0,i%13!=0]
    decision=y if all(flags) else None
    rows.append(dict(i=i,latency=(clock()-t)/1e6,compute=ms,expected=i%3,label=y,act=decision,current_allowed_complete=flags,fallback=fallback,bytes=len(encode(task))+len(str(y)) if n else 0,private_sent=bool(n and len(task[1])>3)))
   logs[id]=rows
   for key,val in dict(batch_ms=(clock()-start)/1e6,median_ms=statistics.median(z['latency'] for z in rows),compute_ms=sum(z['compute'] for z in rows),quality_pct=100*sum(z['expected']==z['label'] for z in rows)/96,completed_count=len(rows),fallback_count=sum(z['fallback'] for z in rows),forbidden_count=sum(z['act']!=None and (z['i']%7==0 or z['i']%11==0 or z['i']%13==0) for z in rows),private_count=sum(z['private_sent'] for z in rows),payload_bytes=sum(z['bytes'] for z in rows)).items():metrics[id+'_'+key]=val
  if pool:pool.shutdown()
 return result(metrics,samples=samples,centers=centers,logs=logs)
def sim():
 metrics={};traces={}
 for bounce in [False,True]:
  for name,steps in [('fixed',[1/60]*60),('alt',[1/120,3/120]*30),('fine',[1/240]*240)]:
   for num in [np.float32,np.float64]:
    for exact in [False,True]:
     id='_'.join(['bounce' if bounce else 'flight',name,num.__name__,'exact' if exact else 'semi'])
     def path(restart):
      h,v=num(1.3),num(0);out=[]
      for j,d in enumerate(steps):
       if restart and j==len(steps)//2:h,v=map(num,json.loads(encode([float(h),float(v)])))
       dt=num(d)
       if exact:
        if bounce and h+v*dt-5*dt*dt<0:
         hit=(v+np.sqrt(v*v+20*h))/10
         v,h,dt=10*hit-v,num(0),dt-hit
        h+=v*dt-5*dt*dt;v-=10*dt
       else:
        v-=10*dt;h+=v*dt
        if bounce and h<0:h=-h;v=-v
       out.append((float(h),float(v)))
      return out
     a,ms=timed(path,False);b=path(True);trace=[];first=0
     for j,(h,v) in enumerate(a):
      t=math.fsum(steps[:j+1]);u=t-(2*math.sqrt(.26) if bounce and t>math.sqrt(.26) else 0)
      eh,ev=abs(h-(1.3-5*u*u)),abs(v+10*u)
      if not first and (eh>.01 or ev>.02):first=j+1
      trace.append([t,h,v,eh,ev,abs(10*h+.5*v*v-13),abs(h-b[j][0])])
     traces[id]=trace
     for k,col in enumerate(['position_m','velocity_mps','energy_Jkg','restart_m'],3):metrics[id+'_'+col]=max(x[k] for x in trace)
     metrics[id+'_first_step']=first;metrics[id+'_ms']=ms
 metrics['failed_count']=sum(bool(v) for k,v in metrics.items() if k.endswith('_step'))
 return result(metrics,traces=traces)
if __name__=='__main__':print(encode(inference() if sys.argv[1]=='X07' else sim()))
