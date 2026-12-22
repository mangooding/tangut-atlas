"""Recompute v1.7 with public tables. Dependencies are conjunctions within a row, alternatives across rows."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
from lineage import CYCLES, REG, SUB, VALID, TABS, HEAD, read, check, collect
from strata import layers


def counts(xs):
    return [len(xs),sum(REG[x]['分组']!='余' for x in xs),sum(REG[x]['分组']=='少' for x in xs)]


def merge(save):
    records=defaultdict(list)
    fresh=set()
    for k in TABS:
        for r in read(k):
            x,name,u,v,h,t,why,lim=[r[c] for c in HEAD.split()]
            assert x in REG and {u,v}<=VALID and len({x,u,v})==3 and why and lim
            z=h+t if name!='框嵌' and x!='𗈏' else h[:1]+t+h[1:]
            assert z==REG[x]['原构件序'],(x,z)
            records[x].append([k,name,u,v,h,t,why,lim])
            fresh.add((x,u,v,k))
    assert counts(records)==[36,18,6]
    assert counts(set(REG)-records.keys())==[171,62,22]
    parts=defaultdict(Counter)
    for r in read('lineage_segments'):
        for name in ['全表对','组外对','碑珠对']:
            parts[r['字']][name]+=int(r[name])
    partial={r['字']:r for r in read('lineage_partial')}
    note={r['字']:r['考按'] for r in read('scarce_notes')}
    scan={r['字']:r for r in read('resound_scan')}
    assert set(REG)==set(parts)==set(scan) and len(note)==28 and not set(partial)&records.keys()
    rows=[]
    for x,r in sorted(REG.items()):
        d=parts[x]
        t=records.get(x,[])
        if t:
            label='试案'
        elif x in partial:
            label='局部'
        elif not d['全表对']:
            label='连续段不齐'
        else:
            label='有形待证'
        supporting=' '.join(partial[x][k]for k in ('参照','关系','依据','限制')) if x in partial else ''
        rows.append([x,r['分组'],r['原构件序'],scan[x]['本字四栏'],r['掌中珠位'],label,
                     d['全表对'],d['组外对'],d['碑珠对'],len(t),len({(a[2],a[3])for a in t}),
                     ' '.join(sorted({a[0] for a in t})),*(t[0][1:] if t else ['']*7),supporting,note.get(x,'')])
    check('eighth','字 分组 构件序 四栏 掌中珠位 结论 全表形式 组外形式 碑珠形式 记录数 对数 据表 途径 前字 后字 前段 后段 依据 限制 局部旁证 同码及笔段考按', rows,save)
    print('records',sum(len(r)for r in records.values()),len(set(p[:3]for p in fresh)))
    for k in ['试案','局部','连续段不齐','有形待证']:
        print(k,counts([r[0]for r in rows if r[5]==k]))
    return sorted(fresh)


def graph(rows):
    out=defaultdict(list)
    for x,u,v,k in rows:
        assert x in SUB and len({x,u,v})==3
        out[x].append((u,v,k))
    return out


def keys(paths):
    # All unsolved heads supplied. No minimum solution can need a key already reachable.
    blocked=set(paths)-layers(paths,paths).keys()
    for n in range(len(blocked)+1):
        good=[''.join(p)for p in combinations(sorted(blocked),n)
              if len(layers(blocked-set(p),paths))+n==len(blocked)]
        if good:
            return good


def forced(paths,seeds):
    # If we refuse to release a single graph, every other graph now unreachable
    # requires that graph earlier in every valid schedule with the given seeds.
    freq=Counter()
    supplies={t for arr in paths.values()for u,v,_ in arr for t in (u,v)} & paths.keys()
    for seed in seeds:
        unresolved=set(paths)-set(seed)
        assert len(layers(unresolved,paths))==len(unresolved)
        for x in sorted(supplies):
            pool=unresolved|{x}
            muted={z:paths[z] for z in pool if z!=x}
            lost=pool-layers(pool,muted).keys()-{x}
            for y in lost:
                freq[x,y]+=1
    return freq


def order(fresh,save):
    old=collect()
    original=graph(old)
    oldkeys=keys(original)
    assert oldkeys==[r['假定先给的字']for r in read('anchors')]
    base=old+fresh
    proposals=[(r['字'],r['前字'],r['后字'],'lineage_routes')for r in read('lineage_routes')]
    additions=[proposals[:3],proposals[3:4],proposals[4:]]
    modes=['共尾','刀条','同音']
    stages=[]
    chosen=[]
    tests={}
    for mask in range(-1,8):
        a=old if mask<0 else base+sum([additions[j]for j in range(3)if mask&(1<<j)],[])
        paths=graph(a)
        lv=layers(SUB,paths)
        conditional=layers(paths,paths)
        seeds=keys(paths)
        name='七轮' if mask<0 else '+'.join(modes[j]for j in range(3)if mask&(1<<j)) or '仅新增'
        stages.append([name,len(paths),len(lv),*[sum(i==j for i in lv.values())for j in range(1,4)],
                       len(conditional),len(seeds[0]),len(seeds),''.join(sorted(paths.keys()-conditional.keys()))])
        for s in seeds:
            order=layers(paths.keys()-set(s),paths)
            chosen.append([s,name,len(s),*[sum(v==j for v in order.values())for j in range(1,max(3,max(order.values()))+1)]])
        if mask>=0:
            freq=forced(paths,seeds)
            tests[mask]={edge for edge,n in freq.items() if n==len(seeds)}
        assert len(seeds)==(32 if mask<0 else 2**(6-mask.bit_count()))
    print(stages)
    assert [len(lv),len(conditional),len(seeds)]==[226,231,8]
    assert all(sum(x in s for x in p)==1 for s in seeds for p in ['𗁹𗙉','𗮋𘚄','𗳲𗼶'])
    assert all(len(r)==6 for r in chosen)
    check('order_modes','方法 有案 组外可排 层一 层二 层三 再给未拟可排 起点下限 最小组合 待破循环及牵连',stages,save)
    check('order_keys','起点 方法 数量 层一 层二 层三',chosen,save)
    cross=[]
    for s in oldkeys:
        v=layers(paths.keys()-set(s),paths)
        unmet=paths.keys()-set(s)-v.keys()
        assert unmet==set('𗳲𗼶')
        part=''.join(x for x in s if x in '𗁹𗙉𗮋𘚄')
        opts=[key for key in seeds if set(part)<=set(key)]
        assert len(opts)==2
        cross.append([s,len(v),''.join(sorted(unmet)),part,*opts])
    check('order_cross','原起点 另排 未能排入 仍需保留 最小甲 最小乙',cross,save)
    deps=freq
    stable=set.intersection(*tests.values())
    print('all scenarios',len(stable),'variable',sorted(tests[7]-stable))
    rows=[[x,y,n,'恒先' if n==len(seeds) else '随起点而变',sum((x,y) in v for v in tests.values()),
           ''.join(str(int((x,y)in tests[k])) for k in range(8))]for (x,y),n in sorted(deps.items())]
    print('precedence',Counter(deps.values()),'always',[(x,y)for (x,y),n in deps.items()if n==8])
    check('order_required','字 后字 先于后字的必需次数 条件 恒先条件数 各条件下是否恒先',rows,save)
    solutions=[layers(paths.keys()-set(s),paths)for s in seeds]
    rows=[]
    for x in sorted(SUB):
        pairs=paths.get(x,())
        def code(level):
            return level.get(x,'待证'if pairs else '未拟')
        rounds=[t.get(x,0)for t in solutions] if pairs else []
        first=''.join(sorted(u for (u,v),n in deps.items()if x==v and n==len(seeds)))
        later=''.join(sorted(v for (u,v),n in deps.items()if x==u and n==len(seeds)))
        rows.append([x,'本轮' if x in REG else '既有',len({(u,v)for u,v,_ in pairs}),
                     code(lv),code(conditional),','.join(map(str,rounds)),first,later,
                     ' '.join(u+v+'@'+k for u,v,k in pairs)])
    check('order_full','字 轮次 对数 组外起步 再给未拟 八解层数 必须在先者 必须在后者 据表',rows,save)
    print('current',Counter(lv.get(x) for x in paths if x in REG),'blocked',
          [(x,[(u,v) for u,v,k in paths[x]]) for x in sorted(conditional.keys()-lv.keys())])
    assert deps['𗹊','𘍚']==deps['𘍚','𘍜']==deps['𗹊','𘍜']==len(seeds)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    if not __debug__:
        p.error('Keep assertions enabled.')
    order(merge(args.write),args.write)
