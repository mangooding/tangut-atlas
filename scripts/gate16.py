"""Rebuild the minimum proof on the sixteenth set of proposals."""
from gate15 import (argparse,Counter,defaultdict,Path,U,R,read,check,strings,chars,segments,reach,
    bracket,reduce_edges,J,schedule,E,index,dating,baseline,closed_inputs,phases,masks,revised)
from pieces16 import O,K as T
from sixteenth import fresh,G
from minimum import lower,positions,expand

S={x for x in U if G[x]['例一起字']}
P={(t['甲'],t['乙'])for t in read('gate15_pairs') if t['十四订']=='1'}
B={x for x in U if G[x]['今有牵连无式']=='1'}

def again(z,ops,*,basis=False):
    blocks,extra,starts=revised(z,O,basis=True)
    ix=index(z)
    ok=closed_inputs(z,ops,ix)
    drop={k for k,b in blocks.items() if any(ok(x,b)for x in b)}
    removed=set().union(*(blocks[k]for k in drop))
    blocks={k:b for k,b in blocks.items() if k not in drop}
    extra=[b for b in extra if all(not ok(x,b)for x in b)]
    # ES095 is no longer a singleton. Its proposal nevertheless depends
    # on a member of this closed family. EB120 must choose the overlap.
    extra.append(set('𗑍𗗣𗗥𗗦𗗧𗗨𗗩𗗪𗗫𗗬𗗭𗗮𗟡𗶸𘈊𘗧'))
    assert blocks['EB120']==set('𘗧𘗨')
    starts=[w-{'𘗨'}|{'𘗧'} for w in starts]
    for b in [*blocks.values(),*extra]:lower(b,z,ix,ops)
    starts=list(map(set,dict.fromkeys(frozenset(w-removed)for w in starts)))
    if basis:return blocks,extra,starts
    state=positions(blocks,extra,starts)
    run=[]
    parts={x:segments(s) for x,s in z.items()}
    for i,w in enumerate(starts,1):
        assert len(w)==len(blocks) and all(len(w&b)==1 for b in blocks.values())
        counts,_=expand(w,z,parts,ops)
        assert sum(counts)+len(w)==len(U)
        run.append([i,len(w),chars(w-S),chars(S-w),' '.join(map(str,counts))])
    return starts,state,run,blocks

def main(path,save):
    z=strings(path)
    ops=O|fresh('全')
    starts,state,run,blocks=again(z,ops)
    check('gate16_blocks','组号 成员 例一所取',[[k,chars(b),chars(b&starts[0])]for k,b in sorted(blocks.items())],save)
    print('examples',len(starts))
    check('gate16_proof','例号 最少 新取 撤去 逐轮',run,save)
    print('minimum',len(starts[0]),Counter(t[0]for t in state.values()),flush=True)
    ok=closed_inputs(z,ops,index(z))
    base={b for b in baseline()if all(not ok(c,b)for c in b)}|{frozenset('𘓦𘓧')}
    d,p,_=dating(z,ops,phases(),base=base)
    assert len(d)==len(p)
    print('dated',len(d))
    check('gate16_dated','组号 阶段 指定字 组员 所取',[[i,j,y,chars(g),chars(g&d)]for i,(g,j,y)in enumerate(p,1)],save)
    rows,got=schedule(z,ops,d,phases())
    assert all(got[y]<got[x]for x,y in E)
    check('gate16_order','字 首见 生成阶段 阶段内轮次 供字 切位 取法',rows,save)
    b,holes=masks(z,ops,set.union(*starts),sorted({p for p,y in J}),True)
    assert b==U
    pairs=bracket(z,ops,starts,'all',save,'gate16')
    _,actual=masks(z,ops,starts[0],sorted(holes),True)
    dual=[]
    for p,y in sorted(J):
        single=chars(x for x in p if (x,y) in pairs)
        if not y in holes[p]:assert y not in actual[p]
        dual.append([p,y,int(y in holes[p]),int(y in actual[p]),single,
                     '单禁已失'if single else '合禁始失'if y in holes[p]else '例一可免'])
    print(Counter(v[-1] for v in dual))
    check('gate16_joint','所禁 目标 并集仍失 例一仍失 单禁即失 复核',dual,save)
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
    check('gate16','字 构件序 最少解 无式 例一起字 须经数 须经字 牵连数 牵连字 近前 近后 见组 待考 无式起步 必给起步 例一轮次 今有牵连无式 原69',data,save)
    out=[]
    for x,y in sorted(P|pairs):
        a,b=G[x]['见组'],G[y]['见组']
        cmp='缺'if not a or not b else '同'if a==b else '顺'if '瓜碑牌珠'.index(a)<'瓜碑牌珠'.index(b)else '逆'
        out.append([x,y,int((x,y)in P),int((x,y)in pairs),int((x,y)in near),a,b,cmp])
    print(Counter(v[-1]for v in out if v[3]))
    check('gate16_pairs','甲 乙 十四订 十五订 去传递 甲见 乙见 先见',out,save)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    a=ap.parse_args()
    main(a.inputs,a.write)
