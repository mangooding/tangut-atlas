"""Fourteenth pass. Run with --write to regenerate, otherwise verify.
West's 1997 index uses Mojikyo. Read numeric entries rather than Unicode Han proxies.
"""
import argparse
from collections import defaultdict
from hashlib import sha256
import gzip
import json
from pathlib import Path
import re
from few import variants
from loss11 import read, check, chars
from revisit import inputs

VAR='https://babelstone.co.uk/Fonts/Tangut_Variants.html'
XH='https://www.babelstone.co.uk/Tangut/XHZD_Index.html'
CASES=[
    ['𗏌','佛经异写省首与索氏同音','𗱈','虎𗱈从F063C省首得𘢌𘢷。依异写例，𘢌省作𘡃，𘢷展作𘠚𘠩。','F063C见B11.052《过去庄严劫千佛名经》57-55。前一改写另有五个字头，同经57-46即有F05DB，后一改写见英藏Or.12380/3875的𗋃、𘊝。合编索氏栏本字lde、虎lde2。𗃬与虎通行形末二件相同，也作lde2。','两次改写分见他字，同经和同藏号均不重复计证，未见本字原注。索氏同串另有李音lew1、lew2。𘂬全形即二字通行形之尾而读ꞏo1，不能从形径定音调。','宽取'],
]
NOTES={
    '𗀦':'依原序限在同一段连续替换两次，用别字的两写作中介，仍无可接上的整字。末件见多种草名，也见驱鬼者𗄥、𗗼，不能专指植物。',
    '𗈖':'两次改写可从北𗈇把𘡘经𘣂改作𘣫。两处均须借他字作证。李氏1997年本部首索引的电子本注明补入1555，音栏空，尚不能据北定音。',
    '𗊲':'按𘡅而不并𘡃，仍无两次同处换件可通的整字。首尾保留，删中件也不得全字。仅以𘡅的三笔相同不能确定本字的词义。',
    '𗎪':'从𗅔之𘠐经𘠁换作𘠵，末件𘩁不动。所换都是短笔组，且𗅔读nja̱2，与另一说的𗎩、𗮋所共k起不合，暂不取。',
    '𗏌':'索氏去调同串中，只有𗱈、𗃬收于𘤩𘢷。虎有F063C，恐未见对应写法。形近的食𗏏多末笔，李音śjɨ̣1不与虎合。',
    '𗫘':'李氏旧本索引2883读gjwɨr上声，归第五类。索氏3449又系于该条，不能作两个字头的独立音证。𘠭与𘠌𘠁依然不能用中介异写相接。',
    '𗳰':'中件𘨷见于遇、完、惊骇等字。未见与省去中件所得的𗳩同字两写，仍不能定所取义。对全部中介形再查无所得。',
    '𘝝':'1997年本部首索引5998有zjwị、2.60，但本字出自2006年表。没有两写可把𘪬与𗭴前两件相接，故不据旧号补音。'
}

def run(p,save):
    z,r,l,w,e=inputs(p)
    db,alt=variants(p/'few11var.html',z)
    M={a[0]:a for a in json.load(gzip.open(p/'entries.json.gz'))['rows']}
    F={t['字']:t for t in json.loads((p/'tin6.json').read_text('utf-8-sig'))['characters']}
    assert set(NOTES)==({t['字']for t in read('rare13_notes')}-{t['字']for t in read('rare13_cases')})
    assert '𘢷𘢌𘢷' in db['𗱈']
    assert alt['𘤩','𘢌']['𗱈'].endswith('F063C)')
    assert len(alt['𘢌','𘡃'])==5 and 'F05DB' in alt['𘢌','𘡃']['𗧠']
    assert set(alt['𘢷','𘠚𘠩'])==set('𗋃𘊝')
    assert z['𗏌']=='𘡃𘠚𘠩' and z['𗱈'][1:]==z['𗃬'][1:]==z['𘂬']=='𘤩𘢷'
    assert M['𗏌'][7][5]=='lde' and M['𗱈'][7][5]==M['𗃬'][7][5]=='lde2'
    assert l['𘂬']=='ꞏo1' and 'S3449' in r['𗫗'][0]
    assert not any(z['𗊲'][::2]==s for s in z.values())
    fan=[]
    for x in sorted(z):
        sof=M.get(x,[None]*7+[['']*6])[7][5]
        if re.sub('[12]$','',sof)=='lde' or z[x].endswith('𘤩𘢷'):
            fan.append([x,z[x],sof,l.get(x,''),'是' if z[x].endswith('𘤩𘢷') else '',
                        '是' if any(t.endswith('𘢌𘢷') for t in db.get(x,())) else ''])
    assert [v[0]for v in fan if v[4] and re.sub('[12]$','',v[2])=='lde']==['𗃬','𗱈']
    check('rare14_lde','字 分件 合编索氏 李音 收于原尾 有写法收于中间形',fan,save)
    links=defaultdict(dict)
    for (a,b),evidence in alt.items():
        if a and b:
            links[a][b]=evidence
    ix=defaultdict(set)
    for x,s in z.items():
        ix[s].add(x)
    bridges=[]
    for x,s in sorted((x,z[x])for x in NOTES):
        # Compare one contiguous interval only. No arbitrary deletion or insertion.
        for i in range(len(s)):
            for j in range(i+1,len(s)+1):
                a=s[i:j]
                for b,v in sorted(links[a].items()):
                    for c,q in sorted(links[b].items()):
                        if c==a:
                            continue
                        for y in sorted(ix[s[:i]+c+s[j:]]-{x}):
                            bridges.append([x,y,a,b,c,' '.join(sorted(v.values())),' '.join(sorted(q.values()))])
    assert [(v[0],v[1])for v in bridges]==[('𗈖','𗈇'),('𗎪','𗅔')]
    check('rare14_bridge','字 对字 本段 中介 他段 本段至中介 中介至他段',bridges,save)
    steps=[]
    for a,b in [('𘤩','𘢌'),('𘢌','𘡃'),('𘢷','𘠚𘠩')]:
        for y,form in sorted(alt[a,b].items()):
            steps.append([a,b,y,form,VAR])
    check('rare14_steps','原段 换段 字头 写法 出处',steps,save)
    source=(p/'few11xh.html').read_bytes()
    assert sha256(source).hexdigest()=='1b1bd0bade74c1ebfc282c5fc832c3df0a23fc5623ff5d1276197072752f261a'
    idx=[]
    for line in source.decode('utf-8-sig').splitlines():
        if any('>'+a+'</th>' in line for a in ('0556','1334','1555','2883','5998')):
            vals=re.findall('<t[dh][^>]*>(.*?)</t[dh]>',line.replace('&nbsp;',''))
            assert len(vals)==6
            idx.append([vals[-1],re.search('title="(M[0-9]+)"',line)[1],*vals[2:5],XH])
    assert [t[0] for t in idx]==['1555','5998','2883','0556','1334']
    assert idx[-1][2:5]==['','',''] and idx[-2][3:5]==['1.61','IX']
    check('rare14_index','夏汉1997号 旧字体号 索引音 调韵 类 来源',idx,save)
    x=F['𘓧']
    assert x['西夏文詞典']=='第8冊 第1頁 第2個字頭' and x['LFW 1997']==x['LFW']=='L1334'
    assert x['结构']=='⿲𘧛𘢔𘤻' and '𘧛𘢔𘤻' in db['𘓧'] and z['𘓧']=='𘧛𘢔𘫿'
    assert not x['文海 反切上字'] and not x['文海 反切下字'] and x['释义']=='幸'
    assert r['𘓧'][0][4]=='8.001.2' and r['𘓧'][0][22:24]==['?','0']
    assert all('𘓧' not in a['text'] for a in e.values()) and all('𘓧' not in a['word'] for a in w)
    notes=[
        ['1997年《夏汉字典》部首索引电子本','第311部，0556后列1334','0556有音、调韵和类别。1334三栏空白。','旧字体编码蔵是借码。不能抄成汉字藏或承前读。',XH],
        ['2008年《夏汉字典》英文索引','luck项0598、1334','可循1334查幸，另有𗟦同译。','索引依李氏而编，不能据另一字移音。','https://www.babelstone.co.uk/Tangut/XHZD_EnglishIndex.html'],
        ['合编转录','L1334',x['释义']+'，'+x['英文释义']+'。GX '+x['GX']+'，Miyake2019 '+x['Miyake2019']+'。','文海反切两栏空，问号不作音。','tin6.json'],
        ['韩小忙《西夏文词典》条目定位',x['西夏文詞典'],'韵表8.001.2，综合韵号问号、调栏0。','只核到合编及韵表的定位，未核原书条文。0不能解释为实际调值。','tin6.json、rhyme.csv'],
        ['异写表','U+184E7、F1537',x['结构']+'。末件与通行表𘫿异。','来源栏仍指XHZD-2008 #1334，没有单列写卷或读音。',VAR],
        ['词例与译文','18292词、7819例','原文无𘓧。译含幸的五例见rare13_luck。','检索范围限本项目底表，不能推为全部传世文献无字。','rare13_luck.tsv'],
    ]
    check('rare14_luck','资料 定位 实见 处理 核查处',notes,save)
    check('rare14_notes','字 构件序 同段经两次替换的对字 考按',
          [[x,z[x],chars(v[1] for v in bridges if v[0]==x),note]for x,note in sorted(NOTES.items())],save)
    check('rare14_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)


if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--inputs',type=Path,default=Path('../.tangut'))
    a.add_argument('--write',action='store_true')
    args=a.parse_args()
    if not __debug__:
        a.error('Assertions required')
    run(args.inputs,args.write)
