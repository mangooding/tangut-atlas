"""Thirteenth pass, 21 difficult entries outside the least attested group.

Check readings, citations, ordered cuts and competing donors against pinned inputs.
Selection and semantic interpretation remain philological judgments.
"""
import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path

from few import variants
from revisit import inputs
from tenth import read, check
from twig12 import index


CASES = [
 ('𗝶','持握与旋转','𗜈𗝄','持取首二件𘡩𘢷，旋取中二件𘢰𘡃。',
  '词5179纽子。4918𗜈𘐗持握二字共有前段。5062𗝄𘚢旋转的上字又是圆圈（14477）下字𗰙上加𘡩。六个能给后段的字，独𗝄也与𗝶同首。',
  '这里只据手的动作和圆形试解。碾场的𗰟也含后段，未见材料直说纽子作何形、如何系扣。','宽取'),
 ('𗯟','闻听与验明','𗒨𘀙','钹取倒数第二件𘢪，分明取第二件𘢒。',
  '刻①20A42b列𗹘𗎤观察、𗯟𗨉闻听、𗦾𗩯验明。16个首件供字中仅𗒨（3366铙钹）去𘢪同𗨉去首。96个末件供字中仅𘀙与𗹘、𗦾同尾𘠳𘠢。①48B71b以𘀙𗰤分明释𗩯，参刻③7B11a。',
  '由听寻声音，由检寻分明。两供字都未见于检条。DCCQ、CCQD虽可移一笔相合，未见同框互换的字例。','宽取'),
 ('𗲏','精神、灾厄与烦恼','𗱛𗻶','模取首二件𘢸𘠮，灾取末件𘨱。',
  '词7468𗧹𗲏灾厄与10999𗻶𗧹灾祸以𗧹相接。刻①71A51a、83A51a可参。10329𗷥𗲏又作烦恼。四个前段供字中，𗱛虽训模，9283𗱛𗦧却作精神，见《同音》3A75背隐。7217𗦧𗹬亦作精神，见刻③2B21a梦条。',
  '以精神释烦恼隔了一层。𗱛另见3181模样，两条背隐译意相近，不能径把单字改训精神。','宽取'),
 ('𘉠','自高与谦称','𘉟𗕏','独体𘉟给𘥺，矜高取末二件𘠁𘠨。',
  '《同音》5A55背隐𗕙𗕏𗕦𘈃𘝵𗁦。𘝵𗁦自高（17788）各取前二件，恰成矜高𗕏。𘝵𘉠窃（17865）与之同首，后字又保留矜高的末段。前件取能单用的𘉟，合禁𘉟、𘉣方断此路。',
  '谦称和自高只能反向参看。𘝵𘙂自谦与𘝵𘙡虚心（17876、17877）同有𘨷，均无𘥺。独体只据形择取。','宽取'),
 ('𘌼','圆义与词伴同音','𘌶𗐵','圆取首件𘦢，看取末二件𘠶𘡃。',
  '《同音》丁27B48与T0279卷27见𘌼𗣽（14395臃圆）。𗂜𘌶（399圆满）两字共有𘦢。六个后段供字仅𗐵与𗣽并列《同音》Ⅸ-057，新版49B64、63，李、龚均作lji2，三宅均作li3。',
  '音同的是下字𗣽。𘌼本音李、龚作ljɨ2，三宅作ly3。首件亦可取𗂜，此选首位相同的𘌶。','宽取'),
 ('𘑞','犀牛、牛犊与神牛','𘑠𗼈','犊、神各取首件𘦹、𘤅。',
  '词15071𘑞𗱆犀牛。另有9218𗱆𘑠牛犊、11101𗼈𗱆神牛。《律令》⑲13A1十牛五犊，牛、犊用同二字。21字所见25项两字词搭配中，唯此可从同一搭档所配的另两字各取一段拼成。',
  '这是围绕牛的搭配。神牛不是犀牛，15072𘑞𘁉又指大象。全表取搭档所配不超过七字的9725项，同法可合109项，包含此例。','宽取'),
 ('𘑯','透贝与毯','𗅁𘕗','𗅁去首𘠐留𘧀，毯去首𘨃留𘥖。',
  '《同音》丁8B63背隐对举𘑯𗭁、𗁪𗧪。旧版44B21、16、17、18的𗅁、𗅦、𗆀、𘑯同列Ⅷ-091，三宅同u1，克氏同ꞏu2。31个可供末件的字中，独𘕗毯还含𗭁内件𘨃。异写表将两字末件细分作𘡛𘡃，仍独合于𘕗。词305服饰、15110透贝。',
  '前三字均含𘠐𘧀，互有包含，只算一家。取最短的𗅁作代表。李、龚两栏𘑯较前三字多w。𘧀也入异音字，不能泛作声符。','留取')
]

NOTES = {
'𗃧':'词642怙恃。刻①70B51a、58B62a同列𘑏𘎉、𗃧。三件的两处分界均有一边只见本字。若拆作三供字，末𘢱虽可取58B62a的𘟣，另一条相应处却作𗁁，句末用字难作证。',
'𗋴':'词3896榨汁、3897汁渣。能给前两件的𗋗又训糟糠，词2038至2040却只见困穷、穷尽、贫穷。与𗶢相同的三对合禁都含𗤸，然而𗋴单禁不失，𗶢单禁𗋃或𗶫便失。共有阻断处，尚不能把穷尽、忿怒和压榨归为同义。',
'𗌇':'《同音》24B75背隐以𘖑𗰱不成释𘖑𗌇不和。刻①6A42a以𗌇释𗨣协。𗨣正是𗰱加𘢌，两字李音同gu1。这层声形关系落在释语。𗌇的中件也见𗤊谋、𗖑图谋，若连首取仍只得𗋵自吾。',
'𗗭':'词4406𗗭𗖞奉随。拆开首二件以后，后两件恰是整字𗙲珞，词伴𗖞只能给最末的𘦳。首件与买卖一组同，次件不能随取。刻①66B11a未见珞字，不能因整字嵌合便据为取字。',
'𗫕':'反切上字𗮐求在笔码表有形，未入本次分件索引。下字𘒐仅以末𘢌合本字首件。词8218、8900两种荡漾都不能供后段。𘙦去首三码可合，但与𗌝同读sjij2，和本字tho̱1不同。',
'𗭐':'刻①37A41a并列词4674𗙮𗭐、16519𘖊𘅙。𗙮的𘡤𘫿倒序为𘅙前二件，𘖊末件又合𗭐之首，四字中唯𘦑没有对应。谚语28A1有第二词。类换只得布、博等译音字𘀏。',
'𗰾':'词9207为封号。刻①75B21a释巫列𗄥、𗄦、𗺬，均非𗰾。按异写中的同位替换能从𗰾转到大象𘁆，正好说明形近的危险。T0279卷66垣墙的用字还应与卷64𗰽分辨。',
'𗶢':'词10236嗔怒。末𘢷𘣗只另见于𗶫。刻①71A31a列举的嗔怒字均不能代给。若禁𗇭、𗈔亦失，另有三对合禁与𗋴相同。𗋃𗶫成词1952穷尽，两字先后只受切段规定。',
'𗼔':'词11157常杰为番姓。词7296𗦻𗏴显名和7956𗪘𗦻原名都能由名取首件、另一字取末件。两组都能拼成，名义却过宽，且无从裁决与字栏译音丑的关系。',
'𘊧':'《律令》⑳11B5与词12369均作𘂦𘊧汉年，词12370还可接𘄄。末两件既见𗓆变换、𗰿易换，亦见𗜈持。单字训熄可联想到𘊥清除，却解释不了为何用在年名。',
'𘊭':'词13995利息。按异写类换有均匀𘊬、破损𘊰两个同样合格的参字。若取分配义可联想到均，若取亏折义又可联想到损。词伴𘏓又不能提供第二件，暂不择一。',
'𘎜':'刻③20A32a胎衣条𘎜𗵳。乳字𗵳的𘣍𘠣倒序，接胎字末二件恰得龟𗌝。𗌝确与𘙦同音，胎、乳二义却不能推出龟。𘎜与𗫕的三对合禁相同，只能证明共用后段。',
'𘑚':'词8068𗪴𘑚、13701𘉌𗼮同译雨露。𘉌露同末𘠅，雨的两写𗪴、𗼮只换首件，后一长段不变。另以3587雨衣交叉检索，未得𘦷。首件EAABBE与𘗨姊的开头EAABBA只差一码，未见互换依据。',
'𘒤':'词15373、15374两姓均不能由搭档的其他配字拼成。单禁𘒧答便失，答字只与本字同首𘧌。𗞥唱咏虽读lej2，仍别于le2。译音乐不能循汉字多音另取音乐义。'
}

def run(p, save):
    z, _, li, words, texts = inputs(p)
    f = {r['字']:r for r in json.loads((p/'tin6.json').read_text('utf-8-sig'))['characters']}
    d = {r[0]:r[7] for r in json.loads(gzip.decompress((p/'entries.json.gz').read_bytes()))['rows']}
    forms, alt = variants(p/'few11var.html',z)
    q = {r['字']:r for r in read('twelfth') if r['分组']=='难' and r['级别']=='待证'}
    j = {r['字']:r for r in read('joint12')}
    cases = {r[0]:r for r in CASES}
    assert len(q)==21 and len(cases)==7 and cases.keys().isdisjoint(NOTES) and q.keys()==cases.keys()|NOTES.keys()
    idx = index(z)
    def code(x):
        return f[x]['N4522笔画码']

    # Each cut is checked both as a component sequence and as an N4522 string.
    # Zero-based start and exclusive end on each side.
    cuts = {
        '𗝶':(0,2,1,3,0,8,4,11),
        '𗯟':(3,4,1,2,7,11,5,9),
        '𗲏':(0,2,2,3,0,7,9,16),
        '𘉠':(0,1,2,4,0,6,5,9),
        '𘌼':(0,1,1,3,0,6,3,9),
        '𘑞':(0,1,0,1,0,6,0,5),
        '𘑯':(1,2,1,2,2,8,7,13)
    }
    for x, (i,k,m,n,ii,kk,mm,nn) in cuts.items():
        a,b = cases[x][2]
        assert z[a][i:k]+z[b][m:n]==z[x], x
        assert code(a)[ii:kk]+code(b)[mm:nn]==code(x), x

    citations = {
        305:'𗁵𘕗',399:'𗂜𘌶',3366:'𗑵𗒨',4918:'𗜈𘐗',5062:'𗝄𘚢',5179:'𗝶𗲕',
        7217:'𗦧𗹬',7324:'𗦾𗩯',7468:'𗧹𗲏',8862:'𗯟𗨉',9218:'𗱆𘑠',9283:'𗱛𗦧',
        10329:'𗷥𗲏',10999:'𗻶𗧹',11101:'𗼈𗱆',12097:'𘀙𗰤',14395:'𘌼𗣽',
        14477:'𘍞𗰙',15071:'𘑞𗱆',15110:'𘑯𗭁',17788:'𘝵𗁦',17865:'𘝵𘉠',
        17876:'𘝵𘙂',17877:'𘝵𘙡',4674:'𗙮𗭐',16519:'𘖊𘅙',7296:'𗦻𗏴',7956:'𗪘𗦻'
    }
    for i,s in citations.items():
        assert words[i-1]['word']==s, i
    for loc, pieces in {
        '20A42b':['𗹘𗎤','𗯟𗨉','𗦾𗩯'], '48B71b':['𗩯','𘀙𗰤'], '7B11a':['𗩯','𘀙𗰤'],
        '71A51a':['𗻶𗧹'],'83A51a':['𗧹','𗢞𗻶'],'3A75':['𗱛𗦧'],'2B21a':['𗦧𗹬'],
        '5A55':['𗕙𗕏𗕦𘈃𘝵𗁦'],'27B48':['𘌼𗣽'],'T0279 卷27':['𘌼𗣽'],
        '⑲13A1':['𗱆','𘑠'],'8B63':['𘑯𗭁','𗁪𗧪'],'6A42a':['𗌇','𗨣'],'24B75':['𘖑𗌇','𘖑𗰱']
    }.items():
        assert any(loc in t['location'] and all(s in t['text'] for s in pieces) for t in texts.values()), loc

    assert z['𗝄'][1:]==z['𗰙'] and z['𗜈'][:2]==z['𘐗'][-2:]
    assert len(idx['𘢰𘡃'])==7 and {a for a in idx['𘢰𘡃'] if z[a].startswith('𘡩')}==set('𗝶𗝄')
    assert len(idx['𘢪'])==17 and len(idx['𘢒'])==97
    assert {a for a in idx['𘢪'] if z[a].replace('𘢪','')==z['𗨉'][1:]}=={'𗒨'}
    assert {a for a in idx['𘢒'] if z[a][-2:]==z['𗹘'][-2:]==z['𗦾'][-2:]}=={'𘀙'}
    assert not any(z[a].replace('𘢪','𘢒')==z[b] for a in idx['𘢪'] for b in idx['𘢒'])
    assert idx['𘢸𘠮']==set('𗌍𗱚𗱛𗱻𗲏')
    assert z['𘝵'][:2]+z['𗁦'][:2]==z['𗕏']
    assert len(idx['𘠶𘡃'])==7 and {a for a in idx['𘠶𘡃'] if f.get(a,{}).get('同音')==f['𗣽']['同音']=='Ⅸ-057'}=={'𗐵'}
    assert all(d['𗐵'][i]==d['𗣽'][i]!=d['𘌼'][i] for i in [0,1,3])
    assert len(idx['𘥖'])==32 and idx['𘥖']&idx[z['𗭁'][-1]]=={'𘕗'}
    assert all(z[a][:1]+'𘡛𘡃' in forms[a] for a in '𘑯𘕗')
    assert {a for a in z if any(s.endswith('𘡛𘡃') and '𘨃' in s for s in forms[a])}=={'𘕗'}
    assert [f[a]['旧版同音'] for a in '𗅁𗅦𗆀𘑯']==['44B21','44B16','44B17','44B18']
    assert {a for a in idx['𘧀'] if f.get(a,{}).get('同音')=='Ⅷ-091'}==set('𗅁𗅦𗆀𘑯')
    assert all(d[a][3:5]==['u1','ꞏu2'] for a in '𗅁𗅦𗆀𘑯')
    assert z['𗨣'][1:]==z['𗰱'] and li['𗨣']==li['𗰱']=='gu1'
    assert z['𗙮'][::-1]==z['𘅙'][:2] and z['𘖊'][-1]==z['𗭐'][0]
    assert z['𗵳'][:2][::-1]+z['𘎜'][-2:]==z['𗌝']
    assert j['𗫕']['二禁必失']==j['𘎜']['二禁必失']
    assert set(j['𗋴']['二禁必失'].split())<set(j['𗶢']['二禁必失'].split())
    assert j['𘉠']['二禁必失']=='𘉟𘉣' and j['𘒤']['一禁必经']=='𘒧'
    assert idx['𘦷']=={'𘑚'} and z['𗼮'][1:]==z['𗪴'][1:]

    # One focal graph and one lexical neighbour form one observation, regardless
    # of word order or duplicate senses. Require two different other neighbours.
    adj=defaultdict(set)
    ids=defaultdict(list)
    for i,t in enumerate(words,1):
        if len(t['word'])==2:
            a,b=t['word']
            adj[a].add(b)
            adj[b].add(a)
            ids[a,b].append(i)
            if a!=b:
                ids[b,a].append(i)
    def hits(x,y):
        others=adj[y]-{x,y}
        return sorted((k,a,b) for k in range(1,len(z[x]))
                      for a in idx[z[x][:k]]&others for b in idx[z[x][k:]]&others if a!=b)
    sample=[]
    counts=Counter()
    for x in sorted(z):
        for y in sorted(adj[x]):
            if x not in q and len(adj[y])>7:
                continue
            pairs=hits(x,y)
            if len(adj[y])<=7:
                counts[bool(pairs)]+=1
            if x in q or pairs:
                sample.append([x,y,' '.join(map(str,ids[x,y])),len(adj[y]),'是' if x in q else '',
                               ' '.join(f'{k}/{a}/{b}' for k,a,b in pairs)])
    assert counts==Counter({False:9616,True:109})
    test=[row for row in sample if row[4]]
    assert len(test)==25 and [r[-1] for r in test if r[-1]]==['1/𘑠/𗼈']
    notes=[]
    for x in sorted(q):
        swaps=sorted(y for y in z if len(z[y])==len(z[x])
                     and sum(a!=b for a,b in zip(z[x],z[y]))==1
                     and all(a==b or alt.get((a,b)) for a,b in zip(z[x],z[y])))
        if x in cases:
            note=cases[x][4]+cases[x][5]
        else:
            note=NOTES[x]
        notes.append([x,z[x],q[x]['四栏'],f[x]['文海 反切上字'] or '',f[x]['文海 反切下字'] or '',
                      j[x]['一禁必经'],j[x]['二禁必失'],''.join(swaps),note])
    check('hard13_pairs','字 搭档 两字词序 搭档所配字数 本组 分界及两供字',sample,save)
    check('hard13_notes','字 构件序 四栏 文海切上 文海切下 一禁必经 二禁必失 同位类换 考按',notes,save)
    check('hard13_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    print(len(q), Counter(r[-1] for r in CASES), counts)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    parser.add_argument('--write',action='store_true')
    if not __debug__:
        parser.error('Assertions required')
    args=parser.parse_args()
    run(args.inputs,args.write)
