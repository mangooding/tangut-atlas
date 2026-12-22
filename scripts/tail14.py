"""Withhold the proposed reading and the proposed derivation of 幸 separately."""
from return14 import U,C,X,Y,O,chars,check,read,play
from fourteenth import fresh
from revisit import inputs
from extend import split
from pathlib import Path
import argparse

def run(folder,save):
    z,r,l,_,_=inputs(folder)
    a,b=split(l[X])
    data=[]
    stats=[]
    assert not l.get(Y)
    for p in ('𘫿','𘤻'):
        pool={x for x in U-{Y} if z[x].endswith(p)}
        assert not any('𘢔'+p in z[x] for x in U-{Y})
        sounds=set()
        for x in sorted(pool):
            u=l.get(x,'')
            onset,tail=split(u)
            if tail:sounds.add(tail)
            fq=' '.join(sorted({v[27]+v[28]for v in r[x] if v[27]in U and v[28]in U}))
            data.append([x,p,z[x],u,fq,onset,tail,*([int(onset==a),int(tail==b),int(l[X]==u)] if tail else ['','',''])])
        rows=[v for v in data if v[1]==p]
        stats.append([p,len(rows),sum(bool(t[6])for t in rows),len(sounds),
                      *[chars(t[0]for t in rows if t[j])for j in (7,8,9)]])
    assert not ({v[2][:-1]for v in data if v[1]=='𘫿'} & {v[2][:-1]for v in data if v[1]=='𘤻'})
    check('tail14','字 末件 构件序 李音 反切 声 余含调 同悟声 同悟余含调 同悟音',data,save)
    check('tail14_count','末件 除幸外 李可比 余含调种数 同悟声 同悟余含调 同悟音',stats,save)
    print(stats)
    seed={v['字']for v in read('gate14') if v['例一起字']}
    w=seed-set('𘁩𗨅')|set('𗴅𗝲')
    parts={v['字']:v['最短另给'] for v in read('return14')if v['最短另给']}
    assert parts[Y]=='𘧛' and Y in w and X not in w
    allops=O|fresh('全')
    rows=[]
    for tag,ops in [('全',allops),('撤幸',{x:p for x,p in allops.items()if x!=Y})]:
        for name,p in [('旧段',C),('新段',parts),('留幸',{x:q for x,q in parts.items()if x!=Y})]:
            given=w-p.keys()
            d=play(z,ops,given,p)
            rows.append([tag,name,len(given),len(p),len(d),chars(U-d.keys()),*[d.get(x,[''])[0]for x in (X,Y)]])
    check('tail14_withhold','取法 预给 整字 片段 总得 缺字 悟轮 幸轮',rows,save)
    print([(v[:5],v[-2:])for v in rows])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
