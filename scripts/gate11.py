"""Exact forbidden-donor pairs across minimum sets. Maximal starting union vs. actual witnesses."""
import argparse
from collections import Counter,defaultdict
from pathlib import Path
from loss11 import U,W,D,R,ALL,ANY,T,read,check,strings,segments,masks,chars
from minimum import lower,expand,positions

def rules():
    from eleventh import fresh
    return ALL|fresh('全')

def bounds(z,ops,write,prefix='gate11'):
    ix=defaultdict(set)
    parts={x:segments(s) for x,s in z.items()}
    for x,ss in parts.items():
        for s in ss:ix[s].add(x)
    new=R&ops.keys()
    starts=[w-D-new for w in W]
    blocks={}
    extra=[]
    prior={t['组号']:t for t in read('seed_blocks')if t['模式']=='E'}
    # The added proposal for 𘝤 invalidates EB132. EO004 & EO077
    # replace EB132 & EB302, keeping EB302 as a crossing constraint.
    exchange={'EO004','EO077'}
    for k,t in prior.items():
        if k=='EB132':
            assert set(t['成员'])==set('𘝤𘞚')
            assert any(set(pair).isdisjoint(t['成员'])for pair in ops['𘝤'])
            continue
        b=set(t['成员'])
        if b<=D|new:continue
        lower(b,z,ix,ops)
        if k in exchange or t['选择'] and k!='EB302':blocks[k]=b
        else:extra.append(b)
    assert sum(map(len,blocks.values()))==len(set.union(*blocks.values()))
    u,v=blocks['EO004'],blocks['EO077']
    crossing=set(prior['EB302']['成员'])
    assert u&crossing=={'𗒨'} and v&crossing=={'𘞛'}
    pairs=[x+y for x in sorted(u)for y in sorted(v) if crossing&set(x+y)]
    assert len(pairs)==21
    fixed=starts[0]-(u|v)
    extra_starts=[fixed|set(xy)for xy in pairs if fixed|set(xy)!=starts[0]]
    starts=starts[:1]+extra_starts+starts[1:]
    assert len(starts)==179
    state=positions(blocks,extra,starts)
    run=[]
    for i,w in enumerate(starts,1):
        assert len(w)==len(blocks) and all(len(w&b)==1 for b in blocks.values())
        counts,_=expand(w,z,parts,ops)
        assert sum(counts)+len(w)==len(U)
        run.append([i,len(w),chars(new),' '.join(map(str,counts))])
    check(prefix+'_proof','例号 最少 另删 逐轮',run,write)
    check(prefix+'_change','甲 乙 命中交组 例号 逐轮',[[x,y,chars(crossing&{x,y}),i+1,run[i][3]]for x,y in pairs for i in [starts.index(fixed|{x,y})]],write)
    print('new roots',chars(new),len(starts[0]),Counter(t[0]for t in state.values()),flush=True)
    return starts,state

def bracket(z,ops,starts,edition,save,prefix='gate11'):
    def lost(start,X):
        b,d=masks(z,ops,start,sorted(X))
        assert b==U
        return {(x,y) for x,ys in d.items()for y in ys}
    lowerbound=lost(set.union(*starts),U)
    census=[]
    upper=lost(starts[0],U)
    assert not lowerbound-upper
    first=upper.copy()
    ruled={}
    census.append([edition,1,len(lowerbound),len(upper),0,len(upper-lowerbound)])
    for i,w in enumerate(starts[1:],2):
        possible=upper-lowerbound
        if not possible:break
        # Only sources still lacking a counterexample need a further test.
        needed=lost(w,{x for x,y in possible})
        notneeded=possible-needed
        for k in notneeded:ruled[k]=i
        upper-=notneeded
        census.append([edition,i,len(lowerbound),len(upper),len(notneeded),len(upper-lowerbound)])
    print(edition,'sets checked',len(census),'bounds',len(lowerbound),len(first),len(upper),'focus',sum(y in T for x,y in lowerbound),flush=True)
    assert not upper-lowerbound,sorted(upper-lowerbound)[:10]
    rows=[[x,y,ruled.get((x,y),''),'所需' if (x,y)in lowerbound else '可免',T.get(y,{}).get('分组','')] for x,y in sorted(first)]
    check(prefix+'_'+edition,'禁字 所考字 首次可免例 判别 其中待考',rows,save)
    check(prefix+'_'+edition+'_steps','取案 例号 下限 上限 本例排除 余差',census,save)
    return lowerbound

def reduce_edges(pairs):
    out=defaultdict(set)
    for a,b in pairs:out[a].add(b)
    assert all(x not in out[x]for x in U)
    result=set()
    for x in sorted(U):
        through={v for y in out[x]for v in out[y]}
        assert through<=out[x]
        result.update((x,y)for y in out[x]-through)
    return result

def export(z,old,now,state,ops,save):
    one=reduce_edges(old)
    two=reduce_edges(now)
    init={x for x,t in state.items() if t[0]=='必给'}
    assert all(state[y][0]=='不用' for x,y in now)
    eras={r['字']:r['首见组']for r in read('early10')}
    rows=[]
    for x,y in sorted(old|now):
        a,b=eras[x],eras[y]
        comp='缺' if not a or not b else ('同组' if a==b else '禁字先见' if '瓜碑牌珠'.index(a)<'瓜碑牌珠'.index(b) else '所考字先见')
        rows.append([x,y,int((x,y)in old),int((x,y)in now),int((x,y)in one),int((x,y)in two),state[x][0],a,b,comp,T.get(y,{}).get("分组","")])
    check('gate11_pairs','禁字 所考字 九订 十订 旧邻接 新邻接 禁字身份 禁字见 所考字见 见用 待考',rows,save)
    print('edges',len(one),len(two),'added removed',len(now-old),len(old-now))
    print('attested',Counter(r[-2] for r in rows if r[3]),'earlier',[(r[0],r[1])for r in rows if r[3] and r[-2]=='禁字先见'][:10])
    data=[]
    src=defaultdict(set)
    dst=defaultdict(set)
    for x,y in now:
        src[y].add(x)
        dst[x].add(y)
    roots=R-ops.keys()
    for x in sorted(U):
        data.append([x,z[x],state[x][0],int(x in roots),state[x][3],len(src[x]),chars(src[x]),len(dst[x]),chars(dst[x]),
                     chars(y for y in src[x] if (y,x)in two),chars(y for y in dst[x] if (x,y)in two),eras[x],T.get(x,{}).get('分组','')])
    check('gate11','字 构件序 最少解 无式 例一起字 须经数 须经字 牵连数 牵连字 近前 近后 见组 待考',data,save)
    print('sources',len({x for x,y in now}),len({y for x,y in now}),len({x for x,y in now if x in roots}),sum(x in roots for x,y in now),len({y for x,y in now if x in roots}))
    print('focus',[(x,y)for x,y in sorted(now) if y in T])
    print('max chain',max(map(len,src.values())))

def main(path,which,save):
    z=strings(path)
    if which not in ('new','min'):
        old=bracket(z,ALL,[w-D for w in W],'old',save)
    else:
        old={(t['禁字'],t['所考字'])for t in read('gate11_old') if t['判别']=='所需'}
    if which=='old':return
    ops=rules()
    starts,state=bounds(z,ops,save)
    if which=='min':return
    now=bracket(z,ops,starts,'new',save)
    export(z,old,now,state,ops,save)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--which',choices=('old','new','both','min'),default='both')
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    a=ap.parse_args()
    main(a.inputs,a.which,a.write)
