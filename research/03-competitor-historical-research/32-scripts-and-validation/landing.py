from pathlib import Path as P
import csv,subprocess,concurrent.futures,re,html,hashlib
def fetch(row):
 i,kind,host,org,reason=row.split(' ',4)
 url='https://'+host
 r=subprocess.run(['curl','-LsS','--max-time','16','--max-filesize','5500000','--proto','=https','-w','\n%{http_code} %{url_effective}',url],capture_output=True)
 s,_,stat=r.stdout.decode(errors='replace').rpartition('\n')
 def clean(x):return ' '.join(html.unescape(re.sub('<[^>]+>',' ',x)).split())
 m=re.search(r'<title[^>]*>(.*?)</title>',s,re.I|re.S)
 title=clean(m[1])[:150] if m else ''
 desc=''
 for tag in re.findall('<meta [^>]+>',s,re.I):
  if re.search(r'(name|property)=["\x27](og:)?description',tag,re.I):
   v=re.search('content="([^"]+)"',tag)
   if v:desc=clean(v[1])[:140];break
 label='Page only' if stat.startswith('200') and title and not re.search('error|not found|denied|just a moment|captcha|blocked|unavailable|for sale|security check|verification|access forbidden|please wait|hold on',title,re.I) else 'Unresolved'
 return ['L'+i,'C'+i,url,stat[:3],stat[4:],title,desc,label,__import__('datetime').date.today().isoformat(),'Publisher page only. No corporate or service status inference.']
with concurrent.futures.ThreadPoolExecutor(6) as t:rows=list(t.map(fetch,P('30-evidence/scope.txt').read_text().splitlines()))
with open('30-evidence/landing.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['id','candidate','requested','http','final','title','scope_excerpt','verification','checked','limit']);w.writerows(rows)
print(len(rows),sum(x[7]=='Page only' for x in rows))
