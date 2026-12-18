import sys,subprocess,json
data=[dict(t=t,xyz=[t,-t,t%3]) for t in range(40)]
ref=json.loads(json.dumps(data))
def call(*ops):
 requests=[dict(v=int(op!='bad'),op=op if op!='bad' else 'get',**({'data':data} if op=='put' else {})) for op in ops]
 output=subprocess.check_output([sys.executable,'-B','provider.py'],input=''.join(json.dumps(x)+'\n' for x in requests),text=True)
 return [json.loads(s) for s in output.splitlines()]
first=call('get','bad','put')
second=call('get','export','erase')
last=call('get')
print(json.dumps(dict(reference=ref,observed=first+second+last,ok=first+second+last==['missing','version','stored',ref,ref,'removed','missing'])))
