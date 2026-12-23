"""Local three-source counterfactuals. Not part of the accepted case ledger.
Hold v1.13 and its 10 temporary pieces fixed. Verify the disjoint-block
lower bounds against whole outside supply, and replay chronological witnesses.
"""
from nucleus15 import U,B,read,E,index,strings,check,chars,phases,segments,close,closed_inputs,O,F,G,S,Counter,defaultdict,Path,argparse
from contrary12 import sources
from return14 import S as old
from revisit import inputs
from itertools import combinations

TRI={'𗃱':'𗃛𗕑𗒀','𗖵':'𗕿𗕑𗒀','𗡶':'𗕑𘂆𘍞','𗐾':'𗐯𗏳𗉖','𗴮':'𗌮𘙮𗆧','𗟓':'𗅆𗫮𘑖'}
REV={'𗃗':'𗃱','𗲾':'𗐾','𘞈':'𗟓'}
PHON='𗃱𗐾𗟓'
ALL=PHON+'𗡶𗴮'

def pieces(z,y):
    t=z[y]
    return [t[:1],t[1:-1],t[-1:]]

def chronological(z,seed,ten,tri,reverse,*,rules=O):
    m=phases()
    got={}
    out=[]
    for i,need in enumerate(m):
        ban=set.union(set(),*m[i+1:-1])
        stage='瓜碑牌珠余'[i]
        seen=defaultdict(dict)
        def add(x,t,role):
            for p in segments(t):seen[p][x]=role
        for x in sorted(ten.keys()&ban):add(x,ten[x],'段')
        for x in sorted(got):add(x,z[x],'字')
        k=0
        front={x:('给','','','') for x in seed-ban-got.keys()}
        while True:
            for x,(kind,src,ps,how)in sorted(front.items()):
                assert x not in got and x not in ban
                if ps:
                    spans=ps.split()
                    assert ''.join(spans)==z[x]and len(src)==len(spans)==len(how)==len(set(src))
                    for v,q,f in zip(src,spans,how):
                        if f=='段':assert v in ban and q in ten[v]
                        else:assert got[v]<(i,k) and q in z[v]
                elif kind=='试省':
                    assert z[x] in z[src]and got[src]<(i,k)
                elif kind=='补案':assert src in rules[x]and all(got[c]<(i,k)for c in src)
                else:assert x in seed
                got[x]=(i,k)
                add(x,z[x],'字')
                out.append([x,G[x]['见组'],stage,k,kind,src,ps,how])
            k+=1
            front={}
            for x in U-got.keys()-ban:
                if x in reverse and reverse[x] in got:
                    front[x]=('试省',reverse[x],'','')
                    continue
                t=z[x]
                for j in range(1,len(t)):
                    a,b=seen[t[:j]],seen[t[j:]]
                    pair=next(((u,v) for u in a for v in b if u!=v),None)
                    if pair:
                        u,v=pair
                        front[x]=('连续',u+v,t[:j]+' '+t[j:],a[u]+b[v])
                        break
                else:
                    v=next((q for q in rules.get(x,())if set(q)<=got.keys()),None)
                    if v:front[x]=('补案',v,'','')
                    elif x in tri and set(tri[x])<=got.keys():
                        front[x]=('试三取',tri[x],' '.join(pieces(z,x)),'字字字')
            if not front:break
        assert need<=got.keys(),(stage,chars(need-got.keys()))
    assert len(out)==len(U) and sum(t[4]=='给' for t in out)==len(seed)
    return out,got

def audit(folder,save):
    z,r,l,w,e=inputs(folder)
    sound,_=sources(folder)
    for x,src in TRI.items():
        assert len(set(src))==3 and all(t in z[v]for t,v in zip(pieces(z,x),src))
    oldrow=next(t for t in read('prior14')if t['版本']=='十三订'and t['预给']=='十段甲')
    prior=(old|set(oldrow['新取']))-set(oldrow['撤去'])
    ten={s[0]:s[1:]for s in oldrow['所给或类'].split()}
    assert len(prior)==649 and len(ten)==10
    start=prior-set('𗐾𗖵𗟓𗡶𗴮𗞵𘑔')|set('𗫮𘑖')
    assert len(start)==644 and close(z,O,start,set())==U
    # Old disjoint groups bound the number of whole starts under timed loans.
    m=phases()
    blocks=[t for t in read('prior14_proof')if t['版本']=='十三订']
    assert sum(len(t['成员']) for t in blocks)==len(set(''.join(t['成员']for t in blocks)))
    bans={j:set.union(set(),*m[j:-1])for j in range(1,6)}
    valid={j:closed_inputs(z,O,index(z|{'*'+x:t for x,t in ten.items()if x in b}))for j,b in bans.items()}
    for t in blocks:
        g=set(t['成员'])
        j=int(t['截止阶段'])
        assert j==5 or t['指定字'] in m[j-1]&g
        assert not g&bans[j] and not any(valid[j](x,g|bans[j])for x in g)
    trials=[]
    for label,chosen,keep,red in [('只取两段','','',False),('同音三组',PHON,'𗡶𗴮',False),
         ('五组甲',ALL,'',False),('五组乙',ALL.replace('𗃱','𗖵'),'',False),('长形再省',ALL.replace('𗃱','𗖵'),'',True)]:
        tri={x:TRI[x]for x in chosen}
        reverse=REV if red else {}
        issued=start|set(keep) if chosen else prior
        # Only count unaffected blocks. The optional reductions are a
        # particular witness, not a different claim about a minimum.
        exceptions=set(tri)|reverse.keys()
        untouched=[b for b in blocks if not set(b['成员'])&exceptions]
        if not red:assert len(issued)==len(untouched)
        o,d=chronological(z,issued,ten,tri,reverse)
        assert all(d[y]<d[x]for x,y in E)
        trials.append([label,chosen,chars(reverse),len(issued),len(untouched),chars(issued-S),chars(S-issued),
                       chars(t[0]for t in o if t[4]=='试三取'),chars(t[0]for t in o if t[4]=='试省'),
                       ' '.join(str(d[x][1])for x in '𗃱𗖵𗐾𗟓𗡶𗴮')])
        if label=='五组甲':check('three15_order','字 先见 阶段 轮次 办法 出处 取段 身份',o,save)
        if label=='长形再省':check('three15_reverse','字 先见 阶段 轮次 办法 出处 取段 身份',o,save)
        print(label,len(issued),trials[-1][-3:])
    check('three15','条件 许三取 许省 先给 保留下限 新取 撤去 实三取 实省 碑内六字轮次',trials,save)
    ix=index(z)
    proof=[]
    for x in sorted(F):
        for y in F[x]:
            tri=TRI[y]
            spans=pieces(z,y)
            for a,t in zip(tri,spans):
                proof.append([x,y,t,a,z[a],G[a]['见组'],int(a in start),len(ix[t]),chars(ix[t]&m[1]-set(''.join(F.values()))),
                              int(sound[y]==sound[x])])
    check('three15_parts','甲 乙 段 示例供字 供形 供者先见 先给 全部出处数 碑组另见 甲乙四栏同',proof,save)
    # Matched alternatives: same added component on same side.
    def fq(x):return {a[27]+a[28]for a in r[x]if a[27]in U and a[28]in U}
    def can(x):return len(sound[x])==4 and all(v and '?'not in v for v in sound[x])
    rows=[]
    families=[]
    def pairs(side,extra):
        ans=[]
        for y,t in sorted(z.items()):
            if len(t)<2:continue
            if side=='首' and t[0]!=extra:continue
            if side=='尾' and t[-1]!=extra:continue
            if side=='换' and t[0]!=extra[1]:continue
            base=extra[0]+t[1:] if side=='换' else t[1:]if side=='首'else t[:-1]
            for x in sorted(ix[base]):
                if z[x]!=base:continue
                ready=can(x)and can(y)
                f=' '.join(sorted(fq(x)&fq(y)))
                same=int(sound[x]==sound[y]) if ready else ''
                ans.append([side,extra,x,y,base,t,int(ready),same,f,G[x]['见组'],G[y]['见组']])
        return ans
    for side,extra in [('尾','𘣵'),('换','𘠈𘡒'),('首','𘡊'),('首','𘡩'),('尾','𘡆'),('首','𘣋')]:
        group=pairs(side,extra)
        rows+=group
        families.append([side,extra,len(group),sum(v[6]for v in group),sum(v[7]==1 for v in group),sum(bool(v[8])and v[7]==1 for v in group),
                         ' '.join(v[2]+v[3]for v in group if v[7]==1)])
    check('three15_peers','位置 增换件 短或原 长或改 前形 后形 可比 四栏同 共切 前见 后见',rows,save)
    check('three15_count','位置 增换件 总数 可比 四栏同 兼同切 四栏同者',families,save)
    print([t[:6]for t in families])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    audit(a.inputs,a.write)
