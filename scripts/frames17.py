"""Layout-sensitive closure. IDS are hypotheses about shape, not a chronology.
An initial fragment can supply any one permitted part, just like a graph.
The additional namespace '+' keeps such fragments independent of whole graphs.
"""
import json,gzip
from pieces16 import U,read,strings,check,chars,Counter,Path,argparse,defaultdict
def source(folder,z):
    ids={r[1]:r[2]for t in (folder/'TangutIDS.txt').read_text('utf-8-sig').splitlines()if len(r:=t.split('\t'))>=3}
    ids.update({r['char']:r['ids']for r in json.load(gzip.open(folder/'sup.json.gz'))['characters']if r['block']=='supplement'})
    assert len(ids)==6169 and U<=ids.keys()
    for x in U:
        it=iter(z[x])
        ids[x]=''.join(next(it)if 0x18800<=ord(c)<0x18b00 else c for c in ids[x])
        assert flat(ids[x])==z[x]
    return ids
from itertools import combinations,product,islice
def tokens(s,siblings=True):
    """Subtrees and two neighbours under one ternary operator.
    Keys are half-open intervals in the underlying component string."""
    t=iter(s)
    span={}
    def parse(i):
        k=next(t)
        if not 0x2ff0<=ord(k)<=0x2fff:
            assert 0x18800<=ord(k)<0x18b00
            span[i,i+1]=k
            return i+1,k
        j=i
        kids=[]
        for _ in range(3 if k in '⿲⿳' else 2):
            a=j
            j,r=parse(j)
            kids.append((a,j,r))
        if siblings and len(kids)==3:
            for (a,_,r),(_,b,u)in zip(kids,kids[1:]):
                span[a,b]=('⿰'if k=='⿲'else '⿱')+r+u
        span[i,j]=k+''.join(c[2] for c in kids)
        return j,span[i,j]
    n,y=parse(0)
    assert next(t,None) is None and y==s
    return span
def flat(s):
    return ''.join(c for c in s if 0x18800<=ord(c)<0x18b00)
def options(m,k=3):
    n=max(b for a,b in m)
    for j in range(2,k+1):
        for cc in combinations(range(1,n),j-1):
            edges=(0,)+cc+(n,)
            parts=tuple(m.get((a,b))for a,b in zip(edges,edges[1:]))
            if all(parts):yield parts
def supply(sets):
    return next((d for d in product(*(list(islice(q,len(sets)))for q in sets)) if len(set(d))==len(d)),'')
def build(form,seed,tok):
    hist={x:(0,'','','')for x in seed}
    have=defaultdict(dict)
    for x,b in sorted(tok.items()):
        for t in tokens(b).values():have[t][x]='件'
    v={x:tokens(s) for x,s in form.items()}
    opts={x:list(options(m))for x,m in v.items()}
    level=0
    batch=set(seed)
    while batch:
        for x in sorted(batch):
            for t in v[x].values():have[t][x]='字'
        level+=1
        batch=set()
        for x in form.keys()-hist.keys():
            for parts in opts[x]:
                if not all(have[t]for t in parts):continue
                use=supply([have[t]for t in parts])
                if use:
                    batch.add(x)
                    hist[x]=(level,' '.join(use),' '.join(parts),''.join(have[t][y]for t,y in zip(parts,use)))
                    break
    return hist

def cluster(J,v):
    pool=defaultdict(set)
    for x in U:
        for b in v[x].values():pool[b].add(x)
    use={q for x in J for q in v[x].values() if len(flat(q))>1 and pool[q]<=J}
    todo=set(J)
    while todo:
        group={min(todo)}
        while True:
            ts={q for x in group for q in v[x].values() if q in use}
            bigger=group.union(*(pool[q]for q in ts))
            if bigger==group:break
            group=bigger
        todo-=group
        yield group,ts

def search(v,h0):
    have=defaultdict(set)
    for x in h0:
        for t in v[x].values():have[t].add(x)
    for u in {s for m in v.values()for s in m.values()if len(s)==1}:have[u].add(u)
    # Give every outsider and an extra identity even for seed atoms.
    # No unavailable composite may pass between the resulting groups.
    for g,ts in cluster(U-h0.keys(),v):
        candidates=sorted(t for t in ts if any(t in cut for x in g for cut in options(v[x])))
        opts={x:list(options(v[x]))for x in sorted(g)}
        def attempt(p):
            extra=defaultdict(set)
            for t in p:
                for u in tokens(t).values():extra[u].add('+'+t)
            left=set(g)
            order=''
            while left:
                for x in sorted(left):
                    if any(supply([have[b]|extra[b]for b in cut]) for cut in opts[x]):
                        order+=x
                        left.remove(x)
                        for b in v[x].values():extra[b].add(x)
                        break
                else:return ''
            return order
        for size in range(len(candidates)+1):
            ok={p:seq for p in combinations(candidates,size) if(seq:=attempt(p))}
            if ok:
                assert size==1
                yield g,ok
                break
        else:raise ValueError(chars(g))

def controls(z,forms,v,save):
    subtree={x:tokens(s,False)for x,s in forms.items()}
    def cut(x,a,b,m):
        return any(u in m[a].values()and t in m[b].values()for u,t in options(m[x],2))
    def seq(x,a,b):
        return any(z[x][:i]in z[a] and z[x][i:]in z[b] for i in range(1,len(z[x])))
    rows=[]
    for r in read('control'):
        x=r['字']
        a,b=r['原对']
        flags=[int(test(x,a,b)or test(x,b,a))for test in [seq,lambda *p:cut(*p,v),lambda *p:cut(*p,subtree)]]
        assert flags[0]>=flags[1]>=flags[2]
        rows.append([x,r['拆字位置'],a+b,*flags,forms[x],forms[a],forms[b]])
    check('frames17_control','字 拆字位置 原对 顺序相连 同层亦取 只取整枝 本形 甲形 乙形',rows,save)
    print('control',len(rows),[sum(r[i]for r in rows)for i in (3,4,5)])
def run(folder,save):
    z=strings(folder)
    ids=source(folder,z)
    forms={x:ids[x]for x in U}
    v={x:tokens(s)for x,s in forms.items()}
    # One named donor in the control lies outside the headword sample.
    controls(z|{'𗼖':flat(ids['𗼖'])},forms|{'𗼖':ids['𗼖']},v|{'𗼖':tokens(ids['𗼖'])},save)
    seed={x for x in U if len(z[x])==1}
    atoms=set(''.join(z.values()))
    singles={u:u for u in atoms-{z[x]for x in seed}}
    h0=build(forms,seed,singles)
    J=U-h0.keys()
    assert len(h0)==5873 and len(seed)==28
    answers=list(search(v,h0))
    assert len(answers)==83
    rows=[]
    picked={}
    block={}
    for i,(g,ok)in enumerate(answers,1):
        keys=sorted(ok,key=lambda p:(len(flat(p[0])),p))
        best=keys[0][0]
        picked['+'+best]=best
        block.update({x:i for x in g})
        for key in keys:
            t=key[0]
            rows.append([i,chars(g),t,len(flat(t)),chars(x for x in g if t in v[x].values()),ok[key],int(t==best)])
    assert len(picked)==len(answers)
    check('frames17_groups','组 成员 试段 件数 可取处 试成 例取',rows,save)
    # All valid proper fragments in the standard inventory, including
    # those which might supply a subfragment in a different block.
    take=defaultdict(set)
    for x in J:
        for t in v[x].values():
            if len(t)>1 and not any(t in v[y].values() for y in h0):take[t].add(block[x])
    for m in v.values():
        for k,t in m.items():
            if len(t)<=1 or k==(0,max(b for a,b in m)):continue
            assert len(set().union(*(take[u] for u in tokens(t).values())))<=1
    a={u for t in picked.values() for u in flat(t)}
    few={k:t for k,t in singles.items()if t not in a}
    h=build(forms,seed,few|picked)
    print('trimmed',len(few),len(h),chars(U-h.keys())[:21])
    if len(h)<len(U):
        few=singles
        h=build(forms,seed,few|picked)
    assert len(h)==len(U)
    print('groups',len(rows),Counter(len(flat(q))for q in picked.values()),'tokens',len(few),'rounds',Counter(q[0]for q in h.values()))
    old={r['字']:r for r in read('pieces16_order')}
    for x,(j,who,how,_) in h.items():
        if j:
            args=who.split()
            assert len(set(args))==len(args)==len(how.split())
            assert tuple(how.split()) in options(v[x])
            for y,t in zip(args,how.split()):
                if y in h:
                    assert h[y][0]<j and t in v[y].values()
                else:assert t in tokens((few|picked)[y]).values()
    check('frames17_supply','标识 给形 类别',[[x,t,'整字'if x in U else '单件'if len(t)==1 else '形段'] for x,t in sorted((few|picked|{x:forms[x]for x in seed}).items())],save)
    check('frames17_order','字 构形 组 只给单件 前谱轮 轮次 出处 所取 类别',[[x,forms[x],block.get(x,''),h0[x][0]if x in h0 else '',old[x]['轮次'],*h[x]]for x in sorted(U,key=lambda y:(h[y][0],y))],save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
