"""Recompute the global minimum and all dependencies after the twelfth review."""
import argparse
from collections import Counter,defaultdict
from pathlib import Path
from loss11 import U,R,read,check,strings,chars,segments,reach
from gate11 import rules,bounds,bracket,reduce_edges
from twig12 import P,E,G,T,B
from twelfth import fresh

def main(path,save):
    z=strings(path)
    ops=rules()|fresh('全')
    starts,state=bounds(z,ops,save,'gate12')
    pairs=bracket(z,ops,starts,'all',save,'gate12')
    near=reduce_edges(pairs)
    src=defaultdict(set)
    dst=defaultdict(set)
    for x,y in pairs:
        assert state[y][0]=='不用'
        src[y].add(x)
        dst[x].add(y)
    # Independently identify all no-recipe graphs by testing each cut.
    from twig12 import index
    ix=index(z)
    cannot=set()
    for x,s in z.items():
        if ops.get(x):continue
        for j in range(1,len(s)):
            u,v=ix[s[:j]]-{x},ix[s[j:]]-{x}
            if u and v and len(u|v)>1:break
        else:cannot.add(x)
    assert cannot==R-ops.keys() and all(state[x][0]=='必给'for x in cannot)
    tight={x for x in U if state[x][0]=='必给'}
    live=dst.keys()&cannot
    print('active',len(live),'lost',chars(B-live),'added',chars(live-B),'affected',len(set.union(*(dst[x]for x in live))))
    print('pairs',len(pairs),len(near),'lost',len(P-pairs),'added',len(pairs-P),'inverse lost',E-pairs)
    parts={x:segments(v) for x,v in z.items()}
    stages=[]
    for name,seed in [('无式',cannot),('必给',tight),('例一',starts[0])]:
        levels=reach(z,parts,ops,seed)
        stages.append(levels)
        print(name,len(seed),len(levels),len(levels.keys()&T.keys()),Counter(v[0]for v in levels.values()))
    data=[]
    for x in sorted(U):
        data.append([x,z[x],state[x][0],int(x in cannot),state[x][3],len(src[x]),chars(src[x]),len(dst[x]),chars(dst[x]),
            chars(y for y in src[x]if (y,x)in near),chars(y for y in dst[x]if (x,y)in near),G[x]['见组'],T.get(x,{}).get('分组',''),
            *[d[x][0]if x in d else ''for d in stages],int(x in live),int(x in B)])
    check('gate12','字 构件序 最少解 无式 例一起字 须经数 须经字 牵连数 牵连字 近前 近后 见组 待考 无式起步 必给起步 例一轮次 今有牵连无式 原72',data,save)
    out=[]
    for x,y in sorted(P|pairs):
        a,b=G[x]['见组'],G[y]['见组']
        cmp='缺'if not a or not b else '同'if a==b else '顺'if '瓜碑牌珠'.index(a)<'瓜碑牌珠'.index(b)else '逆'
        out.append([x,y,int((x,y)in P),int((x,y)in pairs),int((x,y)in near),a,b,cmp])
    print(Counter(v[-1]for v in out if v[3]))
    check('gate12_pairs','甲 乙 十订 十一订 去传递 甲见 乙见 先见',out,save)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    a=ap.parse_args()
    main(a.inputs,a.write)
