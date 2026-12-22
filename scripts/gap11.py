"""Eleventh-round graphic audit. Run python scripts/gap11.py --inputs ../tangut-inputs.

The readings in LOC and CASES are editorial, not machine discoveries.
LOC aligns N4522 with modern sources by dictionary number, never solely
by hexadecimal position. See https://www.unicode.org/wg2/docs/n4522.pdf
pp. 133, 458–459 and the pages listed. Compare the pinned TangutIDS,
tin6 and corpus editions. No change to prior published counts.
"""
import argparse
import json
from collections import defaultdict
from itertools import product
from pathlib import Path

from extend import read
from revisit import inputs, STOP2
from seventh import check

# Unicode head, proposed position, printed page, source number and strokes.
# The code strings follow the proposal including instances where a different
# glyph boundary is now preferred. Only the audit pool below is substituted.
LOC = """𗀦 17027 53 S1968-0077 AABODABECCBEA
𗀿 17040 56 L2008-1895 BABFAAP
𗃧 170E8 73 L2008-2309 OAABBBEABF
𗈖 17216 106 L2008-1555 EAAGBBBCCCQAMC
𗊲 172A0 120 S1968-4313 OGCCQABEA
𗏌 173BA 150 S1968-5596 CCQDCAAB
𗏛 173C9 152 L2008-2072 CCQACCQBAMC
𗕁 17530 189 L2008-5068 DCBDCABEABFC
𗗭 175E5 208 L2008-5984 GCBAAAABEDCGCCQ
𗛫 176E5 235 L2008-4404 ABBBBEAAKDBBB
𗢡 1789B 281 L2008-2578 CCBBEANDABFC
𗥙 17953 300 L2008-3214 CCCQCBBCCQH
𗫘 17AD2 341 S1968-3449 CCCQABBABBBEABEAA
𗬄 17AFF 346 L2008-3097 CCCQLDDCCQ
𗬱 17B2B 350 L2008-2318 CCQODCCCQAMC
𗳰 17CF0 398 S1968-5397 GCCQGABCCCQDCAMCD
𗼣 17F22 458 L2008-2338 CCCQBAACCQAMC
𗼧 17F27 459 L2008-6037 CCCQBABBEABEAA
𘑚 1845B 597 L2008-1016 EAABBEI
𘓧 184E7 612 L2008-1334 AABEAAACCQOEACCQ
𘖡 185A2 632 S1968-2589 DCGABBBEAHGBB
𘝝 1875F 679 L2006-5998 DCABCCQCQAMC
𘟘 187D9 692 L2008-1041 ABECCCQCCQCQGBEAA"""
CASES=[
    ('𗢡','遗言、留言与君命','𗢠𘒩𘆨',
     '𗢠首𘢉，𘒩中𘡒，𘆨末𘤔。三列顺取。',
     '词5880𗢠𗢡、5882𗢡𘒣俱作遗言。15354𘒣𘆨留言又在刻①71B52b原条。14175、14176君命以𘒣、𘒩相替，11907、11908又作敕言、敕命。借命字补中列。',
     '原条只写𘒣，未见以𘒩换入遗言。𗖸也可供中件，见词4280。首件还可取刻本本条的𗢖。','留取'),
    ('𗼣','宗姓条与切上','𗦻𗏨𗙴',
     '依N4522第458页拟17F22，取𗦻中CCCQB、𗏨第7至11码AACCQ、𗙴末AMC。',
     '李2338。刻①89B12a宗条见𗦻、𗙴，①84A32a有𗼣。词11230𗼣𗙴宗姓。原切𗏨𗂮。所取中段相当于𘠊𘡃。',
     '切上所取跨𘣟和𘢒的界线，姓字的AMC只占𘡧一部分。不可把刻①60B61a释旺条与宗条相混。','留取'),
    ('𗼧','帝闻与赏赐','𘋨𗙀𗓁',
     '依N4522第459页拟17F27，𘋨末𘤅、𗙀中𘠬、𗓁中𘧀，码CCCQB、ABB、EABEAA。',
     '李6037。词14167𘋨𗼧帝敕。《立》⑤15B5b帝闻、赏粮处写𘋨𗓁𘌎𗙀。4568赏赐、11906敕赐同下字𘈈。瓜州年款的赐亦作𗙀。',
     '引文无𗼧，须略去第三字并对调闻、赏。赏与敕不能等同。笔码另能从钟字内截取右段，字义不合。','宽取'),
    ('𘖡','共上件换下列','𘖩𘖯',
     '上层保留𘨝，下层左取𘖩最右𘡑，右取𘖯下左𘡔。后字另可取𘖮。',
     '同上件、下层左右并列的字中，𘡑在最右仅𘖩，𘡔在最左仅𘖯、𘖮。后两字同见词16571鑊焦。省去原来下层其余部分。',
     '索2589，N4522第632页拟185A2。两列移位，未见同词或同音证明。本案只拟字形，不补本字读音及词义。','宽取'),
    ('𗕁','成长与子字的省中','𘍣𘁮',
     '取𘍣首三码DCB，𘁮去中𘢌，留𘤜、𘡭。',
     '词3893𗕁𘍣，刻①15A42a、61B52a两条均以𘞵𗧬长大为训。词12258父子、12259母子所用𘁮，是三件字中唯一首末能依序补全的字。',
     '𘍣的首三码只占𘦫一部分。子与长大是义类相近，尚无明文用子字释本条。','宽取')]
NOTES={
    '𗀦':'𗺣并有末两件却为倒序，另需上横及𘠱。索77未检得本字词。',
    '𗀿':'表中𘥧独见。借𗁄“疲倦”只得BFAA，前后两端仍不合。',
    '𗃧':'𗴽富字去下左可留𘣍𘢱。两条互见的怙恃，刻①70B51a、58B62a，都不能指出用富字的理由。',
    '𗈖':'李1555四件，二段须有连续前二件、末二件或三件。改依笔码可成，不足以证明位置相同。',
    '𗊲':'索4313，异写中𘡅、𘡃有别。相同的CCQ不足以确定用哪个构件，缺另一条音义限制。',
    '𗏌':'索5596。拟173BA与今码位有别。切在第三码后正合𘡃边界，后段DCAAB未得𘠚𘠩两件连用的供字。',
    '𗏛':'词2912文令，下字𗯦码DCEAABFA，无从补AMC。改取释文中的提示字𗫂，不能说明为何姓字如此组合。',
    '𗗭':'𗖞能给末件，𗙲亦并有𘡤𘦳。后者训珞络网，与词4406奉随不相应。',
    '𗛫':'𘜲凉字为上、下右两件。取𗊣末BEAA可补下左，但须截开𘧀。词5469指口腔，刻③11B52b又未见这两字。',
    '𗥙':'𗢼已具首尾，借斑色字𗎿可补中件。刻①31A72b言马中之巧，没有言毛色。',
    '𗫘':'𗪒内有首尾，须另添两件。索3449未见取内字的用例。',
    '𗬄':'𗫸已具前后件，仍须省末并添中。词8358重言不给另一个字头，且异写会改变首末件。',
    '𗬱':'𗤶心、𗊞正可以合出CCQODCCCCQ，须减一C。末段AMC虽可从𗫂截取，未能解释为何取此常字。',
    '𗳰':'𗳩有首尾，𘘪的前两件倒序才合。索5397无本字词例可以定取法。',
    '𘑚':'词3587雨衣、8068雨露的两前字不共首段。末码I也无法独立充作三笔一段。',
    '𘓧':'首件仅𘓦另有。律令⑧25A8可连缀𘓦、𗅋、𘅍三件，但原文说主持者不问父母时，非释幸。仅作误合对照。',
    '𘝝':'拟1875F与17B6E同码，李2006第5998号作前者。两形同码不等于可直接代换。',
    '𘟘':'词14762砧可取𘏜末，切上𗿉可供CCQCQ。词16752的𘘃仅有ABE，仍缺CCCQ。'}

def cuts(seq,st,x):
    out=[]
    for j in range(3,len(seq)-2):
        a,b=seq[:j],seq[j:]
        u={y for y,t in st.items() if x!=y and a in t}
        v={y for y,t in st.items() if x!=y and b in t}
        n=len(u)*len(v)-len(u&v)
        if n:out.append((j,n))
    return out


def run(base,save):
    z,R,_,words,E=inputs(base)
    U=set(z)
    X={r['字']:r for r in read('tenth') if '缺段'in r['上轮所缺']and not r['途径']}
    entry={x:(p,i,s,c) for x,p,i,s,c in (v.split() for v in LOC.splitlines())}
    assert len(X)==23 and X.keys()==entry.keys()
    raw={r['字']:r for r in json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']}
    st={x:t['N4522笔画码']for x,t in raw.items() if x in z and t.get('N4522笔画码')}
    st.update({t['字']:t['笔画码']for t in read('strokes') if t['字']in U})
    assert len(st)==5920
    for t in read('strokes'):
        if t['字'] in X:
            assert entry[t['字']]==tuple(t[k]for k in ['拟位','页','来源号','笔画码'])
    for x in X:
        if x in raw:
            assert raw[x]['LFW'][1:]==entry[x][2][-4:]
    fresh=st|{x:a[-1] for x,a in entry.items()}
    assert {x for x in st if st[x]!=fresh[x]}==set('𗼣𗼧')
    # Avoid spurious matches from the two source entries that still carry
    # the *entire* restored target. Local donor corrections only, including
    # N4522 p.121 (172A1), p.458 (17F23).
    donor_code={'𗊳':('L6036','172A1',121,'OGDCAJCMC'),'𗼤':('L2340','17F23',458,'CCCQBABEAAAMC')}
    assert {y for y,q in st.items() if any(fresh[x]in q for x in '𗼣𗼧')}==donor_code.keys()
    for y,(number,_,_,c) in donor_code.items():
        assert raw[y]['LFW']==number
        fresh[y]=c
    assert not any(fresh[x] in fresh[y] for x in '𗼣𗼧'for y in set(fresh)-{x})
    assert st['𗼣']=='CCCQBOGDCAAB' and st['𗼧']=='OGOCCQEABEDCAMCD'
    assert fresh['𗦻'][6:11]+fresh['𗏨'][6:11]+fresh['𗙴'][-3:]==fresh['𗼣']
    assert R['𗼣'][0][27:29]==['𗏨','𗂮']
    assert z['𗢠'][0]+z['𘒩'][1]+z['𘆨'][-1]==z['𗢡']
    assert z['𘋨'][-1]+z['𗙀'][1]+z['𗓁'][1]==z['𗼧']
    assert fresh['𘋨'][-5:]+fresh['𗙀'][4:7]+fresh['𗓁'][3:9]==fresh['𗼧']
    assert fresh['𗼧'][5:] in fresh['𗙘']
    assert fresh['𘍣'][:3]+fresh['𘁮'][:5]+fresh['𘁮'][-4:]==fresh['𗕁']
    assert z['𘁮'][::2]==z['𗕁'][1:]
    assert z['𘓦'][0]+z['𗅋'][1]+z['𘅍'][0]==z['𘓧']
    assert all(words[i-1]['word']==w for i,w in [
        (5880,'𗢠𗢡'),(5882,'𗢡𘒣'),(15354,'𘒣𘆨'),(14175,'𘋨𘒣'),(14176,'𘋨𘒩'),
        (11907,'𗿢𘒣'),(11908,'𗿢𘒩'),(4280,'𗖸𘒣'),(11230,'𗼣𗙴'),(14167,'𘋨𗼧'),
        (4568,'𗙀𘈈'),(11906,'𗿢𘈈'),(16571,'𘖯𘖮'),(3893,'𗕁𘍣'),
        (12258,'𘁮𗔀'),(12259,'𘁮𗴺')])
    for loc,s in [('刻①71B52b','𘒣𘆨'),('刻①89B12a','𗦻'),('刻①89B12a','𗙴'),
                  ('刻①84A32a','𗼣'),('立⑤15B5b','𘋨𗓁𘌎𗙀'),('刻①15A42a','𘞵𗧬'),
                  ('刻①61B52a','𘞵𗧬'),('律令⑧25A8','𘓦𗇋𗔀𗴺𗗙𗅋𗤄𘅍')]:
        assert any(t['location'].endswith(loc) and s in t['text'] for t in E.values()),loc
    v={w['word']:w['explanationCN']for w in words if len(w['word'])==2 and
       len(set(w['word']))==2 and set(w['word'])<=U}
    pair=defaultdict(set)
    fore=defaultdict(set)
    after=defaultdict(set)
    for a,b in v:
        pair[a].add(b)
        pair[b].add(a)
        fore[b].add(a)
        after[a].add(b)
    glossary=defaultdict(set)
    for t in E.values():
        w=t['text']
        if '文海'in t['work'] and len(w)>2 and w[1]=='𗫂' and w[0]in U:
            glossary[w[0]].update((set(w[2:])&U)-set(STOP2)-{w[0]})
    byhead=defaultdict(set)
    for x in U:
        byhead[z[x][0]].add(x)

    out=[]
    def record(frame,rule,heads,hits):
        out.append((frame,rule,len(heads),len({t[0]for t in hits}),len(hits),
                    ' '.join(sorted(hits)[:35])))
    # For a pair of identically translated bigrams AX, XB, consult
    # gloss of X for BC. Try D alternating with B in two 2-letter words.
    anchors=set()
    first=set()
    second=set()
    for x in sorted(U):
        if len(z[x])!=3:continue
        for a,b in product(fore[x],after[x]):
            if a==b or not v[a+x] or v[a+x]!=v[x+b]:continue
            anchors.add(x)
            for c in after[b]&glossary[x]:
                if len(set(x+a+b+c))<4 or z[a][0]!=z[x][0]or z[c][-1]!=z[x][-1]:continue
                first.add(x+a+b+c)
                for d in U:
                    if d in x+a+b+c or len(z[d])!=3 or z[d][1]!=z[x][1]:continue
                    common=fore[d]&fore[b]
                    if len(common)>=2 and any(v[f+b]and v[f+b]==v[f+d]for f in common):
                        second.add(x+a+b+c+d)
    record('遗言','同译AX与XB，释中有C，另有BC，取A首C末',anchors,first)
    record('遗言','又取换写字D中件，B和D共两上字且至少一译同',anchors,second)
    assert '𗢡𗢠𘒣𘆨𘒩'in second

    # Fixed 5+5+3 template and mirrored speller test. Distinct tuples only.
    for offset,label in [(0,'上'),(1,'下')]:
        ok=set()
        hits=set()
        for x,q in fresh.items():
            if len(q)!=13 or not pair[x]or not glossary[x]:continue
            donors={r[i+offset] for r in R[x] for i in (27,35,37)}&(fresh.keys()-{x})
            if not donors:continue
            ok.add(x)
            for u in glossary[x]&fresh.keys():
                if q[:5]not in fresh[u]or z[x][0]not in z[u]:continue
                for d,t in product(donors,pair[x]&fresh.keys()):
                    if len(set(x+u+d+t))==4 and q[5:10]in fresh[d]and fresh[t].endswith(q[10:]):
                        hits.add(x+u+d+t)
        record('宗姓','释字含首件及前五码、切'+label+'含中五码、词伴末三码',ok,hits)
        if offset==0:assert '𗼣𗦻𗏨𗙴'in hits

    # Direct or reversed allocation of the two inner segments of A B _ C.
    windows=defaultdict(list)
    for t in E.values():
        w=t['text']
        for i in range(len(w)-3):
            a,b,k,c=w[i:i+4]
            if {a,b,c,k}<=U and len({a,b,c,k})==4 and len(z[b])==len(z[c])==3:
                windows[a].append((b,c,k,t['location']))
    details=[]
    for rev in (False,True):
        ok=set()
        hits=set()
        for a in sorted(windows):
            for x in sorted(after[a]):
                if len(z[x])!=3:continue
                ok.add(x)
                if z[x][0]!=z[a][-1]:continue
                for b,c,k,loc in windows[a]:
                    if x in b+c+k:continue
                    d,e=(c,b)if rev else(b,c)
                    if z[x][1:]==z[d][1]+z[e][1]:
                        hits.add(x+a+d+e)
                        details.append([x,a+x,a+b+k+c,a+d+e,loc,int(rev)])
        record('帝敕','词AX，例ABKC，取A末及'+('CB'if rev else 'BC')+'各中件',ok,hits)
        if rev:assert '𗼧𘋨𗙀𗓁'in hits
    check('gap11_window','字 同词 文例 供字 位置 倒取',details,save)
    # Cross the lower margins under a shared top. Keep raw IDS layouts,
    # including undecorated three-column bases. Exclude patched layouts.
    import csv,gzip
    with (base/'TangutIDS.txt').open(encoding='utf-8-sig')as f:
        ids={r[1]:r[2]for r in csv.reader(f,delimiter='\t')if r}
    with gzip.open(base/'sup.json.gz')as f:
        ids.update({r['char']:r['ids']for r in json.load(f)['characters']if r['block']=='supplement'})
    simple={x for x in U if ids[x]=='⿱'+z[x][0]+'⿰'+z[x][1:]and len(z[x])==3}
    wider=simple|{x for x in U if len(z[x])==4 and ids[x]=='⿱'+z[x][0]+'⿲'+z[x][1:]}
    lower=[]
    for rev in (False,True):
        hits=set()
        linked=set()
        for x in sorted(simple):
            a,b,c=z[x]
            if b==c:continue
            pool=(byhead[a]&wider)-{x}
            u={y for y in pool if z[y][-1 if rev else 1]==b}
            v0={y for y in pool if z[y][1 if rev else -1]==c}
            shared={t+w for t in v0 for w in v0 if t+w in v}
            for y,w in product(u,v0):
                if y!=w:
                    hits.add(x+y+w)
                    if shared:linked.add(x+y+w)
            if u and v0:
                lower.append([x,int(rev),''.join(sorted(u)),''.join(sorted(v0)),' '.join(sorted(shared))])
            if x=='𘖡'and rev:
                assert u=={'𘖩'} and v0==set('𘖯𘖮') and '𘖯𘖮'in shared
        record('同上件','下层'+('交取'if rev else '顺取'),simple,hits)
        record('同上件','下层'+('交取'if rev else '顺取')+'，供右两字可成词',simple,linked)
    check('gap11_lower','字 交取 供左 供右 供右字间成词',lower,save)

    both=defaultdict(set)
    for y in U:
        if len(z[y])==3:both[z[y][::2]].add(y)
    for rev in (False,True):
        ok=set()
        hits=set()
        for x,q in fresh.items():
            if len(z[x])!=3 or not pair[x]:continue
            ok.add(x)
            for u in pair[x]&fresh.keys():
                if (fresh[u][-3:]if rev else fresh[u][:3])!=q[:3]:continue
                for y in both[z[x][1:]]-{u,x}:
                    hits.add(x+u+y)
        record('成长','词伴'+('尾'if rev else '首')+'三码，另一三件字保留首末件',ok,hits)
        if not rev:assert '𗕁𘍣𘁮'in hits and both[z['𗕁'][1:]]=={'𘁮'}
    check('gap11_control','例 条件 入口字数 合字 合式 前三十五式',out,save)
    case={r[0]:r for r in CASES}
    assert set(case).isdisjoint(NOTES) and set(case)|NOTES.keys()==X.keys()
    assert {x for x in U if '𘧛'in z[x]}==set('𘓦𘓧')
    assert {x for x in U if '𘥧'in z[x]}=={'𗀿'}
    scan=[]
    for x in sorted(X):
        old=cuts(st[x],st,x)
        new=cuts(fresh[x],fresh,x)
        assert bool(old)==('可拼'in X[x]['上轮所缺']),x
        p,i,s,c=entry[x]
        scan.append([x,X[x]['分组'],s,p,i,st[x],c,sum(j for _,j in old),
                     sum(j for _,j in new),' '.join(str(j)+'='+str(n)for j,n in new),
                     case[x][1] if x in case else '待证',case[x][5] if x in case else NOTES[x]])
    check('gap11_scan','字 分组 字号 拟位 提案页 原码 复核码 原两段式 复核两段式 切位与对数 途径 按语',scan,save)
    check('gap11_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    assert sum(r[0]=='𗼧'and r[8]==1614 for r in scan)==1
    assert sum(r[0]=='𗼣'and r[8]==2321 for r in scan)==1
    print('tests',[r[2:5]for r in out])
    print('revised',[(t[0],t[7:10])for t in scan if t[0]in '𗼣𗼧'])
    assert {t[0]for t in scan if not t[8]}==set('𗢡𘓧𘖡')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Run without -O')
    args=parser.parse_args()
    run(args.inputs,args.write)
