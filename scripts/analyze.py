"""独立复核论文主要结果。仅依赖 Python 3.10+ 标准库与 data/ 目录，不联网。"""
from pathlib import Path
from collections import Counter, defaultdict
from math import comb, factorial
from fractions import Fraction
import csv, sys
if hasattr(sys.stdout,'reconfigure'):
    sys.stdout.reconfigure(encoding='utf8')

DIR=Path(__file__).resolve().parents[1]/'data'
def read(name):
    with (DIR/(name+'.tsv')).open('r',encoding='utf8') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def atlas():
    inv=read('inventory')
    a=read('addition')
    cross=read('substitution')
    S={r['字'] for r in inv if r['状态']=='纳入'}
    assert len(inv)==len({r['码位']for r in inv})==6177 and len(S)==5989
    assert Counter(r['中文']for r in inv)=={'合编有中文':6086,'明标无释':44,'中文空栏':15,'未收':32}
    assert sum(int(r['并列来源'])for r in inv)==140
    length={r['字']:int(r['件数']) for r in inv if r['字']in S}
    assert all(length[r['前项']]+1==length[r['后项']] for r in a)
    groups=[];wh=[]
    for i in (1,2,3):
        e=[r for r in a if int(r['首次规则'])<=i]
        assert len(e)==len({(r['前项'],r['后项'])for r in e})
        ends={r['后项']for r in e}
        beginnings={r['前项']for r in e}
        hits=Counter(r['前项'] for r in e if r['同组']=='1')
        whits=Counter(r['前项'] for r in e if r['同组']==r['共反切']=='1')
        groups.append({x for x,n in hits.items()if n>=2 and x not in ends})
        wh.append({x for x,n in whits.items()if n>=2 and x not in ends})
        record=(len(e),len(ends|beginnings),sum(int(r['两端可比'])for r in e),sum(hits.values()),len(groups[-1]),len(wh[-1]))
        print('增件',i,'关系 覆盖 可比 同组 起点 兼共切',*record)
        assert record==[(1377,1799,912,169,13,6),(2275,2714,1424,251,25,11),(2327,2774,1457,261,27,12)][i-1]
    assert (len(set.intersection(*groups)),set.intersection(*wh))==(11,set('𗃎𗚐𘉟𘔥𘛣'))
    print('兼共切的三法交集',''.join(sorted(set.intersection(*wh))))
    alone=S-ends-beginnings-{x for row in cross for x in row.values()}
    tracks=[{r['字']for r in inv if r[k] not in ('','-1')}for k in ('孤字批','复核733','复核510')]
    assert len(cross)==694 and len(alone)==2581 and alone==tracks[0]
    assert len(read('near'))==1201 and len(tracks[1])==733 and len(tracks[2])==510
    assert tracks[1]=={r['字']for r in inv if r['孤字批']=='4'}
    assert tracks[2]=={r['字']for r in inv if r['复核733']=='5'}
    assert {r['字']for r in read('review')}=={r['字']for r in inv if r['复核510']=='6'}
    print('复核各批',*(dict(sorted(Counter(r[k] for r in inv if r['字']in track).items()))for k,track in zip(('孤字批','复核733','复核510'),tracks)))

def fixed_pairs():
    """不同行不同列的 k 组命中格可以同时出现。精确计数仅作置换核验，无需抽样。"""
    h=read('heads');m=read('hits')
    assert len(h)==150 and len(m)==len({(r['字头'],r['释文所属'])for r in m})==33
    total=[1];exp=Fraction()
    for v in '①③':
        rows=defaultdict(list)
        keys={r['字']for r in h if r['卷']==v}
        n=len(keys)
        cols=sorted({r['释文所属']for r in m if r['卷']==v})
        right=0
        for r in m:
            if r['卷']==v:
                x,y=r['字头'],r['释文所属']
                assert x in keys and y in keys
                rows[x].append(1<<cols.index(y))
                right+=int(x==y)
        count=sum(map(len,rows.values()))
        exp+=Fraction(count,n)
        print('卷',v,'原配',right,'/',n,'错配',count-right,'/',n*(n-1))
        assert (right,n,count)==((17,124,29)if v=='①' else (4,26,4))
        # 先分出不共享任何行列的连通分量，逐个求车多项式，再相乘。
        rook=Counter({0:1})
        pending=list(rows.values())
        while pending:
            block=[pending.pop()]
            occupied=set(block[0])
            for row in block:
                for other in pending.copy():
                    if occupied.intersection(other):
                        occupied.update(other)
                        pending.remove(other)
                        block.append(other)
            dp=Counter({0:1})
            for row in block:
                new=dp.copy()
                for used,c in dp.items():
                    for bit in row:
                        if not bit&used:new[bit|used]+=c
                dp=new
            product=Counter()
            for mask,c in dp.items():
                for j,d in rook.items():product[j+mask.bit_count()]+=c*d
            rook=product
        dist=[sum((-1)**(k-j)*comb(k,j)*r*factorial(n-k) for k,r in rook.items() if k>=j)for j in range(max(rook)+1)]
        assert min(dist)>=0 and sum(dist)==factorial(n)
        both=[0]*(len(total)+len(dist)-1)
        for i,t in enumerate(total):
            for j,d in enumerate(dist):both[i+j]+=t*d
        total=both
    assert Fraction(sum(i*d for i,d in enumerate(total)),sum(total))==exp
    print('随机保留卷标，允许排回原位，期望',exp,'=',float(exp),'条件尾概率 %.5g'%(sum(total[21:])/sum(total)))

def controls():
    c=read('control');cuts=read('cuts')
    ref={r['字']:r['原对']for r in c}
    assert len(ref)==90 and not set(ref)&{r['字']for r in read('review')}
    avail=Counter((r['出现数'],r['形可合'])for r in c)
    print('来源可见数 × 字形可合',dict(sorted(avail.items())))
    assert [avail[str(i),j] for i in range(3) for j in '10']==[31,6,32,6,10,5]
    expect=[(21,34,15,10,5),(10,12,9,5,4),(8,8,4,1,3),(12,22,11,5,6),(4,4,2,0,2)]
    for i,restr in enumerate([(),('同段',),('相邻',),('子树',),('相邻','子树')]):
        trial=[];pred=defaultdict(set)
        for r in cuts:
            if not all(r[k]=='1' for k in restr):continue
            if r['样本']=='考察':trial.append(r['字'])
            else:pred[r['字']].add(r['来源甲']+r['来源乙'])
        good={x for x,p in pred.items() if ref[x] in p}
        result=len(set(trial)),len(trial),len(pred),len(good),len(pred)-len(good)
        print('限制',restr or '全条','考察字 分配 对照字 命中 仅别解',result)
        assert result==expect[i]
        if not i:
            unique={x for x,p in pred.items()if len(p)==1}
            assert len(unique)==9 and len(unique-good)==4
            assert {r['字']for r in c if r['出现数']=='2'and r['形可合']=='1'}==good
            visible={r['字'] for r in c if r['出现数']=='2'}
            assert (len(visible),len(pred),len(visible&set(pred)),len(good))==(15,15,12,10)
            assert (visible&set(pred))-good==set('𗾡𗕈')
            print('仅别解',''.join(sorted(set(pred)-good)))
        if i==4:assert set(trial)==set('𗅿𗹊𘆾𘞾')and set(pred)==set('𗾡𘀈')
    d=read('proposals')
    assert {(r['字'],r['来源甲'],r['来源乙'],r['取甲'],r['取乙'])for r in d if r['方法']=='释文取件'}=={(r['字'],r['来源甲'],r['来源乙'],r['取甲'],r['取乙'])for r in cuts if r['样本']=='考察'}
    pairs={(r['字'],r['来源甲'],r['来源乙'])for r in d}
    n=Counter(x for x,_,_ in pairs);k=Counter(r['字']for r in d)
    print('目标 / 来源对 / 分配',len(k),len(pairs),len(d))
    assert (len(k),len(pairs),len(d),sum(v==1 for v in n.values()),sum(v==1 for v in k.values()))==(24,36,37,18,17)
    assert n['𗲅']==1 and k['𗲅']==2 and k['𗹊']==8

def witnesses():
    rev=read('review');fan=read('fanqie')
    assert len(rev)==409 and len(fan)==348 and len({r['字']for r in fan})==228
    fit={r['字']for r in fan if r['可比']=='1'}
    heads={r['字']for r in read('heads')}
    assert sum(r['可比']=='1' for r in fan)==343 and len(fit)==225 and len(heads&fit)==148
    print('反切与释文兼有 / 仅反切 / 仅释文 / 两缺',len(fit&heads),len(fit-heads),len(heads-fit),409-len(fit|heads))
    w=read('witness');p=read('palm')
    assert (len(w),len(set(r['字']for r in w)),len(set(r['单元']for r in w)))==(854,276,769)
    assert sum(int(r['缺可靠释义'])for r in rev)==23
    assert sum(int(r['关联数'])>0 for r in rev)==58
    assert sum(int(r['贻安堂栏'])+int(r['俄藏排印栏'])>0 for r in rev)==23
    assert len(p)==844 and sum(bool(r['参考格'])for r in p)==706
    assert len(set(' '.join(r['栏标']for r in p).split()))==2914
    assert [sum(int(r[k])for r in p)for k in ['词栏有字','左栏有字','疑字数']]==[822,812,4]
    assert sum('俄'in [r[k]for k in ['右注','词','字','左注']]for r in p)==15
    print('各主类',dict(Counter(r['主类']for r in rev)))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('本脚本以 assert 验证结果，请关闭 -O。')
    atlas();witnesses();controls();fixed_pairs()
    print('核验通过')
