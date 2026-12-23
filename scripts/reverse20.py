"""Exact optimum for each subset of 28 inverse pairs and four
independent comparisons with U+1787C. Count distinct blocked families.
"""
from joint20 import R20,new,E
from ring19 import (U,S,strings,chars,engine,optimize,read,check,Path,argparse,
                    Counter,defaultdict,phases,G)
from itertools import combinations
from math import prod
def run(folder,save):
    z=strings(folder)
    env=engine(z,set(),overrides=new);close=env[0]
    X={a for a,b in R20}
    Y={b for a,b in R20}
    L=set('𗎊𘔴𘔺𘘡');target='𗡼'
    B=[set('𗎊𘔴𘘡'),set('𗎊𘔺𘘡')]
    assert len(X)==17 and len(Y)==28 and not X&L
    need=[{b for a,b in R20 if a==x}for x in sorted(X)]
    order=need+[{target},U]
    cert=[];summary=[];upper=[];poly=[1];table=[];trace=[]
    for q in B:
        bans=[{x}for x in sorted(X)]+[q,set()]
        seed,proof,_=optimize(z,env,order,set(),set(),barriers=bans)
        assert len(seed)==len(proof)==647
        count=Counter(i for _,_,i,x in proof)
        assert count[19]==629 and all(count[i]==1 for i in range(1,19))
        for j,(g,h,i,y)in enumerate(proof,1):
            assert i==19 or order[i-1]<=g
            cert.append([chars(q),j,chars(bans[i-1]),y,chars(g),chars(seed&g)])
    print('lower',len(cert),flush=True)
    before=S
    after=S-{'𘖗'}|set('𘖕𘟉')
    assert close(after).keys()==U
    extras={t['所限甲']:t['只添']for t in read('reverse19_union') if t['所限甲']in X}
    assert len(set(extras.values())-before-after)==17
    # Each lower bound is attained by a single compatible schedule.
    for x,g in zip(sorted(X),need):
        extra=extras[x]
        for label,base in [('常',before),('换',after)]:
            h=close(base|{extra},X|L)
            assert g<=h.keys(),(x,extra,label,g-h.keys())
            upper.append([label,x,extra,chars(g),len(h),' '.join(t+str(h[t][0])for t in sorted(g))])
        mult=2**len(g)-1
        poly=[a+mult*b for a,b in zip(poly+[0],[0]+poly)]
    counts=Counter()
    for n in range(5):
        for opt in combinations(sorted(L),n):
            group=set(opt)
            cost=int(any(b<=group for b in B))
            base=after if cost else before
            h=close(base,X|group)
            assert target in h
            need={target};seen=set()
            while need:
                x=min(need);need.remove(x);seen.add(x)
                k,q,t=h[x]
                assert all(h[u][0]<k for u in q)
                trace.append([chars(group),x,k,q,t])
                need.update(set(q)-seen)
            table.append([chars(group),chars(L-group),cost,len(base),len(base)+17,h[target][0],h[target][1],chars(seen&L)])
            counts[cost]+=1
    assert counts=={0:13,1:3}
    for i,k in enumerate(poly):
        summary.append([i,629+i,k,13*k,3*k,k*13+(poly[i-1]*3 if i else 0)])
    summary.append(['',647,0,0,0,poly[-1]*3])
    assert sum(t[-1]for t in summary)==2**32
    print('costs',summary[-2:],flush=True)
    # A simultaneous witness with both exceptional triples active.
    start=after|set(extras.values())
    h=close(start,X|L)
    assert Y|{target}<=h.keys()and close(start).keys()==U
    detailed=[]
    near=defaultdict(set)
    for a,b in E:near[b].add(a)
    for a,b in sorted(R20):
        todo=[a];paths={a:a}
        for x in todo:
            for y in sorted({j for i,j in E if i==x}):
                if y not in paths and not any(x in near[t]for t in near[y]):
                    paths[y]=paths[x]+y
                    todo.append(y)
        assert b in paths
        detailed.append([a,b,G[a]['见组'],G[b]['见组'],paths[b],len(paths[b])-1,extras[a],*h[b]])
    check('reverse20','甲 乙 甲见 乙见 最短路 步 先给 先写轮 取自 切位',detailed,save)
    check('reverse20_cert','另限 号 暂缓 指定 组员 取字',cert,save)
    check('reverse20_upper','底例 甲 单添 全组乙 先得数 乙轮次',upper,save)
    check('reverse20_cases','另限 未限 增数 单验最少 与二十八同验 轮次 取自 所经四字',table,save)
    check('reverse20_poly','甲数 最少 原二十八子集 不加另限代价 增一代价 达本行总数子集',summary,save)
    check('reverse20_paths','另限 字 轮次 供字 切位',trace,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
