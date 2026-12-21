"""连续笔画串的探索性复核。Python 3.10+，复用旧版韵表、释文、构件和校记。
无参核对公开表。--inputs ../.tangut 重算并比较，加 --write 写表。
"""
import argparse
from collections import defaultdict
import csv
from fractions import Fraction
import io
import json
from pathlib import Path
from extend import B, DIR, VALID, read, split
from revisit import inputs, STOP2

# N4522 https://www.unicode.org/wg2/docs/n4522.pdf
# 字、LFW、PDF页、提案字位（不可当作今码）、笔画码。逐项复核入表字及供字。
WITNESS = """𗇒 L3841 98 171D2 DACCQOBAEAA
𗇗 L3838 98 171D7 DACCQOBAEAAMC
𗋛 L3080 125 172C9 OGCCCQBEAAA
𗋫 L3074 126 172D9 OGGABBBEAAA
𗋽 L3058 128 172EB OGGABBAABCCQ
𗋿 L3042 129 172ED OGGABBCCQCCQ
𗎐 L4043 144 1737D ABOOCCBGCQ
𗒿 L4845 176 174AE DCADCKBBABEAA
𗓭 L4824 181 174DC DCADCKBBDCBCCQ
𗘔 L1169 212 1760E HABEAMAAAA
𗘞 L0480 213 17618 HBBCCCQB
𗘟 L1080 213 17619 HBBCCQCQ
𗙤 L1123 221 1765E AABBGABBDCBAAB
𗥉 L2747 299 17943 CCCQABEAAMC
𗦁 L2516 305 1797B CCCQOCCBGCQ
𗮲 L5103 364 17BAC DCBFABGQBEA
𗮳 L5102 364 17BAD DCBFACCQCCQ
𗲗 L1554 389 17C98 GABBDCBBBBFAAA
𗵒 L0152 408 17D52 AABBBKDBBBCCQH
𗹠 L2716 437 17E60 BAAABDCJCMC
𗹩 L2571 438 17E69 BAAABDCJCDACCQ
𗼃 L2544 455 17F03 CCCQB
𗾁 L6035 468 17F81 CCCQDGABBABEAA
𗾂 L2599 468 17F82 CCCQDGABBEACCQ
𘋎 L3942 556 182C8 DACCQOABBBCQBFA
𘋪 L5182 558 182E4 DCACCQBBFAAA
𘒆 L1061 602 18487 GABBBADCBCCQ
𘔣 L0915 618 18522 ACCQCQBEAMAAAA
𘘏 L0622 643 18610 EAMAAAAOCCBGCQ
𘜯 L4214 674 18731 ABBBCQBFA
𘞑 L1841 684 18792 AABBBKDBBBDCBAAB
𘞮 L5743 687 187AF DCGABBBAABDCJC
𘟞 L5037 693 187DF DCGABBBDCBOE
𘟤 L0487 694 187E5 GABBDCBBEABFCCCQ
𘟫 L5205 694 187EC DCGABBBCCQAABCCQAMC"""
W = {x: (l, p, i, k) for x, l, p, i, k in (r.split() for r in WITNESS.splitlines())}
T = {r['字']: r['分层'] for r in read('fifth') if not r['途径']}
H = {x for x in T if T[x] in ('难', '少')}
Q = {x for x in T if T[x]=='少'}
HEAD = {
    'traces': '字 途径 前字 后字 前段 后段 定位 限制 本读 前读 后读 前字笔位 后字笔位 前段见字数 后段见字数 双字词序前 双字词序后 本字原页 前字原页 后字原页',
    'trace_control': '试验 置换单位 层内分组 可检字 单字层 实得 难 少 置换期望 实得字',
}

def page(x):
    l, p, i, _ = W[x]
    return f'{l}/p.{p}/{i}'

def pos(s, part):
    return '、'.join(f'{i+1}–{i+len(part)}' for i in range(len(s)) if s.startswith(part, i))

def parts(s, n):
    for i in range(n, len(s)-n+1):
        yield s[:i], s[i:]

def assemble(base):
    Z, R, L, words, E = inputs(base)
    raw = json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']
    st = {r['字']: r['N4522笔画码'] for r in raw if r['N4522笔画码']}
    st.update({r['字']:r['笔画码'] for r in read('strokes')})
    assert len(st)==6100 and T.keys() <= st.keys()
    assert all(st[x]==w[-1] for x,w in W.items())
    pair = defaultdict(set)
    for i, w in enumerate(words, 1):
        if len(w['word'])==2:
            pair[frozenset(w['word'])].add(i)
    def wloc(x, u):
        return ','.join(map(str, sorted(pair[frozenset((x,u))])))
    tab, control = [], []
    freq = {}
    def count(p):
        if p not in freq:
            freq[p] = sum(p in s for s in st.values())
        return freq[p]
    def add(x, via, u, v, h, k, loc, note):
        tab.append([x, via, u, v, h, k, loc, note, L.get(x,''), L.get(u,''), L.get(v,''),
                    pos(st[u],h), pos(st[v],k), count(h), count(k), wloc(x,u), wloc(x,v),
                    page(x), page(u), page(v)])
    def test(name, unit, strata, pool, key, hit):
        # All assignments of y to x are equally likely, including identity.
        blocks = defaultdict(list)
        for x in sorted(pool):
            blocks[key(x)].append(x)
        seen, expectation = set(), Fraction()
        for block in blocks.values():
            for x in block:
                for y in block:
                    if hit(x,y):
                        expectation += Fraction(1,len(block))
                        if x==y:
                            seen.add(x)
        control.append([name,unit,strata,len(pool),sum(len(b)==1 for b in blocks.values()),
                        len(seen),len(H&seen),len(Q&seen),f'{float(expectation):.5f}',
                        ''.join(sorted(seen))])
        return seen

    cuts = defaultdict(lambda:defaultdict(set))
    upper, lower = defaultdict(set), defaultdict(set)
    for x, rows in R.items():
        for row in rows:
            for i in (27,35,37):
                u,v = row[i:i+2]
                if x in st and u in st and v in st and len({x,u,v})==3:
                    loc = row[21] if i==27 else row[33]+('甲' if i==35 else '乙')
                    cuts[x][u,v].add(loc)
                    upper[u].add((x,loc))
                    lower[v].add((x,loc))
    def direct(x,y,n):
        for u,v in sorted(cuts[y]):
            if x in (u,v):
                continue
            for h,k in parts(st[x],n):
                if h in st[u] and k in st[v]:
                    yield u,v,h,k
    length = lambda x: len(st[x])
    for n in (1,5):
        exact = test(f'原切各≥{n}笔','整组反切','总笔数',T.keys()&cuts.keys(),length,
                     lambda x,y: any(direct(x,y,n)))
    for x in sorted(exact):
        for u,v,h,k in direct(x,x,5):
            assert (u,v)==('𗒿','𘒆') and '1.43.243' in cuts[v]['𗣔',x]
            assert L[u]==L['𗓀'] and st['𗓀'].startswith(h)
            add(x,'原切笔序',u,v,h,k,'、'.join(sorted(cuts[x][u,v])),
                '原切上下字同合。下字反用本字作切下字（1.43.243），方向未定。另换上字𗓀也合。')

    P = {x:split(L.get(x,'')) for x in VALID&st.keys()}
    rh = {}
    for x in P:
        a = {(r[22],r[23]) for r in R[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(a)==1:
            rh[x] = next(iter(a))
    good = {x for x in rh if P[x][0] and P[x][1][-1]==rh[x][1]}
    qy = {x for x in VALID if any(r[21]=='QY' for r in R[x])}
    bank = good-qy-B
    assert len(bank)==5324
    index = defaultdict(set)
    for u in bank:
        for i in range(len(st[u])):
            for j in range(i+5,len(st[u])+1):
                index[st[u][i:j]].add(u)
    pool = {x for x in good&T.keys() if length(x)>=10}
    def phon(x,y,upper_ref=None):
        onset = P[upper_ref or x][0]
        for h,k in parts(st[x],5):
            us = {u for u in index[h] if u!=x and P[u][0]==onset and P[u][1]!=P[y][1]}
            vs = {v for v in index[k] if v!=x and P[v][0]!=onset
                  and P[v][1]==P[y][1] and rh[v]==rh[y]}
            for u in sorted(us):
                for v in sorted(vs):
                    yield u,v,h,k
    def cited(refs,x):
        refs = sorted(((z,loc) for z,loc in refs if z!=x), key=lambda p: (p[1].endswith('乙'),p))
        if not refs:
            return ''
        z,loc = refs[0]
        return z+loc+(f'等{len(refs)}处' if len(refs)>1 else '')
    def elsewhere(x,u,v,h,k):
        return st[u].startswith(h) and cited(upper[u],x) and cited(lower[v],x)
    key = lambda x: (P[x][0],rh[x][1])
    test('音合各≥5笔','余音及韵号','声母及调',pool,key,lambda x,y: any(phon(x,y)))
    test('另见上下字且前段在首','余音及韵号','声母及调',pool,key,
         lambda x,y: any(elsewhere(x,*a) for a in phon(x,y)))
    def fixed(x,y):
        return any(st[u].startswith(h) and st[v].endswith(k) and any(b==v for a,b in cuts[x])
                   for u,v,h,k in phon(x,x,y))
    test('保留下字且首尾相接','声母','调',(pool&cuts.keys())-exact,lambda x: rh[x][1],fixed)
    for x in sorted(pool-exact):
        for u,v,h,k in phon(x,x):
            if not st[u].startswith(h):
                continue
            loc = '、'.join(a+v+' '+p for a,b in sorted(cuts.get(x,{})) if b==v
                            for p in sorted(cuts[x][a,b]))
            if loc and st[v].endswith(k):
                add(x,'保留下字',u,v,h,k,loc,'保留本切下字，改拟上字。原切上字见定位。')
            elif elsewhere(x,u,v,h,k):
                loc = '上见'+cited(upper[u],x)+'；下见'+cited(lower[v],x)
                add(x,'异切互参',u,v,h,k,loc,'取他字反切所见上下字。无此本切，笔串可跨构件。')

    # Exchange the entire bundle of entries mentioning a character. Remove
    # both the old head and the new one so neither serves as a donor.
    mentions = defaultdict(list)
    for r in E.values():
        if r['work'] in ('文海宝韵','同音'):
            s = set(r['text'])
            for x in s&T.keys():
                mentions[x].append((r['location'], (s-STOP2-{x})&st.keys()))
    def gloss(x,y):
        for loc,xs in mentions[y]:
            for h,k in parts(st[x],3):
                if len(k)<5:
                    continue
                for u in sorted(xs-{x}):
                    if h not in st[u] or k in st[u]:
                        continue
                    for v in sorted(xs-{x,u}):
                        if k not in st[v] or h in st[v]:
                            continue
                        if st[u].startswith(h) and st[v]==k and count(h)*100<=len(st):
                            yield u,v,h,k,loc,'前字起笔串见于≤1%字，后字全取。'
                        elif len(h)>=5 and (st[u].startswith(h) or st[u].endswith(h)):
                            if st[v].startswith(k) or st[v].endswith(k):
                                yield u,v,h,k,loc,'两段各≥5笔，皆贴供字一端。'
                            elif Z[x][-1] in Z.get(v,''):
                                yield u,v,h,k,loc,'后取中段，另校构件序列共末件'+Z[x][-1]+'。'
    selected = test('同条供字','见字条目全集','总笔数',set(mentions),length,
                    lambda x,y: any(gloss(x,y)))
    for x in sorted(selected):
        for u,v,h,k,loc,note in gloss(x,x):
            add(x,'释文笔序',u,v,h,k,loc,note+'同条不保证有造字关系。')
    # Sensitivity only. Permit a single edit in exactly one fragment, with
    # at least five strokes on both sides in the source AND in the target.
    def within_one(fragment, s):
        for i in range(len(s)-4):
            for d in (-1,0,1):
                j = i+len(fragment)+d
                if j>len(s) or j-i<5:
                    continue
                a,b = sorted((fragment,s[i:j]),key=len)
                if len(a)==len(b):
                    if sum(p!=q for p,q in zip(a,b))<=1:
                        return True
                elif any(b[:t]+b[t+1:]==a for t in range(len(b))):
                    return True
        return False
    def almost(x,y):
        for u,v in cuts[y]:
            if x in (u,v):
                continue
            for h,k in parts(st[x],5):
                if ((h in st[u] and within_one(k,st[v])) or
                        (k in st[v] and within_one(h,st[u]))):
                    return True
        return False
    test('原切各≥5笔共容一笔增删换','整组反切','总笔数',T.keys()&cuts.keys(),length,almost)
    # L0725 p599, L2378 p91, L0649 p528. The extra D lacks an independent basis.
    assert '1.09.241' in cuts['𘑮']['𗆕','𘇄']
    assert st['𘑮']==st['𗆕'][2:8]+'D'+st['𘇄'][3:8]=='EABEAADABCCQ'
    return {'traces': sorted(tab), 'trace_control': control}

def verify():
    tab = read('traces')
    assert (len(T),len(H),len(Q))==(283,109,38)
    group = defaultdict(set)
    for r in tab:
        x,u,v = r['字'],r['前字'],r['后字']
        h,k = r['前段'],r['后段']
        group[r['途径']].add(x)
        assert x in T and len({x,u,v})==3
        assert h+k==W[x][-1] and h in W[u][-1] and k in W[v][-1]
        assert [page(c) for c in (x,u,v)]==[r[f+'原页'] for f in ('本字','前字','后字')]
        assert r['前字笔位']==pos(W[u][-1],h) and r['后字笔位']==pos(W[v][-1],k)
        if r['途径']=='释文笔序':
            assert k not in W[u][-1] and h not in W[v][-1]
        else:
            a,b,c = [split(r[s+'读']) for s in ('本','前','后')]
            assert a[0]==b[0]!=c[0] and a[1]==c[1]!=b[1]
    seen = set.union(*group.values())
    assert len(tab)==19 and len(seen)==10 and seen&H==seen&Q=={'𗾁'}
    assert {r[k] for r in tab for k in ('字','前字','后字')}==W.keys()
    ctrl = read('trace_control')
    assert len(ctrl)==7
    for r in ctrl:
        chars = set(r['实得字'])
        assert chars<=T.keys()
        assert [len(chars),len(H&chars),len(Q&chars)]==[int(r[k]) for k in ('实得','难','少')]
    assert set(ctrl[1]['实得字'])==group['原切笔序']
    assert set(ctrl[3]['实得字'])==group['异切互参']
    assert set(ctrl[4]['实得字'])==group['保留下字']
    assert set(ctrl[5]['实得字'])==group['释文笔序']
    assert set(ctrl[6]['实得字'])=={'𗓭','𘑮'}
    print(f'连续笔序 {len(tab)} 条，{len(seen)} 字。难、少各含𗾁。')

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path)
    ap.add_argument('--write',action='store_true')
    args = ap.parse_args()
    if args.write and not args.inputs:
        ap.error('--write requires --inputs')
    if args.inputs:
        for name,rows in assemble(args.inputs).items():
            out = io.StringIO()
            w = csv.writer(out,delimiter='\t',lineterminator='\n')
            w.writerow(HEAD[name].split())
            w.writerows(rows)
            path = DIR/(name+'.tsv')
            if args.write:
                path.write_text(out.getvalue(),encoding='utf8',newline='')
            elif path.read_text(encoding='utf8')!=out.getvalue():
                raise ValueError('Mismatch: '+name)
    verify()

if __name__=='__main__':
    main()
