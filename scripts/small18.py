"""Smallest component inventory under the recorded alternatives.
Fix the 28 original single-component heads, choose one form per head,
and require at least two components in every other head. No historical
equivalence or chronological priority is implied by mixing sources.
"""
import argparse
from html import unescape
import re
from pieces16 import U,strings,Path,read,check,chars,defaultdict,Counter,solve,cuts,distinct,index,segments,audit,model,pick,make
from few import variants
from itertools import product,combinations

def labels(folder,z):
    db,_=variants(folder/'few11var.html',z)
    src=defaultdict(list)
    for row in re.findall(r'<tr\b.*?</tr>',(folder/'few11var.html').read_text('utf8'),re.S):
        v=unescape(re.sub(r'<[^>]+>',' ',row)).strip().split()
        if len(v)<5 or not re.fullmatch('[A-F0-9]{5}',v[0])or v[1] not in db:continue
        t=re.sub('[⿰-⿿]','',v[4])
        if t in db[v[1]]:src[v[1],t].append((v[2],v[4],' '.join(v[5:])))
    assert all(src[x,u]for x in U for u in db[x]-{z[x]})
    return db,src

def minimum(z,db):
    vals={x:({z[x]} if len(z[x])==1 else {s for s in db[x] if len(s)>1})for x in z}
    must=set.union(*(set.intersection(*(set(s)for s in p))for p in vals.values()))
    open_={x:{frozenset(s)-must for s in p}for x,p in vals.items() if not any(set(s)<=must for s in p)}
    dims=sorted(set(tuple(sorted(chars(t)for t in p)) for p in open_.values()))
    covers={frozenset(''.join(c))for c in product(*dims)}
    n=min(map(len,covers))
    best=sorted((c for c in covers if len(c)==n),key=chars)
    return vals,must,open_,dims,best
def choose(z,vals,A):
    return {x:min((t for t in v if set(t)<=A),key=lambda s:(s!=z[x],len(s),s))for x,v in vals.items()}

def pool(z,db,src,mode):
    def keep(x,v):
        return v==z[x] or mode=='合用' or any((a.startswith('XHZD'))==(mode=='仅夏汉') for k,s,a in src[x,v])
    return {x:{v for v in db[x]if keep(x,v)}for x in U}

BLOCKS=['𗀦','𗀫','𗖲','𘇩','𗒹𗟕','𗘘𘔡','𗲚𗲛𗲰','𘟖','𗅅']
def blocks(z,vals,allopt):
    # Give all forms to every outsider for this lower bound. For 𗅅
    # its only possible partner 𗆫 must be treated by exhaustive cases.
    ix=defaultdict(set)
    forms={x:{s for s in vals[x]if set(s)<=allopt} for x in U}
    for x,v in forms.items():
        for t in v:
            for b in segments(t):ix[b].add(x)
    seen=set()
    out=[]
    for j,g in enumerate(BLOCKS,1):
        assert all(len(forms[x])==1 for x in g)
        here={x:next(iter(forms[x]))for x in g}
        tests=[here]if g!='𗅅' else [here|{'𗆫':s}for s in sorted(forms['𗆫'])]
        key=set()
        for case in tests:
            def outside(t):return len(t)==1 or ix[t]-case.keys()
            # Remove any member that could start using only the outside.
            live=dict(case)
            while True:
                lost=[x for x,s in live.items()if any(all(outside(t) or any(t in w for y,w in case.items()if y not in live) for t in seg)for seg in cuts(s,3))]
                if not lost:break
                for x in lost:del live[x]
            assert set(g)<=live.keys()
            pairs={t for x in live for t in segments(live[x])if len(t)==2}
            key.update(pairs)
            out.append([j,g,' '.join(x+s for x,s in sorted(case.items())),chars(live),' '.join(sorted(pairs))])
        assert not seen&key
        seen.update(key)
    return out

def run(folder,save):
    z=strings(folder)
    db,src=labels(folder,z)
    seed={x for x in U if len(z[x])==1}
    sing={z[x]for x in seed}
    assert len(seed)==len(sing)==28
    results=[]
    for name in ['仅夏汉','除夏汉','合用']:
        vals,m,needs,dims,best=minimum(z,pool(z,db,src,name))
        residual=[set(z[x])-m for x in U if not set(z[x])<=m]
        costs={a:sum(1 for t in residual if not t<=a)for a in best}
        # Every cover must include m and a sufficient set for each
        # of the residual constraints. The exhaustive product above
        # includes every inclusion-minimal cover.
        assert all(any((set(s)-m)<=a for s in vals[x])for x in needs for a in best)
        results.append([name,sum(len(p)-1 for p in vals.values()),len(m),len(needs),len(dims),len(best[0]),len(m)+len(best[0]),len(best),min(costs.values())])
    check('small18','异形范围 另序 必用 余字 不同约束 至少补 形种下限 最少集合 最少改字',results,save)
    a=min(best,key=lambda u:(costs[u],chars(u)))
    A=m|a
    assert len(A)==648 and len(m)==640 and len(best)==128
    base=choose(z,vals,A)
    assert set(''.join(base.values()))==A
    check('small18_choices','例号 增用 改字 最少改形例',[[i,chars(b),costs[b],int(a==b)]for i,b in enumerate(best,1)],save)
    check('small18_need','字 原形 可选形 必用外选择 本例',[[x,z[x],' '.join(sorted(vals[x])),' '.join(sorted(chars(v)for v in needs[x])),base[x]]for x in sorted(needs)],save)
    must=defaultdict(set)
    for x in U:
        for t in set.intersection(*(set(s)for s in vals[x])):must[t].add(x)
    assert must.keys()==m
    check('small18_must','件 必用字数 必用字',[[t,len(q),chars(q)]for t,q in sorted(must.items())],save)
    proof=blocks(z,vals,m|set.union(set(),*best))
    check('small18_blocks','组 至少一字 所试字形 组内余字 相邻双件',proof,save)
    # These simultaneous switches give one upper bound. No
    # minimality claim is made about the number of switches in this run.
    switches='𗈕𗌠𗖪𗡙𗵅𗃄𗈁𗡠'
    sel=base|{x:min((u for u in vals[x] if u!=base[x] and set(u)<=A),key=lambda s:(len(s),s))for x in switches}
    assert set(''.join(sel.values()))==A
    choices=model(sel,index(sel),BLOCKS)
    answers=pick(A,choices,sing)
    tok=make(sel,A,sing,answers)
    hist=solve(sel,{},seed,tok,U,False)
    audit(sel,hist,{},tok)
    assert len(tok)==611 and sum(len(v)==2 for v in tok.values())==9
    assert sum(sel[x]!=z[x]for x in U)==200
    check('small18_supply','出处 形 起始类别',[[x,sel[x]if x in seed else tok[x],'整字'if x in seed else '双件'if x in U else '单件']for x in sorted(seed|tok.keys())],save)
    check('small18_order','字 所用形 改形 轮次 方法 出处 取段',[[x,sel[x],int(sel[x]!=z[x]),*hist[x]]for x in sorted(U,key=lambda y:(hist[y][0],y))],save)
    changed=[]
    for x in sorted(U):
        if sel[x]==z[x]:continue
        records=src[x,sel[x]]
        kinds={name.startswith('XHZD')for _,_,name in records}
        changed.append([x,z[x],sel[x],' '.join(t for t,_,_ in records),' / '.join(u for _,_,u in records),
                        '夏汉'if kinds=={True}else '其他'if kinds=={False}else '两类',
                        '另择'if x in switches else '避件',hist[x][0]])
    check('small18_forms','字 通行序 选序 编号 出处 类别 取法 轮次',changed,save)
    print(results,Counter(t[5]for t in changed),Counter(t[0]for t in hist.values()))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
