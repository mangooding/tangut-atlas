"""Ablation with a single anonymous graphic fragment, on the frozen 1.10 graph."""
from pathlib import Path
from collections import defaultdict,Counter
import argparse
from loss11 import U,check,read,chars,segments,strings, masks
from gate11 import rules,reduce_edges

G={r['字']:r for r in read('gate11')}
P={(r['禁字'],r['所考字'])for r in read('gate11_pairs')if r['十订']=='1'}
E={(r['禁字'],r['所考字'])for r in read('gua11_compare')if r['司名']=='原' and r['先见']=='逆'}
T={r['字']:r for r in read('eleventh')if r['级别']=='待证'}
B={x for x in U if G[x]['无式']=='1' and int(G[x]['牵连数'])}
maximum={x for x in U if G[x]['最少解']!='不用'}
def index(z):
    ix=defaultdict(set)
    for x,q in z.items():
        for s in segments(q):ix[s].add(x)
    return ix

def recover(z,ops,ix,blocked,prohibit,token='',plus=''):
    """From a known closure, release plus and/or allow one source *.
    No lexical/special rule may substitute * for a named donor.
    """
    left=set(blocked)-set(plus)
    allowed=segments(token)
    def supply(s):
        return (ix[s]-left)|({'*'}if s in allowed else set())
    def ok(y):
        if any(left.isdisjoint(v)for v in ops.get(y,())):return True
        q=z[y]
        for j in range(1,len(q)):
            a=supply(q[:j])
            if not a:continue
            b=supply(q[j:])
            if b and len(a|b)>1:return True
        return False
    while True:
        new={y for y in left-prohibit if ok(y)}
        if not new:return set(blocked)-left
        left-=new

def examine(path,save):
    z=strings(path)
    ix=index(z)
    ops=rules()
    src={x for x,y in P}
    base,miss=masks(z,ops,maximum,sorted(src))
    assert base==U and {(x,y)for x in miss for y in miss[x]}==P
    edges=reduce_edges(P)
    rows=[]
    bases=[]
    for x in sorted(src):
        lost=miss[x]
        left=lost|{x}
        assert not recover(z,ops,ix,left,{x})
        restored={p:recover(z,ops,ix,left,{x},p)for p in sorted(segments(z[x]),key=lambda t:(len(t),t))}
        allok=[p for p,s in restored.items()if s==lost]
        if x in B:
            bases.append([x,z[x],G[x]['见组'],len(lost),chars(lost),chars(lost&T.keys()),
                    len(allok[0])if allok else '',' '.join(p for p in allok if len(p)==len(allok[0])),
                    chars(lost-restored[z[x]]), sum(1 for p,s in restored.items()if p!=z[x]and s==lost)])
        for y in sorted(lost):
            good=[p for p,s in restored.items()if y in s]
            m=len(good[0])if good else ''
            label='字名'if not good else '全形'if m==len(z[x])else '一件'if m==1 else '局部'
            rows.append([x,y,z[x],z[y],int((x,y)in edges),int(x in B),int((x,y)in E),int(y in T),m,
                         ' '.join(p for p in good if len(p)==m),label])
    assert len(rows)==1687 and len(bases)==72
    check('twig12','甲 乙 甲形 乙形 邻接 入72 逆见 入95 最短 最短各段 所需',rows,save)
    check('twig12_roots','字 构件序 先见 牵连数 牵连字 其中待考 同时恢复最短 最短各段 给全形仍失 严格短段可全复数',bases,save)
    # A solution found on the maximal set may be an artefact of pooling.
    # Exhibit a genuine minimum set for each shortest fragment when possible.
    from gate11 import bounds
    witnesses,state=bounds(z,ops,False)
    todo=defaultdict(set)
    for x,y,*_,tokens,k in rows:
        for token in tokens.split():todo[x].add((token,y))
    for x,_,_,_,_,_,_,tokens,*_ in bases:
        for token in tokens.split():todo[x].add((token,''))
    found=[]
    for i,start in enumerate(witnesses,1):
        if not todo:break
        _,holes=masks(z,ops,start,sorted(todo))
        for x,items in list(todo.items()):
            for token in sorted({p for p,y in items}):
                good=recover(z,ops,ix,holes[x]|{x},{x},token)
                for p,y in list(items):
                    if p==token and (y in good if y else miss[x]<=good):
                        found.append([x,y or '全组',p,i])
                        items.remove((p,y))
            if not items:del todo[x]
    print('not witnessed',len(todo),sum(map(len,todo.values())),str(list(todo.items())[:1])[:100])
    check('twig12_proof','甲 乙 所给片段 十订最小解例号',sorted(found),save)
    groups=[]
    for label,col in [('全表',None),('邻接',4),('七十二',5),('逆见',6),('待考',7)]:
        a=[r for r in rows if col is None or r[col]]
        groups.append([label,len(a),*[sum(r[-1]==k for r in a)for k in ('一件','局部','全形','字名')]])
    check('twig12_count','范围 对数 单件短段 多件短段 须给全形 全形亦不足',groups,save)
    print(groups,Counter('不可' if not r[6]else '全' if r[6]==len(r[1])else '短'for r in bases))
    print([(r[0]+r[1],r[-2],r[-1])for r in rows if r[6]])
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    a=ap.parse_args()
    examine(a.inputs,a.write)
