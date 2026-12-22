"""Eleventh pass. Lexical ties, graphic truncation, and shifts of fanqie material.

The rules were induced on the sample, so their hits are descriptive. Reverse
tests and the 90 previously recorded pairs remain visible even when empty.
"""
import argparse
from collections import defaultdict
from pathlib import Path
from revisit import STOP2, inputs
from extend import read
from seventh import check


# Target + actual sources. Each index or index range selects components in
# a donor. A comma joins disjoint intervals of the same donor.
CASES = [
    ('𗎔𗎒𗵝','冷暖三词同首','1 1,3',
     '词1533、1534均译冷热，1539译冷暖。三词同用𗉅，尾字依次为𗎒、𗎔、𗵝。刻③17B32b以𗎒释𗎔。刻③18B71a夏条列𗵝𗉅，①13A61a火条列𗉅𗵝。热、暖末两件同，省中后取首末。',
     '词1539译冷暖，倒序10045却译热暖。𗵝与𗎒所记冷暖相对，尚未见省𘫽的直接异文。','留取',
     {1533:'𗉅𗎒',1534:'𗉅𗎔',1539:'𗉅𗵝',10045:'𗵝𗉅'},
     {'文海刻③17B32b':'𗎔𗫂𗋚𗎒','文海刻③18B71a':'𗵝𗉅','文海刻①13A61a':'𗉅𗵝'}),
    ('𗎺𗎷𘝑','跏趺与蹲坐','1 1',
     '词10203𗶠𗎺、13064𘆏𗎷同译跏趺。10212𗶠𘝑蹲坐与前词同首。刻①26B51a以结交等释𗎷，①19A23a以小坐、虚虚坐释𘝑。先取同译词尾，再取同首词尾，各取首件。','两处材料分别见于词目和字书。两种跏趺是否同一来源未定。不能只凭汉译认定𗎷一字当趺。','留取',
     {10203:'𗶠𗎺',13064:'𘆏𗎷',10212:'𗶠𘝑'},
     {'文海刻①26B51a':'𗎷𗫂𗀠𗎷','文海刻①19A23a':'𘝑𗫂𗶠'}),
    ('𘝤𘝣𘄎𗌈','从浊条反查不清与混','1 1 -1',
     '词17736秽浊。刻①61A52a秽条、①51A31a浊条都列秽浊、不清。浊条另有𗌈混。全取浊，再取清字之首、混字之末。T0264卷2亦见𘄎𗑗𘝤𘝣。','释条中混在清前。𘠢甚常见。𗌈还见2258迷惑，未必专指水混。两条近同的释文不计作两份独立证明。','宽取',
     {17736:'𘝤𘝣',2258:'𗌈𗈦'},
     {'文海刻①61A52a':'𘝤𘝣','文海𘈩①51A31a':'𗌈𘃞𗅋𘄎','T0264 卷2':'𘄎𗑗𘝤𘝣'}),
    ('𗃂𗁉𗗜','偏斜与摇动','1:2 1:2',
     '刻①74B42b摇条以重言及𗗜、𗭉𗭎等释之，③19B41a瘸条也连用蹶跌、摇晃。后段取摇动字，前段本身成字，刻①66B62a训斜、不正，词376、7615偏斜。','偏斜属义近旁证，未见本条。词376的前字𗂙也有此二件。喃语义未能由此解释。','宽取',
     {376:'𗂙𗁉',7615:'𗨟𗁉',4351:'𗗜𗚛'},
     {'文海刻①74B42b':'𗗜𗭉𗭎','文海。③19B41a':'𗭉𗭎𘃞𗃂𗃂','文海刻①66B62a':'𗁉𗫂'}),
    ('𗽖𗽮𗑛','四海相接与南字两写','1 3:4',
     '《立》②1B1a、1b并列两东海、两南海，词11512、3283相接的东、南二字共末两件。南另见词11574南山、11580南昌，所用𗽮与𗑛同尾，另有𘤆在前。刻①17B22b明确水名。','𗽮是地名等处记南的用字，《立》第二个南实写𘜷。𗽮自身去𘡊也足以合形。不能据此排定东南二字的先后。','宽取',
     {11512:'𗽖𗗚',3283:'𗑛𗗚',11574:'𗽮𗄽',11580:'𗽮𗕸'},
     {'立②1B1a':'𘃂𗗚𗽖𗗚𗑛𗗚𘜷𗗚','立②1B1b':'𗽖𗗚𗑛𗗚','文海刻①17B22b':'𗋽𗦻'}),
    ('𗸨𗸪𗑝','老七与老八','1 3',
     '词10464老七、10465老八，同用𗷸，前字同首。七、八另同见于3514七节、13663八节，取节字第三件。刻①69B31a及87B72a两条均列𗸨与𗒹。𗘎与𗸨同切𗥊𗙅。','刻①85B33b与𗸪对应的八字𘉋可整取，七字𗒹反而没有𘥔。节还记上下辈，不能从七节、八节直推用来记长幼。','宽取',
     {10464:'𗸨𗷸',10465:'𗸪𗷸',3514:'𗒹𗑝',13663:'𘉋𗑝',3303:'𗑝𗤢',3307:'𗑝𗹭'},
     {'文海刻①69B31a':'𗸨','文海刻①87B72a':'𗸨','文海刻①85B33b':'𗸪𗷸𘃞𘉋'}),
    ('𘚳𘚱𗄒','蒲苫三词与草帚','1 -1',
     '词10907、17102、17103均译蒲苫。𘚱与𗺥同末，𗺥与𗣢共𘤃，𘚳与𘚱同首。取𘚱首。𘤃连𘥦仅四字，见于清扫、扫除、打扫及扫帚。四字中𗄒李栏同声母，试取其末。','刻①32A41a释帐上所置，未言扫帚。𘤃与𘥦的联系止于草具及形段，不能据此说苫从扫帚得名。','宽取',
     {10907:'𗺥𘚳',17102:'𘚱𗣢',17103:'𘚱𘚳',701:'𗄒𗹗',690:'𗄈𗓝',5299:'𗞺𗺪',10909:'𗺪𗺷'},
     {'文海刻①32A41a':'𗺥𘚳𗹨'}),
    ('𘜵𗿒𗙏','呼告与大音','-1 1',
     '词4619大音，谚语22B2雷声大，均作𗙏𗿒。取后字末、前字首。刻①7B43a释詈又列呼告，所用𗢴也有𘡢。词4661骂詈二字中的𗗅同有此件。','大音与呼告相近，文例未指詈骂。照同样取法，重赏一词也有两段可取，单据字形不能择定。','宽取',
     {4619:'𗙏𗿒',4567:'𗙀𗿒',4661:'𗙣𗗅'},
     {'文海刻①7B43a':'𗅮𗢴','谚语22B2':'𘛻𗙏𗿒'}),
    ('𘘕𘘑𘀏','切上取首与切下同首字','1 -1',
     '文海1.80.211上字𘘑供首。下字𘀎不能供末，却与𘀏同首。仅𘀏能以同首字身份供末。词5588代北用𘀏，文海①5A32b释及人名，另见记音。','𘀏与正切下字李栏分别读pu1、mur1，不能代为切下。形近处只在字首，未见换用的原条。','宽取',
     {5588:'𗠚𘀏'},{'文海①5A32b':'𘀏𗫂'}),
    ('𗙒𗙆𗓍','互作切下而前取下字','1 3:4',
     '文海1.26.141、131互用𗙆、𗙒为切下，两字共首。𗙒切上𗒿无后段，改查同首𘡊的字，唯𗓍可供连续后两件。','借同首字不能当原切。𘡊常见，𗓍与𗒿字音及字义悬隔。所拟后段最弱，故与正序对举，不据此推声韵分写。','宽取',
     {},{}),
    ('𗮼𗮳𗿅𗅾','腹肋与腹肋亲服','1 2 2',
     '词12114腹肋。刻①81A41a胯条列𘀟𗮼，同音丁10A45背隐又有𗮼𗅾。律令⑧30A3写𘀟𗮼𗿅𗒜腹肋亲服。首取胯，末取肋，中取亲。词8800胯骨、263肋肉、11835亲友。','中件𘡊常见，紧接的服字也有此件。亲属称谓只能旁证用法。单字肾脏一义未据以拼形。','宽取',
     {12114:'𘀟𗮼',8800:'𗮳𗹼',263:'𗁮𗅾',11835:'𗿅𗑟'},
     {'文海刻①81A41a':'𘀟𗮼','同音丁10A45 背隐':'𗮼𗅾','律令⑧30A3':'𘀟𗮼𗿅𗒜'}),
    ('𗡨𘋩𗄖','行与助之间的两种写法','2 3:4',
     '前见lexeme_notes所论聪颖诗3A2、格言诗8A4同作𗄖𘋩𗡨。另核格言诗8B8作𗄖𗅋𗡨，聪颖诗7B3另有𗺌𗡨。行字与助字在中间换字后仍隔一位相从，后段恰是行字末两件。','切勿把两种诗中同串当作独立造字记录。前段来自虚词，换成不字便无此件。增列宽取，只用于检验是否改变先后。','宽取',
     {707:'𗄖𗶷',5741:'𗡨𗡼'},
     {'聪颖诗3A2':'𗄖𘋩𗡨','格言诗8A4':'𗄖𘋩𗡨','格言诗8B8':'𗄖𗅋𗡨','聪颖诗7B3':'𗺌𗡨'}),
]

def main(path,save):
    Z,R,L,W,E=inputs(path)
    T={t['字']for t in read('tenth') if t['分组']=='余' and t['复算组']=='待证' and '缺段' not in t['上轮所缺']}
    C={t['字']:t['原对']for t in read('control')}
    root={t['字']for t in read('early10')if t['新383']}-{t['删字']for t in read('tenth_swaps')}
    assert (len(T),len(C),len(root))==(60,90,344)
    ix=defaultdict(set)
    for x,s in Z.items():
        for i in range(len(s)):
            for j in range(i+1,len(s)+1):
                ix[s[i:j]].add(x)
    gloss=defaultdict(list)
    mates=defaultdict(set)
    loci=defaultdict(list)
    for t in E.values():
        l,s=t['location'],t['text']
        loci[l].append(s)
        if '文海'in l and len(s)>2 and s[1]=='𗫂':
            gloss[s[0]].append((l,s))
    fan={x:{r[i]+r[i+1]for r in R[x]for i in (27,35,37)
            if r[i] in Z and r[i+1] in Z and len({x,r[i],r[i+1]})==3}for x in Z}
    held,tr=defaultdict(list),defaultdict(list)
    for i,t in enumerate(W,1):
        w,g=t['word'],t['explanationCN']
        if len(w)==2 and set(w)<=Z.keys() and len(set(w))==2:
            held[w[0]].append((w[1],i,g))
            tr[g].append((w[0],w[1],i))
            for x,y in (w,w[::-1]):mates[x].add(y)
    cases=[]
    for word,route,picks,basis,limits,tier,ws,ls in CASES:
        x=word[0]
        assert x in T and len(word)==len(set(word))
        assert len(picks.split())==len(word)-1
        pieces=[]
        for y,key in zip(word[1:],picks.split()):
            seq=''
            for pos in key.split(','):
                if ':' in pos:
                    a,b=map(int,pos.split(':'))
                    seq+=Z[y][a-1:b]
                else:
                    i=int(pos)
                    seq+=Z[y][i-1 if i>0 else i]
            pieces.append(seq)
        assert ''.join(pieces)==Z[x],(x,pieces,Z[x])
        for i,w in ws.items():
            assert W[i-1]['word']==w,(x,i,W[i-1])
        for l,k in ls.items():
            assert any(k in s for s in loci[l]),(x,l,k,loci[l])
        cases.append([x,route,word[1:],'，'.join(y+'取'+s for y,s in zip(word[1:],pieces))+'。',basis,limits,tier])
    assert {'𗥊𗙅'}<=fan['𗘎']&fan['𗸨']
    assert ix['𘤃𘥦']==set('𗄒𗓝𗞺𗺪')
    assert '𘘑𘀎' in fan['𘘕'] and '𗒿𗙆'in fan['𗙒'] and '𗶡𗙒'in fan['𗙆']
    check('lex11_cases','字 途径 供字 取法 依据 限制 级别',cases,save)

    # All figures are counts of
    # matched derivations, not additional judgments on individual graphs.
    hits=defaultdict(list)
    procedures=['同译换首','同译换首倒取','同首三词','同首三词反取','释中三取','释中三取反取',
                '上取前段','下取前段','整字接释首','整字接释尾','两书同串','两书同串且易中']
    for a,ys in sorted(held.items()):
        for x,i,g in ys:
            if len(Z[x])==2:
                for b,y,j in tr[g]:
                    if len({a,b,x,y})!=4:continue
                    for v,k,h in ys:
                        if g==h or v in {a,b,x,y}:continue
                        for u,t,case in [(y,v,'同译换首'),(v,y,'同译换首倒取')]:
                            if Z[u][0]+Z[t][0]==Z[x]:
                                hits[case].append((x,u+t,f'{i} {j} {k}'))
            if len(Z[x])==3:
                for y,j,h in ys:
                    if x==y or g!=h or len(Z[y])!=3 or Z[y][0]!=Z[x][0]:continue
                    for v,k,other in ys:
                        if v in {x,y} or len(Z[v])!=3:continue
                        for step,case in [(1,'同首三词'),(-1,'同首三词反取')]:
                            if Z[v][::2*step]==Z[x][1:]:
                                hits[case].append((x,y+v,f'{i} {j} {k}'))
    for x in sorted(Z):
        for y in sorted(mates[x]):
            if len(Z[x])!=3 or Z[y]!=Z[x][0]:continue
            for l,t in gloss[y]:
                if x not in t[2:]:continue
                others=sorted((set(t[2:])-{x,y}-set(STOP2))&Z.keys())
                for u in others:
                    for v in others:
                        if u==v:continue
                        for step,case in [(1,'释中三取'),(-1,'释中三取反取')]:
                            if Z[u][::step][0]+Z[v][::step][-1]==Z[x][1:]:
                                hits[case].append((x,y+u+v,l))
        for pair in sorted(fan[x]):
            for step,case in [(1,'上取前段'),(-1,'下取前段')]:
                h,t=pair[::step]
                for j in range(1,len(Z[x])):
                    if Z[x][:j] not in Z[h]:continue
                    for v in sorted(ix[Z[x][j:]]-{x,h,t}):
                        if Z[v][0]==Z[t][0]:
                            hits[case].append((x,h+v,pair+' 第'+str(j)+'件后'))
        # Require an independent graph for a prefix of at least two parts.
        for j in range(2,len(Z[x])-1):
            for y in sorted(ix[Z[x][:j]]):
                if Z[y]!=Z[x][:j]:continue
                for l,t in gloss[x]:
                    for v in sorted((set(t[2:])-{x,y}-set(STOP2))&Z.keys()):
                        for tag,case in [(Z[v].startswith,'整字接释首'),(Z[v].endswith,'整字接释尾')]:
                            if tag(Z[x][j:]):
                                hits[case].append((x,y+v,l))
    # Compare windows ending in the target. Keep distinct titles, not separate
    # copies of an example in several shards of the lexicon.
    triples=defaultdict(set)
    between=defaultdict(set)
    for t in E.values():
        line=t['text']
        for a,b,x in zip(line,line[1:],line[2:]):
            if a in Z and b in Z and x in Z and len({a,b,x})==3:
                triples[a+b+x].add(t['work'])
                between[a+x].add(b)
    for tri,books in sorted(triples.items()):
        a,b,x=tri
        if len(books)<2 or len(Z[x])!=3 or len(Z[b])!=3 or len(Z[a])<2:continue
        if Z[b][1]+Z[a][-2:]!=Z[x]:continue
        hits['两书同串'].append((x,b+a,tri))
        if len(between[a+x])>1:
            hits['两书同串且易中'].append((x,b+a,' '.join(a+y+x for y in sorted(between[a+x]))))
    stats,paths=[],[]
    for case in procedures:
        rows=hits[case]
        count=[len(rows),len({x for x,_,_ in rows})]
        for g in (T,C):
            count.extend([sum(x in g for x,_,_ in rows),len({x for x,_,_ in rows if x in g})])
        count.append(sum(C.get(x)==uv for x,uv,_ in rows) if not case.startswith('释中三取') else '')
        stats.append([case,*count])
        paths.extend([case,x,uv,k,C.get(x,'')] for x,uv,k in rows if x in T or x in C or len(rows)<70)
    print(stats)
    check('lex11_test','条件 合式数 字数 待证式 待证字 对照式 对照字 合原对式',stats,save)
    check('lex11_paths','条件 字 供字 词序或位置或切法 原对',paths,save)

    abstain={
        '𗁺':'𗱙与𗲨等都能给中件。上字𘏊可给首，切下仍无末段。',
        '𗂌':'词337刚强可取𗃎首。末三件独见𗕳，变化一义未与刚强相联。',
        '𗋣':'同列鬼怪的𗝸等能给末件。首两件多见血、脉、凝结诸字，未得相连文例。',
        '𗌱':'《立》⑤8B2b本字前有𗼄。词11065方便𗼄𘕤恰能给全，𘕤不见本句，未得方便与诈的互证。',
        '𗍪':'刻①52A73a及同音丁32B26可见亲近一词。与串中亲字均未能依次取两段。',
        '𗎿':'刻①55B71a锈斑二字同列。𘦡另见缚、绳、带等字，未能证明借以写斑。',
        '𗐮':'𗟉词尾具本字整形。词5336乳头与6403球丸仍无法区分加件或截取。',
        '𗑚':'释文内轻𗥫能给后段。心𗤶不具所需前两件，声调说明不入义证。',
        '𗒏':'𗐽、𗒎均可供前，但歌乐不能直接解释借音的乐。末段无明确来源。',
        '𗓊':'𗒯、𗑁同列反切且都有𘡊。𘅳能独给末两件，切字却无此段。',
        '𗕠':'刻①56B12b以歌曲计首。后两件虽见于引导字，不能转用汉字首的引领义。',
        '𗘰':'𗰞可兼据同词与同义给末，见4514。首件另仅见𗘱，归伏义未合。',
        '𗘾':'T0665卷5法螺用吹，T0279卷27见螺文。𘡢可从声字求，𘥁所从未定。',
        '𗙨':'𗙨与𗘽在4666惊吓同词，但前两件只好转取𗘻或𗙉，末三件独出于争字。',
        '𗙬':'首件须取𘟇。可供后件的𘁕、𘛖、𘟛未见与束丘词内相连。',
        '𗛣':'同译摇动的𗇾、𗚛均可给末。前两件只见𗞞，尚难从摇摆立说。',
        '𗠻':'同音丁20B51背隐以语言无碍释口才。词5555、16062食物均能拼合，不得以汉语口吃之吃字为据。',
        '𗢎':'横死取𗢏首可通。𗧒见7374降生、7375出生而有末件，未见生与杀连文。',
        '𗦅':'词6570心重的两字可整配。刻①59A23a却用此词释愚。𗧜在6876作髓，不能据难字一训取形。',
        '𗫱':'刻①32B11b言山间悬。人名黔敖又用本字，未见山间诸字可配两段。',
        '𗭶':'𗭮独给前两件，词294绒毛又见之。后段众多，未能从绒衰取定。',
        '𗱓':'𗍪也释亲近。前两件只见𗋾、𘌝、𘑙，今未能以鱼义说明。',
        '𗳐':'刻①22A62b、③15B43a可取𗲧末，首件仍缺。类林⑦3B7张弓用𗪃，非可供首的𗳋。',
        '𗴆':'刻①23B62b及③18B52a互见词中两字。不借汉语秫的禾谷义求件。',
        '𗹅':'同音丁27A23背隐有𗙏可给末。𗹀张口虽可给首，与喉塞之别未明。',
        '𗺊':'刻①17A63a矿藏二字同见。两供字限无式字须取𗢙。词4868三足倒取又能拼合，义皆不近。',
        '𗺢':'刻①7B12a及55B72a见同一姓氏。与𗎿同切，构件却无共段。',
        '𗻠':'𗻱与本字同为草名，首件可定一处，未能据末件𘫴在草名中复原另一处。',
        '𗻿':'𗗷可给末件，前两件只见𗻼、𘝷。T0220卷71声音一说不补前段。',
        '𗼼':'孙子刻⑥23B4b库莫奚后有地字。词11355地界、11427地隅可合形，原句所说边疆未作这两词。',
        '𘂷':'𘂴、𘂹等同训尾而共𘤩。记音用法与尾义的联系及后件取自何处未定。',
        '𘂼':'刻①69A61b与同音丁16A125同有光明。后两件独见𗝉，不能据近音地名补。',
        '𘅿':'哺、谋所译未见同一词内对应。所列上、下字均不能给所需形段。',
        '𘈀':'词299、12167毛线两写，𘥖可认。能给后两件的六字尚难与线义相联。',
        '𘈻':'刻①87B22a与同音丁12A42同用配种、驹等字，首件另见肋、昔等，尚无配合。',
        '𘋙':'同音丁29A62所列语字𘒣供末，两个急速字俱无首件。𗛏同声母而来义较远。',
        '𘎓':'𘎘虽有嗅闻义，刻①63B61a、37B13b都说听闻知觉。不能因汉译兼用闻字而取。',
        '𘏤':'𗤆与本字均记姓氏勒、利，且同末。𘏓的利息、𘏽的吉利不能补首。',
        '𘐮':'𘏿、𘐺两字供首两件。未得以监、逼迫义联系桀字的夏文依据。',
        '𘔣':'词16009作祟另有𘘏。𗢛能给后，前件多用于连接、亲近，未得互释。',
        '𘔱':'同音丁5B45与纂要俄9A4尚可证词序正反。𗳕一字已经足供倒件。',
        '𘕏':'同音善27A35有寻、语。𘕎听独给首，后段虽见眺字，未有听眺与寻的互释。',
        '𘚍':'地名祁嵬见《立》②4A3。名中的𘛬未给可取段，不能据汉音近字臆补。',
        '𘛘':'𘞒独供首，疑惑义与伸展未合。两组切字也不能相补。',
        '𘛬':'首件独见启明星的𘛭，与山梁之义无近证。𗳿、𗴇、𘖻均可供后段。',
        '𘜰':'𘜱与本字同首，带义又合。𘑱的闩字即使能给末，也不能径引作马具。',
        '𘞕':'词552抚摸的两字均能给末。另有旺、汪记音用法，不能径从抚摸义推形。',
        '𘟕':'肩梁𗏶可供末，𘗅独给前。16593镀锡、16594锡铁未见与鼻梁、肩梁相证。'
    }

    chosen={r[0]:r for r in cases}
    assert T==abstain.keys()|chosen.keys() and not abstain.keys()&chosen.keys()
    assert len(cases)==len(chosen)==12
    for x,row in chosen.items():
        for method in procedures:
            if any(t[0]==x for t in hits[method]):
                assert any(t[0]==x and t[1]==row[2] for t in hits[method]),(x,method)
    scan=[]
    for x in sorted(T):
        seq=Z[x]
        pairs=set()
        for j in range(1,len(seq)):
            for u in ix[seq[:j]]-{x}:
                for v in ix[seq[j:]]-{x,u}:
                    pairs.add(u+v)
        assert pairs
        direct={p for p in pairs if p in fan[x]}
        fixed=set.intersection(*(set(t) for t in pairs))
        double={p for p in pairs if set(p)<=root}
        whole={p for p in pairs if p[1] in mates[p[0]]}
        tests=[name for name in procedures if any(t[0]==x for t in hits[name])]
        scan.append([x,seq,len(pairs),''.join(sorted(fixed)),len(double),' '.join(sorted(double)),
                     ' '.join(sorted(fan[x])),' '.join(sorted(direct)),len(whole),' '.join(sorted(whole)),
                     ' '.join(tests),chosen[x][1] if x in chosen else '待证',
                     chosen[x][5] if x in chosen else abstain[x]])
    check('lex11_scan','字 构件序 可合对数 必含供字 两无式对数 两无式 反切 切字直合 整词可合对数 整词供字 试中 取舍 考按',scan,save)
    print('tables',len(cases),len(scan),len(stats),len(paths),
          'two roots',sum(bool(r[4])for r in scan),'whole',sum(bool(r[8])for r in scan))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Run without -O')
    opts=parser.parse_args()
    main(opts.inputs,opts.write)
