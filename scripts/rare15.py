"""第十五轮七字。复核同一上字、同一汉译下的不同下字能否各供笔段。
N4522 选行依原页手录；不以《合编》N4522 栏倒填提案原码。
韩词典卷八第一页只据公开文字预览作校勘定位。未以 OCR 认西夏字。
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from loss11 import read, check, chars, U
from revisit import inputs

A='𗀦𗈖𗊲𗎪𗫘𗳰𘝝'
X,Y='𘓦𘓧'
HAN='https://dokumen.pub/8-l-5467251.html'
N45='https://www.unicode.org/wg2/docs/n4522.pdf#page='
# 字、N4522 原页、拟位、李号、索号、笔码。此处号码只属于所引行。
SAMPLES=[
    ('𗣐',289,'178E1','2746','3430','CCCQDBBMC'),
    ('𗥂',298,'1793C','3215','3432','CCCQABBCCQH'),
    ('𗦕',307,'1798F','2486','3431','CCCQABBCCBEA'),
    ('𗧫',316,'179E4','3634','3428','CCCQABBDCAAJC'),
    ('𗪑',334,'17A8A','3629','3429','CCCQABBDCEADCBE'),
    ('𗫘',341,'17AD2','','3449','CCCQABBABBBEABEAA'),
    ('𗫗',342,'17AD7','2883','3427','CCCQDBBABBBEABEAA'),
    ('𗻄',448,'17EC5','2445','3255','CCBEACCCQDBB'),
]

CASES=[
 ['𗫘','天窗两写各取一段','𗧫𗫗',
  '取𗧫首七码CCCQABB，接𗫗末十码ABBBEABEAA。前段把𘠌𘠁重分作𘠭，后段保留整件𘡩𘧀。',
  '词10779𗹨𗧫、10781𗹨𗫗同译天窗。N4522第316、342页两字第五码分作A、D。用前一字的首段可合第341页拟17AD2。若限同上字同译下的两个不同下字、前取首后取末且各至少四码，在七字中只本字合，供者也只此一对。另有草舍𗦕、𗻄，所共七码换位时原表也有A、D之别。',
  '《合编》已将𗫗写成与本字相同的笔码，只按此表便有整形重复。重分不等于已证异写。原提案分列索氏3427、3449，韵表却把3449系于𗫗，不能再计一次同音。试取两窗，不径补音义。','宽取']
]
NOTES={
 '𗀦':'按同上字同译的不同下字分供两端，不得。𗦕、𗻄虽有草舍义，𘤃前后互换，二字均不含𘢚，不能补出本字的下排。',
 '𗈖':'𘡘换𘣫全表只北𗈇对本字、贤𗘟对忠𗹐。北之切下𗕣与𗈄同接𗄈，词4035生怒、1233生怨。词4242𗖣𗈄叱责、4244𗖣𗙍责骂又共上字。但切下不供怒义，诸字同有的𘨆本字也没有，未取北、忠。',
 '𗊲':'同上同译的不同下字各供至少四码，无一组合可拼成OGCCQABEA。𘡅作𘡃只解中段。同一码串的分层仍有分别，不能把别字右旁左右两件径移为上下。',
 '𗎪':'以𗎧、𗄺、𗅔和本字配成四格，同换首件𘠐、𘠵。《同音》新5B23背隐、《圣立义海》①27B3皆有雀投水化𗎧𗄺，词2709译虫名。两书同一故事，仍不能推出𗅔与本字相连。N4522第146页韩号5829不能借读第564页李号5829。',
 '𗫘':'本字的拟位只有索氏3449。一对天窗之间还有词10780𗹨𗪑圈舍，也可供首七码，却换了汉译。先按词分组再对笔，才会把这个同形的候选排除。',
 '𗳰':'𗳩前后两件具备，添𘨷可合形。改从两字各取一端，未见同上同译而可兼供中段的一对。姓氏用字的声调不足以说明何以增此件。',
 '𘝝':'N4522第357页拟17B6E与第679页拟1875F同码。前者兼列李氏2006、2008两栏5087，后者另列2006年5998。两字在同一版本分立，不能因同码径合成一个字。'
}

def run(path,save):
    z,r,l,w,e=inputs(path)
    F={t['字']:t for t in json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']}
    old={t['字']for t in read('fourteenth')if t['分组']=='少'and t['级别']=='待证'}
    assert old==set(NOTES)==set(A)
    stroke={v['字']:v['笔画码']for v in read('strokes')}
    assert len(w)==18292 and w[10778]['word']=='𗹨𗧫' and w[10780]['word']=='𗹨𗫗'
    assert w[10778]['explanationCN']==w[10780]['explanationCN']=='天窗'
    assert w[10779]['word']=='𗹨𗪑' and w[10779]['explanationCN']=='圈舍'
    assert {v['word']for v in w[4241:4244]}=={'𗖣𗈄','𗖣𗈙','𗖣𗙍'}
    assert all('𘨆'in z[x]for x in '𗖣𗈄𗈙𗙍') and '𘨆'not in z['𗈖']
    assert w[1232]['word']=='𗈄𗄈' and w[4034]['word']=='𗕣𗄈'
    assert any(v[28]=='𗕣'for v in r['𗈇'])
    graphs=defaultdict(set)
    for x,form in z.items():graphs[form].add(x)
    def changes(a,b):
        return sorted((x,y)for x,t in z.items()for i,c in enumerate(t)if c==a
                      for y in graphs.get(t[:i]+b+t[i+1:],()))
    assert changes('𘡘','𘣫')==[('𗈇','𗈖'),('𗘟','𗹐')]
    assert changes('𘠐','𘠵')==[('𗄺','𗎧'),('𗅔','𗎪'),('𗆂','𗎮')]
    assert z['𗄺'][1:]==z['𗎧'][1:] and z['𗅔'][1:]==z['𗎪'][1:]
    assert w[2708]['word']=='𗎧𗄺' and w[2708]['explanationCN']=='蟲名'
    assert {'同音新5B23 背隐','立①27B3'}<={t['location']for t in e.values()if '𗎧𗄺'in t['text']}
    code={x:v.get('N4522笔画码','') for x,v in F.items() if x in U}
    assert set(x for x in z if '𘢌𘠌𘠁'in z[x])=={x for x,*_ in SAMPLES}-{'𗫘'}
    rows=[]
    for x,page,cp,num,sf,seq in SAMPLES:
        if num:
            assert F[x]['LFW']=='L'+num
            assert seq.replace('CCCQDBB','CCCQABB')==code[x]
        else:assert seq==stroke[x]
        rows.append([x,page,cp,num,sf,z[x],seq,code.get(x,''),r[x][0][9]if r[x]else '',N45+str(page)])
    check('rare15_window','字 页 拟位 提案李2008 提案索号 分件 提案原码 合编笔码 韵表索号 原页',rows,save)
    pairs=defaultdict(list)
    for i,t in enumerate(w,1):
        s=t['word']
        cn=t['explanationCN']
        if len(s)==2 and cn and cn not in ('?','—') and all(c in code for c in s):
            pairs[s[0],cn].append((i,s[1]))
    # Collapse repeated entries to their first word number before testing.
    pairs={k:{x:i for i,x in reversed(v)}for k,v in pairs.items()}
    choices=[(h,cn,i,x,j,y)for (h,cn),v in pairs.items() if len(v)>1
             for x,i in v.items() for y,j in v.items() if x!=y and code[x]and code[y]]
    trials=[]
    found=[]
    for u in A:
        s=stroke[u]
        for minimum in [4,5]:
            count=0
            got=[]
            for head,cn,a,x,b,y in choices:
                if u in (x,y) or len(code[x])<=minimum or len(code[y])<=minimum:continue
                count+=1
                cuts=[i for i in range(minimum,len(s)-minimum+1)
                      if i<len(code[x]) and len(s)-i<len(code[y])
                      and code[x].startswith(s[:i]) and code[y].endswith(s[i:])]
                if cuts:
                    got.append(x+y)
                    for i in cuts:
                        found.append([u,minimum,head,cn,a,x,b,y,i,s[:i],s[i:]])
            trials.append([u,minimum,len(choices),count,len(got),' '.join(sorted(set(got)))])
    assert {v[0]for v in found}=={'𗫘'}
    assert {(v[4],v[6])for v in found}=={(10779,10781)}
    assert {v[8]for v in found if v[1]==4}=={4,5,6,7}
    check('rare15_test','字 每端至少 候选词序 删本字与过短后 合序 供字',trials,save)
    check('rare15_hits','字 每端至少 词首 汉译 词一 前供 词二 后供 切位 前段 后段',found,save)
    # With both windows and their immediate neighbour, check original proposal codes.
    orig={x:line for x,*_,line in SAMPLES}
    same=[]
    for x in '𗧫𗪑𗫗':
        for y in '𗧫𗪑𗫗':
            if x==y:continue
            s=orig['𗫘']
            v=[i for i in range(4,len(s)-3) if i<len(orig[x])and len(s)-i<len(orig[y])
               and orig[x].startswith(s[:i]) and orig[y].endswith(s[i:])]
            same.append([x,y,' '.join(map(str,v)),int('𗪑'not in (x,y))])
    assert same[1][:3]==['𗧫','𗫗','5 6 7']
    check('rare15_three','前供 后供 依原页可切处 天窗同译',same,save)
    # The dictionary OCR interleaves two columns. Check the cited fanqie in a separate table.
    fq=[]
    for y in sorted(U):
        for v in r[y]:
            if v[27]in (X,Y)or v[28]in (X,Y):
                fq.append([y,v[21],v[27],v[28],l.get(y,'')])
    assert len(fq)==7 and all(v[3]==X for v in fq)
    assert ['𗋒','1.67.241','𗴿',X,'kjịj1']in fq
    assert any(t['location']=='文海刻①67B41b'and t['text'].startswith('𗋒')for t in e.values())
    assert F[Y]['西夏文詞典']=='第8冊 第1頁 第2個字頭' and F[Y]['LFW']=='L1334'
    assert F['𗅋']['释义']=='ɴᴇɢ' and l['𗅋']=='mji1'
    assert not any(Y in t['word']for t in w)and not any(Y in t['text']for t in e.values())
    check('rare15_lower','被切字 文海位 上 下 李音',sorted(fq,key=lambda t:t[1]),save)
    luck=[
        ['韩小忙《西夏文词典》世俗文献部分第八卷第1页','L.0556、L.1334','文字预览将左右两栏混在一起。L.1334邻行的识别文本作“声前不详”，疑当读声韵不详。另见幸作名词。','检索词L.1334。未核原页图版，不按OCR辨西夏字。',HAN],
        ['韩氏同页与《文海》','刻①67B41，1.67.241','所引位置在𗋒，切𗴿𘓦。韵表另六个下字也是悟，未见幸。','常用作反切下字一语应随悟栏，不能当幸字的韵证。',HAN],
        ['韩氏同页','不幸','OCR可辨mji及问号。否定词𗅋恰读mji1，可解释前半。','不可将mji移给幸，也不据此补写原书字形。',HAN],
        ['《论语·先进》','季康子问好学，颜回短命','可据季康子问定位。','《雍也》另有哀公问。汉文相近，不以两篇算作两条西夏音证。','https://zh.wikisource.org/wiki/論語/先進第十一'],
        ['《孟子·滕文公上》','滕定公薨，世子告然友','不幸至于大故，欲问于孟子。','核汉语句位。西夏译本原字待核。','https://zh.wikisource.org/wiki/孟子/滕文公上'],
        ['《孟子·离娄下》','齐宣王问旧君','预览似有不幸，随后说有故而去、君使人导之。','所比正文只作有故而去，没有不幸二字。须核所引传文及其夏译，不据以添例。','https://zh.wikisource.org/wiki/孟子/離婁下']
    ]
    check('rare15_luck','文献 位置 线索 判别 检索',luck,save)
    check('rare15_notes','字 构件序 笔码 同上同译对 考按',[[x,z[x],stroke[x],
          ' '.join(sorted({v[5]+v[7]for v in found if v[0]==x})),NOTES[x]]for x in A],save)
    check('rare15_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    print('choices',len(choices),'hits',len(found),'lower',len(fq))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
