"""笔码、省形和异写复核。运行 python scripts/scarce.py --inputs ../.tangut
--variants ../.tangut/few11var.html [--write]。出处、字段和版本见 few.py、legacy/inputs.tsv。
词号从 tin6.json 的 words 数组首项起算，始于 1。音、义不参与生成候选。
同训、笔段长度、位置等均为看过材料后再加的探索性限制，不能当作显著性检验。
"""
import argparse
from collections import defaultdict
import csv
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path

from few import DIR, difference, inputs, read, table, variants

X = {r['字'] for r in read('seventh') if r['分组']=='少' and not r['路径']}


def invert(data):
    index = defaultdict(set)
    for x,seq in data.items():
        index[seq].add(x)
    return index


def back_substitution(z,db,words):
    """Keep the order of changed segments, but check both roles, forms and edges."""
    lookup = invert(z)
    rows = set()
    for w in words:
        for u,v in [w,w[::-1]]:
            p,q = z[u],z[v]
            for d in db[v]-{q}:
                c,e = difference(q,d)
                if not (c and e):
                    continue
                for a,b in [(c,e),(e,c)]:
                    if len(p)<=len(b):
                        continue
                    for side in ('首','末'):
                        if side=='末' and p.endswith(b):
                            new = p[:-len(b)]+a
                        elif side=='首' and p.startswith(b):
                            new = a+p[len(b):]
                        else:
                            continue
                        for x in lookup.get(new,set())-{u,v}:
                            rows.add((x,w,words[w][0][0],u,v,side,
                                      '本形' if a==c else '异写',b,a,q,d,new))
    rows = sorted(rows)
    assert [(x,w) for x,w,_,u,v,s,t,*_ in rows if w==u+v and s=='末' and t=='本形']==[
        ('𗆎','𗅻𗂽'),('𗓯','𗓁𗱈')]
    assert [r[0] for r in rows if r[0] in X]==['𗓯']
    return rows


def parallel(z,st,pairs):
    """AB and AC have an identical untrimmed, nonempty Chinese gloss.
    Can a proper split of C be taken from A and B respectively, and
    does C have a separately encoded twin with the same stroke code?
    """
    lookup = invert(st)
    lex = defaultdict(set)
    for (u,v),values in pairs.items():
        for _,g in values:
            if g:
                lex[u,g].add(v)
    rows = []
    for (u,g),vs in sorted(lex.items()):
        for y,v in permutations(sorted(vs),2):
            for x in sorted(lookup[st[y]]-{u,v,y}):
                for i in range(1,len(z[y])):
                    a,b = z[y][:i],z[y][i:]
                    if a in z[u] and b in z[v] and a not in z[v] and b not in z[u]:
                        rows.append((x,u,v,y,a,b,g))
    assert rows==[('𗋧','𗌙','𗒋','𗋨','𘠣','𘢰𘢌𘠁','集乳')]
    return rows


def controls(st,z,pairs):
    """All 5920 coded heads. Require two non-overlapping donor roles.
    A source pair is counted only once at a given target cut, even if
    the same string occurs several times in the same donor."""
    index = invert(st)
    gloss = {w:{g for _,g in vals if g} for w,vals in pairs.items()}
    tail,rev = [],[]
    for w in sorted(pairs):
        u,v = w
        p,q = st[u],st[v]
        a,b = p[-5:],q[-5:]
        if len(a)==len(b)==5 and a not in q and b not in p:
            for x in sorted(index.get(a+b,set())-{u,v}):
                tail.append((x,w,a,b))
        if not gloss[w].intersection(gloss.get(w[::-1],set())):
            continue
        def parts(s):
            return {s[i:j] for i in range(len(s)) for j in range(i+5,len(s)+1)}
        left,right = parts(p),parts(q)
        for a in left-right:
            for b in right-left:
                for x in index.get(a+b,set())-{u,v}:
                    k = len(q)-len(b)
                    # Same first component and a common deleted stroke prefix.
                    # Does not assume the characters per component are constant.
                    keep = k>0 and z[u][0]==z[v][0] and p.startswith(q[:k]+a) and q.endswith(b)
                    rev.append((x,w,a,b,'是' if keep else ''))
    rev.sort()
    assert [(r[0],r[1]) for r in tail if r[0] in X]==[('𗸧','𗏡𘂴')]
    assert [(r[0],r[1]) for r in rev if r[0] in X]==[('𘀨','𗈶𗈮')]
    return tail,rev


def cuts(st,z,pairs):
    """Try every target cut and both internal and terminal positions.
    At least two stroke codes per segment. Publish all cuts of 4+4 or longer."""
    by_first = defaultdict(set)
    for u,v in pairs:
        by_first[u].add(v)
    index = invert(st)
    details,totals = [],{}
    for x in sorted(X):
        t = st[x]
        count2,count4,count5 = 0,0,0
        for i in range(2,len(t)-1):
            a,b = t[:i],t[i:]
            second = {v for v in st if v!=x and b in st[v]}
            for u,vs in by_first.items():
                if u==x or a not in st[u]:
                    continue
                for v in sorted(second&vs):
                    p,q = st[u],st[v]
                    w = u+v
                    exclusive = a not in q and b not in p
                    count2 += exclusive
                    if min(len(a),len(b))<4:
                        continue
                    count4 += exclusive
                    count5 += exclusive and min(len(a),len(b))>=5
                    no,g = pairs[w][0]
                    details.append([x,w,no,g,a,b,p,q,p.index(a)+1,q.index(b)+1,
                                    '是' if exclusive else '',
                                    ','.join(str(n) for n,h in pairs.get(w[::-1],[]) if g and g==h)])
        totals[x] = [z[x],t,''.join(sorted(index[t]-{x})),count2,count4,count5]
    return sorted(details),totals

# Segments in the case table follow the target's IDS. For two rows
# (𗸧,𘀨) the first donor is cut *inside* a component. Keep stroke
# strings in separate columns so they cannot be misread as whole pieces.
CASES = [
    ('𗋧','同码换词','𗌙','𗒋','𘠣','𘢰𘤅',
     '第2279词与第2276词𗌙𗋨同训集乳。取𗌙左、𗒋去顶，直接得到𗋨。𘢌𘠁与𘤅的分合另见𗚿《同音》乙50B45（F0040）等23字。',
     '两码位仅能落实到同一笔码。不能据此把乳义和𗋨的读音移给𗋧。','OG','EABECCCQB'),
    ('𗓯','异写回代','𗓁','𗱈','𘡊𘧀','𘤩',
     '第3561词彌勒。保留前字开头两件，补入后字正中的𘤩得本字。改用后字在《過去莊嚴劫千佛名經》B11.052（57-55）的𘢌（F063C），则还原前字。',
     '佛名有音借，不能解释雇义。字形回代可验，读音无从核实。','DCAEABEAA','DCCCQ'),
    ('𗸧','两尾取笔','𗏡','𘂴','𘣤','𘥁',
     '第2936词後尾，二字各取末五码，恰合本字。李氏1415号英释作后退。同样可拼的守門、过身两词均须从字内截取。',
     '从𗏡取出的A是𘢅的末笔，不能称整件移入。词义只在方位上相通，韵表存疑，West所引涅氏II-352a仍待校。','ACCCQ','GAABB'),
    ('𘀨','倒序同训','𗈶','𗈮','𘤒','𘥫',
     '第1461词及逆序第1436词均训死亡。并去左旁𘠞（HB），前字再减末三码MCD，余段与后字所余整件合成李氏3880号孤鬼。',
     '首段末笔A取自𘡴。若后字再去一笔，即成下肢义的𘀧。死亡与鬼义相近，未见当时人说明这样造字。','DABEA','AEABEA'),
]


REMARKS = {
'𗀦':'放宽到两边各两码仍无独供词对。宜沿索氏0077核上横与下层的归属。',
'𗈖':'训责骂。按连续笔码放宽也未在双字词找到两段独供，不能以释义填补左下部的缺口。',
'𗉦':'第1632词草頭可取𗉝的𘠡及𗥦的𘤜𘠢。第18285词穗頭也容许JC开头的笔段，首字却不明列𘠡。两个词例共用𗥦，不能作两份音证。',
'𗊲':'要取得两源必须让一段短到两码。酒器、國力均可入选，难以取舍。',
'𗋧':'第7678及7691词也容许直接拼件，均以𗩇起头。只有集乳另有换词回证，且先得到邻字。',
'𗍯':'两段均取五码以上尚有魚膠、寡婦二词。两词均不能解释枝杈义。',
'𗎪':'第4352及15341词分别训流動、載言。各须截取四码短段，五五以上均无解。',
'𗏌':'第7752及11939词正反都训膏藥，然而两字都含CAAB，不能区分后段供字。全字仅八码。',
'𗓯':'对照第983词羖䍽，换出的𗆎也见于第1031词𗆎𗂽，训羖羊。本字仅有字形上的对应。',
'𗝅':'每段至少五码唯有第642词怙恃。ABBBEA与CCQABEAA均切入供字内部，无读音可比。',
'𗫘':'同码𗫗所见天窗、神龕均能令前字分担CCCQ。后字𗫗自身已具全形，两例皆属重复取证。',
'𗫝':'第6140词衣服两字也都释衣服，合出八码加九码。前字删末笔，后字从中起取，迄今无贵义联系。',
'𗬽':'第8510词鴋鳲的𗭃、𘴄可原件拼成，二字都有鸟名义，不能由此断定本字为鸟。第4825及14372词破裂的两字各自已有两段笔码。',
'𗮜':'全字仅七码。三四分割已有多解，不能以短码词对确立它和增件字𗮿的先后。',
'𗰲':'对照𗆎之例，𗂽虽另写𘤺，仍须找到带𘢵的配字。现有双字词未能使换件前后同时成立。',
'𗰶':'同号𘄛另形未见完整𘧥。即便改查连续笔码，独供双字词也不能补出此字。',
'𗳰':'把整个中件省去可比𗳩。未检出两来源词，也未见异写可把省去的部分换回。',
'𗶒':'连续笔码检索未解。现有异写中𘡩𘤻的位置仍与所需右旁不同，不能简单连读作一件。',
'𗷒':'原有同音邻字可以提示末段读法，但未能找到双字词将前后两段贯通。',
'𗸧':'第11569、17352词也可作五五分割。只有限定两字都取尾段，才单独留下後尾。',
'𗺒':'两段各至少四码仅第5005词提木。𗜢训檩梁，𗭢训支撑垫，能联系门楣。CCBBBD与ACCQ均截自字腹，切口又越过目标件界一笔，保留为旁证。',
'𘀨':'反取第1436词，取AEABEA与EAMCD另得𘈮跛。比较第12132词腿脛、第13526词瘸跛，防止把笔段合形误解为意义相同。',
'𘅈':'按本字首笔E未得双源词对。换D可比𘀮，却须另证两字确为异写。',
'𘎅':'第16583、18232、18248词均可取六加五码，分别训立旗、印號、鐵杙。后三字均能供𘤃，尚不能择一。',
'𘏅':'第15015及13061词計量可取六加五码。然而𘑐自身已有前后两段，后字并无不可替代的贡献。',
'𘓧':'李氏1334号训幸。本形在词内无双来源，原有末件异写不足以恢复前段。',
'𘖡':'放宽到连续笔段仍无独供词对。保留中件𘡑，不能仅依首尾件的分布补字。',
'𘝝':'与𗭴同笔码。山羊与楊山虽能换序，所指不同，且𗭴独具全码。另有多对异字可拼，不能据此选音。',
}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--variants',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    args = ap.parse_args()
    z,_,_,words,_ = inputs(args.inputs)
    db,alt = variants(args.variants,z)
    tin = json.loads((args.inputs/'tin6.json').read_text('utf-8-sig'))['characters']
    st = {r['字']:r['N4522笔画码'] for r in tin if r.get('N4522笔画码')}
    heads = {r['字']:r for r in read('strokes')}
    st.update({x:r['笔画码'] for x,r in heads.items()})
    st = {x:t for x,t in st.items() if x in z}
    z = {x:z[x] for x in st}
    assert len(st)==5920 and len(X)==28 and X==set(REMARKS) and X<=st.keys()
    with (DIR.parent/'legacy'/'inputs.tsv').open(encoding='utf-8-sig') as f:
        digest = next(r['sha256'] for r in csv.DictReader(f,delimiter='\t') if r['name']=='xh.txt')
    raw = (args.inputs/'xh.txt').read_bytes()
    assert sha256(raw).hexdigest()==digest
    definitions = dict(r.split('\t',1) for r in raw.decode('utf-8-sig').splitlines() if '\t' in r)
    assert definitions['1415']=='to move back' and definitions['3880']=='a kind of ghost'
    assert definitions['2591']=='lintel (over a door)' and definitions['5027']=='employment'

    pairs = defaultdict(list)
    for i,r in enumerate(words,1):
        w = r['word']
        if len(w)==2 and len(set(w))==2 and set(w)<=st.keys():
            pairs[w].append((i,r['explanationCN']))
    assert len(pairs)==15831
    cuts4,counts = cuts(st,z,pairs)
    back = back_substitution(z,db,pairs)
    same = parallel(z,st,pairs)
    tail,rev = controls(st,z,pairs)
    assert len(alt['𘢌𘠁','𘤅'])==23 and '𗚿' in alt['𘢌𘠁','𘤅']
    assert '𘢷𘢌𘢷' in db['𗱈'] and '𘠁𘨆𘤺' in db['𗂽']
    assert len(back)==35 and len(tail)==235 and len(rev)==351
    assert {r[0] for r in rev if r[1] in ('𗈮𗈶','𗈶𗈮')}=={'𘀧','𘀨','𘈮'}
    assert len([r for r in rev if r[-1]])==6
    for x,_,u,v,a,b,_,_,p,q in CASES:
        assert u+v in pairs and len({x,u,v})==3 and a+b==z[x]
        assert p+q==st[x] and p in st[u] and q in st[v]
        assert p not in st[v] and q not in st[u]
    for i,w in [(983,'𗅻𗂽'),(1031,'𗆎𗂽'),(2276,'𗌙𗋨'),(2279,'𗌙𗒋'),(3561,'𗓁𗱈'),
                (2936,'𗏡𘂴'),(1461,'𗈶𗈮'),(1436,'𗈮𗈶'),(5005,'𗜢𗭢')]:
        assert words[i-1]['word']==w
    assert words[982]['explanationCN']=='羖䍽' and words[1030]['explanationCN']=='羖羊'
    assert st['𗈶']=='HBDABEAMCD' and st['𗈮']=='HBAEABEA'
    assert st['𗋧']==st['𗋨']=='OGEABECCCQB'
    assert all(st[x].endswith(t) for x,t in [('𗏡','ACCCQ'),('𘂴','GAABB')])
    selected = {r[0]:r[1] for r in CASES}
    notes = [[x,*counts[x],selected.get(x,''),REMARKS[x],heads[x]['来源号'],heads[x]['页']] for x in sorted(X)]
    check = []
    def add(label,rows):
        for group,scope in [('少',X),('全',set(st))]:
            part = [r for r in rows if r[0] in scope]
            check.append([label,group,len(scope),len(part),len({r[0] for r in part})])
    add('同首同训换词且有同码旁字',same)
    add('后字本形补前字之末且异写还原前字',[
        r for r in back if r[1]==r[3]+r[4] and r[5:7]==('末','本形')])
    add('异写回代合并首末与正反八种方向',back)
    add('前后两字各独供末五码',tail)
    add('两段各独供至少五码且倒序同训',rev)
    add('上项同首件同去前缀且保全后字余段',[r for r in rev if r[-1]])
    # Retain both positive and negative examples. For the ordinary cuts
    # count each distinct (ordered word, target, cut), not dictionary senses.
    table('scarce_notes','字 构件序 笔码 同码字 两段各至少二码独供数 各至少四码独供数 各至少五码独供数 途径 考按 提案来源号 N4522页',notes,args.write)
    table('scarce_cases','字 途径 前字 后字 前段 后段 依据 限制 前取码 后取码',CASES,args.write)
    table('scarce_back','字 词 词号 被换字 据以换件字 换位 所取形 削段 添段 供字本形 供字异写 结果',back,args.write)
    table('scarce_strokes','字 词 词号 首条词义 前取码 后取码 前字码 后字码 前段首见位 后段首见位 两段独供 同训逆序词号',cuts4,args.write)
    table('scarce_check','试法 范围 字头数 记录数 命中字头',check,args.write)
    table('scarce_compare','字 条件 词 词号 前取码 后取码 同首同省保后',
          [[x,'两尾五码',w,pairs[w][0][0],a,b,''] for x,w,a,b in tail]+
          [[x,'倒序同训',w,pairs[w][0][0],a,b,c] for x,w,a,b,c in rev],args.write)


if __name__=='__main__':
    main()
