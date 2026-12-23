"""Cross two definitions of 'starting graph' and test the insect series.
A trace that omits a whole graph is an explicit counterexample to priority
in that selection, not an alternative dating of the actual manuscript.
"""
from nucleus15 import U, read, check, chars, strings, phases, close, Path, argparse
from gate17 import O, fresh
from colophon14 import DATE
from hand17 import ode,scroll
from contrary12 import sources
from revisit import inputs

def run(folder,save):
    z,r,_,_,_=inputs(folder)
    snd,_=sources(folder)
    assert z==strings(folder)
    g={t['字']:t for t in read('gate17')}
    whole={t['字']for t in read('return17_seed')if not t['改给']}
    live={x for x,t in g.items()if t['今有牵连无式']=='1'}
    short={x for x in U if len(z[x])==1}
    assert len(whole)==len(live)==69 and len(whole&live)==14
    assert short<=whole and len(short&live)==8
    poem,tail=ode(folder)
    ms=''.join(scroll(folder))
    def at(x,s):return ' '.join(str(i)for i,y in enumerate(s,1)if x==y)
    def cut(x):return ' '.join(sorted({v[27]+v[28] for v in r[x] if v[27]in U and v[28]in U}))
    rows=[]
    for x in sorted(whole|live):
        rows.append([x,z[x],int(x in whole),int(x in live),int(x in short),g[x]['牵连数'],g[x]['见组'],at(x,poem),at(x,ms)])
    check('roots17','字 形 固定名单留整 无式有牵连 单件 牵连数 原先见 月诗格 百法格',rows,save)
    links=[]
    for t in read('role16_sound'):
        if not t['同切']:continue
        x,y=t['初形'],t['再见']
        assert z[x] in z[y]
        links.append([x,y,z[x],z[y],t['四栏'],t['同切'],int(y in g[x]['牵连字']),g[x]['见组'],g[y]['见组'],at(x,poem),at(y,poem),at(x,ms),at(y,ms)])
    check('roots17_sound','甲 乙 甲形 乙形 四栏 同切 依赖 甲见 乙见 甲诗 乙诗 甲卷 乙卷',links,save)
    m=phases()
    early=set.union(*m[:3])
    seal=set('𘀗𘑨𗤁𗤒')-early
    p=(set(poem+tail)&U)-early-seal
    c=set(DATE)-early-seal-p
    order=[*m[:3],seal,p,c,m[3]-seal-p-c,m[4]-seal-p-c]
    plan=next(t for t in read('date17')if t['取法']=='加月诗')
    assert list(map(len,order))==list(map(int,plan['组别含未见'].split()))
    W=set(plan['字表'])
    assert len(W)==670
    family={x for x in U if '𘨻'in z[x]}
    assert family==set(g['𘙬']['牵连字']+'𘙬')
    ops=O|fresh('全')
    evidence=[]
    for i in [2,5,8]:
        ban=set().union(*order[i:-1])
        known=close(z,ops,W,ban)
        assert set().union(*order[:i])-order[-1]<=known
        for omit in ['', '𘙬', '𗴮','𘙬𗴮']:
            made=close(z,ops,W,ban|set(omit))
            assert made<=known
            lost=known-made
            evidence.append([i,omit,len(known),len(made),chars(family&made),chars(family&lost),chars(lost-family),chars(lost&order[1])])
    check('roots17_ban','至组 另禁 原得 现得 族中所得 族中失 族外失 碑中失',evidence,save)
    assert '𘙬' in p and {'𗴮','𘙮'}<=order[1] and '𗍲' in order[-1]
    assert {'𗴮','𗍲'}<=W and '𘙮'not in W and z['𘙮']==z['𗴮'][1]+z['𗍲'][1]
    # No priority assumption among graphs present on the same inscription.
    # Exclude the target when checking reachability of both suppliers.
    pair='𘙮'
    before=close(z,ops,W,set().union(*order[2:-1])|{pair})
    assert '𗴮'in before
    matches=[x for x in sorted(order[1]-{pair}) if '𘤩'in z[x]]
    edges=[]
    for x in matches:
        assert '𘨻' in z['𗴮'] and z[pair]=='𘨻'+'𘤩'
        edges.append([pair,'𗴮',z['𗴮'],x,z[x],int(x in before)])
    assert len(edges)==6
    check('roots17_stele','目标 甲 甲形 乙 乙形 乙可先成',edges,save)
    seed={x for x in U if g[x]['例一起字']}
    assert len(seed)==632 and U-close(z,ops,seed,{'𘙬'})==family
    print('stele',chars(x for x in matches if x in before))
    group=[]
    for x in sorted(family):
        group.append([x,z[x],'/'.join(a if a and '?'not in a else '—' for a in snd[x]),cut(x),g[x]['近前'],g[x]['见组'],at(x,poem),int(x in W)])
    check('roots17_insect','字 形 四栏 文海切 近前 原先见 月诗格 加诗例给',group,save)
    print('origins',len(rows),len(links),sum(t[6]for t in links))
    print('ban',[(v[0],v[1],v[2]-v[3],v[-1])for v in evidence])
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--inputs',required=True,type=Path)
    a.add_argument('--write',action='store_true')
    if not __debug__:a.error('Assertions required')
    k=a.parse_args()
    run(k.inputs,k.write)
