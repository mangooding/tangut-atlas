"""Residual Tangut graphs: words as donors, synonymous sets and local context.
Uses the same local archive as words.py. Public checks require only the TSVs.
"""
import argparse
import csv
import io
import json
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

from extend import DIR, VALID, read
from revisit import inputs
from words import alternate, pieces, terms

T = {r['字']:r['分组'] for r in read('seventh') if not r['路径']}
H = {x for x in T if T[x]!='余'}
A = {x for x in H if T[x]=='少'}
HEADERS = {
    'lexeme_cases':'字 途径 前字 后字 前段 后段 依据 限制 分组 前字原序 后字原序 前删位 后删位 词序 异拆',
    'lexeme_scan':'字 分组 原构件序 词条数 叠词 同译组数 同译组命中 双字供词数 例段数 邻字命中数 掌中珠位',
    'lexeme_links':'字 来源 定位 所涉词或邻字 前字 后字 前段 后段 前字原序 后字原序 释义或并见',
    'lexeme_turn':'字 对字 本字序 对字序 本词序 逆词序 本词译 逆词译 本字李栏 对字李栏 两表同形',
    'lexeme_tests':'检验 可试单位 命中单位 命中字 其中疑难 其中少证 对照期望 说明',
    'lexeme_notes':'字 线索 对字 词序或位置 说明 未纳原因',
    'lexeme_order':'筛选 无序字对 正逆兼见 仅见一序 说明',
}


def possible(s, pool, p):
    """Return every contiguous cover by two distinct graphs in pool."""
    for k in range(1,len(s)):
        a,b = s[:k],s[k:]
        for u,v in product(sorted(pool & p[a]),sorted(pool & p[b])):
            if u!=v:
                yield u,v,a,b


def fit(s, part, delete):
    if delete:
        assert 1<delete<len(s)
        s = s[:delete-1]+s[delete:]
    return part in s


def build(base):
    z,_,li,words,examples = inputs(base)
    assert set(z)==VALID
    lex = terms(words,z)
    assert len(lex)==18243 and len(examples)==7819
    tin = json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']
    alt = {r['字']:alternate(r['结构']) for r in tin if alternate(r['结构'])}
    palm = {r['字']:r['掌中珠位'] for r in read('seventh')}
    out = {k:[] for k in HEADERS}
    byword,bygloss,p,byseg = (defaultdict(set) for _ in range(4))
    pools = defaultdict(set)
    windows = defaultdict(lambda:defaultdict(set))
    def gloss(n):
        return words[n-1]['explanationCN'].strip()
    for x,s in z.items():
        for f in pieces(s):
            p[f].add(x)
    for x in T:
        for i in range(1,len(z[x])):
            byseg[z[x][:i]].add((x,z[x][i:]))
    for w,ns in lex.items():
        for x in set(w)&T.keys():
            byword[x].add(w)
        for n in ns:
            if gloss(n):
                bygloss[gloss(n)].add(w)
    for g,ws in bygloss.items():
        if len(ws)<2:
            continue
        chars = set(''.join(ws))
        for x in chars&T.keys():
            # Exclude every word containing x from the pool of donors.
            peers = set(''.join(w for w in ws if x not in w))
            if len(peers)>=2:
                pools[x,g] = peers
    for e in examples.values():
        text = e['text']
        if not set(text)&T.keys():
            continue
        for i,x in enumerate(text):
            if x in T:
                # Identical neighbourhoods in one work are not independent.
                key = (e['work'],text[max(i-7,0):i],text[i+1:i+8])
                windows[x][key].add(e['location'])
    for x in sorted(T):
        for (work,l,r),locs in sorted(windows[x].items()):
            for u,v,a,b in possible(z[x],set(l+r)-{x},p):
                out['lexeme_links'].append([x,'邻字',' / '.join(sorted(locs)),l+'['+x+']'+r,
                    u,v,a,b,z[u],z[v],work])
    # Exact mean under uniform permutation of target labels within each
    # component length. The peer vocabularies stay fixed. A reassigned
    # target may never furnish a part of itself.
    strata = {x:[y for y in T if len(z[y])==len(z[x])] for x in T}
    mean = Fraction()
    hits = set()
    for (x,g),peers in sorted(pools.items()):
        for y in strata[x]:
            if any(possible(z[y],peers-{y},p)):
                mean += Fraction(1,len(strata[x]))
        for u,v,a,b in possible(z[x],peers,p):
            hits.add((x,g))
            ws = sorted(bygloss[g])
            loc = ' '.join(str(n) for w in ws for n in lex[w] if gloss(n)==g)
            out['lexeme_links'].append([x,'同译',loc,' '.join(ws),u,v,a,b,z[u],z[v],g])
    qwords = set()
    pairs = set()
    for w,ns in sorted(lex.items()):
        if len(w)!=2 or w[0]==w[1]:
            continue
        qwords.add(w)
        for u,v in (w,w[::-1]):
            for a in sorted(pieces(z[u])):
                for x,b in sorted(byseg[a]):
                    if x not in w and b in z[v]:
                        pairs.add((x,w))
                        out['lexeme_links'].append([x,'双字词',' '.join(map(str,ns)),w,
                            u,v,a,b,z[u],z[v],' / '.join(dict.fromkeys(gloss(n) for n in ns))[:30]])
        # Each unordered pair is represented once. Show a residual graph
        # first where possible. Direction is lexical, not historical.
        if w[::-1] not in lex or w[0]>w[1]:
            continue
        x,y = w if w[1] not in T else w[::-1]
        if z[x]==z[y] or len(z[x])!=2 or z[x]!=z[y][::-1]:
            continue
        def ref(w):
            return ' '.join(map(str,lex[w]))
        def gl(w):
            return ' / '.join(gloss(n) for n in lex[w])[:30]
        out['lexeme_turn'].append([x,y,z[x],z[y],ref(x+y),ref(y+x),gl(x+y),gl(y+x),
            li.get(x,''),li.get(y,''),int(all(alt.get(c)==z[c] for c in w))])
    unordered = {min(w,w[::-1]) for w in qwords}
    both = {w for w in unordered if w in qwords and w[::-1] in qwords}
    two = {w for w in unordered if len(z[w[0]])==len(z[w[1]])==2 and z[w[0]]!=z[w[1]]}
    inverse = {w for w in two if z[w[0]]==z[w[1]][::-1]}
    assert len(inverse&both)==len(out['lexeme_turn'])
    for name,subset,note in [
        ('双字异字',unordered,'全词表。正逆词序兼见的字对只计一次，不限汉译是否相同。'),
        ('各有两件',two,'在上行中限每字各有两件，排除两字构件序完全相同的字对。'),
        ('构件互倒',inverse,'上行字对中，两件依次对换恰为另一字。兼见三对见lexeme_turn。')]:
        out['lexeme_order'].append([name,len(subset),len(subset&both),len(subset-both),note])
    near = [r[0] for r in out['lexeme_links'] if r[1]=='邻字']
    for x in sorted(T):
        aa = ' '.join(sorted(w for w in byword[x] if any(u==v for u,v in zip(w,w[1:]))))
        out['lexeme_scan'].append([x,T[x],z[x],len(byword[x]),aa,
            sum(y==x for y,g in pools),sum(y==x for y,g in hits),sum(y==x for y,w in pairs),
            len(windows[x]),near.count(x),palm[x]])
    def score(name,n,res,note,avg=''):
        seen = set(res)
        out['lexeme_tests'].append([name,n,len(res),len(seen),len(seen&H),len(seen&A),avg,note])
    score('同译异词',len(pools),[x for x,g in hits],
          '单位为字与完整汉译。排除全体含本字的供词。对照在207字内按构件序长置换目标字，逐格禁自供，期望计字与汉译。',f'{float(mean):.6f}')
    score('双字供词',len(qwords),[x for x,w in pairs],
          '可试数计异字双音词，命中数计字词对。正倒取均查，供词不含目标。未按词义筛选。')
    score('邻字覆盖',sum(map(len,windows.values())),near,
          '同书同字同左右各七字并一次，命中数计窗口与双供件方案。定位保留重见。')
    score('相邻重字',len(T),[r[0] for r in out['lexeme_scan'] if r[4]],
          '词内有相邻重字即录，包括目标本身不重的词。')
    def cite(loc,s):
        assert any(e['location']==loc and s in e['text'] for e in examples.values()),(loc,s)
    cite('新法⑮11A4','𗻒𘈩𗁞𗸕𗺶𗅁𗔨')
    cite('十二国①27B1','𗊊𗻒𗇒')
    cite('文海刻③3B21a','𗼶𘃞𗼻')
    cite('立②3B3b','𗳲𗳇')
    cite('文海刻①17B72b','𘜒𘃞𘒍𘃞𗮅𗧸')
    cite('文海刻①43B43b','𗮅𗧸𘃞𘜒')
    cite('文海刻③7B11a','𘀙𗰤𘃞𗦑𗄯')
    cite('同音丁20B51 背隐','𗠂𗠻𗟲')
    cite('类林⑤18B4','𗟲𗠂')
    cite('类林⑦3B2','𗢯𗠂𗟲')
    cite('文海刻③19B51a','𘇺𗫂𗼞𗐱𗗙𗑇')
    cite('文海刻①42B52a','𘛉𗫂𘛇')
    cite('文海刻①31B71a','𗋳𗫂𗱐')
    cite('文海刻①41A42a','𗮮𗊟')
    cite('文海刻③6B872b','𘛸𗬔')
    cite('文海刻①20B21a','𘞊𘊌')
    cite('文海刻①27B61a','𘔱𗫂𘔱𗳕')
    cite('同音丁5B45 背隐','𘔱𗳕')
    cite('纂要俄9A4','𗳕𘔱')
    assert p['𘥞']=={'𘈙'}
    assert p['𘢦𘠭']=={'𗮜','𗮿'}
    assert {x for x,s in z.items() if any('𘡒𘤜' in s[:i]+s[i+1:] for i in range(1,len(s)-1))}=={'𗖸'}
    assert p['𘡒𘤜']=={'𗠂'}
    assert z['𗊟'][1:]==z['𗯞']
    assert any(r['图栏格']=='26.5.3' and r['汉译']=='椽集' for r in read('palm_map'))
    def add(x,kind,u,v,i,indices,basis,note,j=0):
        a,b = z[x][:i],z[x][i:]
        assert x in T and len(set(x+u+v))==3 and a and b and a in z[u] and fit(z[v],b,j)
        assert all(words[int(k)-1]['word'] in lex for k in indices.split())
        # Evaluate the same cut rule on the second decomposition without
        # assuming its labels or length are identical to the first.
        t = alt.get(x,'')
        same = all(alt.get(c)==z[c] for c in x+u+v)
        survives = all(c in alt for c in x+u+v) and (not j or j<len(alt[v])) and any(
            t[:k] in alt[u] and fit(alt[v],t[k:],j) for k in range(1,len(t)))
        out['lexeme_cases'].append([x,kind,u,v,a,b,basis,note,T[x],z[u],z[v],0,j,indices,
            '原序同' if same else '仍可取' if survives else '未复得'])
    add('𗳲','同译互取','𗼶','𘈙',1,'9578 9629 9509 9632',
        '《圣立义海》②3B3b 的𗳲𗳇，词典译丘陵。另三词同译，分别借两字的末件。','与𗼶案共享一组词，不能互相证明先后。')
    add('𗼶','同译互取','𗼻','𗳲',1,'9629 11382 9578 11320',
        '丘陵一组另两词的首件相接。《文海》刻③3B21a 释𗳇并举𗼶和𗼻。','还见梁轴义。两案都依赖丘陵的汉译归并。')
    add('𗻒','邻字与词伴','𗺶','𗔨',1,'1164 3794 1644 10967 1764 10966 4738',
        '新法⑮11A4、11A6 同段讲以草绳缠绕。𗺶取首，𗔨取末。《十二国》①27B1 有𗊊𗻒𗇒，𗊊与倒词中的𗉝也能供首件。',
        '《掌中珠》26.5.3 汉译初录椽集，词序4738作椽凖。该义需另校，不能为草义作证。')
    add('𘜒','同义供词','𗆷','𗮅',1,'1427 8709 1096 8722',
        '词序1427一夥。眾多一词倒取两字的末件。《文海》刻①17B72b、43B43b 都把𘜒与𗮅𗧸列在同一释文。',
        '另两条眾多也可拼。𘜗去中件亦合，量词颗与众多义不尽同。')
    add('𘀙','插件与同释','𘀎','𗄯',2,'12097 2257 7987',
        '𘀎暗末件前插入一件即成𘀙分明。刻③7B11a 以𘀙𗰤及𗦑𗄯释显，𗄯可供末两件。',
        '两个愚鈍词𗌈𗅍、𗪙𗅍也能供全，反义配列不等于反义造字。')
    add('𗁛','双字供词','𘜄','𗦾',1,'12503 17397',
        '𘜄有比量义，𗦾有检验义，合用作對視。取𘜄对称两件之间的竖件，接𗦾末三件，后者仍成一个字形单位。',
        '只据比量和检验的单字义联结測量，對視并不等于測量。')
    add('𘇺','双字供词','𘁤','𗶈',1,'3199 10137 10142',
        '《文海》刻③19B51a 明释天子之婿。公主一词𗶈𘁤，取𘁤末件、𗶈首件，合为駙馬一词的后字。',
        '女妹一词𗶐𘁤也能拼，亲属关系仅约束词域。')
    add('𘔵','叠词与同释','𘔸','𘞢',1,'16107 5575 686 4593',
        '打鼾作𘔵𗯞𗯞。刻①41A42a 释鼻鸣，鸣响的𗊟去首即重字𗯞。呵欠之𘔸与鼻孔之𘞢各取一端。',
        '重字本身不供件。鼻腔两字同末，哼哼的首字也能供末件。')
    add('𘛉','释词与器名','𘛇','𗱐',1,'3903 12155 18255',
        '刻①42B52a 以𘛇器解释𘛉桶，首件相同。刻①31B71a 以𗱐罐释𗋳，用于汲水。湯桶与汲罐两末字末件同。',
        '也见于筐、袋等字，器名间可以类推，无法指定唯一来源。')
    add('𗱐','双字供词','𗋬','𗑋',1,'2066 12155 18255 3903',
        '蒲籮二字分别取中、末构件，得汲罐和鐵罐的末字。𗑋筐、𘛉桶、𗱐罐共末件。',
        '蒲与罐的直接关系不明。两件拼合属于弱案，上下位置也与𘛉不同。')
    add('𗮜','叠词与省形','𗮵','𗮿',1,'8775 8821',
        '𗮜𗮜译阻攔，单字又释遇、拥堵。𗮿𗮵结合，取后字外件与前字内侧首件。𘢦𘠭连见仅在𗮜、𗮿。',
        '𗮿单字省末件也全合，无法确认双源。遇、拥堵与结合义有别，未用缺音补音。')
    add('𗠂','词伴与省中','𗟲','𗖸',1,'5506 5986 4125 4280',
        '《类林》⑤18B4、⑦3B2 中𗟲在𗠂前后各一次。《同音》丁20B51背隐以语言无碍释口才。取𗟲言的首件，再接𗖸曰省去中件所余的两端。',
        '后段仅此一字可去中复原。异拆改中件而保留两端。𗟲、𗖸同音，均与𗠂读音有别。',2)
    out['lexeme_notes'] = [
        ['𘔱','字内倒件与词序倒置','𗳕','9522 16088',
         '《文海》刻①27B61a、《同音》丁5B45背隐见𘔱𗳕歪斜。纂要俄9A4见𗳕𘔱马口。两字在两套拆分中都正好逆序。','李栏同声异韵。《同音》背隐末亦提汉语马某，字残。倒词异译不证明词序决定词义。'],
        ['𗠾','共用词伴','𘔸','5575 5632',
         '𗠾𗠌咳嗽、𗠌𘔸呵欠共用𗠌吐。两外字都含𘡯、𘧳，次序相反。','𘠌没有着落。'],
        ['𘈙','同译组反例','𗳲','9509 9632',
         '两词均译丘陵，末件与𗳲同。','首件𘥞在本表仅见于𘈙。'],
        ['𗐮','一字已足','𗟉','5336 文海刻①62A71a',
         '𗟉𗐮乳头，𗟉的末两件已是𗐮。句中另可取𗫂首段之件。','虚词𗫂在释文中常见，不能据双字覆盖主张双源。'],
        ['𗡨','跨篇重复','𗄖𘋩','格言诗8A4 聪颖诗3A2',
         '两处均见𗄖𘋩𗡨。𘋩中件接𗄖末两件，恰得𗡨。','重复的是同一语串。虚词可供件，未证与造字有关。'],
        ['𘑞','同一词伴','𘑠𗼈','15071 9218 11101',
         '犀牛、牛犊、神牛共有𗱆，另三字可以取两首件拼合。','神与犀牛之义无据，词伴不足以定来源。'],
    ]
    return out


def check():
    assert (len(T),len(H),len(A))==(207,80,28)
    scan = {r['字']:r for r in read('lexeme_scan')}
    assert scan.keys()==T.keys()
    cases = read('lexeme_cases')
    assert len(cases)==len({r['字'] for r in cases})==12
    for row in cases+read('lexeme_links'):
        x,u,v,a,b = (row[k] for k in ['字','前字','后字','前段','后段'])
        assert len(set(x+u+v))==3 and u in VALID and v in VALID
        assert a and b and scan[x]['原构件序']==a+b
        for k,t in [('前',a),('后',b)]:
            assert fit(row[k+'字原序'],t,int(row.get(k+'删位','0')))
    links = read('lexeme_links')
    assert {r['字'] for r in links if r['来源']=='同译'}==set('𗳲𗼶')
    assert {r['字'] for r in links if r['来源']=='邻字' and r['字'] in H}=={'𗻒'}
    turns = read('lexeme_turn')
    assert len(turns)==3 and sum(r['本词译']==r['逆词译'] for r in turns)==2
    order = read('lexeme_order')
    assert all(int(r['正逆兼见'])+int(r['仅见一序'])==int(r['无序字对']) for r in order)
    assert int(order[-1]['正逆兼见'])==len(turns)
    assert any(r['字']=='𘔱' and r['对字']=='𗳕' for r in turns)
    assert all(r['本字序']==r['对字序'][::-1] for r in turns)
    print('同译、双字供词、邻字和倒序核验通过')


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
            stream = io.StringIO()
            writer = csv.writer(stream,delimiter='\t',lineterminator='\n')
            writer.writerow(HEADERS[name].split())
            assert all(len(r)==len(HEADERS[name].split()) for r in rows)
            writer.writerows(rows)
            path = DIR/(name+'.tsv')
            if args.write:
                path.write_text(stream.getvalue(),encoding='utf8',newline='\n')
            if path.read_text('utf8')!=stream.getvalue():
                raise ValueError(name)
    check()


if __name__=='__main__':
    main()
