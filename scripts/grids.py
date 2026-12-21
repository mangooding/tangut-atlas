"""Second test of the sound grids and the 294 unresolved graphs. No network."""
import argparse
import csv
import gzip
import io
import json
import re
import unicodedata as ud
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path

from extend import B, DIR, PATCH, VALID, read, split
from matrix import HARD, RARE, FAMILIES, cat, one_swap
from revisit import inputs

ALL = {r["字"] for r in read("fourth") if not r["取件途径"]}
H = HARD & ALL
R = RARE & ALL
CROSS = set("𗄃𗘌𗄅𗡮𗄍𗋂")
HEAD = "𘠊𘡃"
END = "𘢌"
NAMES = {
    'supplement': '字 途径 前字 后字 前段 后段 前字原序 后字原序 参照 定位 限制',
    'corner': '方向 待测 甲 乙 丙 所拟 综合韵 调 本栏 结果 拟序',
    'corner_counts': '方向 三字路径 缺形 无可比音 可核路径 可核字 命中字 命中路径',
    'offset': '条件 可比字 异声对 两列 两列调合 两列严合 三列 三列调合 三列严合',
    'offset_examples': '条件 前加 后加 前行 后行 共段 前字 后字 前读 后读 韵调同 余音同',
    'parallel': '首段 本字 末段 后字 本音 后音 后字原序 后字所去 取形 同取法同声类另例',
    'repairs': '字 码位 原状态 原式 上字 下字 上字序 下字序 取上 取下 位置 明载 承自',
    'contexts': '字 共形例甲 共形例乙 所同 词伴 词伴位置 词序甲 词序乙 同译',
    'spellings': '字 来源号 本栏 对音字 李栏概况 同音形邻 同号别字',
    'labials': '字 合编 位序 甲上 甲下 乙上 乙下 末件 甲下含末件 甲上含首段 韵 调 李栏',
    'forty': '字 本序 索栏 新版声类 旧版声类 一换有音字数 可比较的同位词对 同位同译 双来源试案',
    'fifth': '字 分层 构件序 李栏 龚栏 途径 词例旁证 有头字 有明切 原切能拼',
}


def corners(Z, m, good, rh, out, rev):
    # Read three attested corners before looking at the fourth, including failures.
    rows = defaultdict(dict)
    cols = defaultdict(dict)
    direction = "逆" if rev else "正"
    for x,z in sorted(Z.items()):
        for i in range(1,len(z)):
            h,k = (z[i:],z[:i]) if rev else (z[:i],z[i:])
            assert k not in rows[h]
            rows[h][k] = cols[k][h] = x
    def tail(x):
        return m[x][1],rh[x]
    nr = Counter()
    known, hits = set(), set()
    for h,row in rows.items():
        for k,b in row.items():
            if b not in good:
                continue
            aa = [a for a in row.values() if a in good and m[a][0]==m[b][0] and tail(a)!=tail(b)]
            if not aa:
                continue
            for g,c in cols[k].items():
                if c not in good or m[b][0]==m[c][0] or tail(b)!=tail(c):
                    continue
                for a in aa:
                    if a==c:
                        continue
                    j = Z[a][:-len(h)] if rev else Z[a][len(h):]
                    guess = m[c][0]+m[a][1]
                    x = rows[g].get(j)
                    if not x:
                        nr["缺"] += 1
                        continue
                    if x in (a,b,c):
                        continue
                    status = "无可比音"
                    if x in good:
                        known.add(x)
                        s,t = m[x][0]==m[c][0], tail(x)==tail(a)
                        status = ("皆异","仅余音","仅声母","全合")[2*s+t]
                        if s and t:
                            hits.add(x)
                    nr[status] += 1
                    out['corner'].append([direction,x,a,b,c,guess,*rh[a],''.join(m[x]),status,Z[x]])
    path = sum(nr.values())
    out['corner_counts'].append([direction,path,nr["缺"],nr["无可比音"],
        path-nr["缺"]-nr["无可比音"],len(known),len(hits),nr["全合"]])


def shifted(Z,m,g,rh,name,out):
    """x = prefix + core, y = core + suffix. No choice of core based on sound."""
    starts = defaultdict(list)
    for y in sorted(g):
        for i in range(1,len(Z[y])):
            starts[Z[y][:i]].append(y)
    # Store a single triple until another column occurs.
    first, repeat = {}, defaultdict(list)
    total = 0
    for x in sorted(g):
        for i in range(1,len(Z[x])):
            h,k = Z[x][:i],Z[x][i:]
            for y in starts[k]:
                if m[x][0]==m[y][0]:
                    continue
                total += 1
                key = h,Z[y][len(k):],m[x][0],m[y][0]
                if key in first:
                    if key not in repeat:
                        repeat[key].append(first[key])
                    repeat[key].append((k,x,y))
                else:
                    first[key] = (k,x,y)
    counts = [name,len(g),total]
    keep = set()
    for n in (2,3):
        tried = tone = hit = 0
        for key,rows in repeat.items():
            for cells in combinations(rows,n):
                if len({v for k,x,y in cells for v in (x,y)})!=2*n:
                    continue
                tried += 1
                if not all(rh[x][1]==rh[y][1] for k,x,y in cells):
                    continue
                tone += 1
                if any((m[x][1],rh[x])!=(m[y][1],rh[y]) for k,x,y in cells):
                    continue
                if len({(m[x][1],rh[x]) for k,x,y in cells})!=n:
                    continue
                hit += 1
                keep.update((*key,k,x,y) for k,x,y in cells)
        counts.extend([tried,tone,hit])
    out['offset'].append(counts)
    # Also report rows with the same added sequences regardless of readings.
    for (h,d,u,v),(k,x,y) in first.items():
        if h==HEAD and d==END:
            keep.add((h,d,u,v,k,x,y))
    for h,d,u,v,k,x,y in sorted(keep):
        out['offset_examples'].append([name,h,d,u,v,k,x,y,''.join(m[x]),''.join(m[y]),
            int(rh[x]==rh[y]),int(m[x][1]==m[y][1])])


def analogues(Z,m,rh,out):
    # Full set of offcuts for the 34 six-family cases that have a remainder.
    # Compare with the independently retrieved matching donors in tails.tsv.
    parts = []
    for row in read('tails'):
        h,x,k = row['首段'],row['字'],row['末段']
        assert Z[x]==h+k and x in FAMILIES[h]
        for y in row['合读后字']:
            assert m[x][1]==m[y][1] and rh[x]==rh[y]
            s = Z[y]
            for i in range(len(s)-len(k)+1):
                if s[i:i+len(k)]!=k:
                    continue
                a,b = s[:i],s[i+len(k):]
                kind = "全" if not a+b else "中" if a and b else "末" if a else "首"
                parts.append((h,x,k,y,''.join(m[x]),''.join(m[y]),s,a+'□'+b,kind))
    groups = defaultdict(set)
    for h,x,k,y,f,g,s,cut,kind in parts:
        groups[h,m[y][0],cut].add(x)
    for h,x,k,y,f,g,s,cut,kind in parts:
        out['parallel'].append([h,x,k,y,f,g,s,cut,kind,cat(groups[h,m[y][0],cut]-{x})])


def contexts(words,Z,out):
    slots = defaultdict(set)
    for x,z in Z.items():
        if len(z)>=3:
            for i in range(len(z)):
                slots[z[:i]+'□'+z[i+1:]].add(x)
    ix = defaultdict(lambda:defaultdict(list))
    for i,row in enumerate(words,1):
        s = row['word']
        if len(s)!=2 or s[0]==s[1] or not set(s)<=VALID:
            continue
        for j in (0,1):
            ix[s[j]][j,s[1-j]].append(i)
    # Hold the target out. Its own gloss and word partners play no part.
    for pattern,chars in sorted(slots.items()):
        for x in sorted(chars&ALL):
            for a,b in combinations(sorted(chars-{x}),2):
                for j,t in sorted(ix[a].keys() & ix[b].keys()):
                    if t==x:
                        continue
                    for u in ix[a][j,t]:
                        for v in ix[b][j,t]:
                            p,q = (words[k-1]['explanationCN'].strip() for k in (u,v))
                            out['contexts'].append([x,a,b,pattern,t,"后" if j==0 else "前",
                                                    u,v,int(bool(p) and p==q)])


def raw_records(base,Z,out):
    with (base/'TangutIDS.txt').open(encoding='utf-8-sig') as f:
        ids = {r[1]:r[2] for r in csv.reader(f,delimiter='\t') if r}
    zz = {x:''.join(c for c in s if 0x18800<=ord(c)<=0x18aff) for x,s in ids.items()}
    zz.update(Z)
    raw = (base/'wenhai.json.gz').read_bytes()
    assert sha256(raw).hexdigest()=='0b770ad386dc6157aab220a6ec1f6fe9359a470fed66a62fab6742dbac580361'
    inv = {r['字']:r for r in read('inventory')}
    wh = defaultdict(list)
    for r in json.loads(gzip.decompress(raw))['heads']:
        x = r['char']
        if x in ALL:
            wh[x].append(r)
        if x not in zz or x not in inv or (x in VALID and x not in ALL):
            continue
        # Test only the two leading signs of the transcription after letter labels.
        # The full string is retained in the source. This is not a new critical edition.
        f = [v for v in (r['fanqie'] or '') if v not in 'abcd']
        if len(f)<2:
            continue
        u,v = f[:2]
        if u not in zz or v not in zz or len({x,u,v})<3:
            continue
        for i in range(1,len(zz[x])):
            h,k = zz[x][:i],zz[x][i:]
            if h in zz[u] and k in zz[v]:
                out['repairs'].append([x,inv[x]['码位'],inv[x]['状态'],ids.get(x,''),u,v,zz[u],zz[v],
                                       h,k,r['pos'],int(r['stated']),r['via']])
    return wh


def editions(base,Z,RW,L,entry,good,out):
    raw = (base/'unicode.txt').read_bytes()
    assert sha256(raw).hexdigest()=='ae440bd9bba89b2610cfe6b498ac462d2763dd32bfead8ac30d32988b5b67a27'
    src = {chr(int(a[2:],16)):b for a,t,b in csv.reader(
        (s for s in raw.decode().splitlines() if '\tkTGT_MergedSrc\t' in s),delimiter='\t')}
    def key(x):
        s = entry[x][5] if x in entry else ''
        return ud.normalize('NFD',s).rstrip('12')
    for x in sorted(R):
        k = key(x)
        others = {y for y in good-{x} if k and key(y)==k}
        links = set()
        tag,num = src[x].split('-',1)
        col = {'S1968':9,'L2008':6,'L1997':8,'N1966':10}.get(tag)
        if col:
            wanted = (tag[0] if tag!='N1966' else '')+num
            links = {y for y in RW if y!=x and any(v[col].upper()==wanted.upper() for v in RW[y])}
        counts = Counter(L[y] for y in others)
        if k or links:
            out['spellings'].append([x,src[x],entry[x][5],cat(others),
                '、'.join(f'{v}×{n}' for v,n in sorted(counts.items())),
                cat(y for y in others if one_swap(Z[x],Z[y])),cat(links)])
    # A single row of the dictionary can have two functions for its fanqie.
    # List every recorded A-pair for these endings, including counterexamples.
    for x in sorted(Z):
        for r in RW[x]:
            u,v,a,b = r[35:39]
            if u not in Z or v not in Z:
                continue
            k = Z[x][-1]
            if k not in '𘤘𘦛' and v not in '𘁂𘋮':
                continue
            out['labials'].append([x,r[33],r[0],u,v,a,b,k,int(k in Z[v]),
                                    int(Z[x][:-1] in Z[u]),r[22],r[23],L.get(x,'')])


def extra(base,Z,RW,L,P,rh,good,bank,words,E,out):
    entries = json.load(gzip.open(base/'entries.json.gz'))['rows']
    g = {a[0]:split(a[7][1].replace('ˑ','ꞏ')) for a in entries}
    var = {}
    for v,ids,*_ in entries:
        if v in VALID or not ids:
            continue
        refs = {chr(int(r[3][2:],16)) for r in RW[v] if r[3].startswith('U+')}
        if len(refs)!=1:
            continue
        y = refs.pop()
        if y not in bank or split(L.get(v,''))!=P[y] or not g[v][0] or g[v]!=g.get(y):
            continue
        need = 1
        for c in ids:
            if not need:
                break
            if c in '⿲⿳':
                need += 2
            elif c in '⿰⿱⿺⿸⿹⿻⿶⿷⿴⿵':
                need += 1
            elif 0x18800<=ord(c)<=0x18aff:
                need -= 1
            else:
                break
        else:
            if not need:
                var[v] = (y,''.join(c for c in ids if 0x18800<=ord(c)<=0x18aff))
    assert len(var)==124
    for x in sorted(ALL & good):
        for j in range(2,len(Z[x])):
            h,k = Z[x][:j],Z[x][j:]
            for v,(y,z) in sorted(var.items()):
                if k not in z or rh[y]!=rh[x] or P[x][1]!=P[y][1] or P[x][0]==P[y][0]:
                    continue
                for u in sorted(bank-{y}):
                    if Z[u].startswith(h) and P[x][0]==P[u][0] and P[x][1]!=P[u][1]:
                        out['supplement'].append([x,'异形取件',u,v,h,k,Z[u],z,y,
                           f"韵表 {RW[v][0][0]} → {RW[y][0][0]}，{L[u]} ＋ {L[v]}",
                           '须借正字核韵调。可另解为 𗶲 添一件。'])
    # Exploratory semantic rule, fitted after seeing the gloss for infection.
    t = json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']
    gloss = {r['字']:set(re.findall('[一-鿿]',r['释义'] or '')) for r in t}
    pairs = {r['word']:i+1 for i,r in enumerate(words) if len(r['word'])==2}
    for w,i in sorted(pairs.items()):
        x,u = w
        if x not in ALL or u not in VALID or u==x or w[::-1] not in pairs:
            continue
        loc = sorted({r['location'] for r in E.values() if r['work']=='文海宝韵'
                      and r['text'].startswith(x) and w[::-1] in r['text']})
        if not loc:
            continue
        for j in range(2,len(Z[x])):
            h,k = Z[x][:j],Z[x][j:]
            if not Z[u].startswith(h):
                continue
            for v in sorted(VALID-{x,u}):
                shared = gloss.get(v,set()) & gloss.get(x,set())
                if shared and Z[v].startswith(k):
                    out['supplement'].append([x,'倒序词',u,v,h,k,Z[u],Z[v],cat(shared),
                       f"词序 {pairs[w[::-1]]}、{i}，"+'、'.join(loc),
                       '仅凭现代释义共字选后字。传达与传染的语义距离待考。'])


def build(base):
    Z,RW,L,words,E = inputs(base)
    entry = {a[0]:a[7] for a in json.load(gzip.open(base/'entries.json.gz'))['rows']}
    P = {x:split(L.get(x,'')) for x in VALID}
    G = {x:split(entry[x][1].replace('ˑ','ꞏ')) if x in entry else ('','') for x in VALID}
    rh = {}
    for x in VALID:
        a = {(r[22],r[23]) for r in RW[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(a)==1:
            rh[x] = next(iter(a))
    qy = {x for x in VALID if any(r[21]=='QY' for r in RW[x])}
    def usable(m):
        return {x for x in rh if m[x][0] and m[x][1][-1]==rh[x][1]}
    good = usable(P)
    both = good & usable(G)
    assert (len(good),len(both))==(5680,5583)
    out = {k:[] for k in NAMES}
    for rev in (False,True):
        corners(Z,P,good,rh,out,rev)
    old = {**Z,**{x:a for x,(a,b) in PATCH.items()}}
    for name,z,m,g in [('校后',Z,P,good),('还原筑',{**Z,'𗄅':old['𗄅']},P,good),
                       ('去QY',Z,P,good-qy),('交集李',Z,P,both),('交集龚',Z,G,both)]:
        shifted(z,m,g,rh,name,out)
    analogues(Z,P,rh,out)
    contexts(words,Z,out)
    wh = raw_records(base,Z,out)
    editions(base,Z,RW,L,entry,good,out)
    extra(base,Z,RW,L,P,rh,good,good-qy-B,words,E,out)
    methods = defaultdict(set)
    for row in read('bridges')+[dict(zip(NAMES['supplement'].split(),a)) for a in out['supplement']]:
        methods[row['字']].add(row['途径'])
    for x in sorted(ALL):
        c = [r for r in out['contexts'] if r[0]==x]
        test = '、'.join(sorted(methods[x]))
        out['fifth'].append([x,'少' if x in R else '难' if x in H else '余',Z[x],L.get(x,''),
                             entry[x][1] if x in entry else '',test,len(c),int(bool(wh[x])),
                             int(any(r['stated'] for r in wh[x])),int(any(r[0]==x for r in out['repairs']))])
        if x in R:
            def tone(i):
                return '、'.join(sorted({r[i] for r in RW[x] if r[i]}))
            out['forty'].append([x,Z[x],entry[x][5] if x in entry else '',tone(13),tone(17),
                                 sum(one_swap(Z[x],Z[y]) for y in good),len(c),sum(r[-1] for r in c),test])
    return out


def verify():
    assert (len(ALL),len(H),len(R))==(294,113,40) and R<=H<=ALL
    for key,sub in [('forty',R),('fifth',ALL)]:
        assert len(read(key))==len(sub) and {r['字'] for r in read(key)}==sub
    gains = {r['字'] for r in read('bridges')}
    assert {r['字'] for r in read('supplement')}=={'𗷊','𗦩'}
    gains.update(r['字'] for r in read('supplement'))
    assert len(gains)==11
    assert len(read('strokes'))==40 and {r['字'] for r in read('strokes')}==R
    assert gains=={r['字'] for r in read('fifth') if r['途径']}
    for group in (ALL,H,R):
        print(len(group),'有试案',len(group&gains),'仍缺',len(group-gains))
    assert {r['字'] for r in read('forty') if r['同位同译']!='0'}=={'𗛽'}
    for row in read('corner_counts'):
        same = [r for r in read('corner') if r['方向']==row['方向']]
        good = [r for r in same if r['结果']!='无可比音']
        hits = [r for r in good if r['结果']=='全合']
        assert len(same)+int(row['缺形'])==int(row['三字路径'])
        assert len(good)==int(row['可核路径']) and len(hits)==int(row['命中路径'])
        assert len({r['待测'] for r in hits})==int(row['命中字'])
        assert not ALL & {r['待测'] for r in same}
    for r in read('offset_examples'):
        if r['条件']=='校后' and r['前行']=='tś' and r['后行']=='ś':
            assert r['前字'] in CROSS and r['后字'] in CROSS
            assert r['韵调同']==r['余音同']=='1'
    assert {(r['字'],r['同号别字']) for r in read('spellings') if r['同号别字']}=={('𗋧','𗋨'),('𗫘','𗫗'),('𗰶','𘄛')}
    for r in read('supplement'):
        z = next(a['构件序'] for a in read('fifth') if a['字']==r['字'])
        assert z==r['前段']+r['后段'] and r['前段'] in r['前字原序'] and r['后段'] in r['后字原序']
    for r in read('repairs'):
        assert r['取上'] in r['上字序'] and r['取下'] in r['下字序']
    print('声韵与逐字表核验通过')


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
