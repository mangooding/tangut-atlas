"""Eleventh pass on the difficult characters that allow a continuous binary cut.

All cited passages are located against the project's pinned local inputs.
A match confirms a sequence of components, not its historical motivation.
"""
import argparse
import gzip
import json
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

from few import variants
from lineage import ids_table
from revisit import inputs
from tenth import read, check, ROOTS, D


CASES = [
    ('𗹒','公正与立政','𗹑𗣯','取𗹑首𘣫与𗣯末𘤹。',
     '《德行集》#23 𗗔𗣼𗌭𗹒𘚪。公正、立政见词4321、10622。公正换前字为正德𗹑𗣼（10603），换后字为平坦𗗔𗣯（4320）。刻①12B33b平条四字都见。刻①51A71b正条又用𘌈𗗔。',
     '悖德𗹏𗣼（10568）也有相同首件。同条四字并见是据本例增设的限制。不能据此补本字读音，也无须引汉字从正从攴。','留取'),
    ('𗸾','粗纺无毛','𗤋𗁲','按所录汉译取无、毛各自末件𘣩、𘤕。',
     '《新集锦合格言》谚语25B6下句末作𗁲𗤋“无毛”。词15947红秃，单字L0656秃。刻①74A72b无条并列𗤋与𗸽。词289毛发两字恰都以𘤕收尾。',
     '谚语在说纺织。无毛与头秃相通仍须解释，且反转了西夏文次序。无字𗸽可供同一件。','宽取'),
    ('𘇷','练缯与使熟','𘇲𗟻','取𘇲首件𘥕，𗟻末二件𘢰𘠢。',
     '词8971练缯。《类林》⑧20A1有𗬼𗻼，帛、生，后言练。揉条①53B43a有𘇲𗟻，搓揉使熟。烤条①58A12a、煮条①71B42b、①10A21a另见。',
     '同一句法也可说烹煮。揉条未指明是治丝，类林两行又同出一事。','宽取'),
    ('𘇾','女儿词内异写','𘁤𘈂','取𘁤末件𘥖，𘈂末件𘦳换作𘤩。',
     '刻①67A42b释女用𘁤𘈂，词12250女儿用𘁤𘇾，词13335另见𘇾𗕪。异写表有三字见同换，其中𗖞也在末位。',
     '首件本在𘈂内，优先按单源异写查核。格言诗2A6以𘈂为线，两字李音不同。不能径校原刻或认作一般通假。','宽取'),
    ('𘅈','卷缩词内互换','𗴊𘀮','取𗴊中件𘤕换𘤻，取𘀮末二件𘣃𘠢。',
     '卷缩两序见词9672、12145。𗴊𘀮互倒首二件，共末件。文海③12A41b、刻③12A42b互释。魏安校录旧号5997与3932同为lhə、1.27。异写表五字见𘤕换𘤻。',
     '只从𘀮换首即足，单源优先。五字换件处无一在首位。不能断定本字就是卷，也不能搬用3932号反切。','宽取')
]

NOTES = {
    '𗋴':'词榨汁的汁字𗕄不供两段。能供前两件的穷尽𗋗𗹃，恰是整段与𘣩换位。穷其汁的解说仍无所据。',
    '𗌇':'𘠣𘥲独取𗋵。格言诗4A8末𘖑𗌇说卖未谐，不能凭此把词2091助力之助解释作和。',
    '𗍯':'𗍫二的首件可指分叉。余两件仅三字可供，𗋜的“接、节”却是译音，不能读成树枝的节。',
    '𗎪':'344字中只可用𗈢接𗀭或𗆞。二字均不同于同框近形𗅔等，缺音义不能定读。',
    '𗏒':'词2895肚肠首字𗏎可供首。它与本字异写同以𘡃代𘫺。末可借𘀮卷，尚无卷肠之训可证。',
    '𗑊':'词3232、6681、13410三写夜晚。另两词四字不能直接供首二件。仅以光、晒等义反推夜义无据。',
    '𗝅':'𗝴、本字均有𘫿换𘤻的异写。要再换末件须借𗂓的单例。𗂓本身不供读音。',
    '𗝶':'𗝄旋、𗰙圆能给后段，前可给以握字。词5179纽子未说明是以手操持圆物，勿据今物逆定形制。',
    '𗫕':'词8218、8900荡漾两式同含本字，其余二字𗀸𗯱都不供所需后段。反切下字𘒐仅可给首件。',
    '𗬽':'𗭀与本字克氏、西田两栏去调同形。前者有调，后者未记调。右件可供且克氏同余音的字未能在西田栏同证。',
    '𗭐':'词4674、16519同译足迹。𘖊末件可供首，𗙮与𘅙恰有两件互倒。所缺𘦑未见，不能补以排队之行列。',
    '𗭾':'词𗞕𗭾与𗭾𗞕正反并见。杂抄12B6为天网之疏。另有明亮义，尚无同件互供。',
    '𗯟':'同音丁21A75与刻①20A42b均有闻听、检查。两条相涉，不能把耳与听的汉译直接添入释语。',
    '𗰟':'同音丁13B55以谷物践踏释碾场。𗰙圆能供前两件，另取𘛠黍的末件虽合，原文谷物二字均不写黍。',
    '𗰾':'词9207含巫师称号。可供首末的连文有𗜈𗭍，执、行与该称号的联系未明。',
    '𗲏':'查格言诗7A2，气恼与愤怒相对。前段可供四字分属融化、藏、模、盗，无从取舍。',
    '𗶒':'异写将首件展开为𘠊𘡃。𗶑亦能这样分写，两字的末件仍异。相同的展开不能作为第二项音证。',
    '𗶢':'刻①71A31a嗔条三列。末段独供𗶫与𗋃组成穷尽，三种嗔怒均未借这个尽字。',
    '𗷒':'𗶲𗄼两全形能拼。谚语15A5一联上句末来、下句末逃，次序相反且相隔。无独立音义可核，不立案。',
    '𗹒':'所见立政两例同出《德行集》。正、平坦的供字组合另有同形竞争者，详路径表。',
    '𗺒':'L2591作梠楣。能供末的𗁙𗁚都训栏，不能只凭同属木构件就解释为何取首段的增、续之字。',
    '𗼔':'常杰词中用此字。合形相邻字中有𗨻𗖏等。未有姓名对音能说明为何择此。',
    '𘉠':'首件还见𘉟、𘉡等，族内有威、迫义。窃为谦词，不能把罪、威附会为偷窃。',
    '𘊧':'律令⑳11B5见𘂦𘊧汉年。单字栏的熄与词中年义有出入，不从换年之意取𗰿。',
    '𘊭':'𘊲分与𘜮抄在344字中。利息可以分数表示，未见抄字作此数量单位的直接依据。',
    '𘌼':'同音丁27B48和T0279卷27都有𘌼𗣽，臃圆修饰的分别是头与指。试用𘌽𘟀拼合不见共同义类。',
    '𘎜':'文海刻③20A32a并举母腹胎乳。344字内独有𗀧与𘖂，冤与獐难通。',
    '𘑞':'词15071犀牛、15072大象。𘁉象与𗒫牛另共享𘤘，却不是本字的末件。',
    '𘑯':'同音丁8B63以汉语透贝对译。𗭁同用丝帛外件，𗓶褐能供后段，仍缺前段的取字理由。',
    '𘒤':'词内为族姓用字。能供首件的歌、咏音义接近，不能据汉字乐的多音，把记音字释作音乐。'
}
NOTES.update({r[0]:r[5] for r in CASES})

# Read two disjoint two-character words with exactly one intervening symbol.
# Direction -1 exchanges whole words. It never reverses either word.
# The counts deduplicate ABXD and ABXDYZ; the paths retain the individual loci.
def test(Z,W,E):
    words={t['word']:i for i,t in enumerate(W,1) if len(set(t['word']))==len(t['word'])==2 and set(t['word'])<=Z.keys()}
    first=defaultdict(set);last=defaultdict(set)
    for u,v in words:first[u].add(v);last[v].add(u)
    broad={}
    for i,t in E.items():
        if '文海' in t['work'] and len(t['text'])>2 and t['text'][1]=='𗫂':
            broad[i]=set(t['text'][2:])
    refs=defaultdict(set)
    for i,t in broad.items():
        for x in t:refs[x].add(i)
    census=[];fits=[]
    for direction in [1,-1]:
        pool0=set();pool=set();hits=[];both=[]
        for k,t in sorted(E.items()):
            w=t['text']
            for j in range(len(w)-4):
                a,b,h,x,d=w[j:j+5]
                if direction<0:a,b,x,d=x,d,a,b
                if a+b not in words or x+d not in words or len({a,b,x,d})!=4 or len(Z[x])!=2:continue
                pool0.add((a,b,x,d))
                for y in sorted(last[b]-{a,x,d}):
                    for z in sorted(first[a]-{b,y,x,d}):
                        pool.add((a,b,x,d,y,z))
                        if Z[y][0]+Z[z][-1]!=Z[x]:continue
                        loc=' '.join(sorted({E[v]['location'] for v in refs[a]&refs[b]&refs[y]&refs[z]}))
                        hits.append((a,b,x,d,y,z))
                        if loc:both.append(hits[-1])
                        fits.append([direction,x,t['location'],j+1,w[j:j+5],words[a+b],words[x+d],y+b,words[y+b],a+z,words[a+z],y+z,loc])
        census.append([direction,len(pool0),len(pool),len(set(hits)),len(set(both))])
    return census,fits


def run(base,save):
    Z,R,L,W,E=inputs(base)
    U=set(Z)
    G={r['字']:r for r in read('tenth') if r['复算组']=='待证'
       and r['分组']!='余' and '缺段' not in r['上轮所缺']}
    Q=ROOTS-D
    assert len(Q)==344 and len(G)==34 and set(G)==set(NOTES)
    db,alt=variants(base/'few11var.html',Z)
    ids=ids_table(base,Z)
    book=json.loads((base/'tin6.json').read_text('utf-8-sig'))
    lex={r['字']:r for r in book['characters']}
    raw=(base/'ccidx.json.gz').read_bytes()
    assert sha256(raw).hexdigest()=='09d3112c52fa92c3813595e05c56ef2f473fef8e61ba11c8933a728fe24c76b9'
    C=json.loads(gzip.decompress(raw))['meanings']
    assert '西夏陵墓殘碑粹編' in C['zh']['𗈖'][0] and 'scold' in C['en']['𗈖'][0]
    assert lex['𗈖']['释义']=='责骂' and lex['𗹒']['释义']=='政' and '政' in C['zh']['𗹒'][0]
    assert '秃' in lex['𗸾']['释义'] and '练' in lex['𘇷']['释义']
    assert lex['𗬼']['释义'].find('帛')>=0 and '生' in lex['𗻼']['释义']
    assert '𘡃𘣃𘠢' in db['𗏒'] and '𘡃𘠒𘢌' in db['𗏎']
    assert '𘡩𘤻𘣜'in db['𗝅'] and '𘡩𘤻𘥤' in db['𗝴']
    assert set(alt['𘥤','𘣜'])=={'𗂓'}
    dialect={a[0]:a[7] for a in json.loads(gzip.decompress((base/'entries.json.gz').read_bytes()))['rows']}
    assert all(dialect['𗭀'][j]==dialect['𗬽'][j]+'2' for j in (4,6))
    assert [(r['李氏旧号'],r['校录音'],r['校录韵'])for r in read('rare10_index')
            if r['字'] in '𘅈𘀮']==[('5997','lhə','1.27'),('3932','lhə','1.27')]
    def has(loc,s):
        return any(t['location']==loc and s in t['text'] for t in E.values())
    for i,word in [(9672,'𗴊𘀮'),(12145,'𘀮𗴊'),(12250,'𘁤𘇾'),(13335,'𘇾𗕪'),
                   (8971,'𗰋𘇷'),(15947,'𘔚𗸾'),(289,'𗁲𗐉'),(4320,'𗗔𗣯'),
                   (4321,'𗗔𗣼'),(10603,'𗹑𗣼'),(10568,'𗹏𗣼'),(10622,'𗹒𘚪')]:
        assert W[i-1]['word']==word,(i,word)
    for loc,v in [('文海刻①51A71b','𗹑𗫂𗣼𗹐𘃞𘌈𗗔'),('文海刻①67A42b','𘁤𘈂'),
                  ('格言诗2A6','𗆃𘈂'),('文海③12A41b','𘀮𗴊'),('文海刻③12A42b','𘀮𗴊'),
                  ('文海刻①74A72b','𗤋𘃞𗸽'),('类林⑧20A1','𗬼𗻼'),('类林⑧20A1','𘇷'),
                  ('文海·①53B43a','𘇲𗟻'),('谚语25B6','𗁲𗤋'),('#23','𗗔𗣼𗌭𗹒𘚪'),
                  ('#24','𗹒𘚪'),('谚语15A5','𗄼𗔀𗴺𗥇𘈷𘐬𗋚𗂍𗂙𗞞𗶲')]:
        assert has(loc,v),(loc,v)
    census,paths=test(Z,W,E)
    assert [r[1]for r in paths if r[-1]]==['𗹒']
    assert {r[11] for r in paths if r[1]=='𗹒'}=={'𗹑𗣯','𗹏𗣯'}
    check('hard11_control','词序 四字组合 六字组合 合形 四字同释',census,save)
    check('hard11_paths','词序 字 位置 起位 原次序 AB序 XD序 YB YB序 AZ AZ序 供字 同释位置',paths,save)
    print('ABXD',census)
    # Adjacent here does not imply that the two characters form a word.
    adj=defaultdict(set)
    for t in E.values():
        for a,b in zip(t['text'],t['text'][1:]):
            if a in U and b in U and a!=b:
                adj[a,b].add(t['location'])
    found=defaultdict(set)
    for a,b in adj:
        for direction,u,v in [(1,a,b),(-1,b,a)]:
            found[direction,Z[u][-1]+Z[v][-1]].add(u+v)
            if len(Z[v])>=2:
                found[direction,Z[u][0]+Z[v][-2:]].add(u+v)
    table=[];notes=[];rare=[]
    for x,t in G.items():
        pairs=[]
        for dr in [1,-1]:
            matched=sorted(p for p in found[dr,Z[x]] if x not in p)
            pairs.append(len(matched))
            for p in matched:
                loc=sorted(adj[tuple(p[::dr])])
                table.append([x,dr,p,p[::dr],len(loc),' '.join(loc)])
        starts=[]
        for j in range(1,len(Z[x])):
            a={y for y in Q if Z[x][:j] in Z[y]}
            b={y for y in Q if Z[x][j:] in Z[y]}
            starts.extend(sorted(u+v for u in a for v in b if u!=v))
        how={2:'末末',3:'首末二'}.get(len(Z[x]),'不适用')
        notes.append([x,t['分组'],ids[x],lex.get(x,{}).get('LFW',''),len(starts),
                      ' '.join(starts),how,*(pairs if how!='不适用' else ['','']),NOTES[x]])
        if t['分组']=='少':
            body=[]
            for c in Z[x]:
                body.append(''.join(sorted(y for y in Q if c in Z[y])) or '无')
            rare.append([x,ids[x],' '.join(sorted(db[x]-{Z[x]})),' / '.join(body),
                         ' '.join(starts),NOTES[x]])
    assert len(rare)==8 and [r[5]for r in notes if r[0]=='𗹒']==['𗈖𘖷']
    assert [r[7:9]for r in notes if r[0]=='𗸾']==[[2,6]]
    assert [r[1:5]for r in table if r[0]=='𘇷']==[[1,'𘇲𗟻','𘇲𗟻',7]]
    check('hard11_adjacent','字 取序 供字 原文相邻 位置数 位置',table,save)
    check('hard11_notes','字 分组 结构 词表号 两起字式数 两起字各式 相邻取法 正序数 倒序数 考按',notes,save)
    check('hard11_rare','字 结构 另写 各件可供起字 两起字式 考按',rare,save)
    print('adjacent',len(table),len(notes),len(rare))
    # Keep the earlier single-source and the more costly dual-source
    # account separate. Neither alternative establishes chronology.
    rows=[]
    for x,u,v,i,j in [('𘇾','𘁤','𘈂',1,1),('𘅈','𗴊','𘀮',1,0)]:
        a,b=Z[v][j],Z[x][j]
        assert Z[v][:j]+b+Z[v][j+1:]==Z[x]
        assert Z[u][i]==Z[v][0]
        assert (Z[u][i]+Z[v][1:]).replace(a,b)==Z[x]
        anchors={k:s for k,s in alt[a,b].items()if k not in (x,u,v)}
        assert len(anchors)==(3 if x=='𘇾' else 5)
        if x=='𘅈':
            assert not any(seq.startswith(a) and b+seq[1:] in db[k] for k in anchors for seq in db[k])
        else:
            assert '𘡒𘠁𘤩' in db['𗖞'] and '𘡒𘠁𘦳' in db['𗖞']
        rows.append([x,v,Z[v],a,b,j+1,Z[x],u+v,len(anchors),' '.join(anchors[k]for k in sorted(anchors)),
                     '单源优先，前供字所取一件亦见于后供字'])
    assert Z['𗴊']==Z['𘀮'][1::-1]+Z['𘀮'][2:]
    assert Z['𗷒']==Z['𗶲']+Z['𗄼']
    assert Z['𗸾']==Z['𗤋'][-1]+Z['𗁲'][-1]
    assert Z['𗹒']==Z['𗹑'][0]+Z['𗣯'][-1]
    assert Z['𘇷']==Z['𘇲'][0]+Z['𗟻'][-2:]
    check('hard11_variant','字 单源 供字序 原件 换件 位次 本字序 双取 异写字数 异写参照 判断',rows,save)
    check('hard11_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    args=parser.parse_args()
    run(args.inputs,args.write)
