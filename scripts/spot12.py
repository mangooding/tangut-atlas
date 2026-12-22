"""Twelfth pass. Compare whole donors, allographic changes and stroke boundaries.
The standard run checks the pinned local inputs. Add --proposal to repeat
the 2014 proposed-position control using pypdf and n4522.pdf.
"""
import argparse
from collections import defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
from few import variants
from loss11 import read, check, chars
from revisit import inputs

CASES=[
('𗝅','同一替换字的两写','𗝴𗂓','F11BC取前二件𘡩𘤻，F02EA取中件𘣜，合本字F11B2。',
 '若将𗂓换回F0002中件𘥤，正好还原供字𗝴。两写见聂氏I-200a、I-208a，后者又见英藏Or.12380/1843 (N)《杂字》12B4.03。刻①52B42b以北斗释𗂓。李栏斗tew1、覩tur1均为t起平声。',
 '《杂字》所见是还原对照形，供本字的一写只据聂氏。供字同声、调不能给本字定音。字形差由异写还是另造所致未定。','宽取'),
('𗬽','同外件的两栏对音与内件更换','𗭀','外件𘢗不动，内件𘠣𘢰两件换𘦢一件。',
 '克氏、西田两栏去掉调号，𗭀与本字同作ri̯ẹ、rǐẽ，外件组无第三字两栏同时相合。𗭀见词8512绫罗、《碎金》7B4。全表另外三对有相同更换。',
 '另外三对李音均异。𗬹也读rjɨj2，韵表旧号系于该字，缺这两栏，仍是竞争解释。只列同族换件，不能确定来自𗭀或转录调类。','宽取'),
('𗷒','两全形与隔件的余音','𗶲𗄼','按平面序取𗶲、𗄼两全形。第二、四件又成𘅄。',
 '谚语15A5两句末为来、逃。全表四件中，前二、后二、第二和第四件分别成字者五字。后二与隔件均读ja1韵调者只此一组。𘅄实作反切下字。以𗶲起首的九字有七字李音可核，均为t起平声。',
 '只预测tja1。谚语次序相反。按构件序取形，原字布局有变。另有𗔩也整取来，读ɣiẹj2。不能把供末当作传本反切。','宽取')]
NOTES={
'𗀦':'四件按前后各二件、另取二四件，不能像𗷒那样三处各得全字。𗺣的末两件仍须倒转，不能由反序单独定取法。',
'𗈖':'本组牵连最多。𗈇与之只差第二件。该位𘡘与𘣫没有从同一字两写取得的互换例。十九个须经本字的字不能反过来全作独立供字。',
'𗊲':'𘡅、𘡃的同码不能替代𘢌。纵准末组三笔的缩写，还须解释为何据其罪一词，未录新式。',
'𗍯':'𗍗所用AABB与本字ABB单看只差A，按件却为𘠨𘠁与𘠭的差别。未得以杈释黑或以黑释杈的原句。',
'𗎪':'连同异写，未见能借第三字两写把本字与另一整字相接的替换。旧用两个无式字拼成的两式仍并存。',
'𗏌':'合编索氏栏去调作lde。与其余同串字核形，未找到如𗬽那样同外件兼有两栏可比的字。未据此补声调。',
'𗫘':'索氏去调ngɪ̭ə̣与𗫗一致。两字中段𘠭和𘠌𘠁对换全表仅此一对。又有旧号同形异指问题，不能按同一条旧号重复取音证、形证。',
'𗳰':'省中得𗳩，不能由同框断定沿读。检查同头不同形的更换，仍未得𘨷入此位置的来由。',
'𗶒':'首件虽能展开，改用𗶑仍须再换尾。三件字的异写比较没有给出独立的末件更换对字。',
'𗺒':'可将𗺐或𗺓之末件依别字异写类推为𘤕，但两者义项不同，不能由同一结果判定梠楣从何取意。',
'𘓧':'𘓦末件由CCCQ试缩作CCQ，后取𗴛或𘇴内六笔，得通行笔码。缩写参F05DB，切内段未保留整件。两字与悟、幸未查到共词共句，幸无可比音。𘫿、𘤻在有笔码的23、70个收尾字中均作EACCQ，故不能据码判定F1537。只补笔形路径。',
'𘝝':'拟1875F与拟17B6E虽同码，未得同头异写的互换证据。𘪬独用的限制仍在，不以1997年本号码取音。'}
NOTES.update({a[0]:a[5] for a in CASES})

def run(p,save,proposal):
    Z,R,L,W,E=inputs(p)
    DB,ALT=variants(p/'few11var.html',Z)
    M={r[0]:r for r in json.load(gzip.open(p/'entries.json.gz'))['rows']}
    F={u['字']:u for u in json.loads((p/'tin6.json').read_text('utf-8-sig'))['characters']}
    T={r['字']for r in read('eleventh')if r['分组']=='少' and r['级别']=='待证'}
    G={r['字']:r for r in read('gate11')}
    assert T==NOTES.keys() and len(T)==15
    from few import difference
    notes=[]
    for x in sorted(T):
        peers=set()
        for h in DB[x]:
            for y,vs in DB.items():
                if x!=y and any(ALT.get(difference(h,v),{}).keys()-{x,y}for v in vs):
                    peers.add(y)
        notes.append([x,Z[x],G[x]['无式'],G[x]['牵连数'],G[x]['牵连字'],chars(peers),NOTES[x]])
    check('spot12_notes','字 构件序 无式 牵连数 牵连字 据别字两写可换 考按',notes,save)
    assert ALT['𘥤','𘣜']['𗂓']=='𗂓(F0002→F02EA)'
    assert '𘡩𘤻𘣜' in DB['𗝅'] and '𘡩𘤻𘥤' in DB['𗝴']
    assert {L['𗂓'],L['𗝴']}=={'tew1','tur1'}
    assert any(v['location']=='文海刻①52B42b'and '𘀏𗂓'in v['text'] for v in E.values())
    assert W[8511]['word']=='𗭄𗭀'
    assert any('碎金7B4'in v['location'] and '𗭄𗭀'in v['text'] for v in E.values())
    ix=defaultdict(list)
    for x in sorted(Z):ix[Z[x]].append(x)
    rows=[]
    for x,s in sorted(Z.items()):
        if len(s)!=4:continue
        for u in ix[s[:2]]:
            for v in ix[s[2:]]:
                for y in ix[s[1::2]]:
                    rows.append([x,u,L[u],v,L[v],y,L[y],sum(t[28]==y for rs in R.values()for t in rs)])
    assert len(rows)==5 and ['𗷒','𗶲','ta1','𗄼','lja1','𘅄','sja1',10]in rows
    assert any(v['location']=='谚语15A5'and v['text'][9::10]=='𗄼𗶲'for v in E.values())
    a=[L[y]for y in Z if Z[y].startswith(Z['𗶲'])]
    assert len(a)==9 and sorted(a)==sorted(['','','ta1','ta1','tə1','te1','twej1','twu1','two1'])
    check('spot12_cross','字 前二件 李前 后二件 李后 二四件 李隔 隔字作切下行数',rows,save)
    swap=[]
    for x,h in sorted(Z.items()):
        if '𘠣𘢰'in h:
            for y in ix[h.replace('𘠣𘢰','𘦢')]:
                swap.append([x,y,h,Z[y],L[x],L[y]])
    assert len(swap)==4 and [t[1]for t in swap if not t[5]]==['𗬽']
    check('spot12_swap','原字 换字 前形 后形 李前 李后',swap,save)
    def two(x):
        return [re.sub('[12]$','',M[x][7][i]) for i in (4,6)]
    assert [x for x in sorted(Z)if Z[x].startswith('𘢗')and two(x)==two('𗬽')]==['𗬽','𗭀']
    check('spot12_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    fortune(Z,ALT,L,W,E,F,save)
    if proposal:
        inspect_pdf(p,save)

def count(st):
    # One C lost from a donor at least eleven strokes long, then six strokes supplied.
    byhead=defaultdict(list)
    for x,u in sorted(st.items()):byhead[u[:-6]].append(x)
    base=[]
    for x,u in sorted(st.items()):
        if len(u)<11 or not u.endswith('CCCQ'):continue
        for y in byhead[u[:-4]+'CCQ']:
            tail=st[y][-6:]
            g=[v for v,h in st.items()if v not in (x,y)and tail in h[1:-1]]
            base.append([x,y,u,st[y],tail,len(g),' '.join(sorted(g)[:6])])
    return base

def cuts(st,x):
    q=st[x]
    rows=[]
    for j in range(3,len(q)-2):
        a=[k for k,h in st.items()if k!=x and q[:j] in h]
        b=[k for k,h in st.items()if k!=x and q[j:] in h]
        rows.append([j,len(a),len(b),' '.join(sorted(a)[:2]),' '.join(sorted(b)[:2])])
    assert all(not m or not n for _,m,n,_,_ in rows)
    return rows

def fortune(Z,ALT,L,W,E,F,save):
    st={x:t['N4522笔画码']for x,t in F.items() if x in Z and t.get('N4522笔画码')}
    st.update({t['字']:t['笔画码']for t in read('strokes') if t['字']in Z})
    st.update({t['字']:t['复核码']for t in read('gap11_scan')})
    st.update({'𗊳':'OGDCAJCMC','𗼤':'CCCQBABEAAAMC'})
    assert len(st)==5920
    for c,n in zip('𘫿𘤻',(23,70)):
        codas=[st[x][-5:]for x in Z if x in st and Z[x].endswith(c)]
        assert len(codas)==n and set(codas)=={'EACCQ'}
    assert W[9699]['word']=='𗴛𗄼' and W[13314]['word']=='𘇴𗣖'

    assert {k:st[k]for k in '𘓦𘓧𗴛𘇴'}=={'𘓦':'AABEAAACCCQ','𘓧':'AABEAAACCQOEACCQ','𗴛':'LBOEACCQAAB','𘇴':'KDBOEACCQB'}
    assert {k for k,v in st.items() if 'OEACCQ'in v}==set('𘓧𗴛𘇴')
    assert len(ALT['𘢌','𘡃'])==5 and ALT['𘢌','𘡃']['𗧠']=='𗧠(本表→F05DB)'
    for x,n in zip('𘓦𘓧𗴛𘇴','0556 1334 2331 0449'.split()):assert F[x]['LFW']=='L'+n
    check('spot12_cuts','切口 可供前 可供后 前例 后例',cuts(st,'𘓧'),save)
    check('spot12_drop','供首 合字 原码 合码 补段 可内取字数 前六字',count(st),save)
    rows=[]
    for y in '𗴛𘇴':
        for x in '𘓦𘓧𗐥𗇌𘜶𗼕𗨳':
            words=[str(i)for i,u in enumerate(W,1)if {x,y}<=set(u['word'])]
            ex=[u['location']for u in E.values()if {x,y}<=set(u['text'])]
            rows.append([x,L[x],y,L[y],' '.join(words),' '.join(sorted(ex))])
            if x in '𘓦𘓧':assert not words and not ex
    check('spot12_meet','对照 李音 供末 供音 同词 同段',rows,save)

def parse_pages(pages,save):
    codes={}
    # Skip the opening explanatory pages and radical index. Some glyphs
    # extract as U+0000 while others disappear. Rejoin broken stroke counts.
    pat=r'(?<![A-F0-9])(1[78][A-F0-9]{3})\s+(?:\x00\s+)?(.{0,77}?)\s*R\d{3}\s+([\d\s]+)\s*([A-Z\s]+)'
    for page in pages[48:]:
        for row in re.finditer(pat,page,re.S):
            h,ids,n,t=row.groups()
            t=''.join(t.split())
            if len(t)==int(''.join(n.split())):
                assert h not in codes
                codes[h]=t
    assert codes.pop('17000')=='H'
    assert set(codes)=={f'{i:05X}' for i in range(0x17001,0x187ee)}
    assert codes['184E7']=='AABEAAACCQOEACCQ'
    assert {k for k,v in codes.items() if 'OEACCQ'in v}=={'17D1B','181ED','184E7'}
    check('spot12_pdfcuts','切口 可供前 可供后 前例拟位 后例拟位',cuts(codes,'184E7'),save)
    check('spot12_pdf','供首拟位 合字拟位 原码 合码 补段 可内取字数 前六拟位',count(codes),save)

def inspect_pdf(p,save):
    from pypdf import PdfReader
    f=p/'n4522.pdf'
    assert sha256(f.read_bytes()).hexdigest()=='235b5480708c1541d8b93c6326744955d477995bfad549b5f0d700354ffbd408'
    r=PdfReader(f)
    parse_pages([page.extract_text()if i>=48 else ''for i,page in enumerate(r.pages)],save)

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--inputs',type=Path,required=True)
    a.add_argument('--write',action='store_true')
    a.add_argument('--proposal',action='store_true')
    v=a.parse_args()
    if not __debug__:a.error('Assertions required')
    run(v.inputs,v.write,v.proposal)
