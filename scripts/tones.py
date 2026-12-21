"""Seventh pass: a fourth reading field, out-of-grid tests, and the residual 239."""
import argparse
import csv
import gzip
import io
import json
import math
import re
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from extend import B, DIR, VALID, read, split
from matrix import HARD, RARE
from revisit import inputs
from bridges import partition
from patterns import conditional
from links import clean

A = {r['字'] for r in read('sixth') if not r['取件途径']}
H, U = A & HARD, A & RARE
SIX = '𘆪𘆷𘍬𘍮𘗔𘗘'
NAMES = {
    'tone_seed':'字 构件序 因子行 因子列 韵调 新同音 旧同音 李 龚 三宅 克 索 西田 龚勋输入栏 词表GX 本切数 被切上次 被切下次',
    'tone_grids':'音栏 排列 可试 实得 同余音组期望 再分括号期望 合例',
    'tone_outside':'字 部位 件 预测所据 原序 汉释类型 李 龚 三宅 克 四栏同 另见上次数 另见下次数',
    'tone_test':'部位 组别 可核 合 有括号 括号中合 重排均数 不少于实数的比例',
    'tone_trials':'字 方法 前字 后字 前段 后段 本音 前音 后音 前字组 后字组 附记',
    'tone_control':'取法 供字数 可比 疑难可比 命中 疑难命中 层内均数 字例',
    'tone_changes':'字 取法 对字 本序 对序 本音 对音 词序 本韵调 对韵调',
    'tone_neighbors':'字 前字 后字 前段 后段 本音 前音 后音 同切 首位 次位 承自 本韵调 供字韵调 新同音三位 旧同音三位',
    'tone_cases':'字 途径 前字 后字 前段 后段 前原序 后原序 本音 前音 后音 前字组 后字组 定位 限制',
}
# One note per target. Enumerate all surviving alternatives rather than privilege
# one arbitrarily chosen source. All cuts of the candidates are analogies.
NOTES = {
    '𗃚': ('词序10550昏聵。𗃠与本字又见旧《同音》18A78、18A77同组。','𗃧亦在待考组。首件还可由𗃠提供全音，不能断为单供余音。'),
    '𗊾': ('《同音》新版Ⅸ174，54A18、54A21、54A22。词序12200地斤。','三个前字都在同一音组，不能计作三重验证。后取𗍅还可解释为只换调。'),
    '𗯰': ('本字作合编Y03.053甲下字。词序8898末尾，𗁫起首笔码BCCCQ可与本字末五笔对读。','𗁫主序与词表拆分不同。反向合声只属拟合，合编没有这一对切字。'),
    '𘚄': ('词序17012高上。𗠒与本字在1.37.251、1.38.221同用𘂆作切下。','取𗮋之右移左。两字互作参照，不能由此排出先后。'),
    '𗏦': ('另校鞍、鞍索、鞍木共末件。见basis表鞍条。','𘡃有多个同声母字，另能取得同余音字。鞍具义比音读有把握。'),
    '𗕺': ('词序4124口语、4125言语。𗖸、𗟲各取首件，两字同承《文海》11.212切，旧《同音》23A62、63、64连列。','另有四前字在李栏读ŋwej2。𗖸与本字在李栏仅异调，克栏ngwu1、ngu2还差w。'),
    '𗘵': ('词序4519砍伐。两字皆有割义，𘫨一段在全表仅见三字。','𘟟本也同声母。不能仅凭另一段有kh声母字指定哪边供音。'),
    '𗮋': ('𗠶同训穿刺，𗮍释黥烙刺字。对读𘚄。','𘚄亦在待考组。仅为同件互证，不能与𘚄条算作两个独立来源。'),
    '𗴅': ('词序9635险阻。𗳿险坡，结构为两个𘣂。','𗳿本也读k。后段同声不足定所取。'),
    '𗵻': ('词序10097安乐。𗵻与𘌳同训极乐。','𘡱共有六个合声候选，不能以此决定哪一字供声。'),
    '𘃗': ('𗆄量价，𘐷计量。词序1018、14994、12503可参basis表。','计量义可查，前件合声者不一。另有𗏿训瑞象。'),
    '𘌬': ('词序2322遣送。𘝹与本字合编A04.191乙、A03.194乙同用𗵃作上字。','𘦢兼见于𗷏、𘏵。共用合编乙切的切字不能保证同一构字关系。'),
    '𘍊': ('词序314勒紧。𗁸与本字皆释繄，𘤬𘣈全表仅见三字。','前段有多个同声母字。汉译和词表或同源。'),
    '𘓻': ('𗈕、𗟞与本字同有煮义，𗟞《文海》1.71.242。','𗈕与词表结构式有异。两后字仅同声母，未见明载取件。'),
    '𘞨': ('词序17154。汉释去除借音括号后有独。𘞪、𘞭也训独。','英文条仅说记音，独义须再校。末件分布极宽，不能专表声。'),
    '𗙛': ('词序4654列子、7422列异传。旧《同音》55B25、49B18。','𗧙在李龚三宅栏与本字同读，克栏声母ld与l不同。𘡢或仅区别音类。'),
    '𗠲': ('词序5621研磨。与𗁌仅换首件，𗠏为反调比读。','调不同，尚有本字切语。此例只能列为宽式。'),
}


def marker_test(out, records, label):
    # Hold out the six graphs. Fixed slot, component and length. Permute
    # the bracket flag without replacement. The exact tail is descriptive.
    bins = defaultdict(list)
    for role,piece,n,x,is_marked,hit in records:
        if role==label:
            bins[piece,n].append((is_marked,hit))
    for name in [k for k in sorted({key[0] for key in bins})]+['合计']:
        dist = Counter({0:Fraction(1)})
        total = hits = marks = obs = 0
        for (piece,_),values in sorted(bins.items()):
            if name not in ('合计',piece):
                continue
            n = len(values)
            a = sum(m for m,h in values)
            b = sum(h for m,h in values)
            total += n
            hits += b
            marks += a
            obs += sum(m and h for m,h in values)
            new = Counter()
            for i in range(max(0,a+b-n),min(a,b)+1):
                pr = Fraction(math.comb(b,i)*math.comb(n-b,a-i),math.comb(n,a))
                for j,p in dist.items():
                    new[j+i] += p*pr
            dist = new
        assert sum(dist.values())==1
        mean = sum(j*p for j,p in dist.items())
        tail = sum(p for j,p in dist.items() if j>=obs)
        out['tone_test'].append([label,name,total,hits,marks,obs,f'{float(mean):.5f}',str(tail)])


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
    assert G['systems'][4:7]==['kychanov','sofronov','nishida']
    raw = {r[0]:r[7] for r in G['rows']}
    K = {x:partition(raw[x][4],4) if x in raw else ('','') for x in VALID}
    ok = good & usable(K)
    triple = mg & both
    strict = triple & ok
    assert len(ok)==5411 and len(strict)==5182
    src = {r['字']:r for r in tin}
    def reading(x):
        return '/'.join(raw[x][i] for i in (0,1,3,4)) if x in raw else ''
    seen = defaultdict(set)
    for x,rows in R.items():
        for row in rows:
            for i in (27,35,37):
                u,v = row[i:i+2]
                loc = row[21] if i==27 else row[33]+('甲' if i==35 else '乙')
                seen[u,0].add((loc,x,v))
                seen[v,1].add((loc,x,u))
    def uses(x):
        return [len(seen[x,j]) for j in (0,1)]
    fs = (P,P2,M,K)
    def onset(x):
        return tuple(m[x][0] for m in fs)
    def rime(x):
        return tuple(m[x][1] for m in fs)+(rh[x],)
    def bare(x):
        return (P[x][1][:-1],P2[x][1][:-1],M[x][1],K[x][1][:-1],rh[x][0])
    col = {Z[x][1]:x for x in SIX[:2]}
    row = {Z[x][0]:x for x in SIX[::2]}
    for i,x in enumerate(SIX):
        h,t = Z[x]
        assert onset(row[h])==onset(x) and rime(col[t])==rime(x)
        r = R[x][0]
        out['tone_seed'].append([x,h+t,i//2+1,i%2+1,'/'.join(rh[x]),r[12],r[16],
                                 *(raw[x][i] for i in (0,1,3,4,5,6,2)),src[x]['GX'],len(cuts[x]),*uses(x)])
    check = defaultdict(list)
    conditional(check,'克',ok,K,Z,rh,Q,marked)
    out['tone_grids'] = check['conditional']
    tests = []
    for role,index,expected,key in [('声',0,row,onset),('韵',-1,col,rime)]:
        for x in sorted(strict-set(SIX)):
            piece = Z[x][index]
            if len(Z[x])<2 or piece not in expected:
                continue
            label = '含括号' if x in marked else '无括号'
            y = expected[piece]
            hit = int(key(x)==key(y))
            tests.append((role,piece,len(Z[x]),x,int(x in marked),hit))
            out['tone_outside'].append([x,role,piece,y,Z[x],label,*(raw[x][j] for j in (0,1,3,4)),hit,*uses(x)])
        marker_test(out, tests, role)

    q = defaultdict(set)
    for u in sorted(VALID):
        for i in range(len(Z[u])):
            for j in range(i+1,len(Z[u])+1):
                q[Z[u][i:j]].add(u)
    term = defaultdict(set)
    for i,w in enumerate(words,1):
        t = set(w['word'])
        for x in A&t:
            for v in (t&VALID)-{x}:
                term[x,v].add(i)
    # Keep Chinese glosses *after* a bracketed transcription, too.
    gloss = {x:set(clean(re.sub('【[^【】]*】','',src.get(x,{}).get('释义') or ''))) for x in VALID}
    freq = Counter(c for cs in gloss.values() for c in cs)
    @lru_cache(None)
    def semantic(x,part):
        peers = []
        for u in sorted(q[part]-{x}):
            common = ''.join(sorted(c for c in gloss[u]&gloss[x] if freq[c]<=30))
            if common:
                peers.append((u,common,min(term[x,u]) if term[x,u] else ''))
        return [v for v in peers if len(peers)>=2 or len(v[1])>=2 or v[2]]

    def pieces(x):
        for i in range(1,len(Z[x])):
            h,t = Z[x][:i],Z[x][i:]
            yield h,t,False
            yield t,h,True

    def bankname(x):
        return '待考' if x in A else 'QY' if x in Q else '原385' if x in B else '原池' if x in bank else '池外'

    def record(x,mode,u,v,h,t,rev,detail,keep):
        if rev:
            u,v,h,t = v,u,t,h
        assert len({x,u,v})==3 and Z[x]==h+t and h in Z[u] and t in Z[v]
        fields = [x,mode,u,v,h,t]
        orig = [Z[u],Z[v]]
        sounds = [reading(y) for y in (x,u,v)]
        group = [bankname(u),bankname(v)]
        out['tone_trials'].append(fields+sounds+group+[detail])
        if keep:
            ref,limit = NOTES[x]
            out['tone_cases'].append(fields+orig+sounds+group+[detail+'。'+ref,limit])

    # Compare only onsets that agree in every field. The grade in M does not
    # represent tone. Supply the tone separately from the rhyme table.
    def unique_rime(x,y):
        return all(m[x][1]!=m[y][1] or rh[x][1]!=rh[y][1] for m in fs)
    def unique_onset(x,y):
        return all(m[x][0]!=m[y][0] for m in fs)
    @lru_cache(None)
    def components(y,p):
        pre = []
        post = []
        relaxed = []
        for u in sorted(q[p]&strict):
            if onset(y)==onset(u) and unique_rime(y,u):
                pre.append(u)
            if unique_onset(y,u):
                if rime(y)==rime(u):
                    post.append(u)
                elif rh[y][1]!=rh[u][1] and bare(y)==bare(u):
                    relaxed.append(u)
        return pre,post,relaxed

    def four(x,y,external=False,write=False):
        # Keep the tested graph's form. Transfer the full sound profile of y.
        # The pool of potential suppliers stays fixed in each counterfactual.
        kinds = set()
        for s,t,rev in pieces(x):
            a,b,_ = components(y,s)
            _,tail,off = components(y,t)
            for u in a:
                if u==x or (external and u not in bank):
                    continue
                for v in tail+off:
                    if v in (u,x) or (external and v not in bank):
                        continue
                    kind = ('后声' if rev else '前声') + ('异调' if v in off else '严合')
                    kinds.add(kind)
                    if write:
                        keep = (v not in off and (x!='𘚄' or v=='𗠒')) or (v in off and term[x,u])
                        record(x,kind,u,v,s,t,rev,'音栏按李、龚、三宅、克排列',keep)
            if not external:
                for u,common,ref in semantic(x,t):
                    for pos,vs in [('声',a),('韵',b)]:
                        for v in vs:
                            if v in (u,x):
                                continue
                            kind = ('义'+pos if rev else pos+'义')
                            kinds.add('音义相配')
                            if write:
                                detail = '同释'+common+(' 词序'+str(ref) if ref else '')
                                # Editorial screen only. The 273 possible
                                # sources of 𘠐 in 𗅪 make 失 ambiguous.
                                record(x,kind,v,u,s,t,rev,detail,x!='𗅪')
        return kinds

    # Additional near matches: one source supplies an intact reading in three
    # columns, but the fourth distinguishes the onset. Keep only if all four
    # support the first onset and the second ending. Both components must be
    # exactly the observed segments. Whole graph is never its own source.
    for x in sorted(strict&A):
        for h,t,rev in pieces(x):
            for v in sorted((q[t]&strict)-{x}):
                if rime(x)!=rime(v) or onset(x)==onset(v) or onset(x)[:3]!=onset(v)[:3]:
                    continue
                for u in components(x,h)[0]:
                    if u not in (x,v):
                        record(x,'三同一异',u,v,h,t,rev,'克栏仅余音同，前三栏全同',x=='𗙛')
    for external in (False,True):
        levels = defaultdict(list)
        for x in sorted(A&strict):
            levels[len(Z[x]),x in marked].append(x)
        counts = defaultdict(set)
        means = Counter()
        for members in levels.values():
            for x in members:
                for y in members:
                    for kind in four(x,y,external,not external and x==y):
                        if x==y:
                            counts[kind].add(x)
                        means[kind] += Fraction(1,len(members))
        for kind in sorted(means.keys()|counts.keys()):
            s = counts[kind]
            out['tone_control'].append([kind,len((strict&bank) if external else strict),len(A&strict),
                                        len(H&strict),len(s),len(H&s),f'{float(means[kind]):.5f}',''.join(sorted(s))])

    # A different control: two donors with the same fanqie and the same
    # reading as each other. Keep the complete list, including examples
    # sharing only a numbered rhyme with the target. No gloss restriction.
    wh = {r['char']:r for r in json.load(gzip.open(base/'wenhai.json.gz'))['heads']}
    sp = defaultdict(set)
    for u in good:
        for loc,a,b in cuts[u]:
            sp[a,b].add(u)
    for x in sorted(A & good):
        for h,t,rev in pieces(x):
            if rev:
                continue
            for u in sorted((q[h]&good)-{x}):
                if rh[x][0]!=rh[u][0] and P[x][0]!=P[u][0]:
                    continue
                for loc,a,b in sorted(cuts[u]):
                    for v in sorted((sp[a,b]&q[t])-{x,u}):
                        if P[u]!=P[v] or rh[u]!=rh[v]:
                            continue
                        secondloc = ' '.join(sorted(k for k,f,g in cuts[v] if (f,g)==(a,b)))
                        via = wh[u]['via']
                        assert via and via==wh[v]['via']
                        assert all(wh[y]['fanqie'].startswith(a+b) for y in (u,v))
                        positions = [' '.join(R[y][0][i] for y in (x,u,v)) for i in [12,16]]
                        out['tone_neighbors'].append([x,u,v,h,t,L[x],L[u],L[v],a+b,loc,secondloc,
                                                      via,'/'.join(rh[x]),'/'.join(rh[u]),*positions])
    for x in sorted(A):
        for u in sorted(VALID-{x}):
            tag = ''
            if Z[x]==Z[u][::-1]:
                tag = '全序倒置'
            elif x in strict and u in strict and len(Z[x])==len(Z[u]):
                diff = sum(a!=b for a,b in zip(Z[x],Z[u]))
                if diff==1 and onset(x)==onset(u) and bare(x)==bare(u) and rh[x][1]!=rh[u][1]:
                    tag = '换一件仅调异'
                if diff==1 and term[x,u] and onset(x)==onset(u):
                    tag = '换一件同声同词'
            if tag:
                out['tone_changes'].append([x,tag,u,Z[x],Z[u],reading(x),reading(u),
                                            ' '.join(map(str,sorted(term[x,u]))),
                                            '/'.join(rh.get(x,[])),'/'.join(rh.get(u,[]))])
    return out


def verify():
    a = read('tone_seed')
    assert ''.join(r['字'] for r in a)==SIX
    assert all(int(r[k])==0 for r in a for k in ['本切数','被切上次','被切下次'])
    grid = read('tone_grids')
    assert int(grid[2]['可试'])==13 and int(grid[2]['实得'])==1 and set(grid[2]['合例'])==set(SIX)
    tested = read('tone_outside')
    for r in read('tone_test'):
        sel = [u for u in tested if u['部位']==r['部位'] and r['组别'] in ('合计',u['件'])]
        assert int(r['可核'])==len(sel)
        assert int(r['合'])==sum(int(u['四栏同']) for u in sel)
        assert int(r['括号中合'])==sum(int(u['四栏同']) for u in sel if u['汉释类型']=='含括号')
    seq = {r['字']:r['原构件序'] for r in read('sixth') if r['字'] in A}
    cases = set()
    for r in read('tone_cases'):
        x = r['字']
        cases.add(x)
        assert x in A and seq[x]==r['前段']+r['后段']
        assert r['前段'] in r['前原序'] and r['后段'] in r['后原序']
        assert len({x,r['前字'],r['后字']})==3
    assert cases==NOTES.keys()
    nb = read('tone_neighbors')
    assert [(r['字'],r['前字'],r['后字']) for r in nb]==[('𗕺','𗖸','𗟲'),('𗯰','𘞮','𗺊'),('𗰾','𘚸','𘆯')]
    assert nb[0]['旧同音三位']=='23A64 23A62 23A63'
    assert all(r['前音']==r['后音'] and r['承自'] for r in nb)
    for name in NAMES:
        rows = read(name)
        assert all(None not in row and all(v is not None for v in row.values()) for row in rows)
        print(name,len(rows))
    print('候选，含疑难及少证',len(cases),len(cases&H),len(cases&U))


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
