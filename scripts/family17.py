"""Alternate endings under fixed IDS and the two recensions of fanqie.
Compare exhaustive frame families with subsets chosen for reading agreement.
"""
from frames17 import U,read,chars,Path,check,argparse,source,Counter,defaultdict,tokens,flat
from other16 import load,spellers
from hand17 import ode,scroll

def run(folder,save):
    z,r,w,e,snd,db,_,_,W=load(folder)
    ids=source(folder,z)
    forms={x:tokens(ids[x])for x in U}
    def fq(x):return {t[27]+t[28] for t in r[x]if t[27]in U and t[28]in U}
    def words(x):return ' '.join(str(i)for i,a in enumerate(w,1) if x in a['word'])
    def sig(x):
        if len(snd[x])==4 and all(v and '?'not in v for v in snd[x]):return tuple(snd[x])
    series=defaultdict(set)
    for x in U:
        if len(z[x])>1:series[ids[x][:-1]].add(x)
    summary=[]
    subset=[]
    for b,g in sorted(series.items()):
        if len(g)<3:continue
        positions=sorted({s for x in g for (i,j),s in forms[x].items()if j<len(z[x])and j-i>=2})
        refs=set.union(*(fq(x)for x in g))
        alt=set.union(*(spellers(r,z,x)for x in g))
        summary.append([b,len(flat(b)),len(g),sum(bool(fq(x))for x in g),sum(bool(sig(x))for x in g),
            max((sum(p in fq(x)for x in g)for p in refs),default=0),max((sum(p in spellers(r,z,x)for x in g)for p in alt),default=0),
            ' '.join(positions),chars(g)])
        for p in sorted(alt|refs):
            a={x for x in g if p in fq(x)}
            c={x for x in g if p in spellers(r,z,x)}
            if max(len(a),len(c))<3:continue
            subset.append([b,p,chars(a),chars(c),chars(g-(a|c)),int(a==g),int(c==g),
                           ' '.join(x+'/'+'/'.join(snd[x])for x in sorted(a|c))])
    check('family17','固定部 件数 字数 具切 四音全 同切最多 并查最多 同位成段 全组',summary,save)
    check('family17_sub','固定部 共切 文海 并查 余字 文海全 并查全 读音',subset,save)
    print('family',len(summary),len(subset),Counter((a[5],a[6])for a in subset))
    print([(a[0],a[1],a[2],a[3])for a in subset if a[5]or a[6]][:10])
    trio=set('𗲚𗲛𗲰')
    assert series['⿱𘢸⿲𘠨𘢐']==trio
    poem,line=ode(folder)
    ms=''.join(scroll(folder))
    details=[]
    evidence=[]
    held=[]
    focus={b for b,p,a,c,f,j,k,u in subset if j or k}
    for b in sorted(focus):
        g=series[b]
        xx=min(g)
        terms={flat(q)for (i,j),q in forms[xx].items() if j<len(z[xx])}
        terms.add(flat(b))
        for t in sorted(terms):
            group={x for x in U if t in z[x]}
            outside=group-g
            cmp={x for x in outside if sig(x)}
            evidence.append([b,t,len(group),len(cmp),sum(bool(fq(x))for x in outside),
                         chars(x for x in outside if fq(x)&set.union(*(fq(y)for y in g))),
                         chars(x for x in cmp if any(sig(x)==sig(y)for y in g)),chars(y for y in db.keys()-group if any(t in u for u in db[y]))])
        for x in sorted(g):
            def at(i):return ' '.join(sorted({u[i]+u[i+1]for u in r[x] if u[i]in U and u[i+1]in U}))
            details.append([x,ids[x],'/'.join(snd[x]),' '.join(u[21]for u in r[x]if u[21]),at(27),at(35),at(37),
                            words(x),poem.count(x),ms.count(x),len({y for y in U if z[y].endswith(z[x][-1])})])
    check('family17_heads','字 构形 四栏 韵表号 文海 甲切 乙切 词号 月诗 百法 同末字数',details,save)
    check('family17_check','固定部 试段 含段全表 组外可比音 组外可比切 组外有同切者 组外有同音者 另见异写',evidence,save)
    # Hold one last component out of a family, insist that all the rest
    # share a recorded reading. This tests repetition, not prediction
    # across lexicographically independent sources.
    for name,func in [('文海',fq),('并查',lambda x:spellers(r,z,x)),('全音',lambda x:{sig(x)}if sig(x)else set())]:
        for b,g in sorted(series.items()):
            if len(g)<3:continue
            for x in sorted(g):
                common=set.intersection(*(func(y)for y in g-{x}))
                if not common:continue
                found=func(x)
                def show(c):return ' '.join('/'.join(t)if isinstance(t,tuple)else t for t in sorted(c))
                held.append([name,b,x,chars(g-{x}),show(common),show(found),'缺'if not found else '合'if found&common else '异'])
        print(name,Counter(t[-1]for t in held if t[0]==name))
    check('family17_hold','试法 固定部 留字 余字 所推 所见 结果',held,save)
    rows=[]
    for x in sorted(trio):
        rows.append([x,ids[x],'/'.join(snd[x]),' '.join(sorted(fq(x))),words(x),poem.count(x),ms.count(x),
                     ' '.join(sorted(db[x]-{z[x]}))])
    check('family17_trio','字 构形 四栏 反切 词号 月诗 百法 他序',rows,save)
    parts=[]
    for c in ['𘢸','𘠨','𘢐','𘢸𘠨','𘠨𘢐','𘢸𘠨𘢐','𘢉','𘢌','𘦳']:
        a={x for x in U if c in z[x]}
        h={x for x in a if any(flat(t)==c for t in forms[x].values())}
        var={x for x in U-a if any(c in t for t in db[x])}
        more={x for x in ids.keys()-U if c in flat(ids[x])}
        parts.append([c,len(a),len(h),sum('𗾂𗑸'in fq(x)for x in a),len(var),len(more),chars(var)if len(c)>1 else '',chars(more)if len(c)>1 else ''])
    check('family17_parts','所试 顺连 成段 同切 异写字增 另字头增 异写增多件 另字头增多件',parts,save)
    print(parts[3:6])
    # Check why the apparent first graph in a series depends on the seed.
    proof=[]
    for g in read('frames17_groups'):
        if not (trio&set(g['成员'])):continue
        t=g['试段']
        for x in sorted(trio):
            if x not in g['可取处']:continue
            order=x+chars(trio-{x})
            done=set()
            seq=[]
            from frames17 import options,supply
            for y in order:
                have=defaultdict(set)
                for k in z[y]:have[k].add(k)
                for k in tokens(t).values():have[k].add('+'+t)
                for q in done:
                    for k in forms[q].values():have[k].add(q)
                route=next(cut for cut in options(forms[y])if supply([have[k] for k in cut]))
                seq.append(' '.join(route))
                done.add(y)
            proof.append([t,x,order,*seq])
    check('family17_start','预置 先写 一例 首字所取 次字所取 末字所取',proof,save)
    print('first',Counter(t[1]for t in proof))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
