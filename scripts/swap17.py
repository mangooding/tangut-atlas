"""Two robustness tests. A lexicographic variant may replace a singleton
in the serial model. A dictionary gloss elsewhere may support a terminal.
Neither test is evidence for chronological priority.
"""
from frames17 import U,read,chars,strings,check,Path,Counter,defaultdict,argparse,source,flat,tokens
from pieces16 import solve,audit
import gzip,json

def run(folder,save):
    z=strings(folder)
    ids=source(folder,z)
    from few import variants
    db,_=variants(folder/'few11var.html',z)
    atoms=set(''.join(z.values()))
    solo=[r for r in read('solo17')if r['原85']=='1']
    pool=defaultdict(set)
    linear=defaultdict(set)
    for x in U:
        for b in tokens(ids[x]).values():pool[flat(b)].add(x)
        for i in range(len(z[x])):
            for j in range(i+1,len(z[x])+1):linear[z[x][i:j]].add(x)
    vs=[]
    selected={}
    from pieces16 import cuts,distinct
    def witness(tab,s,x):
        for parts in cuts(s,3):
            take=distinct([sorted(tab[b]-{x})for b in parts])
            if take:return take,' '.join(parts)
        return '',''
    for t in solo:
        x=t['字']
        u=t['件']
        for b in t['本字免件异写'].split():
            assert b in db[x]
            cuts1=witness(linear,b,x)
            cuts2=witness(pool,b,x)
            vs.append([x,z[x],u,b,chars(set(b)-atoms),*cuts1,*cuts2])
            if cuts2[0] and not set(b)-atoms:selected.setdefault(x,b)
    check('swap17_forms','字 原形 独件 异写 新件 顺取字 所取 供者成段 取段',vs,save)
    print('variants',len(vs),len(selected),chars(selected))
    common={r['字']:r['别序']for r in read('solo17_code')if r['原85']=='1'and r['另见该异写']=='1'}
    seed={x for x in U if len(z[x])==1}
    old={t['输入']:t['给形']for t in read('pieces16_supply')if t['类别']=='双件'}
    runs=[]
    for name,changes in [('原表',{}),('双证',common),('成段',selected)]:
        a=z|changes
        available=set(''.join(a.values()))
        assert available<=atoms
        tok={t:t for t in available-set(''.join(a[x]for x in seed)) -set(''.join(old.values()))}
        assert all(s in a[x]for x,s in old.items())
        h=solve(a,{},seed,tok|old,U,False)
        audit(a,h,{},tok|old)
        counts=Counter(q[0]for q in h.values())
        runs.append([name,chars(changes),len(seed),len(tok),len(old),len(available),chars(atoms-available),len(h),' '.join(str(counts[i])for i in sorted(counts))])
    print('runs',[(r[0],*r[2:6],r[-1])for r in runs])
    check('swap17','取法 换字 单件整字 单件 双件 总种 撤件 字数 逐轮含零',runs,save)
    # Hand-chosen cue characters, excluding the target family from both
    # numerator and denominator. No automatic sense disambiguation.
    heads={r['字'] for r in read('family17_heads')}
    td={r['form']:r for r in json.load(gzip.open(folder/'tdo5.gz'))}
    zh={x:''.join(td.get(x,{}).get('zh',[]))for x in U-heads}
    ok={x for x,s in zh.items()if s and '暫無解釋'not in s and '暂无解释'not in s}
    result=[]
    for x,cue in [('𗏭','地土壤'),('𗏵','末尾東东'),('𗏸','門门閾阈檻槛坎'),('𗲚','墓墳坟葬'),('𗲛','四'),('𗲰','搗捣打剁'),('𗏣','方向'),('𗏽','縫缝綴缀'),('𗐀','助幫帮'),('𘒶','佛'),('𘒸','寶宝')]:
        term=z[x][-1]
        group={y for y in ok if z[y].endswith(term)}
        related={y for y in ok if set(zh[y])&set(cue)}
        result.append([x,term,cue,len(group),len(group&related),chars(group&related),len(ok-group),len(related-group)])
    check('swap17_mean','字 末件 查义 同末可查 同末命中 命中字 异末可查 异末命中',result,save)
    print('meaning',[(r[0],r[3],r[4],r[-1])for r in result])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
