from bridge import *
import numpy as np
meta=json.loads((base/'meta.json').read_text(encoding='utf8'))
T=np.load(base/'relevance.npy')
S={x for x in isol if stage(x)==4}
ranks=[]
for n,l,gl,xx in palm:
 c='右中左'.index(l[2])+1+(3 if l[0]=='左' else 0); row='一二三四五'.index(l[-1])
 w=[i for i,(a,b,r,x,y,w,h) in enumerate(meta) if a==n and b==c and r=='词' and abs(y+h/2-(512+228*row))<102]
 for z in xx:
  rank=min([int((T[i]>T[i,ord(z)-0x17000]).sum())+1 for i in w] or [9999]);ranks.append([z,n,c,row+1,rank])
print(len(ranks),[sum(r[-1]<=j for r in ranks) for j in [1,5,10,50]])
hits=sorted([(float(T[i,k]),chr(0x17000+k),i) for i,k in enumerate(T.argmax(axis=1)) if chr(0x17000+k) in S],reverse=True)
(base/'rasterhits.json').write_text(json.dumps([[z,*meta[i]] for s,z,i in hits],ensure_ascii=False),encoding='utf8')
out=[]
def example(z,i):
 n,c,a,x,y,w,h=meta[i]
 out.append([z,n,c,a,x,y,w,h,i])
for s,z,i in hits[:24]:example(z,i)
for n,c,y,z in [(28,6,710,'𗉒𗉃'),(28,6,940,'𗉒'),(40,1,940,'𗫪'),(41,5,940,'𗏍𘙙'),(11,3,1440,'𘊽𗵆'),(11,4,1200,'𘉒𘀹')]:
 j=min((abs(m[4]+m[6]/2-y),j) for j,m in enumerate(meta) if m[:3]==[n,c,'词'])[1]
 example(z,j)
for s,z,i in hits[24:42]:example(z,i)
(base/'check.json').write_text(json.dumps(out,ensure_ascii=False),encoding='utf8')
(base/'ocrcheck.json').write_text(json.dumps([len(hits),ranks],ensure_ascii=False),encoding='utf8')
