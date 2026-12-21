"""Run from phase root. Requires curl and PyMuPDF for official notes."""
import csv,re,subprocess,hashlib,json
from pathlib import Path
import pymupdf
E=Path('24-evidence')
D=Path('23-datasets')
def acquire(name,url):
 p=E/name
 if not p.exists():subprocess.run(['curl','-fsSL','--max-time','90',url,'-o',str(p)],check=True)
 print(name,hashlib.sha256(p.read_bytes()).hexdigest())
 return p
def save(name,h,rows):
 with (D/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(h.split('|'));w.writerows(rows)
codes=list(csv.reader(acquire('isic.txt','https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_english_structure.txt').open()))[1:]
pdf=pymupdf.open(acquire('un.pdf','https://unstats.un.org/unsd/publication/seriesm/seriesm_4rev4e.pdf'))
pages=[p.get_text() for p in list(pdf)[79:]]
notes={}
for i,s in enumerate(pages):
 for c in re.findall(r'^(\d{4})\s+',s,re.M):
  if c in dict(codes):notes.setdefault(c,i+80)
print(len(notes),set(c for c,n in codes if len(c)==4)-notes.keys())
rows=[]
for c,n in codes:
 if c.isalpha():section=c
 level='section' if c.isalpha() else {2:'division',3:'group',4:'class'}[len(c)]
 rows.append(['IS'+c,'ISIC Rev.4',c,n,'ROOT' if c.isalpha() else 'IS'+(section if len(c)==2 else c[:-1]),level,section,'Global','UN1','UN2 PDF page '+str(notes[c]) if c in notes else 'See UN2 under '+c,'screened' if len(c)==4 else 'inventoried'])
save('global-industry-taxonomy','id|edition|code|activity_scope|parent|level|section|geography|source|inclusions_exclusions_reference|status',rows)
import zipfile,xml.etree.ElementTree as et
z=zipfile.ZipFile(acquire('bridge.xlsx','https://www.census.gov/naics/concordances/2017_NAICS_to_ISIC_4.xlsx'))
strings=[''.join(t.text or '' for t in n.findall('.//{*}t')) for n in et.fromstring(z.read('xl/sharedStrings.xml'))]
cross=[]
for row in et.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//{*}row'):
 a=['']*8
 for c in row.findall('{*}c'):
  t=c.findtext('{*}v','')
  if t:a[ord(c.get('r')[0])-65]=strings[int(t)] if c.get('t')=='s' else t
 cross.append(a)

bridge=[]
for i,(part,n,title,split,c,_,note,_) in enumerate(cross[1:],2):
 if not c:continue
 c=c.strip().zfill(4)
 if i in [24,46,75,191]:c={24:'012',46:'012',75:'014',191:'331'}[i]
 assert c in dict(codes),(i,c)
 bridge.append([f'XW{i}',n,title,part.strip() or 'whole','IS'+c,split.strip() or 'whole',note.strip() or 'Full NAICS definition','US1'])
save('industry-classification-crosswalk','id|naics2017|title|naics_part|industry|isic_part|scope|source',bridge)
print(len(bridge),len(set(r[4] for r in bridge)))
