"""Nine difficult graphs outside the least-attested group, pass 15.

The dictionary forms, word pairs and stroke strings are compared separately.
Matching reconstructions need not represent independent traditions.
The proposed directions are editorial hypotheses, not readings of a manuscript.
"""
import argparse
from pathlib import Path
from collections import defaultdict, Counter
import json
from revisit import inputs
from contrary12 import sources
from tenth import read, check
from twig12 import index

CASES = [
 ('𗭐','足迹与步字省尾','𗭞','步𗭞去末五码BCCCQ，余DABEDACCCQ。',
  '词4674𗙮𗭐、16519𘖊𘅙俱作足迹，刻①37A41a连举。𘖊末件𘢚也是𗭐、𗭞首件。词8565步履、8566步行、8568步伐皆以𗭞起，①57B53b又以𗭞𗓓释行。通表别字含𗭐全笔码的只有步。另有十三对同样增省末五码。',
  '去尾须在𘫞中截取。字栏释端正，与步的关系只从足迹一词见出。𗭐读lu2，步读bji2，不能借音。先有短形再加笔成步也说得通。','宽取'),
 ('𗼔','番姓换首与宗姓条','𗼣𗤉','以宗𗼣首件𘤅，换𗤉所从的𘢌，留𘥱。',
  '词11157𗼔𘆑常杰。词7608𗨞𗤉、10194𗶜𗤉同列番姓。通表同样换首十九对，两字英释同为a.surname的仅此一对。刻①89B12a宗𗼣条有𗦻𗏴，名𗦻与宗同含𘤅，显𗏴亦收𘥱。《同音》丁3B56背隐族姓条首𘈑尾𘤅，亦用𗏴。',
  '𗤉在两姓都居后，𗼔居前。两字所记的姓和读音不同，不能互校为异体。另由宗、显拼形亦合，尚难确定末件出自何字。','宽取'),
 ('𘊧','除去、删改与熄灯','𘊥𗓆','𘊥取首𘦈，𗓆取中二件𘢷𘠁。',
  '词13166𘆵𘊥除去，𘦈从前字末移至后字首。𘊥的李栏只记dź-，与熄字所拟声母相合。词1520𗉃𘔇熄灯、4968𗜐𘔇火灭、15904𘔇𘄛熄灭，另有15902𘔇𗓆删改。由删与熄共用𘔇，取删改下字。刻①48B11a同条的𗰿又可从𗓆省首得。',
  '𘊥、𘊧分属《同音》不同声类，不能当作同切。合编英释标音译。词12369、12370与律令⑳11B5只见汉年，本说限于单字汉释熄，不能用以解释年名。','宽取'),
 ('𘑚','雨露倒序与两雨字同音参字','𘗰𘉌 𘗱𘉌 𗇽𘉌','露𘉌的BECCCQI去中CCCQ，取同雨字音的参字首四码EAAB，置于BEI之前。',
  '词8068𗪴𘑚、13701𘉌𗼮同译雨露。两雨字仅首件差一码。以EAAB起笔者中，𘗰、𘗱与𗪴同读dew2，前三栏俱合。另𗇽与𗼮前三栏同音，且切下同𘚈。故从两种雨字读音分别寻得同一首段。词3587𗓈𘑚雨衣可校词义。',
  '𘗰、𘗱同首件，只算一路。𗇽、𗼮克氏栏不同。省去露字的中段须拆𘥷，另取的四码也非整件。同音的是雨与供形参字，不能据此给𘑚定音。','宽取'),
 ('𘒤','朗杰异写与先韵后声','𗪳𗺀','𗪳取中件𘧌为GBAAAB，接𗺀末DAMC。',
  '按六四分查前段同韵类调、后段同声母，只有这一对。𗪳四栏we2、we2、vi1、we2，换入𗺀的l，得le2、le2、li1、le2。词11514𗽗𗰄与15373𘒤𗰄同译朗杰，𗽗亦以l起。𗺀末段首码D取自𘤆，恰是𗽗首件。',
  '须从𗺀的𘤆内截最后一码。𗽗读lə2，与本字有别。同一人名的近音和一个笔码不足以证明取件方向。未见以此二字反切的原注。','宽取'),
]

NOTES={
 '𗃧':'OAABBB见于寒𗎔、妾𗉂、急𗉇的笔序内，EABF可由刻①58B62a的𘟣取。三者都不在该条与①70B51a的怙恃释文中。同译怙恃的词642与15012只换上字，换入的𘑏也不能给OAABBB。',
 '𗗭':'按笔码两段各不少于三码，惟GCBAA与AABEDCGCCQ可接，前段仅见𗗨郎舅，后段仅见𗙲珞。旧《同音》37A45、46的𗷢、𗸽与本字37A47李音俱tśjo̱w2，却不能替这两个字取形。词4406下字𗖞只供末件。',
 '𗶢':'旧《同音》18A57𘄸生气、18A63𗶢忿怒李音同为njijr2，两者连一个整件都不共。取𗶫之尾只能拼形。再从所引嗔怒三词找供字，刻①71A31a没有同时给出GBBB和GAABABBBA的两个别字。',
 '𘎜':'取粘𘎖首、胶𘙔尾恰合。刻①52B51a以粘释胶。词14841𘏶𘎖和16914𘙔𗤬同作粘连。词5662香囊的𗡎又与词10319堕胎的𗷞四栏同音。前一对供字彼此有义证，后一对字音虽合，刻③20A32a胎衣条和词2755胎盘却都不把胎训作粘，故仍不取。'
}

def run(path,save):
    z,r,l,w,e=inputs(path)
    ss,_=sources(path)
    q={v['字']:v for v in read('fourteenth')if v['分组']=='难'and v['级别']=='待证'}
    f={r['字']:r for r in json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']}
    def fld(x,k):return f.get(x,{}).get(k,'')
    st={x:fld(x,'N4522笔画码') or ''for x in z}
    def on(x):return fld(x,'Cᵢ')
    def rh(x):return fld(x,'韵类'),fld(x,'声调')
    ix=index(z)
    strokes=defaultdict(set)
    for y,t in st.items():
        if t:strokes[t].add(y)
    pairs=defaultdict(list)
    for i,v in enumerate(w,1):
        if len(v['word'])==2:pairs[v['word']].append(i)
    entries={4674:'𗙮𗭐',16519:'𘖊𘅙',8565:'𗭞𗄖',8566:'𗭞𗓓',8568:'𗭞𘀧',
             11157:'𗼔𘆑',7608:'𗨞𗤉',10194:'𗶜𗤉',13166:'𘆵𘊥',1520:'𗉃𘔇',4968:'𗜐𘔇',
             15904:'𘔇𘄛',15902:'𘔇𗓆',12369:'𘂦𘊧',12370:'𘂦𘊧𘄄',8068:'𗪴𘑚',
             13701:'𘉌𗼮',3587:'𗓈𘑚',11514:'𗽗𗰄',15373:'𘒤𗰄',642:'𗃧𘎉',
             15012:'𘑏𘎉',4406:'𗗭𗖞',14841:'𘏶𘎖',16914:'𘙔𗤬',5662:'𗡎𘚊',
             10319:'𗷞𗅬',2755:'𗎳𘎜'}
    for i,v in entries.items():
        assert w[i-1]['word']==v,(i,v)
    passages={'37A41a':['𗙮𗭐','𘖊𘅙'],'57B53b':['𗭞𗓓'],'89B12a':['𗼣','𗦻𗏴'],
              '丁3B56':['𘈑𗤳','𗏴'],'48B11a':['𗓆','𗰿'],'律令⑳11B5':['𘂦𘊧'],
              '58B62a':['𗃧','𘟣','𘑏𘎉'],'70B51a':['𗃧','𘑏𘎉'],'71A31a':['𗶢𗹷'],
              '52B51a':['𘙔𗫂𘎖'],'③20A32a':['𘚊','𘎜𗵳']}
    loc={}
    for pos,need in passages.items():
        loc[pos]=next(v['text']for v in e.values()if pos in v['location']and all(t in v['text']for t in need))

    controls=[]
    def record(tag,x,y,test):
        controls.append([tag,x,y,z[x],z[y],st[x],st[y],l.get(x,''),l.get(y,''),int(test),
                         ' '.join(map(str,pairs[x+y]+pairs[y+x]))])
    assert st['𗭞']==st['𗭐']+'BCCCQ'and z['𘖊'][-1]==z['𗭐'][0]==z['𗭞'][0]
    assert {x for x in z if st['𗭐']in st[x]}==set('𗭐𗭞')
    for x in sorted(z):
        if st[x].endswith('BCCCQ'):
            for y in sorted(strokes[st[x][:-5]]):
                record('去末BCCCQ',x,y,z[x].startswith(z[y]))
    assert len(controls)==14
    assert z['𗼔']==z['𗼣'][0]+z['𗤉'][-1] and z['𘈑'][-1]==z['𗼔'][0]in z['𗦻']
    assert z['𗼔'][-1]==z['𗏴'][-1]
    same=[]
    for x in sorted(ix['𘢌']):
        if not z[x].startswith('𘢌'):continue
        for y in sorted(ix['𘤅']):
            if z[y]=='𘤅'+z[x][1:]:
                record('首件换𘤅',x,y,st[y]=='CCCQB'+st[x][4:] and st[x].startswith('CCCQ'))
                if fld(x,'英文释义')==fld(y,'英文释义')=='a.surname':same.append(x+y)
    assert len(controls)==33 and same==['𗤉𗼔']
    assert z['𗼮']=='𘤅'+z['𗪴'][1:]
    assert z['𘊧']==z['𘊥'][0]+z['𗓆'][1:3]==z['𘆵'][-1]+z['𗰿'][:2]
    assert z['𗰿']==z['𗓆'][1:] and l['𘊥']=='dź-' and on('𘊥')==on('𘊧')
    for u in sorted(ix['𘦈']-{'𘊧'}):
        for v in sorted(ix['𘢷𘠁']-{'𘊧'}):
            if on(u)==on('𘊧'):
                record('除首同声配末两件',u,v,rh(v)==rh('𘊧'))
    assert st['𘑚']=='EAAB'+st['𘉌'].replace('CCCQ','')
    assert st['𘉌']=='BECCCQI'
    assert {x for x in z if st[x].startswith('EAAB') and l.get(x) in ('dew2','dzjụ2')}==set('𘗰𘗱𗇽')
    assert ss['𘗰'][:3]==ss['𘗱'][:3]==ss['𗪴'][:3]
    assert ss['𗇽'][:3]==ss['𗼮'][:3] and ss['𗇽'][3]!=ss['𗼮'][3]
    assert fld('𗇽','文海 反切下字')==fld('𗼮','文海 反切下字')=='𘚈'
    for x in sorted(z):
        v=st[x]
        if v.count('CCCQ')==1 and 0<v.find('CCCQ')<len(v)-4:
            for y in sorted(strokes['EAAB'+v.replace('CCCQ','')]):
                record('去中CCCQ前添EAAB',x,y,z[x][-1]==z[y][-1])
    assert z['𘒤'][0]==z['𗪳'][1] and st['𘒤']==st['𗪳'][4:10]+st['𗺀'][-4:]
    assert z['𗺀'][-2]==z['𗽗'][0]=='𘤆' and on('𗽗')==on('𗺀')=='l'
    assert ss['𘒤']==['l'+s[1:]for s in ss['𗪳']] and all(s.startswith('l')for s in ss['𗺀'])
    assert {y for y in z if y!='𘒤'and st['𘒤'][:6]in st[y]and rh(y)==rh('𘒤')}=={'𗪳'}
    assert {y for y in z if y!='𘒤'and st['𘒤'][6:]in st[y]and on(y)=='l'}=={'𗺀'}
    assert {y for y in z if y!='𗃧'and 'OAABBB'in st[y]}==set('𗎔𗉂𗉇')
    assert not set('𗎔𗉂𗉇')&set(loc['58B62a']+loc['70B51a'])
    assert 'EABF'in st['𘟣']
    assert l['𗗭']==l['𗷢']==l['𗸽']=='tśjo̱w2'
    assert l['𗶢']==l['𘄸']=='njijr2' and not set(z['𗶢'])&set(z['𘄸'])
    assert not any('GAABABBBA'in st[y]for y in set(loc['71A31a']) & z.keys()-{'𗶢'})
    assert z['𘎜']==z['𘎖'][0]+z['𘙔'][-2:] and ss['𗷞']==ss['𗡎']

    # Both cut fragments are at least three strokes long. Record both
    # orders even if only one end can be matched, or one side is unvoiced.
    scan=[]
    for x in sorted(q):
        for j in range(3,len(st[x])-2):
            a,b=st[x][:j],st[x][j:]
            A=[y for y in sorted(z)if y!=x and a in st[y]]
            B=[y for y in sorted(z)if y!=x and b in st[y]]
            if not A or not B:continue
            def onset(v):return ''.join(y for y in v if on(x)not in('','?')and on(y)==on(x))
            def final(v):return ''.join(y for y in v if rh(x)[0]not in('','?')and rh(x)[1]in('1','2')and rh(y)==rh(x))
            scan.append([x,j,a,b,len(A),len(B),onset(A),final(B),final(A),onset(B)])
            if x=='𗗭': assert (A,B)==(['𗗨'],['𗙲'])
    assert [a[1]for a in scan if a[0]=='𗗭']==[5]
    cases={a[0]:a for a in CASES}
    assert len(cases)==5 and len(q)==9 and (cases.keys()|NOTES.keys())==q.keys()and not cases.keys()&NOTES.keys()
    notes=[]
    for x in sorted(q):
        ids=sorted({i for t,nums in pairs.items() if x in t for i in nums})
        notes.append([x,z[x],st[x],q[x]['四栏'],' '.join(map(str,ids)),cases[x][4]+cases[x][5]if x in cases else NOTES[x]])
    check('hard15_controls','操作 甲 乙 甲形 乙形 甲码 乙码 甲李 乙李 对照合 两序成词号',controls,save)
    check('hard15_sound','字 切后位 前码 后码 可供前 可供后 前同声 后同韵调 前同韵调 后同声',scan,save)
    check('hard15_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    check('hard15_notes','字 构件序 笔码 四栏 两字词序 考按',notes,save)
    print(len(q),len(cases),len(scan),Counter(v[0]for v in controls),Counter(v[0]for v in controls if v[9]))

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    args=ap.parse_args()
    run(args.inputs,args.write)