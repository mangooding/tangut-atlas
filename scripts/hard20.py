"""Controlled comparisons for U+17026 and U+184E7.
The added images and article are external inputs used for manual collation.
File hashes identify the copies checked; the readings are not imported
from neighboring characters or assigned to either missing head.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
from collections import defaultdict
from lex18 import load, read, check, spellers
from small18 import labels
from frames17 import source
from bridges import partition

A, B, LUCK, AWAKEN, UNK = '𘫿𘤻𘓧𘓦𗀦'
TY = 'https://www.babelstone.co.uk/Tangut/'
PENG = 'https://www.sinoss.net/uploadfile/2012/0528/20120528024657838.pdf'
FILES = [
    ('hard20tyA.jpg', TY+'TongyinA/Tongyin_A_51B.jpg', '22d482bbe3fd114be848348fd00e0ce0c586d70bf943613011fe1d0edea0ce44',
     '同音甲本51B，俄藏唐18/1，编号207。第四行第五字后分组，喜、甘在其后相邻。'),
    ('hard20tyB.jpg', TY+'TongyinB/Tongyin_B_52A.jpg', 'c0eb7457ff73c9005f118751ab4ecf988110eac923bfdad399d1b5c5cb272252',
     '同音乙本52A。首行第一与第七字后有圈，中间六字以喜、甘开头。两版相邻不拆成两条独立音证。'),
    ('hard20peng.pdf', PENG, '6d102a007c90780fa04af0bf5436a49b38cbaac966a806ab1e44e38caff1fbf5',
     '彭向前《孟子》西夏译本中的夏汉对音字研究。PDF页1据俄藏6738，页2至5据所列人名和位置。年代仅为推断。'),
    ('', 'https://dokumen.pub/8-l-5467251.html', '',
     '韩小忙《西夏文词典》世俗文献部分卷八，第1页，OCR混栏。查L.1334附近孟子3.5与20.3，行号与西夏字分开核对。'),
    ('', 'https://zh.wikisource.org/wiki/孟子/公孫丑下', '', '第二章，辞疾，后有公孙丑问。'),
    ('', 'https://zh.wikisource.org/wiki/孟子/滕文公上', '', '第二章，滕定公薨，然友告命。'),
    ('', TY+'TongyinLookup.html', '', '据魏安检字表所分版别、页与方格，格号自右至左、自上而下。'),
]
def run(folder,save):
    for file,_,sha,_ in FILES:
        if file:
            assert hashlib.sha256((folder/file).read_bytes()).hexdigest()==sha, file
    check('hard20_sources','文件 网址 SHA256 核对',FILES,save)
    z,r,w,e,s,_,_,ti,_=load(folder)
    db,_=labels(folder,z)
    ids=source(folder,z)
    records={t['字']:t for t in read('gate18')}
    changed={(t['禁字'],t['可免'])for t in read('late19_edges')}
    def required(x):
        return ''.join(y for y in records[x]['须经字']if (y,x)not in changed)
    fq={x:set(spellers(r,z,x))for x in z}
    def field(k,h):return ti.get(k,{}).get(h,'')
    def zh(k):return field(k,'释义')[:13]
    def form(k):return '/'.join(s[k]) if all(s[k]) and all('?' not in v for v in s[k]) else ''
    def cl(k):
        v=field(k,'同音')
        return v if '?'not in v else ''
    def numbered(k):
        # A flattened string can collapse a numbered class with the
        # position within an ungrouped list (e.g. D, item 93).
        n=field(k,'新版同音 小類')
        return cl(k) if str(n).isdigit() else ''
    def comp(k,j):
        if not form(k):return ()
        part=tuple(partition(s[k][i],col)[j]for i,col in enumerate((0,1,3,4)))
        return part if all(part)else ()
    onset={k:comp(k,0)for k in z}
    residue={k:comp(k,1)for k in z}
    def both(tag,x,y):
        return bool(tag[x]and tag[x]==tag[y])
    # Keep the structural description including direction. Neither a
    # reordered string nor an alternative font form is admitted here.
    ix=defaultdict(list)
    for k in sorted(z):ix[ids[k]].append(k)
    outer=[k for k in sorted(z)if len(ids[k])==8 and ids[k][0::2][:3]=='⿰⿱⿲' and len(z[k])==5]
    chains=[]
    for k in outer:
        for j in ix[ids[k][2:]]:
            for i in ix[ids[k][4:]]:
                v=i+j+k
                chains.append([i,j,k,ids[k],zh(i),zh(j),zh(k),*[s[x][0]for x in v],
                               *[records[x]['见组']for x in v],required(j),required(k)])
    assert len(outer)==29 and len(chains)==5
    assert [v[:3]for v in chains if ids[v[2]][1]=='𘤆']==[list('𗎓𗈋𗽺'),list('𗰞𗓰𗽼')]
    check('hard20_chain','无顶 加顶 再加左 全形 甲义 乙义 丙义 甲李 乙李 丙李 甲见 乙见 丙见 乙须经 丙须经',chains,save)
    with gzip.open(folder/'wenhai.json.gz')as f:
        heads={v['char']:v for v in json.load(f)['heads']}
    def wh(k):
        h=heads.get(k,{})
        return [h.get('pos',''),h.get('fanqie','')[:2],h.get('via','')]
    tube=sorted(x for x in z if '𘦢𘠢'in z[x])
    plain=[x for x in tube if ids[x].startswith('⿲') and len(z[x])==3]
    assert len(tube)==7 and len(plain)==5 and form('𗎓')
    equal=[x for x in plain if form(x)==form('𗎓')]
    assert set(equal)==set('𗎓𗖬𗿇𘊗')
    assert all(wh(k)[1:]==['𗴿𗾬','90.222'] for k in equal)
    assert wh('𗻛')[1:]==['𗕾𘝖','54.132'] and '𘦢𘠢'not in z[UNK]
    cold=[]
    for x in sorted(set(tube)|set('𗀦𗺣𗉝𗎒𗄻')):
        cold.append([x,ids[x],zh(x),form(x),cl(x),field(x,'旧版同音'),field(x,'新版同音'),
                     *wh(x),required(x)])
    check('hard20_cold','字 形 释摘 四读 小类 旧本 新本 文海位 切语 明切位 须经',cold,save)
    text=[]
    for k,t in sorted(e.items()):
        if not ('𗈋'in t['text']and '𗎓'in t['text']):continue
        def places(x):return ' '.join(str(i) for i,y in enumerate(t['text'],1)if y==x)
        text.append([t['location'],k,places('𗎓'),places('𗈋'),places('𗽺'),places(UNK)])
    assert len(text)==3 and not any(row[-1]for row in text)
    check('hard20_coldtext','位置 段号 寒冷格 冬格 冰格 所求字格',sorted(text),save)
    # U+184E7 has the two distinct final components in different
    # conventions. Other heads are ALWAYS indexed in the same fixed form.
    assert db[LUCK]=={'𘧛𘢔𘫿','𘧛𘢔𘤻'}
    left={x for x in z if A in z[x]and x!=LUCK}
    right={x for x in z if B in z[x]and x!=LUCK}
    assert not left&right
    stats=[];hits=[];special=set()
    for kind,one,two in [
        ('任位',left,right),
        ('首末',{x for x in left if z[x].startswith(A)},{x for x in right if z[x].endswith(B)}),
        ('末末',{x for x in left if z[x].endswith(A)},{x for x in right if z[x].endswith(B)})]:
        ns=[0]*12
        for x in sorted(one):
            for y in sorted(two):
                good=bool(form(x)and form(y))
                eq=bool(good and s[x]==s[y])
                same=bool(cl(x)and cl(x)==cl(y))
                cut=' '.join(sorted(fq[x]&fq[y]))
                ai=bool(eq and both(onset,x,AWAKEN))
                ar=bool(cut and both(residue,x,AWAKEN) and both(residue,y,AWAKEN))
                for j,v in enumerate((good,eq,ai,cl(x)and cl(y),same,fq[x]and fq[y],cut,ar,good and cut,good and same,numbered(x)and numbered(y),numbered(x)and numbered(x)==numbered(y))):
                    ns[j]+=int(bool(v))
                if kind=='任位' and (eq or same or cut):
                    hits.append([x,y,z[x],z[y],int(good),int(eq),int(ai),int(same),cut,int(ar),int(bool(numbered(x)and numbered(x)==numbered(y)))])
                    special.update([x,y])
        stats.append([kind,len(one),len(two),len(one)*len(two),*ns])
    assert stats[0][1:7]==[127,111,14097,9752,2,1] and stats[2][4:7]==[1216,0,0]
    assert stats[0][-1]==3 and stats[2][-1]==0
    print('pairs',stats,'hits',len(hits))
    check('hard20_tests','位次 从今 从旧 总对 四读全 四读同 兼悟母 小类全 小类同 切语全 共切 兼悟余音 四读全且共切 四读全且同类 数字小类全 数字小类同',stats,save)
    check('hard20_match','从今字 从旧字 今件所在 旧件所在 四读全 四读同 兼悟母 同小类 共切 兼悟余音 同数字小类',hits,save)
    assert [x+y for x,y,*rest in hits if rest[4]]==['𘅎𗗘']
    assert [x+y for x,y,*rest in hits if rest[7]]==['𘅩𗩟']
    group=sorted((k for k in z if cl(k)=='Ⅸ-105'),key=lambda k:field(k,'新版同音'))
    assert ''.join(group)=='𘅎𗗘𗗖𗗡𘄬𗗕'
    assert [x for x in group if '𘡔'not in z[x]]==['𘅎']
    scan=group+sorted(special-set(group))+[AWAKEN,LUCK]
    entries=[]
    for x in scan:
        entries.append([x,field(x,'LFW'),zh(x),ids[x],field(x,'结构'),cl(x),field(x,'新版同音 小類'),field(x,'新版同音 小類内順序'),field(x,'旧版同音'),
                        field(x,'新版同音'),form(x),field(x,'Cᵢ'),field(x,'韵类'),*wh(x),records[x]['见组']])
    check('hard20_group','字 李号 义摘 今排 另排 合串小类 新小类 新类内序 旧本 新本 四读 分类声母 韵类 文海位 切语 明切位 见组',entries,save)
    # Validate on other heads whose final item can be changed in the
    # very same way. Suppress the tested head in BOTH donor sets.
    controls=[]
    for x in sorted(left):
        if not z[x].endswith(A) or z[x][:-1]+B not in db[x]:continue
        def same_as(pool):
            return ''.join(y for y in sorted(pool-{x})if form(x) and s[x]==s[y])
        controls.append([x,z[x],z[x][:-1]+B,form(x),same_as(left),same_as(right)])
    assert len(controls)==17 and sum(bool(t[3])for t in controls)==15 and not any(t[4]or t[5]for t in controls)
    check('hard20_hold','字 今序 换末 四读 另从今件且同音 另从旧件且同音',controls,save)
    def segment(label):
        return [t['text']for t in e.values()if t['location']==label]
    def surname(i):return w[i-1]['word']
    assert not any(LUCK in t['text'] or UNK in t['text'] for t in e.values())
    assert not segment('孟子3.5')and not segment('孟子20.3')
    assert segment('孟子20.2')[0].endswith('𗅋𘓔') and zh('𘓔')=='忘'
    assert segment('孟子20.7')[0].startswith(surname(12419)) and surname(12419)=='𘂳𗰔'
    assert surname(15642)=='𘓖𗐾𘏼'and surname(14046)=='𘊽𗇊𘓖'
    sites=[
        ['孟子3.5','公孙丑下','辞疾','3','0306','公孙丑',15642,surname(15642),'4921 5646','查下一行孙、丑二字。此处无本段夏文，辞疾章为待核的汉文对应。'],
        ['孟子20.3','滕文公上','大故','5、4','2002','然友',12419,surname(12419),'5757 0997','上一行可核人名，词表二字复见同卷20.7段首。'],
        ['孟子20.3','滕文公上','大故','2','2002','滕定公',14046,surname(14046),'3835','定字彭表列3835，拟音thjij。词表第二字为3836，同音项相合。保留原号差异。'],
        ['孟子20.2','滕文公上','不忘','','','','','𗅋𘓔','','在录文段末。后字释忘。又见孟子37.6两次。不能用作幸。'],
        ['论语⑥4A7','先进','季康子问好学','','','','','','','现段止于问句，答语和字形仍须回查。'],
    ]
    assert segment('孟子37.6')[0].count('𗅋𘓔')==2
    assert field('𗇊','LFW')=='L3836' and field('𗇘','LFW')=='L3835'
    assert field('𗇊','GHC')=='thjij²' and field('𗇘','GHC')=='lhew²'
    assert [field(k,'LFW')for k in '𗐾𘏼𘂳𗰔']==['L4921','L5646','L5757','L0997']
    check('hard20_sites','查处 章 语境 彭文页 彭表位置 人名 词号 词表或录文 彭表所涉号 按',sites,save)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    args=ap.parse_args()
    run(args.inputs,args.write)
