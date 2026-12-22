"""Cross-read glosses and word entries one step beyond a direct neighbour (tenth pass)."""
import argparse
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path

from bridges import partition
from extend import read, split
from revisit import STOP2, inputs
from seventh import check

# Each proposal is a reading of the material. Only cuts, loci, words and
# the stated filters are mechanically checked. No dates follow from a fit.
CASES = [
 ('𗞿𗞾𗧙',2,'折条又训破',
  '刻①48B21a以易折、易破释脆。折字𗷷又见词序10370脆断。转查刻③22A42a，𗷷条明列𗞾。𗞾还见5303破裂，𗧙见6085难易。',
  '本条写的是𗷷、𘉲。首段所取须经过折字的另一条释文。','留取',
  [10370,5303,6085],[('文海刻①48B21a','𗞿𗫂𗷷𗧙','𘉲𗧙'),('文海刻③22A42a','𗷷𗫂','𗞾')]),
 ('𗙅𗙏𘔵',1,'鼻语与鼻鸣',
  '刻①87A62b以鼻语音释哼。刻①41A42a以睡时鼻鸣释鼾，两条同用鼻𗮮。以本条的声字配鼾字，词序16107打鼾。',
  '鼻语和入睡时的鼻鸣并非一事。若把音字也从释语中排去，这一取法即失。','留取',
  [16107],[('文海刻①87A62b','𗙅𗫂𗮮𗟹𗙏'),('文海刻①41A42a','𘔵𗫂','𗮮𗊟')]),
 ('𗮵𗮿𗫟',1,'合条与襟条',
  '词序8821结合。刻①22B62a合条连写𗮿𗮵。刻①59B13b以结、交、集释襟，又见同一个合字𗤐。前段取同词字，后段取襟字。',
  '联系在襟的训语，未见本字用作衣襟。结交义也可使两处释语相近。','宽取',
  [8821],[('文海刻①22B62a','𗤐𗫂','𗮿𗮵'),('文海刻①59B13b','𗫟𗫂','𗤐𗎷𗰖')]),
 ('𘑮𗓁𗖖',1,'威仪与告闻',
  '刻①9B41a威仪条、同音丁17B53背隐俱有𘄽𗓁。𗓁又与𗐴、𗖖分别组成耳闻、告知。词序3099、3111、4203。',
  '告字不见本条。另有𘖉可供后件，词序16516闻奏。前件也见反切上字𗆕。','宽取',
  [3099,3111,4203,16516],[('文海刻①9B41a','𘑮𗫂𗐴𘑮','𘄽𗓁'),('同音丁17B53 背隐','𗐴𘑮','𘄽𗓁')]),
 ('𘞘𘞚𘒽',1,'根种与种牛',
  '刻①55A41a种条有𘓈𘞗根种，𘞗亦与𘞚连写，词序18002种倍。刻①86A42b种牛条以𘞘释𘒽。词序13156配驹、18003育种。',
  '后件也见于羊和家畜字。前件经另一种字转取，不能据倍字认定有增殖义，另有𘞙可合。','宽取',
  [15448,18002,13156,18003],[('文海刻①55A41a','𘞘𗫂𘓈𘞗'),('文海刻①86A42b','𘒽𗫂','𘞘')]),
 ('𗟗𗲤𗕋',1,'碌碡与犁',
  '词序5371𗟗𗎸译农具名。试与9469碌碡、3905犁各取一件。刻①33B61a说明碌碡可用以碾地、谷物。',
  '词表所附单字栏L4558及同词另一字均释爬犁（雪橇）。器类比附依赖农具名一译，疑义未消。','宽取',
  [5371,9469,3905],[('文海刻①33B61a','𗲤𗫂𗲤𗲀','𗵞𘌎')]),
 ('𗯎𗯋𘟢',1,'同词两根与交配',
  '词序8832𗯎𗯋，两字首件相同。文海①76B32a释妇之乐根、生育处门，刻①9A71a以雄畜之乐根释根。两处根字不同，乐字相同。另取18196交配首字的首件。刻③7B52a配条亦列此字。',
  '交配一词未见于本释。爱欲、乳等字亦含末件，不能把𘫩专释作交配。','宽取',
  [8832,18196],[('文海①76B32a','𗯎𗫂','𗀷𘛳','𘎳𗥚'),('文海刻①9A71a','𘛝𗫂𗯋','𗺉𘛳'),('文海刻③7B52a','𗿤𗫂𘟢')]),
 ('𗰈𗰍𗱬',1,'同首尾换中',
  '刻③18B32a释先人名，词序17330责赭。十二种拼法中两供字均属五法必给者只此一对。𗰍还与本字首尾同件，四栏声母同。𗱬独供末两件。',
  '𗰍与本字韵、调皆不同。只换中件也能解释字形。不能以烦恼、鬼魅解释人名，亦无明切用这两个字。','宽取',
  [17330,1615,9309],[('文海刻③18B32a','𗰈𗫂𘛶𗰈')])
]

NOTES = {
 '𗐮':'词序5336乳头。𗟉末两件已含本字全形。另经奶条与7574哺乳取𗔰，不如只取一字简省。',
 '𗑚':'刻①86B62a末有上声之说。从声字转到耳或闻字，误将音注当作顽的词义。',
 '𘚳':'刻①32A41a帐上所置与词序8707置问仅同一置字，不能由问字解苫。',
 '𗌇':'同音24B75背隐及格言诗4A8有𘖑𗌇。词序2091助力之助能供前段，尚无证据说明何以取助。',
 '𗶢':'刻①71A31a嗔条见𗶢𗹷。刻①30B11b穷条见𗶫，所见为尽义，不能由嗔怒推出穷尽。',
 '𘇾':'词序12250𘁤𘇾、13335𘇾𗕪皆女儿。刻①67A42b女条实录𘁤𘈂。后字同首而异尾，1013纬线亦用𘈂，不径改读。',
 '𗫕':'刻①76B72a同列𗫕及𗗜。后者四栏同声母。反切下字𘒐与本字互作下字。两者所能供均仅首件，不能合供。',
 '𘝤':'两供字限五法必给只余𘝣、𘞚，前者见17736秽浊又同声母。后者仍只有字形可据，保留前轮判断。',
 '𗘰':'4514黑与𗰞同词。限定两供字均五法必给，反而把𗰞排除，仅余𗘱、𘇩。',
 '𗛣':'前两件必取𗞞。末件可取四栏仅调异的𗿊，亦可取4854摇动同词字𗚛，均不足解释𗞞。'
}


def main(path, save):
    z,R,L,W,E = inputs(path)
    G = {r['字']:r for r in read('ninth_gaps') if r['可行切位']}
    C = {r['字']:r['原对'] for r in read('control')}
    seeds = {r['字'] for r in read('seed_status') if r['五法必给']}
    assert (len(G),len(C),len(seeds))==(108,90,389)
    assert not G.keys() & C.keys()
    links, refs, ix = defaultdict(set),defaultdict(set),defaultdict(set)
    loci=defaultdict(set)
    for y,s in z.items():
        for i in range(len(s)):
            for j in range(i+1,len(s)+1):
                ix[s[i:j]].add(y)

    def edge(x,y,label):
        if x!=y and x in z and y in z:
            if y not in STOP2:
                links[x].add(y)
            if x not in STOP2:
                links[y].add(x)
            refs[x,y].add(label)
            refs[y,x].add(label)

    for i,w in enumerate(W,1):
        if len(w['word'])==2:
            x,y = w['word']
            edge(x,y,'词'+str(i))
    for r in E.values():
        l,s = r['location'],r['text']
        loci[l].add(s)
        if '文海' in l and len(s)>=3 and s[1]=='𗫂':
            for y in set(s[2:]):
                edge(s[0],y,l)
    lexical = json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']
    assert {r['字'] for r in lexical if r['字'] in '𗟗𗎸' and
            r['释义']=='爬犁（雪橇）'}==set('𗟗𗎸')
    assert W[5370]['word']=='𗟗𗎸' and W[5370]['explanationCN']=='農具名'
    assert W[12249]['word']=='𘁤𘇾' and W[13334]['word']=='𘇾𗕪'
    assert any('𘁤𘈂' in t for t in loci['文海刻①67A42b'])
    with gzip.open(path/'entries.json.gz') as f:
        raw={a[0]:a[7] for a in json.load(f)['rows']}
    # As in resound.py, require unambiguous rime/tone and four parseable fields.
    fields=({x:split(r[0]) for x,r in raw.items()},
            {x:split(r[1].replace('ˑ','ꞏ')) for x,r in raw.items()},
            {x:partition(r[3],3) for x,r in raw.items()},
            {x:partition(r[4],4) for x,r in raw.items()})
    rh={}
    for x in z:
        nums={(r[22],r[23])for r in R[x] if r[22].isdigit() and r[23] in ('1','2')}
        if len(nums)==1:
            rh[x]=next(iter(nums))
    strict={x for x in rh if all(m.get(x,('',))[0]for m in fields)
            and all(m[x][1][-1]==rh[x][1] for m in (fields[0],fields[1],fields[3]))}
    assert len(strict)==5182
    on={x:tuple(m[x][0] for m in fields) for x in strict}
    en={x:tuple(m[x][1] for m in fields)+(rh[x],)for x in strict}

    def brief(x,y):
        return '/'.join(sorted(refs[x,y]))

    def explain(x,y):
        if y in links[x]:
            return brief(x,y)
        return ' '.join(t+'('+brief(x,t)+'、'+brief(t,y)+')'
                        for t in sorted(links[x]) if y in links[t])

    cases,scan,control,routes,tied=[],[],[],[],[]
    controls=Counter()

    proposed={t[0][0]:t for t in CASES}
    assert len(proposed)==len(CASES) and proposed.keys()<=G.keys()
    for x in sorted(G.keys()|C.keys()):
        h=links[x]
        extra=h|{v for y in h for v in links[y]}
        fan={r[i]+r[i+1]for r in R[x]for i in (27,35,37)
             if r[i] in z and r[i+1] in z and len({x,r[i],r[i+1]})==3}
        all_pairs=set()
        direct,plus,both,start,echo=set(),set(),set(),set(),set()
        for i in range(1,len(z[x])):
            a,b=z[x][:i],z[x][i:]
            for u in ix[a]-{x}:
                for v in ix[b]-{u,x}:
                    t=u+v
                    all_pairs.add((i,t))
                    if u in h and v in h:
                        direct.add(t)
                    if (u in h and v in extra) or (v in h and u in extra):
                        plus.add(t)
                        if x in G:
                            routes.append([x,i,u,v,explain(x,u),explain(x,v)])
                    if u in seeds and v in seeds:
                        both.add(t)
                    if u in seeds or v in seeds:
                        start.add(t)
                    if x in strict and u in strict and v in strict:
                        if (on[x]==on[u] and en[x]==en[v]) or (on[x]==on[v] and en[x]==en[u]):
                            echo.add(t)
        if x in C:
            pair=C[x]
            row=[x,pair]
            for q in (direct,plus,both,start):
                row.extend([len(q),int(pair in q)])
            row.extend([len(set(pair)&seeds), ''.join(sorted(set(pair)&seeds)),
                        ' '.join(sorted(plus)) if len(plus)<=4 else ''])
            controls[len(set(pair)&seeds)] += 1
            control.append(row)
            continue
        fixed=G[x]['必含供字']
        assert all_pairs
        assert set.intersection(*(set(t)for i,t in all_pairs))==set(fixed)
        pairs={t for i,t in all_pairs}
        if fixed:
            assert len(fixed)==1
            others={y for t in pairs for y in t}-{fixed}
            same={y for y in others if x in strict and y in strict and on[x]==on[y]}
            tail={y for y in others if x in strict and y in strict and en[x]==en[y]}
            assert all(fixed in t for t in pairs)
            tied.append([x,fixed,z[x],z[fixed],int(fixed in seeds),int(x in strict),
                         len(others),len(others&strict),len(others&seeds),
                         ''.join(sorted(same)),''.join(sorted(tail)),
                         ''.join(sorted(same&seeds)),''.join(sorted(tail&seeds)),
                         ' '.join(sorted(both))])
        if x in proposed:
            (_,u,v),i,route,ev,lim,grade,ids,passages=proposed[x]
            assert (i,u+v) in all_pairs
            if x in '𗞿𗙅𗮵𘑮𘞘':
                assert u+v in plus,x
            if x=='𗰈':
                assert both=={u+v} and on[x]==on[u] and z[x][::2]==z[u][::2]
            for l,*bits in passages:
                assert any(all(q in s for q in bits) for s in loci[l]),(l,bits,loci[l])
            assert all(1<=k<=len(W)for k in ids)
            cases.append([x,route,u+v,z[x][:i]+' ＋ '+z[x][i:],ev,lim,grade])
        scan.append([x,G[x]['分组'],z[x],fixed,len(all_pairs),len(pairs),len(fan),
                     len(fan&pairs),int(x in strict),len(echo),len(direct),len(plus),
                     len(start),len(both),' '.join(sorted(both)),NOTES.get(x,'')])
    routes.sort()
    for i,name in enumerate(('直连','转引','两起字','一起字')):
        print(name,'对照 可合、含原对、唯一、唯一且原对',
              sum(r[2+2*i]>0 for r in control),sum(r[3+2*i] for r in control),
              sum(r[2+2*i]==1 for r in control),sum(r[2+2*i]==1 and r[3+2*i] for r in control))
    print('逐项合计',[(sum(r[i]>0 for r in scan),sum(r[i]for r in scan))for i in range(4,14)])
    print('试案',[(r[0],r[-1])for r in cases])
    assert len(tied)==15 and len(routes)==14
    assert controls=={0:86,1:4}
    assert Counter(r[4]for r in tied)=={0:9,1:6}
    print('原对直接含起字数',controls)
    assert len({r[0] for r in routes})==8
    assert len(scan)==108 and sum(t[4]for t in scan)==114655
    assert sum(t[9]for t in scan)==sum(t[7]for t in scan)==0
    check('link10_scan','字 分组 本序 必含供字 切位拼法 供字对数 反切数 反切合 本字可比 两向声韵 直连 转引 至少一起字 两起字 两起字明细 另考',scan,save)
    check('link10_control','字 原对 直连对数 直连含原对 转引对数 转引含原对 两起字对数 两起字含原对 至少一起字对数 至少一起字含原对 原对中起字数 原对中起字 至多四对转引式',control,save)
    check('link10_routes','字 切位 前字 后字 前据 后据',routes,save)
    check('link10_tied','字 必含供字 本序 供字序 必含是起字 本字可比 另侧可供 另侧可比 另侧起字 另侧同声 另侧同余音 其中同声起字 其中同余音起字 两起字明细',tied,save)
    check('link10_cases','字 途径 供字 取法 依据 限制 级别',cases,save)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:
        p.error('Keep assertions enabled')
    args=p.parse_args()
    main(args.inputs,args.write)
