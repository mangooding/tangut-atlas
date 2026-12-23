"""Recheck three early attestations. Only the contract is a paper manuscript.
The contract has conflicting dating elements (1184 or 1196). The bilingual
calendar is a dating control only. No graphs
are reconstructed from a translation. Positions within names follow West's
transcription in the order of the six people and buyer, not a line count.
"""
from hashlib import sha256
from html import unescape
import re
from nucleus15 import U, read, check, chars, argparse, Path

COIN='𘜶𗵐𘏨𘔭'
SEAL='𗣼𘇚𘕕𗤒𘔜𗌷𗰞𗵒'
NAMES=['𗵆𘎧','𗼨□𗘂','□□','𗘂𗿦𗯿','𗘂𗿦𘏨','𘞵𗘂','𗳩𘄄𗹙𘏨']
DEED=''.join(NAMES).replace('□','')
WEB='https://www.babelstone.co.uk/'
SOURCES=[
    ['钱','early19coins.html',WEB+'Blog/2007/01/tangut-coins.html',
     '大安宝钱面，魏安表 Da’an Baoqian，Zeno 1084','1076–1085',
     '随钱文年号分期，起年沿魏安此表，不定铸年。不取有争议的福圣钱。',
     'f8d6299b8bdfa08d8fe926f666fde913f7dcbe0eb2c6737a884fc15f5015c0ab'],
    ['印','west2020_10.html',WEB+'Twitter/Archive_2020.html#Status_1262822773770117121',
     '巴黎吉美博物馆首领印背，2020年5月19日19:09所录','1129',
     '正德三年。依魏安，分年款与姓名，不据姓名推定汉字。',
     '76925d42065054e96da00b633baedf2eff49c21ac0eed4141237c8dc6086bc19'],
    ['契','ink12.html',WEB+'Tangut/Huaya.html#IOM_5949_29',
     '俄藏5949-29，三月二十四日卖人口契，契内七名','1184或1196',
     '姓名依魏安转录，网页从甲辰定1184。另见下行。契尾署名、署职另见ink12，不合并。',
     '4f1e4008585c84d3f80b3c24b2383fe4d0ec843a778a1c51def6a91949fd7873'],
    ['契校','early19shi.pdf','https://xbbjb.ucass.edu.cn/__local/0/95/8C/F51FE0BE342023A060035AAEF20_AFB484EE_1AC283.pdf#page=4',
     '史金波《黑水城出土西夏文卖人口契研究》2014，页122、124、127','1184或1196',
     '页122年款移录乾祐甲辰二十七年，纪年与干支相违。页124考甲辰为乾祐十五年，若沿计至二十七年则为天庆三年。页127再列两说，非两件。',
     '594e6bd1675fd4acca4548b062a0981230de55ad04c636b3cf9929e1d9414d30'],
    ['历','early19cal.pdf','https://www.sinoss.net/uploadfile/2010/1130/10734.pdf#page=3',
     '黑水城夏汉合璧历日，彭向前、李晓玉2009，页52–56','1171年历，未计',
     '冬至与宿值订年，旧拟1047年不取。所引表为汉译，不将译文反填西夏字，也不将历年当作抄写年。',
     '987f10fd81cdfd4d45a6602e751c736ba11c92e73b467afe691e1ece57dcc586']
]

def extract(path):
    def load(i):
        raw=(path/SOURCES[i][1]).read_bytes()
        if i>=3:
            assert sha256(raw).hexdigest()==SOURCES[i][-1]
            return ''
        return raw.decode('utf-8-sig')
    def text(t):
        return ' '.join(unescape(re.sub('<[^>]+>','',t)).split())
    row,=[r for r in re.findall(r'<tr\b.*?</tr>',load(0),re.S)if 'DaanBaoqianCoin.jpg'in r]
    coin=''.join(re.findall(r'title="L[0-9]{4}">(.)</span>',row))
    assert coin==COIN and '1076-1085'in row and 'photo=1084'in row
    back=text(load(1).split('id="Status_1262822773770117121"',1)[1].split('<hr',1)[0])
    assert '正德三年'in back and '1129'in back and re.findall('[𗀀-𘟿]+',back)==[SEAL[:4],SEAL[4:]]
    block=load(2).split('id="IOM_5949_29"',1)[1].split('From right to left',1)[0]
    assert '1184'in block and '24th day of the 3rd month' in block
    assert re.findall(r'class="tangut">([𗀀-𘟿□]+)</span>',block)==NAMES
    load(3)
    load(4)
    return [text(row),back,text(block),'','']

def run(folder,save):
    snippets=extract(folder)
    check('early19_sources','类 文件 来源 定位 年代 取舍 底本SHA256 取段SHA256',
          [s+[sha256(t.encode()).hexdigest() if t else '']for s,t in zip(SOURCES,snippets)],save)
    g={r['字']:r for r in read('gate18')}
    rev=[(r['甲'],r['乙']) for r in read('gate18_pairs') if r['十七订']=='1'and r['先见']=='逆']
    assert len(rev)==29
    loop=next(r['仍阻'] for r in read('eighteenth_cycles')if r['取法']=='全')
    roles={r['字']:r['位置'] for r in read('ink12')}
    assert len(loop)==16 and set(COIN+SEAL+DEED)<=U
    spans={'钱':[('钱文',COIN)],'印':[('年款',SEAL[:4]),('姓名',SEAL[4:])],
           '契':list(zip(['名一','名二','名三','名四','名五','名六','买主'],NAMES))}
    rows=[];summary=[]
    for key,parts in spans.items():
        i=0;length=len(rows)
        for name,w in parts:
            for pos,x in enumerate(w,1):
                i+=1
                hit=g.get(x,{})
                as_source=chars(y for a,y in rev if x==a)
                as_target=chars(a for a,y in rev if x==y)
                overlap=int('IOM_5949_29'in roles.get(x,''))if key=='契' and x in U else ''
                rows.append([key,i,name,pos,x,'U+%X'%ord(x)if x in U else '',
                             hit.get('见组',''),int(x in loop)if x in U else '',as_source,as_target,
                             hit.get('须经字',''),hit.get('牵连字',''),overlap])
        current=rows[length:]
        valid=[r for r in current if r[4]in U]
        word={r[4]for r in valid}
        summary.append([key,len(current),len(valid),len(word),*[chars(x for x in word if g[x]['见组']==k)
                         for k in '瓜碑牌珠'],chars(x for x in word if not g[x]['见组']),
                         chars(word.intersection(loop)),chars(word.intersection(''.join(a+b for a,b in rev)))])
    assert len(rows)==31 and sum(r[4]=='□'for r in rows)==3
    check('early19_at','类 顺位 段 段内位 字 码位 原见组 在循环组 为逆甲时乙 为逆乙时甲 须经 牵连 同字见本契尾',rows,save)
    check('early19','类 计格 存字次 字种 瓜 碑 牌 珠 旧未见 在循环组 逆序端',summary,save)
    print(summary)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    args=ap.parse_args()
    run(args.inputs,args.write)
