"""All pairs confined to the same initial component, including 悟 and 幸.
Condition on two vs three components; enumerate all pairings of readable controls.
"""
from pathlib import Path
from itertools import permutations
from collections import Counter
import argparse
from extend import split
from return14 import U,check,read,chars,index,X,Y
from revisit import inputs
from contrary12 import sources

def audit(path,save):
    z,r,l,word,examples=inputs(path)
    audio,_=sources(path)
    ix=index(z)
    rows=[]
    pairs=[]
    for comp in sorted({s[0]for s in z.values()}):
        if len(ix[comp])!=2:continue
        x,y=sorted(ix[comp],key=lambda x:(len(z[x]),x))
        a,b=z[x],z[y]
        if not(a.startswith(comp) and b.startswith(comp) and len(a)>1):continue
        u,v=l.get(x,''),l.get(y,'')
        pa,pb=split(u),split(v)
        ready=bool(pa[1]and pb[1])
        shape=(len(a),len(b))==(2,3)
        if ready and shape:pairs.append((x,y))
        rows.append([comp,x,y,a,b,u,v,int(shape),int(ready),*[int(k)if ready else '' for k in
                    (pa[0]==pb[0],pa[1]==pb[1],u==v)],int(a in b),int(a.endswith('𘢌'))])
    assert ix['𘧛']=={X,Y}and len(pairs)==9
    check('twins14','共件 甲 乙 甲形 乙形 甲李 乙李 二三 对读 同声 同余含调 同音 整含 甲末同悟',rows,save)
    stats=[]
    for k,items in [('全',rows),('二三',[t for t in rows if t[7]]),('二三不含',[t for t in rows if t[7] and not t[12]]),
                    ('二三末件同悟',[t for t in rows if t[7] and t[13]])]:
        good=[t for t in items if t[8]]
        stats.append([k,len(items),len(good),*[sum(t[i] for t in good) for i in [9,10,11]]])
    check('twins14_count','条件 总对 可比 同声 同余含调 同音',stats,save)
    print(stats,[(t[1]+t[2],t[5],t[6],t[12:])for t in rows if t[7]])
    # Permute right-hand identities, retaining duplicate readings.
    keys=[lambda s:split(s)[0],lambda s:split(s)[1],lambda s:s]
    hist=[]
    for lab,key in zip(['声','余含调','全音'],keys):
        a=tuple(key(l[x])for x,y in pairs)
        b=tuple(key(l[y])for x,y in pairs)
        score=lambda bb:sum(x==y for x,y in zip(a,bb))
        obs=score(b)
        freq=Counter(score(v)for v in permutations(b))
        print(lab,obs,freq)
        hist.extend([lab,obs,i,freq[i],sum(n for j,n in freq.items()if j>=obs),sum(freq.values())]for i in range(10))
    check('twins14_shuffle','检验 实配 同数 排列数 至少实配 合计',hist,save)
    roster=[]
    for x in '𘓦𘓧𗼕𘅎𘅝𗞠𗺁':
        a=[p[27]+p[28]for p in r[x]if p[27] in U and p[28] in U]
        roster.append([x,z[x],*[f if '?' not in f else '' for f in audio[x]],' '.join(a),
                        ' '.join(str(i)for i,t in enumerate(word,1)if x in t['word'])])
    assert not any(roster[1][2:])
    check('twins14_sound','字 构件序 李 龚 三宅 克 切字 词号',roster,save)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    audit(a.inputs,a.write)
