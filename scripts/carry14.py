"""Recheck the partial replacements in v1.13 and compare their two proposed functions.
Word numbers from 1. No matches between nested full forms are counted.
"""
from return14 import U,C,G,O,X,Y,check,read,chars,play,index,close
from revisit import inputs
from contrary12 import sources
from fourteenth import fresh
from pathlib import Path
from collections import Counter
import argparse

def run(folder,save):
    z,r,_,words,_=inputs(folder)
    sounds,_=sources(folder)
    ix=index(z)
    current={v['字']:v for v in read('gate14')}
    seed={x for x in U if current[x]['例一起字']}
    adjusted=(seed-set('𘁩𗨅'))|set('𗴅𗝲')
    pieces={t['字']:t['最短另给']for t in read('return14')if t['最短另给']}
    ops=O|fresh('全')
    rows=[]
    for name,start in [('例一',seed),('换两处',adjusted)]:
        assert start>=C.keys()and close(z,ops,start,set())==U
        for part,m in [('原53',C),('返49',pieces)]:
            d=play(z,ops,start-m.keys(),m)
            rows.append([name,part,len(start)-len(m),len(m),len(d),chars(U-d.keys()),chars(C.keys()&d.keys())])
            if name=='换两处' and part=='返49':
                assert len(d)==len(U)
                check('carry14_order','字 轮次 供者 切位 身份 两段',[[x,*d[x]]for x in sorted(d,key=lambda x:(d[x][0],x))],save)
                print('steps',Counter(t[0] for t in d.values()),'X Y',d[X],d[Y])
    check('carry14','起法 方案 给整字 给片段 总得 缺字 其中原53已得',rows,save)
    def ready(x):
        return len(sounds.get(x,()))==4 and all(q and '?'not in q for q in sounds[x])
    def fq(x):
        return {v[27]+v[28]for v in r[x]if v[27]in U and v[28]in U}
    trials=[]
    out=[]
    for x,p in sorted(C.items()):
        peers={y for y in ix[p]-{x} if z[y]not in z[x]and z[x]not in z[y]}
        match=set()
        both=set()
        alone=set()
        examples=[]
        partner={}
        for i,w in enumerate(words,1):
            t=w['word']
            if len(t)==2 and x in t:partner.setdefault(t[1]if t[0]==x else t[0],[]).append(i)
        for y in sorted(peers):
            can=ready(x)and ready(y)
            same=can and sounds[x]==sounds[y]
            fan=' '.join(sorted(fq(x)&fq(y)))
            share=chars(set(z[x])&set(z[y])-set(p))
            if same:
                match.add(y)
                if fan:both.add(y)
                if not share:alone.add(y)
            ids=partner.get(y,[])
            examples.extend(ids)
            trials.append([x,y,p,int(can),int(same) if can else '',fan,share,' '.join(map(str,ids))])
        out.append([x,p,z[x],G[x]['见组'],current[x]['最少解'],current[x]['牵连数'],len(peers),int(ready(x)),chars(match),chars(both),chars(alone),
                    ' '.join(map(str,sorted(examples))),pieces.get(x,'')])
    check('carry14_roles','字 旧段 字形 见组 今地位 今牵连 参字数 四栏全 四栏同 其中同切 其中只共本段 同词号 回造段',out,save)
    check('carry14_test','字 对读 共段 四栏可比 四栏同 同切字 另共件 词号',trials,save)
    print('roles',[(i,chars(t[0]for t in out if t[i]))for i in [8,9,10,11]])
    print('pairs',len(trials),sum(t[3]for t in trials),sum(t[4]==1 for t in trials),sum(t[7]for t in out))
    print('early',[(v[0],v[1],v[8],v[9])for v in out if v[8]])
    # When only the first common piece is available the other one is
    # unique. If only that unique piece is given all peers remain blocked.
    residual=[]
    for x in sorted(C.keys()-pieces.keys()):
        shared=C[x]
        singleton=z[x].replace(shared,'')
        assert len(shared)==len(singleton)==1 and ix[singleton]=={x}
        assert ix[shared]-{x}==set(G[x]['牵连字'])
        residual.append([x,shared,singleton,chars(ix[shared]-{x}),chars(y for y in ix[shared]-{x}if ready(x)and sounds[x]==sounds[y])])
    check('carry14_four','字 共件 独件 余字 四栏同',residual,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
