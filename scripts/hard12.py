"""Twelfth pass: 26 difficult graphs, excluding the least attested subset.

The proposed semantic bridges are judgments. The controls enumerate matches
under the same conditions in the pinned lexical sample, not p-values.
"""
import argparse
from collections import Counter, defaultdict
from itertools import permutations
import gzip
import json
from pathlib import Path

from few import variants
from revisit import inputs
from tenth import read, check

CASES=[
 ('𗏒','肚肠与肠缠','𗏎𘀮','腹取首𘫺，卷取末𘣃𘠢。',
  '词2895肚肠。2913、2914腹肚，𗏜后可接𗏎或𗵴胃，胃亦有𘣃。刻①65B52b腹、刻③4A42a胃、刻①84A62a缠都用𘀟𗎨𘂤“腹肠中”。词2712𗎨𗬂肠缠。参③12A41b卷与词12145卷缩。',
  '借肠缠说明为何试取卷。缠与卷缩仍有别，三条都没有明指卷字。也可从厚等字取同段。','宽取'),
 ('𗑊','夜晚两词与切上','𗐴𗪬','𗐴首二件DCAB，𗪬第七至十二码BECCCQ，合𗑊。',
  '词6681𗤼𗪬、3232𗑊𗜣同译夜晚。刻①55B12a前后列这两词，22B23a和60A11b又互见。𗤼用𗐴𗢈切，取上字及同词下字。',
  '切语属于𗤼。𗐴读nju1，𗑊读ŋa2，不据此拟本字反切。BECCCQ从𘢰后两笔起，跨件截取。','宽取'),
 ('𗛫','洗涤和清洁','𘜲𗐷𗢅','凉字𘜲留上下件，把𗐷末、𗢅首所共有的BEAA写一次，置于下左。',
  '词9173𗰷𗛫与9171𗰷𗋲同译洗涤。刻①72A51a释𗋲有𗉽𘓮。刻①60B11b又列𗐷𗢅、𗉽𘓮，两词3116、1725均作清洁。另参词1207阴凉。',
  '𗐷和𗢅所用的是𘡽，𗛫作𘡿，笔码相同仍有形别。凉给出原有的上下两件，尚无同句用凉解洗的证据。','宽取'),
 ('𗭾','分明两写与网疏','𗮀𗴉','明字𗮀、间字𗴉各取首件，合𘢤𘣃。',
  '𗞕后接二字同作分明（5245、5246），𘟁前亦互换作明亮（8699、8704）。李栏同bju1，Miyake、克氏两栏也合。倒序𗭾𗞕（8698）在杂抄12B6说天网疏，试借𗴉缝间之间（9671）说明右件。',
  '龚栏bju1与biu1有别。疏义取自整词。刻①10A31a、43A72b互释的𗗬也能供𘣃，择𗴉只因另见“缝间”。','宽取'),
 ('𗰟','圆圈、碾场与末件增笔','𗰙','圆字𗰙保留𘢰𘡃，末𘠴换𘡧（AMC增一A为AAMC）。',
  '异写表另四字同在末位作此换。词14477圆圈，10252碾场。刻①33B61a、①78A31a以碌碡、碾、谷物相释，同音丁13B55释碾场亦有𗵞𘌎。词5536𗠇𗵞、5559𗠇𘛠的食、黍都以𘡧收尾。',
  '只试取圆字的变形。不能由形似断为通用异体，食、黍也无从择一。另有九对字头同样增笔，字义多不相干。','宽取')
]
NOTES={
'𗃧':'刻①58B62a末𘟣正可供末件，另一怙条70B51a相应处换𗁁。依靠义的𘑏、𘎉虽然同有𘦯、𘣟，两件在本字都不见。',
'𗋴':'词3896榨汁与3897汁渣同首。刻①34A31a以酪汁流后遗渣释糟。𗋗另训糟糠且合首两件，但刻①18B61b只释穷尽，且汁渣两字都不供末。',
'𗌇':'格言诗4A8末𘖑𗌇另见同音24B75，释为买卖不成。𗳦、𗶦等齐都能给𘤬，均不在两例中。首段必取𗋵，尚乏第二项支持。',
'𗗭':'刻①66B11a的𗖞、𗝿俱含末件，侍字𗶱有其异写𘤩。54B41a另列𗣦、𗶻、𘎍，后三字共享𘢌𘤔，与本字前段仍不合。',
'𗝶':'圆圈词14477须与碾场词10252分开。𗰙圆与𗰟场都能给末两件，换去它们相异的末件即无法鉴别。词5179后字𗲕本身不能取。',
'𗫕':'刻①76B72a、49A31b两条互见，六韬⑥33A4又见𗫕𗟻“荡击”。末三件仅𗌝、𘙦另有。后两字同读sjij2，词12056乌龟可参。本字tho̱1虽为𘙦去首三码GAB所得，读义俱远。',
'𗭐':'刻①37A41a有𗙮𗭐、𘖊𘅙及正字。词4674、16519均足迹。𘀏仅差一件且有类换，却是布、博等对音字，不宜混用。',
'𗯟':'刻①20A42b释检兼言闻听。𗯞、𗤪以鸣义共享𘢪，第二件𘢒在观察、验明两词的字中未获照应。不能因听闻就先定取鸣。',
'𗰾':'T0279卷66写𗍁𗰾，卷64同译垣墙却写𗍁𗰽。刻③3B61a以城堡释𗰽。两字码位相邻、首同尾异，疑有录字出入。不可用这一处证明巫字借墙义或由墙造。',
'𗲏':'聿斯歌12.1、天舌3.6都有𗧹𗲏，指灾厄。格言诗7A2却对愤怒。能改换前两件供字的四字没有同时符合两处的线索。',
'𗶢':'刻①71A31a以三组嗔怒释嗔，所列余字均不供𘢷𘣗。按原切法须经𗶫，且须经𗋃。两字连为穷尽（1952），不能据依赖链挪作嗔怒义。',
'𗼔':'词11157常杰的下字𘆑还见于刻①70B51a依靠义。其三件均不入本字。人名所用的常与单字栏的丑仍缺另一同名写法可校。',
'𘉠':'𘝵𘉠窃与𘝵𗁦自高同用己字，𗁦能供末两件。拿威仪字𘉢补首虽可形合，谦词和自高之间仍隔一层。',
'𘊧':'律令⑳11B5在丧葬筵设条用𘂦𘊧，与词中汉年相合。首可取𘊥清除，末可取𗰿易换，但这只是借单字栏的熄义，难与年相通。',
'𘊭':'刻①19B63b有𘊲分，词2573为二分之一。另有𘊬均字只差末件，刻①71B32b义在消除差别。均、分都不足以证明利息的造法。',
'𘌼':'同音丁27B48与T0279卷27并见𘌼𗣽。同用首件的𘌶、𗂜相连为圆满（399）。六个能给后段的字仍多训看、瞧。圆义只能及一侧。',
'𘎜':'刻③20A32a释胎衣列𗴺𘀟𘎜𗵳，可读母腹、胎乳。词2755胎盘。末𘤘𘠴也入𗌝、𗫕、𘙦等，不能单指胎。𗎳及该条所列母、腹、乳都不供首件𘦱。',
'𘑚':'8068雨露另有13701反作𘉌𗼮。露字𘉌可供末件，雨字𗪴、𗼮共𘠣𘠛𘤊𘠢。𘦷全表只见本字。雨衣（3587）与浣衣（3578）相对也只补末。',
'𘑞':'同为大象的12191、15072共用𘁉。替换字𘁆与𘁉都以𘤘起，𘑞却没有。犀牛、神牛两词又同用𗱆，神字𗼈只可给末件。',
'𘑯':'同音丁8B63对举𘑯𗭁与𗁪𗧪。两对音字均不给本字首件，末件虽见于𗓴、𗓶褐字，仍不足以断为取褐。',
'𘒤':'词15373朗杰、15374勒赎两下字不能给所需形段。𗞥咏与本字李音lej2、le2近而不同，单字栏的乐属译音，不能代为音乐义。'
}

def run(base,save):
    Z,_,L,W,E=inputs(base)
    U=set(Z)
    Q={t['字']:t for t in read('eleventh') if t['分组']=='难' and t['级别']=='待证'}
    G={t['字']:t for t in read('gate11')}
    A={r[0]:r for r in CASES}
    assert len(Q)==26 and set(Q)==NOTES.keys()|A.keys() and not NOTES.keys()&A.keys()
    _,alt=variants(base/'few11var.html',Z)
    book=json.loads((base/'tin6.json').read_text('utf-8-sig'))
    lex={r['字']:r for r in book['characters']}
    dialect={a[0]:a[7] for a in json.loads(gzip.decompress((base/'entries.json.gz').read_bytes()))['rows']}
    def fq(x):
        a=lex.get(x,{})
        return [a.get('文海 反切上字',''),a.get('文海 反切下字','')]
    def stk(x):
        return lex.get(x,{}).get("N4522笔画码",'')or''
    def matches(x,y):
        return ''.join(label for i,label in [(0,'李'),(1,'龚'),(3,'M'),(4,'克')]
                       if dialect[x][i] and dialect[x][i]==dialect[y][i])
    def has(where,what):
        return any(t['location']==where and what in t['text'] for t in E.values())
    for i,w in [(2895,'𗏎𗏒'),(2913,'𗏜𗏎'),(2914,'𗏜𗵴'),(2712,'𗎨𗬂'),(12145,'𘀮𗴊'),
                (6681,'𗤼𗪬'),(3232,'𗑊𗜣'),(9173,'𗰷𗛫'),(9171,'𗰷𗋲'),(3116,'𗐷𗢅'),(1725,'𗉽𘓮'),
                (1207,'𗇮𘜲'),(5245,'𗞕𗭾'),(5246,'𗞕𗮀'),(8699,'𗭾𘟁'),(8704,'𗮀𘟁'),
                (8698,'𗭾𗞕'),(9671,'𗴉𘂳'),(14477,'𘍞𗰙'),(10252,'𗶪𗰟'),(5536,'𗠇𗵞'),
                (5559,'𗠇𘛠'),(12056,'𘀎𘙦'),(2755,'𗎳𘎜')]:
        assert W[i-1]['word']==w,(i,w)
    for ref,text in [('文海刻①65B52b','𘀟𗎨𘂤'),('文海刻③4A42a','𘀟𗎨𘂤'),('文海刻①84A62a','𘀟𗎨𘂤𗬂'),
                     ('文海③12A41b','𘀮𗴊'),('文海刻①55B12a','𗤼𗪬𘃞𗑊𗜣'),('文海刻①72A51a','𗉽𘓮'),
                     ('文海刻①60B11b','𗐷𗢅𘃞𗉽𘓮'),('杂抄12B6','𗭾𗞕'),('文海刻①33B61a','𗵞𘌎'),('文海①78A31a','𗵞𘌎'),
                     ('同音丁13B55 背隐','𗶪𗰟𗵞𘌎'),('T0279 卷64','𗍁𗰽'),('T0279 卷66','𗍁𗰾'),
                     ('文海刻①76B72a','𗫕'),('文海刻①49A31b','𗫕'),('六韬⑥33A4','𗫕𗟻'),('文海刻③20A32a','𗴺𘀟𘎜𗵳')]:
        assert has(ref,text),(ref,text)
    assert Z['𗏎'][0]+Z['𘀮'][-2:]==Z['𗏒'] and Z['𗵴'][-1]==Z['𗏒'][1]
    assert Z['𗮀'][0]+Z['𗴉'][0]==Z['𗭾'] and matches('𗭾','𗮀')=='李M克'
    assert fq('𗤼')==list('𗐴𗢈') and stk('𗐴')[:4]+stk('𗪬')[6:12]==stk('𗑊')
    assert Z['𗐷'][-1]==Z['𗢅'][0]=='𘡽' and Z['𗛫'][1]=='𘡿'
    assert stk('𘙦')[3:]==stk('𗫕') and L['𘙦']==L['𗌝']=='sjij2'
    assert {x for x in Z if '𘣍𘤘𘠴'in Z[x]}==set('𗫕𗌝𘙦')
    assert all('𘤘𘠴'in Z[x] for x in '𘎜𗫕𘙦𗌝')
    assert set(alt['𘠴','𘡧'])==set('𗡄𗿶𘈝𘗥')
    assert all(Z[y].endswith('𘡧') for y in '𗠇𘛠𗰟')
    # Word keys collapse duplicate rows, retaining the last numbered gloss.
    words={};eng={};bx=defaultdict(set);by=defaultdict(set);pairs=defaultdict(set)
    for i,t in enumerate(W,1):
        w=t['word']
        if len(w)!=2 or len(set(w))<2 or not set(w)<=U or not t['explanationCN']:continue
        words[w]=i;eng[w]=t['explanationCN']
    for w in words:
        a,b=w;bx[a].add(b);by[b].add(a)
        pairs[eng[w]].add(w)
    # Mutual substitution in both word positions.
    twins=[]
    for x in sorted(U):
        for y in sorted({q for z in by[x] for q in bx[z]}):
            if y<=x:continue
            a=sorted(t for t in by[x]&by[y] if eng[t+x]==eng[t+y])
            b=sorted(t for t in bx[x]&bx[y] if eng[x+t]==eng[y+t])
            if a and b:
                loci=['%d,%d'%(words[t+x],words[t+y]) for t in a]+['%d,%d'%(words[x+t],words[y+t]) for t in b]
                twins.append([x,y,''.join(a),''.join(b),' '.join(loci),matches(x,y),int(Z[x][0]==Z[y][0]),int(x in G[y]['须经字']),int(y in G[x]['须经字'])])
    assert any(a+b=='𗟓𘞈' for a,b,*_ in twins)
    check('hard12_twins','甲 乙 同译时共前字 同译时共后字 词序 同栏 共首 甲先 乙先',twins,save)
    # Restrict to the same two words in the same gloss, allowing both orders.
    ie=defaultdict(set);ev=defaultdict(set)
    for t in E.values():
        if '文海'not in t['work']:continue
        s=t['text']
        for i in range(len(s)-1):
            w=s[i:i+2]
            if w in words:
                ie[w].add(t['location'])
                if s[1]=='𗫂':ev[w].add(s[0])
    controls=[]
    night=[]
    for j in (0,1):
        pools=0;shared=0;hit=0;both=0
        for v in pairs.values():
            for w,t in permutations(sorted(v),2):
                if len(set(w+t))<4:continue
                u=fq(t[0])[j]
                if len(u)!=1 or u not in U or u in w+t:continue
                x=w[0];z=t[1]
                if not all(stk(q) for q in (x,u,z)):continue
                pools+=1
                loc=sorted(ie[w]&ie[t])
                shared+=int(bool(loc))
                cuts=[i for i in range(3,len(stk(x))-2) if stk(x)[:i] in stk(u)and stk(x)[i:]in stk(z)]
                if cuts:
                    hit+=1;both+=int(bool(loc))
                    night.append([x,words[w],words[t],'上下'[j],u,z,' '.join(map(str,cuts)),' '.join(loc)])
        controls.append(['夜晚','切'+'上下'[j],pools,hit,shared,both])
    check('hard12_cut','字 本词序 另词序 切 另首切字 另末字 切口 同释',night,save)
    # Retain an outer pair; insert one copy of overlapping four stroke codes.
    F=defaultdict(set);slots=defaultdict(set)
    for y,z in Z.items():F[z].add(y)
    for w in words:
        a,b=w
        if len(stk(a))>=4 and stk(a)[-4:]==stk(b)[:4]:slots[stk(a)[-4:]].add(w)
    for side in (0,1):
        frames=join=eq=0;hits=[]
        for x,z in sorted(Z.items()):
            if len(z)!=3 or not stk(x):continue
            for y in sorted(F[z[0]+z[2]]):
                if len(stk(x))-len(stk(y))!=4:continue
                for p in range(3,len(stk(x))-6):
                    if stk(x)[:p]+stk(x)[p+4:]!=stk(y):continue
                    t=stk(x)[p:p+4];frames+=1
                    for ab in sorted(slots[t]):
                        if x in ab or y in ab:continue
                        join+=1
                        for cd in sorted(pairs[eng[ab]]-{ab}):
                            if len(set(ab+cd+x+y))<6 or not ie[ab]&ie[cd]:continue
                            eq+=1
                            for u in sorted({x+k for k in bx[x]}|{k+x for k in by[x]}):
                                if len(set(u+ab+cd+y))<7:continue
                                for u2 in sorted(pairs[eng[u]]-{u}):
                                    k=u.index(x)
                                    if u[1-k]==u2[1-k] and u2[k]in ev[[cd,ab][side]]:
                                        hits.append((x,y,ab,cd,u,u2))
        if side==0:assert ('𗛫','𘜲','𗐷𗢅','𗉽𘓮','𗰷𗛫','𗰷𗋲') in hits
        controls.append(['洗浴',['用同译词','用原词'][side],frames,join,eq,len(hits)])
    check('hard12_control','例 条件 入口 合形 同释 末项',controls,save)
    swaps=[]
    for x,s in sorted(Z.items()):
        if s[-1]=='𘠴':
            for y in sorted(F[s[:-1]+'𘡧']):
                swaps.append([x,y,s,Z[y],L.get(x,''),L.get(y,''),matches(x,y)])
    check('hard12_field','甲 乙 甲形 乙形 甲音 乙音 同栏',swaps,save)
    assert len(swaps)==10 and any(r[:2]==['𗰙','𗰟']for r in swaps)
    notes=[]
    for x in sorted(Q):
        s=Z[x]
        targets=sorted({u for u in U if u!=x and len(Z[u])==len(s) and sum(a!=b for a,b in zip(s,Z[u]))==1
                        and all(a==b or alt[a,b] for a,b in zip(Z[u],s))})
        notes.append([x,s,Q[x]['四栏'],G[x]['须经字'],G[x]['牵连字'],
                      ' '.join(str(words[w])for w in words if x in w),''.join(targets),NOTES[x]if x in NOTES else A[x][5]])
    check('hard12_notes','字 构件序 四栏 原须经 原牵连 两字词序 同换参字 考按',notes,save)
    check('hard12_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    print(controls,len(twins),Counter((len(r[5]),r[6])for r in twins))
    print([r for r in night if r[0] in Q])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
