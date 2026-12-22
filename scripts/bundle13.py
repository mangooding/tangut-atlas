"""Simultaneous replacement of all 53 roots, and the 60 two-donor obstructions.
Uses the unmodified v1.11.0 rules. A segment is one anonymous source.
"""
import argparse
from pathlib import Path
from collections import Counter
from itertools import product
from epoch13 import U,T,chars,read,check,J,S,A,O,C,index,segments,strings
from twig12 import recover
from loss11 import masks
from lock12 import close

def run(path,save):
    z=strings(path)
    assert C.keys()<=S and len(set(C.values()))==len(C)==53
    tokens={'*'+x:s for x,s in C.items()}
    assert all(s in z[x]and s!=z[x]for x,s in C.items())
    def missing(w):
        return U-C.keys()-close(z|tokens,O,(w-C.keys())|tokens.keys(),set(C))
    lost=missing(S)
    # To improve on S, AT LEAST ONE added letter must be unreachable.
    # Trying every such letter in the union, even before removing any,
    # proves no one-for-one change to any minimum solution can succeed.
    assert lost&A==set('𗴅𘛬𗝲𘑟')
    tests={x:missing(S|{x})for x in sorted(lost&A)}
    assert all(tests.values())
    assert not tests['𗴅']&tests['𗝲'] and tests['𗴅']|tests['𗝲']==lost
    print('missing',len(lost),chars(lost&T.keys()),Counter(len(t)for t in tests.values()))
    starts=[]
    good=[]
    for variant in product('𘛭𘛬','𘁩𗴅','𗨅𗝲𘑟'):
        w=S-set('𘛭𘁩𗨅')|set(variant)
        assert len(w)==len(S)and close(z,O,w,set())==U
        left=missing(w)
        if not left:good.append(w)
        starts.append([''.join(variant),chars(w-S),chars(S-w),len(w)-len(C),len(U)-len(C)-len(left),chars(left),chars(left&T.keys())])
    assert min(len(w-S)for w in good)==2
    check('bundle13','三处起字 新添 撤去 保留起字 可得整字 尚缺 其中原77',starts,save)
    # Delete just one of the 53 virtual suppliers from a successful start.
    # This does not test an unrestricted global inventory of components.
    w=good[0]
    detail=[]
    for x,v in sorted(C.items()):
        left=U-C.keys()-close(z|tokens,O,(w-C.keys())|(tokens.keys()-{'*'+x}),set(C))
        assert left
        detail.append([x,z[x],v,len(v),len(left),chars(left),chars(left&T.keys()),chars(w-S),chars(S-w)])
    check('bundle13_roots','字 原形 片段 件数 再缺数 再缺字 其中原77 新添 撤去',detail,save)
    ix=index(z)
    pairs=sorted({p for p,y in J})
    def trials(start):
        full,holes=masks(z,O,start,pairs,True)
        assert full==U
        result={}
        for p in pairs:
            assert set(p)<=holes[p]
            for x in p:
                for s in sorted(segments(z[x]),key=lambda t:(len(t),t)):
                    result[p,x,s]=recover(z,O,ix,holes[p],set(p),s)
        return result
    big,first=trials(A),trials(S)
    rows=[]
    for p,y in sorted(J):
        a,b=p
        def best(x):
            valid=[s for q,u,s in big if p==q and x==u and y in big[p,x,s]]
            return [s for s in valid if len(s)==len(valid[0])]
        u,v=best(a),best(b)
        same=sorted(set(u)&set(v))
        label='同段'if same else '异段'if u and v else '仅甲'if u else '仅乙'if v else '无'
        matched=all(y in first[p,x,s] for x,ss in [(a,u),(b,v)]for s in ss)
        rows.append([a,b,y,T.get(y,{}).get('分组',''),z[a],z[b],' '.join(u),' '.join(v),' '.join(same),label,int(matched)])
    assert len(rows)==60
    check('bundle13_joint','甲 乙 目标 原组 甲形 乙形 甲最短 乙最短 共段 判别 例一均可',rows,save)
    print('solutions',len(good),'classes',Counter(r[-2]for r in rows),'missed',[(r[0]+r[1],r[2]) for r in rows if not r[-1]])
    print('loss',Counter(r[4]for r in detail),sum(len(r[5])for r in detail))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
