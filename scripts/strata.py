"""Find which proposals can be ordered without assuming one another."""
import argparse
from collections import defaultdict
from itertools import combinations
from extend import VALID,read
from seventh import check


def collect():
    rows=set()
    for k in ('proposals sound_pairs word_pairs joins fourth_pairs bridges supplement links '
              'traces flips tone_cases word_cases seventh').split():
        for r in read(k):
            x=r['字']
            if k=='sound_pairs' and r['组']=='旁':
                continue
            if k=='seventh' and r['路径'] not in ('珠','少'):
                continue
            if k=='flips' and r['词序']!={'𘀻':'7444','𘇎':'13286','𘈿':'11326','𘖲':'9871'}.get(x):
                continue
            left,right={'proposals':('来源甲','来源乙'),'flips':('取前','取后')}.get(k,('前字','后字'))
            rows.add((x,r[left],r[right],k))
    # Three hand-edited alternatives in v1.5.0. Keep the type of evidence.
    for x,u,v in ['𗄇𗄐𗆋','𘂵𘂴𘈱','𘐭𘐞𗜈']:
        rows.add((x,u,v,'sixth'))
    return sorted(rows)


def layers(universe,paths):
    """Require both inputs, allowing alternative pairs. Earliest rounds are simultaneous."""
    unknown=set(universe)
    level={}
    i=1
    while True:
        found={x for x in unknown if any(u not in unknown and v not in unknown for u,v,_ in paths.get(x,()))}
        if not found:
            return level
        for x in found:
            level[x]=i
        unknown-=found
        i+=1


def run(save):
    sample={r['字'] for r in read('review')}
    current={r['字'] for r in read('seventh')}
    unsolved={r['字'] for r in read('seventh') if not r['路径']}
    paths=defaultdict(list)
    for x,u,v,k in collect():
        assert {x,u,v}<=VALID|{'𘈥'} and len({x,u,v})==3,(x,u,v,k)
        paths[x].append((u,v,k))
    solved=set(paths)
    assert solved==sample-unsolved,(solved-sample,sample-unsolved-solved)
    levels=[layers(pool,paths) for pool in (sample,solved,current)]
    for lv in levels:
        for sub in (sample,current):
            print([sum(lv.get(x)==i for x in sub)for i in range(1,max(lv.values())+1)])
    outside=solved-set(levels[1])
    print('blocked',len(outside),''.join(sorted(outside)))
    keys=[]
    for n in range(len(outside)+1):
        for given in combinations(sorted(outside),n):
            if len(layers(outside-set(given),paths))+n==len(outside):
                keys.append([''.join(given),n])
        if keys:
            break
    assert [len(t) for t in levels]==[184,190,30]
    assert [len(set(t)&current) for t in levels]==[26,26,30]
    assert len(keys)==32 and n==5
    cycles=['𗁹𗙉','𗎎𘇨','𗘵𘟟','𗮋𘚄','𘍄𘘎']
    assert all(len(set(k)&set(pair))==1 for k,_ in keys for pair in cycles)
    print('seeds',n,len(keys),keys[:2])
    tab=[]
    for x in sorted(sample):
        def show(lv):
            return lv.get(x,'待证' if x in solved else '未拟')
        tab.append([x,'本轮'if x in current else '此前',len(paths.get(x,())),show(levels[0]),
                    show(levels[1]),show(levels[2]) if x in current else '',
                    ' '.join(u+v+'@'+k for u,v,k in paths.get(x,()))])
    check('strata','字 轮次 来源对记录 外置组外字 外置未拟字 仅考本轮 前后字与据表',tab,save)
    check('anchors','假定先给的字 数量',keys,save)
    # Count distinct targets for which every registered option needs this head.
    tab=[]
    for x in sorted(VALID|{'𘈥'}):
        targets={y for y in solved if any(x in (u,v) for u,v,k in paths[y])}
        fixed={y for y in targets if all(x in (u,v) for u,v,k in paths[y])}
        if targets:
            tab.append([x,len(targets),len(fixed),''.join(sorted(fixed)),''.join(sorted(targets-fixed)),
                        '组外'if x not in sample else '未拟'if x in unsolved else '有案'])
    tab.sort(key=lambda r:(-r[2],-r[1],r[0]))
    assert len(tab)==533
    check('suppliers','字 所涉字数 各案必用字数 必用 可替 来源层',tab,save)
    print('suppliers',len(tab),tab[:4])


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    if not __debug__:
        parser.error('Keep assertions enabled.')
    run(parser.parse_args().write)
