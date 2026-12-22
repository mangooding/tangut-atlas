"""Further lexical checks, including the two renderings of 'woollen thread'."""
import argparse
from seventh import check
from revisit import inputs
from pathlib import Path
from extend import read
from collections import defaultdict,Counter

def main(base,save):
    Z,R,L,words,E=inputs(base)
    U=set(Z)
    left={r['字']for r in read('ninth_gaps')}
    C={r['字']:r['原对']for r in read('control')}
    by=defaultdict(list)
    cn=defaultdict(list)
    for i,t in enumerate(words,1):
     w=t['word'];s=t['explanationCN']
     if len(w)==2 and len(s)==2 and set(w)<=U and w[0]!=w[1]:
        by[w[0]].append((i,w[1],s))
        cn[s].append((i,w))
    tail=defaultdict(set)
    for v,ss in by.items():
     for j,y,t in ss:
        tail[t[1]].add((j,y,t))
    def audit(T):
     for a,h in by.items():
        for i,x,s in h:
            if x not in T:continue
            for j,y,v in h:
                if y==x:continue
                for k,u,t in sorted(tail[v[1]]):
                    if v==t or len({u,y,x,a})!=4 or t[0]==v[0]:continue
                    for p in range(1,len(Z[x])):
                        if Z[x][:p]in Z[u] and Z[x][p:]in Z[y]:
                            yield x,u+y,i,j,k,s,v,t
    def link(T):
     for s,ts in cn.items():
        for i,w in ts:
            for j,v in ts:
                if j<=i or not (set(w+v)&T) or len(set(w+v))!=4:continue
                if all(set(Z[x])&set(Z[y])for x,y in zip(w,v)):yield s,w,v,i,j
    mates=defaultdict(dict)
    for i,t in enumerate(words,1):
     w=t['word']
     if len(w)==2 and len(set(w))==2 and set(w)<=U:
        for x,y in [w,w[::-1]]:mates[x][y]=i
    from revisit import STOP2
    defn=defaultdict(dict)
    for t in E.values():
     w=t['text']
     if '文海'in t['work'] and len(w)>2 and w[1]=='𗫂' and w[0] in U:
        for y in (set(w[2:])&U)-set(STOP2)-{w[0]}:defn[w[0]][y]=t['location']
    def trail(group):
     for x in sorted(group):
        for y in sorted(set(mates[x])&set(defn[x])):
            for b in sorted(set(defn[y])-{x}):
                for c in sorted((set(defn[b])&set(mates[b]))-{x,y}):
                    for u,v in [(y,c),(c,y)]:
                        for j in range(1,len(Z[x])):
                            if Z[x][:j]in Z[u] and Z[x][j:]in Z[v]:
                                yield x,u+v,j,y,b,c,mates[x][y],defn[x][y],defn[y][b],mates[b][c],defn[b][c]

    res=[]
    for label,T in [('余组',left),('原对',set(C))]:
        for x,uv,i,j,k,*_ in sorted(audit(T)):
            res.append((label,x,uv,i,j,k,C.get(x,''),int(C.get(x)==uv)))
    check('follow10_bucket','组 字 供字 本词 同前字词 同译末词 原对 同序复得',res,save)
    both=[]
    for text,w,v,i,j in link(left):
        P,Q=[''.join(sorted(set(Z[x])&set(Z[y]))) for x,y in zip(w,v)]
        both.append((i,j,w,v,text,P,Q))
    check('follow10_gloss','词甲 词乙 甲 乙 同译 共前 共后',both,save)
    import itertools
    same=[]
    for k,ts in cn.items():
        for (i,w),(j,v) in itertools.combinations(ts,2):
            if len(set(w+v))!=4:continue
            common=set.intersection(*(set(Z[x])for x in w+v))
            if not common:continue
            att=[defn[x].get(y,'') for x,y in (w,w[::-1],v,v[::-1])]
            same.append([i,j,w,v,''.join(sorted(common)),*att,int(all(att)),int(not k.endswith('名'))])
    assert len(same)==853 and [t[:2] for t in same if t[-2]]==[[17465,17466]]
    check('follow10_mutual','词甲 词乙 甲 乙 四字共件 甲正 甲倒 乙正 乙倒 四向俱见 译尾非名',same,save)
    print('非名',sum(t[-1] for t in same))
    chain=list(trail(U))
    check('follow10_chain','字 供字 切口 同词字 转查字 末字 词甲 释甲 释乙 词乙 释丙 组 原对',
          [(*t,'余组' if t[0]in left else '原对' if t[0]in C else '其余',C.get(t[0],'')) for t in chain],save)
    assert [(t[1],t[2]) for t in res if t[0]=='余组']==[('𘛆','𘛉𗛅')]
    assert [(t[0],t[1]) for t in chain if t[0]in left]==[('𘜦','𗇜𗶹')]
    assert [(i,j)for i,j,w,v,s,p,q in both if s[-1]!='名']==[(299,12167),(17465,17466)]
    assert any('68B22a' in t['location'] and '𗶟𘒂' in t['text'] for t in E.values())
    assert R['𗅍'][0][27:29]==['𘁰','𘛆']
    cases=[
       ('𘛆','木桶与汤桶','𘛉𗛅','取𘛉首件𘩡与𗛅中件𘠒。',
        '《掌中珠》27.3.5与词5157记𗝠𘛆木檻。木桶词5122与本词同首，汤桶词3903又同译桶。刻①42B52a用器释𘛉。刻①68B22a所标汉音𗶟𘒂与左注同。',
        '所据汉译有木檻与木匣之别。两桶共义，上下文未说匣取件于桶。𗅍的切下实用𘛆，未用其形。','宽取'),
       ('𘜦','由急速查速往','𗇜𗶹','取𗇜末件𘪘与𗶹末件𘥦。',
        '词17465急速两字与刻①92A62b、93A61a互释相应。后条又说速往，实用𗶷。转查刻①36B13a以𗶹释𗶷，两字连用见词10271。',
        '须沿往字再转一层。𘪘还见于缓慢，𘥦见于五十一字。九十条中同法未复得原对。','宽取')]
    check('follow10_cases','字 途径 供字 取法 依据 限制 级别',cases,save)
    print(sum(map(len,by.values())),len(res),len(both),len(chain),sum(t[-1] for t in res))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    args=p.parse_args()
    main(args.inputs,args.write)
