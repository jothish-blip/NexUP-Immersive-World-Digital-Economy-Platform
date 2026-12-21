"""One isolated dataset per temporary directory. Local research only."""
from desktop import *
kind=os.environ['BACKEND']
p=tmp/'dataset'
for line in sys.stdin:
 req=json.loads(line);op=req['op']
 if req['v']!=1:out='version'
 elif op=='put':
  store(p,kind,dict(schema=2,rev=1,data=req['data']));out='stored'
 elif not p.exists():out='missing'
 elif op=='erase':p.unlink();out='removed'
 elif op in ['get','export']:out=load(p,kind)['data']
 else:out='unknown'
 print(encode(out),flush=True)
