"""第九轮少证字。运行 python scripts/minor9.py --inputs ../.tangut [--write]。
同一结构限定为运算符、分枝、叶位均同。异写沿用 few.py 的表和校验。
各式均据已见材料设定，分母只说明在此条件下有多少平行例。
词序依 tin6.json，字头拟音依 entries.json.gz，韵书位置取本项目韵表。
前后段按目标顺序，换写前另存原段。代表供字不排除同族其他字。
"""
import argparse
import gzip
import json
import re
from collections import defaultdict
from pathlib import Path

from few import variants, difference
from lineage import ids_table, inputs, read, check


CASES = [
 ('𗉦','同切拼合后换中','𗉓','𗟻','𘠡','𘤜𘠢',
  '房、使、意三字同切𘀈𘎫。取房首与使末二件恰得意。依𗑫的F15F2换中件，右邻同为𘠢。索氏栏本字phi，三字phi1。',
  '直接换写𗉣已足以解释字形。三字拼合是同音参照，不能证明房、使先造，也不能定本字声调。','𘠡','𘢰𘠢','𗉣'),
 ('𗰲','同切左件与羊类右件','𗰱','𘂗','𘢵','𘤺',
  '二件左右且不重件，左同的𗰱𗰴承𗰵一条明切𘖢𗫐（06.141），四栏各自同音。右同的仅𘂗羔羊。可据左件试查李氏gu1。',
  '取𗰱代表三字，未定谁先。重件𗰰读kjir2。𗅻与𗿘鹊共末两件，且同音，不能径定羊义。西田号190-053旧有释放疑训。','𘢵','𘤺',''),
 ('𘎅','上下左右换位','𘎌','𗻵','𘦯','𘤃',
  '《明堂我》①5B4连书𗻵𘎌𗒞，逆取前二字的首件。𘎌与𗻙共𘩢，𘎒与𗻵共𘫜。𗻙𗻵的左件均为𘤃，另见词序1173菜名两字之下。',
  '两字邻接未必成词。𘎌𘎒同音，𗇚𘛙共下件而异音。可查菜蔬药草，不定为薄荷，不移录邻字读音。','𘦯','𘤃','')
]

NOTES = {
 '𗀦':'固定上横，另保留下排任意两位，仍无同框邻字。故单查草类末件不能定位缺口。',
 '𗈖':'只见𗈇北可换左下。上件与下排右两件分属两层，把这三件连读成北部件会抹掉另一个左下件。责骂义尚缺同词。',
 '𗉦':'同框换中另有𗉜争，音不合。末两件原样照取也可用𗥦头等，均不能给出同切三字的对照。换写只是一种解释。',
 '𗊲':'索氏4313另形将右上写作𘡃。与𗶶异写比较时，须把右方上下二件转成左右。不可据线性顺序直接合并。',
 '𗍯':'同框一换只剩𗋜。原可比的𗍗𗿸在同一段前还有𘠨𘠁。共尾两字的we2无从移到枝杈。',
 '𗎪':'同框保右仅𗅔𗮋𘈞𘕏。𗮋与𘚄互供所共的𘩁，在这里改配𘠵，左右分别取𗎧、𗮋虽都可联想到舌根音，却不能判定一读。',
 '𗏌':'先以索氏lde不计调检同音，再找同框邻字，无交集。索氏栏相近者李氏既有le2又有lew1，不能据转录强补韵。',
 '𗝅':'𗝴与本字末件之差见𗂓两写，二字中件又都可改写𘤻。三件同框并有这两重关系者另有𗍏𗍙、𗨟𗩳。前一对读sju2、we2，故不移读。',
 '𗫘':'项目笔码把𗫗列为同码。N4522页341、342两拟位第五码实作A、D。须先区别两套笔码来源，再以索氏3449号相参。',
 '𗬽':'另十四个同外件字中，𗭀克氏ri̯ẹ2与本字ri̯ẹ尤其接近。《碎金》7B4有𗭄𗭀，与词序8512綾羅相合。𗭀内有两件，𗬽内为一件，没有互写证据。',
 '𗰲':'𗜇𗨣也同切，但均含𗰱整个构件序，不能用来把三个独立例扩大到五个。𗂽羊另写可作右件旁证，𗧵针灸另写构成反例。',
 '𗰶':'同索氏号𘄛一形已能解释末十二码。词序15904有𘔇𘄛，𘔇恰与𘄛共尾段，不能因此把共尾段另判给𘔇。',
 '𗳰':'删除中件可得𗳩，反向补入须另证𘨷。即使准许只换一个构件，同框也没有能说明中件选择的字。',
 '𗶒':'严格保留右方上下构造，同框只余𗶑和𘴗。后者不能校验音，原比的𗶅为三列，其tś-亦不能充作第二个同框读例。',
 '𗷒':'可取𗶲与𗄼两个全形。按同一拼法全表另五例，𗔩也以𗄼为后半而读ɣiẹj2。𗷓与𗑘虽以同尾得wej1，换尾后仍有多韵相争。',
 '𗺒':'同框保首四字中，末件有异写依据的同时有𗺐与𗺓。两字义为勒死、续。异写是否有例不能帮助二择一。',
 '𘅈':'𗴊𘀮易序同训，并且字内首二件也恰互换。𘀮一字已能按首件换写得到目标，不把𗴊另算作不可缺的供字。',
 '𘎅':'𘎌𗒞与词序14583的𘎒𗒞可对读。𗒞训菜。𘎒另见词序18080辛辣，勿将字典的现代植物对译直接用作物种鉴定。',
 '𘏅':'保留首尾可换中件十字，只有𘏣的差异可由𗑁另写复现。𘏣读ljwị2，与去中所得𘎦并无共同读法可验。',
 '𘓧':'李氏1334另形改末件，固定前二位仍无同框字。只留首尾两位也无同框字。须以幸义查有上下文的例句。',
 '𘖡':'同为一上二下而能保留两位者未见。与𘖲仅共上件，下层枝数不同。不能因同属索氏所收即并列取音。',
 '𘝝':'N4522拟位1875F与17B6E全码相同。若把独见件𘪬重分作𘢡𘤊，仍须说明为何由左右三列转为二列。无独立双字词给出重分后首一末二。'
}

def main(path, save):
    Z, R, L, words, E = inputs(path)
    old = {r['字']:r for r in read('scarce_notes')}
    A = {r['字'] for r in read('eighth') if not r['途径'] and r['分组']=='少'}
    assert set(NOTES)==A and len(A)==22
    ids = ids_table(path,Z)
    index = {ids[x]:x for x in Z}
    assert len(index)==len(Z)==5989
    db, alt = variants(path/'few11var.html',Z)
    raw = {r[0]:r[7] for r in json.load(gzip.open(path/'entries.json.gz'))['rows']}

    def four(x):
        if x not in raw:
            return ()
        return tuple(raw[x][i] for i in (0,1,3,4))

    def valid(x):
        # Exclude ambiguous entries, missing tones and question marks.
        f = four(x)
        if (len(R[x])==1 and set(R[x][0][27:29])<=Z.keys() and f and
                all(re.search(r'[1-4]$',v) and '?' not in v for v in f)):
            return f+tuple(R[x][0][27:29])
        return ()

    for i,s,g in [(1173,'𗇚𘛙','菜名'),(10979,'𗻞𗻙','菜名'),(14583,'𘎒𗒞','薄荷'),
                  (9672,'𗴊𘀮','捲縮'),(12145,'𘀮𗴊','捲縮'),(8512,'𗭄𗭀','綾羅'),
                  (15904,'𘔇𘄛','熄滅'),(18080,'𘟋𘎒','辛辣')]:
        assert (words[i-1]['word'], words[i-1]['explanationCN'])==(s,g),i
    for loc,s in [('明堂我①5B4','𗻵𘎌𗒞'),('碎金7B4','𗭄𗭀'),('文海③12A41b','𘀮𗴊'),('文海刻③12A42b','𘀮𗴊')]:
        assert any(v['location']==loc and s in v['text'] for v in E.values()),loc

    # Test every three-column recombination of two strictly homophonous signs
    # yielding a third member, then ask which further one-slot changes are
    # seen under an independent headword.
    tri = {x:Z[x] for x in sorted(Z) if ids[x]=='⿲'+Z[x] and len(set(Z[x]))==3}
    groups = defaultdict(list)
    for x in tri:
        if valid(x):
            groups[valid(x)].append(x)
    cross = []
    for g in groups.values():
        for a in g:
            for b in g:
                for n in (1,2):
                    c = index.get('⿲'+tri[a][:n]+tri[b][n:])
                    if c not in g or c in (a,b):
                        continue
                    hits = []
                    for x,z in tri.items():
                        if x in (a,b,c):
                            continue
                        u,v = difference(tri[c],z)
                        if len(u)==len(v)==1:
                            ex = sorted(set(alt.get((u,v),{}))-{a,b,c,x})
                            if ex:
                                hits.append([x,u,v,' '.join(alt[u,v][e] for e in ex)])
                    for row in hits or [['','','','']]:
                        cross.append([a,b,n,c,tri[c],'/'.join(four(c)),''.join(valid(c)[4:]),*row])
    assert len(tri)==1482 and len(cross)==10
    assert [r[7] for r in cross if r[7]]==['𗆎','𗆎','𗉦']
    assert [R[x][0][12] for x in '𗉓𗟻𗉣']==['05A17','05A16','05A14']
    assert [raw[x][5] for x in '𗉓𗟻𗉣𗉦']==['phi1']*3+['phi']
    check('minor9_cross','前字 后字 切口 合成字 合成序 四栏 切 换后字 换前 换后 旁证字及异写号',cross,save)

    # Two non-identical components in a binary left/right frame only.
    H = {Z[x]:x for x in sorted(Z) if ids[x]=='⿰'+Z[x]}
    V = {x:Z[x] for x in sorted(Z) if ids[x]=='⿱'+Z[x]}
    fam = defaultdict(list)
    for (a,b),x in H.items():
        if a!=b:
            fam[a].append(x)
    usable = {a:[x for x in xs if valid(x)] for a,xs in fam.items()}
    usable = {a:g for a,g in usable.items() if len(g)>=3}
    same = {a:g for a,g in usable.items() if len({valid(x) for x in g})==1}
    assert len(fam)==408 and len(usable)==112 and set(same)==set('𘢵𘦈')
    assert same['𘢵']==list('𗰱𗰴𗰵') and set(fam['𘢵'])-set(same['𘢵'])=={'𗰲'}
    assert {valid(x) for x in '𗰱𗰴𗰵𗜇𗨣'}=={('gu1','gu1','gu1','ngu1','𘖢','𗫐')}
    assert [x for z,x in H.items() if z.endswith('𘤺')]==['𗰲','𘂗']
    assert {x for x,z in Z.items() if z.endswith('𘤺')}==set('𗅻𗰲𗿘𘂗𘄌')
    assert L['𗰰']=='kjir2'
    # Closed comparison across horizontal and vertical frames. For every
    # ⿱AB with at least two same-top and two same-bottom peers, look for
    # ⿰BC for EACH ⿱AC with common A. No readings or glosses used here.
    matches = []
    qualified = 0
    for x,(a,b) in V.items():
        top = [y for y,v in V.items() if y!=x and v[0]==a]
        low = [y for y,v in V.items() if y!=x and v[1]==b]
        if len(top)<2 or len(low)<2:
            continue
        qualified += 1
        if all(b+V[t][1] in H for t in top):
            matches.append((x,''.join(top),''.join(low),''.join(H[b+V[t][1]] for t in top)))
    assert matches==[('𘎅','𘎌𘎒','𗇚𘛙','𗻙𗻵')]
    assert four('𘎌')==four('𘎒') and [R[x][0][12] for x in '𘎌𘎒']==['39B23','39B24']

    # Both word orders with at least one literally identical gloss.
    lex = defaultdict(set)
    for w in words:
        s,g = w['word'], w['explanationCN']
        if len(s)==2 and s[0]!=s[1] and set(s)<=tri.keys() and g:
            lex[s].add(g)
    double = [s for s in sorted(lex) if s<s[::-1] and lex[s]&lex.get(s[::-1],set())]
    swap = [a+b for a,b in double if tri[a][:2][::-1]+tri[a][2]==tri[b]]
    assert swap==['𗴊𘀮']
    assert len(alt['𘤕','𘤻'])==5 and L['𘀮']==raw['𘅈'][5]=='lhə1'

    pairs = []
    for x in sorted(Z):
        s = ids[x]
        if len(s)==6 and s[0]=='⿱' and s[2]=='⿲':
            a,b = index.get(s[:2]+s[3]),index.get('⿰'+s[4:])
            if a and b:
                pairs.append(a+b+'→'+x)
    assert len(pairs)==6 and '𗶲𗄼→𗷒' in pairs
    assert not any('𗭴' not in s and set(s)<=Z.keys() and len(s)==2 and
                   any('𘢡' in Z[a] and '𘤊𘠴' in Z[b] for a,b in (s,s[::-1]))
                   for s in (v['word'] for v in words))
    check('minor9_controls','对象 初筛 条件 分母 命中数 命中及限制',[
        ['𗉦',f'{len(tri)}个三件各异的⿲字，四栏同且同切的两字按同位首尾合出同组第三字',
         '换一件另得独立字头，且别字有此换写。计切口。',len(cross),sum(bool(r[7]) for r in cross),'𗆎两切、𗉦一切。其余七式未得。'],
        ['𗰲',f'{len(fam)}种不重件的二件左右字左件，至少三字单条、有调无问号、切字在表',
         '资料齐全者四栏同且同切',len(usable),len(same),'𘢵下𗰱𗰴𗰵，𘦈下𘊤𘊦𘊩。后一族另有𘊥音残、𘊨异读，二字未见切。'],
        ['𘎅',f'{len(V)}个⿱AB字中，同上、同下邻各至少二字',
         '每一同上邻⿱AC都另有⿰BC',qualified,len(matches),'𘎌配𗻙、𘎒配𗻵。同下有𗇚𘛙。未用释义筛选。'],
        ['𘅈','两个三件各异的⿲字，顺倒两词有相同非空汉译，词对去重',
         '两字内部前二件互换，末件同',len(double),len(swap),'𗴊𘀮。不能直接解释𘅈的首件。'],
        ['𗷒','⿱A⿲BCD中，另有完整⿱AB和⿰CD两字',
         '全表形合，未以拟音作筛选',len(Z),len(pairs),' '.join(pairs)]
    ], save)

    # Same three leaves except the last. Both middle leaves have the same
    # alternate, and the difference in finals occurs under a third head.
    parallels = set()
    frames = defaultdict(list)
    for x in sorted(Z):
        if len(Z[x])==3:
            frames[ids[x][:-1]].append(x)
    for bucket in frames.values():
        for i,x in enumerate(bucket):
            a,b,c = Z[x]
            for y in bucket[i+1:]:
                d = Z[y][-1]
                if not set(alt.get((c,d),{}))-{x,y}:
                    continue
                for w in db[x]:
                    if len(w)==3 and w[0]==a and w[1]!=b and w[2]==c and w[:2]+d in db[y]:
                        parallels.add(x+y)
    assert parallels=={'𗍏𗍙','𗝅𗝴','𗨟𗩳'}
    assert (L['𗍏'],L['𗍙'])==('sju2','we2')
    assert sum(ids[x].startswith('⿵𘢗') for x in Z)==15
    assert raw['𗭀'][4]==raw['𗬽'][4]+'2'
    assert [L[x] for x in '𘏣𘎦']==['ljwị2','wər1']
    for x,_,a,b,p,q,_,_,h,k,c in CASES:
        assert x in A and len({x,a,b})==3 and p+q==Z[x] and h in Z[a] and k in Z[b]
        if c:
            assert h+k==Z[c] and '𗑫' in alt[difference(Z[c],Z[x])]
        else:
            assert h+k==Z[x]
    assert R['𗫗'][0][9]=='S3449' and R['𘄛'][0][9]=='S4699'
    check('minor9_neighbors','字 参照 目标结构 参照结构 比勘 限制',[
        ['𗫘','𗫗',ids['𗫘'],ids['𗫗'],'N4522页341、342，CCCQABBABBBEABEAA与CCCQDBBABBBEABEAA。韵表S3449与本字提案来源号相应。','第五码异。项目同码的结果不能替代原提案。'],
        ['𗰶','𘄛',ids['𗰶'],ids['𘄛'],'N4522页378、510，EAJCABGQBEAAEABE与EAAJCABGQBEAAEABE。韵表S4699与本字提案来源号相应。','首件少一A。尚不能确定省笔方向。'],
        ['𘅈','𘀮',ids['𘅈'],ids['𘀮'],'本字索氏栏与𘀮李氏栏均作lhə1。《文海》杂12A41b、42b对照。'+' '.join(sorted(alt['𘤕','𘤻'].values())),'跨体系比较。五处换写都在别的字头下。'],
        ['𘝝','𗭴',ids['𘝝'],ids['𗭴'],'N4522页679、357均作DCABCCQCQAMC。','同码异构。无同号依据。']
    ],save)
    check('minor9_cases','字 途径 前字 后字 前段 后段 依据 限制 原前段 原后段 中间字',CASES,save)
    rows = []
    for x in sorted(A):
        peers, links = [], []
        for y in sorted(Z):
            if len(ids[x])!=len(ids[y]) or y==x:
                continue
            dif = [(v,w) for v,w in zip(ids[y],ids[x]) if v!=w]
            if len(dif)!=1 or any(c<'𘠀' or c>'𘫿' for c in dif[0]):
                continue
            peers.append(y)
            for e,ref in sorted(alt.get(dif[0],{}).items()):
                if e not in (x,y):
                    links.append(y+'据'+ref)
        rows.append([x,old[x]['提案来源号'],old[x]['N4522页'],ids[x],len(peers),''.join(peers),
                     ' '.join(links),next((r[1] for r in CASES if r[0]==x),'存疑'),NOTES[x]])
    check('minor9_notes','字 提案来源号 N4522页 结构 同框一换数 同框一换 换写旁证 处置 考按',rows,save)
    print('minor9',len(rows),'heads,',len(CASES),'hypotheses, vertical controls:',qualified,'reversible:',len(double))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    options = parser.parse_args()
    main(options.inputs,options.write)
