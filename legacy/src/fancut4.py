"""Test recorded fanqie pairs against the same target's IDS in reading order."""
from bookwork import R,IDS,leaves,sound,S,level
from collections import defaultdict,Counter
from functools import lru_cache

@lru_cache(None)
def blocks(x):
    z=leaves(x)
    return frozenset(z[i:j]for i in range(len(z))for j in range(i+1,len(z)+1))

def solve():
    F={x for x in S if level(x)==5}
    us=defaultdict(set);ls=defaultdict(set)
    def cat(z):
        if len(R.get(z,()))!=1:return None,None
        r=R[z][0]
        return r[13] or None,(r[22],r[23])if r[22]and r[23]else None
    for z in IDS:
        a,b=cat(z)
        if a: us[a].add(z)
        if b: ls[b].add(z)
    wu=defaultdict(Counter);wl=defaultdict(Counter)
    for xx,rr in R.items():
        for r in rr:
            for j in (27,35,37):
                a,b=r[j:j+2]
                if a in IDS and b in IDS and xx not in (a,b):
                    wu[j,cat(a)[0]][a]+=1
                    wl[j,cat(b)[1]][b]+=1
    rows=[];matches={};fw=[];rv=[];eligible=0;avg=0;weighted=0;pool=Counter()
    audit=defaultdict(list)
    for x in sorted(F):
        z=leaves(x)
        for r in R[x]:
            for i,name in [(27,'文海'),(35,'合编首行'),(37,'合编次行')]:
                u,v=r[i:i+2]
                if u not in IDS or v not in IDS or x in (u,v):continue
                ref=name+' '+r[21 if i==27 else 33]
                rows.append((x,ref))
                sides=[(z[:j],z[j:])for j in range(1,len(z))]
                def ok(a,b):
                    return [(p,q)for p,q in sides if p in blocks(a) and q in blocks(b)]
                f=ok(u,v);b=ok(v,u)
                if b:rv.append([x,ref,v,u])
                A,B=cat(u)[0],cat(v)[1]
                n=m=h=g=0
                if A and B:
                    eligible+=1
                    upper=us[A]-{x};lower=ls[B]-{x}
                    n=len(upper)*len(lower)
                    U={a for a in upper if any(p in blocks(a)for p,q in sides)}
                    L={a for a in lower if any(q in blocks(a)for p,q in sides)}
                    m=sum(bool(ok(a,b)) for a in U for b in L)
                    avg+=m/n
                    cu,cl=wu[i,A],wl[i,B]
                    g=(sum(cu.values())-cu[x])*(sum(cl.values())-cl[x])
                    h=sum(cu[a]*cl[b]for a in U for b in L if cu[a]and cl[b]and ok(a,b))
                    weighted+=h/g
                audit[x].append([ref,u,v,n,m,g,h])
                if f:
                    fw.append(x)
                    if n:pool['obs']+=1
                    matches[x]=[ref,u,v,*f[0],n,m]
    assert set(matches)==set('𗜚𗟵𗬡𗹁𘊮𘎿')
    assert R['𗂋'][0][28]=='𘊮' and R['𗓮'][0][36]=='𘁂'
    return dict(pairs=len(rows),nt=len(set(x for x,r in rows)),rev=rv,cut=matches,eligible=eligible,observed=pool['obs'],avg=round(avg,3),wt=round(weighted,3),hits=len(fw),audit=audit)
if __name__=='__main__':
    r=solve();print({k:v for k,v in r.items()if k not in ('cut','audit')})
    for x in r['cut']:print(x,r['audit'][x])
