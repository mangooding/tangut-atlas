"""非重点四十四字的同位反切、词伴与笔序复检。

在仓库根目录运行 python scripts/lex13.py [--inputs ../.tangut] [--write]。
对照先看《合编》切字所在的列，再看构件在全字的哪一端。甲乙依原表，
不依字符排序。剔除自切、同字为上下字、非两切齐全及有多条可用记录者。
供声字和目标字的甲乙上字分别相同，乙下不同。供韵字乙下同，乙上异。
其余条件逐项另列。只用连续整件，不跨中缝取画。词伴试验先用原表笔码，再校三字复试，
两段至少各三码，前后序均试，供字不同。词伴取二字词，音字同韵类同调。
各项按目标字计，调换两段的顺序不重复计字。不同条件的结果不相加。
这些试验在同一批材料上提出和复检，不能据此估计误判率或造字年代。
"""
import argparse
import gzip
import json
from collections import defaultdict
from pathlib import Path

from extend import read, split
from revisit import inputs
from seventh import check

# 笔序案据 N4522 表上李号核页。码取词表列，页数与码、李号同时列出以便覆核。
CHECKED = {
    '𗘰': ('L3022', 215, 'OGBEABE'), '𘓣': ('L2736', 612, 'OGBAABMC'),
    '𗰞': ('L0176', 376, 'EABECCCQAMC'), '𗛗': ('L4138', 233, 'ABBBOGBAABMC'),
    '𗭶': ('L5256', 358, 'DCABJCBECCCQB'), '𗭮': ('L5413', 357, 'DCABJCBEMC'),
    '𗼔': ('L2336', 457, 'CCCQBBAAFAA'),
    '𗳐': ('L0892', 395, 'GBBBABBBCCCQ'), '𗳈': ('L0639', 394, 'GBBBACCQCCCQ'),
    '𗲧': ('L1380', 390, 'GABBABEAABBBCCCQ'),
    '𗺊': ('L4035', 442, 'CBAAABCCCQ'), '𘕬': ('L5282', 626, 'DCBAAABCCCQH'),
    '𘕭': ('L5567', 626, 'DCBAAABGABBAAB'), '𗣇': ('L3389', 285, 'CCCQHBBB'),
    '𘎓': ('L5224', 577, 'DCGBEAACCQH'), '𘗝': ('L5252', 638, 'DCGBEAAABGQ'),
    '𗐣': ('L3821', 159, 'DABABEACCQH'),
    '𘟕': ('L0763', 692, 'GABBBBECCCQMC'), '𘟔': ('L1035', 692, 'GABBBBECCCQ'),
    '𗏶': ('L2769', 154, 'CCQDCBBAAABMC'), '𘗅': ('L4781', 636, 'DCGABBBGABBBBECCCQ'),
}

# 各条按形序列供字。每条皆为竞争解释，不能由匹配本身断先后。
CASES = [
    ('𗓊𗔮𘌏', '两切对读', '𘡊𘣀 𘧓',
     '《合编》A13.101羌，甲𗒯𗑁，乙𗫲𘚨。前两件取A07.071惜，乙切下字也作𘚨，李拟ŋiow2。末件取相邻A13.102曲，其甲乙切上字逐一与羌同，李拟khjur1。两段依形在前者给韵，在后者给声，合khiow2。',
     '惜的甲切下字作𗵋。争、勤两字亦可出前两件，亦同乙下，李拟均作ŋjow2。依两切的下字都须相合，则三字全失。羌、曲的宫栏缺值。'),
    ('𗘰𘓣𗰞', '同音取首与黑色词', 'OGB EABE',
     '词4514𗘰𗰞，后字首件𘢰。前三码另从马字之首取。同韵类同调而以OGB起笔者，除本字只得𘓣。四栏前三同，李拟bia̱2。',
     '末栏mbə2与mbâɯ2异，新《同音》小类也异。马字首件须截断。麻字𗛗腹中亦含这串，且下部就是马字，不能另计一次。'),
    ('𗭶𗭮𗼔', '绒衰共首与同韵换尾', 'DCABJCBE CCCQB',
     '词8583𗭮𗭶。前两件全同，绒末MC换为CCCQB。韵类53、上声而以这五码开头者，除本字只见𗼔。李拟gjo2、tśhjo2。',
     '𗼔首为一件𘤅，衰末分作𘢌𘠁。若许取字中，则𘂮等亦合。三宅拟go4、chho3有别。尚无两供字同见的释文。'),
    ('𗳐𗳈𗲧', '同切的靶与同训的末', 'GBBB ABBBCCCQ',
     '《文海》1.85.271、272同切𗱕𘊎，新《同音》51A57、58相接，四栏分别全同。靶取首四码。刻①22A62b释尾、③15B43a释尾，都并列𗲧𘋚和𗿾𗳐，取𗲧末件。',
     'N4522第394、395页分属R110、R111，今作𘢼和𘢽。只在笔码层面合，不能把两件径并成一件。'),
    ('𗺊𘕬𗣇', '茁字省首与矿藏', 'CBAAAB CCCQ',
     '𘕬取第二至第七码，𗣇取首四码。刻①17A63a矿条与《宫廷诗》甲⑨8vB8皆见词10866𗺊𗣇。茁、矿同韵类11平声，李拟bji1、gji1。茁字若仅去首画D、末画H，余十码恰与矿字合。',
     '同切于茁的𘕭也能供六码。若取茁中间十码，虽可独合，却无须矿字参与。两解共享前六码，只计词证可落实的一解。'),
    ('𘎓𘗝𗐣', '同切的户与近音的嘱', 'DCGBEA ACCQH',
     '刻①63B61a以听闻见释见。见、户在《文海》1.63.261、1.64.111同切𗽈𗡞，新《同音》49B54、58同属第55小类。户取首六码，嘱取末件。末件𘣧的其余持有字中，李拟以l起、主元音为u而无介音者可指认𗐣。',
     '见、户前三栏同，末栏ldụ1与lụ1异。嘱字lu2与见字lụ1紧松、声调有别。嘱字虽在二禁之列，不能因此独定它。'),
    ('𘟕𘟔𗏶', '柔字加肩末件', 'GABBBBECCCQ MC',
     'N4522第692页两字相接，同列R492。柔的十一码不动，接肩末件，正合梁。刻③10A51a鼻梁、肩梁并举，词8794、2986可核。末栏两字均作lhi̯e1。',
     '柔分上下两件，梁的左侧合成一件。另三栏声母相同而余音有别。锡字末部亦有这十一码，故码长本身不能定供字。'),
]

NOTES = """𗁺 词318后字给𘢸，切上给竖。另从同音𗵱一次取BGABB，仍须解释AAMCD何以取痉挛、系缚或心静。首段连写未解决末件。
𗂌 词337后字起笔B，余十码与静字𗕓全同。静末作𘥌，刚末作𘥍。刻①35B52a可证刚强相训，不能证明静字在先。
𗍪 词11672首字𗾉无可借整件。亲近字𗶚腹中有ACCQ，取为末段须从𘧪内截断。岭字所含ABBA也须从中截取，两端缺少独立支持。
𗏛 CCQACCQB能在𗦠等字中找到。后接同李拟余音的𗤽末三码，可成笔序。词2912文令不见这两字，亦未合两种反切原字。
𗐮 词5336乳头首字末两件正是本字。刻①62A71a另列球丸，故可论共形。删去丸则𗟉失，不能再用𗟉来解除丸的起点条件。
𗒏 据N4522第170页L6055校为DCAEANKBOEAA。末件与羌、曲相同，前两件与羌不同，两个切上字均为𗥊，不能套用羌的声字。
𗓊 四例同位交叉中，此字的韵方三选一。形、切所给的是三个候选，李拟的iow2才使惜字单独留下。拟音又以反切等为据，不能当作三次独立验证。
𗕠 𗀚整码等于本字去EA。引导与歌一首分见不同用法，𗀚还见鼗义。刻①56B12b歌、词并数，未见鼓名，故不据乐器义补首。
𗘰 单凭相同前三码，归伏、马都可比。限制同韵类同调再核三栏，归伏退出。若只认完整的𘡟，旧限制仍在。
𗘾 海螺的两个词字未互给整件。首尾都见AABB，删去中间G便成重写。此法遗漏的恰是末件𘥁区别于𘡢的起笔。
𗙨 以惊吓、急迫两词互校，只有前词的𗘽给𘡢。它和切下𗙧是对同一首件的两项支持，无法移作后三件的证据。
𗙬 若先以同部取滤𘟇，后件的慧、社同读źjɨr1。此读与束字李拟śio̱w1相远。词4672所录番姓不能用束脩义拆解。
𗠻 词5506作口才，口吃见单字栏。前一字𗠂未给本字任一整件。末件在食、繁荣、退等字重现，食义不能径证言语义。
𗢎 词5858横死的第二字𗢏与死𗢣皆供首。末件另见发生𗰱、生处𗧒，亦见熊、骡。二禁牵涉𗧒、𗰲，既不能据此判出生死相对，也不解决后者无释。
𗦅 𗣋与本字都以CCCQO起，李拟又同声母kh。重𗊢去OG恰补余码。刻①50A42b说难做，尚无从强敌、沉重取义的明文。
𗫱 危字𗳅的前三画可补末。险的记音字𘍩也可给CCCCQ，但N4522第344页L3091只录七画，词表为八画。改用七画重试，𗤩的首段和𗙪、𗇁的尾段都可合CCCQ，仍不能定字。
𗬄 词8358两个相同字不能互作见证。中件另在泪、潮湿、栗色等九字中，读音未给出可择其一的根据。
𗬱 心、正、德三字的相关段依次为CCQO、DCCCCQ、AABEMC。若从正省一C，末段还须从德中跳取AMC。两次变化并用，不能以耿直一词坐实。
𗭶 词伴限从首取，同韵字也限从首取，两段各至少五码，四十四字中仅此一合。放开音字取件位置后，候选随即增加。
𗱓 先取智字中四码，再取在字中五码，李拟可拼dź与jɨ̣2。焦糊、嬉戏也分别合两段。词9240及释语不足以决定两组选项。
𗳐 𗲧一项兼有末尾、东方两义。用它解释扶桑的东义无须另求张弓之张。但靶的首件与本字仍须核笔形。
𗴆 词9667秫罨中，首字两件各有二十二个别字可给。次字无其一，原切亦无。把两个汉字当作谷名和覆盖义，不能据以选姓氏音节的供字。
𗹅 声𗙏和塞𗙆共首，声与本字共尾。丁27A23背隐三者并见，类林⑨23B7又有塞喉。两条都未说明为何要把声的左旁换成𘣩。
𗺊 生壮与丰稔同切同首，只有前者把矿字十码全包在内。按切上𗌗中段BCCCQ另取也合后五画，故不将笔码覆盖等同取件先后。
𗺢 蒡𗺤首件同且李拟同声母。读字𗗈和权势𘟝都可给末五码，亦同余音o1。播乙、播诸均未见后二字，且须拆开𘫦或𘫧。
𗻠 词10993首字可给𘤃，𘄊又在词1721沙苑蒺藜中，能给末件。李拟同为ji1一段，韵类却是11和10，三宅拟i4与li3亦殊。
𗻿 同词𗗷给末件，绚丽字𘝷给前两件，看似可以避开𗻼。旧二禁正是𗻼与𘝷，同一对设限关系不能另充绚丽的义证。
𗼼 第二切下字𘓩中含𘤆。能给同件的𗜴与库字李拟仅声调不同，却在两种族称里都不能补末件。
𘂷 戚与曲、羌共享末件和乙切上字𗫲。甲上独作𗀷，故只在放松甲上相合之后成立。前件还需同位的乙下见证。
𘂼 同词圣谕第二字不给三件之一。两两取时可得两个不同长段，前后各保留中件会多出一个𘢸。若令二字共用一件，仍无同时取贮藏与光明的依据。
𘅿 首件另有十四字，末件另有十二字。末件在炉、煮等字复现，尚不能由汉字哺的喂食义把它与谋的译音归为一例。
𘈀 细面、毛线同用一尾。线字𘇹除去开头的𘥖，余CCCQ。改写为CCQ再加AMC方合细字，尚欠末段的来由。
𘈻 词7443配胎的前字不供整件。若从六个共首字立族，除本字只余津、肋、昔、业、何时，难以由生育义定一家。
𘋙 词2473译获得，同音丁29A62涉言语。前字𗍛与本字不共整件。以言语义选末件仍无法解释两个词义如何相属。
𘎓 同切、首段与近音三条可检验。若先认首件须完整同形，户字随即出局，嗅闻字重新成为可比对象。见、闻的连用不能证明嗅字给形。
𘏤 妹勒、勒藏两姓取勒字的末件可合。若取刀、慧等首三码与𗤆连读余段，能拼笔序，却须把𘦳腰截。𗤆的李拟还少卷舌并且异调。
𘐮 N4522第592页L6065为DCGCCQABBKBOEAA。按后件比羌与曲，甲乙切上均不合。𘐺可给前两件，未见以逼迫释夏桀的本字条。
𘔱 丁5B45背隐有马字，纂要俄9A4也有马口。两词恐非全然无涉。两字构件正倒互见，仍无法只据词序决定首造者。
𘕏 𘕎独能给首件。词16215的次字𘕤与眺字𗆞非一字，前者两件均不能给，后者仅可供末。不据汉语寻望义判为同源。
𘚍 祁嵬、祁嵬逋同用两字，属一名的重见。𗳐虽有新案，仍与𗲧共用𘩇。二者不能分算为两次地名取件的依据。
𘛘 疑惑𘞒独有本字的首件，李拟śjɨ̱1、tśjɨ̱2可比紧元音，声调不同。伸展一词又未给末件，不足立声符。
𘛬 险梁首字有两个𘣂，梁棱的首字没有。两词互校能确认险坡一词的形近，独见于星字的首件仍无独立出处。
𘜰 䪌带两字共享长段𘪟。后字另有系缚一件，若移给前字反而失去𘡵。不能把后字可以解释的系带义分给前字末件。
𘟕 肩和柔在取件中各有所据。若按整件同形，左旁应取锡末。若按整字笔序，柔字在先只是一种可检验的解释。"""

def controls(z,r,l,w,ti,T,W):
    ix=defaultdict(set)
    def ff(x):
        rows=[a[35:39] for a in r[x] if all(c in z and c!=x for c in a[35:39]) and a[35]!=a[36] and a[37]!=a[38]]
        return rows[0]if len(rows)==1 else ()
    F={x:ff(x) for x in z}
    for x,s in z.items():
        for i in range(1,len(s)+1):
            ix['p',s[:i]].add(x)
            ix['s',s[-i:]].add(x)
    tests=[]; R=defaultdict(dict); parallels=[]
    def emit(lab,expr,A,B):
        tests.append((lab,expr,len(A),len(B),len(set(T)&set(A)),len(set(T)&set(B)),''.join(sorted(set(T)&set(B)))))
    U={x for x in F if F[x]and len(z[x])>=2}
    for j in [0,1]:
        H=[set()for _ in range(3)]
        for x in U:
            s=z[x];a,b,c,d=F[x]
            for i in range(1,len(s)):
                I=ix['p',s[:i]] if j else ix['s',s[i:]]
                V=ix['s',s[i:]] if j else ix['p',s[:i]]
                G={y for y in I-{x}if F[y]and F[y][0]==a and F[y][2]==c and F[y][3]!=d}
                if not G:continue
                E={y for y in V-{x}if F[y]and F[y][3]==d and F[y][2]!=c}
                if not E:continue
                H[0].add(x)
                parallels.append((x,'前声后韵'if j else '前韵后声',s[:i],s[i:],a+b,c+d,''.join(sorted(G)),''.join(sorted(E)),''.join(sorted(y for y in E if split(l.get(x,''))[1]and split(l[x])[1]==split(l.get(y,''))[1]))))
                R[x]['两上乙下']=(''.join(sorted(G)),''.join(sorted(E)))
                if any(F[y][1]==b for y in E):H[1].add(x)
                if any(split(l.get(x,''))[1]and split(l[x])[1]==split(l.get(y,''))[1]for y in E):H[2].add(x)
        for h,lab in zip(H,['同两上、同乙下','同两上、同两下','同两上、同乙下且李拟余音同']):
            emit('前韵后声'if not j else '前声后韵',lab,U,h)
    def same(x,y):
        a,b=ti[x],ti[y]
        return a['韵类']and a['声调']and a['韵类']==b['韵类']and a['声调']==b['声调']
    mates=defaultdict(set)
    for a in w:
        s=a['word']
        if len(s)==2 and s[0]!=s[1]and all(x in z for x in s):
            mates[s[0]].add(s[1]);mates[s[1]].add(s[0])
    pre=defaultdict(set);suf=defaultdict(set)
    for x,s in W.items():
        for i in range(3,len(s)+1):
            pre[s[:i]].add(x);suf[s[-i:]].add(x)
    U={x for x,s in W.items()if x in mates and len(s)>=6 and x in ti}
    for a,b in [(pre,pre),(pre,suf),(suf,pre),(suf,suf)]:
        H=[set()for _ in range(3)]
        for x in U:
            s=W[x]
            for i in range(3,len(s)-2):
                for p,q in [(s[:i],s[i:]),(s[i:],s[:i])]:
                    if not mates[x]&a[p]:continue
                    Y={u for u in b[q]-{x}if same(x,u)and mates[x]&a[p]!={u}}
                    if not Y:continue
                    H[0].add(x)
                    R[x]['词伴同韵']=(''.join(sorted(mates[x]&a[p])),''.join(sorted(Y)))
                    if any(l.get(x) and l[x]==l.get(u)for u in Y):H[1].add(x)
                    if len(p)>=5 and len(q)>=5:H[2].add(x)
        for h,lab in zip(H,['同韵类同调','并李拟全同','同韵类同调且两段各至少五码']):
            emit('词伴'+('首'if a is pre else '尾')+'、音字'+('首'if b is pre else '尾'),lab,U,h)
    return tests,R,sorted(parallels)

def study(path,save):
    z,r,l,w,e=inputs(path)
    ti={u['字']:u for u in json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']}
    raw={u[0]:u[7] for u in json.load(gzip.open(path/'entries.json.gz'))['rows']}
    T={v['字']:v for v in read('twelfth') if v['级别']=='待证' and v['分组']=='余'}
    J={v['字']:v for v in read('joint12')}
    A={v['字']:v for v in read('gate12')}
    W={x:ti.get(x,{}).get('N4522笔画码') or '' for x in z}
    for x,(lf,page,code) in CHECKED.items():
        assert ti[x]['LFW']==lf and W[x]==code,(x,page)
    corrections={'𗒏':('L6055',170,'DCAEANKBOEAA'),'𘐮':('L6065',592,'DCGCCQABBKBOEAA'),
                 '𗫱':('L3091',344,'CCCQGBB')}
    for x,(lf,page,code) in corrections.items():
        assert ti[x]['LFW']==lf and W[x]!=code,(x,page)
    notes=dict(line.split(' ',1) for line in NOTES.splitlines())
    assert len(T)==44 and set(notes)==set(T)
    for i,t in {4514:'𗘰𗰞',8583:'𗭮𗭶',10866:'𗺊𗣇',2986:'𗏶𘟕',8794:'𗮮𘟕',
                16214:'𘕎𗿁𘎓',9522:'𗳕𘔱',16088:'𘔱𗳕',1721:'𗉺𗤩𘆖𘄊'}.items():
        assert w[i-1]['word']==t,(i,t)
    for loc,parts in {
        '文海刻①22A62b':['𗲧𘋚','𗿾𗳐'], '文海刻③15B43a':['𗲧𘋚','𗿾𗳐'],
        '文海刻①17A63a':['𗺊𗣇'], '宫廷诗甲⑨8vB8':['𗺊𗣇'],
        '文海刻①63B61a':['𘕎𗿁𘎓'], '文海刻③10A51a':['𗮮𘟕𗏶𘟕'],
        '文海刻①62A71a':['𗤜𗐮','𗟉𗐮'], '纂要俄9A4':['𗳕𘔱']
    }.items():
        assert any(a['location']==loc and all(u in a['text'] for u in parts) for a in e.values()), loc
    def order(x):
        return {a[27]+a[28] for a in r[x] if a[27] in z and a[28] in z}
    for x,y,pair,n in [('𗳐','𗳈','𗱕𘊎',4),('𘎓','𘗝','𗽈𗡞',3),('𗘰','𘓣','',3)]:
        assert not pair or order(x)==order(y)=={pair}
        assert all(raw[x][i]==raw[y][i] and raw[x][i] for i in [0,1,3,4][:n])
        if n==3:
            assert raw[x][4]!=raw[y][4]
    assert raw['𘟕'][4]==raw['𘟔'][4]=='lhi̯e1'
    assert W['𘕬'][1:-1]==W['𗺊'] and W['𘕬'][1:7]==W['𘕭'][1:7]
    assert {u for u in z if '𘣧' in z[u] and l.get(u,'').startswith('lu')}=={'𗐣'}
    assert '𗐣𘋒' in J['𘎓']['二禁必失'] and '𗐮' in A['𗟉']['须经字']
    tests,R,parallels=controls(z,r,l,w,ti,T,W)
    adjusted=W.copy()
    adjusted.update({x:code for x,(_,_,code) in corrections.items()})
    changes,_,_=controls(z,r,l,w,ti,T,adjusted)
    tests.extend(('校三字后'+k,*values) for k,*values in changes if k.startswith('词伴'))
    assert R['𗓊']['两上乙下']==('𘌏','𗑨𗔍𗔮')
    assert R['𗘰']['词伴同韵']==('𗰞','𘓣') and R['𗭶']['词伴同韵']==('𗭮','𗼔')
    assert {t[0] for t in parallels}==set('𗓊𘏈𘙇𘂎')
    cases=[]
    for group,method,pieces,basis,limits in CASES:
        x,y,u=group
        a,b=pieces.split()
        s=z if x=='𗓊' else W
        assert a+b==s[x] and a in s[y] and b in s[u],group
        assert (s[y][1:7] if x=='𗺊' else s[y][:len(a)])==a
        assert (s[u][-len(b):] if x in '𗓊𗳐𘎓𘟕' else s[u][:len(b)])==b
        cases.append((x,method,y+u,'取'+a+'，接'+b+'。',basis,limits,'宽取'))
    assert len({row[0] for row in cases})==7
    rows=[]
    for x in sorted(T):
        words=[(i,a['word']) for i,a in enumerate(w,1) if x in a['word']]
        slots=['／'.join(a[i]+a[i+1] if a[i] in z and a[i+1] in z else '—'
                          for i in (27,35,37)) for a in r[x]]
        related=sorted({v for _,s in words for v in s if v!=x and v in z}
                       |{v for line in slots for v in line if v!=x and v in z})
        shared=' '.join(v+''.join(dict.fromkeys(c for c in z[x] if c in z[v]))
                        for v in related if set(z[x])&set(z[v]))
        rows.append((x,z[x],T[x]['四栏'],' '.join(slots),' '.join(str(i)+s for i,s in words),
                     shared,A[x]['须经字'],J[x]['二禁必失'],notes[x]))
    check('lex13_cases','字 途径 供字 取法 依据 限制 级别',sorted(cases),save)
    check('lex13_notes','字 构件序 四栏 海甲乙各切 词号与词 词伴切字共件 须经 二禁 考按',rows,save)
    check('lex13_test','取位 条件 可检 合形 余组可检 余组合形 余组合形字',tests,save)
    check('lex13_parallel','字 分取 前件 后件 甲切 乙切 同甲乙上 同乙下 其中李拟余音相合',parallels,save)
    print('lex13',len(rows),len(cases),len(parallels))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    args=ap.parse_args()
    study(args.inputs,args.write)
