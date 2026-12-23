"""Positional tests and residual frames. Word numbers, not dictionary text."""
from pieces16 import U,strings,read,index,check,Path,argparse,Counter,chars
from contrary12 import sources
from revisit import inputs
from itertools import combinations

def run(folder,save):
    z,r,l,w,e=inputs(folder)
    snd,_=sources(folder)
    ix=index(z)
    def fq(x):return {v[27]+v[28] for v in r[x] if v[27]in U and v[28]in U}
    def sig(x):
        if len(snd[x])==4 and all(v and '?'not in v for v in snd[x]):return tuple(snd[x])
    def fqtext(x):return ' '.join(sorted(fq(x)))
    def ids(x):return ' '.join(map(str,words[x]))
    words={x:[]for x in U}
    for i,v in enumerate(w,1):
        for x in set(v['word'])&U:words[x].append(i)
    seen={a['字']:a['见组'] for a in read('gate15')}
    base=sorted(x for x in U if len(z[x])==1)
    matches=[]
    roots=[]
    for x in base:
        u=z[x]
        others=ix[u]-{x}
        same={a for a in others if sig(a) and sig(a)==sig(x)}
        cuts={a for a in same if fq(a)&fq(x)}
        roots.append([x,u,l.get(x,''),fqtext(x),seen[x],len(words[x]),len(others),sum(bool(sig(a))for a in others),
                      chars(same),chars(cuts),ids(x)])
        for y in sorted(same):
            matches.append([x,y,u,z[y],'/'.join(sig(y)),' '.join(sorted(fq(x)&fq(y))),seen[x],seen[y],ids(x),ids(y)])
    check('role16_roots','字 件 李音 反切 初见 词次 别字 四栏可比 同音 兼同切 词号',roots,save)
    check('role16_sound','初形 再见 件 再见形 四栏 同切 初形组 再见组 初形词 再见词',matches,save)
    # For each form remove any accompanying second graph of the same series.
    # The words are cues for manual verification, not assignments of meanings.
    terms={'𘨷':'皮革','𘨻':'蟲虫螞蚁蟻','𘧭':'柱','𘥷':'八','𘪰':'濁浊','𘫨':'砍削刻伐'}
    refs=[]
    for u,v in terms.items():
        for x in sorted(ix[u]):
            for i in words[x]:
                rec=w[i-1]
                if not set(rec['explanationCN'])&set(v):continue
                shared=rec['word'].count(x)>1 or bool((set(rec['word'])-{x})&ix[u])
                refs.append([u,v,x,z[x],l.get(x,''),i,rec['word'],chars(set(rec['explanationCN'])&set(v)),int(shared)])
    check('role16_mean','件 查词 字 形 李音 词号 词形 涉义 同词复见本件',refs,save)
    # Negative control: no repeated occurrence within a graph. Remove
    # a following piece with the greatest number of identical neighbours.
    results=[]
    for u in sorted(set(''.join(z.values()))):
        pool={x for x in ix[u] if z[x].count(u)==1 and not z[x].endswith(u)}
        if len(pool)<7:continue
        follow=Counter(z[x][z[x].index(u)+1]for x in pool)
        y=min(follow,key=lambda t:(-follow[t],t))
        rest={x for x in pool if u+y not in z[x]}
        sounds=[sig(x)for x in pool if sig(x)]
        same=len(sounds)==len(pool) and len(set(sounds))==1
        inter=set.intersection(*(fq(x)for x in pool))
        results.append([u,len(pool),len(sounds),int(same),' '.join(sorted(inter)),len(follow),y,follow[y],chars(rest),chars(pool)])
    check('role16_frames','件 非末字 可比 四栏皆同 共切 后续件种 最多后件 频次 除此后件 诸字',results,save)
    focus=[]
    tests=[('同切十三字',{x for x in U if '𗹡𗫇' in fq(x)}|ix['𘧫']),('三件换末',ix['𘢸𘠨𘢐']),('威',ix['𘥺']),('歌',ix['𘨘']),('削刻',ix['𘫨'])]
    for k,group in tests:
        for x in sorted(group):
            focus.append([k,x,z[x],'/'.join(snd[x]),fqtext(x),' '.join(v[21]for v in r[x]if v[21]),seen[x],ids(x)])
    check('role16_at','组 字 形 四栏 反切 韵表号 见组 词号',focus,save)
    peers=ix['𘢸𘠨𘢐']
    assert len(peers)==3 and peers==ix['𘢸𘠨']==ix['𘠨𘢐']
    assert len(set.intersection(*(fq(x)for x in peers)))==1
    assert len({sig(x)[:3]for x in peers})==1 and len({sig(x)for x in peers})==3
    checks=[]
    for u in ('𘧫','𘧫𘪣','𘪣','𘢸','𘠨','𘢐','𘢸𘠨','𘠨𘢐','𘢸𘠨𘢐','𘥺','𘨘'):
        if '𘧫' in u or u=='𘪣':q='𗹡𗫇'
        elif u=='𘥺':q='𘎮𘄩'
        elif u=='𘨘':q=''
        else:q='𗾂𗑸'
        a=ix[u]
        good={x for x in a if q in fq(x)}
        checks.append([u,len(a),sum(bool(fq(x))for x in a),q,len(good)if q else '',chars(good),chars(a-good)])
    check('role16_parts','所试 字数 可查切 指定反切 命中 命中字 余字',checks,save)
    print('roots',len(roots),len(matches),sum(bool(v[5])for v in matches),chars(v[0]for v in roots if v[8]),chars(v[0]for v in roots if v[9]))
    print('frames',len(results),sum(v[1]==v[2]for v in results),[v for v in results if v[3]])
    print('meaning',[(u,len({r[2]for r in refs if r[0]==u and not r[-1]}))for u in terms])
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    a=parser.parse_args()
    run(a.inputs,a.write)
