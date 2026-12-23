"""Sixteenth review of the 27 non-sparse cases.

Three controls consider (a) spellers and glosses separately, (b) pairs
of headwords sharing a binome, and (c) three different homophones of a
single contextual graph. Coverage is counted by target, not alignment.
Neither the tests nor the four transcriptions are independent evidence.
The selected cases and their limitations are editorial judgements.
"""
from pathlib import Path
import argparse
import json
import itertools
from collections import defaultdict
from extend import read
from lex15 import TRUNCATED
from few import variants
from revisit import inputs
from seventh import check
from contrary12 import sources


def load(folder):
    z,r,_,w,e=inputs(folder)
    sound,_=sources(folder)
    db,_=variants(folder/'few11var.html',z)
    U=set(z)
    T={u['字'] for u in read('fifteenth') if u['级别']=='待证' and u['分组']!='少'}
    ti={u['字']:u for u in json.loads((folder/'tin6.json').read_text('utf-8-sig'))['characters']}
    W={x:ti.get(x,{}).get('N4522笔画码') or '' for x in U}
    for x,page,code in TRUNCATED:
        assert W[x]==code[:-1]
        W[x]=code
    for x,code in [('𗒏','DCAEANKBOEAA'),('𘐮','DCGCCQABBKBOEAA'),('𘝴','DCGQQCCCQDCJCMC'),
                   ('𗼤','CCCQBABEAAAMC'),('𘋚','DCABEAABRABFC')]:
        W[x]=code
    assert len(T)==27
    return z,r,w,e,sound,db,T,ti,W


def spellers(r,z,x):
    return {a[i]+a[i+1] for a in r[x] for i in (27,35,37)
            if a[i] in z and a[i+1] in z and len({a[i],a[i+1],x})==3}


def controls(z,r,w,e,sound,db,T,ti,W):
    U=set(z)
    groups=defaultdict(set)
    same=defaultdict(set)
    for x in U:
        key=tuple(sound.get(x,()))
        if len(key)==4 and all(v and '?' not in v for v in key):
            for cut in spellers(r,z,x):
                groups[key,cut].add(x)
    for g in groups.values():
        for x in g:same[x].update(g-{x})
    contexts=defaultdict(set)
    heads=defaultdict(set)
    labels=defaultdict(set)
    for a in e.values():
        t=a['text']
        loc=a['location'].replace(' ','')
        if not t or not loc.startswith(('文海','同音')):continue
        for x in set(t)&U:
            contexts[x].add((loc,t))
        if loc.startswith('文海') and t[0] in U and t[1:2]=='𗫂':
            for i in range(2,len(t)-1):
                if t[i]!=t[i+1] and {t[i],t[i+1]}<=U:
                    heads[t[i:i+2]].add(t[0])
                    labels[t[0],t[i:i+2]].add(loc)

    eligible=defaultdict(set)
    found=defaultdict(set)
    matches=set()
    def hit(k,x,q,seq,where):
        found[k].add(x)
        if x in T:
            matches.add((k,x,q,' '.join(seq),where))
    keys=['乙上甲上甲下','释中三字倒取','音义同界','两条共词','同音同切三取','释中正取同界','同词两条省一笔']
    orders=defaultdict(set)
    for a in range(6):orders[a]=set()
    for x in sorted(U):
        s=W[x]
        if len(s)<9:continue
        cuts={}
        for i in range(3,len(s)-5):
            for j in range(i+3,len(s)-2):
                cuts[i,j]=(s[:i],s[i:j],s[j:])
        def fit(q):
            return {a:b for a,b in cuts.items()if all(t in W[y]for t,y in zip(b,q))}
        ph,gl={},{}
        rows=[]
        for a in r[x]:
            q=a[37]+a[35]+a[36]
            if len(q)!=3 or not set(q)<=U or len(set(q+x))!=4 or not all(W[y]for y in q):continue
            eligible[keys[0]].add(x)
            rows.append(q)
            for p,b in fit(q).items():
                hit(keys[0],x,q,b,a[33]);ph[p]=q
        for loc,t in contexts[x]:
            # '者' and '也' are deleted as gloss separators only.
            seq=t.replace('𗫂','').replace('𘃞','')
            for i in range(len(seq)-2):
                q=seq[i:i+3][::-1]
                if not set(q)<=U or len(set(q+x))!=4 or not all(W[y]for y in q):continue
                eligible[keys[1]].add(x)
                for p,b in fit(q).items():
                    hit(keys[1],x,q,b,loc);gl[p]=q
        if all(x in eligible[k] for k in keys[:2]):
            eligible[keys[2]].add(x)
            eligible[keys[5]].add(x)
            for q in rows:
                for j,d in enumerate(itertools.permutations(q)):
                    for p in gl:
                        if all(u in W[y]for y,u in zip(d,cuts[p])):
                            orders[j].add(x)
                for p in ph:
                    if any(all(u in W[y]for y,u in zip(seq[i:i+3],cuts[p]))
                           for loc,t in contexts[x] for seq in [t.replace('𗫂','').replace('𘃞','')]
                           for i in range(len(seq)-2)
                           if len(set(seq[i:i+3]+x))==4 and set(seq[i:i+3])<=U):
                        hit(keys[5],x,ph[p],cuts[p],'释中三字顺取')
            for p in ph.keys()&gl.keys():
                hit(keys[2],x,ph[p]+' '+gl[p],cuts[p],'两路切位相同')
        # A single pivot character in a local span of four positions,
        # without filtering stopwords, need not be a semantic relative.
        pivots=set()
        for loc,t in contexts[x]:
            for i,y in enumerate(t):
                if y==x:
                    pivots.update(set(t[max(0,i-4):i+5])&U-{x})
        for a in pivots:
            g={y for y in same[a]-{x} if W[y]}
            if len(g)<3:continue
            eligible[keys[4]].add(x)
            for b in cuts.values():
                p=[sorted(y for y in g if u in W[y])for u in b]
                if all(p):
                    for q in itertools.product(*p):
                        if len(set(q))==3:
                            hit(keys[4],x,''.join(q),b,a)
    for a in w:
        word=a['word']
        if len(word)!=2 or word not in heads:continue
        for x in word:
            s=W[x]
            g={y for y in heads[word]-set(word) if W[y]}
            if len(s)<6 or len(g)<2:continue
            eligible[keys[3]].add(x)
            for y,v in itertools.permutations(g,2):
                for i in range(3,len(s)-2):
                    if W[y].startswith(s[:i]) and W[v].endswith(s[i:]):
                        hit(keys[3],x,y+v,(s[:i],s[i:]),word+' '+' '.join(sorted(labels[y,word]|labels[v,word])))
    # Two dictionary entries containing the same indexed binome.
    # Input prefix must be an entire graph-component code or interior
    # substring. Input suffix is taken from the second headword after
    # skipping one internal stroke, retaining at least four strokes.
    for a in w:
        word=a['word']
        if len(word)!=2 or word not in heads:continue
        for x in word:
            s=W[x]
            if len(s)<8:continue
            g=[(y,loc,t) for y in heads[word]-set(word)for loc,t in contexts[x]
               if loc.startswith('文海')and t.startswith(y+'𗫂') and word in t and W[y]]
            for (_,loc,t),(v,ref,_) in itertools.permutations(g,2):
                if t[0]==v or len(W[v])<5:continue
                eligible[keys[6]].add(x)
                for y in set(t)&U-set(word+v):
                    if not W[y]:continue
                    for i in range(4,len(s)-3):
                        a,b=s[:i],s[i:]
                        q=W[v][-len(b)-1:]
                        if len(q)!=len(b)+1 or a not in W[y]or b in W[v]:continue
                        if any(q[:j]+q[j+1:]==b for j in range(1,len(q)-1)):
                            hit(keys[6],x,y+v,(a,b),word+' '+loc+' '+ref)
    stats=[]
    for k in keys:
        a,b=eligible[k],found[k]
        assert b<=a
        stats.append((k,len(a),len(b),len(T&a),len(T&b),''.join(sorted(T&b))))
    for j,g in sorted(orders.items()):
        a=eligible[keys[2]]
        stats.append(('切字次序'+''.join(list(itertools.permutations('123'))[j]),len(a),len(g),len(T&a),len(T&g),''.join(sorted(T&g))))
    return stats,sorted(matches),[(''.join(list(itertools.permutations('123'))[j]),''.join(sorted(g)))for j,g in sorted(orders.items())]


CASES=[
('𗐮','两条睾丸释文互补','𘇍𗯇',
 '畜字𘇍取DCAB。𗯇末五笔ABFAA去B取AFAA。',
 '刻①9A71a见𗤜𗐮，在雄畜的解释里有𘇍。刻①49A51a字头𗯇，所释又是𗤜𗐮。词6403球丸，词5336乳头。刻①52B71a乳头条的𗄼亦可给DCAB。旧谱若从乳头上字𗟉省得下字，反要先有丸。这一案不必预给𗟉。',
 '𗯇原末ABFAA与本字末件BAFAA次序不同，须跨本字分件。者字𗫂亦可给DCAB，不能据笔码选定畜。'),
('𘈻','配字以反切与释文两路三取','𗵃𗋥𘂗 𘆰𘄈𗋓',
 '甲切𗋥𘂗，乙切𗵃𗙅。乙上取BAA，甲上取EAA，甲下取EABF。释文驹、配、交三字亦按此界取。',
 '《文海》1.87.222见甲切。《合编》A04.084载两切，甲上本字在A03.032的乙上又是𗵃。刻①87B22a与丁12A42背隐同见𗋓𘄈、𘆰𘜘，交配得驹。前三字倒次取笔，三段与切字所得逐段相同。𗋓、𘄈又共有EABFDABE。词7443作配胎。',
 'BAA、EAA常见且拆开𘥰。两书所引同一释语，不能算两次独立发现。两条反切未必曾在造字时并用。'),
('𘎜','胎字与母字同音的一组供字','𗏸𗿦𗇰',
 '从𗏸去末A取DCGBEA，𗿦取中件DCAAB，𗇰取末AMC。切口合于𘦱、𘤘、𘠴。',
 '刻③20A32a胎衣条两见𗴺母，第二处下接腹和胎。𗴺、𗏸、𗿦、𗇰在《文海》1.28.211、142、121、131皆切𗓁𗫂，四栏同音。三字中𗿦又释雌。词2755胎盘。原条的𘊂本身亦能供末件。',
 '四栏所合为母的音。胎与母不同音。末两段在母的同音同切字中分别有两字、三字可取。首段和末段均非按供字原件取。'),
('𘏤','妹勒两字各求同音字','𗒾𗶣𗥃',
 '𗒾取内段DCG，𗶣取CCQA，𗥃取末CCCQB。后两段相接得CCQACCCQB。',
 '刻①92A121b与词10237同记妹勒。𗒾与妹字𗶣四栏同音。四𗥃与勒𘏤四栏同音且《文海》1.92.122、121同切𗮩𗍅。另一个勒字𗤆可校末件𘥩。',
 '切口分开了本字首件，𗒾、妹两段均非完整部件。𗤆与本字音不同。音字和姓氏用字的先后未定。'),
('𘔱','歪斜两释逆取和成词换位','𗀑𗦢𗳕 𗇥𗦢𗳕',
 '𗀑或𗇥取CCQ，𗦢取CCCQ，斜字𗳕取首GBOE。另可直接从𗦢取末CCQCCCQ。',
 '丁5B45背隐有𘔱𗳕𗦢𗀑。刻①27B61a去者、也后与之同处作𘔱𗳕𗦢𗇥。各取本字后面三字，倒读皆合。词9522、16088两序分别作马口、歪斜。两词字交换𘧳、𘢿。',
 '两释同用𗳕、𗦢，首段出处又可省去。前谱中𗳕曾取𘔱，故本案只给出循环内的另解，未给出两个字独立的先后。'),
('𘕏','以听和观察两字释寻','𘕎𗎤 𘕎𗆞',
 '听𘕎取首件𘨂。观察𗎤中间的𘫖去末CCQ，余AABBBBAE。眺𗆞的末件𘩁可直接给此段。',
 '词16215寻觅与《同音》善27A35背隐同用𘕤。刻①59B72a、同音」9B34背隐以𗡢𘕤寻找释𗴪𗎤观察。刻①63B61a、37B13b和词16214同见𘕎𗿁𘎓听闻见，词3565闻见的下字𘟀去尾亦同。词7145为眺望。全表另有𘨂者只听一字。',
 '听、看可以同词，未见字书明说两者构成寻。𗆞是据眺望义选的形例，未与寻直接互训。'),
('𗻿','哄闹与不闻的同音字','𗧽𗆟𗗷',
 '震字𗧽取首CCC，𗆟取CQB，闹字𗗷取末件𘦲。前六画CCCCQB中末五画CCCQB在𗆟中亦连写。',
 '刻①40A22a和丁13B37背隐皆有𗻿𗗷、𗧽以及𗅋𗓁不闻。𗆟和不、闻在《文海》1.16.172、171、211四栏同音，前二字又同切𘖑𗫔。词11014哄闹。两书在𗧽后换一字而上述三处均存。',
 '两条释文有所承袭。CCC只取𘢌前三画，CQB又截短，借不闻的同音字仅为声形试案。'),
('𘂼','天圣、上世界释语与圣谕分件','𗲘𗱕𗘕 𗲘𗧘𗘕',
 '𗲘取𘤩，𗱕或𗧘取𘢸，𗘕取𘠺。三段在供字和本字都依原件。',
 '刻①69A61b上世界、圣旨分别见𗯨、𘓺。𗲘与𗱕均同𗯨四栏之音，𗱕又同切𗥥𗟍。𘓺与𗘕四栏同音，《合编》A07.204、221两切皆同。丁16A125背隐释圣谕，另由释中字𗧘直接取中段。词12446圣谕。',
 '释文中两个字的同音字未必为释者所指。𗲘、𗯨反切不同，𗧘又是常见的义字。'),
('𗗭','奉随、无与三个随字','𗗨𗸽𗖞',
 '𗗨取首GCBAA，𗸽取AEABE省第二笔E成AABE，𗖞取整末件𘦳。',
 '旧《同音》37A46、47及新版37B68、67把𗸽和本字相邻列出，李、龚、三宅三栏相同。𗸽另有末件𘤔。刻①54B41a释随，用𗗭，又见𗣦、𗶻、𘎍，三个随字末尾都写𘤔。词6138、10275、14574均译随从。𗖞是词4406奉随的下字。',
 '𗗨的GCBAA前五画是形上所限，郎舅义未能相证。𗸽与本字克氏栏不同，且须在首件内省一笔。')]

NOTES="""𗂌 释中两条都用𗔾、𘍫释刚强。𗔾末BEAA可给首段，仍缺JC。用静𗕓接末虽可省去另一个来源，却须把𘥌和𘥍仅据同码相通。
𗃧 依赖条中有依靠处的𘟣末件与本字相同。考妾、寒、急三字，妾、寒都有𘣍，紧前的O分别取自𘠠、𘠱。以母或护释依赖均缺具体书证。
𗒏 乙下𗆉可供DCA，切上𗥊不供EAN。以末件相同合署的三个音译字互取，仍不足指认中段。
𗕠 末两件合见于引、追赶等字。量词𘖙另同末件，尚无同译一首歌的量词能相互替换。仅以末件推作量词标志会误收多字。
𗘾 首AABB和末四笔相同。切上𗪂中见AABB，海字𗗚以G起，若在海字两旁各排同一段，须重复引用𗪂且只借海一笔，未据为三取。
𗠻 口才释为语言无碍。与草名𗻠共有末件，核𗠂、口才释文和两切字，未能依三取在各段保留三笔的条件下重构首段ABGQ。
𗦅 难做的释语含𗃎。游戏𘗖与难同切而给首件，末三件中O须借别字，做字𘃡也不给足EABCMC。
𗬄 按异体的末𘡝𘡃查得栗色、色、棕、卑四字，音均不同。词8358是同字连书，重复的抄字不能供另一证。
𗬱 义字𘜐内可读CCQODC，但要从𘪑末截至𘢡中。正、德和直条未能连续给足其余CCQAMC。
𗱓 立⑤35A5b、15b的𘘣笔码与本字全同而分件异。两处都在亲近词后作说，不宜将重录算成两种异写。
𗴆 两个秫罨释条还都举幸运、运气。两词四个字和罨、税皆无H，不能用来代替𘖴前段。
𗶢 忿怒末两件相连见于𗶫穷尽。𗳆有失德、失言等词，能给首件，但未见怒与失共训之据。旧同音生气𘄸也不给此件。
𗼼 乙下𘓩有完整𘤆，库莫奚的第二字𘂯内也见CCCQD。末件𘤔尚不能由同词另两字、切字或同部地名确定。
𘂷 乙上𗫲起于CCCQ，若加D可合前件。乙下𗑃虽以D起，须单取一笔，与末件𘧓的取法也无音义上的连接。
𘅿 全字只有七码，不能参加每段三笔的三取。由哺字反用作别人反切的记录，仍不能判定末尾HH从何而来。
𘐮 汝𘏻与本字只差中间𘠬。𘀄、𗙭、𗥊、𗴐四切字却都不能给ABB。相差一件并不保证同音。
𘛘 乙上𗙻可取DCA，词伴𘙺有连续AAA。若把C算入，不能直接给出CBAAA。扩展和扩张义近亦不能解决此处。
𘜰 首件𘪟见于鞍、鞍索、鞍木等字，词伴𘜱给此件十分自然。余BAAE仍不能从同切字的原件中取，不据三笔相合补全。"""
def cases(z,r,w,e,sound,db,T,ti,W,save):
    notes=dict(x.split(' ',1)for x in NOTES.splitlines())
    for x,way,donors,how,proof,limit in CASES:
        assert x not in notes and all(len(set(t+x))==len(t)+1 and set(t)<=z.keys()for t in donors.split())
        notes[x]=how+limit
    assert set(notes)==T and len(CASES)==9
    rows=[(x,z[x],' '.join(sorted(db[x]-{z[x]})),W[x],' '.join(sorted(spellers(r,z,x))),notes[x])for x in sorted(T)]
    check('other16_cases','字 途径 供字 取法 依据 限制 级别',sorted((*a,'宽取')for a in CASES),save)
    check('other16_notes','字 构件序 异写 试验码 两切及海切 考按',rows,save)

def run(folder,save):
    A=load(folder)
    z,r,w,e,sound,db,T,ti,W=A
    stats,hits,orders=controls(*A)
    assert list(orders)==[('123','𘈻'),('132',''),('213',''),('231',''),('312','𗏱'),('321','')]
    assert stats[2][1:]==(722,1,3,1,'𘈻')
    assert len(hits)==14
    assert sum(x[0]=='同音同切三取'and x[1]=='𘎜'and x[-1]=='𗴺'for x in hits)==6
    assert ('同词两条省一笔','𗐮','𘇍𗯇','DCAB AFAA','𗤜𗐮 文海刻①9A71a 文海刻①49A51a')in hits
    for n,t in {3565:'𗓁𘟀',4406:'𗗭𗖞',5336:'𗟉𗐮',6138:'𗣦𗶻',6403:'𗤜𗐮',
                7145:'𗦊𗆞',7443:'𗧪𘈻',9522:'𗳕𘔱',10237:'𗶣𘏤',10275:'𗶻𗣦',
                11014:'𗻿𗗷',12446:'𘂼𗑾',14574:'𘎍𗶻',16088:'𘔱𗳕',16214:'𘕎𗿁𘎓',16215:'𘕏𘕤'}.items():
        assert w[n-1]['word']==t,n
    for loc,t in [
        ('文海刻①54B41a','𗗭'),('文海刻①54B41a','𘎍'),('文海刻①52B71a','𗄼'),
        ('文海刻①40A22a','𗅋𗓁'),('同音丁13B37背隐','𗅋𗓁'),('文海刻①69A61b','𗯨'),
        ('文海刻①69A61b','𘓺'),('同音丁16A125背隐','𗧘'),('文海刻①87B22a','𗋓𘄈𘃞𘆰𘜘'),
        ('同音丁12A42背隐','𗋓𘄈𘆰𘜘'),('文海刻③20A32a','𗴺𘀟𘎜'),('文海刻①92A121b','𗶣𘏤'),
        ('文海刻①27B61a','𗦢𗇥'),('同音丁5B45背隐','𘔱𗳕𗦢𗀑'),('文海刻①59B72a','𗴪𗎤𗡢𘕤'),
        ('同音」9B34背隐','𗴪𗎤𘝯𗎤𗡢𘕤'),('文海刻①63B61a','𘕎𗿁𘎓'),('文海刻①37B13b','𘕎𗿁𘎓')]:
        assert any(a['location'].replace(' ','')==loc and t in a['text'] for a in e.values()),loc
    for group,cut in [('𗏸𗿦𗇰𗴺','𗓁𗫂'),('𗥃𘏤','𗮩𗍅'),('𗆟𗅋','𘖑𗫔'),
                      ('𗱕𗯨','𗥥𗟍'),('𘓺𗘕','𗥊𗙅')]:
        assert all(cut in spellers(r,z,x) for x in group)
    assert all(r[x][0][35:39]==list("𘜭𘍶𗥊𗙅") for x in "𘓺𗘕")
    for group in ('𗏸𗿦𗇰𗴺','𗒾𗶣','𗥃𘏤','𗆟𗅋𗓁','𗲘𗱕𗯨','𘓺𗘕'):
        assert all(sound[group[0]]) and len({tuple(sound[x])for x in group})==1
    assert sound['𗸽'][:3]==sound['𗗭'][:3]and sound['𗸽']!=sound['𗗭']
    assert all(z[x][-1]=='𘤔' for x in '𗸽𗣦𗶻𘎍')
    assert W['𗗨'][:5]+W['𗸽'][0]+W['𗸽'][2:5]+W['𗖞'][-6:]==W['𗗭']
    assert W['𗧽'][:3]+'CQB'+W['𗗷'][-6:]==W['𗻿'] and 'CCCQB'in W['𗆟']
    assert W['𗒾'][3:6]+'CCQA'+W['𗥃'][-5:]==W['𘏤'] and 'CCQA'in W['𗶣']
    assert all(z['𗲘'][1]+piece+z['𗘕'][-1]==z['𘂼'] for piece in (z['𗱕'][0],z['𗧘'][1]))
    assert z['𗳕'][::-1]==z['𘔱'] and W['𗦢'][-7:]+W['𗳕'][:4]==W['𘔱']
    assert z['𘕎'][0]+z['𗆞'][-1]==z['𘕏'] and sum('𘨂'in u for u in z.values())==2
    assert W['𘕎'][:7]+W['𗎤'][3:-3]==W['𘕏'] and W['𗎤'][3:]==W['𘟀']
    assert '𘢍𘡝𘡃'in db['𗬄']
    cases(*A,save)
    check('other16_test','条件 可检 合形 余组可检 余组合形 余组合形字',stats,save)
    check('other16_matches','条件 字 供字 取段 出处或音参字',hits,save)
    check('other16_orders','切字次序 与释文同界字',orders,save)
    print('other16',len(T),len(CASES),len(hits),orders)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    args=parser.parse_args()
    run(args.inputs,args.write)
