"""Constrain sixteen (or all 409) heads to their stated recipes.
A prescribed local start is charged even when normally replaceable.
The ordered source identities are tested, not the historicity of extraction.
"""
from gate18 import U,read,check,chars,segments,index,strings,Path,Counter,defaultdict,argparse,phases,O,fresh
from find_minimum import cover
from itertools import combinations
G={t['字']:t for t in read('gate18')}
T={t['字']:sorted(set(t['供字'].split()))for t in read('eighteenth_order')}
C=set(read('eighteenth_cycles')[-1]['仍阻'])
K=[set(t['另给'])for t in read('eighteenth_keys')if t['取法']=='全']
A=O|fresh('全')
S={x for x in U if G[x]['例一起字']}
assert len(T)==409 and len(C)==16 and len(K)==64 and T.keys()-A.keys()=={'𗷊'}
assert all(sorted(set(v))==T[x]for x,v in A.items())
assert {c for opt in T.values()for v in opt for c in v}-U=={'𘈥'}
R=[(t['甲'],t['乙'])for t in read('gate18_pairs') if t['先见']=='逆' and t['十七订']=='1']

def engine(z,strict,external=False,overrides=None):
    ix=index(z)
    ends={x:[(ix[s[:j]]-{x},ix[s[j:]]-{x})for j in range(1,len(s))] if x not in strict else [] for x,s in z.items()}
    rules=(T if external else A)|(overrides or {})
    alts={x:[set(q)&U for q in rules.get(x,())]for x in z}
    def possible(x,no):
        for a,b in ends[x]:
            if not a or not b:continue
            u,v=a-no,b-no
            if u and v and len(u|v)>1:return True
        return any(not q&no for q in alts[x])
    def close(seed,ban=set(),trace=False):
        have={x:(0,'','给')for x in seed-ban}
        seen=defaultdict(list)
        frontier=have
        i=0
        while frontier:
            for x in sorted(frontier):
                for p in segments(z[x]):
                    if len(seen[p])<2:seen[p].append(x)
            i+=1
            frontier={}
            for x in U-have.keys()-ban:
                s=z[x]
                if x not in strict:
                    for j in range(1,len(s)):
                        a,b=seen[s[:j]],seen[s[j:]]
                        if not a or not b:continue
                        pair=next((u+v for u in a for v in b if u!=v),'')
                        if pair:
                            frontier[x]=(i,pair,str(j))
                            break
                if x not in frontier:
                    for j,a in enumerate(alts[x]):
                        if a<=have.keys():
                            frontier[x]=(i,rules[x][j],'案')
                            break
            have.update(frontier)
        return have
    def block(lost,ban,y):
        g=set()
        todo={y}
        while todo:
            x=min(todo);todo.remove(x)
            g.add(x)
            for a,b in ends[x]:
                u,v=a-ban,b-ban
                if not u or not v or len(u|v)<2:continue
                choose=[p for p in (u,v) if p<=lost]
                if choose:todo.update(min(choose,key=lambda t:(len(t),chars(t)))-g)
                else:
                    assert len((u|v)-lost)==1
                    todo.update(((u|v)&lost)-g)
            for q in alts[x]:
                if not q&(ban|g):todo.add(min(q&lost))
        return frozenset(g)
    return close,possible,block
def optimize(z,env,order,given,never,ref=S,labels='gate18_blocks',verbose=False,barriers=None):
    close,possible,block=env
    groups={}
    end=len(order)
    ban={i:set().union(*order[i:end-1]) for i in range(1,end+1)}
    if barriers is not None:ban=dict(enumerate(barriers,1))
    def register(g,i,y):
        if g&given:return
        h=frozenset(g-never)
        if not h:raise ValueError(('infeasible',i,y,chars(g)))
        if h not in groups:groups[h]=(frozenset(g),i,y)
    for t in read(labels):
        g=set(t.get('成员',t.get('组员','')))
        i=end if labels=='gate18_blocks' else int(t['阶段'])
        if all(not possible(x,g|ban[i])for x in g):register(g,i,t.get('指定字',''))
    for j in range(35):
        chosen=[]
        for h in sorted(groups,key=lambda t:(len(t),chars(t))):
            if not any(c<=h for c in chosen):chosen.append(h)
        add,pack=cover(chosen,lambda x:(x in ref,x))
        seed=given|add
        count=len(groups)
        for i,need in enumerate(order,1):
            have=close(seed,ban[i])
            left=U-have.keys()-ban[i]
            for x in sorted(need&left):
                g=block(left,ban[i],x)
                assert not g&seed
                register(g,i,x)
        if verbose:print(j,len(given),len(add),len(pack),len(groups)-count,flush=True)
        if count==len(groups):
            assert len(have)==len(U) and len(set.union(set(),*pack))==sum(map(len,pack))
            proof=[]
            for h in pack:
                g,i,x=groups[h]
                assert (i==end or x in order[i-1] and x in g) and not g&(given|ban[i])
                assert g-never==h and h&seed and all(not possible(u,g|ban[i])for u in g)
                proof.append((g,h,i,x))
            return seed,proof,have
    raise ValueError('too many passes')

def verify_ring(save):
    ordered=sorted(C)
    stuck=[]
    # A nonempty closed set contains no head with a complete outside route.
    for size in range(1,17):
        for m in combinations(ordered,size):
            mask=set(m)
            if any(t<=mask for t in stuck):continue
            if all(mask.intersection(q)for x in mask for q in T[x]):stuck.append(mask)
    assert all(len(t)==2 for t in stuck)
    choices=[];counts=Counter()
    for size in range(17):
        for m in combinations(ordered,size):
            if all(set(m)&t for t in stuck):
                counts[size]+=1
                if size<=7:choices.append(''.join(m))
    assert set(choices)=={chars(w)for w in K} and min(counts)==7 and counts[7]==64
    print('circuits',list(map(chars,stuck)),counts,flush=True)
    check('ring19_locks','甲 乙 甲全案 乙全案 七给取甲 七给取乙',[[x,y,' '.join(T[x]),' '.join(T[y]),sum(x in k for k in K),sum(y in k for k in K)]for x,y in map(chars,stuck)],save)
    from math import comb
    check('ring19_counts','预给 检验 可通',[[i,comb(16,i),counts[i]]for i in range(17)],save)

def run(folder,save):
    verify_ring(save)
    z=strings(folder)
    rows=[];base=[];cert=[];summary=[];audit=[];paths=[]
    # Solve one representative per pair of switches. For the remaining
    # 15 options explicitly test both the upper and lower witnesses.
    for label,strict in [('十六',C),('四百九',set(T))]:
        env=engine(z,strict)
        sole=set('𗷊')&strict
        for layer,order,source in [('无期',[U],'gate18_blocks'),('四组',phases(),'gate18_dated')]:
            stats=Counter()
            assert not C&set.union(set(),*order[:-1])
            bans=[set().union(*order[i+1:-1]) for i in range(len(order))]
            for cond in ['𗑦𘇏','𗔜𘇏','𗑦𘇎','𗔜𘇎']:
                ids=[j for j,k in enumerate(K,1)if set(cond)<=k]
                assert len(ids)==16
                fixed=K[ids[0]-1]|sole
                seed,proof,_=optimize(z,env,order,fixed,strict-fixed,labels=source)
                outside=seed-strict
                assert len(proof)==len(outside)
                for i,(g,h,stage,x)in enumerate(proof,1):
                    cert.append([label,layer,cond,i,stage,x,chars(g),chars(h),chars(outside&h)])
                base.append([label,layer,cond,chars(sole),len(proof),chars(outside)])
                for j in ids:
                    key=K[j-1]
                    start=outside|key|sole
                    assert len(start)==len(proof)+len(key)+len(sole)
                    assert all(not g&(key|sole) and g-strict==h for g,h,i,x in proof)
                    rounds=[];first={}
                    for i,(needed,ban) in enumerate(zip(order,bans),1):
                        have=env[0](start,ban)
                        assert needed<=have.keys() and not ban&have.keys()
                        rounds.append(len(have))
                        for x in sorted(C&have.keys()-first.keys()):first[x]=i
                    assert have.keys()==U
                    for x in sorted(C):
                        k,p,t=have[x]
                        assert (k==0)==(x in key) and (not k or p in T[x])
                        paths.append([label,layer,j,x,int(x in key),k,p,first[x]])
                    stats[len(start)]+=1
                    rows.append([label,layer,j,chars(key),cond,len(outside),len(sole),len(start),' '.join(map(str,rounds)),sum(have[x][0]for x in C)])
                print(label,layer,cond,len(seed),flush=True)
            for w,n in sorted(stats.items()):
                ids=[r[2]for r in rows if r[:2]==[label,layer] and r[7]==w]
                same=chars(set.intersection(*(K[i-1]for i in ids)))
                summary.append([label,layer,w,n,same,' '.join(map(str,sorted(ids)))])
    check('ring19','约束 先见 例号 七字 两处 另给组外 表外缺口 总给 分阶段可达 十六轮次和',sorted(rows),save)
    check('ring19_summary','约束 先见 总给 选法 共取 例号',summary,save)
    check('ring19_outside','约束 先见 两处 另给字 组外数 共用组外',base,save)
    check('ring19_cert','约束 先见 两处 号 阶段 首阻 闭组 可给 选字',cert,save)
    check('ring19_steps','约束 先见 例号 字 七给 取消时限轮次 取消时限供者 最早能写阶段',sorted(paths),save)
    for x in sorted(C):
        kept=[r for r in rows if r[0]=='十六'and r[1]=='无期'and r[7]==634]
        audit.append([x,z[x],' '.join(T[x]),chars(set(''.join(T[x]))&C),sum(x in k for k in K),sum(x in r[3]for r in kept),G[x]['最少解'],G[x]['须经字']])
    check('ring19_heads','字 形 指定供字 涉环字 六十四取 最省十六取 上轮地位 上轮须经',audit,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
