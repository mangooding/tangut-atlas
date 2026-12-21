"""Explore two-source hypotheses for the 294 remaining graphs. Python >=3.10.

Run without arguments for an internal audit. Supply --inputs DIR to replay the
search using the pinned files in legacy/inputs.tsv. Only --write changes data.
The comparisons are exploratory. Transcription columns are not independent
witnesses. The first three routes never mix columns within one spelling.
"""
import argparse
import csv
import gzip
import io
import json
import re
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from unicodedata import normalize

from extend import B, DIR, VALID, read, split
from revisit import I, STOP2, inputs

GROUP = {r['字']: r['分层'] for r in read('fourth') if not r['取件途径']}
T = set(GROUP)
HARD = {x for x in T if GROUP[x] in ('少', '难')}
RARE = {x for x in T if GROUP[x] == '少'}
FIELDS = ('字 分层 途径 前字 后字 前段 后段 前字原序 后字原序 本音 前音 后音 '
          '本字李音 李栏拼音 本字韵调 后字韵调 韵表行 定位 限制').split()
# Editorial notes attach to the outcomes, never to the donor indexes.
NOTES = {
    '𗑽': '李栏 a2 与 ja2 有别，Miyake 栏末数不可当作调号，二十种分配皆取同一末件。',
    '𗲪': '李栏 dź- 与 dz- 有别。新版《同音》同属Ⅵ，旧版分Ⅶ、Ⅵ。两种后字均可取。',
    '𗲣': '两路前字相异。𗟑、𗫔 全形一长一短且同音，不能作独立复证。',
    '𗏟': '前字省去两端。未见传本据此二字注音。',
    '𗹩': '前字取自词与释文，只采用《合编》乙切下字。词义未必可按字分配。',
    '𘇨': '下字与本字的余音在龚栏同作 iwe1，李栏次序有别。词与释文重见同一叠词。',
    '𘙹': '前字与本字同音。暴风与大风共一词位，不据此断二字同义。',
    '𘓑': '人、昏可会愚义。取件只据构件序和词条，读音不合反切分工。',
    '𗡻': '反例警戒。狗粪与恶犬虽可换件，两个词中狗的语法地位不同，恶与粪不因而同义。',
}


def partition(s, column):
    """Compare printed substrings, not phonemic identities across systems.

    Skip uncertain or missing forms and those lacking a written initial.
    In all columns w after another consonant goes with the remainder.
    """
    if column < 2:
        return split(s.replace('ˑ', 'ꞏ'))
    if not s or set('()/?<>') & set(s):
        return '', ''
    vowels = 'aeiouy' if column == 3 else 'aeiouəɪɯ'
    pattern = f'([^{vowels}w]+|w)(w?[{vowels}].*[1-4])'
    m = re.fullmatch(pattern, normalize('NFD', s))
    if not m:
        return '', ''
    return tuple(normalize('NFC', v) for v in m.groups())


def pairs(z, x, u, v):
    if len({x, u, v}) != 3:
        return
    for j in range(1, len(z[x])):
        h, k = z[x][:j], z[x][j:]
        if h in z[u] and k in z[v]:
            yield h, k


def phonetic(z, rh, bank, good, columns, model, internal):
    """Index independent donors. Swap intact ending profiles for a diagnostic.

    Within the 294, keep eligible length >=3, onsets and tone fixed. The null
    mean is a descriptive comparison after selection, not a significance test.
    """
    def valid(x):
        return all(model[i][x][0] and (i == 3 or model[i][x][1][-1] == rh[x][1])
                   for i in columns)

    def onset(x):
        return tuple(model[i][x][0] for i in columns)

    def tail(x):
        return tuple(model[i][x][1] for i in columns)

    first, last = defaultdict(set), defaultdict(set)
    by_head, by_tail = defaultdict(set), defaultdict(set)
    for y in bank:
        if not valid(y):
            continue
        s = z[y]
        for j in range(1, len(s) + 1):
            if internal:
                # Strictly inside, both ends omitted.
                if j < len(s):
                    for i in range(1, j - 1):
                        first[s[i:j], onset(y)].add(y)
            elif j >= 2:
                first[s[:j], onset(y)].add(y)
            for i in range(j):
                last[s[i:j], tail(y), rh[y]].add(y)

    for (segment, _), ys in first.items():
        by_head[segment].update(ys)
    for (segment, _, _), ys in last.items():
        by_tail[segment].update(ys)

    def candidates(x, other):
        a, b = onset(x), tail(other)
        for j in range(2, len(z[x])):
            h, k = z[x][:j], z[x][j:]
            for u in first[h, a]:
                if any(p == q for p, q in zip(tail(u), b)):
                    continue
                for v in last[k, b, rh[other]]:
                    if all(p != q for p, q in zip(onset(v), a)):
                        yield x, u, v, h, k

    eligible = {x for x in T & good if valid(x) and len(z[x]) >= 3}
    strata = defaultdict(list)
    for x in sorted(eligible):
        strata[onset(x), rh[x][1]].append(x)
    result = [p for x in sorted(eligible) for p in candidates(x, x)]
    mean = sum((Fraction(sum(any(candidates(x, y)) for x in xs for y in xs), len(xs))
                for xs in strata.values()), Fraction(0))
    print(columns, '可比、单字层、实得、层内换配均数', len(eligible),
          sum(len(xs) == 1 for xs in strata.values()), len({p[0] for p in result}), mean)

    # Post hoc masking exercise. Neither the target's reading nor any field
    # of its rhyme row is consulted in generating or ranking the prediction.
    offered = scored = 0
    hits = []
    for x in sorted(T):
        for j in range(2, len(z[x])):
            heads = by_head[z[x][:j]]
            initials = {onset(y) for y in heads}
            if len(initials) != 1:
                continue
            a, = initials
            votes = Counter((tail(v), rh[v]) for v in by_tail[z[x][j:]]
                            if all(p != q for p, q in zip(onset(v), a)))
            best = max(votes.values(), default=0)
            leaders = [b for b, n in votes.items() if n == best]
            if best < 2 or len(leaders) != 1:
                continue
            b, r = leaders[0]
            if not any(all(p != q for p, q in zip(tail(u), b)) for u in heads):
                continue
            offered += 1
            if x in eligible:
                scored += 1
                if (a, b, r) == (onset(x), tail(x), rh[x]):
                    hits.append((x, j, sum(votes.values()), len(votes), best))
    print(columns, '遮读给答切点、可比、命中（字、分界、后字数、选项、票数）', offered, scored, hits)
    return result


def build(base):
    z, rows, li, words, excerpts = inputs(base)
    with gzip.open(base / 'entries.json.gz') as f:
        entries = json.load(f)
    assert entries['systems'][:6] == ['li_fanwen', 'gong_huangcheng', 'gong_xun_202411',
                                       'miyake', 'kychanov', 'sofronov']
    raw = {r[0]: r[7] for r in entries['rows']}
    model = {i: {x: partition(r[i], i) for x, r in raw.items() if x in VALID}
             for i in (0, 1, 3, 4, 5)}
    rh = {}
    cuts = defaultdict(set)
    for x in VALID:
        rs = {(r[22], r[23]) for r in rows[x] if r[22].isdecimal() and r[23] in ('1', '2')}
        if len(rs) == 1:
            rh[x] = next(iter(rs))
        for r in rows[x]:
            for i in (27, 35, 37):
                u, v = r[i:i + 2]
                if u in VALID and v in VALID and len({x, u, v}) == 3:
                    loc = r[21] if i == 27 else r[33] + ('甲' if i == 35 else '乙')
                    cuts[x].add((loc, u, v))
    good = {x for x in rh if x in model[0] and model[0][x][0]
            and model[0][x][1][-1] == rh[x][1]}
    qy = {x for x in VALID if any(r[21] == 'QY' for r in rows[x])}
    bank = good - qy - B
    assert len(good) == 5680 and len(bank) == 5324 and not T & bank
    assert [raw[x][4:6] for x in '𗲪𗱽𘛱𗝪'] == [
        ['ndzan1', 'ndzan1'], ['ndzɪ1', 'ndzɪ1'], ['ngan1', 'khan1'], ['kan1', 'kan1']]
    assert [li[x] for x in '𗲪𗱽𘛱𗝪'] == ['dźã1', 'dzjɨ1', 'gã1', 'kã1']
    assert [(rows[x][0][13], rows[x][0][17]) for x in '𗲪𗱽'] == [('Ⅵ', 'Ⅶ'), ('Ⅵ', 'Ⅵ')]
    result = set()

    def add(tag, columns, x, u, v, h, k, loc):
        assert len({x, u, v}) == 3 and h + k == z[x]
        assert h in z[u] and k in z[v]
        triple = x, u, v
        readings = [' / '.join(raw[c][i] for i in columns) for c in triple]
        rime = ['/'.join(rh.get(c, ())) for c in (x, v)]
        ids = ' / '.join(','.join(r[0] for r in rows[c]) for c in triple)
        # Only predict a Li spelling for the expressly phonetic hypotheses.
        test = model[0][u][0] + model[0][v][1] if tag in PHON else ''
        result.add((x, GROUP[x], tag, u, v, h, k, z[u], z[v], *readings, li.get(x, ''),
                    test, *rime, ids, loc, NOTES.get(x, '')))

    PHON = {'Miyake': (3,), 'Kychanov/Sofronov': (4, 5), '李龚省两端': (0, 1)}
    for tag, columns in PHON.items():
        internal = tag == '李龚省两端'
        for x, u, v, h, k in phonetic(z, rh, bank, good, columns, model, internal):
            add(tag, columns, x, u, v, h, k, '前取中段' if internal else '前取首段')

    # Keep the recorded lower speller only if the other donor is attested
    # both in a lexical entry containing x and in the same dictionary unit as x.
    # An excerpt headed by some other character is explicitly allowed here.
    terms, co, own = defaultdict(set), defaultdict(set), defaultdict(set)
    for number, word in enumerate(words, 1):
        chars = set(word['word']) & VALID
        for x in chars & T:
            for y in chars - {x}:
                terms[x, y].add(number)
    for r in excerpts.values():
        if r['work'] not in ('文海宝韵', '同音'):
            continue
        s = r['text']
        for x in set(s) & T:
            for y in (set(s) & VALID) - STOP2 - {x}:
                co[x, y].add(r['location'])
                if r['work'] == '文海宝韵' and s.startswith(x + '𗫂'):
                    own[x, y].add(r['location'])
    for x, u in sorted(co.keys() & terms.keys()):
        for loc, top, v in sorted(cuts[x]):
            if top == u or x not in good or v not in good or rh[x] != rh[v]:
                continue
            if not any(model[i][x][1] and model[i][x][1] == model[i][v][1]
                       for i in (0, 1)):
                continue
            for h, k in pairs(z, x, u, v):
                citation = ('词目 ' + ','.join(map(str, sorted(terms[x, u]))) + ' / '
                            + '、'.join(sorted(co[x, u])) + ' / ' + loc + ' ' + top + v)
                add('词书与切下', (0, 1), x, u, v, h, k, citation)

    # Require the second partner to be attested in a definition of the head
    # itself, or to agree with it in at least two of three homophone indexes.
    for r in read('frames'):
        x, y = r['字'], r['对字']
        if x not in T:
            continue
        term = '词目 ' + r['词序'] + '/' + r['对词序']
        defs = {c for a, c in own if a == x}
        peers = set(I[x]['二表同音参照'] + I[x]['三表同音参照'])
        for other in sorted(defs | peers):
            for u, v in ((y, other), (other, y)):
                for h, k in pairs(z, x, u, v):
                    if other in defs:
                        add('换件与本释', (0,), x, u, v, h, k,
                            term + ' / ' + '、'.join(sorted(own[x, other])))
                    if other in peers:
                        ref = ' / '.join(c + ' ' + '、'.join(rows[c][0][j] for j in (12, 16))
                                         for c in (x, other))
                        add('换件与同音', (0,), x, u, v, h, k, term + ' / ' + ref)
    return sorted(result)


def verify():
    rows = read('bridges')
    z = {r['字']: r['构件序'] for r in read('fourth')}
    assert (len(T), len(HARD), len(RARE)) == (294, 113, 40)
    assert len(rows) == len({(r['字'], r['途径'], r['前字'], r['后字'], r['前段']) for r in rows})
    for r in rows:
        assert list(r) == FIELDS and r['分层'] == GROUP[r['字']]
        assert r['前段'] + r['后段'] == z[r['字']]
        assert len({r['字'], r['前字'], r['后字']}) == 3
        assert r['前段'] in r['前字原序'] and r['后段'] in r['后字原序']
        assert r['定位'] and r['限制'] == NOTES[r['字']]
        if r['李栏拼音']:
            assert len(r['前段']) >= 2 and r['本字韵调'] == r['后字韵调']
            assert (r['李栏拼音'] == r['本字李音']) == (r['途径'] == '李龚省两端')
    heads = {r['字'] for r in rows}
    assert heads == set(NOTES)
    assert [len(heads & g) for g in (T, HARD, RARE)] == [9, 4, 2]
    print('候选、分配', len(heads), len(rows), Counter(r['途径'] for r in rows))
    for g in (T, HARD, RARE):
        print(len(g), '得候选', len(g & heads), '仍缺', len(g - heads))


def main():
    if not __debug__:
        raise RuntimeError('请关闭 -O')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    if args.write and not args.inputs:
        parser.error('--write requires --inputs')
    if args.inputs:
        buf = io.StringIO()
        writer = csv.writer(buf, delimiter='\t', lineterminator='\n')
        writer.writerow(FIELDS)
        writer.writerows(build(args.inputs))
        path = DIR / 'bridges.tsv'
        if args.write:
            path.write_text(buf.getvalue(), encoding='utf8', newline='\n')
        if path.read_text('utf8') != buf.getvalue():
            raise ValueError('Mismatch ' + str(path))
    verify()


if __name__ == '__main__':
    main()
