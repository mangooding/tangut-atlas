"""Adversarial checks of the seven non-sparse eighteenth-round proposals.

All counts are descriptive. A shared written onset or a gloss match is not a
claim that initials were phonemic equivalents or that a donor was historical.
Identifiers of passages refer to the parallel corpus, not to inspected facsimiles.
"""
from lex18 import load,read,check,spellers,CASES
from collections import defaultdict
from pathlib import Path
from bridges import partition
from small18 import labels
from frames17 import source
from gate18 import O,fresh,phases,S,index,oldbasis,closed_inputs,lower as closed,masks,positions
from nucleus15 import close,baseline,dating
from date18 import timelines
import argparse,gzip,json

def run(folder,save):
    z,r,w,e,s,_,_,ti,W=load(folder)
    db,src=labels(folder,z)
    td={t['form']:t for t in json.load(gzip.open(folder/'tdo5.gz'))}
    ids=source(folder,z)
    T={x:a for x,_,a,*rest in CASES}
    U=set(z)
    fq={x:spellers(r,z,x) for x in z}
    def four(x,k):
        a=tuple(partition(s[x][i],j)[k]for i,j in enumerate((0,1,3,4)))
        return a if all(a)else None
    ph={x:(four(x,0),four(x,1))for x in U}
    def chars(seq):return ''.join(sorted(seq))
    def field(x,k):return ti.get(x,{}).get(k)or ''
    def zh(x):return ''.join(td.get(x,{}).get('zh',[]))
    def same(x,y,k):return field(x,k)not in ('','?') and field(x,k)==field(y,k)
    def lower(x):return {a[1]for a in fq[x]}
    def upper(x):return {a[0]for a in fq[x]}
    def match(x,c,k):
        return {y for y in withc[c]-{x}if ph[x][k] and ph[x][k]==ph[y][k]}
    withc=defaultdict(set)
    first=defaultdict(set)
    end=defaultdict(set)
    for y in z:
        first[z[y][0]].add(y)
        end[z[y][-1]].add(y)
        for c in z[y]:withc[c].add(y)
    pairs=defaultdict(set)
    for i,t in enumerate(w,1):
        if len(t['word'])==2 and set(t['word'])<=U:
            a,b=t['word'];pairs[b].add(a)
    joined=[]
    for x in sorted(T):
        for j,c in enumerate(z[x],1):
            peers=withc[c]-{x}
            hits=[match(x,c,k)for k in (0,1)]
            joined.append([x,j,c,len(peers),sum(all(ph[y])for y in peers),int(all(ph[x])),*[chars(g)for g in hits]])
    check('late19_sound','字 位 件 他字 四栏可分 本字可分 同声母 同余音',joined,save)
    # An alternative route based on two different carriers of just one piece.
    tests=[x for x in U if len(z[x])==2 and all(ph[x])]
    controls=[]
    for x in sorted(tests):
        for j,c in enumerate(z[x]):
            a,b=[match(x,c,k)for k in (0,1)]
            if len(a)!=1 or len(b)!=1 or a==b:continue
            u,v=chars(a),chars(b)
            if any(match(x,z[x][1-j],k)for k in (0,1)):continue
            assert tuple(i+j for i,j in zip(ph[u][0],ph[v][1]))==tuple(i+j for i,j in zip(*ph[x]))
            controls.append([x,j+1,c,u,v,'/'.join(ph[u][0]),'/'.join(ph[v][1]),'/'.join(s[x]),chars(lower(x)&lower(v)),int(z[u][0]==c==z[v][-1])])
    assert any(t[:5]==['𘅿',1,'𘥀','𘆃','𘒁']for t in controls)
    print('one piece',len(tests),len(controls),sum(bool(v[-2])for v in controls))
    check('late19_carriers','字 位 件 同母者 同余音者 四母 四余音 四读 共切下 同母首同韵末',controls,save)
    # Exclude the target when enumerating potential component sources.
    stats=[];alts=[]
    def add(x,title,options):
        opts=sorted(set(options))
        stats.append([x,title,len(opts),int(T[x]in opts),' '.join(opts[:8])])
        if len(opts)<=24:alts.extend([x,title,v]for v in opts)
    x='𗂌'
    a,b,c,d=z[x]
    firsts={y for y in first[a]-{x} if x in pairs[y]or y in pairs[x]}
    mids={y for y in U-{x}if z[y][:2]==b+c}
    tails=withc[d]-{x}
    assert firsts=={'𗃎'}
    add(x,'同首词伴、中段起于另一字、另字有末件',(a+b+c for a in firsts for b in mids for c in tails if len({a,b,c})==3))
    add(x,'再限中、末两供同韵类同调',(a+b+c for a in firsts for b in mids for c in tails if len({a,b,c})==3 and same(b,c,'韵类')and same(b,c,'声調')))
    intact={y for y in U-{x} if W[y]==W[x][1:]}
    assert intact=={'𗕓'} and z['𗕓'][:-1]==z[x][1:-1] and z['𗕓'][-1]!=d
    add(x,'拟作中段者全字同去竖笔码，末件供字同其韵调',('𗃎𗕓'+c for c in tails if same('𗕓',c,'韵类')and same('𗕓',c,'声調')))
    add(x,'再限末供与目标同段',('𗃎𗕓'+c for c in tails if same('𗕓',c,'韵类')and same('𗕓',c,'声調')and any(c in v['text'] and x in v['text']for v in e.values())))
    rows=[]
    for c in '𘥌𘥍':
        for y in sorted(withc[c]):
            rows.append([c,y,ids[y],W[y],field(y,'释义')[:14],int(any(v in field(y,'释义')for v in '匿静隠隐遁低声'))])
    check('late19_ends','件 字 形 笔码 义摘 有匿静隠隐遁低声字样',rows,save)
    # Does a close graphic neighbour actually release the chronological constraint?
    ops=O|fresh('全')
    seed={t['字']for t in read('gate18') if t['例一起字']}
    grouped={t['字']for t in read('gate18_order') if t['取法']=='给'}
    assert len(seed)==629 and len(grouped)==647
    trials=[]
    for title,new in [('原案',[]),('改取静',['𗃎𗕓𗄎']),('两案并收',ops[x]+['𗃎𗕓𗄎'])]:
        rules=ops|({x:new}if new else {})
        for label,given,ban in [('例一',seed,set()),('例一禁己',seed,{'𘝵'}),('例一禁静',seed,{'𗕓'}),('例一禁己静',seed,set('𗕓𘝵')),('四组第一组撤刚强首',grouped-{x},set.union(*phases()[1:-1]))]:
            got=close(z,rules,given,ban)
            trials.append([title,label,len(got),*[int(a in got)for a in '𗃎𗄎𗕓𘝵𗂌𗕳𗴴']])
    check('late19_reverse','取法 名单 得字 词伴 勇 静 己 刚强首 变 乐',trials,save)
    print('reach',[(a[0],a[1],a[-3:])for a in trials if a[0]!='两案并收'])
    # Add (never substitute) the second route. All old direct and exclusion
    # witnesses remain valid by monotonicity. Revalidate both the lower bound
    # and the set of possible seeds with the revised rules before testing bans.
    new=ops|{'𗂌':ops['𗂌']+['𗃎𗕓𗄎']}
    _,extra,_=oldbasis(z,O,basis=True)
    blocks={a['组号']:set(a['成员'])for a in read('gate18_blocks')}
    assert len(blocks)==629 and sum(map(len,blocks.values()))==len(set.union(*blocks.values()))
    ix=index(z)
    ok=closed_inputs(z,new,ix)
    extra=[q for q in extra if all(not ok(y,q)for y in q)]
    # Additional overlapping block from gate18.again.
    extra.append(set('𗀽𗂌𗄎𗕎𗕳𗜌𗫣𗮁𗲥𗴴𗵐𗵠𗻪𘆭𘇙𘇚𘉢𘏜𘒦𘟘𘴙'))
    for t in [*blocks.values(),*extra]:closed(t,z,ix,new)
    starts=[S-set(row['撤去'])|set(row['新取'])for row in read('gate18_proof')]
    assert starts[0]==seed and len(starts)==186 and len(extra)==77 and all(len(q)==629 for q in starts)
    state=positions(blocks,extra,starts)
    assert all(state[t['字']][0]==t['最少解']for t in read('gate18'))
    orig=[q for q in read('gate18_pairs')if q['十七订']=='1']
    base,holes=masks(z,new,set.union(*starts),sorted({q['甲']for q in orig}))
    assert base==U
    edges=[]
    proof_got=close(z,new,seed,{'𘝵'})
    for t in orig:
        a,b=t['甲'],t['乙']
        if b not in holes[a]:
            assert a=='𘝵' and b in proof_got
            edges.append([a,b,t['去传递'],t['甲见'],t['乙见'],t['先见'],1])
    # Check date-constrained minima independently of the fixed-start trial.
    orders=timelines(folder)
    init={b for b in baseline()if all(not ok(y,b)for y in b)}|{frozenset('𘓦𘓧')}
    for label,n in [('四组',647),('加月诗',668)]:
        initial,proof,_=dating(z,new,orders[label],base=init)
        assert len(initial)==len(proof)==n
        print(label,'two options',len(initial))
    assert len(orig)==2071 and len(edges)==12 and sum(v[-2]=='逆'for v in edges)==1
    assert U-proof_got==set('𘝵𗕯')
    print('two options',len(blocks),len(extra),len(orig)-len(edges))
    check('late19_edges','禁字 可免 原直接 甲见 乙见 原先见 见证号',edges,save)
    x='𗕠'
    a,b,c=z[x]
    ca,cb,cc=[{t for t in withc[j]-{x}if same(x,t,'韵类')}for j in z[x]]
    add(x,'三供与本字同韵类',(p+q+t for p in ca for q in cb for t in cc if len({p,q,t})==3))
    add(x,'三供同韵类且末供同接一',(p+q+t for p in ca for q in cb for t in cc if '𗈪'in pairs[t] and len({p,q,t})==3))
    add(x,'四栏书写声母皆合',(p+q+t for p in match(x,a,0) for q in match(x,b,0) for t in match(x,c,0)if len({p,q,t})==3))
    add(x,'首供四栏声母同，后两供同韵类，首末供同接一',(p+q+t for p in match(x,a,0) for q in cb for t in cc if '𗈪'in pairs[t]&pairs[p] and len({p,q,t})==3))
    add(x,'上项再限声母分类栏亦同',(p+q+t for p in match(x,a,0) for q in cb for t in cc if '𗈪'in pairs[t]&pairs[p] and len({p,q,t})==3 and same(p,x,'Cᵢ')))
    x='𗴆'
    a,b=z[x]
    names={v for v in z if '姓'in zh(v)}
    opts={p+q for p in end[a]-{x} for q in end[b]-{x,p}}
    add(x,'分别取末',opts)
    add(x,'分别取末且同切下',[p+q for p,q in opts if lower(p)&lower(q)])
    add(x,'分别取末且都标姓',[v for v in opts if set(v)<=names])
    add(x,'放宽位次，取件且都标姓',[p+q for p in withc[a]&names-{x} for q in withc[b]&names-{x,p}])
    x='𘅿'
    a,b=z[x]
    pivots={p for p in end[a]-{x}if lower(p)&lower(x)}
    add(x,'同切下给首，另取译音字之末',(p+q for p in pivots for q in end[b]-{x,p} if '譯音'in zh(q)))
    add(x,'同切下给首，末供与切下同声母栏',(p+q for p in pivots for q in end[b]-{x,p} if any(same(q,v,'Cᵢ')for v in lower(x)&lower(p))))
    x='𗬄'
    a,b,c=z[x];other='𘡃'
    add(x,'回取首，余两件连续，限通行',( '𗬋'+q for q in U-{x,'𗬋'} if b+c in z[q]))
    add(x,'回取首，余两件连续，限夏汉异写',('𗬋'+q for q in U-{x,'𗬋'} if b+other in z[q]))
    add(x,'回取首，余两件依序容隔取，限夏汉异写',('𗬋'+q for q in U-{x,'𗬋'} if b in z[q] and other in z[q].split(b,1)[1]))
    assert W[x]==W['𗬋'][:4]+W['𗃰'][1:4]+W['𗃰'][5:8]
    alt=[]
    for g in sorted(db[x]):
        for f in sorted(db['𗬋']):
            if g[0]!=f[0]:continue
            alt.append([g,' '.join(v[0]for v in src[x,g])or '通行',f,' '.join(v[0]for v in src['𗬋',f])or '通行',int(g[1:]==z['𗃰'][1:4:2])])
    check('late19_forms','抄序 抄异号 回序 回异号 海隔取可补全',alt,save)
    x='𘜰'
    a,b=z[x]
    companions={y for y in U-{x} if x in pairs[y]or y in pairs[x]}
    links=[t for t in e.values()if '𘀋'in t['text']]
    assert len(links)==4 and companions=={'𘜱'} and all('𘉯'in t['text']and '𗡻'in t['text']for t in links)
    add(x,'词伴给首，末件供字与同音者四条共见，不限位置',('𘜱'+v for v in withc[b]-{x,'𘜱'} if all(v in t['text']for t in links)))
    add(x,'同上且末件位置不变',('𘜱'+v for v in end[b]-{x,'𘜱'} if all(v in t['text']for t in links)))
    x='𘛘'
    front='𘞒'
    assert W[front][-8:]==W[x][:8] and len(W[x])==14
    cuts=[]
    for j in range(1,6):
        left,right=W[x][8:8+j],W[x][8+j:]
        words={v for v in U-{x,front}if left in W[v]}
        lows={v for v in U-{x,front}if right in W[v]}
        cuts.append([j,left,right,len(words),len(lows),chars(words&{'𘙺'}),chars(lows&lower(x)),len(words)*len(lows)-len(words&lows)])
    check('late19_cuts','余段分界 词伴应给 切下应给 可作前段 可作后段 实合词伴 实合切下 不同字对',cuts,save)
    add(x,'取足八笔后再取同一整件，余件任位',(front+t for t in withc[z[x][1]]-{x,front}))
    add(x,'余件作末且与本字同韵类',(front+t for t in end[z[x][1]]-{x,front} if same(t,x,'韵类')))
    check('late19_options','字 条件 供字数 旧案在内 依码列前八',stats,save)
    check('late19_few','字 条件 供字',alts,save)
    print('tests',[(t[0],t[2])for t in stats],cuts[:2])
    passages=[]
    for purpose,form,key in [('词组','𗂌𗃎','刚强'),('句中义','𗕓','静'),('同接一','𗈪𗕑','万'),('同接一','𗈪𗕠','首'),('同接一','𗈪𘖙','匹'),('译名异读待校','𗬄𘕂𗐺','异常'),('译名对照','𗣧𗓽𗐺','常见'),('两条互释','𗴆𗿵','秫罨'),('同音中介','𘀋','中介')]:
        for t in sorted(e.values(),key=lambda q:q['id']):
            a=t['text']
            if form not in a:continue
            places=lambda u:' '.join(str(i+1)for i in range(len(a))if a.startswith(u,i))
            passages.append([purpose,key,form,t['work'],t['location'],t['id'],places(form),*[places(c)if key=='中介'else ''for c in '𘉯𗡻']])
    assert {t[2]:t[6]for t in passages if t[0]=='同接一'}=={'𗈪𗕑':'2 6 10','𗈪𗕠':'4 7','𗈪𘖙':'9'}
    check('late19_text','比较 词义 检字 书 位置 单元 词首格 屎甲格 屎乙格',passages,save)
    detail=[]
    for y in sorted(set(''.join(a+b for a,b in T.items())+'𗕓𘆭𗕑𗕢𗰸𗂁𘄼𗶆𘆃𘄩𗳃𘀋𗡻𘊂𗠸𗿵𗣧𗓽𗐺𘕂')):
        detail.append([y,ids[y],W[y],'/'.join(s[y]),field(y,'Cᵢ'),field(y,'韵类'),field(y,'声調'),' '.join(sorted(fq[y]))])
    check('late19_detail','字 构形 笔码 四读 声母栏 韵类 调 反切',detail,save)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    args=p.parse_args()
    run(args.inputs,args.write)
