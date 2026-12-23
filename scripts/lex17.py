"""Round 17: ordered component joins in binomes and fanqie controls.

The searches use headwords as units, canonical component sequences only,
and distinct donor graphs other than the target. The checks on individual
readings below use the transcription columns as printed, not normalized
near-sounds. The cases are exploratory, not independent validations.
"""
import argparse
from collections import defaultdict
from pathlib import Path
from other16 import load, spellers, read, check


def controls(z, fq, w, W, ti, T):
    # Index all nonempty cuts at component boundaries of a headword.
    parts = defaultdict(list)
    for x, seq in z.items():
        for j in range(1, len(seq)):
            parts[seq[:j], seq[j:]].append(x)

    def pieces(seq):
        return {seq[i:j] for i in range(len(seq)) for j in range(i+1,len(seq)+1)}

    chunks = {x:pieces(v) for x,v in z.items()}
    by_word = defaultdict(set)
    for n, row in enumerate(w,1):
        pair = row['word']
        if len(pair)!=2 or pair[0]==pair[1] or not set(pair)<=z.keys():
            continue
        a,b = pair
        for u in chunks[a]:
            for v in chunks[b]:
                for x in parts.get((u,v),()):
                    if x not in pair:
                        by_word[x].add((n,pair,u,v,row['explanationCN']))
    word_hits = sorted((x,*rec) for x in T for rec in by_word.get(x,()))
    stats = []
    def count(test,pool,hits):
        assert set(hits)<=pool
        stats.append((test,len(pool),len(hits),len(pool&T),len(T&set(hits)),''.join(sorted(T&set(hits)))))

    comp = {x for x in z if len(z[x])>=2}
    count('双字词依次各取连续整件',comp,by_word)
    names = {x for x in comp if 'surname' in (ti.get(x,{}).get('英文释义') or '').lower()}
    count('英释含surname且合词释含姓',names,{x for x in names if any('姓'in p[-1] for p in by_word.get(x,()))})
    count('合词第一字与本字同一下字',comp,{x for x in by_word
        if any({p[1] for p in fq[x]}&{p[1] for p in fq[a]} for _,(a,b),*rest in by_word[x])})

    # Do not require two graphs sharing an upper speller to be homophones.
    upper = defaultdict(set)
    for x in z:
        for a,b in fq[x]:
            upper[a].add(x)
    two,three,end,full = (set() for _ in range(4))
    for x in comp:
        for a,b in fq[x]:
            peers = upper[a]-{x,a,b}
            same = {y for y in peers if z[y][-1]==z[x][-1]}
            if len(z[x])==2 and len(peers)>=2:
                two.add(x)
                if len(same)>=2:
                    end.add(x)
            if len(z[x])!=3 or not fq[a] or not peers or len(W[x])<3 or not W[b]:
                continue
            three.add(x)
            for c,d in fq[a]:
                if W[x][:3] in W[b] and z[x][1] in z[d] and any(len({x,a,b,d,y})==5 for y in same):
                    full.add(x)
    count('两件字另有两字同切上同末件',two,end)
    count('三件字切下含首三笔、上之下含中件、同上字同末件',three,full)
    return stats,word_hits

CASES = [
('𗒏','切下与上字之切下分取','𗆉𘅡𘐮',
 '取𗆉中DCA、𘅡中𘡒、𘐮末𘧓。',
 '《合编》A13.021、A13.112所收的鄂、桀两字皆以𗥊作乙上。鄂乙下为𗆉。𗥊《文海》1.50.151切𗤡𘅡。以𗥊为上字且末作𘧓的字仅此二字。',
 '首段截𘦗前三笔。中件须从切上再转一层。两字均只存两栏拟音，字书中同列不能定先后。'),
('𗘾','切上与同上字分取','𗪂𘂾 𗪂𘋑',
 '𗪂内部取AABB，𘂾或𘋑取末件𘥁。',
 '螺、尾、剩三字在《合编》A07.174、A08.073、A15.101的乙上均为𗪂，三者同末。词中海字不必单取一笔，也不必二次引用切上。',
 'AABB在𗪂中拆开𘫗。共用𗪂的字多，尾和剩与海螺义远。'),
('𗠻','言语两字的切上与同音字','𗟳𘅣',
 '依释文次序，𗟳、𘅣各取末件𘡯、𘫴。',
 '同音丁20B51背隐在𗠂𗠻后连写𗟲𘒣。𗟲言语的《文海》1.11.222切上𗟳也释言词。𘒣言语与𘅣事四栏同音。词5506释口才。',
 '两字各循一法，且所借为释字之音。词5555食物也能拼合，口吃一义并不支持借食物。'),
('𗦅','同下字所在词正取','𗤶𗊢',
 '𗤶心取首两件𘢌𘠈，𗊢重取末两件𘢯𘠢。',
 '双字词依次各取连续整件，仅词6570心重相合。心《合编》乙下与本字《文海》1.50.142下字同为𘅡。刻①50A42b另以𗣓𗃎释难，词7105为难做。',
 '难与重可相联，未见以心重直释难做。心字另有《文海》切，所用为乙切。'),
('𗬱','心正两字与两下字三取','𗤶𗧡𗝠',
 '𗤶第2至5笔CCQO，𗧡末DCCCQ，𗝠末AMC。',
 '刻①17A62a以𗤶𗊞释𗬱𗩸。心、正直二字在《文海》1.50.111和1.17.162的下字依次是悸、木。三段正好分在本字三件的边界。',
 '心、悸均从件内截取，末三笔常见。两下字标释字之韵，未证明标本字之音。'),
('𗱓','切下近音字夹入同上字之段','𗄡𘛡 𗄡𗦝',
 '𗄡末两件𘢸𘠡分置首尾，夹入𘛡或𗦝内部CCQ。',
 '亲近二字见词9240，《文海》Z.18.161、Z.17.272切上同为𘛡。上字与词伴都给CCQ。切下𗌇与𗄡四栏前三同，两字韵类相同。',
 '第四栏有别。CCQ常见，𗄡义为焦糊。与𘘣说全字笔码相同也不足以并字。'),
('𗼼','地名取地界或地隅二字','𗼻𗔅 𗼻𘕴',
 '地字取首𘤆，界、隅各可给末𘤔。',
 '词11355地界、11427地隅同合。词11435以本字起地名。孙子刻⑥23B4b作𗼼𘂯𘍨𗼻，库莫奚后紧接地字。乙下𘓩也有𘤆。',
 '界、隅本来共末两件，非两次独立证明。农用一词亦合，且译名与地界不同义。'),
('𘂷','异姓二字各取末件','𘈒𗤳',
 '取𘈒末𘤩、𗤳末𘧓，两件无省。',
 '英释本字作a.surname，𗤳亦释surname。双字词依次各取连续整件，唯词13382异姓合。首件不必由乙切二字拼加一笔。',
 '姓属类义，异姓不是该姓的专释。𘧓见于多种音译，不能据此为戚、秋、仇定音。'),
('𘐮','甲下同音同切字给中段','𘏻𗲞 𗘜𗲞𗒏',
 '在汝𘏻两件间插入𗲞第2至4笔ABB。或取𗘜中𘦳、𗲞内ABB、𗒏末𘧓。',
 '《合编》A13.112甲下𗙭与𗲞在《文海》1.84.122、141同切𗘁𘏺，乙切又同为𘚶𗴐，四栏同音。𗴐也是桀的乙下。另两供字与桀同乙上𗥊。',
 'ABB须从𘢸中截取。汝与桀读音异。与鄂互取末件有循环，两案不能据此排序。'),
]

NOTES = {
'𗂌':'词3953、9295静伏倒序互见，静、隐逸同尾JCGBEAA。两字均作𘥌，刚强用𘥍。倒录不增证，异件同码仍待核形。',
'𗕠':'同韵类51中，𗧌、𗾑、𘖙分别可供三件。𘖙疋匹段与首段同为量名，但另有六个同韵字也用这个末件。前两字的取舍还无从限定。',
'𗬄':'依别本𘢌𘡝𘡃，可合词7791栗色、7799青色所见两组形段。两词皆从色彩字起，不能解释词8358番姓抄抄。',
'𗴆':'秫罨词9667。字书并提的幸运义词和两切仍不能给HBBB，按双字词两向查两段连续笔码也未见合例。秫字上切𗌓的拟音残缺。',
'𘅿':'交叉𘒁与哺同下字𘄩，且可供首件。末HH见于敷𘋆。哺、晡、敷的汉字形近不足以断定西夏字相取。',
'𘛘':'𘩮仅又见于𘞒末。𘞒与本字同韵类33而异调，且与它的下字𗺎互为切下，二字同含CBAAA。直接取本字甲下𘝅的前五笔仍缺一笔E。',
'𘜰':'词17473𘜰𘜱可取鞍部𘪟。末件另见二十八字，逐查未见与本字同韵类或同声母栏Cᵢ者。不从三笔近似改定末件。'
}

def run(folder,save):
    z,r,w,e,s,db,_,ti,W=load(folder)
    T={x['字'] for x in read('sixteenth') if x['分组']=='余' and x['级别']=='待证'}
    fq={x:spellers(r,z,x) for x in z}
    assert len(T)==16 and T==set(NOTES)|{c[0] for c in CASES}

    for x,_,donors,*rest in CASES:
        for seq in donors.split():
            assert 2<=len(seq)<=3 and len(set(x+seq))==len(seq)+1 and set(seq)<=z.keys()
    for n,t in {5506:'𗠂𗠻',6570:'𗤶𗊢',7105:'𗦅𘃡',9240:'𗱓𗦝',9667:'𗴆𗿵',
                11355:'𗼻𗔅',11427:'𗼻𘕴',13382:'𘈒𗤳',17473:'𘜰𘜱'}.items():
        assert w[n-1]['word']==t
    for loc,seq in [('孙子刻⑥23B4b','𗼼𘂯𘍨𗼻'),('同音丁20B51背隐','𗠂𗠻𗟲𘒣'),
                    ('文海刻①50A42b','𗣓𗃎𗦅𘃡'),('文海刻①17A62a','𗤶𗊞𘃞𗬱𗩸')]:
        assert any(a['location'].replace(' ','')==loc and seq in a['text'] for a in e.values())
    for x,t in [('𗒏','𗥊𗆉'),('𗥊','𗤡𘅡'),('𗟲','𗟳𗯮'),('𗤶','𗃻𗧡'),('𗊞','𗌗𗝠'),
                ('𗱓','𘛡𗌇'),('𗦝','𘛡𘜶'),('𘐮','𘀄𗙭'),('𘐮','𗥊𗴐'),('𗘜','𗥊𘜴')]:
        assert t in fq[x],x
    assert W['𗆉'][-6:-3]+W['𘅡'][5:8]+W['𘐮'][-6:]==W['𗒏']
    for u,v,yy in [('𗥊','𘧓','𗒏𘐮'),('𗪂','𘥁','𗘾𘂾𘋑')]:
        assert {x for x in z if z[x][-1]==v and any(a==u for a,b in fq[x])}==set(yy)
        assert all(r[x][0][37]==u for x in yy)
    assert all(W['𗪂'][4:8]+W[y][-5:]==W['𗘾'] for y in '𘂾𘋑')
    assert s['𘒣']==s['𘅣'] and all(s['𘒣']) and z['𗟳'][-1]+z['𘅣'][-1]==z['𗠻']
    assert W['𗤶'][1:5]+W['𗧡'][-5:]+W['𗝠'][-3:]==W['𗬱']
    assert s['𗌇'][:3]==s['𗄡'][:3] and s['𗌇'][3]!=s['𗄡'][3]
    assert all('CCQ'in W[x] for x in '𘛡𗦝') and z['𗄡'][-2]+'𘡃'+z['𗄡'][-1]==z['𗱓']
    assert fq['𗙭']==fq['𗲞']=={'𗘁𘏺','𘚶𗴐'} and s['𗙭']==s['𗲞'] and all(s['𗲞'])
    assert z['𘏻']==z['𗘜'][1]+z['𗒏'][-1] and W['𘏻'][:6]+W['𗲞'][1:4]+W['𘏻'][6:]==W['𘐮']
    assert '𘢌𘡝𘡃'in db['𗬄'] and all(z['𗩨'][0]+z[x][-2:]=='𘢌𘡝𘡃' for x in '𘆺𘗙')
    assert all('𘪟' in z[x] for x in '𘜰𘜱')
    peers={x for x in z if '𘡵'in z[x] and x!='𘜰'}
    assert len(peers)==28 and not any(ti.get(x,{}).get(k)==ti['𘜰'][k] for k in ('韵类','Cᵢ') for x in peers)
    assert sum('𘩮'in z[x] for x in z)==2 and all('CBAAA'in W[x] for x in '𘛘𘞒𗺎')
    assert sum('𘣮'in z[x] and ti.get(x,{}).get('韵类')=='51' for x in z)==8
    assert not any(W['𗴆'][:j] in W[a] and W['𗴆'][j:] in W[b] for row in w if len(row['word'])==2
                   for a,b in [row['word'],row['word'][::-1]] if a in z and b in z and len({a,b,'𗴆'})==3
                   for j in range(3,len(W['𗴆'])-2))
    notes={**NOTES,**{x:f'{take}{why}{limit}' for x,_,_,take,why,limit in CASES}}
    check('lex17_cases','字 途径 供字 取法 依据 限制 级别',sorted((*c,'宽取') for c in CASES),save)
    check('lex17_notes','字 构件序 试验码 两切及海切 考按',[(x,z[x],W[x],' '.join(sorted(fq[x])),notes[x]) for x in sorted(T)],save)
    stats,hits=controls(z,fq,w,W,ti,T)
    assert {x for x,*_ in hits}==set('𗠻𗦅𗼼𘂷') and len(hits)==6
    check('lex17_test','条件 可检 合形 余组可检 余组合形 余组合形字',stats,save)
    check('lex17_words','字 词号 词 首段 末段 词释',hits,save)
    print('lex17',len(CASES),len(T),stats)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    args=parser.parse_args()
    run(args.inputs,args.write)