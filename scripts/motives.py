"""Check two-source conjectures for all 122 form-positive residuals in eighth.tsv."""
import argparse
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

from extend import read
from revisit import inputs
from seventh import check

# These are editorial readings. The code verifies the cuts, word sequence numbers,
# source passages and counterexamples, not the inferred historical intentions.
# Entry: head + two sources, split, route, evidence, caveat, word IDs, attestations.
CASES = [
    ('𘙠𘙒𗖺', 2, '两供字同接耳',
     '全表只此一拼。耳塞、耳珰同以𗐴为首。《合编》释前字兼指耳内污垢，《文海》释后字为耳小砾，释本字为说不听。',
     '两物俱与耳有关。塞另有漂浮义，珰非耳字，不宜径释作堵耳。',
     [3112,3101,15583], [('合编乙4下42a','𘙒𗫂','𗐴'),('文海刻①9A22a','𗖺𗫂','𗐴'),('文海刻①61A61a','𘙠𗫂','𘘥𗅋𗨉')]),
    ('𗑦𗔜𗣃', 2, '互释与语句',
     '《文海》两头互释快、直，前段独见于快。两条都用𘒣，直条释语不隐，后段供字与𘒣成词语句。',
     '后段还可取𗤲。两头互释可造成循环，不判快先直后。',
     [6057,8268,8269], [('文海刻①89A11b','𗑦𗫂𗔜','𘒣𗅋𗱚'),('文海刻①51A11a','𗔜𗫂𗑦','𘒣')]),
    ('𘇏𘇎𗆹', 1, '镇压与摆正',
     '前段另见于镇压之压，与本字碾压义相应。后段五字中，直字与本字同接𘛐，作正直、摆正。《同音》亦见摆正。',
     '同一字兼设置、碾压等义，两义是否同源未明。前件互取不能定先后。',
     [15397,15401,17224,17231,13286], [('同音丁5A41 背隐','𘛐𘇏'),('文海刻①5B41a','𘇡𘇏')]),
    ('𘚝𘚚𘔴', 1, '早产与生产',
     '本字见幼儿。两供字同见《文海》堕条，早产与产时未足相承。生条并列三个生产义的字，皆含后件，且都能接𘎳组成生产。',
     '𗢋、𗥚也能供后件。𘔳、𘔺共此件却同见于蒸饼一词，不宜专释为生育。',
     [17067,17059,17060,16101,16103,14651,14653,14656,16095,16118], [('文海③18B11a','𘚚𗷞','𘔴'),('文海刻③20B12b','𗢋','𘔴𗥚')]),
    ('𘖤𘟪𗱝', 1, '铁与声响',
     '铮条明列铁，二见𗙏音。后两件另仅见于回音字，该字与𗙏成词声响。',
     '铁旁可直接表材质，不能凭此断定整字铁先成。',
     [9285], [('文海刻①49A71b','𘟪𘖤𗙏','𗤪𗙏')]),
    ('𘙻𘙲𗩃', 1, '细长与细梢',
     '《文海》释长、细、尖，前件供字在本释末，又与本字连用。后件三字中，尖端字与本释的𗜱成词细梢，薄条另有𗜱𘙻。',
     '同件另见𘞔等，细、尖是相邻义，不能据此定取件方向。',
     [16983,5040], [('文海刻③21A11a','𘙻𗫂','𗜱','𘙲'),('文海刻③10A71b','𗜱𘙻'),('立②56a','𘙲𘙻')]),
    ('𗕨𗥱𗦍', 2, '私爱与亲爱',
     '恋条见𘟠爱，私、亲两字分别与它组成私爱、亲爱。私字中两件与亲字末两件可合成本字。',
     '𘝵己亦能供前段并与爱成词，译己好。私条本以己解释私，两来源难截分。',
     [13783,7010,18176,17885], [('文海刻①77B71a','𗕨𗫂','𘟠'),('文海刻③16A42a','𗥱𗫂𘝵')]),
    ('𗓠𗔀𘉅', 2, '杂种与父子',
     '后段见杂种之杂。前段可取父，父子与杂子同接𘈷。《名略》见杂子，《文海》从生子立说。',
     '父字未见本释。𗿅婚姻也能供前段，且与杂字均能接𗡸。父只是候选之一。',
     [13610,13628,3713,3631,11838,13618], [('名略①12B3b1','𗓠𘈷'),('文海刻①67B22a','𗓠𗫂','𗣶𗸱')]),
    ('𗅪𗅋𘜘', 1, '否定与得失',
     '遗、失互释。失与得顺逆皆成得失，试以不和得两字首件会义。参看浊条明说不清，首件同。',
     '遗失不等于未得，原释无不得二字。形解多，否定项及得义供字均非唯一。',
     [9500,9502,17447,997], [('文海刻①45A42a','𗅪𗫂𗳆','𗤋'),('文海刻③22A132a','𗳆𗫂𗅪'),('文海刻③5B61b','𗅿𗫂','𗅋𘄎')]),
    ('𘑌𘐳𗪕', 1, '十卷同位换字',
     '十卷有两写，另有百卷。前件见另写的卷，后二件只见计算之数。《文海》释卷纸，可试从计卷解释。',
     '单字释证据与卷义有异。十卷能说明用法，不能确定末件专表计数。',
     [9073,9074,13957,783], [('文海刻③17B41b','𘑌𗫂','𘇦𘑌')]),
    ('𘙵𘙶𘐙', 1, '条带与执巾',
     '带条以条为释，二字连见条带。执巾之执又与捉成词捉拿。捉字全形加金属旁成镊子，亦与执连用。李范文拟带、捉同声母。',
     '捉字与带字韵调不同。镊子也能供同一段，执巾的搭配未必解释带的造字。',
     [16995,16990,4919,4920], [('文海刻③15B52a','𘙵𗫂𘙶')]),
]

NOTES = {
    '𗙒':'4800、5257俱野外，4801旷野。两字共本字末段，但𗞝已含𗚽全序，本字又作音译，据此附会旷野义不可。',
    '𗰶':'4962、4968俱火灭，15904熄灭。两供字共有末两件，且𘄛只差一码。与few_notes的同号记录合看，熄灭字族可供复核，前件仍待考。',
    '𘅈':'据few_notes，首笔E改D可比𘀮。后者与𗴊前二件互倒，9672、12145均译捲縮，《文海》③12A41b、③12A42b除头字外同文。见motives_permute。词和释均属邻字，尚未证明本字即其异体。',
    '𘏅':'中件𘠮若增一码改为𘡫，近𘏣。5435拿取两字首二件互倒，末件同为𘠢。若另增一码则近𘏸，未见同式。只排校勘先后，不移读音。',
    '𗏒':'2895肚肠可指向前件供字𗏎。本字与𘀮也只差一件，词义却异，防止由近形直认异体。',
    '𗭾':'𗮀与本字共首，5245/5246分明、8699/8704明亮均同位同译。李、三宅、克恰诺夫三栏同音，龚煌城栏有别。8698疏见《杂抄》12B6，后件虽见于间隔、稠密，未能定所取。',
    '𗎔':'1533/1534冷热同位同译，《文海》刻③17B32b明确用𗎒释寒。末两件不见于热字。',
    '𗽖':'11512/12462东海同位同译。𘃂可供末一件，无法供末两件。3283南海的南能供末两件，却不能证明东从南出。',
    '𗂌':'337/13653刚强同位同译，两前字及词伴𗃎皆有首件。后段只见于𗕳变化，取义未明。',
    '𘑞':'15071犀牛，9218牛犊，11101神牛。供字𘑠、𗼈都能接牛，牛犊与神牛并不足以解释犀牛或象。',
    '𘝤':'浊与秽义近，后两件只见于倍字𘞚，不能由此攀附程度义。',
    '𗓊':'A13.101甲的上字𗒯有本字首件，后两件仅𘅳能供。未见下字𗑁供该段。',
    '𗑚':'《文海》刻①86B62a见轻心，6585同词，𗥫可供后段。释首紧接本字的𗫂是释词标记，排除。',
    '𘇾':'12250、13335皆女儿，前件见于前一词的𘁤，后件不见于后一词的𗕪。',
}



def permute(z, words, examples, left, path, save):
    """Generalize lexeme_turn.tsv beyond two components. Keep repetitions."""
    lex = defaultdict(list)
    for i,w in enumerate(words,1):
        s = w['word']
        if len(s) == 2 and s[0] != s[1] and all(c in z for c in s):
            lex[s].append((i,w['explanationCN']))
    pairs = {''.join(sorted(s)) for s in lex}
    both = {s for s in pairs if s in lex and s[::-1] in lex}
    same = {s for s in both if {v for i,v in lex[s]} & {v for j,v in lex[s[::-1]]} - {''}}
    assert (len(lex),len(pairs),len(both),len(same)) == (15831,15357,474,247)
    defs = defaultdict(lambda: defaultdict(set))
    for t in examples.values():
        s = t['text']
        if t['work'] == '文海宝韵' and len(s)>2 and s[1]=='𗫂':
            defs[s[0]][s[1:]].add(t['location'])
    rows = []
    nearest = set()
    two = set()
    all_hits = set()
    for k in range(2, max(map(len,z.values()))+1):
        base = {s for s in pairs if len(z[s[0]]) == len(z[s[1]]) == k and z[s[0]] != z[s[1]]}
        candidates = {s for s in base if sorted(z[s[0]]) == sorted(z[s[1]])}
        for ab in sorted(candidates):
            a,b = ab
            if ab in both and k == 2:
                two.add(ab)
            def quote(s):
                return ' '.join(str(i)+v for i,v in lex[s])
            near = []
            for y in ab:
                for x in sorted(left):
                    if len(z[x])==k and sum(c!=d for c,d in zip(z[x],z[y]))==1:
                        near.append(x+'近'+y)
                        all_hits.add((x,y))
                        if ab in both:
                            nearest.add((x,y))
            match = sorted(defs[a].keys() & defs[b].keys())
            where = ['、'.join(sorted(defs[a][s] | defs[b][s])) for s in match]
            swap = k == 3 and z[a][2] == z[b][2]
            rows.append([a,b,z[a],z[b],quote(ab),quote(ab[::-1]),int(ab in both),
                         int(ab in same) if ab in both else '', ' '.join(where),' '.join(near),
                         int(swap),len(base),len(base & both),
                         len(candidates),len(candidates & both)])
    assert two == {''.join(sorted(r['字']+r['对字'])) for r in read('lexeme_turn')}
    assert len(rows)==48 and sum(r[6] for r in rows)==5
    assert sum(bool(r[8]) for r in rows if r[6])==1 and sum(r[10] for r in rows)==4
    assert nearest == {('𗏒','𘀮'),('𘅈','𘀮'),('𘚝','𗳕')}
    assert z['𘀮']=='𘤕𘣃𘠢' and z['𗴊']=='𘣃𘤕𘠢' and z['𘅈']=='𘤻𘣃𘠢'
    check('motives_permute','字 对字 本字序 对字序 正词序义 逆词序义 双序 同译 文海去头同释 余字仅差一件 三件留末换前二 同件数异序字对 其中正逆兼见 构件相同换序 其中换序且正逆兼见',rows,save)

    # Exhaustive one-edit check against nonempty tin6 codes, not the whole
    # paleographic record. A code edit need not be a change of a single stroke.
    def one(a,b):
        if len(a)==len(b):
            return sum(c!=d for c,d in zip(a,b))==1
        if len(a)>len(b):
            return one(b,a)
        return len(a)+1==len(b) and any(a==b[:i]+b[i+1:] for i in range(len(b)))
    with (path/'tin6.json').open(encoding='utf-8-sig') as inp:
        codes={r['字']:r['N4522笔画码'] for r in json.load(inp)['characters']
               if r['字'] in z and r.get('N4522笔画码')}
    assert len(codes)==5892
    strokes={r['字']:r for r in read('strokes')}
    survey=[]
    found=set()
    for x in sorted(y for y in left if left[y]['分组']=='少'):
        a=strokes[x]['笔画码']
        near=sorted(y for y,b in codes.items() if x!=y and one(a,b))
        related=[r for r in rows if set(r[:2])&set(near)]
        found.update((x,y) for y in near if any(y in r[:2] for r in related))
        survey.append([x,strokes[x]['页'],a,len(codes)-int(x in codes),len(near),
                       ' '.join(y+codes[y] for y in near),
                       ' '.join(r[0]+r[1] for r in related)])
    assert (len(survey),sum(r[4] for r in survey))==(13,7)
    assert found=={('𘅈','𘀮'),('𘏅','𘏣')} and found<=all_hits
    check('motives_near','字 N4522页 笔画码 可比异字 仅差一码字数 邻字及码 邻字所见换序词对',survey,save)

def main(path, save):
    z, rhyme, _, words, examples = inputs(path)
    left = {r['字']:r for r in read('eighth') if not r['途径'] and int(r['全表形式'])}
    assert len(left) == 122 and len(words) == 18292
    permute(z, words, examples, left, path, save)
    cases = {r[0][0]:r for r in CASES}
    assert len(cases) == len(CASES) and cases.keys() <= left.keys()
    assert not cases.keys() & NOTES.keys()
    part = defaultdict(set)
    for y, seq in z.items():
        for i in range(len(seq)):
            for j in range(i+1, len(seq)+1):
                part[seq[i:j]].add(y)
    # Ordered word types. Preserve both directions for the slot and translation test.
    mates = defaultdict(set)
    slots = defaultdict(list)
    for i, w in enumerate(words, 1):
        s = w['word']
        if len(s) == 2 and s[0] != s[1]:
            for k, c in enumerate(s):
                mates[c].add(s[1-k])
                if w['explanationCN']:
                    slots[k, s[1-k], w['explanationCN']].append((i, c))
    # Independent screen: two different potential donors for the same segment
    # occur together AND replace each other in a third word without a gloss change.
    swaps = defaultdict(lambda: defaultdict(set))
    exchange = defaultdict(set)
    for types in slots.values():
        for (i,x), (j,y) in product(types, repeat=2):
            if x < y and x in z and y in z and y in mates[x]:
                exchange[x,y].add((i,j))
            if x in left and x != y:
                swaps[x][y].add((i,j))
    assert len(exchange)==336
    # Only texts explicitly starting with the head in these two works are searched
    # as potential glosses. This broad net also catches labels and function words.
    gloss = defaultdict(set)
    loci = defaultdict(list)
    for rec in examples.values():
        s = rec['text']
        loci[rec['location']].append(s)
        if s and rec['work'] in ('文海宝韵','同音'):
            gloss[s[0]].update(set(s) - {s[0]})
    def quote(i):
        row = words[i-1]
        return f"{i}{row['word']}{row['explanationCN']}"

    decisions, audit = [], []
    for x, r in sorted(left.items()):
        seq = z[x]
        cuts = {(row[k], row[k+1]) for row in rhyme[x] for k in (27,35,37)
                if row[k] in z and row[k+1] in z and len({x,row[k],row[k+1]}) == 3}
        spellers = {c for pair in cuts for c in pair}
        heads = mates[x] | gloss[x] | spellers
        direct = set()
        shared = set()
        equiv = set()
        concordance = set()
        independent = set()
        cnt = Counter()
        for i in range(1,len(seq)):
            a,b = seq[:i],seq[i:]
            for d,other in ((a,b),(b,a)):
                if len(d)<2 or not part[other]-{x}:
                    continue
                for (p,q),ids in exchange.items():
                    if x in (p,q) or d not in z[p] or d not in z[q]:
                        continue
                    if not (part[other]-{x,p} and part[other]-{x,q}):
                        continue
                    label = d+'见'+p+q+' '+' '.join(quote(i)+'/'+quote(j) for i,j in sorted(ids))
                    concordance.add(label)
                    if z[p] not in z[q] and z[q] not in z[p]:
                        independent.add(label)
            for u,v in product(part[a]-{x}, part[b]-{x}):
                if u == v:
                    continue
                cnt['all'] += 1
                cnt['fq'] += (u,v) in cuts
                cnt['direct'] += u in heads and v in heads
                cnt['swap'] += u in swaps[x] or v in swaps[x]
                links = (mates[u] & mates[v]) - {x,u,v}
                cnt['links'] += bool(links)
                cnt['via'] += bool(links & gloss[x])
                for m in links & gloss[x]:
                    shared.add(u+v+'经'+m)
                for prefix, y in [('前',u), ('后',v)]:
                    if y in heads:
                        direct.add(prefix+y+('词' if y in mates[x] else '')
                                   +('释' if y in gloss[x] else '')+('切' if y in spellers else ''))
                    for lo,hi in swaps[x].get(y,()):
                        equiv.add(prefix+y+f'({lo}/{hi})')
        assert cnt['all'] == int(r['全表形式']) and seq == r['构件序']
        route = ''
        if x in cases:
            (_,u,v), k, route, basis, limit, ids, refs = cases[x]
            a,b = seq[:k],seq[k:]
            assert len({x,u,v}) == 3 and a and b and a in z[u] and b in z[v]
            for loc,*fragments in refs:
                assert any(all(f in s for f in fragments) for s in loci[loc]), (x,loc)
            decisions.append([x,route,u,v,a,b,basis,limit,r['分组'],cnt['all'],
                              len(part[a]-{x}),len(part[b]-{x}),' '.join(map(quote,ids)),
                              ' / '.join(ref[0] for ref in refs)])
        audit.append([x,r['分组'],seq,cnt['all'],len(cuts),cnt['fq'],cnt['direct'],
                      cnt['swap'],cnt['links'],cnt['via'],' '.join(sorted(direct)),
                      ' '.join(sorted(equiv)),' '.join(sorted(shared)),route,NOTES.get(x,''),
                      ' '.join(sorted(concordance)),' '.join(sorted(independent))])
    assert [r[0]for r in audit if r[-2]]==list('𗙒𗰶')
    assert [r[0]for r in audit if r[-1]]==['𗰶']
    print('motives', len(decisions), 'tests', [(sum(r[i] for r in audit),sum(bool(r[i]) for r in audit))
                                               for i in range(3,10)])
    check('motives_cases','字 途径 前字 后字 前段 后段 依据 限制 分组 全表形式 前段另见字数 后段另见字数 词序及义 文献位置', decisions, save)
    check('motives_audit','字 分组 构件序 全表形式 反切对数 原次反切可合 双侧含词伴释字或切字 任一侧同位同译 两供字同伴 同伴又见本释 单侧直连 同位同译词序 同伴见释明细 试案 另考 两件以上同段两字互换且成词 其中整形互不包含', audit, save)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    args = p.parse_args()
    if not __debug__:
        p.error('Keep assertions enabled.')
    main(args.inputs,args.write)
