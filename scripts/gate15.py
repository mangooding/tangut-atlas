"""Recompute the global minimum and all dependencies after the fifteenth review."""
import argparse
from collections import Counter,defaultdict
from pathlib import Path
from loss11 import U,R,read,check,strings,chars,segments,reach
from gate11 import bracket,reduce_edges
from epoch13 import J,schedule
from nucleus15 import E,G,K as T,S,O,index,dating,baseline,closed_inputs,phases
from loss11 import masks
from fifteenth import fresh
P={(t['甲'],t['乙'])for t in read('gate14_pairs') if t['十三订']=='1'}
B={x for x in U if G[x]['今有牵连无式']=='1'}

def revised(z,ops,*,basis=False):
    from loss11 import W,D,R
    from minimum import lower,positions,expand
    ix=index(z)
    parts={x:segments(s)for x,s in z.items()}
    prior={t['组号']:set(t['成员'])for t in read('seed_blocks') if t['模式']=='E'}
    skip={'EB038','EB132','EB119','EB299','ES262','EB128','EB311','EO061'}
    skip.update(k for k,t in prior.items() if t<=D|(R&ops.keys()))
    held={t['组号']for t in read('seed_blocks')if t['模式']=='E' and t['选择']}-{'EB302'}|{'EO004','EO077'}
    blocks={k:b for k,b in prior.items() if k not in skip and k in held}
    blocks['幸']=set('𘓦𘓧')
    extra=[t for k,t in prior.items() if k not in skip|held]
    assert sum(map(len,blocks.values()))==len(set.union(*blocks.values()))
    ok=closed_inputs(z,ops,ix)
    extra=[b for b in extra if all(not ok(c,b) for c in b)]
    for b in [*blocks.values(),*extra]:lower(b,z,ix,ops)
    drop=D|((R&O.keys())-{'𘓧'})|{'𗏌','𗏛'}|prior['EB119']|prior['EB299']|prior['EB128']|prior['EB311']|prior['EB038']|set('𗫘𘑚')
    starts=[w-drop for w in W]
    starts=list(map(set,dict.fromkeys(map(frozenset,starts))))
    u,v=blocks['EO004'],blocks['EO077']
    crossing=prior['EB302']
    fixed=starts[0]-(u|v)
    variations=[fixed|{x,y}for x in sorted(u)for y in sorted(v)if crossing&{x,y}]
    starts=starts[:1]+[starts[0]-{'𘓧'}|{'𘓦'}]+[v for v in variations if v!=starts[0]]+starts[1:]
    # Two newly exposed crossings. Check the complete original blocks,
    # even when the working rows only need their 3 and 2 surviving members.
    extra.extend([set('𗅮𗊆𗊗𗏛𗒥𗕘𗛮𗜛𗡡𗢢𗣖𗦀𗦠𗩍𗭿𗸴𗸵𘆓𘆤𘇴𘉵𘓄𘓓𘙚𘛍𘛥'),
                  set('𗆣𗋺𘀝𘀞𘀟𘀠𘀡𘀢𘀣𘀤𘀥𘴎')])
    for b in extra[-2:]:lower(b,z,ix,ops)
    fixed=[(w-blocks['EB127']-blocks['EB017'])|set('𘛥𘀢')for w in starts]
    for k,j,opts in [('EB127','EB308',['𘛤𗅮','𘛤𗢢']),('EB017','EB275',['𗉠𘀣'])]:
        for pair in opts:fixed.append((starts[0]-blocks[k]-blocks[j])|set(pair))
    starts=list(map(set,dict.fromkeys(map(frozenset,fixed))))
    replacement=set('𗔯𗫹')
    assert replacement in extra
    extra.remove(replacement)
    blocks['替038']=replacement
    starts=[w|{'𗔯'} for w in starts]+[starts[0]|{'𗫹'}]
    blocks['窗']=set('𗫗𗫘')
    lower(blocks['窗'],z,ix,ops)
    starts=[w|{'𗫘'}for w in starts]+[starts[0]|{'𗫗'}]
    for x in '𗅕𗋶𗮩𘈻𘈼𘈽':
        b,=[v for v in blocks.values()if x in v]
        starts.append(starts[0]-b|{x})
    assert sum(len(b) for b in blocks.values())==len(set.union(*blocks.values()))
    if basis:
        return blocks,extra,starts
    state=positions(blocks,extra,starts)
    run=[]
    for i,w in enumerate(starts,1):
        assert len(w)==len(blocks) and all(len(w&b)==1 for b in blocks.values())
        try:counts,_=expand(w,z,parts,ops)
        except AssertionError:
            from lock12 import close
            from epoch13 import force
            lost=U-close(z,ops,w,set())
            b=force(z,ops,ix,set(),lost,min(lost))
            print('blocked',i,chars(b),chars(b&set.union(*starts)),flush=True)
            raise
        assert sum(counts)+len(w)==len(U)
        run.append([i,len(w),chars(w-S),chars(S-w),' '.join(map(str,counts))])
    return starts,state,run


def main(path,save):
    z=strings(path)
    ops=O|fresh('全')
    starts,state,run=revised(z,ops)
    print('examples',len(starts))
    check('gate15_proof','例号 最少 新取 撤去 逐轮',run,save)
    print('minimum',len(starts[0]),Counter(t[0]for t in state.values()),flush=True)
    ok=closed_inputs(z,ops,index(z))
    base={b for b in baseline()if all(not ok(c,b)for c in b)}|{frozenset('𘓦𘓧')}
    d,p,_=dating(z,ops,phases(),base=base)
    assert len(d)==len(p)
    print('dated',len(d))
    check('gate15_dated','组号 阶段 指定字 组员 所取',[[i,j,y,chars(g),chars(g&d)]for i,(g,j,y)in enumerate(p,1)],save)
    rows,got=schedule(z,ops,d,phases())
    assert all(got[y]<got[x]for x,y in E)
    check('gate15_order','字 首见 生成阶段 阶段内轮次 供字 切位 取法',rows,save)
    b,holes=masks(z,ops,set.union(*starts),sorted({p for p,y in J}),True)
    assert b==U
    pairs=bracket(z,ops,starts,'all',save,'gate15')
    _,actual=masks(z,ops,starts[0],sorted(holes),True)
    dual=[]
    for p,y in sorted(J):
        single=chars(x for x in p if (x,y) in pairs)
        if not y in holes[p]:assert y not in actual[p]
        dual.append([p,y,int(y in holes[p]),int(y in actual[p]),single,
                     '单禁已失'if single else '合禁始失'if y in holes[p]else '例一可免'])
    print(Counter(v[-1] for v in dual))
    check('gate15_joint','所禁 目标 并集仍失 例一仍失 单禁即失 复核',dual,save)
    near=reduce_edges(pairs)
    src=defaultdict(set)
    dst=defaultdict(set)
    for x,y in pairs:
        assert state[y][0]=='不用'
        src[y].add(x)
        dst[x].add(y)
    # Independently identify all no-recipe graphs by testing each cut.
    ix=index(z)
    cannot=set()
    for x,s in z.items():
        if ops.get(x):continue
        for j in range(1,len(s)):
            u,v=ix[s[:j]]-{x},ix[s[j:]]-{x}
            if u and v and len(u|v)>1:break
        else:cannot.add(x)
    assert cannot==R-ops.keys() and all(state[x][0]=='必给'for x in cannot)
    tight={x for x in U if state[x][0]=='必给'}
    live=dst.keys()&cannot
    print('active',len(live),'lost',chars(B-live),'added',chars(live-B),'affected',len(set.union(*(dst[x]for x in live))))
    print('pairs',len(pairs),len(near),'lost',len(P-pairs),'added',len(pairs-P),'inverse lost',E-pairs)
    parts={x:segments(v) for x,v in z.items()}
    stages=[]
    for name,seed in [('无式',cannot),('必给',tight),('例一',starts[0])]:
        levels=reach(z,parts,ops,seed)
        stages.append(levels)
        print(name,len(seed),len(levels),len(levels.keys()&T.keys()),Counter(v[0]for v in levels.values()))
    data=[]
    for x in sorted(U):
        data.append([x,z[x],state[x][0],int(x in cannot),state[x][3],len(src[x]),chars(src[x]),len(dst[x]),chars(dst[x]),
            chars(y for y in src[x]if (y,x)in near),chars(y for y in dst[x]if (x,y)in near),G[x]['见组'],T.get(x,{}).get('分组',''),
            *[d[x][0]if x in d else ''for d in stages],int(x in live),int(x in B)])
    check('gate15','字 构件序 最少解 无式 例一起字 须经数 须经字 牵连数 牵连字 近前 近后 见组 待考 无式起步 必给起步 例一轮次 今有牵连无式 原71',data,save)
    out=[]
    for x,y in sorted(P|pairs):
        a,b=G[x]['见组'],G[y]['见组']
        cmp='缺'if not a or not b else '同'if a==b else '顺'if '瓜碑牌珠'.index(a)<'瓜碑牌珠'.index(b)else '逆'
        out.append([x,y,int((x,y)in P),int((x,y)in pairs),int((x,y)in near),a,b,cmp])
    print(Counter(v[-1]for v in out if v[3]))
    check('gate15_pairs','甲 乙 十三订 十四订 去传递 甲见 乙见 先见',out,save)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    a=ap.parse_args()
    main(a.inputs,a.write)
