"""Try one attested word as a new route, keeping the historical baseline.
Only the term supported by the glosses is added in the conditional test.
"""
from ring19 import engine,read,check,chars,U,T,K,C,index,segments,Path,argparse,Counter,defaultdict,phases
from ninth import analyze
from lex18 import load
from frames17 import source
X='𗄡'
D='𗄨𗱑'

def trial(x,q):
    p={h:[(v,'') for v in opts]for h,opts in T.items()}
    p[x].append((q,''))
    return analyze(p)

def run(folder,save):
    z,r,w,e,_,_,_,ti,_=load(folder)
    ids=source(folder,z)
    def gloss(x):return ti.get(x,{}).get('释义','')
    def loc(q):
        return ' | '.join(t['location']+'·'+str(t['text'].index(q)+1) for t in e.values()if q in t['text'])
    terms=defaultdict(list)
    for i,t in enumerate(w,1):
        q=t['word']
        if len(set(q))==len(q)==2 and set(q)<=U:terms[q].append((i,t['explanationCN']))
    assert terms[D][0][0]==725
    ix=index(z)
    outcomes=[]
    for x in sorted(C):
        s=z[x]
        for j in range(1,len(s)):
            a,b=ix[s[:j]]-C,ix[s[j:]]-C
            for q,v in terms.items():
                for d in (q,q[::-1]):
                    if d[0] in a and d[1] in b:
                        lv,cond,blocked,keys,f=trial(x,d)
                        for i,g in v:
                            outcomes.append([x,gloss(x),i,q,g,d,s[:j],s[j:],gloss(d[0]),gloss(d[1]),loc(q),len(blocked),len(keys[0]),len(keys),int((x,q)==(X,D))])
    print('word hits',len(outcomes))
    assert len(outcomes)==5 and sum(a[-1]for a in outcomes)==1
    check('burn19_cases','字 释义 词序 原词 词义 供字 左段 右段 供一义 供二义 词例 单添仍阻 单添最少 单添例数 取试',outcomes,save)
    # A stricter whole-inventory control. Both pieces must be prefixes.
    # Retain all hits with a non-empty gloss matching donor two in reverse.
    back=defaultdict(set)
    for x in U:
        if len(gloss(x))==len(set(gloss(x)))==2:back[gloss(x)].add(x)
    controls=[]
    for q,v in terms.items():
        a,b=q
        for x in sorted(back[gloss(b)[::-1]]-set(q)):
            s=z[x]
            for j in range(1,len(s)):
                if z[a].startswith(s[:j]) and z[b].startswith(s[j:]):
                    for i,g in v:controls.append([x,gloss(x),i,q,g,s[:j],s[j:],gloss(b),chars(set(g)&set(gloss(x)))])
    print('controls',len(terms),len(back),len(controls),controls[:5],flush=True)
    check('burn19_control','字 两字释 词序 原词 词义 前段 后段 末供释 词释共字',sorted(controls),save)
    roles=[]
    for x in sorted(C|set(D)):
        roles.append([x,z[x],ids[x],gloss(x),ti[x]['GHC'],ti[x]['N4522笔画码'],' '.join(T.get(x,[])),loc(x)])
    check('burn19_heads','字 形 西排 释义 龚拟 笔序 原供 见例',roles,save)
    assert z[X]==z[D[0]][:2]+z[D[1]][:2]
    assert roles and ti[X]['N4522笔画码']==ti[D[0]]['N4522笔画码'][:2]+ti[D[1]]['N4522笔画码'][:-2]
    assert len([t for t in e.values()if '𗄡𗛸'in t['text'] and '𗱑'in t['text']])==2
    # Reverse exact two-component strings and compare word order.
    pairs=[]
    for x in sorted(U):
        s=z[x]
        if len(s)!=2 or s[0]==s[1]:continue
        for y in sorted(ix[s[::-1]]):
            if x>=y or z[y]!=s[::-1]:continue
            def word(q):return ' '.join(str(i)+g for i,g in terms.get(q,[]))
            pairs.append([x,y,s,gloss(x),gloss(y),word(x+y),word(y+x),loc(x+y),loc(y+x),int(ids[x].startswith('⿰') and ids[y].startswith('⿰'))])
    print('reverse',len(pairs),sum(t[9]for t in pairs),sum(bool(t[5]or t[6])for t in pairs),sum(bool(t[5]and t[6])for t in pairs))
    check('burn19_flip','甲 乙 甲序 甲义 乙义 正词 倒词 正例 倒例 皆左右',pairs,save)
    lv,cond,b,keys,f=trial(X,D)
    assert len(b)==14 and set(keys)=={chars(k-{X})for k in K if X in k}
    check('burn19_order','字 原案 添案 本批外可用轮 仅用前批轮',[[x,' '.join(T[x]),D if x==X else '',cond.get(x,''),lv.get(x,'')]for x in sorted(T)],save)
    cert=defaultdict(list)
    for t in read('ring19_cert'):
        cert[t['约束'],t['先见'],t['两处']].append(t)
    rules={X:T[X]+[D]}
    rows=[];stats=Counter()
    for lab,strict in [('十六',C),('四百九',set(T))]:
        close,possible,_=engine(z,strict,overrides=rules)
        for t in read('ring19_outside'):
            if lab!=t['约束']:continue
            layer,sw=t['先见'],t['两处']
            outside,sole=set(t['共用组外']),set(t['另给字'])
            order=[U]if layer=='无期'else phases()
            bans=[set().union(*order[i+1:-1]) for i in range(len(order))]
            pack=[]
            for h in cert[lab,layer,sw]:
                g=set(h['闭组']);v=g-strict;i=int(h['阶段'])-1
                assert v and (i==len(order)-1 or h['首阻']in g&order[i])
                assert not g&(bans[i]|sole) and all(not possible(x,g|bans[i])for x in g)
                assert v&outside
                pack.append(v)
            assert len(set.union(*pack))==sum(map(len,pack)) and len(pack)==len(outside)
            for j,k in enumerate(K,1):
                if X not in k or not set(sw)<=k:continue
                starts=k-{X}
                seed=outside|sole|starts
                assert len(seed)==len(pack)+6+len(sole) and not any(starts&set(rec["闭组"])for rec in cert[lab,layer,sw])
                for need,ban in zip(order,bans):
                    have=close(seed,ban)
                    assert need<=have.keys()
                assert have[X][1]==D and have.keys()==U
                rows.append([lab,layer,j,chars(starts),sw,len(outside),len(sole),len(seed),have[X][0],have['𗱓'][0]])
                stats[lab,layer,len(seed)]+=1
    print(stats)
    assert len(rows)==128
    check('burn19_keys','约束 先见 原号 六字 两处 组外 另给 总给 末段焦糊轮 末段亲近轮',sorted(rows),save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
