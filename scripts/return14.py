"""Can the replaced letters themselves be recovered? Frozen v1.12 rules.
Each designated letter may have one anonymous, contiguous fragment.
An expanded source keeps the SAME identity. A piece cannot satisfy a named rule.
"""
import argparse
from loss11 import masks
from twig12 import recover
from epoch13 import U,read,chars,check,strings,index,E,C,phases,closed_inputs,dating,baseline,O as O12,segments,close,defaultdict,Counter
from pathlib import Path
from thirteenth import fresh
O=O12|fresh('全')
X,Y='𘓦𘓧'
T={r['字']:r for r in read('thirteenth')if r['级别']=='待证'}
G={r['字']:r for r in read('gate13')}
S={x for x in U if G[x]['例一起字']}
A={x for x in U if G[x]['最少解']!='不用'}
P={(r['甲'],r['乙'])for r in read('gate13_pairs')if r['十二订']=='1'}
B={x for x in U if G[x]['今有牵连无式']=='1'}

def play(z,ops,seed,token,ban=frozenset()):
    """Synchronous construction. A token and its restored letter can never
    supply two independent sides. Log pre-letter supplies explicitly."""
    known=set(seed)-ban
    seen=defaultdict(dict)
    hist={x:(0,'','','','')for x in known}
    def install(x,s,role):
        for p in segments(s):
            seen[p][x]=role
    for x,p in sorted(token.items()):install(x,p,'段')
    batch=known
    i=0
    while True:
        for x in sorted(batch):install(x,z[x],'字')
        i+=1
        nxt=set()
        for x in U-known-ban:
            q=z[x]
            for k in range(1,len(q)):
                a,b=seen[q[:k]],seen[q[k:]]
                if not a or not b:continue
                pair=next(((u,v)for u in a for v in b if u!=v),None)
                if pair:
                    u,v=pair
                    hist[x]=(i,u+v,k,a[u]+b[v],q[:k]+' '+q[k:])
                    break
            else:
                rule=next((g for g in ops.get(x,())if set(g)<=known),None)
                if not rule:continue
                hist[x]=(i,rule,'','补案','')
            nxt.add(x)
        if not nxt:break
        batch=nxt
        known=known|nxt
    for x,(i,d,k,t,p)in hist.items():
        if k:
            assert len(set(d))==2 and p.replace(' ','')==z[x]
            for c,r,f in zip(d,t,p.split()):
                if r=='段':assert f in token[c] and (c not in hist or hist[c][0]>=i)
                else:assert f in z[c]and hist[c][0]<i
        elif d:assert d in ops[x]and all(hist[c][0]<i for c in d)
    return hist

def run(folder,save):
    z=strings(folder)
    ix=index(z)
    # A admits either X or Y. We replace Y, so X must not be given.
    # For each trial, give all other possible starts. Any unexpanded
    # pieces of other starts are subsets of those full identities.
    assert C.keys()<=S and (X not in S) and A>=set(C)
    full,lost=masks(z,O,A-{X},sorted(C))
    assert full==U
    best={}
    trials=[]
    for x in sorted(C):
        h=lost[x]|{x}
        for p in sorted(segments(z[x])-{z[x]},key=lambda s:(len(s),s)):
            # While x is unavailable, * stands in for its sole fragment.
            # Once x is restored, its presence is all this test asks.
            ok=x in recover(z,O,ix,h,set(),p)
            trials.append([x,z[x],C[x],p,int(ok)])
            if ok:best.setdefault(x,p)
    print('cannot',chars(C.keys()-best.keys()),'retain',chars(x for x,p in best.items()if C[x]==p),flush=True)
    w=(S-set('𘁩𗨅'))|set('𗴅𗝲')
    assert len(w)==len(S) and close(z,O,w,set())==U
    one=play(z,O,w-C.keys(),C)
    allin=play(z,O,w-best.keys(),best)
    print('original',len(one),chars(C.keys()&one.keys()),'adjusted',len(allin),chars(U-allin.keys())[:45],sum(map(len,best.values())),flush=True)
    assert allin.keys()==U
    table=[]
    for x,s in sorted(C.items()):
        i,d,k,t,p=allin[x]
        b=best.get(x,'')
        table.append([x,z[x],s,int(x in one),b,len(b)if b else '',i,d,k,t,p,chars(c for c in z[x]if len(ix[c])==1)])
    check('return14','字 原形 原短段 短段可返 最短另给 件数 轮次 供者 切位 身份 两段 独有件',table,save)
    check('return14_test','字 原形 原短段 试段 并集可返',trials,save)
    check('return14_order','字 轮次 供者 切位 身份 两段',[[x,*allin[x]]for x in sorted(U,key=lambda c:(allin[c][0],c))],save)
    print('only',Counter(v[3]for v in allin.values()),'steps',Counter(v[0]for v in allin.values()),'length',Counter(map(len,best.values())))
    print('lost forms',[(x,z[x],C[x])for x in C if x not in best])
    print('special',[(r[0],r[4:])for r in table if r[0]in '𗃡𘖻𗪛𘓧𗈖𗫘'])
    print('X',allin[X])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
