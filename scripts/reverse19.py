"""What do the 29 inverted comparisons alone cost?
The lower bound uses independent single-head prohibitions. The upper
bound uses simultaneous withholding, hence also gives a single schedule.
"""
from ring19 import (U,G,K,read,check,chars,Path,Counter,defaultdict,argparse,strings,
                    phases,R,engine,optimize,S)
from itertools import product
from math import prod

def run(folder,save):
    z=strings(folder)
    X=sorted({x for x,y in R})
    Y={y for x,y in R}
    assert len(X)==18 and len(Y)==29 and not set(X)&Y
    env=engine(z,set())
    close=env[0]
    need=[{y for u,y in R if x==u}for x in X]
    order=need+[U]
    s,p,h=optimize(z,env,order,set(),set(),barriers=[{x}for x in X]+[set()])
    assert len(p)==len(s)==647
    early=close(s,set(X))
    assert Y<=early.keys()
    cert=[]
    parts={}
    for j,(g,_,i,y)in enumerate(p,1):
        x=X[i-1]if i<len(order) else ''
        if x:
            assert not x in parts and need[i-1]<=g
            parts[x]=g
        cert.append([j,x,y,chars(g),chars(g&s)])
    assert len(parts)==18
    check('reverse19_cert','组号 单禁 追自 闭组 一例',cert,save)
    # Every group forces one extra start even if only one of its heads is required.
    cores=[]
    for i,v in enumerate(product(*(sorted(y)for y in need)),1):
        assert all(y in parts[x] for x,y in zip(X,v))
        cores.append([i,chars(v),' '.join(x+y for x,y in zip(X,v))])
    assert len(cores)==prod(map(len,need))
    check('reverse19_cores','例号 先见字 单禁及先见',cores,save)
    actual={t['字']:t for t in read('gate18_order')}
    meta=[]
    for x,y in sorted(R):
        prev={k for k in G[y]['须经字'] if k==x or x in G[k]['须经字']}
        def route(t):
            if t==x:return x
            return min((route(k)+t for k in G[t]['近前'] if k in prev),key=lambda q:(len(q),q))
        path=route(y)
        meta.append([x,y,G[x]['见组'],G[y]['见组'],path,len(path)-1,chars(parts[x]),chars(parts[x]&s),early[y][0],early[y][1],early[y][2],
                     actual[y]['供字'],actual[x]['供字']])
    check('reverse19','甲 乙 甲见 乙见 一条最短路 步 闭组 例给 遮甲组轮次 乙所取 切位 依四组乙取 依四组甲取',meta,save)
    print('cores',len(cores),Counter(t[5]for t in meta),flush=True)
    # There are 629 disjoint permanently closed sets and 18 further
    # disjoint sets, each closed as long as its specific late graph
    # is withheld. Each such set contains EVERY corresponding early head.
    assert len(p)-len(parts)==629 and {chars(g&s) for g,h,i,y in p if i==len(order)}==S
    assert U==close(S).keys()
    spans=[];impact=[];union=[]
    poly=[1]
    for x,q in zip(X,need):
        # One same base works for ANY subset. Even withholding every late
        # graph, this ONE addition alone unlocks all the matching early heads.
        add,=parts[x]&s
        reached=close(S|{add},set(X))
        assert q<=reached.keys() and add not in X
        union.append([x,add,chars(q),len(reached),' '.join(y+str(reached[y][0])for y in sorted(q))])
        mult=2**len(q)-1
        poly=[a+mult*b for a,b in zip(poly+[0],[0]+poly)]
        # Remove every test for x. All others still have a lower bound of 646.
        ban=set(X)-{x}
        trial=s-parts[x]
        if not (Y-q<=close(trial,ban).keys() and U<=close(trial).keys()):
            trial,_,_=optimize(z,env,[Y-q,U],set(),set(),barriers=[ban,set()])
        assert Y-q<=close(trial,ban).keys() and U<=close(trial).keys()
        # Only x withheld, for the matching single group.
        alone,units,_=optimize(z,env,[q,U],set(),set(),barriers=[{x},set()])
        assert len(alone)==len(units)
        print(x,len(trial),len(alone),flush=True)
        impact.append([x,chars(q),len(q),len(parts[x]),chars(parts[x]),chars(parts[x]&s),len(trial),chars(s-trial),chars(trial-s),len(alone),chars(S-alone),chars(alone-S)])
        for j,(g,_,i,y)in enumerate(units,1):
            spans.append([x,j,int(i==1),y,chars(g),chars(g&alone)])
    assert sum(poly)==2**29 and poly[-1]==prod(2**len(q)-1 for q in need)
    check('reverse19_union','所限甲 只添 先见乙 同遮十八所得 乙及轮次',union,save)
    check('reverse19_poly','涉及甲数 最少整字 约束子集数',[[i,629+i,v] for i,v in enumerate(poly)],save)
    check('reverse19_groups','甲 先见乙 字数 闭组数 闭组 全例给 独撤数 全例减 全例添 独留数 旧例减 旧例添',impact,save)
    check('reverse19_single','甲 序 禁甲 追自 闭组 所取',spans,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
