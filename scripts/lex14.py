"""余组三十七字的反切同位复检。在仓库根目录运行 python scripts/lex14.py [--write]。

海、甲、乙为底表《文海》与《合编》两切。每对字只在同一来源、同一位置比较，
各切须完整且三字互异。同位字可以是相邻小韵的字，不以行次当作年代。
交叉表枚举前段至少五码、后段至少三码的所有切点。词伴限二字词，释例限
《文海》《同音》不逾64字的同条，剔除若干常用标记。程序的韵类索引只收原码至少八码者。限两端要求前取前、
后取后，其余容许内截。逐项分母为本字有码且满足长度条件、可选两个不同
供字的字数，命中按字计。候选共用切字或相同韵类，不能视作独立试验。
笔序按词表原列，列明处另按李号校读。下列试案均未计为确证。
"""
import argparse
import gzip
import json
from collections import defaultdict
from pathlib import Path
from extend import read
from few import variants
from revisit import inputs
from seventh import check

CASES = [
('𘈀','毛线条与同乙上','𘈃𘎧 𘈃𗗾','取𘈃首KDCCQ，接𘎧或𗗾末CCQAMC。',
'刻①85A41a以毛线释线，①66A42a另有细面。1.85.141与1.85.242韵类87平声相同，首件均为𘥖。末六码见于两个乙切同上𗵃的字，李拟都作wa1。取w配rjar1去r所余，得wjar1。',
'两个供声字写法相套，𗗾去𘡖即𘎧。末段须拆开𘦳。三宅拟var3和rar4的末数不同，不作四栏合读。'),
('𗏛','文、昏同切下','𗛮𗹋','取伏末CCQACCQB，接昏倒数第四至第二码AMC。',
'刻①20B51b以文令释族姓。文、伏《合编》A04.031、A05.023乙切同上𘃝。文、昏《文海》1.20.251、272同下𘄹。伏末含整件𘣦，前一件去首画后合文的异写F10F5所列𘡃𘣦。李拟wə̱1、xwẽ1，文作wẽ1。',
'昏的AMC须从𘦜内截。xwẽ1的w如何归属影响拼读。若只比前八码，𗦠也合，却不给整件𘣦。'),
('𗫱','危字条与同切上','𘍫𗳅','取𘍫中CCCCQ，接𗳅首GBB。按七画本前段改取CCCQ。',
'《文海》1.32.211与1.14.221同切上𗯴。刻①32B11b首列𗲐𗳅，词8277又作𗫱𗳅。危字在两种写法中居后，故取其首三画。前段取同上字的𘦬省D，四栏声母同为kh。',
'N4522第344页L3091为七画，词表为八画。两码虽都能取，必须分别省一画和两画。后一个危字的𘢼也要再少一竖。'),
('𗹅','喉塞条取声','𘔯𗙏','取迎接字第二至第六码AEABE，接声音字末DCAMAAA。',
'《同音》丁27A23背隐说喉塞浊音出，明见𗙏。《合编》A10.161、A11.062乙切同上𘔻，李拟khjiw2、khju̱1，四栏声母同为kh。共享乙上而含AEABE的咬、欠二字李拟都作kie̱j1。',
'迎接字的𘧯必须内截，咬、欠也须从𘨰内截。喉口义上咬、欠反有可取处。上轮声音、塞二字都须经琴字。'),
('𗺢','办字分取声韵','𗻈𗗈','取稊字首CCBEA，接读字末BFAAA。',
'刻①55B72a列做办兼人名。《文海》1.55.272与1.05.142同上𗈽。稊字四栏皆pu1。1.56.162读字与办同韵类51平声，前三栏do1，末栏ndo1，取o1皆合po1。',
'读字末段从𘫦中截出，不能当作与办字𘣸本来同件。这里只能说按两端可拼，释文未说取稊或读。'),
('𘚍','山名与两个高字','𗛉𘚄 𗛉𗠒','取擒字首ABBBCCCQ，接高字末BAFAA。两式只换供韵字。',
'刻①38B42a以祁嵬山释祁。《文海》1.38.242、1.47.222同上𗯴。1.38.221、1.37.251两字均有高义，都以𘣵收笔，与祁同韵类31平声。接擒字之声，四栏依次得khjɨ1、khjɨ1、khy4、khɪ1。',
'祁字首为一件，擒字为两件。山高合于常情，尚不能据此把地名解释成高。两字的切下又同为𘂆，只算同一路。'),
('𘛬','棱的异写与两条义证','𘖎𗳿 𘖎𘖻','据F0479取短字首件𘨚，接坡字或三棱镞字末件𘣂。',
'WHYJ 4351所见异写分作𘨚𘣂。《合编》A03.034、A05.052乙切同上𗵃。词9638𗳿𘛬写险梁。刻①26A62a以有三棱释三棱镞，𘖻与棱字共尾。两例的末件相同。',
'通行形首件𘩿多一C。坡字前后件相同，取其末只为标明位置。三棱镞条也容许反向理解。两条都不能据以解释嵬字的地名读法。'),
]

NOTES = """𗁺 同音察字𗵱可给前五码，后段若须同一来源的切下字或同条释字，则三种旧读皆无所据。𗱙可取的𘢸不宜再算成另一条末段证据。
𗂌 静字与本字后三件等码，末件有别。词伴只借一竖，本次两段下限都超过一画，因此此案须另看字形，不能因表内无例便断为不可能。
𗍪 异写把𘣑拆成𘠊𘡃，给出新切口。首件未变，亲近词的前字又不能同时供给拆出的两件。分写并没有增添一个可识别的取音字。
𗏛 伏、厌、拥有三字都能取前八码。优先伏在保全𘣦，所取𘡃仍是异写。昏字与文同韵类、同《文海》切下，不能据此倒推姓氏与昏暮的义联。
𗐮 奶条所说乳头，可从𗟉取整段，也可取后半，另接𘛝首三码。后案仍经前案的同一乳头字，未脱旧环。
𗒏 依李号订正后，首两件为DCA、EAN。把EAN连同KBOEAA一并留作韵段，再取同切上的前段，不能满足本次前段至少五码之限。
𗕠 若从导字取后十一码，前段只余EA。若从同义歌、首来定前五画，则不见可以同时解释其余各画的切下字。
𗘾 树瘤字两切与海螺全同，四拟皆同。但它只能给腹中ABB，须从根或坚取AABBGA，越过首件两画。下位检出树瘤，实际连两个上字也相同。
𗙨 同词惊吓的首件可立。若并下一竖为五码，已越过吓字首件，原切下字的𘤳也不因此变成𘨝。
𗙬 异写末件改作𘢁，滤字仍是唯一另含首件者。由旧形反推束与慧、社的关系，在异写中已无同一末件可核。
𗠻 口才与口吃的区别仍须从句义判别。若首取𘡯四画、次取𘫴，前段低于本次下限。不能拿口的通义补足第五画。
𗢎 𗢏与本字共首。CCBB、EAJC各四画，整件相接的办法不在前五后三的试验内。生处字与本字在双禁表的关系也不能替代语义证据。
𗦅 强字取前五码后，另一段从重字中截。两字都未在难做条提供可用的同位切字对。强、重相习只是汉译联想。
𗫱 七画本不入八码以上的对照，表中用词表八码本。方才可比的险字𘍩未给《文海》同位切上，故先取𘍫。词中与释条各见危，所证同一末段。
𗬄 F系异写既有只变末件的，也有首尾同时改换的。居中𘡝反而不动。对重言而论，最需要释明的是这段不变的LDD。
𗬱 正字连取DCCCCQ多一C，改从德字末取AMC又须跳过BE。连续两段复检不容在段内第二次省画，故仍保留心正之义而不列式。
𗱓 智与焦糊能给GABB，在与嬉戏能给CCQJC。允许腹中截取才有这四种声韵拼法，固定两端后不能维持原选。
𗴆 秫罨词中首件HBBB占四画。扩到五码须把次件起笔也给前段。旧式尚无材料把这一增画归入前字。
𗹅 丁本明列𗙏而没有𘔯。以喉口求义会先想到咬，以乙上和送气求音则先得迎接。只列后一解，前一解留作反证。
𗺢 较蒡字，稊字与办字不止李拟同声，更同《文海》切上。读字与办字共韵，形证仍只到末五码，故须将两项区别开。
𗻠 节字可给首，繁荣字可给末。以前只按李拟ji1相同，今限同韵类同调，繁荣字因归别韵退出。蒺藜的药名也不能改定这一分韵。
𗻿 若以同词𗗷供尾，余段的绚丽字并未给同来源同位置的切上或切下。合禁关系提出了选择，却不能替代这个条件。
𗼼 口字𗽭合前六码，尾字𘋚可给最后ABFC。两者合形，后字韵类1而库字韵类4。不能只凭李拟同收u2认定供韵。
𘂷 与羌、曲相校，只取乙切上可立共同末件。首DCCCQ仍不得同位切下，故未因放松到只需一组反切便补齐。
𘂼 取贮藏和光明两字的长段，须先让二者共用GABB。若限定不重叠，只能把四画拨给一边，另一边已失长段依据。
𘅿 七画低于试验下限。若按整件截在五画后，只剩HH两画。它在火、陶等义字中常见，孤立两笔不足认作哺字的余音。
𘈀 两个乙上字形相套，所以两式不能充两次旁证。另一候选𗼤按李号核得末为EAAAMC，未取词表的CCQAMC。
𘈻 昔、业、何时等共首字各有其义，末段EABF亦可另得。若要求两端分别对应原切同位字或同条字，配胎一例不足判其来源。
𘋙 急言末件和语类字相通。若设首件标急，须有本字以外兼标急、又有合适读音的同件字。获得一词尚不能证这一点。
𘏤 《文海》1.92.121、122勒与四同切、四拟同。后者只可给末CCCQB五画，首字须额外出A。取、弈、屋皆能给前七码而李拟同起l，未能三选一。
𘐮 按李号把娥字还原为DCGQQCCCQDCJCMC，便失去原表误系的桀字全码。以娥的同乙上配哭的同乙下，所成是错列造成的假合。
𘔱 马口条中测量字可出CCQCCCQ，仍须拿倒序词伴𗳕补GBOE。测量字没有给这一取法补上同位声韵关系。
𘕏 听与眺分取虽能合全形，次字𘕤无这两个整件。两种切法里的上、下字与听眺两字也未给成对选择。
𘚍 擒、祁同切上。高义二字以BAFAA收尾，均保有末件。往昔字也命中，却须把首字取到第九画，末段只余AFAA。
𘛘 疑惑与扩展在李拟中有同一紧元音。按全韵含调取，首件独有的疑惑因平上不同被排除。伸展之义也未给末件留下唯一选择。
𘛬 异写首件可由短字完整给出。通行形与短只紧合前六码，若按码列从三棱镞补后六码，切口落在棱的首件内。两法不可混计。
𘜰 词伴可给九画长首，末段AAE之外尚须取B。若把B也给词伴，则只留三画可任取。长首复现并未限定短尾应当从哪里来。"""

def controls(z,r,l,w,e,ti,T,W):
    # 同一位置的切字先建索引。兼见文海、合编时不因重见而累加。
    cue=defaultdict(set)
    for x in z:
        for a in r[x]:
            for i in (27,35,37):
                if a[i] in z and a[i+1] in z and len({a[i],a[i+1],x})==3:
                    cue[i,a[i]].add(x)
                    cue[i+1,a[i+1]].add(x)
    def related(x,i):
        return {y for a in r[x] for y in cue[i,a[i]] if x in cue[i,a[i]] and y!=x}
    words=defaultdict(set)
    refs=defaultdict(set)
    for row in w:
        s=row['word']
        if len(s)==2 and s[0]!=s[1] and all(c in z for c in s):
            words[s[0]].add(s[1])
            words[s[1]].add(s[0])
    for row in e.values():
        s=row['text']
        if ('文海' in row['work'] or '同音' in row['work']) and len(s)<=64:
            chars={c for c in s if c in z} - set('𗫂𘃞𘘥𘟂𘃡𗗙𘈑𗤳𗇋𘏚𗼚𗦻𘓐')
            for c in chars:
                refs[c].update(chars-{c})
    U={x for x in z if len(W[x])>=8}
    groups=defaultdict(set)
    for x in U:
        key=ti[x].get('韵类'),ti[x].get('声调')
        if all(key):groups[key].add(x)
    hit=defaultdict(set)
    eligible=defaultdict(set)
    findings=set()
    for x in U:
        up=[related(x,i) for i in (27,35,37)]
        down=[related(x,i) for i in (28,36,38)]
        def test(label,A,B,pos=False):
            if not A or not B or len(A|B)<2:return
            eligible[label].add(x)
            s=W[x]
            for i in range(5,len(s)-2):
                f,g=s[:i],s[i:]
                left={y for y in A if (W[y].startswith(f) if pos else f in W[y])}
                if not left:continue
                right={y for y in B if (W[y].endswith(g) if pos else g in W[y])}
                if not right or len(left|right)<2:continue
                hit[label].add(x)
                if x in T:
                    for y in left:
                        for v in right-{y}:
                            findings.add((x,label,f,g,y,v))
        for a,N in enumerate(('海','甲','乙')):
            for b,M in enumerate(('海','甲','乙')):
                test(N+'上'+M+'下',up[a],down[b])
                test(N+'下'+M+'上',down[a],up[b])
        tops=set.union(*up)
        lows=set.union(*down)
        rh=groups[ti[x].get('韵类'),ti[x].get('声调')]-{x}
        test('前声后韵限两端',tops,rh,True)
        test('前韵后声限两端',rh,tops,True)
        for name,dct in [('词伴',words),('同条',refs)]:
            test('同位上字与'+name,tops,dct[x])
            test('同位下字与'+name,lows,dct[x])
            test('同位上字与'+name+'限两端',tops,dct[x],True)
    return [(k,len(u),len(hit[k]),len(u&set(T)),len(hit[k]&set(T)),''.join(sorted(hit[k]&set(T))))
            for k,u in sorted(eligible.items())], sorted(findings)


def study(path,save):
    z,r,l,w,e=inputs(path)
    ti={u['字']:u for u in json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']}
    raw={u[0]:u[7] for u in json.load(gzip.open(path/'entries.json.gz'))['rows']}
    T={u['字']:u for u in read('thirteenth') if u['级别']=='待证' and u['分组']=='余'}
    W={x:ti.get(x,{}).get('N4522笔画码') or '' for x in z}
    # 三条误系的对照与两个误系目标按N4522李号核读，危字两种笔数并存。
    for x,lf,page,code in [
        ('𗒏','L6055',170,'DCAEANKBOEAA'),('𘐮','L6065',592,'DCGCCQABBKBOEAA'),
        ('𘝴','L6064',681,'DCGQQCCCQDCJCMC'),('𗼤','L2340',458,'CCCQBABEAAAMC'),
        ('𘋚','L5201',557,'DCABEAABRABFC')]:
        assert ti[x]['LFW']==lf and W[x]!=code,(x,page)
        W[x]=code
    db,_=variants(path/'few11var.html',z)
    assert '𘨚𘣂' in db['𘛬'] and '𘡃𘣦𘠴' in db['𗏛']
    assert z['𘖎'][0]=='𘨚' and z['𗳿'][-1]==z['𘖻'][-1]=='𘣂'
    assert W['𘍫'][2:6]+W['𗳅'][:3]=='CCCQGBB'
    assert W['𗗾'].endswith(W['𘎧']) and W['𘛬'][:6]==W['𘖎'][:6]
    for i,t in {9638:'𗳿𘛬',8277:'𗫱𗳅',2912:'𗏛𗯦',4341:'𗗚𗘾'}.items():
        assert w[i-1]['word']==t,(i,t)
    for loc,t in [
        ('文海刻①20B51b','𗏛𗯦'),('文海刻①32B11b','𗲐𗳅'),('同音丁27A23背隐','𗹅𗍂𘏦𗙏'),
        ('文海刻①55B72a','𗺢𗓞'),('文海刻①85A41a','𘁀𘈀'),('文海刻①66A42a','𗗞𘈀'),
        ('文海刻①38B42a','𘚍𘛬𘑗'),('文海刻①26A62a','𘖻𗫂𗮆𘖼𘕕𘛬')]:
        assert any(a['location']==loc and t in a['text'] for a in e.values()),loc
    for x,y,i,h in [('𗏛','𗛮',37,'𘃝'),('𗏛','𗹋',28,'𘄹'),('𗫱','𘍫',27,'𗯴'),
                    ('𗹅','𘔯',37,'𘔻'),('𗺢','𗻈',27,'𗈽'),('𘛬','𘖎',37,'𗵃'),
                    ('𘈀','𘎧',37,'𗵃'),('𘈀','𗗾',37,'𗵃'),('𘚍','𗛉',27,'𗯴')]:
        assert all(any(a[i]==h for a in r[c]) for c in (x,y)),(x,y,h)
    for x,y,v,n in [('𗺢','𗻈','𗗈',1),('𘚍','𗛉','𘚄',2),('𘚍','𗛉','𗠒',2)]:
        for i in [0,1,3,4]:
            omit=2 if v=='𗠒' and i==4 or v=='𗗈' and i==4 else 1
            assert raw[x][i]==raw[y][i][:n]+raw[v][i][omit:],(x,i)
    tests,hits=controls(z,r,l,w,e,ti,T,W)
    notes=dict(line.split(' ',1) for line in NOTES.splitlines())
    assert set(notes)==set(T) and len(T)==37
    parsed={x:[] for x in T}
    for x,label,a,b,y,v in hits:
        parsed[x].append((label,y+v,a,b))
    pairs={'𗏛':('CCQACCQB','AMC'),'𗫱':('CCCCQ','GBB'),'𗹅':('AEABE','DCAMAAA'),
           '𗺢':('CCBEA','BFAAA'),'𘈀':('KDCCQ','CCQAMC'),'𘚍':('ABBBCCCQ','BAFAA')}
    cases=[]
    for x,why,donors,op,evidence,limit in CASES:
        for g in donors.split():
            y,v=g
            if x=='𘛬':
                assert y=='𘖎' and z[y][0]+z[v][-1] in db[x]
            else:
                a,b=pairs[x]
                assert a+b==W[x] and a in W[y] and b in W[v],g
                assert any(g==u and (a,b)==(i,j) for _,u,i,j in parsed[x]),(x,g)
        cases.append((x,why,donors,op,evidence,limit,'宽取'))
    assert len(cases)==7 and sum(len(v[2].split()) for v in cases)==10
    rows=[]
    for x in sorted(T):
        cuts=['／'.join(a[i]+a[i+1] if a[i] in z and a[i+1] in z else '—'
                     for i in (27,35,37)) for a in r[x]]
        rows.append((x,z[x],' '.join(sorted(db[x]-{z[x]})),W[x],' '.join(cuts),
                     ' '.join(sorted({u for _,u,_,_ in parsed[x]})),notes[x]))
    check('lex14_cases','字 途径 供字 取法 依据 限制 级别',sorted(cases),save)
    check('lex14_notes','字 构件序 异写 试验码 海甲乙各切 同位试配 考按',rows,save)
    check('lex14_test','条件 可检 合形 余组可检 余组合形 余组合形字',tests,save)
    check('lex14_matches','字 条件 前码 后码 前供 后供',hits,save)
    print('lex14',len(rows),len(cases),len(hits))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    args=ap.parse_args()
    study(args.inputs,args.write)
