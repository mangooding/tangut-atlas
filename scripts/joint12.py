"""Check two simultaneous exclusions among every possible pair, for 95 + 16 + 1 targets.
The first proof and a second proof avoiding one ancestor bound the search from above.
No independence assumption. Lower bound by union of all possible starts.
"""
from pathlib import Path
from collections import defaultdict,Counter
import argparse
from twig12 import read,check,G,U,T,E,chars,segments,strings,rules
from gate11 import bounds
from loss11 import masks
from twelfth import fresh

def histories(z,parts,ops,w,x=''):
    got={c:set()for c in w if c!=x}
    frontier=set(got)
    seen=defaultdict(list)
    while frontier:
        for u in sorted(frontier):
            for p in parts[u]:
                if len(seen[p])<2:seen[p].append(u)
        nxt={}
        for y in U-got.keys()-{x}:
            q=z[y]
            for j in range(1,len(q)):
                a,b=seen[q[:j]],seen[q[j:]]
                if a and b and (a[0]!=b[-1] or a[-1]!=b[0]):
                    v=(a[0],b[-1])if a[0]!=b[-1]else(a[-1],b[0])
                    break
            else:
                v=next((t for t in ops.get(y,())if got.keys()>=set(t)),None)
            if v:nxt[y]=set(v).union(*(got[c]for c in v))
        frontier=nxt.keys()
        got.update(nxt)
    return got

def test(folder,save):
    z=strings(folder)
    ops=rules()|fresh('全')
    starts,state=bounds(z,ops,False,'gate12')
    targets=set(T)|{y for x,y in E}|{'𘙦'}
    parts={x:segments(s)for x,s in z.items()}
    one=histories(z,parts,ops,starts[0])
    assert set(one)==U
    impossible={(v['甲'],v['乙'])for v in read('gate12_pairs')if v['十一订']=='1'}
    known={(v['禁字'],v['所考字']):int(v['首次可免例'])for v in read('gate12_all')if v['首次可免例']}
    jobs=defaultdict(set)
    for y in targets:
        for x in one[y]:
            if (x,y) not in impossible:
                jobs[x,known.get((x,y),1)].add(y)
    candidates=set()
    proof=[]
    for (x,k),ys in sorted(jobs.items()):
        backup=histories(z,parts,ops,starts[k-1],x)
        for y in sorted(ys):
            assert y in backup and x not in backup[y]
            proof.append([y,chars(one[y]),x,k,chars(backup[y])])
            for b in backup[y]:
                if (b,y) not in impossible:candidates.add((chars((x,b)),y))
    print(len(targets),len(jobs),len(candidates),flush=True)
    check('joint12_proof','目标 例一所经 避开 改用例号 另一路所经',proof,save)
    def missing(w,cases):
        keys=sorted({p for p,y in cases})
        base,d=masks(z,ops,w,keys,paired=True)
        assert base==U
        return {(p,y) for p,y in cases if y in d[p]}
    lower=missing(set.union(*starts),candidates)
    unproved=candidates-lower
    counter={}
    for i,w in enumerate(starts,1):
        if not unproved:break
        nxt=missing(w,unproved)
        for pair in unproved-nxt:counter[pair]=i
        unproved=nxt
    print('certain',len(lower),'miss',len(unproved),'counter',len(counter),flush=True)
    assert ('𗅠𘖂','𘙦')in lower
    check('joint12_test','禁两字 目标 并集亦失 可免例',[[p,y,int((p,y)in lower),counter.get((p,y),'')]for p,y in sorted(candidates)],save)
    rows=[]
    for y in sorted(targets):
        single=chars(x for x,c in impossible if c==y)
        double=sorted(p for p,c in lower if c==y)
        pending=sorted(p for p,c in unproved if c==y)
        rows.append([y,T.get(y,{}).get('分组',''),G[y]['见组'],single,len(double),' '.join(double),' '.join(pending),chars(one[y])])
    check('joint12','字 原组 先见 一禁必经 二禁组数 二禁必失 尚未定 例一所经',rows,save)
    print('targets',len(rows),sum(r[4]>0 for r in rows),sum(r[4]>0 for r in rows if r[0]in T))
    print([(r[0],r[5])for r in rows if r[4]][:22])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    test(a.inputs,a.write)
