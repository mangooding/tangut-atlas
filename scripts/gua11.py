"""Compare the two readings of the Guazhou office name, without emending the fragments."""
from pathlib import Path
import argparse
from collections import Counter,defaultdict
from itertools import combinations
from functools import lru_cache
from loss11 import chars,read,check,G1,G2,segments,reach,R,ALL,D,CORE,T,U
from gate11 import rules
from few import variants
from revisit import inputs
TRIO='𗦳𗩖𗧼'
FAMILY=TRIO+'𘁜'
CHANGE=G1.replace('𗧼','𗦳')
LABELS=('瓜','碑','牌','珠')
def run(path,save):
    z,r,l,words,e=inputs(path)
    variants_db,_=variants(path/'few11var.html',z)
    raw={t['字']:t for t in read('early10')}
    gates={t['字']:t for t in read('gate11')}
    required={x for x in U if gates[x]['最少解']=='必给'}
    indiv={x for x in U if gates[x]['无式']=='1'}
    assert len(indiv)==339 and len(required)==376
    parts={x:segments(s)for x,s in z.items()}
    ops=rules()
    index=defaultdict(set)
    sound=defaultdict(set)
    for x in U:
        for n in range(2,len(z[x])+1):
            index[z[x][:n]].add(x)
        for a in r[x]:
            if a[27] in U and a[28] in U:sound[a[27]+a[28]].add(x)
    assert index['𘢌𘡅']==set(TRIO) and sound['𗱽𘆶']==set(FAMILY)
    headers=[]
    for x in FAMILY:
        t=next(a for a in r[x]if a[27]+a[28]=='𗱽𘆶')
        hits=[(v['work']+'·'+v['location'],v['text'].count('𘒏'+x+'𗅂'))for v in e.values()if '𘒏'+x+'𗅂' in v['text']]
        headers.append([x,z[x],' '.join(sorted(variants_db[x]-{z[x]})),t[12],t[16],t[21],t[27]+t[28],l[x],
                        sum(n for k,n in hits),' '.join(k+'×'+str(n) for k,n in hits),
                        ' '.join(str(i+1)for i,a in enumerate(words)if '𘒏'+x+'𗅂' in a['word'])])
    check('gua11_sound','字 构件序 异序 新同音 旧同音 韵位 切 李音 司称次数 司称位置 词序',headers,save)
    controls=[]
    for p,g in sorted(index.items()):
        if len(g)<3:continue
        common=[key for key,a in sound.items()if g<=a]
        if not common:continue
        seq=sorted(g,key=lambda x:r[x][0][12])
        def consecutive(k):
            positions=[r[x][0][k] for x in seq]
            return all(a and b and a[:-1]==b[:-1] and a[-1].isdigit() and b[-1].isdigit() and int(b[-1])==int(a[-1])+1 for a,b in zip(positions,positions[1:]))
        controls.append([p,len(g),''.join(seq),' '.join(sorted(common)),int(consecutive(12)and consecutive(16)),
                         int(all(all(p==s[:len(p)]for s in variants_db[x])for x in g))])
    check('gua11_heads','共首 字数 字 同切 两本同列顺连 异序仍同首',controls,save)
    print('prefix',len([p for p,g in index.items()if len(g)>=3]),len(controls),sum(t[-2] for t in controls),sum(t[-1]for t in controls))
    results=[]
    right=[]
    for label,start,methods in [('九订344',R,ALL),('十订339',indiv,ops),('十订376',required,ops)]:
        lv=reach(z,parts,methods,start)
        for code,f in [('原',G1),('试',CHANGE)]:
            g=set(f+G2)
            results.append([label,len(start),len(lv),len(T.keys()&lv.keys()),code,f,len(g&lv.keys()),chars(g-lv.keys()),
                            ' '.join(str(lv[x][0]) if x in lv else '缺' for x in f+G2)])
        if label=='十订339':
            right=[[x,*lv.get(x,['','','',''])]for x in sorted(U)]
    check('gua11_start','起字 数 共得 其中待考 释读 司名 司名残款可得 仍缺 依次轮次',results,save)
    check('gua11_path','字 轮次 供字 切口 取法',right,save)
    print('G',results)
    pairs={(t['禁字'],t['所考字'])for t in read('gate11_pairs')if t['十订']=='1'}
    def where(x,gs,pearl):
        t=raw[x]
        hits=[x in gs,t['碑段'],t['牌日期'],(pearl and (t['珠正文夏词'] or t['珠俄影夏词'] or
                    (pearl==2 and (t['珠正文左注'] or t['珠俄影左注']))))]
        return next((i for i,h in enumerate(hits,1)if h),0)
    sensitivity=[]
    conflicts=[]
    for code,g in [('原',G1+G2),('试',CHANGE+G2),('去司名',G2),('去瓜州','')]:
        for pearl in [2,1,0]:
            rank={x:where(x,g,pearl) for x in U}
            counts=Counter()
            for x,y in sorted(pairs):
                a,b=rank[x],rank[y]
                rel='缺' if not a*b else '同' if a==b else '顺' if a<b else '逆'
                counts[rel]+=1
                if rel in ('顺','逆') and pearl==2 and code in ('原','试'):
                    conflicts.append([code,x,y,LABELS[a-1],LABELS[b-1],rel,int(x in indiv)])
            sensitivity.append([code,['去珠','仅夏词','含左注'][pearl],sum(bool(v)for v in rank.values()),
                                *[counts[i]for i in '顺逆同缺']])
    check('gua11_test','司名 珠 见字 顺见 逆见 同见 一端或两端未见',sensitivity,save)
    check('gua11_compare','司名 禁字 所考字 禁字见 所考字见 先见 禁字无式',conflicts,save)
    print(sensitivity[:6])
    prev=defaultdict(set)
    for t in read('gate11'):
        prev[t['字']].update(t['近前'])
    @lru_cache(None)
    def paths(x):
        if not prev[x]:return [x]
        q=[p+x for y in sorted(prev[x])for p in paths(y)]
        m=max(map(len,q))
        return [p for p in q if len(p)==m]
    chains=[]
    for x in sorted(U):
        rows=paths(x)
        for seq in rows:
            assert all((u,v)in pairs for u,v in combinations(seq,2))
        if len(rows[0])>=2:chains.append([x,len(rows[0]),len(rows),' '.join(rows),' '.join(''.join(raw[y]['首见组']or '缺' for y in seq)for seq in rows)])
    check('gua11_chains','终字 字数 等长条数 最长各路 依次所见',chains,save)
    print('six',[t for t in chains if t[1]>=6])
    print('source',Counter((gates[x]['见组'],bool(int(gates[x]['牵连数'])))for x in indiv))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
