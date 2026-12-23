"""Enumerate all minimal sets of later heads blocking an earlier one
when allowed to start from the union of possible minimum seeds.
Use the maximal non-blocking cases to certify exhaustiveness.
"""
from ring19 import A,G,U,T,R,C,S,chars,read,check,engine,index,strings,argparse,Counter,defaultdict,Path
from time19 import ranges
from gate18 import masks
from itertools import combinations
X='𗂌'
new=A|{X:A[X]+['𗃎𗕓𗄎']}
old={(x['甲'],x['乙'])for x in read('gate18_pairs')if x['十七订']=='1'}
E=old-{(x['禁字'],x['可免'])for x in read('late19_edges')}
R20=[(x,y)for x,y in R if (x,y)in E]
P={x for x in U if G[x]['最少解']!='不用'}
F=C-set('𗄡𗱓')
def proj(z,seed=P):
    close,possible,block=engine(z,set(),overrides=new)
    ix=index(z)
    def cut(y,ban,lost):
        g=block(lost-ban,ban,y)
        rest=set()
        for x in sorted(g):
            s=z[x]
            for j in range(1,len(s)):
                a,b=ix[s[:j]]-g,ix[s[j:]]-g
                if not a or not b or len(a|b)<2:continue
                c=a|b
                options=[t for t in (a,b)if t<=ban]
                if len(c-ban)==1:options.append(c&ban)
                rest.update(min(options,key=lambda q:(len(q-rest),len(q),chars(q))))
            for q in new.get(x,[]):
                if not (g|rest).intersection(q):rest.add(min(ban.intersection(q)))
        assert all(not possible(x,g|rest) for x in g) and not seed&g
        return frozenset(rest),g
    return close,cut
def dual(blocks):
    a={frozenset()}
    # Minimal transversals: any restoration hitting all known blocks
    # contains one of these. Reachability only increases under restoration.
    for b in sorted(blocks,key=lambda b:(len(b),chars(b))):
        if all(t&b for t in a):continue
        k={t for t in a if t&b}
        m={t|{x} for t in a if not t&b for x in b}
        for t in sorted(m,key=len):
            if not any(h<=t for h in k):k.add(t)
        a=k
    return a
def seek(z,layers,seed=P,verbose=True):
    close,cut=proj(z,seed)
    hits=defaultdict(dict)
    for i,g in enumerate(layers[:-2]):
        no=set.union(*layers[i+1:-1])
        lost=U-close(seed,no).keys()
        targets=g&lost
        if not targets:continue
        for a,y in E:
            if a in no and y in targets:hits[y][frozenset({a})]=''
        done=set()
        for r in range(18):
            tasks=defaultdict(list)
            for y in sorted(targets):
                for keep in dual(hits[y]):
                    if (y,keep)not in done:tasks[frozenset(no-keep)].append(y)
            if not tasks:break
            if verbose:print('at',i,len(targets),r,len(tasks),flush=True)
            _,holes=masks(z,new,seed,list(tasks),paired=True)
            for ban,ys in tasks.items():
                for y in ys:
                    k=(y,frozenset(no-ban))
                    if y not in holes[ban]:done.add(k);continue
                    if any(h<=ban for h in hits[y]):continue
                    b,u=cut(y,ban,holes[ban]|ban)
                    assert b and b not in hits[y]
                    hits[y][b]=chars(u)
        else:raise ValueError('too many')
    return {y:{c:s for c,s in a.items() if not any(d<c for d in a)}for y,a in hits.items()}

def plans(folder):
    base=ranges(folder)
    from early20 import post,RECEIPT,DEED
    from early19 import DEED as olddeed
    names,t=base['钱印月诗']
    def expand(paper=True,deed=''):
        used=set(); seq=[]; labels=[]
        def add(label,b):
            b=set(b)&U-used
            if b:labels.append(label);seq.append(b);used.update(b)
        for label,g in zip(names[:-1],t[:-1]):
            if label=='笛':
                add('愿',post(folder))
                if paper:add('券',RECEIPT+'𘓺𘃸𗍫𗰗𗤒')
            if label=='诗'and deed=='甲':add('契甲',DEED+olddeed)
            add(label,g)
        if deed=='乙':add('契乙',DEED+olddeed)
        return labels+['未'],seq+[U-used]
    return {'四组':base['四组'],'钱印月诗':base['钱印月诗'],'后序':expand(False),'后序纸券':expand(),'契1184':expand(True,'甲'),'契1196':expand(True,'乙')}

def run(folder,save):
    z=strings(folder)
    env=engine(z,set(),overrides=new)
    cuts=[];meta=[];restore=[];allsets=[]
    assert len(P)==1455 and len(E)==2059 and len(R20)==28
    base,miss=masks(z,new,P,sorted({x for x,y in old}))
    assert base==U and {(x,y)for x in miss for y in miss[x]}==E
    _,s0=masks(z,new,S,['𘝵'])
    assert not s0['𘝵']&{y for x,y in old-E}
    for key,(tags,order) in plans(folder).items():
        if key not in ('四组','钱印月诗','后序纸券','契1184'):continue
        print(key,flush=True)
        found=seek(z,order,verbose=False)
        rank={x:i for i,g in enumerate(order)for x in g}
        seen=Counter()
        tests=defaultdict(list)
        for y,blocks in sorted(found.items()):
            i=rank[y]
            later=set.union(*order[i+1:-1])
            for b,group in sorted(blocks.items(),key=lambda a:chars(a[0])):
                if len(b)>1:
                    h=set(group)
                    assert y in h and not h&P and not b&h and all(not env[1](x,h|b) for x in h)
                else:assert (next(iter(b)),y)in E
                cuts.append([key,y,tags[i],chars(b),len(b),' '.join(tags[rank[x]]for x in sorted(b)),group])
                seen[len(b)]+=1
            for allow in sorted(dual(blocks),key=chars):
                tests[frozenset(later-allow)].append((y,allow))
        _,holes=masks(z,new,P,list(tests),paired=True)
        _,zero=masks(z,new,S,list(tests),paired=True)
        for no,w in tests.items():
            for y,allow in w:
                assert y not in holes[no]
                restore.append([key,y,tags[rank[y]],chars(allow),len(no),int(y not in zero[no])])
        assert seen[1]==sum(rank[y]<rank[x]<len(order)-1 for x,y in E)
        meta.append([key,len(found),seen[1],sum(seen.values())-seen[1],*[seen[i] for i in range(2,10)],max(seen),sum(map(len,tests.values())),sum(t[0]==key and t[-1]==1 for t in restore)])
        print('cuts',meta[-1],flush=True)
    check('joint20','取法 早见字 早组 最小暂缓 数 迟组 联合闭组',cuts,save)
    check('joint20_summary','取法 早见字数 单禁 联合 二 三 四 五 六 七 八 九 最多 复核 例一可行',meta,save)
    check('joint20_release','取法 早见字 早组 晚组放行 其余暂缓数 例一可行',restore,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
