"""Word partners and direct phonetic controls for the remaining thirty graphs.

In the N4522 codes we apply the five local corrections in lex14 and restore
the final stroke of seven truncated 21-stroke strings. The original columns
are not overwritten. Numbers of word entries start at 1. References and
judgements in CASES and NOTES are editorial. Counts are exploratory, not
likelihoods. Matching groups are not independent.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from extend import read
from few import variants
from revisit import inputs
from seventh import check
from contrary12 import sources

# Graph, page in N4522, complete stroke string.
TRUNCATED=[
('𗃏',70,'BDCGABBBCCCQAABDCGCCQ'),('𗢦',282,'CCBBDCGABBBKDBOEAAAMC'),
('𗭣',356,'DABEEACCQABBBAGABCCCQ'),('𗲽',393,'GABBBDCGABBBCCQAABCCQ'),
('𘔉',615,'ABGQBEAGABBBADCBBEABF'),('𘟎',691,'ABGQBEAABBBGABBABFAAC'),
('𘟒',692,'DCACCQABBBAGABBABFAAC')]

def controls(z,r,sound,w,T,W):
    U=set(z)
    def cuts(x):
        return {(a[i],a[i+1]) for a in r[x] for i in (27,35,37)
                if a[i] in U and a[i+1] in U and len({a[i],a[i+1],x})==3}
    words=defaultdict(set)
    hom=defaultdict(set)
    for x in U:
        if len(sound.get(x,()))==4 and all(v and '?' not in v for v in sound[x]):
            hom[tuple(sound[x])].add(x)
    for row in w:
        t=row['word']
        if len(t)==2 and t[0]!=t[1] and set(t)<=U:
            words[t[0]].add(t[1])
            words[t[1]].add(t[0])
    eligible=defaultdict(set)
    hits=defaultdict(set)
    found=set()
    def match(k,x,y,v,u,a,b,c,detail=''):
        hits[k].add(x)
        if x in T:found.add((x,k,y,v,u,a,b,c,detail))
    # A co-word constituent supplies a continuous outer segment. The
    # opposite end occurs in a four-column homophone after deleting
    # 1--4 interior strokes, with at least 3 left and 3 right of the gap.
    # Report all equivalent alignments and keep continuous matches apart.
    for x in U:
        s=W[x]
        homs=hom.get(tuple(sound.get(x,())),set())-{x}
        for y in words[x]:
            t=W[y]
            if not t:continue
            for v in homs-{y}:
                q=W[v]
                if not q:continue
                if min(len(s)-6,len(t))>=4 and len(q)>=7:
                    eligible['省腹'].add(x)
                    for i in range(4,len(s)-5):
                        for a,b,k in [(s[:i],s[i:],'前'),(s[-i:],s[:-i],'后')]:
                            if a not in t or b in q:continue
                            for j in range(3,len(b)-2):
                                pre,suf=b[:j],b[j:]
                                for start in range(len(q)-len(b)):
                                    if not q.startswith(pre,start):continue
                                    for n in range(1,5):
                                        if q.startswith(suf,start+j+n):
                                            match('省腹',x,y,v,'',a,pre,suf,
                                                  k+'，省'+q[start+j:start+j+n])
                # Target B+GABB+AAMC+D. Each of the two donors carries
                # GABB. Two outer flanks are mandatory, no deletion allowed.
                if len(s)>=10 and len(t)>=8 and len(q)>=6:
                    eligible['嵌入'].add(x)
                    for i in range(1,len(s)-8):
                        for j in range(i+4,len(s)-4):
                            for k in range(j+4,len(s)):
                                p,h,m,tail=s[:i],s[i:j],s[j:k],s[k:]
                                if p+h+tail in q and h+m in t:
                                    match('嵌入',x,y,v,'',p+h,m,tail,'两字共'+h)
            # A co-word prefix plus upper and lower spellers. May use
            # middle strokes of upper, but lower must give a suffix.
            if not z[y].startswith(z[x][0]) or len(s)<8 or len(t)<4:continue
            for u,v in cuts(x):
                if y in (u,v) or min(len(W[u]),len(W[v]))<2:continue
                eligible['词首接上下'].add(x)
                for i in range(4,len(s)-3):
                    if not t.startswith(s[:i]):continue
                    for j in range(i+2,len(s)-1):
                        if s[i:j] in W[u] and W[v].endswith(s[j:]):
                            match('词首接上下',x,y,u,v,s[:i],s[i:j],s[j:])
    stats=[]
    for k,g in sorted(eligible.items()):
        d=hits[k]
        assert d<=g
        stats.append((k,len(g),len(d),len(g&T),len(d&T),''.join(sorted(d&T))))
    return stats,sorted(found)

CASES=[
('𗁺','笨拙两字和察字的交叠','𗵱𗱙',
 '察取相连的BGABBD，拙取首GABBAAMC。以两段共有的GABB为准，把AAMC插在D之前。',
 '《文海》1.83.131、141同切𘏊𗟶，察、笨四栏全同。词318𗁺𗱙和《同音》丁20A14背隐皆写笨拙，刻①89B62b亦连书。察给前五码已见上轮，这次把紧接的D保留，末五画遂不必另从痉挛或心静字借。',
 'D仅一笔，AAMC也须从𗱙的末件取一画。共段交叠只能解释选字和次序，未见笨字有插写的原注。'),
('𗍪','亲字分件与两切字','𘖸𗦍𘙉 𘖸𗶚𘙉',
 '据异写F10DC分作𘠭𘠊𘡃。切上取ABB，亲近二字各可取AA，切下取末CCQ。',
 '《文海》1.52.173切𘖸𘙉。刻①52A73a释亲、丁32B26及善31A11背隐都连用𗦍𗶚。词7153、10174两序均译亲近。两字都有AAB，𗦍的𘠨恰为此三画。异写表据《夏汉字典》2008年第4029号另列三件。',
 '切上只能从𘨝内取，切下从𘢌中截。AA是短横，联系到亲近二字仍须省B。三处书证共用一词，两案也只差中间两画。'),
('𗙨','惊吓与同音字省腹','𗘽𗲽',
 '取吓首𘡢。𗲽去首𘢸，所余BDCGABBB、CCQ、AABCCQ三段省中，接在𘡢后。',
 '词4666𗙨𗘽，丁20B44背隐以音使惧释惊吓。𗙨切下𗙧也以𘡢起。N4522第393页L1109末有Q，词表只录至第二十画。补足后可用同音的𗲽取全字余部。《文海》1.79.222、232四栏同读。𗃎、𗔹亦共𘠁𘫲，省去同段可得同形。',
 '𗲽与急字反切上下都不同。𗃎、𗔹和𗲽的克氏栏有别，不另作同音三证。省掉的CCQ在𘫲内部，尚未见这个位置的异写。'),
('𗙬','束丘的丘字与切下','𗴼𗨇 𗵞𗨇',
 '按F003C异写𘡣𘢁，前AABB取丘或粮食开头，后BFAA取切下𗨇之末。',
 '词4672𗙬𗴼为番姓。异写表引Clauson第0524号。两件的笔码可校滤𘟇、𗸕、𘗪。丘字首五画与粮食相同，内有BFAA。《文海》1.62.271、263束与粮食同切𗪘𗨇，四栏俱同。切下字本身也以BFAA结束。',
 '两供首字均须从𘣍去末B。通行形末件𘣺比异写多一A。若只据粮食与丘字的头几画，也能拼出相同片段，不能拿番姓当作粮食义。'),
('𗢎','横死与尸、践两切字','𗢏𗏨𘏺',
 '取死字首件𘢉，接切上尸字中EA、切下践字末JC，合末件𘢵。',
 '词5858𗢎𗢏，刻③20B41a在死字条连书，刻①77A32b又以𗢎释凶。《文海》1.83.272本字切𗏨𘏺。三栏取ɣ、ɣ、gh配ar1，克氏取ꞏ配ạ1，四栏全合。尸字另与死义相应。',
 '切上切下各给两笔，EA尤常见；四栏读音同据反切，不可重复计证。序列能接合，尚不能证明𘢵原分为这两段。'),
('𗻠','草名与荑字省中','𗻱𗟑',
 '从同词上字取𘤃，另从𗟑末三件𘢸𘢤𘢱省中件。所余GABB、EABF正合下字的𘫴。',
 '词10993𗻱𗻠草名。刻①18A11b释荑树皮、芜荑，词5010𗜨𗟑芜荑。《文海》1.18.111、112同切𘘥𘎫，四栏俱同。加一首件𘡩于同音𗫔，正得𗟑；省中时两者皆可供形。选𗟑取其植物义。',
 '𗫔末三件完全相同，不能凭形音二项排除它。𘢸𘢱合于𘫴的笔序，通行分件仍作一件，草名与树名不一定指同一物。'),
('𘋙','获得同义词与语字','𗟧𘒣',
 '𗟧的两件分作ABEA、DCABFA，先取后件前三码DCA，回取前件末三码BEA。再接语字首件𘧌。',
 '《合编》A23.141、151甲切同𗞵𗧥，乙切同𘚶𘊝，𗟧和𘋙四栏同音。词5412𗟧𗵗、2473𗍛𘋙均译获得。丁29A62背隐释急速语集得，明见𘒣。末字获𗐗与𗍛又同有CCQGBAAB。两个词的译名、急言义和两切可同时交代。',
 '𗟧须倒取两段且均只三笔。词表所译获得与背隐的急言应分辨是否同一词义，不能由语字直推获得义。')]

NOTES="""𗁺 两条线索可在GABB所在位置接起。察字原有BGABBD，词伴从GABB起取到AAMC。若不许两来源交叠，仍缺D的出处。
𗂌 联系刚强二字，𗃎可给首竖，静字足给其余笔码。但𗕓末件作𘥌，𗂌作𘥍，二者虽都编为GBEAA，并非两字同音加竖。
𗍪 不从整字的长段求同音，改从原反切的两个字分别取首尾。只有采三件分法，中间的两横才有单列的理由。
𗐮 就词5336可由乳头首字𗟉省前两件。旧谱另作禁字检验却要先有丸才能取𗟉。两字四栏又都不同，尚无同音母字能独立引出这一步。
𗒏 鄂、乐的两条切上都是𗥊。在全表同有KBOEAA的𘂷、𘐮中，只有桀字乙上也作𗥊。二字的甲下、乙下均异，不能说长尾同形就是同韵。
𗕠 一首、一首歌能给两个词伴。均未与四栏同音字合成一处省腹的候选。只留前两画找另一供字不能排除常见EA的偶合。
𗘾 与螺同音的树瘤𗝻确可从同音绳索𗋢加𘡩写出。前一对共音，后一对兼有全形递增，不能由树瘤的ABB把螺也并入这个字族。
𗙨 旧码止于AABCC。补末Q后，𗲽与𗙨两端分别可留八码、六码，中间只须去CCQ。𗘽的旧案另能由𗙏𗰻推出，取吓字不必先用急字。
𗙬 通行形分在AABB后。若沿旧码把第五画也拨给丘，再从两切字各取两笔，只得FA、AA，切口已越界。取Clauson异写可改以完整的BFAA作尾。
𗠻 滞、捷义的𗠂可与本字成词，丁20B51解释为语言无碍。与草名𗻠同末虽能找到GABB、EABF合为𘫴的形例，两字并不同音，不能借草名的同音字作口吃的声源。
𗢎 噎字𗙉虽同切同音，只与腹中BBEA相合。改从尸与践各借两画，可以保留词伴𗢏的整个首件。
𗦅 四栏同音的游戏𘗖和本字同切上、下。共有CCCQ四画，还解释不了难做义。把这一段单列后，做字未给足其余笔画。
𗬄 词8358是叠字，无法提供另一字头。即使两处同写，LDD也只得一例。刻①24B841a没有给出与此三笔相合的独立供字。
𗬱 同音的聚集𘒞可供内部CCCQA。正直𗊞取DCCCCQ则多一C，德𗣼尾又为ABEMC。省一处仍无法兼合首尾两端。
𗱓 《立》⑤35A5b、15b末字𘘣的整串GABBCCQJC正与亲近同码。前者𘨶𘠡，后者𘢸𘡃𘠡。两处同文，末字作说，与亲近的声韵均异。同码不足据为异写。
𗴆 将本字与𘖴比较，后十画BBBEAAABMC全同。前面H一笔不能从同词的罨字认定，两字声母、韵类亦待分释。
𗻠 笔码允许省BDCB或DCBB，两式各得同一串。以后者恰为𘢤整件，取此一式。伊与荑的同部不能再计作两条独立的省形书证。
𗻿 与闹字𗗷同有末件𘦲。新𗃈等虽与本字四栏同音，反查首段CCCCQB未得两侧各留三码的省腹式。不可删成一竖充作同音依据。
𗼼 库莫奚三字不能拆作二字词伴。试以豺狼𗛘同音取末件CCCCQ，比本字前段CCCQ多一C。以本字地名、族名两用未足决定末件来自何字。
𘂷 𗒏、𘐮、𘂷三个字都以𘧓结尾，且《合编》同在A13。𘂷两切上皆异于前两字。三字龚、克栏均不全，此处不按四栏异音处理。
𘂼 反查切上𗂢、切下𘟌，均不能从中留出中间的GABB。与同音檀、栗色、毛髮等共ABBB，只沾中间短段，取不到首尾。
𘅿 总长七画。未达到本次三种较长笔段的检验下限，哺、谋两译不能代为填入缺少的二字词伴。
𘈻 夭折𗰮虽同音同切，只可给AEAB，中段跨越本字分界。词7443的配字还不能由同一处同时补起、讫两端。
𘋙 丁29A62末字𗐗开头八码也见于本条上字𗍛的长尾。用同切的另一个得字解释下字，所需的中间手续较多，留下作为可查的一说。
𘏤 同切的四𗥃省第六码B即为另一勒字𗤆，再把开头C换作DCG恰成本字。𗤆与本字同记番姓而韵调有别。妹字未给DCG，改从𘦳立论又不知取哪一字。
𘐮 桀与同切上字合查，前段DCGCCQ与末段KBOEAA之外还多ABB。若只据同声与鄂字交替，仍不能排定先加哪一件。
𘔱 𗍜与本字同切𗢪𗕚。截中段CCQCQCCQ省一Q，可接歪斜词伴𗳕首GBOE。但𗳕旧取𘔱𘔷。词9522马口和16088歪斜两序俱存，新增的同音字只供首段，未能独立解开末段的循环。
𘕏 词伴𘕤开头DCABEA与本字DCABABEA相差AB。末四画BBAE未能从同条寻僧等处与两切字连取。只换首形还不可推定末段。
𘛘 词伴𘙺和同音字并用，未能以一处省腹合出全形。李拟同一紧元音，仍须核声调和词义。
𘜰 与𘜱同首𘪟，若连下一竖取满十画，粪𘀋的AABE去B可给余下AAE，且两切相同。但这样只在一笔后续接，切口又拆开本字末件𘡵。此例专作短段对照。"""

def study(path,save):
    z,r,l,w,e=inputs(path)
    sound,_=sources(path)
    ti={u['字']:u for u in json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']}
    T={u['字'] for u in read('fourteenth') if u['级别']=='待证' and u['分组']=='余'}
    W={x:ti.get(x,{}).get('N4522笔画码') or '' for x in z}
    for x,lf,page,code in [
        ('𗒏','L6055',170,'DCAEANKBOEAA'),('𘐮','L6065',592,'DCGCCQABBKBOEAA'),
        ('𘝴','L6064',681,'DCGQQCCCQDCJCMC'),('𗼤','L2340',458,'CCCQBABEAAAMC'),
        ('𘋚','L5201',557,'DCABEAABRABFC')]:
        assert ti[x]['LFW']==lf and W[x]!=code,(x,page)
        W[x]=code
    corrected=[]
    for x,page,code in TRUNCATED:
        assert len(code)==ti[x]['笔画']==21 and W[x]==code[:-1]
        corrected.append((x,ti[x]['LFW'],page,W[x],code[-1],code))
        W[x]=code
    db,_=variants(path/'few11var.html',z)
    stats,found=controls(z,r,sound,w,T,W)
    assert {'𘠭𘠊𘡃'}<=db['𗍪'] and '𘡣𘢁' in db['𗙬']
    for n,t in {318:'𗁺𗱙',7153:'𗦍𗶚',10174:'𗶚𗦍',4666:'𗙨𗘽',4672:'𗙬𗴼',5858:'𗢎𗢏',
                10993:'𗻱𗻠',5010:'𗜨𗟑',5412:'𗟧𗵗',2473:'𗍛𘋙',9522:'𗳕𘔱',16088:'𘔱𗳕'}.items():
        assert w[n-1]['word']==t,n
    for loc,t in [
        ('文海刻①89B62b','𗁺𗱙'),('同音丁20A14背隐','𗁺𗱙'),('文海刻①52A73a','𗦍𗶚'),
        ('同音丁32B26背隐','𗦍𗶚'),('同音善31A11背隐','𗦍𗶚'),('同音丁20B44背隐','𗙨𗘽'),
        ('文海刻③20B41a','𗢎𗢏'),('文海刻①77A32b','𗢎'),('文海刻①18A11b','𗜨𗟑'),
        ('同音丁29A62背隐','𗍛𘋙𗟜𗰒𘒣𗌾𗐗'),('立⑤35A5b','𗱓𗦝𘘣'),('立⑤35A15b','𗱓𗦝𘘣')]:
        assert any(a['location'].replace(' ','')==loc and t in a['text'] for a in e.values()),loc
    for group,i,cut in [('𗁺𗵱',27,'𘏊𗟶'),('𗍪',27,'𘖸𘙉'),('𗙬𗵞',27,'𗪘𗨇'),('𗢎',27,'𗏨𘏺'),
                        ('𗻠𗟑𗫔',27,'𘘥𘎫'),('𘋙𗟧',35,'𗞵𗧥'),('𘋙𗟧',37,'𘚶𘊝'),
                        ('𘔱𗍜',27,'𗢪𗕚'),('𗙨',27,'𗋿𗙧')]:
        assert all(any(a[i]+a[i+1]==cut for a in r[x]) for x in group),(group,cut)
    for x,y in ['𗁺𗵱','𗙨𗲽','𗙬𗵞','𗻠𗟑','𗻠𗫔','𘋙𗟧','𘔱𗍜','𗢎𗙉','𗦅𘗖','𘜰𘀋']:
        assert all(sound[x]) and sound[x]==sound[y],(x,y)
    for i,k in enumerate([1,1,2,1]):
        assert sound['𗢎'][i]==sound['𗏨'][i][:k]+sound['𘏺'][i][1:]
    assert 'BGABBD' in W['𗵱'] and W['𗱙'][:8]=='GABBAAMC'
    assert 'B'+W['𗱙'][:8]+'D'==W['𗁺']
    assert all('AAB' in W[y]for y in '𗦍𗶚')
    assert W['𘖸'][3:6]+'AA'+W['𘙉'][-3:]==W['𗍪']
    assert W['𗲽'][4:]==W['𗃎']==W['𗔹'][3:] and W['𗲽'][12:15]=='CCQ'
    assert W['𗘽'][:4]+W['𗲽'][4:12]+W['𗲽'][15:]==W['𗙨']
    assert z['𗘽'][0]==z['𗙧'][0]==z['𗙨'][0]
    assert W['𗸕'][1:]==W['𘗪'][3:]==W['𗨇'][-4:]=='BFAA'
    assert all(W[y][:4]+W['𗨇'][-4:]+'A'==W['𗙬'] for y in '𗵞𗴼𘟇')
    assert W['𗢏'][:4]+W['𗏨'][5:7]+W['𘏺'][-2:]==W['𗢎']
    assert z['𗟑']=='𘡩'+z['𗫔'] and z['𗟑'][-3:]=='𘢸𘢤𘢱'
    assert W['𗟑'][-8:-4]=='DCBB' and W['𗻱'][:5]+W['𗟑'][-12:-8]+W['𗟑'][-4:]==W['𗻠']
    assert W['𗟧'][4:7]+W['𗟧'][1:4]+W['𘒣'][:6]==W['𘋙']
    assert W['𗍛'][-8:]==W['𗐗'][:8]=='CCQGBAAB'
    assert W['𗥃'][:5]+W['𗥃'][6:]==W['𗤆'] and 'DCG'+W['𗤆'][1:]==W['𘏤']
    assert W['𗱓']==W['𘘣'] and z['𗝻']=='𘡩'+z['𗋢']
    notes=dict(s.split(' ',1)for s in NOTES.splitlines())
    rows=[]
    for x in sorted(T):
        cuts=['／'.join(a[i]+a[i+1] if a[i] in z and a[i+1] in z else '—'
                       for i in (27,35,37))for a in r[x]]
        test=' '.join(sorted({t[1] for t in found if t[0]==x}))
        rows.append((x,z[x],' '.join(sorted(db[x]-{z[x]})),W[x],' '.join(cuts),test,notes[x]))
    cases=[(*k,'宽取') for k in CASES]
    assert len(T)==30 and T==notes.keys() and len(cases)==len({x[0]for x in cases})==7
    assert all(k[0] in T and all(set(u)<=z.keys() and k[0]not in u for u in k[2].split())for k in cases)
    check('lex15_codes','字 李号 N4522页 旧码 末补 复核码',corrected,save)
    check('lex15_cases','字 途径 供字 取法 依据 限制 级别',sorted(cases),save)
    check('lex15_notes','字 构件序 异写 试验码 海甲乙各切 检出 考按',rows,save)
    check('lex15_test','条件 可检 合形 余组可检 余组合形 余组合形字',stats,save)
    check('lex15_matches','字 条件 词伴 音字或切上 切下 第一段 第二段 第三段 说明',found,save)
    print('lex15',len(rows),len(cases),len(found),stats)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    args=ap.parse_args()
    study(args.inputs,args.write)
