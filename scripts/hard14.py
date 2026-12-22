"""Fourteenth pass, remaining difficult graphs except the sparsest group.

The tests enumerate shape controls and check the passages and segmentation.
A semantic connection is an editorial proposal, never a label from the source.
"""
import argparse
from pathlib import Path
from collections import Counter, defaultdict
import json
from few import variants
from revisit import inputs
from tenth import read, check
from twig12 import index

CASES = [
 ('𗋴','榨汁、遗渣与碾压','𗋗𗲤','𗋗取首二件𘠣𘡵，碌取中件𘦢。',
  '词3896𗕄𗋴榨汁、3897𗕄𗌥汁渣。渣𗌥的首二件𘠣𘢸正分见于𗋗、𗲤之首。刻①34A31a以酪汁流走遗渣释糟，𗋗兼训糟糠。刻①33B61a说𗲤𗲀碌碡用于碾地和谷物。',
  '由渣寻糟，由榨寻碾。同以𘢸起且含𘦢者还见𗱽、𗱩。碾与榨同用压力，未见以碌碡榨汁之文。𗋗在词2038至2040只见困穷、穷尽等义。','宽取'),
 ('𗌇','商议与等价','𗋵𗳦','𗋵去末𘢒，接等齐𗳦末𘤬。',
  '刻①6A42a以𗌇释𗨣协。𗨣与谋𗤊同首，词4188𗖑𗤊图谋二字同末𘥲。连首取仅得𗋵，与𗤊李栏同su2。《同音》24B75背隐以买卖不成释不和，价𗗦末𘣀恰在𗳦之首。词2698同等、7205等量的𗳦、𗶦又都含𘣀𘤬。',
  '从议价想到等价，材料只言买卖未成。𗋵另训自吾，不能凭同音改训谋。','宽取'),
 ('𘊭','分成与利息','𘊲𘏓','分取首𘦉，利息下字首𘦳省一码C为𘤬。',
  '词13995𘊭𘏓利息。𘊲见1396一份、2572二份、2573二分之一、3537七分。省其中件得𘊰，末𘦳与词伴𘏓之首相合。异写表𗃀有𘦳、𘤬两形。又有1429𗈪𘞙一成、5054𗜶𘞙债利，成与债利共一下字。',
  '一成不能径释为息率。省形参字𗃀训揉搓，未见𘊰与本字通用。反排两件得𘃓抓，亦与利息无直接关系。','宽取'),
 ('𗫕','摇荡、反切下字与省首','𗗜𘙦','摇取末𘢌，以之替𘙦首件𘨷，亦即去开头三码GAB。',
  '刻①76B72a以𗫕、𗀸、𗉞𗗜释荡。词1656𗉞𗗜、4348𗗜𗉞皆摇荡。𗗜与𗫕的切下𘒐同以𘢌收尾。同样换首共30对，29对笔码也合，6对又相连成词。其中词6332𗤄𘘻问讯、6096𗣗𘘰作为，下字都可同法得上字。',
  '反切只校读音。𘙦李音sjij2，𗫕为tho̱1。两字未见同义，𘢌也很常见。尚不能断定由甲角字造荡字。','宽取'),
 ('𗰾','卜兆与问讯','𘉱𗤄','𘉱取末𘢷，𗤄取末𘥦。',
  '《三略》刻⑥29B4有卜巫𗦥𘓵及𗤄𗏶𗣟。词2982𗏶𗣟占卜，2984𗏶𘉱卜兆，同上字。词6332𗤄𘘻问讯二字同末。《类林》⑥7B3桑田巫故事，召而问之也用𗤄。',
  '据卜与问试合巫义。词9207为封号，所引两书都没有以𗰾指巫。T0279卷66垣墙的写法不据以立说。','宽取'),
]

NOTES={
'𘎜':'刻③20A32a释胎衣𘚊，文中有𗴺𘀟𘎜𗵳。词5662𗡎𘚊香囊的上字能供𘦱，乳𗵳首二件倒序加胎末二件可得龟𗌝。两处都能相拼，然而囊义不能直接移给胎，乳与龟的倒序亦未得旁证。暂仅作反例。',
'𗃧':'词642𗃧𘎉、15012𘑏𘎉同作怙恃。词4273𗖵𘎉依怙、4272𗖵𘆑依止再换下字，𘆑又见刻①70B51a。𘆑笔码GABBBBF虽有ABBB及BF，两个片段不能连续取成𘣍𘢱。两次换字都没有补出𘠈𘣍。',
'𗗭':'刻①54B41a的𘎍、𗶻都可省首得随从𗣦。词6138、14574随从同以𗶻收尾。𗶻之首𘣘又见4220侍奉的𗶱，𗶱末件异析可比𗖞末件。对应落在后段，前两件相连的𘡕𘠊仍孤见。',
'𗭐':'足迹两写可对调𗙮前两件，接𘢌得𘅙。𘖊之末𘢚又合本字首件。尝据谚语28A1寻窃贼所留的踪迹，词8825𗯈𘅙、8805𗮴𘅙也不供𘦑。行列𗪋可供𘦑，词6051行句、7307名单均属文字行次，难作足迹。',
'𗶢':'《同音》Ⅲ-181中另有𘄸，李栏同njijr2，字栏译生气。但𘄸两件都不入本字。刻①71A31a两组嗔怒可见𗔊、𗅦同含𘧀，𗅦、𗤍又同含𘠐。这两处对应皆不及第三组𗶢𗹷。',
'𗼔':'词11157常杰𗼔𘆑、11514朗杰𗽗𗰄和15373朗傑𘒤𗰄相较，前者用𘆑，后二者用𗰄。两写朗杰都未提供𘤅或𘥱。不能合并汉译中杰、傑之后便认定西夏字可通换。',
'𘊧':'词12369汉年、12370汉年男重复同一词干。若取易换𗰿的前段，𗓆变换整字可省首复得𗰿，刻①48B11a二字同见。字栏汉释熄，英释却标作音译。汉年的用例仍不足以证明由变化义造字。',
'𘑚':'词3587、3578同上字衣。浣衣下字𗰷的笔码GAABBFI与雨衣下字EAABBEI同有AABB和末笔I，尚有首笔及倒数第二笔两处差别。另一露字𘉌只合末件。不能把两笔差别抹去。',
'𘒤':'词11514𗽗𗰄、15373𘒤𗰄同译朗杰，刻①48B62a举族姓名有前一写。11515𗽗𗰄𗸦𗎥还把后一姓15374的下字𗸦接在朗杰之后。𗽗读lə2，𘒤读le2。虽得同名异写，两字无公共件，不能据同译反推取字。'
}

def run(p,save):
    z,_,li,w,e=inputs(p)
    q={r['字']:r for r in read('thirteenth') if r['分组']=='难' and r['级别']=='待证'}
    f={r['字']:r for r in json.loads((p/'tin6.json').read_text('utf-8-sig'))['characters']}
    forms,alt=variants(p/'few11var.html',z)
    idx=index(z)
    def st(x):
        return f.get(x,{}).get('N4522笔画码') or ''

    assert z['𗋴']==z['𗋗'][:2]+z['𗲤'][1] and z['𗌥'][:2]==z['𗋗'][0]+z['𗲤'][0]
    assert z['𗌇']==z['𗋵'][:2]+z['𗳦'][-1] and idx['𘠣𘥲']==set('𗋵𗌇')
    assert li['𗋵']==li['𗤊']=='su2' and z['𗗦'][-1]==z['𗳦'][0] and z['𗨣'][0]==z['𗤊'][0]
    assert z['𗖑'][-1]==z['𗤊'][-1]==z['𗌇'][1] and z['𗳦']==z['𗶦'][:-1]
    assert z['𘊲'][::2]==z['𘊰']==z['𘊲'][0]+z['𘏓'][0]
    assert z['𘊭']==z['𘊰'].replace('𘦳','𘤬')==z['𘃓'][::-1]
    assert set(alt['𘦳','𘤬'])=={'𗃀'} and st('𘊭')==st('𘊲')[:6]+st('𘏓')[:6].replace('CC','C')

    assert z['𗫕']==z['𗗜'][-1]+z['𘙦'][1:] and st('𗫕')==st('𘙦')[3:]
    assert f['𗫕']['文海 反切下字']=='𘒐' and z['𘒐'][-1]==z['𗗜'][-1]
    assert z['𘎜']==z['𗡎'][1]+z['𗌝'][-2:] and z['𗌝'][:2]==z['𗵳'][:2][::-1]
    assert z['𗰾']==z['𘉱'][-1]+z['𗤄'][-1]
    assert z['𘘻'][-1]==z['𗤄'][-1]
    assert not set(z['𘒤'])&set(z['𗽗'])

    entries={3896:'𗕄𗋴',3897:'𗕄𗌥',9469:'𗲤𗲀',4188:'𗖑𗤊',2698:'𗎙𗳦',7205:'𗦢𗶦',
             13995:'𘊭𘏓',1396:'𗈪𘊲',2572:'𗍫𘊲',2573:'𗍫𘊲𘂤𗈪𘊲',3537:'𗒹𘊲',
             1429:'𗈪𘞙',5054:'𗜶𘞙',1656:'𗉞𗗜',4348:'𗗜𗉞',6332:'𗤄𘘻',6096:'𗣗𘘰',
             5662:'𗡎𘚊',2982:'𗏶𗣟',2984:'𗏶𘉱',7215:'𗦥𘓵',9207:'𗰾𗨄',
             11514:'𗽗𗰄',11515:'𗽗𗰄𗸦𗎥',15373:'𘒤𗰄',15374:'𘒤𗸦'}
    for i,t in entries.items():
        assert w[i-1]['word']==t,i
    for pos,need in {'34A31a':['𗌘𗕄','𗌥𗃣'],'33B61a':['𗲤𗲀','𗶪'],
                     '6A42a':['𗨣','𗌇'],'24B75':['𘖑𗌇','𗗦'],'76B72a':['𗫕','𗉞𗗜'],
                     '20A32a':['𘚊','𗴺𘀟𘎜𗵳'],'三略刻⑥29B4':['𗦥𘓵','𗤄𗏶𗣟'],
                     '类林⑥7B3':['𗦔𘄱𘈫','𗤄'],'48B62a':['𗽗𗰄']}.items():
        assert any(pos in t['location'] and all(s in t['text'] for s in need) for t in e.values()),pos

    # Report competing matches, even where they yield no lexical support.
    pairs=defaultdict(list)
    for i,t in enumerate(w,1):
        if len(t['word'])==2:
            pairs[t['word']].append(i)
    by_shape=defaultdict(set)
    for x in z:
        by_shape[z[x]].add(x)
    controls=[]
    for x in sorted(z):
        if not z[x].startswith('𘨷'):
            continue
        for y in sorted(by_shape['𘢌'+z[x][1:]]):
            controls.append(['去首GAB',x,y,z[x],z[y],int(st(x)[3:]==st(y) and bool(st(y))),
                             ' '.join(map(str,pairs[x+y]+pairs[y+x]))])
    assert all(any(r[1:3]==[a,b] and r[5] for r in controls) for a,b in ['𘙦𗫕','𘘻𗤄','𘘰𗣗'])
    assert (len(controls),sum(r[5] for r in controls),sum(bool(r[6]) for r in controls))==(30,29,6)
    for x in sorted(idx['𘦳']):
        for y in sorted(by_shape[z[x].replace('𘦳','𘤬')]):
            controls.append(['𘦳换𘤬',x,y,z[x],z[y],int(st(x).replace('DCGCCQ','DCGCQ')==st(y) and bool(st(y))),
                             ' '.join(map(str,pairs[x+y]+pairs[y+x]))])
    for s in sorted(idx['𘦢']&idx['𘢸']):
        if z[s].startswith('𘢸'):
            controls.append(['渣字次件在首且有𘦢','𗌥',s,z['𗌥'],z[s],'',' '.join(map(str,pairs['𗌥'+s]+pairs[s+'𗌥']))])
    cases={r[0]:r for r in CASES}
    assert len(cases)==5 and len(q)==14 and cases.keys()|NOTES.keys()==q.keys() and not cases.keys()&NOTES.keys()
    notes=[]
    for x in sorted(q):
        more=sorted({n for t in pairs if x in t for n in pairs[t]})
        notes.append([x,z[x],st(x),q[x]['四栏'],' '.join(map(str,more)),
                      cases[x][4]+cases[x][5] if x in cases else NOTES[x]])
    check('hard14_controls','试法 参字 对字 参字构件 对字构件 笔码亦合 两序成词号',controls,save)
    check('hard14_notes','字 构件序 笔码 四栏 两字词序 考按',notes,save)
    check('hard14_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    print(len(q),len(cases),Counter(t[0] for t in controls))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    parser.add_argument('--write',action='store_true')
    if not __debug__:
        parser.error('Assertions required')
    args=parser.parse_args()
    run(args.inputs,args.write)
