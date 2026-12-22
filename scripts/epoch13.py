"""Minimise a seed set subject to a proposed order of first attestation.
No absolute dates inferred. Witnesses and closed sets certify both bounds.
"""
import argparse
from collections import defaultdict, Counter
from pathlib import Path
from twig12 import U,segments,chars,read,check,strings,rules,E,index
from twelfth import fresh
from find_minimum import cover
from lock12 import close

G={v['字']:v for v in read('gate12')}
S={x for x in U if G[x]['例一起字']}
A={x for x in U if G[x]['最少解']!='不用'}
P={(r['甲'],r['乙'])for r in read('gate12_pairs')if r['十一订']=='1'}
C={r['字']:r['最短各段']for r in read('twig12_roots') if int(r['严格短段可全复数'])}
O=rules()|fresh('全')
T={r['字']:r for r in read('twelfth') if r['级别']=='待证'}
J=[(s,v['字'])for v in read('joint12')for s in v['二禁必失'].split()]

def closed_inputs(z,ops,ix):
    def options(x,no):
        s=z[x]
        for i in range(1,len(s)):
            a=ix[s[:i]]-no
            b=ix[s[i:]]-no
            if a and b and len(a|b)>1:return True
        return any(no.isdisjoint(v)for v in ops.get(x,()))
    return options

def force(z,ops,ix,ban,lost,y):
    """Trace the blocked side of each cut back to a closed obstruction."""
    q={y}
    done=set()
    while q:
        x=min(q)
        q.remove(x)
        done.add(x)
        s=z[x]
        for j in range(1,len(s)):
            a=ix[s[:j]]-{x}-ban
            b=ix[s[j:]]-{x}-ban
            if not a or not b or len(a|b)<2:continue
            options=[p for p in (a,b) if p<=lost]
            if options:
                q.update(min(options,key=lambda v:(len(v),chars(v)))-done)
            else:
                assert len((a|b)-lost)==1
                q.update(((a|b)&lost)-done)
        for v in ops.get(x,()):
            if ban.isdisjoint(v):
                if not done.intersection(v):q.add(next(c for c in v if c in lost))
    assert done<=lost
    return frozenset(done)

def baseline():
    return {frozenset(t['成员']):(4,'')for t in read('seed_blocks') if t['模式']=='E' and t['组号']!='EB132' and S.intersection(t['成员'])}

def dating(z,ops,stages,order=S,base=None,verbose=False,loans=None):
    ix=index(z)
    parts={x:segments(s)for x,s in z.items()}
    ok=closed_inputs(z,ops,ix)
    last=len(stages)
    groups={b:(last,'')for b in (baseline()if base is None else base)}
    banned={i:set().union(*stages[i:last-1]) for i in range(1,last+1)}
    def weight(x):
        return (int(x in order),sum(1/len(ix[v]) for v in sorted(parts[x])),x)
    def sortkey(t):return (len(t),chars(t))
    for n in range(48):
        blocks=[]
        for b in sorted(groups,key=sortkey):
            if not any(k<=b for k in blocks):blocks.append(b)
        seed,proof=cover(blocks,weight)
        count=len(groups)
        miss=[]
        for i,need in enumerate(stages,1):
            ban=banned[i]
            tokens={'*'+x:v for x,v in (loans or {}).items() if x in ban}
            known=close(z|tokens,ops,seed|tokens.keys(),ban)
            local=index(z|tokens)if tokens else ix
            lost=U-known-ban
            miss.append(len(need-known))
            for y in sorted(need-known):
                g=force(z,ops,local,ban,lost,y)
                assert not (g&seed)
                groups[g]=(i,y)
        if verbose: print(n,len(seed),len(proof),miss,len(groups),flush=True)
        if count==len(groups):
            assert not any(miss)
            assert sum(map(len,proof))==len(set.union(set(),*proof))
            for g in proof:
                j,y=groups[g]
                assert (j==last or y in stages[j-1] and y in g)and not g&banned[j]
                tokens={'*'+x:v for x,v in (loans or {}).items() if x in banned[j]}
                valid=closed_inputs(z,ops,index(z|tokens))if tokens else ok
                assert all(not valid(c,g|banned[j])for c in g)
            return seed,[(b,*groups[b])for b in proof],groups
    raise ValueError('did not converge')

def phases(g=G):
    a=[{x for x in U if g[x]['见组']==t}for t in '瓜碑牌珠']
    return a+[U-set.union(*a)]

def sample(mode):
    rank=defaultdict(set)
    for t in read('early10'):
        x=t['字']
        hits=[x in ('𗽝𗉔𘒏𗦳𗅂'if mode=='试读'else '𗽝𗉔𘒏𗧼𗅂')or t['瓜年号'],
              t['碑段'],t['牌日期'],mode!='撤珠' and (t['珠正文夏词']or
              (mode!='仅正文'and t['珠俄影夏词'])or
              (mode not in ('去左注','仅正文')and(t['珠正文左注']or t['珠俄影左注'])))]
        rank[next((i for i,h in enumerate(hits)if h),4)].add(x)
    a=[rank[i]for i in range(5)]
    assert set.union(*a)==U and sum(map(len,a))==len(U)
    return a

def schedule(z,ops,seed,order):
    """Give a complete witness. No member of a later group may appear early."""
    parts={x:segments(s)for x,s in z.items()}
    got={}
    seen=defaultdict(list)
    rows=[]
    for i,need in enumerate(order,1):
        ban=set().union(*order[i:-1])
        frontier={x:('','','给')for x in seed-got.keys()-ban}
        k=0
        while True:
            for x,(pair,j,kind) in sorted(frontier.items()):
                assert set(pair)<=got.keys() and all(got[t]<(i,k)for t in pair)
                if j:
                    assert len(set(pair))==2 and z[x][:j] in z[pair[0]] and z[x][j:] in z[pair[1]]
                elif pair:assert pair in ops[x]
                else:assert x in seed
                rows.append([x,G[x]['见组'],'瓜碑牌珠余'[i-1],k,pair,j,kind])
                got[x]=(i,k)
                for p in parts[x]:
                    if len(seen[p])<2:seen[p].append(x)
            k+=1
            nxt={}
            for x in U-got.keys()-ban:
                s=z[x]
                for j in range(1,len(s)):
                    pair=next((a+b for a in seen[s[:j]]for b in seen[s[j:]]if a!=b),'')
                    if pair:
                        nxt[x]=(pair,j,'连续')
                        break
                else:
                    donors=next((v for v in ops.get(x,())if set(v)<=got.keys()),'')
                    if donors:nxt[x]=(donors,'','补案')
            if not nxt:break
            frontier=nxt
        assert need<=got.keys() and not ban&got.keys()
    assert len(got)==len(rows)==len(U) and sum(not r[4]for r in rows)==len(seed)
    return rows,got

def run(path,save):
    z=strings(path)
    early={y for x,y in E}
    late={x for x,y in E}
    assert len(early)==16 and len(late)==14 and not early&late
    assert sample('原')==phases()
    ok=closed_inputs(z,O,index(z))
    scenarios=[('无序',[U],{}),('十六对',[early,late,U-early-late],{})]
    scenarios += [(m,sample(m),{})for m in ('原','试读','去左注','仅正文','撤珠')]
    fragments={v['甲']:v['还段']for v in read('contrary12')}
    assert all(v and v in z[x] for x,v in fragments.items())
    cases={x:v for x,v in fragments.items() if len(v)<len(z[x])}
    scenarios += [(m,phases(),d)for m,d in [('五十三',C),('逆见局部',cases),('逆见全取',fragments),('加牛',fragments|{'𗅠':'𘤘𘠴'})]]
    summary=[]
    out=[]
    special={}
    for m,order,loans in scenarios:
        seed,proof,_=dating(z,O,order,loans=loans)
        assert len(seed)==len(proof)
        print(m,len(seed),len(loans),len(seed-S),flush=True)
        summary.append([m,len(seed),len(seed)-650,len(proof),chars(seed-S),chars(S-seed),
                       ' '.join(x+loans[x]for x in sorted(loans))])
        if m in ('十六对','原'):
            for j,(b,i,y) in enumerate(proof,1):
                c,=seed&b
                key=chars(x for x in late if any((x,t)in E for t in b)and all(not ok(v,b|{x})for v in b))
                if m=='十六对'and y:
                    assert len(key)==1 and (key,y)in E
                    special[key]=(j,b,c)
                out.append([m,j,chars(b),i,y,key,c])
        if m=='原':
            rows,got=schedule(z,O,seed,order)
            assert all(got[y]<got[x]for x,y in E)
            check('epoch13_order','字 首见 生成阶段 阶段内轮次 供字 切位 取法',rows,save)
    assert set(special)==late
    rev=[]
    for x,y in sorted(E):
        n,b,c=special[x]
        assert y in b and x not in b
        rev.append([x,y,G[x]['见组'],G[y]['见组'],n,chars(b),c,fragments[x],int(x in C),
                    next(v[4]or '给'for v in rows if v[0]==y),next(v[4]or '给'for v in rows if v[0]==x)])
    check('epoch13_reverse','甲 乙 甲见 乙见 组 组字 组中取 所还段 入53 四组乙所取 四组甲所取',rev,save)
    check('epoch13_blocks','检验 组号 成员 截止阶段 指定字 单禁可证字 例取',out,save)
    check('epoch13','检验 最少 多给 不交组 新取 撤去 预支字及段',summary,save)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
