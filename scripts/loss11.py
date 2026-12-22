"""Counterfactual necessity under the rules of edition 1.9.0, before testing new cases."""
import argparse
from pathlib import Path
from collections import Counter, defaultdict
from early10 import ROOTS, D, U, OPS, NEW, W, CORE, read, check, segments, reach, strings, G1, G2

R=ROOTS-D
ALL=OPS|NEW
ANY=set.union(*W)-D
T={t['字']:t for t in read('tenth') if not t['途径']}

def chars(seq):
    return ''.join(sorted(seq))

def masks(z,ops,initial,exclude,paired=False):
    """Bit i is the run in which exclude[i] never becomes available.
    Each piece needs a supplier, their union needs at least two.
    Include an undeleted reference run at bit len(exclude).
    """
    allbits=(1<<(len(exclude)+1))-1
    banned=defaultdict(int)
    for i,key in enumerate(exclude):
        for x in (key if paired else (key,)):
            banned[x]|=1<<i
    keep={x:allbits^banned.get(x,0)for x in z}
    seen={x:keep[x] if x in initial else 0 for x in z}
    index=defaultdict(set)
    for x,s in z.items():
        for p in segments(s):
            index[p].add(x)
    cuts=defaultdict(list)
    for x,s in z.items():
        for j in range(1,len(s)):
            a,b=s[:j],s[j:]
            if index[a]-{x} and index[b]-{x} and len((index[a]|index[b])-{x})>=2:
                cuts[x].append((a,b))
    fun={x:list(ops.get(x,())) for x in z}
    while True:
        avail=defaultdict(int)
        many=defaultdict(int)
        # A pair of different pieces can have one common supplier.
        # Only then must we check for a second, distinct supplier.
        for p,donors in index.items():
            for y in donors:
                many[p]|=avail[p]&seen[y]
                avail[p]|=seen[y]
                if many[p]==allbits:break
        changed=False
        updated=seen.copy()
        for x,v in seen.items():
            if v==keep[x]:continue
            for a,b in cuts[x]:
                ok=avail[a]&avail[b]&keep[x]&~v
                if not ok:continue
                both=index[a]&index[b]
                for donor in both:
                    ok &= ~(seen[donor]&~(many[a]|many[b]))
                    if not ok:break
                v|=ok
                if v==keep[x]:break
            for donors in fun[x]:
                ok=keep[x]
                for u in donors:ok&=seen[u]
                v|=ok
            if v!=seen[x]:
                updated[x]=v
                changed=True
        if not changed:break
        seen=updated
    base={x for x,k in seen.items()if k>>len(exclude)}
    lost=defaultdict(set)
    for x in base:
        lack=allbits^seen[x]
        while lack:
            bit=lack&-lack
            lost[exclude[bit.bit_length()-1]].add(x)
            lack^=bit
    return base,{x:lost[x]-{x}for x in exclude}

def audit(path,save):
    z=strings(path)
    parts={x:segments(s) for x,s in z.items()}
    roots=sorted(R)
    old={r['字']:r['首见组'] for r in read('early10')}
    sets=[R,CORE-D,W[0]-D,ANY]
    runs=[]
    views=[]
    for name,start in zip(['无式','必给','例一','可起'],sets):
        base,drop=masks(z,ALL,start,roots)
        assert base==reach(z,parts,ALL,start).keys()
        assert max(map(len,drop.values()))<len(base)
        for x in {roots[0],roots[-1],'𗙀',max(roots,key=lambda t:len(drop[t]))}:
            assert base-drop[x]-{x}==reach(z,parts,ALL,start-{x}).keys()
        many=set.union(*drop.values())
        print(name,len(base),sum(bool(t)for t in drop.values()),sum(map(len,drop.values())),len(many),len(many&T.keys()),'max',[(x,len(drop[x]))for x in sorted(roots,key=lambda x:-len(drop[x]))[:4]])
        views.append((name,len(start),len(base),sum(bool(t)for t in drop.values()),sum(map(len,drop.values())),len(many),len(many&T.keys()),max(map(len,drop.values()))))
        runs.append((base,drop))
    assert all(len(b)==5989 for b,d in runs[2:])
    assert all(runs[3][1][x]<=runs[2][1][x] for x in R)
    check('loss11_sets','预给 字数 可达 牵连他字 逐项合计 去重字数 其中待考 单次最多',views,save)
    solo=defaultdict(set)
    for x,s in z.items():
        for a in s:solo[a].add(x)
    outputs=[]
    for x in roots:
        shape=z[x]
        private=''.join(p for p in shape if len(solo[p])==1)
        kind='单件' if len(shape)==1 else '专件' if private else '组合'
        outputs.append((x,shape,kind,private,old[x],*[len(d[x]) for b,d in runs],chars(runs[3][1][x]),chars(T.keys()&runs[3][1][x])))
    check('loss11','字 构件序 形类 独用件 前四组先见 无式组损 必给组损 例一损 可起组损 可起组所损 其中待考',outputs,save)
    rows=[]
    for x in sorted(U):
        deps=[chars(y for y in R if x in d[y])if x in b else '—' for b,d in runs]
        rows.append((x,old[x],T[x]['分组'] if x in T else '',*deps))
    check('loss11_back','字 所见 待考 无式组所需 必给组所需 例一所需 可起组所需',rows,save)
    print('classes',Counter(r[2] for r in outputs),'G',next(r[:9]for r in outputs if r[0]=='𗙀'))
    # Any character that can be initial is initial in at least one of the
    # 159 schedules. They can also be run with unions of alternatives.
    # Check all counterexamples found within a single optimal start set.
    print('T',[(r[0],r[-1])for r in rows if r[-1] and r[2]][:26])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    args=p.parse_args()
    audit(args.inputs,args.write)
