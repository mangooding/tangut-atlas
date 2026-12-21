"""Test two-source proposals for the 283 graph group against fixed local inputs.

The experiments group by graph, not by number of admissible donor pairs.
Python >= 3.10. No network. Use --inputs DIR to recompute, --write to update.
"""
import argparse
import csv
import gzip
import io
import json
import re
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from bridges import partition
from extend import B, DIR, VALID, read
from matrix import one_swap
from revisit import inputs

FOCAL = {r['字']: r for r in read('fifth') if not r['途径']}
TIER = {x:r['分层'] for x,r in FOCAL.items()}
T = set(TIER)
H = {x for x in T if TIER[x] != '余'}
A = {x for x in T if TIER[x] == '少'}
HEADERS = {
    'links': '字 途径 前字 后字 前段 后段 前字原序 后字原序 本音 前音 后音 分层 依据 限度',
    'lexical_trials': '字 前字 后字 前段 后段 词序 另词序 分层 取舍 说明',
}
# The rules, not the editorial cautions, decide which records are returned.
CAUTION = {
    '𗛽': '两后字为长短形，不能当独立见证。未见本字组成该词。',
    '𗺛': '草名是类别，无法确定本字所指就是大黄。',
    '𘚺': '两词可互参，现代译词不能断定造字次序。',
    '𗖔': '好为宽义。不能把牢好等同于祥和。',
    '𗳨': '与𘉲恰好倒序，单字移位也是可能解释。',
    '𘉱': '释中所取𘂬可能是虚词，同切还涉及合编第二切。',
    '𘙨': '𘙪与本字同词，后段仅同声母，不能转推整字同音。',
    '𗷯': '咀嚼与衔铁的嚼子义别。与第一字倒序，尤其须防望文生义。',
    '𘒽': '老牛、公牛、种牛各有解释，未能判定后字。',
    '𘕍': '汉译中的说、真可分别对应，尚待另一处正文。',
    '𗯺': '本释中的利、锋利同取一件，不能择一。',
    '𘜜': '同音背隐的一栏有数词，邻见不足以断言同义。',
    '𗓭': '本字反用于另一字的切下，反向关系无从定先后。',
    '𘍀': '同用切字不保证直接取件，另涉合编第二切。',
    '𗍻': '同用切上字。后段可取本释羊字，或另取合读字。',
    '𘇌': '本释有肥，词序13112另见马。反义与词伴都可能误导。',
}
REJECT = {
    '𗄇': '仅能与五脏拼形，无据转读。',
    '𗉦': '草头能拼形，不能验证 phi 的疑读。',
    '𗋧': '两例都借文。人名与凝乳的异写疑问无直接关系。',
    '𗓯': '弥勒为译名，未见与雇相系。',
    '𗧄': '多个义类都能拼成，父、躬、杂等说不能因此取舍。',
    '𗬽': '鸟名成词，与检字号所涉丝帛义不同。',
    '𘈿': '两例各取首件，壁垒和沟堑只与楼同属营建，第二词后字还与本字倒序。',
}


def clean(s):
    # Bracketed transcriptions and category labels cannot supply shared meanings.
    return ''.join(re.findall('[一-鿿]', re.split(r'【|（|\(|\[', s or '')[0]))


def groups(z):
    return len(z & T), len(z & H), len(z & A)


def substrings(s):
    return {s[i:j] for j in range(1,len(s)+1) for i in range(j)}


def build(base):
    z, rr, li, words, excerpts = inputs(base)
    raw = {a[0]:a[7] for a in json.load(gzip.open(base/'entries.json.gz'))['rows']}
    gloss = {r['字']:set(clean(r['释义'])) for r in
             json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']}
    p = {x:partition(li.get(x,''),0) for x in VALID}
    g = {x:partition(raw[x][1],1) if x in raw else ('','') for x in VALID}
    rh = {}
    cuts = defaultdict(set)
    for x in VALID:
        rows = {(r[22],r[23]) for r in rr[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(rows)==1:
            rh[x] = next(iter(rows))
        for r in rr[x]:
            for j in (27,35,37):
                a,b = r[j:j+2]
                if a in VALID and b in VALID and len({a,b,x})==3:
                    loc = r[21] if j==27 else r[33]+('甲' if j==35 else '乙')
                    cuts[x].add((a,b,loc))
    good = {x for x in rh if p[x][0] and p[x][1][-1]==rh[x][1]}
    qy = {x for x in VALID if any(r[21]=='QY' for r in rr[x])}
    bank = good-B-qy
    dual = {x for x in good if g[x][0] and g[x][1][-1]==rh[x][1]}
    assert not T & bank and len(bank)==5324
    parts = defaultdict(set)
    by_han = defaultdict(set)
    for y in VALID:
        for h in substrings(z[y]):
            parts[h].add(y)
        for c in gloss.get(y,set()):
            by_han[c].add(y)
    term,co,own,ty,frames = [defaultdict(set) for _ in range(5)]
    doubles = defaultdict(set)
    for i,w in enumerate(words,1):
        s = w['word']
        if len(s)==2 and len(set(s))==2 and set(s)<=VALID:
            doubles[s].add(i)
        for x in set(s)&T:
            for y in (set(s)&VALID)-{x}:
                term[x,y].add(i)
    for r in excerpts.values():
        if r['work'] not in ('文海宝韵','同音'):
            continue
        s = r['text']
        for x in set(s)&T:
            for y in (set(s)&VALID)-{x}:
                loc = r['location']
                co[x,y].add(loc)
                if r['work']=='同音':
                    ty[x,y].add(loc)
                elif s.startswith(x+'𗫂'):
                    own[x,y].add(loc)
    for r in read('frames'):
        frames[r['字'],r['对字']].add(r['词序']+'/'+r['对词序'])
    keep = set()
    trials = []
    def add(x,method,u,v,h,k,loc,note):
        assert len({x,u,v})==3 and h+k==z[x] and h in z[u] and k in z[v]
        keep.add((x,method,u,v,h,k,z[u],z[v],li.get(x,''),li.get(u,''),li.get(v,''),
                  TIER[x],loc,CAUTION.get(x,note)))

    # Can an entire two-character lexical entry supply the parts in order?
    rev = {z[x]:x for x in T}
    assert len(rev)==len(T)
    offered = defaultdict(list)
    other = defaultdict(set)
    for s,ids in doubles.items():
        u,v = s
        for x in T&set(s):
            other[x].update(ids)
        for h in substrings(z[u]):
            for k in substrings(z[v]):
                x = rev.get(h+k)
                if x and x not in s:
                    offered[x].append((u,v,h,k))
    lex = {i:set(clean(w['explanationCN'])) for i,w in enumerate(words,1)}
    def match(x,y):
        for u,v,h,k in offered[x]:
            for i in doubles[u+v]:
                for j in other[y]:
                    common = lex[i]&lex[j]
                    if len(common)>=2 or (common and (co[x,u] or co[x,v])):
                        yield u,v,h,k,i,j
    # A separate test uses related final donors and corroboration from a different
    # pair of words with identical Chinese translations (v1.4 contexts).
    corr = defaultdict(set)
    for a in read('contexts'):
        if a['同译']=='1':
            for y in (a['共形例甲'],a['共形例乙']):
                corr[a['字'],y].add(a['词序甲']+'/'+a['词序乙'])
    for x,options in sorted(offered.items()):
        aligned = defaultdict(set)
        for u,v,h,k,i,j in match(x,x):
            aligned[u,v,h,k].add(j)
        for u,v,h,k in sorted(options):
            ids = ','.join(map(str,sorted(doubles[u+v])))
            second = ','.join(map(str,sorted(aligned[u,v,h,k])))
            reason = REJECT.get(x,'仅有字形，未过对译或长短旁证条件。')
            tag = '留查'
            if second:
                tag = '双词对译'
                witness = sorted(co[x,u]|co[x,v])
                reason = '词序 '+ids+' / '+second+(' / '+witness[0] if witness else '')
            for u2,v2,h2,k2 in options:
                short,long = sorted((v,v2),key=lambda c:len(z[c]))
                if (u!=u2 and h==h2 and k==k2 and len(k)>=2 and
                    z[long][:-1]==z[short] and one_swap(z[short],z[x]) and corr[x,short]):
                    tag = '双词长短'
                    reason = '词序 '+ids+' / 另见 '+min(corr[x,short])
            if tag!='留查':
                add(x,tag,u,v,h,k,reason,'同译不等于同源。')
            trials.append((x,u,v,h,k,ids,second,TIER[x],tag,reason))
    print('双字词可拼',groups(set(offered)),'分配',len(trials))

    def loc(x,y):
        refs = []
        if term[x,y]:
            refs.append('词序 '+','.join(map(str,sorted(term[x,y]))))
        if co[x,y]:
            refs.append(min(own[x,y] or ty[x,y] or co[x,y]))
        if frames[x,y]:
            refs.append('同位 '+min(frames[x,y]))
        return ' '.join(refs)
    def han(x,y):
        # Match one relatively infrequent Han gloss character, plus a second
        # rare shared gloss or a separate lexical/dictionary anchor.
        same = {a for c in gloss.get(y,set()) if len(by_han[c])<=12
                for a in by_han[c]}-{x}
        for i in range(1,len(z[x])):
            h,k = z[x][:i],z[x][i:]
            for j in (0,1):
                a,b = (k,h) if j else (h,k)
                for u in parts[a]&same:
                    for v in parts[b]-{u,x}:
                        if v in same or own[x,v] or ty[x,v] or frames[x,v] or term[x,v] and co[x,v]:
                            yield (v,u,h,k) if j else (u,v,h,k)
    for x in sorted(T):
        for u,v,h,k in set(han(x,x)):
            refs = [loc(x,a) for a in (u,v) if loc(x,a)]
            add(x,'释字互参',u,v,h,k,' / '.join(['词表汉释 '+x+u+v]+refs),
                '今译同字只供检索，不能单凭汉译证明构形。')

    def cut_support(x,y,t):
        refs = []
        for a,b,l in cuts[x]:
            for c,d,m in cuts[y]:
                if (a,b)[t]==(c,d)[t]:
                    refs.append(l+' '+a+b+' / '+m+' '+c+d)
        for a,b,l in cuts[y]:
            if (a,b)[t]==x:
                refs.append(y+' '+l+' '+a+b)
        for a,b,l in cuts[x]:
            if (a,b)[t]==y:
                refs.append(x+' '+l+' '+a+b)
        return '、'.join(sorted(set(refs)))
    def onset(x):
        return p[x][0],g[x][0]
    def rime(x):
        return p[x][1],g[x][1],rh[x]
    onset_index,rime_index = defaultdict(set),defaultdict(set)
    for u in bank&dual:
        onset_index[onset(u)].add(u)
        rime_index[rime(u)].add(u)
    def voiced(x,part):
        # Demand an exact match in both transcription columns for one side,
        # and a difference in each column on the other side.
        for u in parts[part]&onset_index[onset(x)]:
            if p[u][1]!=p[x][1] and g[u][1]!=g[x][1]:
                yield u,0
        for u in parts[part]&rime_index[rime(x)]:
            if p[u][0]!=p[x][0] and g[u][0]!=g[x][0]:
                yield u,1
    def mix(x,y):
        for i in range(1,len(z[x])):
            h,k = z[x][:i],z[x][i:]
            for j in (0,1):
                a,b = (k,h) if j else (h,k)
                related = [u for u in parts[a]-{x} if own[x,u] or term[x,u] and co[x,u]]
                if not related:
                    continue
                options = set(voiced(y,b))
                for u in related:
                    for v,t in options:
                        if u==v:
                            continue
                        support = cut_support(x,v,t)
                        if support or (len(options)==1 and term[x,u] and co[x,u]):
                            yield u,v,h,k,j,t,support
    def joint(x,y,back):
        for i in range(1,len(z[x])):
            h,k = z[x][:i],z[x][i:]
            a,b = (k,h) if back else (h,k)
            vv = [v for v in parts[b]&rime_index[rime(y)]
                  if p[v][0]!=p[x][0] and g[v][0]!=g[x][0]]
            if not vv:
                continue
            for u in parts[a]&onset_index[onset(x)]:
                if p[u][1]==p[y][1] or g[u][1]==g[y][1]:
                    continue
                for v in vv:
                    if v!=u:
                        yield u,v,h,k
    for x in sorted(dual&T):
        for u,v,h,k,j,t,ev in mix(x,x):
            reason = loc(x,u)+' / '+v+(' 同余音 ' if t else ' 同声母 ')+(ev or '另一段只得一字')
            kind = '词书同见' if not ev else '释文同切'
            a,b = (v,u) if j else (u,v)
            add(x,kind,a,b,h,k,reason,
                '只用一个音类，另一段取自释文或同词字。第二切还可只标大类。')
        for back in (False,True):
            for u,v,h,k in joint(x,x,back):
                ev = ' / '.join(filter(None,[cut_support(x,u,0),cut_support(x,v,1)]))
                if not ev:
                    continue
                a,b = (v,u) if back else (u,v)
                add(x,'后取声母' if back else '前取声母',a,b,h,k,ev,'相合不等于原切。')

    def control(fn,test,key):
        # For each focal graph use all labels in its stratum, including its
        # own. Each graph contributes at most one success for a given label.
        strata = defaultdict(list)
        for x in sorted(test):
            strata[key(x)].append(x)
        expected,actual = Fraction(),set()
        for s in strata.values():
            for x in s:
                accepted = {y for y in s if any(fn(x,y))}
                if x in accepted:
                    actual.add(x)
                expected += Fraction(len(accepted),len(s))
        print(fn.__name__,len(test),groups(actual),'层内均数',float(expected))
    control(match,T,lambda x:(len(z[x]),bool(other[x])))
    control(han,T,lambda x:(len(z[x]),bool(gloss.get(x))))
    control(mix,T&dual,lambda x:(len(z[x]),rh[x][1]))
    for back in (False,True):
        def complete(x,y):
            return joint(x,y,back)
        print('后取声母' if back else '前取声母')
        control(complete,T&dual,lambda x:(onset(x),rh[x][1]))
    return {'links':sorted(keep),'lexical_trials':trials}


def verify():
    assert (len(T),len(H),len(A))==(283,109,38)
    links,trials = read('links'),read('lexical_trials')
    for name,rows in (('links',links),('lexical_trials',trials)):
        assert all(list(r)==HEADERS[name].split() for r in rows)
        assert len(rows)==len({tuple(r.values()) for r in rows})
        for r in rows:
            x,u,v = r['字'],r['前字'],r['后字']
            assert r['分层']==TIER[x] and len({x,u,v})==3
            assert u in VALID and v in VALID and r['前段'] and r['后段']
            assert r['前段']+r['后段']==FOCAL[x]['构件序']
        print(name,len(rows),groups({r['字'] for r in rows}))
    assert len(links)==46 and groups({r['字'] for r in links})==(29,5,1)
    assert len(trials)==119 and groups({r['字'] for r in trials})==(57,28,8)
    for r in links:
        assert r['本音']==FOCAL[r['字']]['李栏']
        assert r['前段'] in r['前字原序'] and r['后段'] in r['后字原序']
        assert r['依据'] and r['限度']
    def identity(r,kind):
        return tuple(r[c] for c in ('字','前字','后字','前段','后段',kind))
    promoted = {identity(r,'取舍') for r in trials if r['取舍']!='留查'}
    assert promoted=={identity(r,'途径') for r in links if r['途径'].startswith('双词')}
    assert {r[0] for r in promoted}==set('𗛽𗖔𘚺𗺛')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    if args.write and not args.inputs:
        parser.error('--write requires --inputs DIR')
    if args.inputs:
        for name,rows in build(args.inputs).items():
            buf = io.StringIO()
            w = csv.writer(buf,delimiter='\t',lineterminator='\n')
            w.writerow(HEADERS[name].split())
            w.writerows(rows)
            path = DIR/(name+'.tsv')
            if args.write:
                path.write_text(buf.getvalue(),encoding='utf8',newline='\n')
            assert path.read_text(encoding='utf8')==buf.getvalue(),name
    verify()


if __name__=='__main__':
    main()
