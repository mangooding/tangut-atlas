"""N5031 表格图片列与左边码位栏按物理行对齐，不从字义猜测有无见例。"""
from pathlib import Path
import pypdfium2 as pdf
import re,json
from collections import defaultdict
root=Path(__file__).parent
p=pdf.PdfDocument(root/'n5031.pdf')
seen=defaultdict(list)
for i in [*range(46,100),108,109,110,111]:
 pg=p[i-1];tx=pg.get_textpage()
 needle=tx.search('ZZZ');h=needle.get_next()
 if not h:continue
 z=tx.get_charbox(h[0])[0]+7
 assert 315<z<352,(i,z)
 rows=[]
 st=tx.get_text_range(0,tx.count_chars())
 for cp in sorted(set(re.findall(r'\b1[78][0-9A-Fa-f]{3}\b',st))):
  u=tx.search(cp)
  while match:=u.get_next():
   l,b,r,t=tx.get_charbox(match[0])
   if 51<l<76:rows.append((chr(int(cp,16)),(b+t)/2))
 for o in pg.get_objects():
  if o.type!=3:continue
  l,b,r,t=o.get_bounds();x=(l+r)/2;y=(b+t)/2
  if abs(x-z)<8:k='掌'
  elif abs(x-z+(51 if i>=108 else 43))<7:k='杂'
  else:continue
  d=sorted((abs(line-y),c)for c,line in rows)
  if not d or d[0][0]>12:continue
  a,c=d[0]
  if len(d)>1 and d[1][0]<20:continue
  if c=='𘄹'and i in [88,96]:c='𘴅'
  if c=='𗼍'and i<61:c='𘴂'
  seen[c].append([i,k])
(root/'plates.json').write_text(json.dumps(seen,ensure_ascii=False),encoding='utf8')
from bookwork import *
print(len(seen),Counter(k for r in seen.values()for n,k in r))
print([(x,eng(x)[:12],seen[x],level(x))for x in sorted(S&seen.keys())])
print([(x,seen[x])for x in '𗿼𗥛𗟂𗼝𗗹𗿱𗱸𘞉𗿳𗿒𘜶𘄹𘴅𗿇'])
