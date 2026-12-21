"""Recompute the fourth study. Python >= 3.10, standard library, no network."""
import argparse
import csv
import gzip
import io
import json
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import factorial
from pathlib import Path

from revisit import H, inputs, STOP2
from extend import B, DIR, VALID, read, split

D = {r['字'] for r in read('third') if not r['双来源途径']}
HARD = {r['字'] for r in read('third') if r['字'] in D & H and not r['构件关系']}
RARE = {r['字'] for r in read('pending')}
FAMILIES = {r['首段']: r['有读字'] for r in read('series')}
FILES = {
    'square_control': '固定首件 行数 声合 声调合 实得 分层期望 小数',
    'middle_test': '字 首段 末段 已给声母 可供前字 可供后字 符合韵调 符合余音',
    'fourth': '字 分层 构件序 来源号 有本切 音可比 取件途径 同位换件对字 反切上用 反切下用',
    'fourth_pairs': '字 途径 前字 后字 前段 后段 前字原序 后字原序 本音 前音 后音 定位',
    'frames': '字 对字 共同词伴 位置 词序 对词序 本序 对序',
    'fourth_reverse': '字 用作 被切字 另字 字位',
    'square_counts': '音表 可比字 四格 声成行 韵成列 声韵俱合 只核韵调时俱合',
    'squares': '音表 首甲 首乙 末甲 末乙 甲甲 甲乙 乙甲 乙乙 严合 四读',
    'tails': '字 首段 末段 读音 余音候选数 合读后字 余音命中 留一所选声母 留一选项数 留一命中',
    'family_test': '首段 字数 有末段 余音命中 无歧义命中 换配均数 不低于实得分配数 全分配数 留一有选择 留一命中',
    'tail_permutation': '首段 命中数 分配数',
    'rare_index': '字 码位 来源号 新同音 旧同音 宝韵 单元 原序 只差一件 同序去一件 同序添一件',
}
def cat(words):
    return ''.join(sorted(set(words)))

def interior(piece, whole):
    """Delete one nonempty internal block. Both ends have to survive."""
    d=len(whole)-len(piece)
    return d>0 and any(whole[:j]+whole[j+d:]==piece for j in range(1,len(piece)))

def one_swap(s,t):
    return len(s)==len(t) and sum(a!=b for a,b in zip(s,t))==1

def conditional(rows,pairs,model,good,rh,Q,out,Z,fixed):
    # Preserve onset, tone, QY membership. For each n-row set, all onsets differ.
    # Probability that all rows agree in each column and that columns differ.
    pool=defaultdict(Counter)
    def key(x):
        return model[x][0],rh[x][1],x in Q,Z[x][0] if fixed else ''
    def reading(x):
        return model[x][1],rh[x]
    for x in good:pool[key(x)][reading(x)]+=1
    def prob(cols):
        first,second=cols
        def weights(xs):
            d=Counter(pool[key(xs[0])])
            for x in xs[1:]:
                d={k:n*pool[key(x)][k] for k,n in d.items() if pool[key(x)][k]}
            return d
        a,b=weights(first),weights(second)
        numer=sum(a.values())*sum(b.values())-sum(v*b.get(k,0) for k,v in a.items())
        denom=1
        for x,y in zip(first,second):
            denom*=sum(pool[key(x)].values())*(sum(pool[key(y)].values())-int(key(x)==key(y)))
        return Fraction(numer,denom)
    for n in (2,3):
        trials=aligned=observed=0
        exp=Fraction(0)
        for (k,j),hs in sorted(pairs.items()):
            same=[h for h in sorted(hs) if model[rows[h][k]][0]==model[rows[h][j]][0]]
            for heads in combinations(same,n):
                first=[rows[h][k] for h in heads]
                second=[rows[h][j] for h in heads]
                if len({model[x][0] for x in first})<n or len(set(first+second))!=2*n:continue
                trials+=1
                if len({rh[x][1] for x in first})!=1 or len({rh[x][1] for x in second})!=1:continue
                aligned+=1
                exp+=prob((first,second))
                observed+=len(set(map(reading,first)))==len(set(map(reading,second)))==1 and reading(first[0])!=reading(second[0])
        out['square_control'].append([int(fixed),n,trials,aligned,observed,str(exp),f'{float(exp):.10f}'])

def boxes(Z, model, good, rh, name, out, Q):
    # The partition must recur verbatim. Lengths may differ across rows or columns.
    rows=defaultdict(dict)
    for x in sorted(good):
        z=Z[x]
        for i in range(1,len(z)):
            h,k=z[:i],z[i:]
            assert k not in rows[h], (x,h,k)
            rows[h][k]=x
    pairs=defaultdict(set)
    for h,d in rows.items():
        for k,j in combinations(sorted(d),2):
            pairs[k,j].add(h)
    if name=='李':
        for fixed in (False,True):
            conditional(rows,pairs,model,good,rh,Q,out,Z,fixed)
    count=Counter()
    for (k,j),hs in sorted(pairs.items()):
        for h,g in combinations(sorted(hs),2):
            a,b,c,d=xs=(rows[h][k],rows[h][j],rows[g][k],rows[g][j])
            if len(set(xs))<4:continue
            s=model[a][0]==model[b][0]!=model[c][0]==model[d][0]
            f=lambda x:(model[x][1],rh[x])
            e=f(a)==f(c)!=f(b)==f(d)
            relaxed=rh[a]==rh[c]!=rh[b]==rh[d]
            count['all']+=1
            count['onset']+=s
            count['tail']+=e
            count['joint']+=s and e
            count['other']+=s and relaxed
            if s and (relaxed or e):
                out['squares'].append([name,h,g,k,j,*xs,int(e),' '.join(''.join(model[x]) for x in xs)])
    out['square_counts'].append([name,len(good),*(count[k] for k in ('all','onset','tail','joint','other'))])

def permute(xs, can):
    # All labelled assignments within a family. Equal readings remain labelled.
    states={(0,0):1}
    for x in xs:
        nxt=Counter()
        for (mask,score),n in states.items():
            for i,y in enumerate(xs):
                if not mask & (1<<i):
                    nxt[mask|(1<<i), score+can(x,y)]+=n
        states=nxt
    return {j:n for (_,j),n in states.items()}

def family_test(Z,P,L,rh,bank,out):
    pool=bank-set(''.join(FAMILIES.values()))
    assert len(pool)==5306
    for h,chars in FAMILIES.items():
        xs=[x for x in chars if Z[x][2:]]
        initial=P[xs[0]][0]
        assert {P[x][0] for x in chars}=={initial}
        donors={x:{y for y in pool if Z[x][2:] in Z[y] and P[y][0]!=initial} for x in xs}
        r=lambda y:(P[y][1],rh[y])
        choices={x:{r(y) for y in donors[x]} for x in xs}
        right={x:{y for y in donors[x] if r(y)==r(x)} for x in xs}
        can=lambda x,y:r(y) in choices[x]
        hist=permute(xs,can)
        actual=sum(can(x,x) for x in xs)
        denom=sum(hist.values())
        assert denom==factorial(len(xs))
        avg=Fraction(sum(k*v for k,v in hist.items()),denom)
        projected=success=unique=0
        for x in xs:
            # The vote of a training graph is at most one per donor onset.
            votes=Counter(o for a in xs if a!=x for o in {P[y][0] for y in right[a]})
            sel=[o for o,n in votes.items() if n==max(votes.values()) and n>=2]
            if len(sel)!=1:sel=[]
            subset={r(y) for y in donors[x] if P[y][0] in sel}
            projected+=bool(sel)
            success+=r(x) in subset
            unique+=len(choices[x])==1 and can(x,x)
            out['tails'].append([x,h,Z[x][2:],L[x],len(choices[x]),cat(right[x]),int(can(x,x)),
                                 ''.join(sel),len(subset),int(r(x) in subset)])
        for k,v in sorted(hist.items()):out['tail_permutation'].append([h,k,v])
        out['family_test'].append([h,len(chars),len(xs),actual,unique,str(avg),
                                   sum(v for k,v in hist.items() if k>=actual),denom,projected,success])

def build(base):
    Z,R,L,words,E=inputs(base)
    G=json.load(gzip.open(base/'entries.json.gz'))
    assert G['systems'][:2]==['li_fanwen','gong_huangcheng']
    lines=(base/'unicode.txt').read_bytes()
    assert sha256(lines).hexdigest()=='ae440bd9bba89b2610cfe6b498ac462d2763dd32bfead8ac30d32988b5b67a27'
    source={chr(int(a[2:],16)):b for a,t,b in csv.reader((s for s in lines.decode('utf8').splitlines()
            if '\tkTGT_MergedSrc\t' in s),delimiter='\t') if t=='kTGT_MergedSrc'}
    out={k:[] for k in FILES}
    second={a[0]:a[7][1].replace('ˑ','ꞏ') for a in G['rows']}
    P={x:split(L.get(x,'')) for x in VALID}
    P2={x:split(second.get(x,'')) for x in VALID}
    rh={}
    cuts=defaultdict(set)
    reverse=defaultdict(set)
    for x in sorted(VALID):
        a={(r[22],r[23]) for r in R[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(a)==1:rh[x]=next(iter(a))
    for x,rows in R.items():
        for row in rows:
            for i in (27,35,37):
                u,v=row[i:i+2]
                loc=row[21] if i==27 else row[33]+('甲' if i==35 else '乙')
                if x in VALID and u in VALID and v in VALID and len({x,u,v})==3:
                    cuts[x].add((loc,u,v))
                # A head can be a speller even if the other speller is unavailable.
                if u in D:reverse[u].add(('上',x,v,loc))
                if v in D:reverse[v].add(('下',x,u,loc))
    Q={x for x in VALID if any(r[21]=='QY' for r in R[x])}
    def usable(m):
        return {x for x in rh if m[x][0] and m[x][1][-1]==rh[x][1]}
    good=usable(P)
    both=good&usable(P2)
    bank=good-Q-B
    assert len(good)==5680 and len(bank)==5324
    for name,model,scope in [('李',P,good),('交集李',P,both),('交集龚',P2,both)]:
        boxes(Z,model,scope,rh,name,out,Q)
    family_test(Z,P,L,rh,bank,out)
    more=defaultdict(set)
    def put(x,tag,u,v,h,k,loc,model=None):
        assert len({x,u,v})==3 and h+k==Z[x]
        reads=[''.join(model[y]) for y in (x,u,v)] if model else ['']*3
        more[x].add((tag,u,v,h,k,Z[u],Z[v],*reads,loc))
    # Independent check: do not use the target ending or tone in retrieval.
    # Outside QY, U+18D16 is West's proposed reading, not an observed answer.
    for x in sorted(Q|{chr(0x18d16)}):
        external=x not in Q
        r,s=('t','jwị1') if external else P[x]
        for i in range(1,len(Z[x])-1):
            h,k=Z[x][:i],Z[x][i:]
            us={y for y in bank if Z[y].startswith(h) and P[y][0]==r}
            vs={y for y in good-Q if P[y][0]!=r and len(Z[y])==len(k)+1 and k not in Z[y]
                and interior(k,Z[y]) and any(x not in (u,v) for loc,u,v in cuts[y])}
            if us and vs:
                ok={y for y in vs if rh[y]==(('70','1') if external else rh[x])}
                out['middle_test'].append([x,h,k,r,cat(us),cat(vs),cat(ok),cat(y for y in ok if P[y][1]==s)])
    # Test every possible ordered subsequence, including inner omissions.
    def subseq(p,z):
        it=iter(z)
        return all(c in it for c in p)
    for x in D:
        for loc,u,v in cuts[x]:
            for i in range(1,len(Z[x])):
                assert not (subseq(Z[x][:i],Z[u]) and subseq(Z[x][i:],Z[v])),(x,loc)
    # Change one comparison method at a time. No mixing of readings within a triple.
    starts=defaultdict(set)
    lower=defaultdict(set)
    for y in bank&both:
        z=Z[y]
        for j in range(1,len(z)+1):
            starts[z[:j],P2[y][0]].add(y)
            for i in range(j):lower[z[i:j],P2[y][1],rh[y]].add(y)
    for x in D&both:
        r,s=P2[x]
        for j in range(1,len(Z[x])):
            h,k=Z[x][:j],Z[x][j:]
            for u in starts[h,r]:
                if P2[u][1]!=s:
                    for v in lower[k,s,rh[x]]:
                        if P2[v][0]!=r:
                            put(x,'龚栏',u,v,h,k,'韵调 '+ '/'.join(rh[x]),P2)
    # Both donors have their own attested spelling, independent of the proposed target.
    for x in D&good:
        r,s=P[x]
        for j in range(1,len(Z[x])-1):
            h,k=Z[x][:j],Z[x][j:]
            for v in good-Q-{x}:
                if P[v][0]==r or rh[v]!=rh[x] or len(Z[v])!=len(k)+1 or k in Z[v]:continue
                if not interior(k,Z[v]):continue
                def ext(y):return sorted(l for l,a,b in cuts[y] if x not in (a,b))
                if not ext(v):continue
                for u in bank:
                    if not Z[u].startswith(h) or P[u][0]!=r or P[u][1]==s or not ext(u):continue
                    tag='省中一件' if P[v][1]==s else '省中仅同韵调'
                    put(x,tag,u,v,h,k,ext(u)[0]+' / '+ext(v)[0],P)
    # Collect every local mention, without silently turning a concordance into a quotation.
    mentions=defaultdict(set)
    for key,row in sorted(E.items()):
        s=row['text']
        for x in set(s)&RARE:
            mentions[x].add(row['work']+' '+row['location']+' '+key.removeprefix('text_'))
        if row['work'] not in ('同音','文海宝韵'):continue
        for x in (set(s)&D):
            pool=(set(s)&VALID)-{x}-STOP2
            for j in range(1,len(Z[x])):
                h,k=Z[x][:j],Z[x][j:]
                for u in pool:
                    for v in pool-{u}:
                        if (h in Z[u] and k not in Z[v] and interior(k,Z[v])) or (
                            k in Z[v] and h not in Z[u] and interior(h,Z[u])):
                            put(x,'同条省中',u,v,h,k,row['location'])
    index=defaultdict(list)
    near=defaultdict(set)
    for i,row in enumerate(words,1):
        s=row['word']
        if len(s)!=2 or not set(s)<=VALID or s[0]==s[1]:continue
        a,b=s
        index[a,b].append(i)
        near[0,a].add(b)
        near[1,b].add(a)
    for x in sorted(D):
        changes=set()
        for i in (0,1):
            for t in sorted(near[i,x]):
                for y in sorted(near[1-i,t]-{x}):
                    if min(len(Z[x]),len(Z[y]))<2 or not one_swap(Z[x],Z[y]):continue
                    def where(c):
                        return ','.join(map(str,index[c,t] if not i else index[t,c]))
                    out['frames'].append([x,y,t,'前' if not i else '后',where(x),where(y),Z[x],Z[y]])
                    changes.add(y)
        for row in sorted(more[x]):out['fourth_pairs'].append([x,*row])
        for row in sorted(reverse[x]):out['fourth_reverse'].append([x,*row])
        freq=Counter(r[0] for r in reverse[x])
        typ='少' if x in RARE else '难' if x in HARD else '旧' if x in H else '余'
        out['fourth'].append([x,typ,Z[x],source.get(x,''),len(cuts[x]),int(x in good),
            '、'.join(sorted({t[0] for t in more[x]})),cat(changes),freq['上'],freq['下']])
        if x in RARE:
            def col(i):return '、'.join(sorted({r[i] for r in R[x] if r[i]}))
            def shorter(a,b):return len(a)+1==len(b) and any(a==b[:i]+b[i+1:] for i in range(len(b)))
            z=Z[x]
            out['rare_index'].append([x,f'U+{ord(x):05X}',source[x],col(12),col(16),col(30),
                '/'.join(sorted(mentions[x])),z,cat(y for y in VALID if one_swap(z,Z[y])),
                cat(y for y in VALID if shorter(Z[y],z)),cat(y for y in VALID if shorter(z,Z[y]))])
    for row in read("basis"):
        x,h=row["代表字"],row["所取"]
        if x=="𘜉":  # Table 7: whole-form narrowing, not an IDS segment of the donor.
            assert h=="𘪎" and all(h in Z[y] for y in row["参看字"])
        else:assert h in Z[x]
    return out

def verify():
    assert (len(D),len(D&H),len(HARD),len(RARE))==(304,130,120,45)
    assert RARE<=HARD<=D
    notes=read('rare_notes')
    assert len(notes)==45 and {r['字'] for r in notes if r['考按']}==RARE
    summary={r['字']:r for r in read('fourth')}
    assert summary.keys()==D and {r['字'] for r in read('rare_index')}==RARE
    a=defaultdict(set)
    b=defaultdict(set)
    for r in read('fourth_pairs'):
        x=r['字']
        assert r['前段']+r['后段']==summary[x]['构件序']
        assert len({x,r['前字'],r['后字']})==3
        for k in ('前','后'):
            p,z=r[k+'段'],r[k+'字原序']
            assert p in z or interior(p,z)
        a[x].add(r['途径'])
    for r in read('frames'):
        assert one_swap(r['本序'],r['对序'])
        b[r['字']].add(r['对字'])
    for x,r in summary.items():
        assert r['取件途径']=='、'.join(sorted(a.get(x,set())))
        assert r['同位换件对字']==cat(b.get(x,set()))
    for group in (D,D&H,HARD,RARE):
        print(len(group),'两字式、另有同位换件、其余',len(group&a.keys()),len(group&b.keys()-a.keys()),len(group-a.keys()-b.keys()))
    assert len(a)==10 and len(set(b)-a.keys())==21 and len(a.keys()&RARE)==5
    assert len(read('fourth_pairs'))==32 and sum(int(v['有本切'])>0 for v in summary.values())==173
    assert len(read('middle_test'))==5
    for r in read('family_test'):
        h=r['首段']
        hist={int(v['命中数']):int(v['分配数']) for v in read('tail_permutation') if v['首段']==h}
        assert sum(hist.values())==int(r['全分配数'])==factorial(int(r['有末段']))
        assert sum(n for k,n in hist.items() if k>=int(r['余音命中']))==int(r['不低于实得分配数'])
        assert sum(int(q['余音命中']) for q in read('tails') if q['首段']==h)==int(r['余音命中'])
    assert [(int(r['实得']),Fraction(r['分层期望'])) for r in read('square_control') if r['固定首件']=='1']==[(3,Fraction(11813,56430)),(1,Fraction(1,108))]
    for r in read('square_counts'):
        s=[q for q in read('squares') if q['音表']==r['音表']]
        assert sum(int(q['严合']) for q in s)==int(r['声韵俱合'])
    print('逐表核验通过')

def main():
    if not __debug__:raise RuntimeError('请关闭 -O')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path)
    ap.add_argument('--write',action='store_true')
    args=ap.parse_args()
    if args.write and not args.inputs:ap.error('specify --inputs')
    if args.inputs:
        for name,rows in build(args.inputs).items():
            path=DIR/(name+'.tsv')
            buf=io.StringIO()
            writer=csv.writer(buf,delimiter='\t',lineterminator='\n')
            writer.writerow(FILES[name].split())
            writer.writerows(rows)
            if args.write:path.write_text(buf.getvalue(),encoding='utf8',newline='\n')
            if path.read_text('utf8')!=buf.getvalue():raise ValueError('Mismatch '+name)
    verify()
if __name__=='__main__':
    main()
