"""Check the twelve least witnessed entries remaining after the twelfth pass.

Run from tangut-atlas with python scripts/rare13.py [--inputs ../.tangut] [--write].
Word numbers start at one. The old Chinese glosses in SOURCES were checked
by hand. No Chinese translation is counted as a Tangut occurrence.
"""
import argparse
from collections import defaultdict
from hashlib import sha256
import gzip
import json
from pathlib import Path
from extend import split
from loss11 import read, check, chars
from revisit import inputs


SOURCES = [
    ['幸、杏','《御定音韻闡微》卷十，匣二，杏、幸条','分列《廣韻》何梗切、胡耿切，所引《集韻》同作下梗切。依后书转引，不能代西夏音。','https://zh.wikisource.org/wiki/御定音韻闡微_(四庫全書本)/卷10'],
    ['梠','《釋名》卷五，釋宮室第十七，梠条','以「緜連榱頭使齊平」说明其用。只取汉释所指的实物关系。','https://zh.wikisource.org/zh-hant/釋名_(四部叢刊本)/卷第五'],
    ['𘓧','Andrew West, English Index to Li Fanwen’s 2008 Tangut Dictionary, luck','0598、1334同列。属李氏辞书的索引，不能另算一部辞书。','https://www.babelstone.co.uk/Tangut/XHZD_EnglishIndex.html'],
    ['𘓧','Andrew West, BabelStone Tangut Yinchuan Variants, 184E7','F1537标作⿲𘧛𘢔𘤻，出处仍是XHZD-2008 #1334。','https://babelstone.co.uk/Fonts/Tangut_Variants.html'],
    ['𘴗','N5217R2 §4.23，18D17','《五音切韻》形⿰𘣑⿱𘡩𘡰，须与𗶒区别。','https://www.unicode.org/wg2/docs/n5217r2-Tangut-components-ideographs.pdf'],
]
CASES = [
    ['𗍯','二与末的倒取','𗍫𗅹','取二的首件𘠭，倒取末的后二件𘤘𘢌。','词2506𗍫𗀄两端、2572𗍫𘊲二份。文海刻①16B63a以𗅹释末。《聪颖诗》6B5有𗅹𘂴𗍫，因试以分成两端说丫杈。','诗中二指本、末两项，并非数丫枝。要倒取，且𗋜、𗍗、𗿸末二件本可顺取。只作会意猜测。','宽取'],
    ['𗶒','同首两邻的声母','𗶑𗶅','取𗶑前二件、𗶅末件，首尾仍与𗶅同。','前二件、一三件各同的可读邻字分别是𗶑 tśiwo2、𗶅 tśjụ1。全表符合两路各只一字且同声母的另两例，𗀬、𗐞皆合。','试拟tś-。同前二件的𘴗无李音，未能排除。另两例太少，规则由此例提出，不能据以定韵调或造字方向。','宽取'],
    ['𗺒','续与条椽','𗺓𘕵','取续之首𘤂、条之末𘤕。','文海刻①48B11a、词14578有𘎐𗺓连续。刻①54A13a互释枝条的𘐵、𘕵、𗚋同末件。《律令》⑮44B4及词16446有𘕵𗚍条椽。《释名·释宫室》记梠连椽头使平。','由汉释梠引申为连椽的木条。若专取门楣义，前件的依据减弱。条椽连文不证明本字出现，也不能排除并举两物。','宽取'],
    ['𘓧','悟、杏、庆三处取件','𘓦𗞠𘅝','依通行分件取悟首𘧛、杏第三件𘢔、庆首𘫿。','词17567大幸、17573大庆，11173有福、12880有庆。喜庆二字同首件𘫿，连同悟、福，李音均l起。另一说据《集韵》杏、幸同切，以《律令》⑦19B9杏黄之杏试作借音。','释义从李氏幸出。年号、同位及汉字同切均不能定音。l起和借杏音是相竞假说。悟须经幸，只能互释。F1537末件另作𘤻。','宽取'],
]
NOTES = {
    '𗀦':'无同长度只换一件的字。省任一件所得三件，顺逆都无独立全形。旧拟𗺣还须调换末段。',
    '𗈖':'《西夏陵墓残碑粹编》为词典标出的出处。本次未核到足供定音的原拓。等长只换一件仅北𗈇，不能用责骂义反推其声。',
    '𗊲':'等长换一件、省一件取正逆全形均无例。拟位172A0的笔码OGCCQABEA不能说明罪义。',
    '𗍯':'首件见二𗍫、俱𗍱，二字又组成词2599双双。末二件逆读也得𘁂，李音ꞏja2，与顺序𗋜 tsja2同韵调。另有𗍗、𗿸均we2。须防据所求之义择音。',
    '𗎪':'同首的𗎧、𗎩与同末的𗅔、𗮋、𘈞、𘕏分列两组。𗎩与𗮋均k起，李音kia1、kiew2的余音和调类有别，未见本字的独立音证。',
    '𗏌':'省尾倒序得𘂪一、单，李读dzjij2。无同长一换可为中介，未得与旧录lde相应的解释。',
    '𗫘':'按本表𗫘的拟位17AD2笔码与𗫗的合编笔码相同，分作𘠭或𘠌𘠁。后者据L2883，韵表又收S3449，旧号不能当两条证据。',
    '𗳰':'省中顺读𗳩ꞏo1，省末倒读𘘪tow1。两条都可到全形，只有调同。倒读字与供余件字未见共词。',
    '𗶒':'两个可读邻字的声母相合，反切只见于𗶅。另据N5217R2 §4.23，《五音切韵》𘴗所用末件为𘡰。全表𘡰换𘤻只此一对，不能径并。',
    '𗺒':'《律令》⑮29B3还以𘕵计成捆的枝条。前件另见绝、增等字，不能专训续。词10883、14578支持续义。未定“梠”与英语门楣译义孰先。',
    '𘓧':'L1334与L0598𗟦同见luck项。韩氏8.001.2仅作书目定位。五条译有幸的句子都无本字。𘓦、𗅋、𘅍同见律令⑧25A8也能各供一件，语义却是悟、不、时。不能由三件齐备定取法。𘈢襟第4至10笔AABEAAA虽对得首件，且与𘅎喜李音仅调异，但内截无义据。',
    '𘝝':'同末件可换者多，𘪬仍无第二个整件载体。拟1875F与17B6E同笔码，不据此合并。',
}


def consonants(z, l, save):
    # Hide each target, then find *other* readable neighbours for each axis.
    def ini(y):
        return split(l.get(y, ''))[0]
    ix = defaultdict(set)
    for y, s in z.items():
        if len(s) == 3 and ini(y):
            ix[0, s[:2]].add(y)
            ix[1, s[::2]].add(y)
    rows = []
    for x, s in sorted(z.items()):
        if len(s) != 3:
            continue
        a, b = ix[0, s[:2]] - {x}, ix[1, s[::2]] - {x}
        if len(a) == len(b) == 1:
            u, v = next(iter(a)), next(iter(b))
            guess = ini(u) if ini(u) == ini(v) else ''
            rows.append([x, s, u, l[u], v, l[v], guess, l.get(x, ''), ini(x)])
    assert len(rows) == 69 and sum(bool(t[-1]) for t in rows) == 64
    assert [(r[0], r[6], r[-1]) for r in rows if r[6]] == [
        ('𗀬','th','th'), ('𗐞','tś','tś'), ('𗶒','tś','')]
    check('rare13_cross','字 构件序 同前二 李甲 同一三 李乙 一致预测 本音 实见声母',rows,save)

def run(p, save):
    z,r,l,w,e = inputs(p)
    f = {t['字']:t for t in json.loads((p/'tin6.json').read_text('utf-8-sig'))['characters']}
    d = {t['form']:t for t in json.load(gzip.open(p/'tdo5.gz'))}
    assert sha256((p/'tdo5.gz').read_bytes()).hexdigest()=='a8180aa7b71614485f8e40c39a261d023f86cfa427a50e07d0c1c1e969099ccc'
    assert len(z)==5989 and len(w)==18292 and len(e)==7819
    assert set(NOTES)=={v['字'] for v in read('twelfth') if v['分组']=='少' and v['级别']=='待证'}
    assert z['𗍯']==z['𗍫'][0]+z['𗅹'][:0:-1]
    assert z['𗶒']==z['𗶑'][:2]+z['𗶅'][-1] and z['𗶒'][::2]==z['𗶅'][::2]
    assert z['𗺒']==z['𗺓'][0]+z['𘕵'][-1]
    assert z['𘓧']==z['𘓦'][0]+z['𗞠'][2]+z['𘅝'][0]
    assert z['𘓧']==z['𘓦'][0]+z['𗅋'][1]+z['𘅍'][0]
    assert z['𘴗']=='𘣑𘡩𘡰' and not l.get('𘴗')
    assert l['𗞠']==l['𗺁']=='xiəj2' and z['𗞠'][1:]==z['𗺁']
    assert {z[x][-1] for x in '𘐵𘕵𗚋'}=={'𘤕'}
    assert all(split(l[y])[0]=='l' for y in '𘅎𘅝𗼕𘓦')
    assert f['𘓧']['LFW']=='L1334' and f['𗟦']['LFW']=='L0598'
    assert r['𘓧'][0][4]=='8.001.2' and r['𘓧'][0][22:24]==['?','0']
    assert d['𘓧']['reading']=='?' and not d['𘓧']['examples']
    assert not any('𘓧' in t['word'] for t in w) and not any('𘓧' in t['text'] for t in e.values())
    assert 'S3449' in r['𗫗'][0]
    st={t['字']:t['笔画码'] for t in read('strokes')}
    assert st['𗫘']==f['𗫗']['N4522笔画码']
    assert st['𘓧'][:7]==f['𘈢']['N4522笔画码'][3:10]=='AABEAAA'
    assert l['𘈢'][:-1]==l['𘅎'][:-1] and l['𘈢']!=l['𘅎']
    assert split(l['𗎩'])[0]==split(l['𗮋'])[0]=='k'
    assert not any('𘘪' in t['word'] and any('𘦜' in z.get(x,'') for x in t['word']) for t in w)
    for n,word in [(2049,'𗋜𘎢'),(2506,'𗍫𗀄'),(2572,'𗍫𘊲'),(2599,'𗍱𗍫'),(10883,'𗺓𗺓'),(14578,'𘎐𗺓'),(16446,'𘕵𗚍')]:
        assert w[n-1]['word']==word
    for loc,word in [('文海刻①16B63a','𗅹'),('聪颖诗6B5','𗅹𘂴𗍫'),('文海刻①48B11a','𘎐𗺓'),
                     ('文海刻①54A13a','𘐵𘕵𘃞𗛆𗚋'),('律令⑮44B4','𘕵𗚍'),('律令⑮29B3','𘕵'),
                     ('律令⑦19B9','𗞠𗘩'),('文海刻①18B72b','𗞠𗛁'),('文海刻①68A31a','𘓦')]:
        assert any(t['location']==loc and word in t['text'] for t in e.values()), loc
    assert any(t['location']=='律令⑧25A8' and set('𘓦𗅋𘅍')<=set(t['text']) for t in e.values())
    obs=[]
    for n in [3065,17567,17573,11173,12880,15827,15837,12041,12860,5274]:
        a=w[n-1]
        obs.append(['词'+str(n),a['word'],a['explanationCN'],''.join(x for x in a['word'] if x in '𘓧𘅝𘅎𗼕𗞠𗐥𗇌')])
    assert [v[1]for v in obs]==['𗐥𗇌','𘜶𗼕','𘜶𘅝','𗼕𗿷','𘅝𗿷','𘓺𗼕','𘓺𘅝','𘀄𘅝','𘅎𘅝','𗞠𗘩']
    for t in sorted(e.values(),key=lambda v:v['location']):
        if any(set(i['text']) & set('幸倖') for i in t['translations']):
            obs.append([t['location'],t['text'],'译含幸或倖',''.join(x for x in t['text'] if x in '𘓧𗼕𗟦𗐥𗇌𗍵𘄴')])
    assert len(obs)==15
    check('rare13_luck','位置 西夏文 检索义 项内对读字',obs,save)
    stats=[]
    for part in '𘧛𘢔𘫿':
        for place,match in [('任位',lambda s:part in s),('首位',lambda s:s.startswith(part)),('末位',lambda s:s.endswith(part))]:
            group=[x for x,s in z.items() if match(s)]
            onset=[split(l.get(x,''))[0] for x in group]
            stats.append([part,place,len(group),sum(map(bool,onset)),onset.count('l'),onset.count('x'),chars(x for x in group if l.get(x)=='xiəj2')])
    assert stats[0][2]==2 and stats[3][2]==50 and stats[6][2]==128
    check('rare13_parts','构件 位置 字数 李声母可分 l起 x起 李音同杏',stats,save)
    notes=[]
    for x,note in sorted(NOTES.items()):
        s=z[x]
        others=chars(y for y,h in z.items() if len(h)==len(s) and sum(a!=b for a,b in zip(s,h))==1)
        drop={s[:i]+s[i+1:] for i in range(len(s))}
        forward=chars(y for y,h in z.items() if h in drop)
        back=chars(y for y,h in z.items() if h[::-1] in drop)
        notes.append([x,s,others,forward,back,note])
    check('rare13_notes','字 构件序 等长一换 省一顺取全形 省一倒取全形 考按',notes,save)
    check('rare13_sources','字 出处 核对 链接',SOURCES,save)
    consonants(z,l,save)
    check('rare13_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    if not __debug__:
        parser.error('Assertions required')
    run(args.inputs,args.write)
