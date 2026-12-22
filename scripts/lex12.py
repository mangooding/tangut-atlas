"""Twelfth pass, 54 remaining non-priority entries. See lex12_test for counterreadings.

All proposals are editorial. Donors, cuts, word numbers and cited passages
are checked independently of the user-facing Chinese notes. No source
entries, scans, or complete manuscript transcriptions are distributed.
"""
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import argparse
import json
from revisit import inputs, STOP2
from extend import split, read
from seventh import check

# The second item contains the pieces in actual graphic order. Letter codes
# follow N4522. Component order alone does not verify strokes or layout.
CASES = [
('𗀿𗁄𗱂','B ABFAAP','疲倦与臂力','留取',
'刻①15B61a累条有劳苦。刻①63A71a疲条首𗁄𘈐，兼列𗀿。《大诗》2B4同列劳苦、臂力、疲乏，词15447、15079、131分别核其所指。𗁄首一画，𗱂末六码。李栏𗀿 lji1，𗱂 sji1。',
'𗞉同有末六码，李栏也作sji1。诗中有臂力，未见巧匠。首画亦是𗁄首件，仍不足以独定来源。旧案也曾反取本字，须另审先后。',
{151:'𗁄𘈐',15447:'𘓇𘍐',15079:'𘑢𗱂',131:'𗀿𗸿',3853:'𗔻𗞉'},
[('文海刻①15B61a','𘓇𘍐'),('文海刻①63A71a','𗸿𗫂𗁄𘈐'),('文海刻①63A71a','𗀿'),('大诗2B4','𘓇𘍐𗈐𘑢𗱂'),('大诗2B4','𗀿𗸿')]),
('𗑚𗷖𗂹𗥫','𘡊 𘠁 𘨓','顽条三处释词','留取',
'刻①86B62a先释心轻，再列趣、不愚、打不食。首取趣字第三件，中取打字首，末取轻字末。《同音》丁2912背隐也见不愚、打不食。第二个𗑚𗫂以下为注音说明，不取。',
'三字散见，取序与释语不同。释词标记𗫂本有前两件，未因拼合较短而改取它。丁本编号依原录。',
{},[('文海刻①86B62a','𗑚𗫂𗤶𗥫𘃞𗷖𘃞𗅋𘓑𘃞𗂹𗅋𗡅'),('同音丁2912 背隐','𗅋𘓑𗂹𗅋𗡅')]),
('𗌱𗼄𘕤','𘠧 𘨈','战利与求战','宽取',
'《立》⑤8B2b战法、趋利、诈伪并举。战、利、诈隔一字相承。词3878战利、3887求战，战居首。两词之尾又相接成词11065，取前字末件、后字首件。孙子刻⑮22A6a亦有战利二字。',
'求字未见于《立》该句，词11065译方便，不能径释为诈骗。',
{3878:'𗔼𗼄',3887:'𗔼𘕤',11065:'𗼄𘕤'},[('立⑤8B2b','𗔼𗡶𗼄𘚾𗌱'),('孙子刻⑮22A6a','𗔼𗼄')]),
('𘟘𘘄𗳒𗿉𘏜','ABE CCCQ CCQCQ GBEAA','齿、以与嚼','宽取',
'刻①54B53b释文头两字连写，以齿之义。取齿中段和紧随的助字末段，接切上𗿉首五码、词14762𘏜末五码。词16752与本条末两字相合。刻①20A52a咬条又用嚼字。',
'四取且跨两词义。词14762译砧，切上字在语义上与嚼无涉。咬字也含ABE，切上末尾也有CCCQ。单凭笔码不能断定来自齿和助字。',
{14762:'𘏜𘟘',16752:'𘘃𘟘'},[('文海刻①54B53b','𘟘𗫂𘘄𗳒𘘃𘟘'),('文海刻①20A52a','𘟘')]),
('𘔣𗸸𗼍𗢛','A CCQCQ BEAMAAAA','鬼祟与原切','宽取',
'刻①30A12a释祟有𘘏，词16009作祟亦见。取切上𗸸第一画、切下𗼍末五码与词5872鬼字末八码。切下的末件𘫽在本字中多一横。',
'一横不足据以立声母规则。把𘘏的首七码另作参照，正少B，不能强作同件。',
{5872:'𗢛𘔣',16009:'𘔣𘘏'},[('文海刻①30A12a','𘘏')]),
('𘞕𘞔𗃃','𘫄 𘫶','摩顶与头顶','宽取',
'刻①85A51b展条首见头。词6957头顶，刻①24B33b同。T1092卷18及T0279卷62顶后紧接摩，词552抚摸。取展首、摩末，按李6051复校笔码亦合。刻①73B72a另见摩字。',
'词552另一字也能给末件。展与摸只由头顶一词相联，旺、汪的音译用法未明。最小解里两供字反都须经本字，不据以推定造字方向。',
{6957:'𗥦𗵣',552:'𗃃𘂣'},[('文海刻①85A51b','𘞔𗫂𗥦'),('文海刻①24B33b','𗥦𗵣'),('T1092 卷18','𗵣𗃃'),('T0279 卷62','𗵣𗃃'),('文海刻①73B72a','𗃃')]),
('𗛣𗞞𗚛','𘡩𘥤 𘡃','不摇摆与摇动','宽取',
'《大诗》2B4中有𗞞𗅋𗉞。词1656、4348摇荡两序，4351、4854同译摇动，后字同为𗚛。刻①60B72a也有𗛣𗚛。取诗中𗞞前两件，𗚛末件。𗚛与本字同上同右。',
'𗞞系语法字，不能把“不摇摆”译文径配给它。形同的位置也可由同词字换左下件说明。',
{1656:'𗉞𗗜',4348:'𗗜𗉞',4351:'𗗜𗚛',4854:'𗛣𗚛'},[('大诗2B4','𗞞𗅋𗉞'),('文海·①60B72a','𗛣𗚛')]),
('𗋣𗉾𘂂𗼈','𘠣 𘤣 𘢌','鬼魔、鬼神与神祇','宽取',
'词2056鬼魔、5870鬼神，见刻①86A51a、同音子23B18背隐。合编A09.121另切𘔻𗉾，取下字首。刻①73A51b相连的𗔁𗼈对词3723𗔁𘂂，两个神字分取首、末。刻①39B31b又用𗔁释𘂂。',
'两种神字来自相邻而未必同词的用例。切下给的是首件，另切𗎍𘌾不合。𗝸等数个鬼怪字也可供末。',
{2056:'𗋣𗢛',5870:'𗢛𗼈',3723:'𗔁𘂂'},[('文海刻①86A51a','𗋣𗢛'),('同音子23B18 背隐','𗢛𗼈'),('文海刻①73A51b','𗔁𗼈'),('文海刻①39B31b','𗔁')]),
('𗎿𗏁𗥕','𘡀 𘦡','马的五色与系马','宽取',
'刻①55B71a斑条举驴、马。卦书⑤8B3言马有五色，取五首件。monthly_pleasures_04_I.s07.c01以鹿皮绳系骏马，取系字末件。词6848系缚。',
'卦书所用斑字实作𘛩，五仅为数。系马与毛色并无直接的词义联系，所据只是两个语境。',
{6848:'𗥕𘕲'},[('文海刻①55B71a','𘆝'),('卦书⑤8B3','𗏁𘋠𘆝𘂁𗫂𗍗𘜂𘆸𘛩𘆺'),('monthly_pleasures_04_I.s07.c01','𗱺𘋗𗥕')]),
('𗥙𗥕𗎿𘋗','𘢌 𘡀 𘢓','系马与骏骥','宽取',
'同取monthly_pleasures_04_I.s07.c01末两字骏、系，倒序取系首、骏末，中插斑首。格言诗5B3同句有𗥙𘆼、𗱺𘋗两词。刻①31A72b与①55B71a两释都列马。',
'刻本说马中之巧，并未论斑色。格言诗紧接骏的行字也能给首件。此案与斑案共享材料，不能互证。',
{},[('monthly_pleasures_04_I.s07.c01','𗱺𘋗𗥕'),('格言诗5B3','𗥙𘆼'),('格言诗5B3','𗱺𘋗𗄖'),('文海刻①31A72b','𘆝'),('文海刻①55B71a','𘆝')])
]

def study(path,save):
    z,r,li,words,examples=inputs(path)
    ti={a['字']:a for a in json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']}
    orig={x:ti[x].get('N4522笔画码')or'' if x in ti else '' for x in z}
    code=orig.copy()
    # N4522 page and proposed stroke code manually checked by printed
    # Li number. P.456 puts 3435/3436 together under 17F0D.
    for x,(page,pattern) in {
        '𗀿':(56,'BABFAAP'),'𗁄':(56,'BDCBFAA'),
        '𗱂':(379,'GAABDABFAAP'),'𗞉':(252,'ABBBCCQCQDABFAAP'),
        '𘘄':(642,'EAEABEBAAMC'),'𗳒':(395,'GBOECCCQ'),
        '𗿉':(475,'CCQCQDCGQCCCQ'),'𘏜':(584,'DCGCCQGBEAA'),
        '𘟘':(692,'ABECCCQCCQCQGBEAA'),'𗸸':(433,'ADCJCAABBBBAECCQ'),
        '𗼍':(456,'CCCQBCCQCQ'),'𗢛':(281,'CCBBEAMAAAA'),
        '𘔣':(618,'ACCQCQBEAMAAAA'),'𘞔':(685,'ABBBACCCQBDCGCQ'),
        '𗃃':(69,'BDCGCCQAAAABEMC')
    }.items():
        assert code[x]==pattern,(page,x)
    assert orig['𘞕']=='ABBBBEACCQEACCQABBBA'
    code['𘞕']='ABBBACCCQBAAAABEMC'
    assert code['𘞕']==code['𘞔'][:10]+code['𗃃'][-8:]
    G={v['字']:v for v in read('gate11')}
    T={v['字']:v for v in read('eleventh') if v['级别']=='待证' and v['分组']=='余'}
    assert len(T)==54 and set(G)==set(z)
    B={x for x,v in G.items() if v['无式']=='1' and v['牵连字']}
    assert len(B)==72
    fan={x:{a[i]+a[i+1]for a in r[x]for i in (27,35,37)
            if a[i] in z and a[i+1] in z and len({x,a[i],a[i+1]})==3}for x in z}
    assert '𗿉𗤁'in fan['𘟘']and '𗸸𗼍'in fan['𘔣']and '𘔻𗉾'in fan['𗋣']
    assert li['𗀿']=='lji1' and li['𗱂']==li['𗞉']=='sji1'
    loci=defaultdict(list)
    for t in examples.values():loci[t['location']].append(t['text'])
    cases={}
    for ids,seq,why,rank,basis,limit,ws,ls in CASES:
        x,ys=ids[0],ids[1:]
        assert x in T and x not in cases and len(set(ids))==len(ids)
        pieces=seq.split()
        source=code if pieces[0].isascii()else z
        assert len(pieces)==len(ys) and ''.join(pieces)==source[x]
        assert all(c in source[y]for c,y in zip(pieces,ys))
        for n,w in ws.items():assert words[n-1]['word']==w
        for loc,u in ls:assert any(u in s for s in loci[loc]),(loc,u)
        how='，'.join(y+'取'+c for c,y in zip(pieces,ys))+'。'
        cases[x]=[x,why,ys,how,basis,limit,rank]
    check('lex12_cases','字 途径 供字 取法 依据 限制 级别',[cases[x] for x in sorted(cases)],save)
    compare=[['𘞕','6051','18796','685',orig['𘞕'],code['𘞕'],z['𘞕'],'第423页17DD7李6052印二十码，不移补结构。'],
             ['𗀿','1895','17040','56',orig['𗀿'],code['𗀿'],z['𗀿'],'末六码另核第252、379页。']]
    check('lex12_codes','字 李号 拟位 页 词表码 校读码 通行列 按语',compare,save)

    ix=defaultdict(set)
    for x,s in z.items():
        for i in range(len(s)):
            for j in range(i+1,len(s)+1):ix[s[i:j]].add(x)
    mates=defaultdict(set)
    wm={}
    for j,v in enumerate(words,1):
        w=v['word']
        if len(w)==2 and set(w)<=z.keys()and w[0]!=w[1]:
            wm.setdefault(w,j)
            for x,y in (w,w[::-1]):mates[x].add(y)
    defs=defaultdict(list)
    sides=defaultdict(set)
    windows=defaultdict(list)
    for name,texts in loci.items():
        for s in texts:
            if '文海'in name and len(s)>2 and s[1]=='𗫂' and s[0]in z:
                defs[s[0]].append(s[2:].split(s[:2])[0])
            for a,b in zip(s,s[1:]):
                if a in z and b in z:sides[a].add(b)
            for i,x in enumerate(s):
                if x in z:windows[x].append((name,s,i))
    compact=lambda q:''.join(sorted(q))
    notes=[]
    for x,h in sorted(T.items()):
        seq=z[x]
        # Donor counts and complete graphs reached by deleting a contiguous piece.
        base=[]
        for i in range(1,len(seq)):
            a,b=ix[seq[:i]]-{x},ix[seq[i:]]-{x}
            base.extend(u+v for u in a&B for v in b&B if u!=v)
        refs=compact(set(''.join(defs[x]))&z.keys()-STOP2-{x})
        f=' '.join(sorted(fan[x]))
        options=[]
        for ch in set(f.replace(' ',''))|set(refs)|mates[x]:
            k=''.join(c for c in seq if c in z[ch])
            if k:options.append(ch+'见'+k)
        note=cases[x][5] if x in cases else NOTES[x]
        notes.append([x,seq,f,compact(mates[x]),refs,' '.join(sorted(options)),
                      len(set(base)),' '.join(sorted(set(base))[:8]),G[x]['须经字'],G[x]['牵连字'],note])
    assert [(r[0],r[7])for r in notes if r[6]]==[('𗫱','𗬈𗗢')]
    check('lex12_notes','字 构件序 反切 词伴 本条释字 各字所含 仅用七十二字式数 前八式 须经 牵连 考按',notes,save)
    tests(z,fan,defs,code,ix,wm,mates,sides,windows,T,li,save)

NOTES={p[0]:p[1:] for p in """𗁺切上𘏊中有𘠁，词伴𗱙首有𘢸，仍缺末件。把前两件合取，改从焦糊或散布入手，恰丢掉笨拙义。
𗂌刻①14B21a与35B52a都用𗂌𗃎。取词伴首后，无论据刚强、刚健哪一译，末三件都须另从变化字𗕳取。
𗍪同音丁32B26、善31A11都以亲近不离释词11672。善本所增一字没有给出前后件的取据。首件又见二，不可径释二人。
𗏛刻①20B51b的族姓两字都含CCQ。任选其一不能接足全码。词2912番姓文令与记音翁、汶宜分辨。
𗐮刻①62A71a球丸、乳头同列，①49A51a又把前词用于睾丸。乳头首字整含丸字，但十订最小解均须先经丸，反取未解起点。
𗒏两组切字上同下异。若从𗒎取前两件，歌唱义只能联系汉字乐的一种译法。𘧓另见族姓等，不能据以断乐音。
𗓊切上、下都可以供第一件，后两件却只出齐字𘅳。齐国和羌、骞同属记音不足取同一个声符。
𗕠把词伴一、歌曲与切上、切下并查，均不含可辨的整件。须辨数歌篇段与引导两义。
𗘰词4514可取黑字𗰞。另一个首件持有字𗘱在《立》⑤8B4a和谚语2A6均与归伏有关，尚缺黑色义。
𗘾同音丁22A28背隐把词4341与𗃰𗓽对举。两写四字并查，声或吹的语境不定末件，不能径从同词字合成。
𗙨刻①79B32b之速字可供竖画，词4666之吓字可供首件，切下亦然。末三件只余𗔯，刻①24B62a所释不争斗不足旁证急速。
𗙬首件独见滤字，另件有权势、社、慧三选。束丘一词只证用字，不能取慧字补形而借教育义说解。
𗠻同音丁20B51背隐所释口才、语言无碍与口吃所指相反。先辨读词，才可审食物词的同形。
𗢎宫廷诗甲⑳22vA4白土黑山一节有横死。共首的死字可取，𗧒在降生、出生能给末件，生死相对尚缺同文取据。
𗦅刻①50A42b举艰难、难做。迟钝词9335两字都有末两件，共同多出𘠣。以心重释愚的另一条不能移来作本字释语。
𗫱只限七十二字，唯一能拼的是领唱与匕首。前字见歌唱词𗬇𗬈，后字刻①17B11a见利器𗗢𘐫。即便以利器涉险，也解释不了领唱。
𗬄重言中的第二个字不能另作供字。𗫸可供首末而缺中，切开转取仍需解释为何保留两端。
𗬱刻①17A62a心正与耿直并举。心字给CCQO，正字给DCCCCQ须少一C，末三码还需另一来源。
𗭶前两件不离绒字𗭮。切上𗥊、切下𗡮各能给𘢌，却都未给末竖，故只见共件。
𗱓《立》⑤35A5b、15b两录前字有异，后段心常亲近一致。常字能给中件。前两件合取反须鱼、泊等字。
𗳐张字与末字可分别配首尾。《类林》⑦3B7所用张弓与𗳋字异，不能依汉译替换。
𗴆词9667番姓次字𗿵不能供首末任一整件。谷物名的汉字字源不能替代两个音节的对读。
𗹅同音丁27A23背隐有声音，故可取声字末。张口字𗹀刻①51A23b还训敞开，与喉塞恰对，首件未决。
𗺊词10866及刻①17A63a可据矿字取末。若把切下等字的同件也纳入，末件反多候选，所缺的前段未改善。
𗺢刻①55B71a、72a斑、办相邻又同切。两字均无可互借的整件，不能把反切次序当成取件次序。
𗻠首件可从同词草名𗻱取。与别记荑的𗜉比，刻①39A32a亦涉草木，却没有所缺末件。
𗻿刻①40A22a和同音丁13B37都可取同词字之末。能给前两件的𘝷在同音丁9B16背隐为绚丽，声色不可混证。
𗼼孙子刻⑥23B4b库莫奚后用𗼻。地界、地隅虽可替换所需两件，人群名号与边疆一词各有位置。
𘂷尾、末义同首字多。两组反切没有给全所需的两个整件，与戚、秋等汉音用法须分别检验。
𘂼词12446圣谕可作义证。合取前两件唯见贮藏字，合取后两件唯见𗝉，按光明义亦无选取二者的理由。
𘅿按切上、下分取与对调均不合。首件并见猴、豺，不可单取哺的汉译来联系动物。
𘈀同词尾分见4356细面和12167毛线。线义可指认𘥖，但另一个词也未补出连续的𘡃𘠴。
𘈻刻①87B22a、③20B72a交配释语可对读。同音丁12A42背隐又列驹。首件另见昔、业、肋等，未定来源。
𘋙急言与同音丁29A62语字共末。该件还见颂歌、训诏等字，指语类有余，定急义不足。
𘎓刻①37B13b、63B61a同列听闻见。嗅闻字在①20A51a专言气味，不得仅以汉译闻字同而取首。
𘏤刻①92A121b妹勒与③3A42b勒藏，两勒末件相同而位置相反。两姓其余字仍无可借首件。
𘐮词7854、7855、15164写夏桀用𗩸。若以逼迫字𘐺取前两件，既缺末件，还须先证两种桀字可通。
𘔱倒取𗳕可合。词9522、16088词序亦倒，译义却变。旧案𗳕本取𘔱、𘔷，若准倒取仍须另给一字，暂不定向。
𘕏词16215与同音善27A35仍不足选定后件。𘕎独能给前，不能仅因听、眺同属感官而取𗆞。
𘚍《立》②4A3祁嵬虽与同词字互证，𘛬两个构件与本字无交集。祁的译音不能裁定末件。
𘛘两组切字均不合整段。首件的另一持有字𘞒若从疑惑义取，与同词的扩张未见相通。
𘛬坡字𗳿重叠同件，故可供后，但不能分辨取其哪一侧。首件独见星字，脊梁与地名两读均未补足。
𘜰词17473两字共首。后字末件另见系缚，恰有带义，却不是本字所需的𘡵。取闩字还缺实证。
𘟕鼻梁、肩梁分别以鼻、肩相配。肩可供末两画，首件的锡字𘗅还见金属名词，未见身体部位义。""".splitlines()}

def tests(z,fan,defs,code,ix,wm,mates,sides,windows,T,li,save):
    # Each comparison counts targets once. The hypotheses were generated
    # from these data. The negative controls are not independent holdouts.
    tests=[]
    def add(label,how,domain,hits):
        tests.append([label,how,len(domain),len(hits),len(hits&T.keys()),''.join(sorted(hits&T.keys()))])
    seven={x for x,s in code.items()if len(s)==7}
    tails=defaultdict(set)
    for x,s in code.items():
        if len(s)>=6:tails[s[-6:]].add(x)
    assert tails['ABFAAP']==set('𗞉𗱂𗀿')
    for zflag in [False,True]:
        domain={x for x in seven if len(z[x])==2 and li.get(x) and split(li[x])[1]}
        hits=set()
        for x in domain:
            tail=code[x][-6:]
            for y in tails[tail]-{x}:
                if split(li.get(y,''))[1]!=split(li[x])[1]:continue
                if zflag and not any(y in s and '文海'not in l and len(s)<=35 for l,s,i in windows[x]):continue
                hits.add(x)
        add('累','七画两件，同末六码同余音'+('，另见三十五字内同段'if zflag else ''),domain,hits)
        assert '𗀿'in hits
    triples=set(defs)&{x for x in z if len(z[x])==3}
    for mode in ['任序','正序','倒序']:
        hits=set()
        for x in triples:
            for s in defs[x]:
                a,b,c=([y for y in s if y in ix[t]-STOP2-{x}]for t in z[x])
                if any(len({u,v,w})==3 and (mode=='任序' or (u if mode=='正序' else w) in s[:j] and (w if mode=='正序' else u) in s[j+1:])
                       for u in a for v in b for w in c for j,ch in enumerate(s)if ch==v):
                    hits.add(x)
                    break
        add('顽','自条截去再释，三字各取一件，'+mode,triples,hits)
        if mode=='任序':assert '𗑚'in hits
    for rev in [False,True]:
        domain={x for x in z if len(z[x])==2 and windows[x]}
        hits=set()
        for x in domain:
            for _,s,i in windows[x]:
                if i<4:continue
                a,b=s[i-4],s[i-2]
                if a+b not in wm:continue
                for c in mates[a]&mates[b]:
                    if len({a,b,c,x})<4 or a+c not in wm or b+c not in wm:continue
                    if z[b][-1]+z[c][0]==z[x][::-1 if rev else 1]:hits.add(x)
        add('诈','前四、前二字共下字，后二者另成词，'+('倒拼'if rev else '正拼'),domain,hits)
        if not rev:assert '𗌱'in hits
    for rev in [False,True]:
        domain={x for x in z if len(code[x])>=9 and fan[x] and mates[x]}
        hits=set()
        for x in domain:
            for pair in fan[x]:
                a,b=pair[::-1]if rev else pair
                for y in mates[x]-set(pair):
                    if len(code[a]) and len(code[b])>=5 and len(code[y])>=len(code[x])-6:
                        if code[a][0]+code[b][-5:]+code[y][6-len(code[x]):]==code[x]:hits.add(x)
        add('祟',('倒切'if rev else '正切')+'首一画、尾五码，词伴补末至少三码',domain,hits)
        if not rev:assert '𘔣'in hits
    for n in [0,1]:
        domain={x for x in z if len(code[x])>=15 and fan[x] and mates[x]and defs[x]}
        hits=set()
        for x in domain:
            for a,b in fan[x]:
                f=(b if n else a)
                for s in defs[x]:
                    if len(s)<2:continue
                    p,q=s[:2]
                    if p not in z or q not in z:continue
                    for y in mates[x]:
                        if len(set(x+p+q+y+f))!=5:continue
                        if (code[x][:3]in code[p][1:-1] and code[x][3:7]==code[q][-4:]and
                            code[x][7:12]==code[f][:5] and code[y].endswith(code[x][12:])):hits.add(x)
        add('嚼','释首二字取内三末四，切'+('下'if n else '上')+'首五，词伴补末',domain,hits)
        if not n:assert '𘟘'in hits
    for rev in [False,True]:
        domain={x for x in z if len(z[x])==2}
        hits=set()
        for x in domain:
            left,right=z[x][::-1]if rev else z[x]
            for y in ix[left]-{x}:
                if not z[y].startswith(left):continue
                if x in hits:break
                for s in defs[y]:
                    if not s:continue
                    for b in mates[s[0]]:
                        if s[0]+b not in wm:continue
                        if any(len({x,y,s[0],b,w})==5 and z[w].endswith(right)
                               for w in sides[b]&ix[right]):hits.add(x)
        add('摩顶','供首者首释字接词伴再连供末字，'+('倒拼'if rev else '正拼'),domain,hits)
        if not rev:assert '𘞕'in hits
    for rev in [False,True]:
        domain={x for x in z if len(z[x])==3 and mates[x]}
        hits=set()
        for x in domain:
            a,b,c=z[x]
            for y in ix[a+b]-{x}:
                if not z[y].startswith(a+b):continue
                for q in mates[x]:
                    if y==q or x+q not in wm or len(z[q])!=3 or z[q][::2]!=a+c:continue
                    for _,s,i in windows[y]:
                        if rev:t=s[i-2:i] if i>=2 else ''
                        else:t=s[i+1:i+3][::-1]
                        if len(t)!=2 or t[1]!='𗅋':continue
                        if any(len({x,y,q,t[0],k})==5 and k+t[0]in wm and t[0]+k in wm and k+q in wm
                               for k in mates[t[0]]&mates[q]):hits.add(x)
        add('摇','同词首末共件，文字经不字与两序词相联，'+('反读'if rev else '顺读'),domain,hits)
        if not rev:assert '𗛣'in hits
    for rev in [False,True]:
        domain={x for x in z if len(z[x])==3 and mates[x] and fan[x]}
        hits=set()
        for x in domain:
            a,b,c=z[x]
            if not any(z[pair[0 if rev else 1]][0]==a for pair in fan[x]):continue
            for y in mates[x]:
                if x+y not in wm:continue
                for w in mates[y]&ix[c]:
                    if y+w not in wm or z[w][-1]!=c:continue
                    for u in ix[b]:
                        if z[u][0]!=b:continue
                        for t in mates[u]:
                            if len({x,y,w,u,t})==5 and t+u in wm and w in sides[t]and any(t in s for s in defs[u]):hits.add(x)
        add('鬼','切'+('上'if rev else '下')+'取首，共词、相连、释语联取中末',domain,hits)
        if not rev:assert '𗋣'in hits
    # Keep the actual line windows around the horse examples fixed. Compare
    # every 2-part/3-part target with the same parts, and with reversed ends.
    for rev in [False,True]:
        dom={x for x in z if len(z[x])==2}
        hits={x for x in dom if z[x][::(-1 if rev else 1)]==z['𗏁'][0]+z['𗥕'][-1]}
        add('斑','固定五首、系末，'+('反序'if rev else '同序'),dom,hits)
        dom={x for x in z if len(z[x])==3}
        hits={x for x in dom if z[x][::(-1 if rev else 1)]==z['𗥕'][0]+z['𗎿'][0]+z['𘋗'][-1]}
        add('骥','固定系首、斑首、骏末，'+('反序'if rev else '同序'),dom,hits)
    check('lex12_test','例 条件 考察字数 合形字数 其中余组 余组字',tests,save)
    print('lex12',len(T),'proposals',len(CASES),'tests',len(tests))

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    args=ap.parse_args()
    study(args.inputs,args.write)
