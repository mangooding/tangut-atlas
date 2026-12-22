"""Tenth pass: account for all residuals and test which members of the old core can be omitted."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
from minimum import U, additions, expand, read, check, segments, strings

TABS = ['link10_cases','rare10_cases','shape10_cases','cross10_cases','follow10_cases']
TARGETS = {r['字']:r for r in read('ninth') if not r['途径']}
CORE = {r['字'] for r in read('seed_status') if r['五法必给']}
BLOCKS = [r for r in read('seed_blocks') if r['模式']=='E' and r['选择']]
ROOTS = {r['成员'] for r in BLOCKS if r['性质']=='单字'}
W = [{r['选择'][i] for r in BLOCKS} for i in range(len(BLOCKS[0]['选择']))]
CASES = {r['字']:(name,r) for name in TABS for r in read(name)}
NEW = {x:[r['供字']] for x,(_,r) in CASES.items()}
NEW['𗽝'].append('𗉔𘝸')
NEW['𗵧'].append('𗵒𘊟𗷲')
D = ROOTS & NEW.keys()
OPS = additions('E')
OLD = {r['字']:[y.split('@')[0] for y in r['据表'].split()] for r in read('ninth_order') if r['据表']}


def select(cases, layer):
    return {x:v for x,v in cases.items() if layer=='全' or CASES[x][1]['级别']=='留取'}


def pool(initial,rules):
    seen = {x:0 for x in initial}
    level = 1
    while True:
        fresh = {x for x,opts in rules.items() if x not in seen and any(set(t)<=seen.keys() for t in opts)}
        if not fresh:
            return seen
        seen.update(dict.fromkeys(fresh,level))
        level += 1


def collate(save):
    assert len(CORE)==389 and len(ROOTS)==350 and len(TARGETS)==137
    assert len(CASES)==sum(len(read(n)) for n in TABS)==20 and CASES.keys()<=TARGETS.keys()
    assert D==set('𗼂𗵧𗷄𘗳𘈙𘜩') and len(NEW.keys() & CORE)==6
    assert len(OLD)==272 and not OLD.keys() & NEW.keys()
    for x,opts in NEW.items():
        assert all(len(t)==len(set(t)) and 2<=len(t)<=3 and set(t)<=U-{x} for t in opts)
    remain = TARGETS.keys()-CASES.keys()
    assert len(remain)==117
    assert Counter(TARGETS[x]['分组'] for x in remain)=={'余':70,'难':30,'少':17}
    oldgroup = {t['字'] for t in read('ninth_order')}
    # Like ninth_order this local comparison permits the recorded external donor.
    initial = (U|{'𘈥'})-oldgroup
    levels=[]
    for kind in ('旧','留取','全'):
        rules = OLD if kind=='旧' else OLD|select(NEW,kind)
        steps = pool(initial,rules)
        levels.append(steps)
        print(kind,len(rules),Counter(steps[x]for x in oldgroup if x in steps))
    import ninth
    cycles=[]
    seeds=[]
    for label,p in [('旧',OLD),('留取',OLD|select(NEW,'留取')),('全',OLD|NEW),
                    ('去顶峰',OLD|{x:v for x,v in NEW.items() if x!='𘈙'})]:
        local={x:[(v,'')for v in choices] for x,choices in p.items()}
        lv,cond,blocked,keys,freq=ninth.analyze(local)
        must=''.join(sorted(set.intersection(*map(set,keys))))
        fixed=' '.join(sorted(u+v for (u,v),n in freq.items() if n==len(keys)))
        cycles.append((label,len(p),len(lv),len(cond),''.join(sorted(blocked)),len(keys[0]),len(keys),must,fixed))
        for i,k in enumerate(keys,1):
            schedule=ninth.expand(local,p.keys()-set(k))
            assert len(schedule)+len(k)==len(p)
            c=Counter(schedule.values())
            seeds.append([label,i,k,' '.join(str(c[j])for j in sorted(c))])
    check('tenth_cycles','取案 有案 组外起步 先给未拟 尚阻 最少 选法 必选 各选法均在先的字对',cycles,save)
    check('tenth_keys','取案 例号 另给字 各轮新增',seeds,save)
    print('cycles',[r[1:4]+r[5:8] for r in cycles])
    order=[]
    for x in sorted(oldgroup):
        choices = (OLD|NEW).get(x,[])
        order.append([x,'新' if x in NEW else '旧' if x in OLD else '未拟',' '.join(choices),
                      *[t.get(x,'') for t in levels]])
    check('tenth_order','字 来源 各案供字 旧案轮次 另加留取 另加全部',order,save)
    hints={r['字']:r['另考'] for r in read('link10_scan')}
    hints.update({r['字']:r['考按'] for r in read('shape10_scan')})
    scarce={r['字']:r['考按'] for r in read('rare10_notes')}
    assert hints.keys()==TARGETS.keys() and set(scarce)=={x for x,r in TARGETS.items() if r['分组']=='少'}
    roots = {r['字']:r['所缺'] for r in read('ninth_gaps')}
    single = read('rare10_variant')[0]
    rows=[]
    for x,r in sorted(TARGETS.items()):
        tab,t = CASES.get(x,('',{}))
        rows.append([x,r['分组'],r['构件序'],r['四栏'],roots[x],'是' if x in CORE else '',
                     t.get('级别','待证'),*[t.get(k,'') for k in ('途径','供字','取法','依据','限制')],
                     tab,hints[x],scarce.get(x,''),single['比照字'] if x==single['字'] else ''])
    check('tenth','字 分组 构件序 四栏 上轮所缺 五法必给 复算组 途径 供字 取法 依据 限制 据表 复核 少证考按 异写参照',rows,save)
    print('待证',len(remain),'本轮',Counter((t['分组'],t['原类'])for x,t in TARGETS.items() if x in NEW))


def proof(path,save):
    z=strings(path)
    parts = {x:segments(s)for x,s in z.items()}
    index = defaultdict(set)
    for x,pp in parts.items():
        for p in pp:
            index[p].add(x)
    # E already permits every recipe except the six listed changes.
    for x in NEW.keys()-D:
        for u,v in NEW[x]:
            assert any(z[x][:j] in z[u] and z[x][j:] in z[v] for j in range(1,len(z[x])))
    assert all(not any((a:=index[z[x][:j]]-{x}) and (b:=index[z[x][j:]]-{x}) and
                   len(a|b)>1 for j in range(1,len(z[x]))) for x in D)
    assert D<=ROOTS and D.isdisjoint(OPS)
    # Each new minimum extends to an E minimum by restoring the dropped roots.
    # Conversely each listed E witness minus these six builds the entire table.
    new = OPS|NEW
    schedules=[]
    for i,w in enumerate(W,1):
        start=w-D
        assert len(start)==659
        counts,_=expand(start,z,parts,new)
        schedules.append((i,len(start),' '.join(map(str,counts))))
    check('tenth_proof','原E例 起字数 各轮新增',schedules,save)
    assert set.intersection(*W)-D==CORE-D and len(set.union(*W)-D)==1526
    # Adding back any subset can only remove demand for these rules.
    # A grant concerns the TARGET of one exceptional rule, not a mandatory donor.
    tests=[]
    for mask in range(64):
        drop={x for i,x in enumerate(sorted(D)) if mask>>i&1}
        counts,_=expand(W[0]-drop,z,parts,OPS|{x:NEW[x]for x in drop})
        tests.append([mask,''.join(sorted(drop)),665-len(drop),389-len(drop),
                      350-len(drop),' '.join(map(str,counts))])
    check('tenth_subsets','编号 另准各字 最少 必给 不能排得 例一各轮新增',tests,save)
    # E: a non-singleton forced by minimality can always be traded for
    # its two non-initial donors. If even one were initial, it was not forced.
    swaps=[]
    for x in sorted(CORE-ROOTS):
        for j in range(1,len(z[x])):
            pair=next(((u,v) for u in sorted(index[z[x][:j]]-{x})
                       for v in sorted(index[z[x][j:]]-{x,u})),None)
            if pair: break
        assert pair and not W[0].intersection(pair)
        u,v=pair
        c,_=expand((W[0]-{x})|{u,v},z,parts,OPS)
        nc,_=expand((W[0]-D-{x})|{u,v},z,parts,new)
        swaps.append([x,u,v,j,z[x][:j],z[x][j:],666,' '.join(map(str,c)),660,' '.join(map(str,nc))])
    check('tenth_swaps','删字 另给前字 另给后字 切口 前段 后段 旧起字总数 旧各轮新增 新起字总数 新各轮新增',swaps,save)
    print('去六',schedules[0], '另加一',len(swaps), '例',swaps[:1])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    args=p.parse_args()
    collate(args.write)
    if args.inputs:proof(args.inputs,args.write)
