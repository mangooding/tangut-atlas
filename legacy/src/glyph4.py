"""在同一贻安堂本中找相似墨迹。既不以机器字头代替原文，也不计为用例。"""
from folio import *
def atlas():
 cuts=json.loads((root/'cut4.json').read_text(encoding='utf8'))
 g=json.loads((root/'grid4.json').read_text(encoding='utf8'))
 items={(d['n'],d['c'],d['i']):d for d in g}
 x=norm(np.load(root/'query4.npy'))
 keep=[]
 for j,(k,f,meta) in enumerate(cuts):
    a,b,w,h=meta[3:];n,c,i=k
    if (n,c)==(7,4) and b>780 or (n,c)==(8,3) and f=='a' and not 640<b<850:continue
    if (n,c)in [(9,5),(12,3),(30,4)]:continue
    d=items[tuple(k)]
    if (n,c,i)==(14,4,4)or(n,c,i)==(14,4,5):
        if f=='m':continue
    keep.append(j)
 xx=x[keep];M=xx@xx.T;np.fill_diagonal(M,-1)
 out=[]
 for t,j in enumerate(keep):
    k,f,m=cuts[j];a,b,w,h=m[3:];l=M[t]
    nn=np.argpartition(-l,5)[:5]
    rel=[[int(s),round(float(l[s]),3)]for s in sorted(nn,key=lambda s:-l[s]) if l[s]>.53]
    out.append([*k,f,a,b,w,h,rel])
 (root/'shapes4.json').write_text(json.dumps(out,separators=(',',':')),encoding='utf8')
 print(len(out),sum(bool(v[-1])for v in out))
if __name__=='__main__':atlas()
