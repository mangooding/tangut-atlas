"""Check variant parallels and false matches for v1.5.0's 32 least-attested heads.

From the project root, run python scripts/few.py --inputs ../.tangut
--variants ../.tangut/few11var.html [--write]. Source of that HTML file:
https://www.babelstone.co.uk/Fonts/Tangut_Variants.html
The F numbers in the output are font-specific PUA labels, not headword codes.
"""
import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from html import unescape
from io import StringIO
from itertools import permutations
from pathlib import Path
import re

from extend import DIR, VALID, read, split
from revisit import inputs

DIGEST = 'e7e3a85c1381d0748e134846e6f7ed1c8c8a6dfe703e7beba891400f29503916'
PENDING = {r['字']:r for r in read('sixth') if not r['取件途径']}
FEW = {x for x,r in PENDING.items() if r['分组']=='少'}


def difference(a,b):
    """Remove the longest common prefix, then the longest common suffix."""
    i = 0
    while i < min(len(a),len(b)) and a[i]==b[i]:
        i += 1
    a,b = a[i:],b[i:]
    while a and b and a[-1]==b[-1]:
        a,b = a[:-1],b[:-1]
    return a,b


def variants(file,Z):
    raw = file.read_bytes()
    if sha256(raw).hexdigest()!=DIGEST:
        raise ValueError('Variant table edition differs')
    db = {x:{Z[x]} for x in VALID}
    labels = defaultdict(list)
    for row in re.findall(r'<tr\b.*?</tr>',raw.decode('utf8'),re.S):
        v = unescape(re.sub(r'<[^>]+>',' ',row)).strip().split()
        if len(v)<5 or not re.fullmatch('[A-F0-9]{5}',v[0]) or v[1] not in VALID:
            continue
        h = re.sub('[⿰-⿿]','',v[4])
        if h and all(0x18800<=ord(c)<=0x18aff for c in h):
            db[v[1]].add(h)
            labels[v[1],h].append(v[2])
    alt = defaultdict(dict)
    for x in sorted(db):
        for u,v in permutations(sorted(db[x]),2):
            a,b = difference(u,v)
            if a and b:
                # Keep one reproducible example per head for each ordered difference.
                fa,fb = [','.join(labels.get((x,t),[])) or '本表' for t in (u,v)]
                alt[a,b].setdefault(x, x+'('+fa+'→'+fb+')')
    assert len(labels)==2668 and sum(Z[x]!=h for x,h in labels)==1695
    return db,alt


def fragments(db):
    d = defaultdict(set)
    for x,seqs in db.items():
        for t in seqs:
            for i in range(len(t)):
                for j in range(i+1,len(t)+1):
                    d[t[i:j]].add(x)
    return d


def inspect_shapes(Z,db,words):
    src = fragments(db)
    lex = {r["word"] for r in words if len(r["word"])==2 and len(set(r["word"]))==2}
    reciprocal = {w for w in lex if w[::-1] in lex}
    rows = []
    for x in sorted(FEW):
        n = 0
        swaps,paired = set(),set()
        for t in sorted(db[x]):
            for i in range(1,len(t)):
                a,b = t[:i],t[i:]
                f,g = src[a]-{x},src[b]-{x}
                n += len(f)*len(g)-len(f&g)
                paired.update(w for w in reciprocal if w[0] in f and w[1] in g)
                swaps.update(y for y in f&g if b+a in db[y])
        z = Z[x]
        rows.append([x,z,' '.join(sorted(db[x]-{z})),len(src[z[0]]),len(src[z[1:]]),
                     len(src[z[:-1]]),len(src[z[-1]]),n,''.join(sorted(swaps)),' '.join(sorted(paired))])
    assert [(r[0],r[-2]) for r in rows if r[-2]]==[('𗧄','𗒂')]
    assert [(r[0],r[-1]) for r in rows if r[-1]]==[('𘓴','𘉐𘕋')]
    return rows


def sound_test(Z,R,L,alt):
    p = {x:split(L.get(x,'')) for x in VALID}
    rh = {x:{(r[22],r[23]) for r in R[x] if r[22].isdecimal() and r[23] in ('1','2')}
          for x in VALID}
    good = {x for x in VALID if p[x][0] and len(rh[x])==1 and
            p[x][1][-1]==next(iter(rh[x]))[1]}
    src = fragments({x:[Z[x]] for x in good})

    def propose(x,y):
        # The neighbor and target are both forbidden as donors. Do not add donor
        # variants here. The variant parallels belong to the separate shape test.
        out = []
        if y in good:
            for i in range(1,len(Z[x])):
                h,t = Z[x][:i],Z[x][i:]
                on,tail = p[y]
                f = sorted(u for u in src[h]-{x,y} if p[u][0]==on and p[u][1]!=tail)
                b = sorted(u for u in src[t]-{x,y} if p[u][1]==tail and p[u][0]!=on and rh[y]==rh[u])
                if f and b:
                    out.append(h+'+'+t+'='+''.join(f)+'/'+''.join(b))
        return '|'.join(out)

    def compare(name,X,Y):
        counts = Counter()
        rows = []
        first,last = defaultdict(set),defaultdict(set)
        for y in Y:
            first[Z[y][0]].add(y)
            last[Z[y][-1]].add(y)
        for x in sorted(X):
            for y in sorted(first[Z[x][0]]|last[Z[x][-1]]):
                if x==y or (x in Y and y in X and x>y):
                    continue
                a,b = difference(Z[x],Z[y])
                if not a or not b:
                    continue
                counts['pairs'] += 1
                evidence = [v for k,v in alt.get((a,b),{}).items() if k not in (x,y)]
                if not evidence:
                    continue
                counts['hit'] += 1
                same = x in good and y in good and p[x]==p[y] and rh[x]==rh[y]
                if x in good and y in good:
                    counts['known'] += 1
                    counts['initial'] += int(p[x][0]==p[y][0])
                    counts['same'] += int(same)
                for u,v in ((x,y),(y,x)):
                    if u not in X or v not in good:
                        continue
                    counts['directions'] += 1
                    if propose(u,v):
                        counts['formed'] += 1
                        counts['confirmed'] += int(same)
                if X==FEW:
                    rows.append([x,y,Z[x],Z[y],a,b,len(evidence),' '.join(evidence),
                                 L.get(y,''),propose(x,y)])
        summary = [name,len(X),len(Y)] + [counts[k] for k in
                   'pairs hit known initial same directions formed confirmed'.split()]
        return rows,summary

    rows,s1 = compare('少证',FEW,VALID)
    _,s2 = compare('余字',PENDING,VALID)
    _,s3 = compare('有音对照',good,good)
    assert s3[-3:]==[1650,425,14] and s1[-3:]==[12,4,0]
    assert propose('𗵻','𗄅')
    return rows,[s1,s2,s3]


def table(name,header,rows,write):
    buf = StringIO()
    w = csv.writer(buf,delimiter='\t',lineterminator='\n')
    w.writerow(header.split())
    w.writerows(rows)
    path = DIR/(name+'.tsv')
    if write:
        path.write_bytes(buf.getvalue().encode('utf8'))
    elif path.read_text('utf-8-sig')!=buf.getvalue():
        raise ValueError('Mismatch in '+name)
    print(name,len(rows))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--variants',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    assert len(PENDING)==239 and len(FEW)==32
    Z,R,L,words,_ = inputs(args.inputs)
    db,alt = variants(args.variants,Z)
    forms = inspect_shapes(Z,db,words)
    examples,stats = sound_test(Z,R,L,alt)
    table('few_forms','字 本序 异序 首件见字 去首见字 去末见字 末件见字 双来源组合数 两段倒置字 正反均见供字词',forms,args.write)
    table('few_exchange','字 邻字 本序 邻序 本差段 邻差段 另见字数 同差异写举证 邻字李音 可合邻音前后字',examples,args.write)
    table('few_check','检查 本组 对照组 形对 差段重见 两字有音 同声母 同音韵调 可试方向 可合邻音方向 其中实合方向',stats,args.write)
    notes = list(read('few_notes'))
    assert len(notes)==32 and {r['字'] for r in notes}==FEW
    for r in notes:
        x,u,v,a,b = (r[k] for k in '字 前字 后字 前段 后段'.split())
        if u or v or a or b:
            assert u and v and a and b and len({x,u,v})==3 and a+b==Z[x]
            assert any(a in h for h in db[u]) and any(b in h for h in db[v])
    for n,w in [(13730,'𘉐𘕋'),(16197,'𘕋𘉐'),(11836,'𗿅𗒂'),(11840,'𗿅𗼏')]:
        assert words[n-1]['word']==w


if __name__=='__main__':
    main()
