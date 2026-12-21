"""Assemble corrected modules without editing any historical source."""
from pathlib import Path
def apply(dst,initial=False):
 p=dst/'desktop.py'
 code=p.read_text()
 fixes=Path(__file__).with_name('corrections.py').read_text()
 if initial:fixes=fixes.split('# R1b additions')[0].rstrip()+'\n'
 def swap(a,b):
  nonlocal code
  if code.count(a)!=1:raise ValueError(a)
  code=code.replace(a,b)
 swap("if __name__=='__main__':",fixes+"\nif __name__=='__main__':")
 swap("elif rev==(16 if kind=='hybrid' else 0):store(path,'json',base)","elif rev==(16 if kind=='hybrid' else 0):checkpoint=copy.deepcopy(base)")
 swap("path.with_suffix('.tail').write_text(encode(events[16 if kind=='hybrid' else 0:]))","publish(path,checkpoint,events[16 if kind=='hybrid' else 0:])")
 swap("for e in json.loads(path.with_suffix('.tail').read_text())[:-1]:change(previous,e)","previous=timeline(path)[-2]")
 swap("s==expected and recovery[0]==expected","world_view(s)==expected and world_view(recovery[0])==expected")
 if not initial:
  swap('world_view(s)==expected and world_view(recovery[0])==expected','world_view(s,internal=True)==expected and world_view(recovery[0],internal=True)==expected')
 p.write_text(code)
 p=dst/'integrate.py'
 p.write_text(p.read_text().replace("world=s['world']","world=world_view(s['world'])"))
