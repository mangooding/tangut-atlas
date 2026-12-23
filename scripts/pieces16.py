"""A structural control, independent of the philological admissions.

Tokens have identities. A graph, once built, replaces a token bearing its
name. A bare component has its own (disjoint Unicode) identity. Synchronous
rounds forbid using newly built donors in the same round. All 14 necessary
groups and the constructive upper bound are checked, not inferred from
the outcome of a greedy solver.
"""
from nucleus15 import U, read, index, strings, check, chars, segments, O as older, play, Counter, defaultdict, Path, argparse
from fifteenth import fresh
O=older|fresh('全')
D={r['字']:r for r in read('reduce15_seed')}
W=set(D)
p={x:r['改一段'] for x,r in D.items() if r['改一段']}
N={x for x in p if D[x]['他字可见数']=='0'}
H=W-p.keys()
K={r['字']:r for r in read('fifteenth') if r['级别']=='待证'}
groups='𗀦 𗀫 𗈕 𗌠 𗖪 𗖲 𗡙 𗵅 𘇩 𗃷𗃼 𗒹𗟕 𗘘𘔡 𗲚𗲛𗲰 𗈁𗵹𗸯'.split()

from itertools import combinations, product, islice
def splits(s):
    for j in range(1,len(s)):
        for k in range(j+1,len(s)):
            yield s[:j],s[j:k],s[k:]

def solve(z,ops,H,tok,tri,full=True):
    d={x:(0,'整','','') for x in H}
    seen=defaultdict(dict)
    def add(x,s,k):
        for t in segments(s):
            seen[t][x]=k
    for x,v in sorted(tok.items()):add(x,v,'段')
    batch=set(H)
    i=0
    while batch or i==0:
        i+=1
        for x in sorted(batch):add(x,z[x],'字')
        for x in U-d.keys():
            s=z[x]
            for j in range(1,len(s)):
                a,b=s[:j],s[j:]
                if not seen[a] or not seen[b]:continue
                pair=next((u+v for u in seen[a]for v in seen[b]if u!=v),'')
                if pair:
                    mode=seen[a][pair[0]]+seen[b][pair[1]]
                    d[x]=(i,mode,pair,a+' '+b)
                    break
            if x in d:continue
            op=next((v for v in ops.get(x,())if all(c in d and d[c][0]<i for c in v)),None)
            if op:
                d[x]=(i,'补案',op,'')
            elif x in tri:
                for ts in splits(s):
                    source=[list(islice((a for a,b in seen[t].items()if not full or b=='字'),3))for t in ts]
                    ids=next((''.join(v)for v in product(*source) if len(set(v))==3),None)
                    if ids:
                        d[x]=(i,''.join(seen[t][a]for a,t in zip(ids,ts)),ids,' '.join(ts))
                        break
        batch={x for x,h in d.items() if h[0]==i}
    return d

def cuts(s,n):
    for k in range(2,min(n,len(s))+1):
        for js in combinations(range(1,len(s)),k-1):
            pts=(0,*js,len(s))
            yield tuple(s[i:j]for i,j in zip(pts,pts[1:]))
def distinct(fields):
    for t in product(*(list(islice(it, len(fields))) for it in fields)):
        if len(t)==len(set(t)):return ''.join(t)
    return ''
def within(group,z,ix,pair='',ops=None):
    # All outsiders are already whole. Independent tokens for each atom.
    remaining=set(group)
    order=[]
    while remaining:
        for x in sorted(remaining):
            def source(t):
                if len(t)==1:yield t
                elif t==pair:yield '*'
                yield from ix[t]-remaining
            if any(distinct([source(q)for q in split])for split in cuts(z[x],3)) or any(not remaining.intersection(v)for v in (ops or {}).get(x,())):
                remaining.remove(x)
                order.append(x)
                break
        else:break
    return ''.join(order)
def model(z,ix,groups):
    extra={}
    allpairs=set()
    for g in groups:
        assert not within(g,z,ix)
        dig={c for x in g for c in segments(z[x])if len(c)==2}
        assert not allpairs&dig
        allpairs.update(dig)
        options=[v for v in sorted(dig) if len(within(g,z,ix,v))==len(g)]
        extra[g]=options
    return extra

def pick(base,q,pr):
    def dfs(order,taken,chosen,slack):
        if not order:return chosen
        g=order[0]
        for v in q[g]:
            cost=2-len(set(v)-taken)
            if cost<=slack and set(v)<=base:
                b=dfs(order[1:],taken|set(v),chosen|{g:v},slack-cost)
                if b:return b
    for j in range(5):
        ans=dfs(sorted(q,key=lambda g:len(q[g])),pr,{},j)
        if ans:return ans
def make(z,base,pr,chosen):
    pairs={next(x for x in g if v in z[x]):v for g,v in chosen.items()}
    return pairs|{k:k for k in base-pr-set(''.join(pairs.values()))}


def audit(z,h,ops,tok):
    for x,(i,mode,src,parts) in h.items():
        if mode=='整':
            assert i==0 and len(z[x])==1
        elif mode=='补案':
            assert src in ops[x] and all(h[y][0]<i for y in src)
        else:
            fields=parts.split()
            assert ''.join(fields)==z[x] and len(mode)==len(fields)==len(src)==len(set(src)) in (2,3)
            for y,t,b in zip(src,fields,mode):
                if b=='段':assert t in tok[y] and (y not in h or h[y][0]>=i)
                else:assert t in z[y] and h[y][0]<i
    assert h.keys()==U

def run(folder,save):
    z=strings(folder)
    ix=index(z)
    assert len(play(z,O,H,p))==len(U) and len(N)==355
    table={}
    for x in sorted(U):
        witnesses={}
        for split in cuts(z[x],6):
            src=distinct([iter(sorted(ix[t]-{x})[:len(split)])for t in split])
            if src:
                witnesses[len(split)]=(src,' '.join(split))
                break
        n=min(witnesses,default=0)
        lone=chars({t for t in z[x]if len(ix[t])==1})
        table[x]=[x,z[x],K.get(x,{}).get('分组',''),p.get(x,''),int(x in N),lone,n,*witnesses.get(n,('',''))]
    check('pieces16_local','字 形 本轮 旧段 独见段 单件独见 最少他字 供字 连续段',list(table.values()),save)
    assert Counter(table[x][6] for x in N)=={0:85,2:60,3:201,4:9}
    assert all(bool(table[x][5])==(table[x][6]==0)for x in N)
    h0=solve(z,O,H,p,set())
    assert len(h0)==len(U)
    parts={x:next((v for v in D[x]['单试可选'].split() if len(ix[v])>1),p[x])for x in N}
    changed={x for x in N if p[x]!=parts[x]}
    h1=solve(z,O,H,p|parts,set())
    assert len(changed)==27 and len(h1)==5747
    aa=set(''.join(z.values()))
    sd={x for x in U if len(z[x])==1}
    pr=set(z[x]for x in sd)
    assert len(sd)==len(pr)==28 and not sd&O.keys() and not aa&U
    allc=set(''.join(p.get(x,z[x])for x in W))
    # Outsiders + any number of singletons (including ones in the
    # group) cannot make a first graph. Adjacent digram sets do not
    # overlap across groups. Test every digram as an extra token.
    choices=model(z,ix,groups)
    assert all(not within(g,z,ix,ops=O) for g in groups)
    selected=pick(allc,choices,pr)
    blocked=set(''.join(groups))
    assert len(blocked)==sum(map(len,groups))==21
    lines=[]
    for j,g in enumerate(groups,1):
        for v in sorted({v for x in g for v in segments(z[x]) if len(v)==2}):
            lines.append([j,g,v,chars(ix[v]),within(g,z,ix,v),int(v in choices[g]),int(v==selected[g])])
    check('pieces16_pairs','组 成员 两件 出处 试成次序 全组成 例取',lines,save)
    print('choices',len(lines),sum(len(a)for a in choices.values()),'selected',selected)
    rows=[]
    def log(name,whole,tok,h):
        s=''.join(z[x]for x in whole)+''.join(tok.values())
        counts=Counter(v[0]for v in h.values())
        rows.append([name,len(whole),sum(len(v)==1 for v in tok.values()),sum(len(v)==2 for v in tok.values()),
           sum(len(v)>2 for v in tok.values()),len(s),len(set(s)),len(h),len(N&h.keys()),sum(len(v[2])==3 and v[1]!='补案'for v in h.values()),
           sum(v[1]=='补案' for v in h.values()),' '.join(str(counts[i]) for i in range(max(counts)+1)),chars(U-h.keys())])
    log('原案',H,p,h0)
    log('二十七处同换',H,p|parts,h1)
    made=[]
    for label,base,ops in [('纯形',aa,{}),('兼案',allc,O)]:
        singles={u:u for u in base-pr}
        plain=solve(z,ops,sd,singles,U,False)
        log(label+'单件',sd,singles,plain)
        if not ops:assert U-plain.keys()==blocked
        tok=make(z,base,pr,selected)
        assert len(set(tok)&U)==14 and set(''.join(tok.values()))|pr==base
        h=solve(z,ops,sd,tok,U,False)
        audit(z,h,ops,tok)
        made.append(h)
        log(label+'十四对',sd,tok,h)
        if ops:
            log('兼案撤幸',sd,tok,solve(z,{k:v for k,v in ops.items()if k!='𘓧'},sd,tok,U,False))
            log('兼案撤全',sd,tok,solve(z,{},sd,tok,U,False))
        else:
            log('纯形只许两取',sd,tok,solve(z,{},sd,tok,set(),False))
        log(label+'三取限整字',sd,tok,solve(z,ops,sd,tok,U,True))
        for x in tok:
            if x in U:assert tok[x]in z[x]
        print(label,'singles',len(singles),'pieces',len(tok),'rounds',Counter(t[0]for t in h.values()))
    check('pieces16','给法 整字 单件 双件 更长 总件 异件 字数 旧独见段出处 三取 另案 逐轮含零 未得',rows,save)
    for label,h in zip(('order','mixed'),made):
        check('pieces16_'+label,'字 轮次 方法 出处 所取',[[x,*h[x]] for x in sorted(h,key=lambda k:(h[k][0],k))],save)
    check('pieces16_supply','输入 给形 类别 兼案亦用',[[x, z[x] if x in sd else v,'整字'if x in sd else '双件' if x in U else '单件',int(x in sd or x in tok)]for x,v in sorted((make(z,aa,pr,selected)|{x:z[x] for x in sd}).items())],save)
    out=[]
    for x in sorted(N):
        out.append([x,z[x],p[x],table[x][5],table[x][6],parts[x] if x in changed else '',h1[x][0]if x in h1 else '',
                    next((i for i,g in enumerate(groups,1) if x in g),''),*made[0][x],made[1][x][0]])
    check('pieces16_unique','字 形 原段 独件 另取最少字 试改 同改后轮 受阻组 纯形轮 方法 出处 取段 兼案轮',out,save)
    print('local',Counter(t[6]for t in table.values()),'pending',Counter(table[x][6]for x in K))
    print([(a[0],*a[7:11])for a in rows])
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    a=parser.parse_args()
    run(a.inputs,a.write)
