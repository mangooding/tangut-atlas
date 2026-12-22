"""Historical witnesses, constrained minima and the reach of the previous 389 characters."""
import argparse
from collections import Counter,defaultdict
from pathlib import Path
from tenth import CORE, D, U, OPS, NEW, ROOTS, CASES, TARGETS, W, strings, read, check
from lineage import attested_columns
from find_minimum import discover
from minimum import segments, lower

# Andrew West, Archive 2020, threads 6 and 7 of 31 October (Fu Ssu-nien Library).
# The proposed 年 is lost and never enters G. Offsets are within each excerpt.
G1 = '𗽝𗉔𘒏𗧼𗅂'
G2 = '𘀗𗙀𗅲𗯿𗂧𗴴𗍫'
# West, Baisigou F065. Only the opening date, not the pillar F064.
B = '𗣼𘝯𘃠𗀋𗰗𘕕𗤒𗏁𗼑𗰭𘕕𗾞'


def places(text,x):
    return ','.join(str(i) for i,c in enumerate(text,1) if c==x)


def reach(z,parts,ops,origin):
    known={x:(0,'','','') for x in origin}
    frontier=set(origin)
    seen=defaultdict(list)
    level=0
    while frontier:
        for x in sorted(frontier):
            for p in parts[x]:
                if len(seen[p])<2:seen[p].append(x)
        level+=1
        fresh={}
        for x in U-known.keys():
            q=z[x]
            for j in range(1,len(q)):
                uv=next(((u,v)for u in seen[q[:j]]for v in seen[q[j:]]if u!=v),None)
                if uv:
                    fresh[x]=(level,''.join(uv),j,'连续')
                    break
            else:
                for group in ops.get(x,[]):
                    if set(group)<=known.keys():
                        fresh[x]=(level,group,'','补案')
                        break
        known.update(fresh)
        frontier=fresh
    return known


def test(folder,save):
    z=strings(folder)
    parts={x:segments(v)for x,v in z.items()}
    cols=attested_columns(folder)
    li=set(cols[0])
    pearl=set.union(*(set(t)for t in cols[1:]))
    g,b=set(G1+G2),set(B)
    assert [len(v)for v in [g,li,b,pearl]]==[12,614,11,1511]
    assert (g|b)<=U and '𗤒' not in g
    stages=[('瓜',g),('碑',li),('牌',b),('珠',pearl)]
    first={x:next((i for i,(_,t)in enumerate(stages,1)if x in t),0)for x in U}
    out=[]
    for label,t in stages:
        out.append([label,len(t),len(t&CORE),len(t&ROOTS),len(t&TARGETS.keys()),
                    ''.join(sorted(t&TARGETS.keys())),''.join(sorted(t&CASES.keys())),
                    ''.join(sorted(t&CORE))])
    check('early10_sources','材料 见字 原必给 原不能排得 余组数 余组字 新案字 原必给字',out,save)
    merged=OPS|NEW
    idx=defaultdict(set)
    for x in U:
        for c in set(z[x]):idx[c].add(x)
    coreparts={c for c,ys in idx.items() if ys&CORE}
    # The 12 written forms in G require three more groups, even if the extra
    # recipes are allowed. Prove each lower constraint separately.
    segindex=defaultdict(set)
    for x,seqs in parts.items():
        for p in seqs:segindex[p].add(x)
    gates=[idx['𘩩'],idx['𘢬'],set(next(t['成员']for t in read('seed_blocks')
                                       if t['组号']=='EB290'))]
    assert len(set.union(*gates))==sum(map(len,gates))==98
    for t in gates:
        assert t.isdisjoint(CORE) and len(t&g)==1
        lower(t,z,segindex,merged)
    rows=[]
    seen=[]
    for variant,grants in enumerate(['𗽝𗯿𗴴','𘝸𗯇𗵠','𗿃𗓬𗵐'],1):
        levels=reach(z,parts,merged,CORE|set(grants))
        assert g<=levels.keys()
        seen.append(set(levels))
        for x,t,y in zip('𗽝𗯿𗴴',gates,grants):
            assert x in t and y in t
            rows.append([variant,x,len(t),''.join(sorted(t)),y,*levels[x][:3],len(levels)])
    check('early10_gua','选法 本字 组数目 组员 另给 轮次 供字 切位 共得',rows,save)
    assert seen[0]==seen[1]==seen[2] and len(seen[0])==4079
    records=[]
    for c,ys in sorted(idx.items()):
        records.append([c,len(ys),len(ys&CORE),len(ys&(CORE-D)),
                       *[len(ys&t) for _,t in stages],''.join(sorted(ys&TARGETS.keys())),
                       ''.join(sorted(ys&g)),''.join(sorted(ys&li)),''.join(sorted(ys&b))])
    check('early10_parts','构件 字数 旧389 新383 瓜 碑 牌 珠 待考字 瓜字 碑字 牌字',records,save)
    core=reach(z,parts,OPS,CORE)
    now=reach(z,parts,merged,CORE-D)
    counts=[]
    for name,lv in [('原389连续',reach(z,parts,{},CORE)),('原389兼收',core),
                  ('原389加新案',reach(z,parts,merged,CORE)),('新383加新案',now),
                  ('新344加新案',reach(z,parts,merged,ROOTS-D))]:
        counts.append([name,len(lv),' '.join(str(v) for _,v in sorted(Counter(t[0]for t in lv.values()).items())),
                      len(TARGETS.keys()&lv.keys()),len(lv.keys()&g),len(lv.keys()&li),
                      len(lv.keys()&b),len(lv.keys()&pearl)])
    check('early10_reach','初给 共得 起字及各轮 余组 瓜 碑 牌 珠',counts,save)
    assert len(coreparts)==437 and len(core)==3999
    trace=[]
    for x in sorted(U):
        t=core.get(x,('','','',''))
        hit=stages[first[x]-1][0] if first[x] else ''
        trace.append([x,'是' if x in CORE else '', '是' if x in CORE-D else '',
                      places(G1,x),places(G2,x),','.join(cols[0].get(x,())),places(B,x),
                      *[','.join(v.get(x,()))for v in cols[1:]],hit,*t,
                      ''.join(c for c in z[x] if c not in coreparts),now.get(x,('',))[0]])
    check('early10','字 原389 新383 瓜司名 瓜年号 碑段 牌日期 珠正文夏词 珠正文左注 珠俄影夏词 珠俄影左注 首见组 原389轮次 供字 切位 取法 原389缺件 新383轮次',trace,save)

    # Document date order is a property of these four EXCERPTS only.
    def relation(x,y):
        if x not in U:return '供字表外'
        i,j=first[x],first[y]
        if i*j==0:
            return '仅供' if i else '仅本' if j else '皆缺'
        return '供先见' if i<j else '本先见' if j<i else '同组'
    links=[]
    def add(label,x,opts):
        for u in sorted(set(''.join(opts))):
            links.append([label,x,u,first[x]or '',first.get(u)or '',relation(u,x),int(all(u in o for o in opts))])
    for x,opts in sorted(NEW.items()):add('新案',x,opts)
    for t in read('ninth_required'):
        if t['恒先条件数']=='32':add('前六对',t['后字'],[t['字']])
    for r in read('control'):add('原对',r['字'],[r['原对']])
    for r in read('seed_order'):
        if r['前供']:add('例一',r['字'],[r['前供']+r['后供']])
    check('early10_pairs','组 本字 供字 本字所见 供字所见 关系 本组各式必含',links,save)
    print('relations',Counter((row[0],row[5])for row in links))
    assert [x[:3]+[x[5]]for x in links if x[0]=='新案' and x[2]=='𗼻']==[['新案','𗽝','𗼻','本先见']]
    # Exact cost of including characters already seen. Re-search a disjoint lower
    # certificate and one attaining schedule. Only new choices are charged.
    summary=[]
    blocks=[]
    for label,observed in [('瓜',g),('碑',g|li),('牌',g|li|b),('珠',g|li|b|pearl)]:
        lv=reach(z,parts,merged,observed)
        start,packing,roots,counts=discover(z,'E',observed,NEW)
        assert roots-observed==(ROOTS-D)-observed
        assert observed<=start and len(start-observed)==len(roots-observed)+len(packing)
        for i,t in enumerate(sorted(packing+[frozenset([x]) for x in roots-observed],
                                    key=lambda t:(len(t),sorted(t))),1):
            choice,=t&start
            blocks.append([label,i,''.join(sorted(t)),choice])
        summary.append([label,len(observed),len(lv),len(roots-observed),len(packing),
                        len(start-observed),len(start),' '.join(map(str,counts))])
    check('early10_cost','累至 已见 仅从已见共得 缺单字 缺组 最少再给 总起字 各轮',summary,save)
    check('early10_blocks','累至 序 组内字 取字',blocks,save)
    print('cost',summary)
    print('reach',len(now))
    print('137',len(TARGETS.keys()&core.keys()),len([x for x in TARGETS if set(z[x])<=coreparts]))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    args=p.parse_args()
    test(args.inputs,args.write)
