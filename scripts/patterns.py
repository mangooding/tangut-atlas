"""Compare common cores, paired words, and all 283 residual graphs."""
import argparse
import csv
import gzip
import io
import json
import math
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from extend import B, DIR, VALID, read, split
from matrix import HARD, RARE, FAMILIES
from revisit import inputs
from bridges import partition

A = {r['字'] for r in read('fifth') if not r['途径']}
H, U = A & HARD, A & RARE
NAMES = {
    'sixth':'字 分组 原构件序 李栏 龚栏 本切数 可拼方案 顺取声 顺取韵 顺合方案 逆取声 逆取韵 逆合方案 倒词数 考订 取件途径 说明',
    'flips':'字 词序 原词 汉译 取前 取后 前段 后段 校记',
    'crossings':'音栏 例组 左增甲 右增甲 左增乙 右增乙 甲声 乙声 同形对 甲声符合 两声符合 全合 甲一 乙一 甲二 乙二 共段一 共段二 韵调一 韵调二 甲一音 乙一音 甲二音 乙二音',
    'conditional':'音栏 排列 可试 实得 同余音组期望 再分借音括号期望 合例',
    'trios':'音栏 甲列 乙列 甲韵调 乙韵调 甲列声母 乙列声母 QY数',
    'sweep':'音栏 字数 异声对 一对 二对 三对 四字组',
    'paired_words':'短词 长词 所加 短词序 长词序 短词译 长词译 李栏 龚栏 三宅栏 李判 龚判 三宅判',
    'roots':'字 首段 本余段 位置 对读 甲李 乙李 李合 甲三宅 乙三宅 三宅合 综合韵调相同',
    'least':'字 构件序 去末余段见字数 去首余段见字数 等长一换 词序顺 词序倒 结论 新证 定位 限度 取件途径',
    'adjacent':'字 前字 后字 前段 后段 前位 后位 同切 本音 两源音',
}
# Status of an identification is distinct from evidence of a derivation.
CASES = {
    '𘐭':('文献所载','字书取件','N5305 页134 第120条引《文海》1.56.231。取𘐞左𘦳与𗜈右。依另一结构式，后段可作𘡩𘠁𘢷，省中一𘢷。'),
    '𘖲':('文献所载','异写倒词','N5305 页144 第130b条据《掌中珠》等判为𘖨的异写。改首为𘨞，倒取词序9871。异写有据，取件待证。'),
    '𗺸':('一端有据','','N5305 页95。右件𘦼可指至𘙆，左件来历未明。'),
    '𗄇':('比形待证','异形试比','若与𗄌为异写，可试𗄐取𘠊𘡃、𗆋取𘦺省一笔作𘤾。未据此补音。'),
    '𘂵':('比形待证','同切邻字','取相邻𘂴首𘤩、𘈱末𘡋𘠳。二者同切，也须考虑传抄或收字相混。'),
    '𘀻':('词例待证','倒词互参','词序7444成长。取𗨄的𘫾、𗧬的𘣚𘢌。本字另见7278长大。'),
    '𘇎':('词例待证','倒词互参','词序13286设置。取𘇏的𘥈、𘇡的𘦜。本字另见15397镇压。'),
    '𘈿':('词例待证','倒词互参','词序11326营垒，取𘉂的𘥳、𗼸的𘤆。两字换序见13605。楼与营垒仅义类相近。'),
}


def grids(out, label, g, m, z, rh):
    # All offsets are allowed, including zero on either side.
    tails = defaultdict(list)
    for x in sorted(g):
        tails[m[x][1], rh[x]].append(x)
    pairs = defaultdict(set)
    total = 0
    for xs in tails.values():
        for x,y in combinations(xs, 2):
            if m[x][0] == m[y][0]:
                continue
            total += 1
            if m[x][0] > m[y][0]:
                x,y = y,x
            a,b = z[x],z[y]
            for i in range(len(a)):
                for j in range(i+1,len(a)+1):
                    s = a[i:j]
                    for k in range(len(b)-len(s)+1):
                        if b[k:k+len(s)] == s:
                            pairs[a[:i],a[j:],b[:k],b[k+len(s):],m[x][0],m[y][0]].add((s,x,y))
    cnt = Counter(map(len,pairs.values()))
    boxes = {}
    for key, rows in sorted(pairs.items(),key=lambda p:(sum(map(len,p[0][:4])),p[0])):
        for (s,x,y),(t,u,v) in combinations(sorted(rows),2):
            if s==t or (m[x][1],rh[x])==(m[u][1],rh[u]):
                continue
            boxes.setdefault(''.join(sorted(x+y+u+v)),(key,s,x,y,t,u,v))
    for box,(key,s,x,y,t,u,v) in sorted(boxes.items()):
        a,b,c,d,e,f = key
        seek = defaultdict(list)
        for i in g:
            seek[z[i]].append(i)
        opts = set()
        for i in g:
            p = z[i]
            if len(p)>len(a+b) and p.startswith(a) and p.endswith(b):
                opts.update((i,j) for j in seek[c+p[len(a):len(p)-len(b)]+d] if j!=i)
        one = {(i,j) for i,j in opts if m[i][0]==e}
        two = {(i,j) for i,j in one if m[j][0]==f}
        hit = {(i,j) for i,j in two if m[i][1]==m[j][1] and rh[i]==rh[j]}
        assert {(x,y),(u,v)} <= hit
        out['crossings'].append([label,box,*key,*map(len,(opts,one,two,hit)),x,y,u,v,s,t,
                                 '/'.join(rh[x]),'/'.join(rh[u]),*(''.join(m[i]) for i in x+y+u+v)])
    out['sweep'].append([label,len(g),total,cnt[1],cnt[2],cnt[3],len(boxes)])


def conditional(out, label, g, m, z, rh, Q, marked):
    # Compute an exact mean under independent permutations of onsets per tail.
    from fractions import Fraction
    def group(x):
        return m[x][1], rh[x]
    tails = defaultdict(list)
    for x in sorted(g):
        tails[group(x)].append(x)
    freq = {k:Counter(m[x][0] for x in xs) for k,xs in tails.items()}
    strata = defaultdict(Counter)
    for x in g:
        strata[group(x),x in marked][m[x][0]] += 1

    def restricted(cols):
        groups = [[(group(x),x in marked) for x in col] for col in cols]
        n = len(groups[0])
        weights = []
        for cells in zip(*groups):
            fs = [strata[k] for k in cells]
            keys = set.intersection(*(set(f) for f in fs))
            weights.append({k:math.prod(f[k] for f in fs) for k in keys})
        denom = 1
        for cell,count in Counter(k for c in groups for k in c).items():
            size = strata[cell].total()
            for j in range(count):
                denom *= size-j
        def dot(a,b):
            return sum(v*b.get(k,0) for k,v in a.items())
        a,b = weights[:2]
        ab = dot(a,b)
        sa,sb = sum(a.values()),sum(b.values())
        if n==2:
            return Fraction(sa*sb-ab,denom)
        c = weights[2]
        sc = sum(c.values())
        abc = sum(v*b.get(k,0)*c.get(k,0) for k,v in a.items())
        return Fraction(sa*sb*sc-ab*sc-dot(a,c)*sb-dot(b,c)*sa+2*abc,denom)

    joins = defaultdict(set)
    for xs in tails.values():
        for x,y in combinations(xs,2):
            for i in range(len(z[x])):
                for j in range(i+1,len(z[x])+1):
                    s = z[x][i:j]
                    for k in range(len(z[y])-len(s)+1):
                        if z[y][k:k+len(s)]!=s:
                            continue
                        a,b = (z[x][:i],z[x][j:]),(z[y][:k],z[y][k+len(s):])
                        if a!=b:
                            key,edge = ((a,b),(x,y)) if a<b else ((b,a),(y,x))
                            joins[key].add((s,*edge))
    paths = set()
    swap = defaultdict(set)
    for (a,b),edges in joins.items():
        for (s,x,y),(t,u,v) in combinations(sorted(edges),2):
            if group(x)==group(u) or s==t:
                continue
            swap[s,t,group(x),group(u)].update([(a,x,u),(b,y,v)])
            paths.add(min(x+y+u+v,y+x+v+u,u+v+x+y,v+u+y+x))
    mean = Fraction()
    hit = []
    for x,y,u,v in sorted(paths):
        a,b = group(x),group(u)
        f,h = freq[a],freq[b]
        w = [f[i]*h[i] for i in f.keys() & h.keys()]
        n,l = len(tails[a]),len(tails[b])
        mean += Fraction(sum(w)**2 - sum(t*t for t in w), n*(n-1)*l*(l-1))
        if m[x][0]==m[u][0] and m[y][0]==m[v][0] and m[x][0]!=m[y][0]:
            hit.append(x+y+u+v)
    out['conditional'].append([label,'二行二列',len(paths),len(hit),f'{float(mean):.8f}','',' '.join(hit)])
    # Each distinct pair of tails is a bipartite matching problem.
    # A common core s in one column becomes t in another at each of three contexts.
    for dim,sets in [('二行三列',joins),('三行二列',swap)]:
        large = set()
        for edges in sets.values():
            if len(edges)<3:
                continue
            for (a,x,y),(b,u,v),(c,i,j) in combinations(sorted(edges),3):
                if len({a,b,c})<3 or len(set(x+y+u+v+i+j))<6:
                    continue
                if dim=='二行三列' and len({group(x),group(u),group(i)})!=3:
                    continue
                large.add(min(''.join(sorted([x+y,u+v,i+j])),''.join(sorted([y+x,v+u,j+i]))))
        mean = Fraction()
        restricted_mean = Fraction()
        hit = []
        for six in sorted(large):
            seq = [six[0::2],six[1::2]]
            if dim=='二行三列':
                seq = list(zip(*seq))
            if dim=="三行二列":
                out["trios"].append([label,*seq,"/".join(rh[seq[0][0]]),"/".join(rh[seq[1][0]]),*(" ".join(m[x][0] for x in r) for r in seq),sum(x in Q for x in six)])
            restricted_mean += restricted(seq)
            fs = [freq[group(r[0])] for r in seq]
            n = len(seq[0])
            denom = 1
            for r in seq:
                size = len(tails[group(r[0])])
                for j in range(n):
                    denom *= size-j
            weights = [math.prod(f[q] for f in fs) for q in set.intersection(*(set(f) for f in fs))]
            s = sum(weights)
            r2 = sum(w*w for w in weights)
            num = s*s - r2 if n==2 else s**3 - 3*s*r2 + 2*sum(w**3 for w in weights)
            mean += Fraction(num,denom)
            if len(set(tuple(m[x][0] for x in r) for r in seq))==1 and len({m[x][0] for x in seq[0]})==n:
                hit.append(''.join(''.join(r) for r in seq))
        out['conditional'].append([label,dim,len(large),len(hit),f'{float(mean):.8f}',f'{float(restricted_mean):.8f}',' '.join(hit)])


def build(base):
    out = {k:[] for k in NAMES}
    Z,R,L,words,_ = inputs(base)
    G = json.load(gzip.open(base/'entries.json.gz'))
    assert G['systems'][0:4]==['li_fanwen','gong_huangcheng','gong_xun_202411','miyake']
    second = {a[0]:a[7][1].replace('ˑ','ꞏ') for a in G['rows']}
    P = {x:split(L.get(x,'')) for x in VALID}
    P2 = {x:split(second.get(x,'')) for x in VALID}
    M = {a[0]:partition(a[7][3],3) for a in G['rows']}
    rh, cuts = {}, defaultdict(set)
    for x in sorted(VALID):
        a = {(r[22],r[23]) for r in R[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(a)==1:
            rh[x] = next(iter(a))
        for r in R[x]:
            for i in (27,35,37):
                u,v = r[i:i+2]
                loc = r[21] if i==27 else r[33]+('甲' if i==35 else '乙')
                if u in VALID and v in VALID and len({x,u,v})==3:
                    cuts[x].add((loc,u,v))
    Q = {x for x in VALID if any(r[21]=='QY' for r in R[x])}
    def usable(m):
        return {x for x in rh if m[x][0] and m[x][1][-1]==rh[x][1]}
    good = usable(P)
    both = good & usable(P2)
    mg = {x for x in good if M.get(x,('',))[0]}
    bank = good-Q-B
    assert (len(good),len(both),len(mg),len(bank))==(5680,5583,5457,5324)
    tin = json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']
    marked = {r['字'] for r in tin if '【' in (r.get('释义') or '')}
    readings = [('李',good,P),('龚',both,P2),('三宅',mg,M)]
    for label,g,m in readings:
        grids(out,label,g,m,Z,rh)
        conditional(out,label,g,m,Z,rh,Q,marked)
    lex = defaultdict(list)
    for i,w in enumerate(words,1):
        if len(w['word'])==2 and set(w['word'])<=VALID:
            lex[w['word']].append(i)
    by = defaultdict(list)
    for x in sorted(VALID):
        by[Z[x]].append(x)
    extra = defaultdict(set)
    for x in VALID:
        for i in range(1,len(Z[x])):
            for y in by[Z[x][i:]]:
                extra[y].add((Z[x][:i],x))
    for w in sorted(lex):
        a,b = w
        if a==b:
            continue
        for h,x in sorted(extra[a]):
            for k,y in sorted(extra[b]):
                if k!=h or x+y not in lex:
                    continue
                four = w+x+y
                row = [w,x+y,h,*('/'.join(map(str,lex[e])) for e in (w,x+y)),
                       *('/'.join(words[i-1]['explanationCN'] for i in lex[e]) for e in (w,x+y))]
                tests = []
                for _,g,m in readings:
                    row.append(' '.join(''.join(m[j]) if j in g else '—' for j in four))
                    if not set(four)<=g:
                        tests.append('缺')
                    elif any((m[i][1],rh[i])!=(m[j][1],rh[j]) for i,j in zip(w,x+y)):
                        tests.append('余音或韵调异')
                    elif m[a]==m[x] and m[b]==m[y]:
                        tests.append('两字同读')
                    elif m[a][0]==m[b][0] and m[x][0]==m[y][0] and rh[a]!=rh[b]:
                        tests.append('两字换声')
                    else:
                        tests.append('余音同')
                out['paired_words'].append(row+tests)
    assert len(lex)==16048
    for h,f in FAMILIES.items():
        for x in f:
            t = Z[x][len(h):]
            assert Z[x].startswith(h)
            ys = [(suffix,y) for suffix in ('','𘢌') for y in by[t+suffix] if t]
            for suffix,y in ys or [('','')]:
                row = [x,h,t,('末加' + suffix if suffix else '全形') if y else '',y]
                for g,m in ((good,P),(mg,M)):
                    row.extend([''.join(m[j]) if j in g else '' for j in (x,y)])
                    row.append(int(m[x][1]==m[y][1] and rh[x]==rh[y]) if {x,y}<=g else '')
                row.append(int(rh[x]==rh[y]) if x in rh and y in rh else '')
                out['roots'].append(row)
    # Consecutive heads in the sorted, numerically located Wenhai sample.
    # Identify the full list before checking availability or matching a pair.
    chain = sorted({(r[21],x) for x in R for r in R[x]
                    if len(r[21].split('.'))==3 and r[21].replace('.','').isdigit()})
    for (p,a),(q,b) in zip(chain,chain[1:]):
        if a==b or {a,b}-good or p.split('.')[:2]!=q.split('.')[:2] or P[a]!=P[b]:
            continue
        common = {u+v for l,u,v in cuts[a] if l==p} & {u+v for l,u,v in cuts[b] if l==q}
        if not common:
            continue
        for x in sorted(A-{a,b}):
            for i in range(1,len(Z[x])):
                h,t = Z[x][:i],Z[x][i:]
                if Z[a].startswith(h) and Z[b].endswith(t):
                    out['adjacent'].append([x,a,b,h,t,p,q,' '.join(sorted(common)),L.get(x,''),L[a]])
    # Use original segmentation for the bank, a separate corrected layer for flips.
    idx = defaultdict(set)
    for u in bank:
        for i in range(len(Z[u])):
            for j in range(i+1,len(Z[u])+1):
                idx[Z[u][i:j]].add(u)
    z = dict(Z)
    assert z['𘖲']=='𘨝𘠨𘢥𘠢'
    z['𘖲'] = '𘨞𘠨𘢥𘠢'
    assert Z['𘐭']=='𘦳𘠁𘡩𘢷' and Z['𘐞'][0]+Z['𗜈'][0]+Z['𗜈'][2:]=='𘦳𘡩𘠁𘢷'
    assert Z['𗄌']==Z['𗄐'][:2]+Z['𗆋'][-1] and Z['𗄇']==Z['𗄌'][:-1]+'𘤾'
    paths = defaultdict(set)
    for table in ('links','traces'):
        for r in read(table):
            paths[r['字']].add(r['途径'])
    for x in sorted(A):
        form = 0
        counts = [0]*6
        for i in range(1,len(Z[x])):
            a,b = idx[Z[x][:i]],idx[Z[x][i:]]
            form += len(a)*len(b)-len(a & b)
            if x not in good:
                continue
            for off,t,w in [(0,a,b),(3,b,a)]:
                n = sum(P[u][0]==P[x][0] and P[u][1]!=P[x][1] for u in t)
                m = sum(P[u][0]!=P[x][0] and P[u][1]==P[x][1] and rh[u]==rh[x] for u in w)
                counts[off] += n
                counts[off+1] += m
                counts[off+2] += n*m
        found = set()
        for i in range(1,len(z[x])):
            h,t = z[x][:i],z[x][i:]
            for (a,b),nums in lex.items():
                if a!=b and x not in (a,b) and h in z[b] and t in z[a]:
                    for j in nums:
                        found.add(j)
                        out['flips'].append([x,j,a+b,words[j-1]['explanationCN'],b,a,h,t,
                                             '校首件' if '𘖲' in x+a+b else ''])
        kind,meth,note = CASES.get(x,('','',''))
        if meth:
            paths[x].add(meth)
        if not kind:
            kind = '取件待证' if paths[x] else '未立案'
        row = [x,'少' if x in U else '难' if x in H else '余',Z[x],
               L[x] if x in good else '',second[x] if x in both else '',len(cuts[x]),form]
        out['sixth'].append(row+(counts if x in good else ['']*6)+
                            [len(found),kind,'、'.join(sorted(paths[x])),note])
    notes = {r['字']:r for r in read('rare_followup')}
    assert notes.keys()==U
    for x in sorted(U):
        near = ''.join(y for y in sorted(VALID) if len(Z[x])==len(Z[y]) and
                       sum(a!=b for a,b in zip(Z[x],Z[y]))==1)
        terms = [' '.join(map(str,sorted({int(r['词序']) for r in ts if r['字']==x})))
                 for ts in [read('lexical_trials'),(dict(zip(NAMES['flips'].split(),v)) for v in out['flips'])]]
        out['least'].append([x,Z[x],*(sum(h in Z[y] for y in VALID) for h in (Z[x][:-1],Z[x][1:])),
                             near,*terms,*(notes[x][k] for k in ['结论','新证','定位','限度']),'、'.join(sorted(paths[x]))])
    return out


def verify():
    rows = read('sixth')
    assert {r['字'] for r in rows}==A and len(rows)==283
    def count(k):
        s = {r['字'] for r in rows if r[k] not in ('','0')}
        return (len(s),len(s&H),len(s&U))
    for k in NAMES:
        print(k,len(read(k)))
    for k in '李栏 龚栏 本切数 可拼方案 顺取声 顺取韵 顺合方案 逆取声 逆取韵 逆合方案 倒词数 取件途径'.split():
        print(k,count(k))
    assert count('李栏')==(235,67,1) and count('本切数')==(164,0,0)
    assert count('可拼方案')==(224,83,27) and count('顺合方案')==(1,0,0)
    assert {r['字'] for r in read('roots')}==set(''.join(FAMILIES.values()))
    assert {r['字'] for r in read('least')}==U and len(read('least'))==38
    assert count('取件途径')==(44,12,6)
    assert set(CASES)<=A
    assert any(r['字']=='𘂵' and r['前字']+r['后字']=='𘂴𘈱' for r in read('adjacent'))
    assert any(r['字']=='𘖲' and r['词序']=='9871' for r in read('flips'))
    assert {r['短词'] for r in read('paired_words') if r['龚判']=='两字换声'}=={'𘆗𘚢'}
    for r in read('conditional'):
        assert len(r['合例'].split())==int(r['实得'])
        if r['排列']=='三行二列':
            cols = [v for v in read('trios') if v['音栏']==r['音栏']]
            assert len(cols)==int(r['可试'])
            assert sum(v['甲列声母']==v['乙列声母'] and len(set(v['甲列声母'].split()))==3 for v in cols)==int(r['实得'])
    boxes = read('crossings')
    for r in read('sweep'):
        sel = [v for v in boxes if v['音栏']==r['音栏']]
        assert len(sel)==int(r['四字组'])==len({v['例组'] for v in sel})
    for r in boxes:
        assert int(r['同形对'])>=int(r['甲声符合'])>=int(r['两声符合'])>=int(r['全合'])>=2
    for r in rows:
        ls = [v for v in read('flips') if v['字']==r['字']]
        assert len({v['词序'] for v in ls})==int(r['倒词数'])
        assert all(v['前段']+v['后段']==('𘨞𘠨𘢥𘠢' if r['字']=='𘖲' else r['原构件序']) for v in ls)
    print('三栏与逐字表核验通过')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path)
    ap.add_argument('--write',action='store_true')
    a = ap.parse_args()
    if not __debug__:
        raise RuntimeError('Run without -O')
    if a.write and not a.inputs:
        ap.error('specify --inputs')
    if a.inputs:
        for name,rows in build(a.inputs).items():
            buf = io.StringIO()
            w = csv.writer(buf,delimiter='\t',lineterminator='\n')
            w.writerow(NAMES[name].split())
            w.writerows(rows)
            path = DIR/(name+'.tsv')
            if a.write:
                path.write_text(buf.getvalue(),encoding='utf8',newline='\n')
            if path.read_text('utf8')!=buf.getvalue():
                raise ValueError('Mismatch '+name)
    verify()


if __name__=='__main__':
    main()
