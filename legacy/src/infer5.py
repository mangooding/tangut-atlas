from edition5 import D,F,J,root,Counter,defaultdict,ts,oldkey,edition,L,W,P,T,ll,ww
from bookwork import IDS,leaves,R,sound,valid
from parts4 import rr
import itertools,math,re,json,gzip,unicodedata
from functools import lru_cache
from cross4 import han
S={t['form']:t for t in json.load(gzip.open(root/'tdo5.gz'))}
E={k:v for p in sorted(root.glob('tdo5-examples-*.gz'))for k,v in json.load(gzip.open(p)).items()}
nodes={t[0]:t for t in D['nodes']}
assert len(F)==409 and len(E)==7819 and len(S)==6145
Z={x:leaves(x) for x in sorted(valid) if x in IDS and leaves(x)}
def mark(x):
 v=S.get(x,{}).get('zh',[])
 return ' '.join(v)
def terms(x):
 a=mark(x)
 if not a or '暫無' in a:return set()
 r=set()
 for m in re.split('[^\u3400-\u9fff]+',a):
    k=han(m)
    if 1<=len(k)<=5 and k not in {'代词','动词','名词','形容词','译音','姓氏','人名','地名','语气词','副词','未识','不识','不详','汉语借词','拟声词','助词','介词','量词','数词','连词','形容','族名','所属不详','专用','义不详','音义不详','意不详','译义','助动词','用在','用于','译','音','词头','专名','词缀','词尾','动词后缀'}:r.add(k)
 return r
def syl(x):
 t=rr(x)
 return t if t and len(t)==2 else ('','')
def bits(s):
 return {s[i:j]for i in range(len(s))for j in range(i+1,len(s)+1)}
def subseq(a,b):
 it=iter(b)
 return all(c in it for c in a)
B={x:bits(u)for x,u in Z.items()}
U={x:syl(x) for x in Z}
TAGS={x:terms(x)for x in Z}
byc=defaultdict(set);byt=defaultdict(set);freq=Counter()
for x in Z:
 for v in B[x]:byc[v].add(x)
 for t in TAGS[x]:byt[t].add(x);freq[t]+=1
def fan5(x):
 z=Z[x];out=[];partial=[]
 for row in D['fan']['audit'].get(x,[]):
    ref,u,v=row[:3]
    if u not in Z or v not in Z:continue
    for n in range(1,2**len(z)-1):
        idx=[j for j in range(len(z))if n>>j&1]
        a=''.join(z[j] for j in idx); b=''.join(z[j]for j in range(len(z))if j not in idx)
        if subseq(a,Z[u]) and subseq(b,Z[v]):
            k='隔取' if a+b==z and (a not in B[u]or b not in B[v])else '交错'
            out.append([ref,u,v,a,b,k,[j+1 for j in idx]])
    for i in range(1,len(z)):
        for j,y in enumerate((u,v)):
            kept,missing=(z[:i],z[i:])if j==0 else (z[i:],z[:i])
            if kept not in B[y] or len(kept)==1 and len(byc[kept])>90:continue
            if not U[x][1-j]:continue
            others=[k for k in sorted(byc[missing]-F) if U[k][1-j]==U[x][1-j] and k not in [u,v] and len(Z[k])>len(missing)]
            if not others:continue
            yes=U[x][j]==U[y][j]
            if not yes:continue
            partial.append([ref,u,v,kept,missing,j,''.join(others),len(byc[kept]),len(byc[missing])])
 return out,partial
def rel(x):
 z=Z[x];a=TAGS[x];b=U[x]
 res=[];poss=set().union(*(byc[v]for v in set(z)))-{x}
 for y in sorted(poss):
    t=Z[y];shared=sorted(B[x]&B[y],key=lambda k:(-len(k),len(byc[k]),k))[0]
    pairs=sorted(k for k in a&TAGS[y]if 1<freq[k]<=14)
    if pairs and ('譯音'in mark(x)or '譯音'in mark(y)):pairs=[]
    whole=z in t or t in z
    sx=U[y];same=bool(b[1]and b==sx)
    j=next((i for i in range(len(z))if z[:i]+z[i+1:]==t[:i]+t[i+1:] and len(t)==len(z)),None)
    op='换' if j!=None and z!=t else '含'if whole else '留'
    lt=len(byc[shared])
    if pairs and (op in '换含' or len(shared)>1 or lt<=70):res.append([y,op,shared,lt,'、'.join(pairs),'同词义项'])
    elif same and (op in '换含'or len(shared)>1 or lt<=170):res.append([y,op,shared,lt,b[0]+b[1],'同拟音'])
    elif whole and len(shared)>1 or len(shared)>=2 and lt<=25 and op=='换':
        sim=[i for i in range(2) if b[i]and b[i]==sx[i]]
        if sim:res.append([y,op,shared,lt,b[sim[0]],'音节前段' if sim[0]==0 else '韵调'])
 return res
if __name__=='__main__':
 aa=defaultdict(list)
 for x in sorted(F):
    a,b=fan5(x);r=rel(x)
    if a:aa['fan'].append([x,a])
    if b:aa['part'].append([x,b])
    if r:aa['rel'].append([x,r])
 print([(k,len(v))for k,v in aa.items()])
 print(aa['fan'][:12]);print(aa['part'][:6])
 print([''.join([x,D['rec'][x]['g'],'-',y, D['cross'][y][0],field,val]) for x,r in aa['rel']for y,op,f,n,val,field in r][:34])
stop=set('𘃞𗗙𘘥𗫂𗙏𗏆𗟲𘟂𗋚𗅉')
def within():
 heads=defaultdict(list);tests=defaultdict(list)
 for eid,v in E.items():
    z=v['text'];x=z[0]
    if x in F and v['work']=='文海宝韵' and z[1:2]=='𗫂':
        heads[x].append([v['location'],z[2:],eid])
 def go(x,line):
    s=Z[x];ys=[(i,y)for i,y in enumerate(line) if y in B and y not in stop and y!=x]
    return [(u,v,s[:j],s[j:],iv-iu)for j in range(1,len(s))for iu,u in ys if s[:j]in B[u]for iv,v in ys if u!=v and s[j:]in B[v]]
 for x in heads:
    for loc,line,eid in heads[x]:
        matches=go(x,line)
        if matches:
            tests[x].append([loc,line,eid,matches])
 return heads,tests,go
def summarize():
 h,t,g=within();print(len(h),len(t))
 for x,k in sorted(t.items()):
    v=k[0];print(x,D['rec'][x]['g'][:7],v[0],v[1][:18],'/'.join(a+b+'='+c+'·'+d for a,b,c,d,n in v[3][:4]))
if __name__=='__main__':summarize()
