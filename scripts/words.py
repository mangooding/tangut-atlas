"""Whole-word substitutions, adjacent glosses and residual graphs (v1.6).
Python 3.10+, standard library only. All inputs are local and pinned.
"""
import argparse
import csv
import gzip
import io
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

from bridges import partition
from extend import DIR, VALID, read, split
from revisit import inputs

TIER = {r['字']:r['分组'] for r in read('sixth') if not r['取件途径']}
T = set(TIER)
H = {x for x in T if TIER[x]!='余'}
A = {x for x in T if TIER[x]=='少'}
HEADERS = {
    'word_changes':'甲词 乙词 操作 所去 所增 部位 甲词序 乙词序 甲译 乙译 李栏 龚栏 三宅栏 李比 龚比 三宅比 反序李比 甲一序 甲二序 乙一序 乙二序 依据 同改字对 其中李栏可比 其中李栏全同 甲词GHC 乙词GHC',
    'word_abb':'词序 词 译语 前字序 重字序 可取前段 余段 李读 龚读 韵调 文海位 切语 承自 重见 词GHC',
    'word_frames':'字 对字 词序 对序 词 对词 译语 词位 共段 李栏 龚栏 三宅栏 韵调同 新同音 旧同音 词GHC 对词GHC',
    'word_transfer':'甲词 乙词 甲词序 乙词序 所去 所增 原部位 甲字 乙字 甲序 乙序 甲释 乙释 李栏 实位 同位 余字 分组 甲词例 乙词例',
    'word_tests':'项目 可试 实得 其中疑难 其中少证 对照均数 计量及限制',
    'word_cases':'字 途径 前字 后字 前段 后段 前字原序 后字原序 词序 旁序 分组 定位 限度',
}


def pieces(s):
    return {s[i:j] for j in range(1,len(s)+1) for i in range(j)}


def alternate(s):
    # Only accept one complete tree with numeric Tangut component leaves.
    # The resulting strings test sensitivity to the alternative IDS column.
    seq = ''
    need = 1
    for c in s or '':
        if not need:
            return ''
        if '\u2ff0'<=c<='\u2ffb':
            need += 2 if c in '⿲⿳' else 1
        elif 0x18800<=ord(c)<=0x18aff:
            need -= 1
            seq += c
        else:
            return ''
    return seq if not need else ''


def terms(words,z):
    d = defaultdict(list)
    for i,r in enumerate(words,1):
        w = r['word']
        if len(w)>=2 and set(w)<=z.keys():
            d[w].append(i)
    return d


def changes(z,lex):
    # One contiguous edit at any position, at least one unchanged component.
    # For a replacement strip unchanged ends from both sides of the edit.
    # Fix orientation by length and Unicode order, not by proposed chronology.
    ctx = defaultdict(set)
    for x,s in z.items():
        for j in range(len(s)+1):
            for i in range(j+1):
                if i or j<len(s):
                    ctx[s[:i],s[j:]].add((s[i:j],x))
    mods = defaultdict(lambda:defaultdict(set))
    for bucket in ctx.values():
        for (a,x),(b,y) in combinations(sorted(bucket,key=lambda p:(len(p[0]),p)),2):
            if a==b or (a and (a[0]==b[0] or a[-1]==b[-1])):
                continue
            mods[x][a,b].add(y)
    def location(x,y,a,b):
        s = z[x]
        return ''.join('首' if not i else '末' if i+len(a)==len(s) else '中'
                       for i in range(len(s)-len(a)+1)
                       if s[i:i+len(a)]==a and s[:i]+b+s[i+len(a):]==z[y])
    hits = set()
    for v in sorted(lex):
        if len(set(v))<2:
            continue
        for a,b in set.intersection(*(set(mods[x]) for x in v)):
            for ys in product(*(mods[x][a,b] for x in v)):
                w = ''.join(ys)
                if w in lex and len(set(w))>=2:
                    hit = v,w,a,b,'/'.join(location(x,y,a,b) for x,y in zip(v,w))
                    hits.add(hit)
    used = {(a,b) for v,w,a,b,pos in hits}
    total = {k:{(x,y) for x in mods for y in mods[x].get(k,())} for k in used}
    return hits,total


def classify(a,b,g,m,rh):
    if not set(a+b)<=g:
        return '缺'
    if all(m[x]==m[y] and rh[x]==rh[y] for x,y in zip(a,b)):
        return '全同'
    if all(m[x][1]==m[y][1] and rh[x]==rh[y] for x,y in zip(a,b)):
        return '余音韵调同'
    if all(rh[x][0]==rh[y][0] for x,y in zip(a,b)):
        return '韵号同'
    return '异'


def build(base):
    z,rr,li,words,excerpts = inputs(base)
    wh = {r['char']:r for r in json.load(gzip.open(base/'wenhai.json.gz'))['heads']}
    raw = {a[0]:a[7] for a in json.load(gzip.open(base/'entries.json.gz'))['rows']}
    tin = json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']
    assert set(z)==VALID
    alt = {**z,**{r['字']:alternate(r['结构']) for r in tin if alternate(r['结构'])}}
    assert len(alt)==6164 and sum(z[x]!=alt[x] for x in z)==641
    lex = terms(words,z)
    broad = terms(words,alt)
    assert len(lex)==18243 and len(broad)==18267
    p = {x:split(li.get(x,'')) for x in z}
    g = {x:split(raw[x][1].replace('ˑ','ꞏ')) if x in raw else ('','') for x in z}
    m = {x:partition(raw[x][3],3) if x in raw else ('','') for x in z}
    rh = {}
    for x in z:
        rows = {(r[22],r[23]) for r in rr[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(rows)==1:
            rh[x] = next(iter(rows))
    good = {x for x in rh if p[x][0] and p[x][1][-1]==rh[x][1]}
    dual = {x for x in good if g[x][0] and g[x][1][-1]==rh[x][1]}
    mi = {x for x in good if m[x][0]}
    assert (len(good),len(dual),len(mi))==(5680,5583,5457)
    systems = ((good,p),(dual,g),(mi,m))
    out = {k:[] for k in HEADERS}
    def label(s):
        return '、'.join(words[i-1]['explanationCN'] for i in broad[s])
    def indices(s):
        return '、'.join(map(str,broad[s]))
    def ghc(s):
        return '、'.join(words[i-1].get('GHC','') for i in broad[s])
    def sounds(seq):
        return [' '.join(''.join(table[x]) if x in pool else '—' for x in seq)
                for pool,table in systems]
    def score(name,den,obs,note,avg=None):
        n = [obs,'',''] if isinstance(obs,int) else [len(obs),len(obs&H),len(obs&A)]
        out['word_tests'].append([name,den,*n,'' if avg is None else f'{float(avg):.7f}',note])
    hits,count = changes(z,lex)
    extra,count2 = changes(alt,broad)
    assert all(len(a)==len(b)==2 for a,b,*_ in hits | extra)
    for k in sorted(hits|extra):
        a,b,u,v,pos = k
        basis = '两表' if k in hits&extra else '本表' if k in hits else '异拆'
        data = z if k in hits else alt
        pairs = (count if k in hits else count2)[u,v]
        both = {(x,y) for x,y in pairs if {x,y}<=good}
        equal = sum(p[x]==p[y] and rh[x]==rh[y] for x,y in both)
        row = [a,b,'换' if u else '加',u,v,pos,indices(a),indices(b),label(a),label(b),*sounds(a+b)]
        row.extend(classify(a,b,pool,table,rh) for pool,table in systems)
        row.append(classify(a,b[::-1],good,p,rh))
        row.extend([*(data[x] for x in a+b),basis,len(pairs),len(both),equal,ghc(a),ghc(b)])
        out['word_changes'].append(row)
    for name,bucket,store in [('本表',hits,lex),('异拆',extra,broad)]:
        for lo,sub in [('双字',2),('长词',3)]:
            allowed = {w for w in store if min(len(w),3)==sub and len(set(w))>=2}
            for mode in ['加','换']:
                result = [h for h in bucket if h[0] in allowed and bool(h[2])==(mode=='换')]
                score(name+lo+mode,len(allowed),len(result),'词种为分母，整词同一改法计一次。全同字叠词排除。')
    for op in ('加','换'):
        rows = [r for r in out['word_changes'] if r[2]==op and r[21]!='异拆']
        n = sum(r[13]!='缺' for r in rows)
        for col,method in [(13,'顺序'),(16,'乙词倒序')]:
            score(op+method,n,sum(r[col]=='全同' for r in rows),'两处李栏读音及韵调均同。倒序为位置对照，不以乙词逆序也见为条件。')
    score('涉及余字',len(T),T & set(''.join(a+b for a,b,*_ in hits|extra)),'两法合并，按字计。')
    # Apply attested word edits to individual signs in either direction.
    # Keep the complete plant/animal series for checking unsuccessful matches.
    gl = {r['字']:r.get('释义','') or '' for r in tin}
    ex = defaultdict(list)
    for term,nums in lex.items():
        for x in set(term):
            j = nums[0]
            ex[x].append(f"{j}{term}（{words[j-1]['explanationCN']}）")
    strict,loose = set(),set()
    for a,b,u,v,pos in sorted(hits):
        for x,y in sorted(count[u,v]):
            overlap = T & {x,y}
            if not overlap and (a,b)!=('𗼺𘏎','𗽄𘏯'):
                continue
            s = z[x]
            loc = ''.join('首' if not i else '末' if i+len(u)==len(s) else '中'
                          for i in range(len(s)-len(u)+1)
                          if s[i:i+len(u)]==u and s[:i]+v+s[i+len(u):]==z[y])
            assert loc
            fits = any(all(l in q for q in pos.split('/')) for l in loc)
            loose.update(overlap)
            if fits:
                strict.update(overlap)
            left = ''.join(sorted(overlap))
            out['word_transfer'].append([a,b,indices(a),indices(b),u,v,pos,x,y,z[x],z[y],
                gl.get(x,''),gl.get(y,''),sounds(x+y)[0],loc,int(fits),left,
                ''.join(TIER[t] for t in left),'、'.join(ex[x][:2]),'、'.join(ex[y][:2])])
    score('整词改法及单字同位',len(T),strict,'本表两词同一改法，双向检索单字。一个部位须同时符合两处，首中末按线性件序分。')
    score('整词改法及单字不限位',len(T),loose,'放开部位，含同位。兼列植栽及蚯蚓改法的全部字对供核反例。')
    assert strict=={'𗇚'} and len(loose)==10
    # Search repeated syllables in ABB, irrespective of Chinese translation.
    abb = sorted((s[0],s[1]) for s in lex if len(s)==3 and s[0]!=s[1]==s[2])
    def anchors(a,b):
        return [(z[b][:i],z[b][i:]) for i in range(1,len(z[b])) if z[b][:i] in z[a]]
    matched = 0
    expected = Fraction()
    for a,b in abb:
        s = a+b+b
        ref = wh.get(b,{})
        same = sorted({v['location'] for v in excerpts.values()
                       if s in v['text'] and v['work'] in ('同音','文海宝韵')})
        fit = anchors(a,b)
        matched += bool(fit)
        expected += Fraction(sum(bool(anchors(t,b)) for t,_ in abb),len(abb))
        out['word_abb'].append([indices(s),s,label(s),z[a],z[b],
            '、'.join(k for k,r in fit),'、'.join(r for k,r in fit),
            *sounds(b)[:2],'/'.join(rh.get(b,())),ref.get('pos',''),(ref.get('fanqie') or '')[:2],
            '' if ref.get('stated') else ref.get('via',''),'、'.join(same),ghc(s)])
    score('叠词取首',len(abb),matched,'B首段来自A，余段非空。交换全部词的A槽位，重复的字按词位保留。',expected)
    # When B repeats in two words, count the two slots separately here too.
    # Sum over all triples of slots with distinct B's, and all eligible shared tails.
    num = 0
    observed = 0
    opportunities = 0
    for trip in combinations(abb,3):
        if len({b for a,b in trip})<3:
            continue
        possible = set.intersection(*({z[b][j:] for j in range(1,len(z[b]))} for a,b in trip))
        for tail in possible:
            opportunities += 1
            def test(x,b):
                return z[b][:-len(tail)] in z[x]
            observed += all(test(a,b) for a,b in trip)
            options = [[i for i,(x,_) in enumerate(abb) if test(x,b)] for a,b in trip]
            num += sum(len(set(idx))==3 for idx in product(*options))
    n = len(abb)
    score('三个异B同尾',opportunities,observed,'先穷举三个不同B及其共尾，保持B不动，全部A槽位无放回重排。非预设检验。',
          Fraction(num,n*(n-1)*(n-2)))
    # One changed slot in a word, identical verbatim (nonempty) Chinese gloss.
    slots = defaultdict(set)
    partners = defaultdict(set)
    for w,nums in lex.items():
        for i,x in enumerate(w):
            for j in nums:
                d = words[j-1]['explanationCN'].strip()
                if d:
                    slots[w[:i],w[i+1:],d].add((j,x))
            if x in T:
                partners[x].update(set(w)-{x})
    for (l,r,d),entries in slots.items():
        for i,x in entries:
            if x not in T:
                continue
            for j,y in entries:
                if x==y:
                    continue
                common = sorted(pieces(z[x]) & pieces(z[y]),key=lambda a:(-len(a),a))
                def row(a,k):
                    return '/'.join(rr[a][0][k:k+3]) if rr[a] else ''
                out['word_frames'].append([x,y,i,j,l+x+r,l+y+r,d,len(l)+1,' '.join(common),
                    *sounds(x+y),int(rh[x]==rh[y]) if {x,y}<=rh.keys() else '',
                    row(x,12)+' '+row(y,12),row(x,16)+' '+row(y,16),words[i-1]['GHC'],words[j-1]['GHC']])
    out['word_frames'].sort()
    score('同位同译',len(T),{row[0] for row in out['word_frames']},'限同长度、同词位、字面汉译全同，只改此字。')
    score('同位同译同读',len(T),{row[0] for row in out['word_frames']
          if classify(row[0],row[1],good,p,rh)=='全同'},'另需李栏读音、韵号、声调一致。')
    # How often can a lexical companion and a distinct homophone supply the halves?
    parts = defaultdict(set)
    for y,s in z.items():
        for seg in pieces(s):
            parts[seg].add(y)
    pool = T & good
    layers = defaultdict(set)
    for x in pool:
        layers[len(z[x]),rh[x][1]].add(x)
    eligible = set()
    expected = Fraction()
    candidates = defaultdict(set)
    for x in sorted(T):
        for i in range(1,len(z[x])):
            h,k = z[x][:i],z[x][i:]
            for a,b in ((h,k),(k,h)):
                for y in partners[x]&parts[a]:
                    candidates[x].update((parts[b]&good)-T-{y})
        if x in pool:
            labels = {(p[v],rh[v]) for v in candidates[x]}
            layer = layers[len(z[x]),rh[x][1]]
            if (p[x],rh[x]) in labels:
                eligible.add(x)
            expected += Fraction(sum((p[j],rh[j]) in labels for j in layer),len(layer))
    score('同词字供形及他字同音',len(pool),eligible,'同词字取一段，另一段出自239字外同读同韵调字。按件数及调分层换目标读音及韵号。',expected)
    assert eligible=={'𗃚'}
    # Editorial readings. The cited positions and segment boundaries are checked,
    # but deciding whether two senses are related is a separate judgement.
    def case(x,method,u,v,i,number,refs,ev,limit):
        a,b = z[x][:i],z[x][i:]
        assert x in T and len({x,u,v})==3 and a and b and a in z[u] and b in z[v]
        assert x in words[number-1]['word'] and {u,v}&set(words[number-1]['word'])
        assert all(set(words[j-1]['word'])&{u,v} for j in refs)
        out['word_cases'].append([x,method,u,v,a,b,z[u],z[v],number,'、'.join(map(str,refs)),TIER[x],ev,limit])

    case('𗀗','凝融对读','𗀞','𗬚',2,8411,[2425],
         '𗬚𗀗晒化，𗍋𗀞凝结。《文海》刻①77B22b见后词。凝、融只换右下。',
         '𗀐寒亦能供前段。二义相对只能用来查形。')
    case('𗃚','词伴同音','𗃠','𗹋',1,10550,[],
         '《圣立义海》立⑤11A5两见𗹋𗃚。𗃠与本字旧《同音》18A78、77同Ⅲ182，新版20B58、57相邻。李、龚栏同读ne̱j2。',
         '首段仅一笔。𗃠皇城与聵同音，词义无涉。')
    case('𗇚','词伴与整词换件','𗇛','𘛙',1,1173,[1174],
         '词序1173菜名、1174螢火。末件互换，同11333植栽与11460蚯蚓。另有𘔕、𘔙草名与虫名同读。',
         '本例上下，所比两词左右。转用仅据件序。𘂜汉为反例，𘚴单字释虫名与词序17106松鼠亦有出入。')
    case('𗍇','叠式互校','𗍗','𗎎',2,2458,[2662],
         '《文海》刻①62B72a黑參參、14B13b冷颼颼。词序9660白皚皚同用末二件。',
         '末段取重复位置的对照字，三例无年代方向。第59韵不同于第9韵。')
    case('𗎎','叠式互校','𗎒','𘇨',1,2662,[9660],
         '《文海》刻①14B13b和14B31b，冷颼颼与白皚皚。龚栏两字同余音iwe1。',
         '𘇨又用本字作切下字。只作互校，不能把两方向都当作造字过程。')
    case('𗍉','词伴与字书','𗍂','𗠓',2,2423,[2407,5579],
         '𗍂喉、𗠓噎，《同音》丁10A133背隐同见𗠓𗱩𗍂，词序2423塞噎和5579噎塞可参。',
         '背隐邻见未必同条。𗍞贪食也有前两件。')
    case('𗯂','词伴与少见共段','𗯌','𗎬',1,8830,[2710,2725],
         '《同音》丁12B46背隐及词序8830见𗯌𗯂臭屁。末两件仅本字及𗎬肛有，词序2710肛肠、2725肛门。',
         '中件也见于𗯌，分界可移动。𗎬为三件并列，本字外围另有𘢦。')
    case('𗺸','词伴补左','𗉝','𘙆',1,10923,[16910],
         '《文海》刻①40A41a释见草，词序10923草籽。右侧取𘙆，见N5305页95第81条。',
         '右有前说，左为本次试比。𘤃多见，不能说原书指定了𗉝。')
    case('𘀣','词伴与字书','𘀟','𗓳',1,12117,[12106],
         '𘀟𘀣腹膏。𘀟腹和𗓳肥胖又同见《文海》刻③4B71a释𘇌，及腹边肥肉。',
         '本字在此释中未见。脂肪、肥沃等字亦有末件。')
    case('𘀣','词伴与类义','𘀟','𘙆',1,12117,[16891,16910],
         '𘀟取腹字左边，𘙆见乳脂和脂肪二词，右侧又见于籽。',
         '与取𗓳同一分界。不能确定原来采用哪一个肥脂义字。')
    case('𗴅','词伴换件试比','𗳿','𗉡',1,9635,[9627,1658],
         '𗳿𗴅险阻，𗳿见险坡。𗉡参差与𗴅只换首件，李栏kiew2、kie2同声同调。',
         '综合韵45、9有别，不得作同韵。另可取偏斜字。')
    case('𗴅','词伴换件试比','𗳿','𘁩',1,9635,[9627,12255],
         '𗳿险坡与𘁩偏斜。𘁩同样读k声上调，取末件。',
         '义类关联较弱，两式互不独立。第97韵不能给出本字余音。')
    case('𘘎','词伴与类义','𘘏','𘍄',1,14427,[14428,16009],
         '《文海》刻①88A31a释𘘎又见𘍄。诅咒、诅咒骂两词用𘍄𘘎。𘘏见作祟，同以𘨲在左下。',
         '以作祟与诅咒相连仅属义类推拟。另有𗢥蛊惑可作比较。')
    out['word_cases'].sort()
    assert parts['𘤃𘡤']=={'𗯂','𗎬'}
    assert parts['𘡊𘢓']==set('𗍇𗎎𗘓𘇨')
    assert parts['𘠀𘤞']==set('𗀗𗀞𗀐')
    for loc,chars in [('立⑤11A5','𗹋𗃚'),('同音丁10A133 背隐','𗠓𗱩𗍂'),('同音丁12B46 背隐','𗯌𗯂'),
                      ('文海刻①40A41a','𗺸𗉝'),('文海刻③4B71a','𘀟𗓳'),('文海刻①88A31a','𘍄𘘎')]:
        assert any(v['location']==loc and set(chars)<=set(v['text']) for v in excerpts.values())
    score('词字取件试案',len(T),{r[0] for r in out['word_cases']},'人工选列，义类与音形的限度见逐案说明。')
    return out


def check():
    assert (len(T),len(H),len(A))==(239,97,32)
    for name,header in HEADERS.items():
        data = read(name)
        assert data and all(list(r)==header.split() and None not in r.values() for r in data)
        print(name,len(data))
    cases = read('word_cases')
    z = {r['字']:r['原构件序'] for r in read('sixth')}
    for row in cases:
        x = row['字']
        assert x in T and row['分组']==TIER[x]
        assert row['前段']+row['后段']==z[x]
        assert row['前段'] in row['前字原序'] and row['后段'] in row['后字原序']
    assert (len(cases),len({r['字'] for r in cases}))==(13,11)
    transfer = read('word_transfer')
    plant = [r for r in transfer if r['甲词']=='𗼺𘏎']
    assert len(plant)==11 and sum(int(r['同位']) for r in plant)==7
    assert set(''.join(r['余字'] for r in transfer if r['同位']=='1'))=={'𗇚'}
    assert len(set(''.join(r['余字'] for r in transfer)))==10
    abb = read('word_abb')
    assert len(abb)==22 and sum('𘡊𘢓' in r['余段'] for r in abb)==3
    updates = read('word_changes')
    primary = [r for r in updates if r['依据']!='异拆']
    assert Counter(r['操作'] for r in primary)=={'加':11,'换':91}
    old = {(r['短词'],r['长词'],r['所加']) for r in read('paired_words')}
    assert {(r['甲词'],r['乙词'],r['所增']) for r in primary if r['操作']=='加' and
            all('首' in q for q in r['部位'].split('/'))}==old
    assert all(not set(r['甲词']+r['乙词'])&T for r in updates)
    assert all(int(r['同改字对'])>=int(r['其中李栏可比'])>=int(r['其中李栏全同']) for r in updates)
    print('整词、叠词、同位词及试案通过')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('Run without -O')
    if args.write and not args.inputs:
        parser.error('--write requires --inputs')
    if args.inputs:
        for name,rows in build(args.inputs).items():
            f = io.StringIO()
            writer = csv.writer(f,delimiter='\t',lineterminator='\n')
            writer.writerow(HEADERS[name].split())
            writer.writerows(rows)
            dst = DIR/(name+'.tsv')
            if args.write:
                dst.write_text(f.getvalue(),encoding='utf8',newline='\n')
            if dst.read_text('utf8')!=f.getvalue():
                raise ValueError(name)
    check()


if __name__=='__main__':
    main()
