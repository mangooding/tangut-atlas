"""Ninth pass. Rebuild the public ledger and recompute order with explicit alternatives."""
import argparse
from collections import defaultdict, Counter
from itertools import combinations, product
from functools import lru_cache
from lineage import SUB, HEAD, VALID, read, check

BEFORE={r['字']:r for r in read('eighth') if not r['途径']}
AB={x for x,r in BEFORE.items() if int(r['全表形式'])}
CD=BEFORE.keys()-AB
LOCK={(r['字'],r['后字'])for r in read('order_required')if r['恒先条件数']=='8'}
TABS=['motives_cases','redivide_cases','minor9_cases','indica_cases']
WEAK=set('𗅪𗓠𘙵𗇽𘈹𗆙𘞎𗉦𗰲𘎅𘙼𘑤𗃖𘟜𗏃𗠾𗢥𘍙𗃺')
def counts(xs):
    return [len(xs),sum(BEFORE[x]['分组']!='余'for x in xs),sum(BEFORE[x]['分组']=='少'for x in xs)]


def assemble(save):
    assert counts(BEFORE)==[171,62,22] and counts(AB)==[122,42,13] and counts(CD)==[49,20,9]
    form={r['字']:r for r in read('motives_audit')}
    strokes={r['字']:r for r in read('redivide_scan')}
    small={r['字']:r for r in read('minor9_notes')}
    assert form.keys()==AB and strokes.keys()==CD and len(small)==22
    ans={}
    for tab in TABS:
        for r in read(tab):
            x,m,a,b,h,t,w,l=[r[k]for k in HEAD.split()]
            assert x not in ans and h+t==BEFORE[x]['构件序'] and l and w
            assert len({x,a,b})==3 and {a,b}<=VALID
            if tab=='redivide_cases':
                assert x in CD and r['前段码']+r['后段码']==strokes[x]['笔码']
            ans[x]=[m,a+b,w,l,tab]
    for r in read('indica_three'):
        x=r['字']
        assert x in CD and x not in ans and len(set(x+r['供字']))==4 and r['构件序']==BEFORE[x]['构件序']
        ans[x]=[r['途径'],r['供字'],r['依据'],r['限制'],'indica_three']
    rows=[]
    for x,r in sorted(BEFORE.items()):
        why=small.get(x,{}).get('考按','') or form.get(x,{}).get('另考','') or r['局部旁证']
        if x in form:
            s=form[x]
            assert s['全表形式']==r['全表形式']
            audit='原切合形'+s['原次反切可合']+'，同位同译'+s['任一侧同位同译']+'，两源同伴'+s['两供字同伴']+'，同伴入释'+s['同伴又见本释']
        else:
            s=strokes[x]
            audit='四码起任取'+s['四码起任意拼法']+'，词例切音原码'+s['四码起词例切音原码']+'，差一码'+s['词例切音差一码']
        label='待取证' if x not in ans else '宽取' if x in WEAK else '留取'
        rows.append([x,r['分组'],'连续可合' if x in AB else '连续不合',r['构件序'],r['四栏'],r['掌中珠位'],
                     r['全表形式'],label,*ans.get(x,['']*5),audit,why])
    check('ninth','字 分组 原类 构件序 四栏 掌中珠位 全表形式 复算组 途径 供字 依据 限制 据表 逐字复核 另考',rows,save)
    for name,sub in [('连续可合',AB),('连续不合',CD),('合计',BEFORE.keys())]:
        print(name,'留',counts(sub&ans.keys()-WEAK),'宽',counts(sub&ans.keys()&WEAK),
              '有案',counts(sub&ans.keys()),'待证',counts(sub-ans.keys()))
    return {x:(r[1],r[-1])for x,r in ans.items()}


@lru_cache(None)
def parts(tab):
    tabrows={}
    for r in read(tab):
        cols='来源甲 来源乙 取甲 取乙' if tab=='proposals' else '前字 后字 前段 后段'
        a,b,h,t=[r[k]for k in cols.split()]
        tabrows[r['字'],a+b]=[h,t]
    return tabrows


def past():
    old=defaultdict(list)
    for r in read('order_full'):
        for s in r['据表'].split():
            src,tab=s.split('@')
            old[r['字']].append((src,tab))
    assert len(old)==238 and len(LOCK)==13
    return old


def bypass(old,save):
    # Propagate a donated substring along one more edge, only when it lies wholly
    # in one of the two recorded contributions. No search for merely similar graphs.
    extra=defaultdict(set)
    audit=[]
    for x,y in sorted(LOCK):
        # The new 𗁄/𗂾 case takes the full head before allography,
        # so test that pair separately below.
        direct=False
        for pair,tab in old[y]:
            if x not in pair:
                continue
            direct=True
            d=pair.index(x)
            seg=parts(tab)[y,pair][d]
            for parents,src in old[x]:
                bits=parts(src)[x,parents]
                assert seg in ''.join(bits) or (x,y)==('𗑼','𘑎')
                out=[u for u,h in zip(parents,bits) if seg in h and u not in (y,pair[1-d])]
                for u in out:
                    extra[y].add((pair.replace(x,u),'skip'))
                audit.append([x,y,seg,pair,parents,*bits,''.join(out),'可直取' if out else
                              '供字即后字' if any(seg in a for a in bits) else '跨界'])
        if not direct:
            audit.append([x,y,'','','','','','','间接'])
    for parents,src in old['𗁄']:
        bits=parts(src)['𗁄',parents]
        assert ''.join(bits)=='𘠁𘦧' and all(bits)
        audit.append(['𗁄','𗂾','𘠁𘦧','𗁄𘊍',parents,*bits,'','整字换笔前跨界'])
    print('propagated',sorted(extra),len(audit),sum(map(len,extra.values())))
    check('ninth_bypass','字 后字 所取 后字两源 前字两源 初段 次段 可替者 原因',audit,save)
    return extra


def paths(old,fresh,extra,mask):
    p=defaultdict(list)
    for x,g in old.items():
        for s,tab in g:
            if tab=='lineage_routes' and not mask&({'𘟟':2,'𘍄':4}.get(x,1)):
                continue
            p[x].append((s,tab))
    for x,r in fresh.items():
        if x not in WEAK or mask&8:
            p[x].append(r)
    if mask&16:
        for x,alts in extra.items():
            p[x].extend(sorted(alts))
    return dict(p)


def expand(p,unknown):
    # Visible nonparticipants count as supplied. Simultaneous rounds.
    left=set(unknown)
    order={}
    k=0
    while left:
        k+=1
        now={x for x in p.keys()&left if any(not left.intersection(s) for s,_ in p[x])}
        if not now:
            break
        left-=now
        order.update(dict.fromkeys(now,k))
    return order


def seeds(p,blocked):
    # Each pair of mutual mandatory donors needs a seed of its own when disjoint.
    if not blocked:
        return ['']
    must={x:set.intersection(*(set(u)for u,_ in p[x]))&blocked for x in blocked}
    pairs=sorted((x,y)for x in must for y in must[x] if x<y and x in must[y])
    local={x:p[x]for x in blocked}
    def works(s):
        return len(expand(local,blocked-set(s)))+len(s)==len(blocked)
    if len(set().union(*pairs))==2*len(pairs):
        ok=sorted(''.join(sorted(s)) for s in product(*pairs) if works(s))
        if ok:
            return ok
    for size in range(1,len(blocked)+1):
        ok=[''.join(s)for s in combinations(sorted(blocked),size) if works(s)]
        if ok:
            return ok
    raise ValueError('no valid schedule')


def test(p,keys):
    # Bit i gives reachability when suppressing i, including i as a possible seed.
    # All counterfactuals run together. The least fixed point handles cycles.
    bit={x:1<<i for i,x in enumerate(sorted(p))}
    full=(1<<len(bit))-1
    rows=[(x,full^bit[x],[''.join(y for y in s if y in bit) for s,_ in p[x]]) for x in p]
    freq=Counter()
    for seed in keys:
        a={x:(full^bit[x] if x in seed else 0)for x in bit}
        changed=True
        while changed:
            changed=False
            for x,cap,alts in rows:
                old=a[x]
                if old==cap: continue
                for t in alts:
                    b=cap
                    for y in t:
                        b &= a[y]
                    a[x] |= b
                changed |= old!=a[x]
        for y,cap,_ in rows:
            if a[y]!=cap:
                lost=a[y]^cap
                for x,k in bit.items():
                    if lost&k:
                        freq[x,y]+=1
    return freq

def layers(lv):
    assert max(lv.values())<=5
    return [sum(r==j for r in lv.values())for j in range(1,6)]


def analyze(p):
    lv=expand(p,SUB)
    cond=expand(p,p)
    blocked=p.keys()-cond.keys()
    keys=seeds(p,blocked)
    freq=test(p,keys)
    return lv,cond,blocked,keys,freq


def audit(fresh,save):
    old=past()
    ref=analyze(old)
    assert [len(ref[0]),len(ref[1]),len(ref[3])]==[226,231,8]
    assert ref[4]==Counter({(r['字'],r['后字']):int(r['先于后字的必需次数'])for r in read('order_required')})
    extra=bypass(old,save)
    modes=[]
    start=[]
    data={}
    allpairs=set()
    for mask in range(32):
        p=paths(old,fresh,extra,mask)
        lv,cond,blocked,keys,freq=analyze(p)
        stable={e for e,v in freq.items()if v==len(keys)}
        assert not stable&{(y,x)for x,y in stable}
        allpairs.update(freq)
        data[mask]=(stable,keys,freq)
        modes.append([mask,*[(mask>>j)&1 for j in range(5)],len(p),len(lv),*layers(lv),len(cond),
                      len(keys[0]),len(keys),len(stable),len(stable&LOCK),''.join(sorted(blocked))])
        if mask in {0,7,8,15,16,23,24,31}:print(modes[-1])
        for seed in keys:
            sub=expand(p,p.keys()-set(seed))
            assert len(sub)+len(seed)==len(p)
            start.append([mask,seed,*layers(sub)])
        if mask==15:
            verify(p,keys,freq)
            full=[]
            for x in sorted(SUB):
                def entry(q):
                    return q.get(x,'受阻' if x in p else '未拟')
                prev=''.join(sorted(a for a,b in stable if b==x))
                post=''.join(sorted(b for a,b in stable if a==x))
                full.append([x,'新' if x in fresh else '旧' if x in old else '未拟',entry(lv),entry(cond),
                             prev,post,' '.join(a+'@'+b for a,b in p.get(x,()))])
            print('fresh layer counts',Counter(lv.get(x) for x in fresh),'fresh blocked',sorted(fresh.keys()-lv.keys()))
            check('ninth_order','字 来源 组外起步 再给未拟 必须在先者 必须在后者 据表',full,save)
    check('ninth_modes','编号 共尾 刀条 同音 宽取 直取 有案 组外可排 层一 层二 层三 层四 层五 再给未拟 起点下限 最小组合 恒先 旧十三仍恒先 受阻字',modes,save)
    check('ninth_keys','编号 先给字 层一 层二 层三 层四 层五',start,save)
    rows=[]
    for x,y in sorted(allpairs|LOCK):
        flags=''.join(str(int((x,y)in data[j][0]))for j in range(32))
        sf=[sum(data[j][2][x,y]for j in range(k,k+8)) for k in range(0,32,8)]
        rows.append([x,y,int((x,y)in LOCK),flags.count('1'),flags,*sf])
    check('ninth_required','字 后字 旧十三 恒先条件数 按编号恒先次数编码 留取累计 宽取累计 留取直取累计 宽取直取累计',rows,save)
    print('key totals',[sum(len(data[j][1])for j in range(k,k+8))for k in range(0,32,8)])
    five=set.intersection(*(data[k][0] for k in range(32))) & LOCK
    assert len(five)==5 and len(start)==3456
    assert {tuple([r['字'],r['后字']])for r in read('indica_compete')}==five|{('𗁄','𗂾')}
    assert counts(BEFORE.keys()-fresh.keys())==[137,52,19]
    print('intersection',[(i,sorted(set.intersection(*(data[k][0]for k in range(i,i+8)))))for i in (0,8,16,24)])


def verify(p,keys,freq):
    # Independent check of fixed point by literally removing a node.
    got=Counter()
    for seed in keys:
        for x in sorted(p.keys()&set(''.join(s for alts in p.values()for s,_ in alts))):
            left=p.keys()-set(seed)|{x}
            lost=left-expand({y:v for y,v in p.items() if y!=x},left).keys()-{x}
            got.update((x,y)for y in lost)
    assert got==freq


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write',action='store_true')
    args=cli.parse_args()
    if not __debug__:
        cli.error('Keep assertions enabled.')
    audit(assemble(args.write),args.write)
