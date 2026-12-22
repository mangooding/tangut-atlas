"""Audit the residual heads with four reconstructed sound fields and two-source shapes.

Run from the repository root: python scripts/resound.py --inputs ../.tangut
Pass --write to emit new TSVs. Without --inputs check only the published tables.
For the variant table see few.py. F numbers identify forms in that table alone.
A path in the cases file is a proposal, never an assertion of historical order.
"""
import argparse
import csv
import gzip
import io
import json
import re
from collections import defaultdict, Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from bridges import partition
from extend import VALID, DIR, read, split
from few import difference, fragments, variants
from revisit import inputs

BASE = {r['字']:r for r in read('seventh') if not r['路径']}
X = set(BASE)
H = {x for x in X if BASE[x]['分组']!='余'}
U = {x for x in H if BASE[x]['分组']=='少'}
assert (len(X),len(H),len(U))==(207,80,28)
NAMES = {
    'resound_cases':'字 途径 前字 后字 前段 后段 依据 限制 分组 等级 后段插入位 前字本序 后字本序 前底 后底 前取位 后取位 前异写 后异写 本字四栏 前字四栏 后字四栏 前关系 后关系 词序 书证',
    'resound_trials':'字 检验 前字 后字 前段 后段 本字四栏 前字四栏 后字四栏 初切 词伴 取舍',
    'resound_control':'检验 组别 可试 命中 层内均数 中例',
    'resound_scan':'字 分组 本序 四栏可比 本字四栏 共词供件字 省中后声 省中前声 异写合声 框嵌合声 异调框嵌 掌中珠位 试案 省中供字对数 框嵌供字对数 整框字 两邻不同组数 有共同词伴组数',
    'resound_neighbors':'字 分组 左邻 右邻 见例 两邻共同词伴数 共同词伴 同首尾字 双供案',
}
# Main evidence selected after seeing the tables. For the frame rule the
# first source supplies an outer sequence split at the given position.
# Narrower phonetic trials, including rejected pairs, are generated below.
CASES = [
    ('𗫝','两邻同框','𗫁','𗧥','𘢌𘤛𘠨','𘤾','乙',
     '《德行集》第10段，𗼃圣与𘗽寿之间为𗫝。前三件仅又见于𗫁贵，与段译贵重可相参。两邻共有六个词伴，只有𗧥与𗫝首尾同件，见圣寿、长寿。',
     '长寿的词序为𘗽𗧥，方向相反。段译不能逐字对定，也可能只是𗫁异写。未定读音。', (7511,8108,11029,16723),('#10',)),
    ('𗊕','两邻量词','𗛜','𘘔','𘠣','𘥩','乙',
     '本条有一、二各接𗊕，正合词序1317、2512。一重、二重的末字供前件，一斛、二斛的末字供后件。',
     '除本字外一、二共有44个词伴，一国、两国的末字𗂧亦有前件。仅供量词比较。', (1317,2512,1338,2526,1418,2585,1310,2510),('文海刻①35A73b',)),
    ('𗑼','省中逆切','𗓆','𘊈','𘡊𘠁','𘦳𘠢','甲',
     '《文海》49.112本条明记𗟫𗓆。𗓆取一、三件，四栏同余音，𘊈取末二件，四栏同声母。词序3374、6769正倒见。',
     '仅合原切下字，𘊈替代原切上字。另有𗓱可供同韵，𘴁异写F04EC、𘚔异写F05EF还可取𘡊𘠢与𘠁𘦳作外框和内件。', (3374,6769),()),
    ('𘋭','省中逆切','𘋫','𗭢','𘦛𘠁','𘢚𘠢','甲',
     '𘋫与本字首二件、四栏余音及韵调同。两字正序为跌倒，逆序为毁坏。𗭢取首尾两件，四栏合本字声母。',
     '《文海》26.262承26.261切，另用𗳷𘍻。词伴佐前段，不能证明𗭢为切上。', (14186,14189),('律令⑭4.4','文海刻①53B71b')),
    ('𗅼','互释同声','𗅽','𗠩','𘠐𘠚','𘧨','甲',
     '𗠩喂与本字饮在《文海》两条中互释。𘠐𘠚在本序只见五字，除本字外仅𗅽合四栏声母。',
     '𗅽训昏暗，所合止于声母。另有𘔎等亦在本字释中且含𘧨。', (5608,),('文海刻①16B12a','文海刻①78B61a')),
    ('𗶱','异写互释','𗶻','𗖞','𘣘','𘤩','甲',
     '《文海》𗶱下同时出现𗖞、𗶻，𗖞下又列𗶱。词序4220侍奉。取随从𗶻之首、𗖞异写之末，后字四栏与本字同声母。',
     '𗖞常形末作𘦳，异写未定先后。另参4406奉随，𗗭在克栏声母不同。', (4220,4406),('文海刻①78B41b','文海刻①66B11a')),
    ('𗁢','异写词伴','𗂵','𗘫','𘠁','𘪖','乙',
     '《文海》本释有𗘫𗁢散落。𗘫异写首件与本字末件同，𗂵分的四栏余音及韵调与本字同。',
     '𘠁在本序多达637字，前字取舍弱于后字。𗂵未见于本条原切。', (4500,),('文海刻③22A41a',)),
    ('𘍫','异写双声','𘀺','𗔾','𘦬','𘣟','乙',
     '𗔾𘍫为番姓，见《文海》本释。两字同末件，两供字均合本字四栏声母。前字须取𘀺异写末件。',
     '姓氏连用可致双声，𘀺与该姓缺乏语义联系，未合余音。', (3889,),('文海刻①14B21a',)),
    ('𗈏','框嵌异调','𗇢','𗿿','𘠛𘦧','𘤋','甲',
     '苦𗇢保持首尾，嵌入𗿿首件。𗿿与本字同第37韵，四栏除声调外全合。两处《文海》又列同框𗇲与𗈑𗈏，后二字成词劳苦。',
     '𗿿又训圣贤，不能以其义释苦。内件与𗇲的𘠱不同，换件与插入两说并存。', (4676,1210,1275),('文海刻①77A23a','文海刻①86B12a')),
    ('𘁲','梳名与梳发','𘁗','𗜱','𘤜','𘡩𘤜','乙',
     '𘁗见木梳，𘁲见梳头。同第17韵，四栏除调外全合。末二件另见于尖细𗜱之首，词序5040见细梢。',
     '重复的𘤜也可取头𗥦。木梳与梳发的名动对应较实，末段与梳齿的联系仍待证。', (12236,6962,5040),('类林⑥13B7','类林⑨21A5')),
    ('𘔩','同词伴取件','𘔨','𗻶','𘧭','𘢈𘨱','甲',
     '两供字分别见𗢛𘔨驱鬼、𗻶𗢛魔鬼，共用𗢛。末二件全表本序仅此二字有之。立⑤11A6b本字与𘔨同见。',
     '另见驱羊。驱鬼只是解释这两件相接的线索，不能据此限定驱字的所指。', (5873,10998,16020),('立⑤11A6b',)),
    ('𗷜','驱遣同声','𗷘','𘔩','𘣚','𘨱','乙',
     '𗷘、𗷛同首，词序10310合为驱赶。遣除𗷜与驱𘔩同末件，四栏声母相合。《文海》屡见𗚪𗷜遣送。',
     '首件也可取𗷛。𘔩本在疑难组，不能以两案互证先后。驱赶与遣送也有义差。', (10310,10311,16020,4780),('文海刻①12B71b','文海刻①8A63b')),
    ('𗻒','双词伴换件','𗻔','𗔨','𘤃','𘫶','乙',
     '𗻒、𗻔同首，四栏声母同。前接𗉝、后接𗇒各成两词。𗔨有缠绕义，与本字、𗉝同见《亥年新法》一段。',
     '两处新法摘录重叠。《掌中珠》26.5.3夏词𗚍𗻒，李龚克仅异调，三宅又分声母及等。汉译校字已参考词序4738，不能重复计证。', (1644,1645,10966,10968,4738),('新法⑮11A4','新法⑮11A6')),
    ('𗏷','尸与函','𗏨','𘋯','𘫺𘣟','𘧃','乙',
     '𗏨尸与𗏷棺的首二件仅见此二字。𘋯训袋、囊、函、鞘，末件可与棺匣、函帙义对读。词例有置尸、棺椁。',
     '函为现代汉释共有字。《孟子》一处能证棺的用法，不能证制作时直接取袋字。', (2956,2987,3507),('孟子10.4',)),
    ('𗪓','释中取技','𘄣','𘂿','𘢌𘠌','𘤩𘠁𘠳','乙',
     '《文海》𘂿伎技释中见𗪓𗧲技巧。𘂿前三件移后，𘄣智末二件移前，词序12723另见知识。',
     '𘂿自身末件𘢌亦可移前，智与巧的关联只是一种解释。前段来源不唯一。', (7936,10669,12723),('文海刻①75B32b',)),
    ('𗼶','丘陵互释','𗼻','𗳲','𘤆','𘣁','乙',
     '𗳇丘陵释中并列𗳽、𗼶，后有𗼻。𗳲𗳇、𗳇𗳽、𗳽𗼶皆译丘陵。取土地𗼻与岭𗳲的首件。',
     '𗳲本字亦待考，汉译相同只支持义类。𘤆见于多字，不能专属𗼻。', (9578,9506,9629),('文海刻③3B21a','立②3B3b')),
    ('𘀙','明暗对读','𘀎','𗄯','𘤏𘢒','𘠳𘠢','乙',
     '𘀎黑暗的末件之前添𘠳，得𘀙分明。取显明𗄯末二件亦合，两处《文海》并列𘀙𗰤与𗦑𗄯。',
     '同段也见于𗮀聪明，后者且合四栏声母。明暗相对不等于已经证明反义造字。', (9130,12097,7167,5246),('文海刻③7B11a','文海①48B71b')),
    ('𘙔','皮与角','𘘤','𘙦','𘨷','𘤘𘠴','乙',
     '本释见皮𘘤与鹿𗰆。《大诗》一段并见胶、角。𘙦角去第二件恰得胶，词序2220、2221前字相同。',
     '角字自身可经省形得到胶，皮字可能只说明首件。2221词表未译。', (2220,2221,8965,16913),('文海刻①52B51a','大诗6A4')),
    ('𗱟','隐伏易位','𗱚','𗕜','𘢸𘢒','𘠮','乙',
     '𗱚首尾两件配𗕜第三件，二字均有隐藏义。词序9279为𗱚𗱟隐藏。',
     '只把𗱚末两件对调也可得到本字，双源并非必要。缺本字可核四栏，不能以形补音。', (9279,),()),
]

def build(base):
    out = {k:[] for k in NAMES}
    Z,R,L,words,E = inputs(base)
    G = json.load(gzip.open(base/'entries.json.gz'))
    # Same field conventions and character-level eligibility as tones.py.
    assert [G['systems'][j] for j in (0,1,3,4)]==[
        'li_fanwen','gong_huangcheng','miyake','kychanov']
    raw = {a[0]:a[7] for a in G['rows']}
    P = {x:split(L.get(x,'')) for x in VALID}
    P2 = {x:split(r[1].replace('ˑ','ꞏ')) for x,r in raw.items()}
    M = {x:partition(r[3],3) for x,r in raw.items()}
    K = {x:partition(r[4],4) for x,r in raw.items()}
    fields = P,P2,M,K
    rh,cuts = {},defaultdict(set)
    for x in sorted(VALID):
        a = {(r[22],r[23]) for r in R[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(a)==1:
            rh[x] = next(iter(a))
        for r in R[x]:
            for i in (27,35,37):
                u,v = r[i:i+2]
                if u in VALID and v in VALID and len({x,u,v})==3:
                    cuts[x].add(u+v)
    strict = {x for x in rh if all(m.get(x,('',))[0] for m in fields)
              and all(m[x][1][-1]==rh[x][1] for m in (P,P2,K))}
    assert (len(strict),len(strict&X),len(strict&H),len(strict&U))==(5182,151,42,0)
    def reading(x):
        return '/'.join(raw[x][j] or '—' for j in (0,1,3,4)) if x in raw else ''
    on = {x:tuple(m[x][0] for m in fields) for x in strict}
    en = {x:tuple(m[x][1] for m in fields)+(rh[x],) for x in strict}
    bare = {x:(P[x][1][:-1],P2[x][1][:-1],M[x][1],K[x][1][:-1],rh[x][0]) for x in strict}
    def relation(x,y):
        if x not in strict or y not in strict:
            return '缺栏或不合准入条件'
        if on[x]==on[y] and bare[x]==bare[y]:
            return '仅异调' if rh[x]!=rh[y] else '全同'
        return '同声母' if on[x]==on[y] else '同余音韵调' if en[x]==en[y] else '无整项相合'
    tin = json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']
    marked = {r['字'] for r in tin if '【' in (r.get('释义') or '')}
    db,alt = variants(base/'few11var.html',Z)
    q = fragments({x:[Z[x]] for x in VALID})
    qa = fragments(db)
    term = defaultdict(set)
    for i,w in enumerate(words,1):
        t = set(w['word'])
        for x in t&X:
            for y in (t&VALID)-{x}:
                term[x,y].add(i)
    # Delete exactly one internal component of one contiguous donor span.
    # A missing outer component alone is already admitted by q.
    gap = defaultdict(set)
    for x in sorted(VALID):
        s = Z[x]
        for i in range(1,len(s)-1):
            for j in range(i):
                for k in range(i+2,len(s)+1):
                    gap[s[j:i]+s[i+1:k]].add(x)
    def shapes(x):
        for t in sorted(db[x]):
            for i in range(1,len(t)):
                a,b = t[:i],t[i:]
                if t==Z[x]:
                    yield '连续',a,b,q[a],q[b]
                    yield '省中',a,b,gap[a]-q[a],q[b]
                    yield '省中',a,b,q[a],gap[b]-q[b]
                yield '含异写',a,b,qa[a],qa[b]
        s = Z[x]
        for i in range(1,len(s)-1):
            for j in range(i+1,len(s)):
                a,b = s[:i]+s[j:],s[i:j]
                yield '框嵌',a,b,q[a],q[b]
    @lru_cache(None)
    def suppliers(y,p,source):
        bank = {'q':q,'qa':qa,'gap':gap}[source][p]&strict
        upper = {u for u in bank if on[u]==on[y] and all(
            m[u][1]!=m[y][1] or rh[u][1]!=rh[y][1] for m in fields)}
        lower = {u for u in bank if en[u]==en[y] and all(m[u][0]!=m[y][0] for m in fields)}
        opposite = {u for u in bank if on[u]==on[y] and bare[u]==bare[y] and rh[u]!=rh[y]}
        return upper,lower,opposite

    def check(x,y):
        # Permuting the entire reading tuple, keeping the available donor
        # shapes fixed, exactly as for the comparison in tones.py.
        result = set()
        for mode,a,b,first,last in plans[x]:
            if not first or not last:
                continue
            lib = 'qa' if mode=='含异写' else 'q'
            left = suppliers(y,a,'gap' if mode=='省中' and first is not q[a] else lib)
            right = suppliers(y,b,'gap' if mode=='省中' and last is not q[b] else lib)
            for k in (0,1):
                us = (left[k]&first)-{x}
                vs = (right[1-k]&last)-{x}
                if not us or not vs:
                    continue
                tag = mode+('前声' if k==0 else '后声')
                result.add(tag)
                if y==x:
                    for u in sorted(us):
                        for v in sorted(vs):
                            assert u!=v
                            real = [p for p in cuts[x] if (u==p[k] or v==p[1-k])]
                            peer = term[x,u]|term[x,v]
                            kept = real or peer
                            rows.add((x,tag,u,v,a,b,reading(x),reading(u),reading(v),
                                      ' '.join(sorted(real)),' '.join(str(j) for j in sorted(peer)),
                                      '试录' if kept else '对照'))
            if mode=='框嵌' and any(Z[u]==a for u in first-{x}) and right[2]-{x}:
                # Keep only distinct source heads in the outer/inner trial.
                for u in first-{x}:
                    if Z[u]==a and right[2]-{x,u}:
                        result.add('整框嵌入异调字件')
                        if y==x:
                            for v in right[2]-{x,u}:
                                rows.add((x,'整框嵌入异调字件',u,v,a,b,reading(x),reading(u),
                                          reading(v),'','','试录' if x=='𗈏' and u=='𗇢' else '对照'))
        return result
    plans = {x:list(shapes(x)) for x in X}
    bins = defaultdict(list)
    for x in sorted(X&strict):
        bins[len(Z[x]),x in marked].append(x)
    tags = [p+s for p in ('连续','含异写','省中','框嵌') for s in ('前声','后声')]+['整框嵌入异调字件']
    obs,means,rows = defaultdict(set),Counter(),set()
    for level in bins.values():
        for x in level:
            for y in level:
                for tag in check(x,y):
                    if x==y:
                        obs[tag].add(x)
                    for label,heads in [('全',X),('难含少',H)]:
                        if x in heads:
                            means[label,tag] += Fraction(1,len(level))
    for tag in tags:
        for label,heads in [('全',X),('难含少',H)]:
            z = obs[tag]&heads
            out['resound_control'].append([tag,label,len(heads&strict),len(z),
                f'{float(means[label,tag]):.5f}',''.join(sorted(z))])
    out['resound_trials'] = sorted(rows)

    # In a window L X R require three distinct indexed heads. Deduplicate
    # repeated excerpts by (L,X,R). Direction is ignored in the two-head
    # word index. Print even the losing candidates, never infer a reading.
    lex = defaultdict(set)
    for record in words:
        z = record['word']
        if len(z)==2 and z[0]!=z[1] and set(z)<=VALID:
            lex[z[0]].add(z[1])
            lex[z[1]].add(z[0])
    windows = defaultdict(dict)
    for w in E.values():
        s = w['text']
        for j in range(1,len(s)-1):
            l,x,r = s[j-1:j+2]
            if x in X and l in VALID and r in VALID and len({l,x,r})==3:
                windows[x].setdefault((l,r),w['work']+' '+w['location'])
    common = Counter()
    for x in sorted(windows):
        for (l,r),ref in sorted(windows[x].items()):
            mates = (lex[l]&lex[r])-{x}
            if not mates:
                continue
            common[x] += 1
            both = sorted(y for y in mates if len(Z[y])>=2 and Z[x][0]==Z[y][0]
                          and Z[x][-1]==Z[y][-1])
            pairs = set()
            for i in range(1,len(Z[x])):
                a,b = Z[x][:i],Z[x][i:]
                for u in q[a]&mates:
                    for v in q[b]&mates-{u}:
                        pairs.add(u+v)
            out['resound_neighbors'].append([x,BASE[x]['分组'],l,r,ref,len(mates),
                ''.join(sorted(mates)),''.join(both),' '.join(sorted(pairs))])
    assert [(row[0],row[5],row[7]) for row in out['resound_neighbors'] if row[7]]==[('𗫝',6,'𗧥')]
    assert [(row[0],row[5],row[8]) for row in out['resound_neighbors'] if row[8]]==[
        ('𗊕',44,'𗂧𘘔 𗛜𘘔')]
    assert q['𘢌𘤛𘠨']=={'𗫝','𗫁'}
    assert any(w['work']=='德行集' and '𗼃𗫝𘗽' in w['text'] and
               any('贵重' in t['text'] for t in w['translations']) for w in E.values())

    refs = defaultdict(list)
    for w in E.values():
        refs[w['location']].append(w['text'])
    def positions(x,a):
        for s in [Z[x]]+sorted(db[x]-{Z[x]}):
            if a in s:
                start = s.index(a)+1
                mark = '' if s==Z[x] else alt[difference(Z[x],s)][x]
                return s,','.join(str(j) for j in range(start,start+len(a))),mark
        s = Z[x]
        for j in range(len(s)-len(a)):
            for k in range(j+1,j+len(a)):
                if s[j:k]+s[k+1:j+len(a)+1]==a:
                    return s,','.join(str(i+1) for i in range(j,j+len(a)+1) if i!=k),''
        raise ValueError('No span for '+x+a)
    selected = {}
    for x,mode,u,v,a,b,tier,note,limit,idx,locs in CASES:
        assert x in X and x not in selected and len({u,v,x})==3
        m = 1 if mode=='框嵌异调' else len(a)
        assert a[:m]+b+a[m:]==Z[x]
        s,p,va = positions(u,a)
        t,r,vb = positions(v,b)
        for loc in locs:
            assert any(x in text or (x=='𘁲' and u in text) or (x=='𗼶' and v in text)
                       for text in refs[loc]),(x,loc)
        word_refs = ' '.join(str(j)+words[j-1]['word'] for j in idx)
        out['resound_cases'].append([x,mode,u,v,a,b,note,limit,BASE[x]['分组'],tier,m,Z[u],Z[v],s,t,p,r,
            va,vb,reading(x),reading(u),reading(v),relation(x,u),relation(x,v),word_refs,' '.join(locs)])
        selected[x] = mode
    out['resound_cases'].sort()
    for x in sorted(X):
        pool,frames = set(),set()
        counts = Counter()
        for kind,a,b,left,right in plans[x]:
            if kind in ('省中','框嵌'):
                # Count distinct ordered donor pairs within a split, summing
                # across split choices. These are shape opportunities only.
                f,g = left-{x},right-{x}
                counts[kind] += len(f)*len(g)-len(f&g)
                if kind=='框嵌':
                    frames.update(u for u in f if Z[u]==a and g-{u})
            for y in left|right:
                if term.get((x,y)):
                    pool.add(y)
        flags = [int(x in obs[tag]) for tag in ('省中后声','省中前声')]
        flags += [int(x in obs['含异写前声']|obs['含异写后声']),
                  int(x in obs['框嵌前声']|obs['框嵌后声']),int(x in obs['整框嵌入异调字件'])]
        out['resound_scan'].append([x,BASE[x]['分组'],Z[x],int(x in strict),reading(x),''.join(sorted(pool)),
            *(flags if x in strict else ['']*5),BASE[x]['掌中珠位'],selected.get(x,''),
            counts['省中'],counts['框嵌'],''.join(sorted(frames)),len(windows[x]),common[x]])

    wh = {r['char']:r for r in json.load(gzip.open(base/'wenhai.json.gz'))['heads']}
    assert wh['𗑼']['stated'] and wh['𗑼']['fanqie'].startswith('𗟫𗓆')
    assert not wh['𘋭']['stated'] and wh['𘋭']['via']=='26.261'
    assert wh['𘋭']['fanqie'].startswith('𗳷𘍻')
    assert [words[j-1]['word'] for j in (1644,1645,10966,10968,4738)]==[
        '𗉝𗻒','𗉝𗻔','𗻒𗇒','𗻔𗇒','𗚍𗻒']
    assert '26.5.3夏词' in BASE['𗻒']['掌中珠位']
    assert all(fields[k]['𗻒'][0]==fields[k]['𗚍'][0] and fields[k]['𗻒'][1][:-1]==
               fields[k]['𗚍'][1][:-1] for k in (0,1,3)) and M['𗻒'][0]!=M['𗚍'][0]
    assert q['𘢈𘨱']=={'𘔩','𗻶'} and q['𘫺𘣟']=={'𗏷','𗏨'}
    assert len(q['𘠁'])==637 and len(q['𘠐𘠚'])==5
    assert {u for u in q['𘠐𘠚']&strict if on[u]==on['𗅼']}=={'𗅼','𗅽'}
    assert all(relation(x,y)=='仅异调' for x,y in ('𘁲𘁗','𗈏𗿿'))
    return out

def verify():
    cases = read('resound_cases')
    for r in cases:
        x = r['字']
        a,b = r['前段'],r['后段']
        i = int(r['后段插入位'])
        assert a[:i]+b+a[i:]==BASE[x]['原构件序']
        assert len({x,r['前字'],r['后字']})==3
        for j in ('前','后'):
            s = r[j+'底']
            ix = [int(p) for p in r[j+'取位'].split(',')]
            assert ix==sorted(set(ix)) and 1<=ix[0]<=ix[-1]<=len(s)
            assert ''.join(s[k-1] for k in ix)==r[j+'段']
            assert (s!=r[j+'字本序'])==bool(r[j+'异写'])
    scan = read('resound_scan')
    assert len(scan)==207 and {r['字'] for r in scan}==X
    selected = {r['字'] for r in cases}
    assert len(selected)==len(cases) and selected=={r['字'] for r in scan if r['试案']}
    assert all(r['字'] in X for r in read('resound_trials'))
    for name in NAMES:
        data = read(name)
        assert all(None not in r and all(s is not None for s in r.values()) for r in data)
        print(name,len(data))
    print('cases / hard / rare:',len(selected),len(selected&H),len(selected&U))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path)
    ap.add_argument('--write',action='store_true')
    a = ap.parse_args()
    if not __debug__:
        raise RuntimeError('Run without -O')
    if a.write and not a.inputs:
        ap.error('specify --inputs')
    if a.inputs:
        for name,rows in build(a.inputs).items():
            buf = io.StringIO()
            w = csv.writer(buf,delimiter='\t',lineterminator='\n')
            w.writerow(NAMES[name].split())
            w.writerows(rows)
            path = DIR/(name+'.tsv')
            if a.write:
                path.write_text(buf.getvalue(),encoding='utf8',newline='\n')
            if path.read_text('utf8')!=buf.getvalue():
                raise ValueError('Mismatch '+name)
    verify()


if __name__=='__main__':
    main()
