"""Carry the mixed witness over to v1.14. Only count whole forms
inside the specified minimum set. Match intact shared pieces to sound and words.
"""
from nucleus15 import U,read,index,check,chars,segments,play,O,W,R,G,K,X,Y,Path,Counter,defaultdict,argparse,masks,recover
from fifteenth import fresh
from contrary12 import sources
from revisit import inputs

def run(folder,save):
    z,r,l,words,e=inputs(folder)
    audio,_=sources(folder)
    ix=index(z)
    extra=fresh('全')
    ops=O|extra
    w=W-{'𘑚'}
    p={t['字']:t['改一段']for t in read('nucleus15_seed')if t['改一段'] and t['字']in w}
    p.update({'𘈾':'𘥰','𘟇':'𘧰'})
    base,lost=masks(z,ops,w,sorted(w))
    assert base==U and len(w)==643
    opts={x:[v for v in sorted(segments(z[x])-{z[x]},key=lambda u:(len(u),u)) if x in recover(z,ops,ix,lost[x]|{x},set(),v)] for x in sorted(w)}
    assert {x for x,t in opts.items()if t}==p.keys()|{'𘉧'} and len(p)==575
    assert all(v in opts[x]for x,v in p.items())
    assert opts['𘉧']==['𘥼']and set(opts['𘞻'])<=segments('𘫔𘡎')and opts['𘆕']==['𘥅']
    assert {x for x in R if p[x]!=R[x]}=={'𗈢'}
    keep=p|R
    del keep['𘆕']
    out=[]
    def test(label,t,remove=''):
        d=play(z,{x:y for x,y in ops.items()if x not in remove},w-t.keys(),t)
        elements=[t.get(x,z[x])for x in sorted(w)]
        out.append([label,remove,len(w)-len(t),len(t),sum(map(len,elements)),len(set(''.join(elements))),len(d),
                    chars(w-d.keys()),chars(U-d.keys()),' '.join(str(v)for k,v in sorted(Counter(v[0]for v in d.values()).items()))])
        return d
    assert len(test('仅试共末一',{'𘉧':'𘥼','𘞻':'𘫔𘡎'}))<len(U)
    assert len(test('仅试共末二',{'𗈢':R['𗈢'],'𘆕':'𘥅'}))<len(U)
    assert len(test('留四十九',keep))==len(U)
    d=test('改一段',p)
    assert len(d)==len(U)
    for x in sorted(set(extra)|{Y}):test('撤一案',p,x)
    removed=chars(t[1]for t in out if t[1]and t[6]<len(U))
    test('只留撤后有缺的新案',p,chars(extra.keys()-set(removed)))
    assert len(test('留幸整字',{x:v for x,v in p.items()if x!=Y},Y))==len(U)
    check('reduce15','方案 撤案 整字 段 总件 异件 可达 缺起字 缺字 逐轮含零',out,save)
    check('reduce15_order','字 轮次 供者 切位 身份 两段',[[x,*d[x]]for x in sorted(d,key=lambda x:(d[x][0],x))],save)
    pairs=defaultdict(list)
    for i,t in enumerate(words,1):
        a=t['word']
        if len(a)==2 and a[0]!=a[1]:pairs[frozenset(a)].append(i)
    def valid(x):return len(audio[x])==4 and all(v and '?'not in v for v in audio[x])
    def fq(x):return {v[27]+v[28]for v in r[x]if v[27]in U and v[28]in U}
    trials=[]
    rows=[]
    obs={t['字'] for t in read('hand15_at') if '正文'in t['录本或号面']}
    for x in sorted(w):
        seg=p.get(x,'')
        peers=ix[seg]-{x} if seg else set()
        same=set()
        both=set()
        ids=[]
        for y in sorted(peers):
            full=z[y]in z[x] or z[x]in z[y]
            ready=valid(x) and valid(y)
            equal=ready and audio[x]==audio[y]
            common=' '.join(sorted(fq(x)&fq(y)))
            tokens=pairs.get(frozenset((x,y)),[])
            if not full and equal:
                same.add(y)
                if common:both.add(y)
            if not full:ids.extend(tokens)
            if not full:
                trials.append([x,y,seg,z[y],int(ready),int(equal)if ready else '',common,chars((set(z[x])&set(z[y]))-set(seg)),' '.join(map(str,tokens))])
        rows.append([x,z[x],G[x]['见组'],int(x in obs),' '.join(opts[x]),keep.get(x,''),seg,len(seg)if seg else '',len(peers)if seg else '',
                     chars(same),chars(both),' '.join(map(str,sorted(ids))),*d[x][:4]])
    check('reduce15_seed','字 形 首见 碎金 单试可选 保留原段 改一段 件数 他字可见数 四栏同 兼同切 同词号 轮次 供者 切位 身份',rows,save)
    check('reduce15_pairs','字 参字 段 参形 四栏可比 四栏同 同切字 另共件 同词号',trials,save)
    print([(t[0],t[1][:5],t[6])for t in out])
    print(out[3],removed,Counter(map(len,p.values())),len(set(p.values())))
    print('peer',Counter(bool(t[8])for t in rows if t[6]),len(trials),sum(t[4]for t in trials),sum(t[5]==1 for t in trials),sum(t[5]==1 and bool(t[6])for t in trials))
    print('roots',Counter(len(z[x])for x in w-p.keys()),chars((w-p.keys())&obs))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',required=True,type=Path)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    a=parser.parse_args()
    run(a.inputs,a.write)
