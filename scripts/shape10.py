"""Tenth pass. Shape and textual checks on all 29 two-segment failures.

python scripts/shape10.py --inputs ../.tangut [--write]
The hypotheses kept here are editorial. The checks exhaust only the
explicitly stated frames. Unicode character boundaries need not coincide
with graphic boundaries, and stroke letters are not orthographic evidence.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from few import variants
from revisit import inputs
from seventh import check
from extend import read

CASES = [
    ('𗼂','同切与求雨','𗻽𗼮𗴿','𗻽首𘤄，𗼮第二𘠣，𗴿省中𘣀留𘣍𘢤。',
     '《文海》1.22.142、151两字同切𘁨𗒉，新《同音》Ⅰ154。《文海》刻①22A51b及《同音》丁8B55背隐并见求雨、打卦。词11270、11016。《立》②5A4b另见求雨。',
     '词目单字栏作猎，不能由打卦概括诸义。两字书用语相近。首件也可能只标同类，末两件之间省去一整件。','留取'),
    ('𗵧','金银与另写','𗵒𘊟𗷭','三字各取首件𘣍、𘦂、𘣟。末亦可取𗷲首。',
     '词9958金銀錠，6504鬱金、8941黃銀。《合编》第二切，金与鬱金之金同上𗪂，银与黃銀之銀同上𗥊，两种另写又同下𗑃。第一切另写同下𗙃。',
     '表音用字的首件何以移作末件尚无直接记载。锭本字不同切。𗷭、𗷲均有多种对音，不能把共件专释作金属。','宽取'),
    ('𗷄','越过与渡','𗶷𘌷','𗶷去中𘫺，𘡾换𘡽，得𘣘𘡽。取𘌷首𘦢。',
     '词10272越過。刻①57B73b释条有𘌷𗭍。词1727、1728同译溝壑，下字𗽌、𗽪共𘤆𘠣，余下各有𘡾、𘡽。',
     '沟壑第二式另加𘠴。所据异写表未见单换𘡾与𘡽的旁例。此处连用省、换两步。','宽取'),
    ('𘗳','肿瘤三字合笔','𘞳𗖪𗽫','𘞳首EAC，𗖪中BAAB，𗽫末MC，前两段合记𘨫。',
     '刻①70A62a释𘞳先列本字。词4249、16696腫瘤正反均见。𗖪中之𘠁𘠩可供四笔。𗽫见词2503凝腫、15948紅腫。',
     '末件𘠢极常见。按驼背义另有𗀆背可供同件。BAAB只是𗖪中层的一部分，另写合件，未得本字分写。','宽取'),
    ('𘈙','丘陵与高端','𗳲𘁙','取𗳲第2、3码AA及末件BAFAA，中间插入𘁙首四码DCAB。',
     '词9578、9509同译丘陵，𗳇在后、在前。词13400高端见《立》②6A1a。宫廷诗甲⑲[7VB4两见𘈙𗹭，𗹭高全码亦为BAFAA。',
     '去首件的首尾码，再在中间添笔，另有多种切位。高写𘣴，本字写𘣵。同码不等于同件。','宽取'),
    ('𘜩','深渊省笔','𗿟𘂩','𗿟去首及𘠁，余𘣍𘡰两段码AABBB、ACCQ合𘪚，𘂩末𘣮。',
     '词17467幽深、3662深淵、2262深淵。《格言诗》3A4有𘜩𗌌𗋽𗿟。刻①52A42b以不深释浅。𘂩另见词12379單薄。',
     '释条作浅的实是𗼗。取𘂩须由浅转浅薄，再借反义字取末。前段缺少把𘪚分写的直接异文。','宽取')
]

NOTES = {
    '𗀿':'《大诗》2B4同例可寻末六码，首件只有一码且无相应专义。',
    '𗃧':'与词642的依靠字重合不足四码。两处释文同列本字，尚未得到𘠈𘣍的独立供字。',
    '𗏛':'同切𗩇与人族𘈑可供CCQA、CCQB，取末须另借提示释词的常见字𗫂。',
    '𗕁':'词3893下字及刻①15A42a互倒的两茂盛字都可供首三码，接续仍未落实。',
    '𗗭':'词4406下字供𘦳。刻①66B11a又有同件𗝿，同伴不足以解释前三件。',
    '𗛫':'洗涤、洗浴有𘡩。末件也可从释文多用的虚字𗗙取得，不能据此拟供字。',
    '𗢡':'刻①71B52b的𗢖、𘆨可供首末。行15B5的𗖵可补中件，代词在词后，未见取它的依据。',
    '𗥙':'《格言诗》5B3的𘋗可供末件。移取《聪颖诗》5B5的𗫔中三码才可补中件，取义过远。',
    '𗬄':'词8358重言，两次出现仍只有一个字头，且西夏文异写影响首末。',
    '𗬱':'词6569心正可取CCQO与DCCCCQ，后段须减一C。末又须依𗣼改𘠢为𘠴，步骤过多。',
    '𗼣':'词表所列结构与校形表不合，未把原笔码直接套在校形后的四件上。',
    '𗼧':'词14167首字末件为𘤅，恰与校形表本字首件同。词表本字结构及笔码另形。',
    '𘑚':'词3587、8068分别有衣、雨，均不足以给出前六笔。末只有一码。',
    '𘟘':'反切上字𗿉能给CCQCQ，词14762的𘏜能给末件。余ABECCCQ还得拆成多段。'
}


def build(base, save):
    z, rows, _, words, examples = inputs(base)
    db, alt = variants(base/'few11var.html',z)
    tin = {r['字']:r for r in json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']}
    st = {x:r['N4522笔画码'] for x,r in tin.items() if r.get('N4522笔画码') and x in z}
    st.update({r['字']:r['笔画码'] for r in read('strokes') if r['字'] in z})
    X = {r['字']:r for r in read('ninth') if r['原类']=='连续不合' and not r['途径']}
    assert len(X)==29 and len(st)==5920
    vocab = {i:w['word'] for i,w in enumerate(words,1)}
    for i,w in [(9958,'𗵒𘊟𗵧'),(6504,'𗤭𗷭'),(8941,'𗰂𗷲'),(11270,'𗼮𗴿'),
                (11016,'𗼂𗥖'),(1727,'𗊀𗽌'),(1728,'𗊀𗽪'),(10272,'𗶷𗷄'),
                (4249,'𗖪𘗳'),(16696,'𘗳𗖪'),(2503,'𗍦𗽫'),(15948,'𘔚𗽫'),
                (9578,'𗳲𗳇'),(9509,'𗳇𘈙'),(13400,'𘈙𘁙'),(17467,'𘜩𗓰'),
                (3662,'𗓰𗿟'),(2262,'𗌌𗿟'),(12379,'𘂩𘞆'),(6569,'𗤶𗊞')]:
        assert vocab[i]==w, (i,vocab[i])
    for loc,s,n in [('文海刻①22A51b','𗼮𗴿𗼂𗥖',1),('同音丁8B55 背隐','𗼮𗴿',1),
                    ('立②5A4b','𗼮𗴿',1),('文海刻①57B73b','𘌷𗭍',1),
                    ('文海刻①70A62a','𘞳𗫂𘗳',1),('立②6A1a','𘈙𘁙',1),
                    ('宫廷诗甲⑲[7VB4','𘈙𗹭',2),('格言诗3A4','𘜩𗌌𗋽𗿟',1),
                    ('文海刻①52A42b','𗅋𗓰',1)]:
        assert any(t['location'].endswith(loc) and t['text'].count(s)>=n for t in examples.values()), loc
    def q(x,i):
        return ''.join(rows[x][0][i:i+2])
    assert q('𗼂',27)==q('𗻽',27)=='𘁨𗒉'
    assert rows['𗼂'][0][13:15]==rows['𗻽'][0][13:15]==['Ⅰ','154']
    assert z['𗻽'][0]+z['𗼮'][1]+z['𗴿'][::2]==z['𗼂']
    assert z['𗵒'][0]+z['𘊟'][0]+z['𗷭'][0]==z['𗵧'] and z['𗷭'][0]==z['𗷲'][0]
    assert [q(x,37) for x in '𗵒𘊟𗷭𗷲']==['𗪂𗉁','𗥊𗟌','𗪂𗑃','𗥊𗑃']
    assert q('𗷭',35)[1]==q('𗷲',35)[1]=='𗙃'
    assert z['𗶷'][::2].replace('𘡾','𘡽')+z['𘌷'][0]==z['𗷄']
    assert z['𗽌']=='𘤆𘠣𘡾' and z['𗽪']=='𘤆𘠣𘡽𘠴' and not alt['𘡾','𘡽']
    assert st['𘞳'][:3]+st['𗖪'][4:8]+st['𗽫'][-2:]==st['𘗳']=='EACBAABMC'
    assert st['𗳲'][1:3]+st['𘁙'][:4]+st['𗳲'][-5:]==st['𘈙']=='AADCABBAFAA'
    assert st['𗹭']==st['𗳲'][-5:]
    assert st['𗿟'][5:10]+st['𗿟'][-4:]+st['𘂩'][-5:]==st['𘜩']=='AABBBACCQAMAAA'
    assert z['𗿟']=='𘫽𘣍𘠁𘡰'

    # Condition on the two upper spellers of the second recorded pairs
    # in the gold and silver entries. Keep every complete record.
    by=defaultdict(set)
    for x in sorted(z):
        for r in rows[x]:
            if all(c in z for c in r[35:39]) and len(r[35:39])==4:
                by[r[37]].add((x,r[33],r[36],r[38]))
    aa,bb=(by[q(x,37)[0]] for x in '𗵒𘊟')
    gold=[]
    for x,loc1,v,w in sorted(aa):
        for y,loc2,r,s in sorted(bb):
            if x!=y and (v,w)==(r,s):
                gold.append([x,y,loc1,loc2,v,w,z[x][0],z[y][0],
                             int(z[x][0]==z[y][0]),len(aa),len(bb)])
    print('Upper-speller groups',len(aa),len(bb),'two lower matches',len(gold))
    assert [(r[0],r[1]) for r in gold if r[8]]==[('𗷭','𗷲')]
    check('shape10_gold','上用𗪂 上用𗥊 前条 后条 第一切下 第二切下 前首件 后首件 同首件 前组记录 后组记录',gold,save)
    assert vocab[13170]=='𘆶𗥃𗥹' and vocab[12197]=='𘁊𗑗'
    assert q('𗵚',27)==q('𗵏',27)=='𗪊𗬱'
    assert z['𗵚'][1:]==z['𘁔'][1:]
    assert any(t['location']=='文海刻①7A22a' and '𗵚𗫂𘁔𘃞𘁊𗑗' in t['text'] for t in examples.values())

    # Restrict by recorded words first. Check both orders, and repeat
    # without requiring a literal headword cut for the initial donor.
    by_cut = defaultdict(set)
    co = defaultdict(set)
    for x in sorted(z):
        for r in rows[x]:
            for i in (27,35,37):
                if r[i] in z and r[i+1] in z:
                    by_cut[''.join(r[i:i+2])].add(x)
    for group in by_cut.values():
        for x in group:
            co[x].update(group-{x})
    dual = {s for s in vocab.values() if len(s)==len(set(s))==2 and set(s)<=z.keys()}
    triples = {s for s in vocab.values() if len(s)==len(set(s))==3 and set(s)<=z.keys()}
    loc=defaultdict(set)
    for v in examples.values():
        s=v['text']
        for i in range(len(s)-1):
            if s[i:i+2] in dual:
                loc[s[i:i+2]].update(set(s)&z.keys())
    tests=[]
    for rev in [False,True]:
        order='倒' if rev else '原'
        t=[a+b+x for a,b,x in sorted(triples)
           if z[x].startswith(z[b if rev else a][0]+z[a if rev else b][0])]
        for label,items in [('前二件',t),('前二件且共三件',[s for s in t if len(z[s[2]])==3])]:
            tests.append((order,label,len(triples),len(items),' '.join(items)))
        pool=[(s,x) for s in sorted(dual) for x in sorted(loc[s]-set(s)) if len(z[x])==4]
        items=[]
        for s,x in pool:
            a,b=s[::-1] if rev else s
            if len(z[a])>=2 and len(z[b])==3 and z[x][1:]==z[a][1]+z[b][::2]:
                items.append((s,x))
        tests.append((order,'同例取后三件',len(pool),len(items),' '.join(s+x for s,x in items)))
        hit=[s+x+y for s,x in items for y in sorted(co[x]-set(s)) if z[x][0]==z[y][0]]
        tests.append((order,'另须同切字供首',len(pool),len(hit),' '.join(hit)))
    print(tests)
    check('shape10_control','词序 所试 分母 合式数 合式',tests,save)
    check('shape10_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    accepted = {r[0]:r for r in CASES}
    scan=[]
    for x,r in X.items():
        u=z[x]
        cross=[''.join(sorted(y for y in co[x] if p in z[y])) for p in u]
        note=accepted[x][5] if x in accepted else NOTES.get(x,r['另考'])
        assert note
        fields=''.join(c for c in tin.get(x,{}).get('结构','') if 0x18800<=ord(c)<=0x18aff)
        scan.append((x,r['分组'],u,st[x],fields,' '.join(sorted(db[x]-{u})),len(co[x]),
                     ' / '.join(p+' '+(s or '无') for p,s in zip(u,cross)),
                     accepted[x][1] if x in accepted else '待取证',note))
    check('shape10_scan','字 分组 项目构件序 所录笔码 对读表构件序 另形 同切字数 各件同切字 处置 考按',scan,save)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    if not __debug__:
        parser.error('Run without -O')
    build(args.inputs,args.write)
