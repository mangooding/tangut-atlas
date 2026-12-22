"""Eighth pass. Word-conditioned segments, alternatives to reciprocal sources and witness bounds."""
import argparse
import csv
import gzip
import json
import re
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from bridges import partition
from extend import DIR, VALID, read
from pearl import collate
from revisit import inputs
from seventh import check
from strata import collect

CYCLES = ['𗁹𗙉','𗎎𘇨','𗘵𘟟','𗮋𘚄','𘍄𘘎']
COMMON = ['𘠁𘧀','𘡊𘢓','𘫨','𘩁','𘦢']
TAIL = '𘡊𘢓'
REG = {r['字']:r for r in read('seventh') if not r['路径']}
SUB = {r['字'] for r in read('review')}
TABS = ['resound_cases','lexeme_cases','scarce_cases','lineage_cases']
HEAD = '字 途径 前字 后字 前段 后段 依据 限制'
OLD = [
 ('𗎎','异词共尾','𗎒','𗘓','𘠱',TAIL,'词序2662与4466。冷飕飕、青虚两词分别取冷与青的一部分。','并无虚先于飕的纪年。'),
 ('𘇨','异词共尾','𗴂','𗘓','𘥓',TAIL,'词序9660与4466。白皑皑、青虚同构。','不据虚字给共尾注音。'),
 ('𗍇','异词共尾','𗍗','𗘓','𘠨𘠁',TAIL,'词序2458与4466。黑参参与青虚同构。','黑的前两件在线性序列上相连，并非一棵独立子树。'),
 ('𘟟','刀条并释','𗂴','𗅭','𘫨','𘦳','《文海》刻①88B31a，砍断与削剥为刀的两用。词序924、501。','削与砍四栏声母不同，只能用义类和同条并见立说。'),
 ('𘍄','同音同切下','𗬩','𗲩','𘦢','𘨱','《文海》杂M02.131与14.141同下字𗪺，四栏同音。14A41b、30A62b互释。','新《同音》分列Ⅴ141与139。共件有110个字用，借音方向未明。')
]
NEW = [
 ('𗠴','梵语换末','𗠝',y,'𘡯','𘨼',f'词序5602对{j}。杂M19.262至M20.111四条连续换末。','同族参照有三个。不能把共件一律读作上声或长音。')
 for y,j in zip('𗖧𗗃𗈳',[4215,4254,1304])
] + [
 ('𗑖','同式换尾','𗑉','𗦩','𘡊','𘠐𘥤','词序3213眼色、6829染病。两词均保留头两件的次序，首件各异。','所取末两件跨不同结构。实换仅末件，不能据此认为眼色和染病有同一语义。'),
 ('𘍚','全形与同词','𘍐','𗹊','𘦦','𘣍𘤅','词序14473穷尽。《文海》刻①11A13a释疲倦，12A52a以本字训尽，77A23a有劳苦。','保留同词字右部，左部与劳苦同形。尽的部分旧案也用穷，须检验循环。'),
 ('𘖮','同词义近','𘖯','𗄰','𘨝𘡔','𘣹','词序16571镬焦，同词字去末。15154干焦见《文海》刻①12A61b。借另一训干字补末。','乾焦的乾实写𘑸，非𗄰。末件也见于潮湿和涂抹，属较弱的换词假设。')
]


def ids_table(path, Z):
    with (path/'TangutIDS.txt').open(encoding='utf-8-sig') as f:
        ids = {r[1]:r[2] for r in csv.reader(f,delimiter='\t') if r}
    ids.update({r['char']:r['ids'] for r in json.load(gzip.open(path/'sup.json.gz'))['characters']
                if r['block']=='supplement'})
    # Apply the same four glyph corrections to leaves only. Preserve operator arity.
    for x,z in Z.items():
        it = iter(z)
        ids[x] = re.sub('[𘠀-𘫿]',lambda m:next(it),ids[x])
        assert re.sub('[⿰-⿿]','',ids[x]) == z
    return ids


def subtrees(s):
    out = defaultdict(set)
    def one(i):
        a, j = s[i], i+1
        n = 3 if a in '⿲⿳' else 2 if '⿰'<=a<='⿿' else 0
        for _ in range(n):
            j = one(j)
        out[re.sub('[⿰-⿿]','',s[i:j])].add(s[i:j])
        return j
    assert one(0)==len(s)
    return out


def word_test(Z, ids, words, wh, raw, alt, save):
    partners = defaultdict(list)
    index = defaultdict(list)
    groups = []
    for i,w in enumerate(words,1):
        s=w['word']
        if len(s) not in (2,3) or s[0]==s[1] or len(set(s[1:]))>1 or not set(s)<=VALID:
            continue
        u,x=s[:2]
        partners[x].append((u,i))
        index[len(s)].append(u)
    assert len(index[2])==15831 and len(index[3])==22
    total,complete = Counter(), Counter()
    for side in ['尾','首']:
        fam = defaultdict(dict)
        for x in sorted(Z):
            z=Z[x]
            for j in range(1,len(z)):
                c,d=(z[j:],z[:j]) if side=='尾' else (z[:j],z[j:])
                fam[c][x]=[(u,i,d) for u,i in partners[x] if d in Z[u]]
        for c,g in sorted(fam.items()):
            m=len(g)
            if m<2:
                continue
            k=(side,min(m,5))
            total[k]+=1
            if not all(g.values()):
                continue
            complete[k]+=1
            if m<3 and not set(g)&REG.keys():
                continue
            for x,r in g.items():
                for u,i,d in r:
                    n=len(words[i-1]['word'])
                    al=alt.get(x,'')==ids[x] and alt.get(u,'')==ids[u]
                    groups.append([x,c,side,m,i,u,d,ids[u],ids[x],' '.join(sorted(subtrees(ids[x])[c])),
                                   len(partners[x]),sum(d in Z[y] for y in index[n]),len(index[n]),int(al)])
    check('lineage_families','字 共段 位置 同段字数 词序 词首 所余 首字结构 目标结构 共段子树 目标词数 可配首位 同式词数 异表结构全同',groups,save)
    check('lineage_counts','位置 字数下限组 段数 每字有式',
          [[s,m,total[s,m],complete[s,m]]for s in ['首','尾']for m in (2,3,4,5)],save)
    assert sum(complete[s,m] for s,m in total if m>=4)==1
    assert {x for x in Z if TAIL in Z[x]}==set('𗍇𗎎𘇨𗘓')
    assert all('⿱'+TAIL in subtrees(ids[x])[TAIL] for x in '𗍇𗎎𘇨𗘓')
    print('edge families',total,complete)
    # Locate every two-sign entry with 梵 in the Chinese label, including non-transcriptions.
    rows=[]
    for i,w in enumerate(words,1):
        s=w['word']
        if len(s)!=2 or '梵' not in w['explanationCN'] or not set(s)<=VALID:
            continue
        u,x=s
        rows.append([x,i,u,ids[u],ids[x],wh.get(u,''),wh.get(x,''),
                     int(len(Z[x])>1 and Z[u][:-1]==Z[x][:-1] and Z[u][-1]!=Z[x][-1]),
                     *[raw.get(y,['']*5)[j] for j in [0,1,3,4] for y in s]])
    assert {r[1] for r in rows if r[7] and Z[r[0]].endswith('𘨼')}=={1304,4215,4254,5602}
    check('lineage_sanskrit','字 词序 词首 首字结构 次字结构 首字位 次字位 仅换末件 首李 次李 首龚 次龚 首三宅 次三宅 首克 次克',rows,save)
    print('梵',len(rows),sum(r[7]for r in rows))
    # Alternative explanation by moving the same components.
    rows=[]
    by_shape=defaultdict(set)
    for x,z in Z.items():
        by_shape[''.join(sorted(z))].add(x)
    for x in sorted(REG):
        for y in sorted(by_shape[''.join(sorted(Z[x]))]-{x}):
            rows.append([x,y,ids[x],ids[y],','.join(str(i) for i,w in enumerate(words,1)if w['word'] in (x+y,y+x))])
    check('lineage_swaps','字 同件字 本字结构 他字结构 二字同词',rows,save)
    assert len(rows)==4


def loop_test(Z,ids,raw,R,words,E,save):
    rows=[]
    for p,c in zip(CYCLES,COMMON):
        for x,y in [p,p[::-1]]:
            matches=[]
            for j in (0,1,3,4):
                (a,b),(d,e)=[partition(raw[t][j],j)for t in (x,y)]
                matches.append('缺'if not a or not d else ('声' if a==d else '')+('余' if b==e else '') or '异')
            cuts=set()
            for r in R[x]:
                for j in (27,35,37):
                    if y in r[j:j+2]:
                        cuts.add((r[21] if j==27 else r[33])+('上' if y==r[j] else '下'))
            pos=[str(i)for i,w in enumerate(words,1) if x in w['word'] and y not in w['word']]
            ex=sorted({t['location'] for t in E.values() if x in t['text'] and y not in t['text']
                       and t['work'] not in ('文海宝韵','同音')})
            rows.append([x,y,c,sum(c in z for z in Z.values()),ids[x],' '.join(sorted(subtrees(ids[x])[c])),
                         *[raw[x][j]for j in (0,1,3,4)],*matches,','.join(sorted(cuts)),','.join(pos),'、'.join(ex)])
    check('lineage_loops','字 另一字 共段 含段字数 结构 共段子树 李 龚 三宅 克 李同 龚同 三宅同 克同 对字作切字 不含对字的词序 不含对字的非字书例位',rows,save)
    assert [r[0]for r in rows if r[14]]==['𘇨']
    assert all(raw['𗬩'][j]==raw['𘍄'][j] for j in (0,1,3,4))
    assert all('𗪺' in {r[28]for r in R[x]}for x in '𗬩𘍄')
    assert {x for x in Z if '𘦢' in Z[x] and raw.get(x,[''])[0]=='kie1'}=={'𗬩','𘍄'}
    assert any('𗅭𘟟' in t['text'] and '𗂴𘘱' in t['text'] and '88B31a' in t['location'] for t in E.values())
    assert any('𘍗𘍙' in t['text'] and set('𘍐𘓇𘍖')<=set(t['text']) and '77A23a' in t['location'] for t in E.values())
    assert {Z['𘍐']+c for c in Z['𘓇']}=={Z[x] for x in '𘍖𘍗'}
    for x,k,u,v,h,t,*rest in OLD+NEW:
        assert Z[x]==h+t and h in Z[u] and t in Z[v] and len({x,u,v})==3
    check('lineage_cases',HEAD,NEW,save)
    check('lineage_routes',HEAD,OLD,save)

def split_family(Z,E,save):
    # X, AB, XA, XB (or AX, BX). All four different. No information from glosses at enumeration.
    by_z=defaultdict(set)
    for x,z in Z.items():
        by_z[z].add(x)
    examples=defaultdict(set)
    for key,t in E.items():
        for x in set(t['text'])&VALID:
            examples[x].add(key)
    groups=defaultdict(Counter)
    h2=sorted(x for x,z in Z.items()if len(z)==len(set(z))==2)
    only=[]
    for a in sorted(x for x,z in Z.items()if len(z)==1):
        for b in h2:
            if Z[a] in Z[b]:
                continue
            for d in (1,-1):
                h,j=[by_z.get((Z[a]+c)[::d],()) for c in Z[b]]
                for u in sorted(h):
                    for v in sorted(j):
                        g=groups[a,'首'if d==1 else '末']
                        g['n']+=1
                        keys=[examples[x]for x in (a,b,u,v)]
                        count=Counter(t for sec in keys for t in sec)
                        most=max(count.values(),default=0)
                        g[most]+=1
                        g['each']+=int(all(keys))
                        if most==4:
                            only.append(a+b+u+v)
                            assert any('77A23a' in E[k]['location'] for k,n in count.items()if n==4)
    assert only==['𘍐𘓇𘍖𘍗']
    print('拆一为二',sum(groups.values(),Counter()))
    check('lineage_split','字 位置 四字组 四字各有例 无例 最多同见一字 最多同见二字 最多同见三字 四字同见',
          [[a,d,g['n'],g['each'],*[g[i]for i in range(5)]]for (a,d),g in sorted(groups.items())],save)


def partials(Z,save):
    notes=[
    ('𗐮','𗟉','取末两件','词序5336乳头、6403球丸。《文海》刻①62A71a并释。','全形可从另一字截得，反向加件也通。'),
    ('𗛣','𗚛','换中','词序4854摇动。4853同译的𗇾也含𗚛全序。','同框不决定新添𘥤的来源。'),
    ('𗏒','𗏎','同首','词序2895肚肠，另有2896腹肚。','𘣃𘠢另六字有之，未定所取。'),
    ('𘔱','𗳕','全件互倒','词序16088歪斜、9522马口。《同音》丁5B45背隐。','反推再用此字解𗳕会成环。'),
    ('𘝤','𘝣','加两件','词序17736秽浊。《文海》刻①61A52a、①51A31a同释不清。','抄出浊的全形，仍无𘤳𘠢的出处。'),
    ('𘍙','𘍗','同首','词序14472辛苦。《文海》刻①77A23a同条另有𘍐、𘍖、𘓇。','𘡊𘦗连序不见第二字，四字合式不能自动证明第五字。'),
    ('𘜰','𘜱','同首','词序17473。《掌中珠》38.3.4另配𗗹。','仅有两字含𘪟，𘡵一段的出处不明。'),
    ('𘛆','𘛈','同首','《掌中珠》27.3.5木檻。参器皿、罐两字。','𗝠既在同词又作切上，但无一整件相同。'),
    ('𗭶','𗭮','换尾','词序8583绒衰。保留前两件。','末两件𘢌𘠁见字较多，义无专属。'),
    ('𗻠','𗻱','同首','词序10993草名。另词5010芜荑的𗟑音同，形别。','同训荑还不足以合并两字。'),
    ('𘑤','𘑠','同首','词序4289盈盈。《文海》刻③20A12b兼言呼犊。','首件可连到犊，余段无他字整供。'),
    ]
    rows=[]
    for x,y,k,why,lim in notes:
        assert x in REG and x!=y and set(Z[x])&set(Z[y])
        rows.append([x,REG[x]['分组'],y,Z[x],Z[y],k,why,lim])
    check('lineage_partial','字 分组 参照 本序 参照序 关系 依据 限制',rows,save)

def attested_columns(path):
    contents=(path/'attest.json.gz').read_bytes()
    assert sha256(contents).hexdigest()=='a2bae2cfbd4e1b7e353015b23e462981daee099d55fd5b0ff7d1afcdcfa8a1c2'
    lines=json.loads(gzip.decompress(contents))['lines']
    cols=[defaultdict(list)for _ in range(5)]
    for k,t in lines.items():
        if k.startswith('wikisource-liangzhou-stele:'):
            for x in sorted(set(t['text'])&VALID):
                cols[0][x].append(t['label'].split()[-1])
    main,wb,*_=collate(path)
    for rows,offset in [(main,1),(wb,3)]:
        for r in rows:
            if r[3] not in ('正文','轮图','俄影'):
                continue
            for j in [0,1]:
                for x in sorted(set(r[5+j*2])&VALID):
                    cols[offset+j][x].append(r[0])
    return cols


def witnesses(path,Z,E,save):
    cols=attested_columns(path)
    witness_sets=[set(c)for c in cols]
    a,b,c,d,e=witness_sets
    assert len(a)==614 and not a&SUB and len(b|c|d|e)==1511
    assert len((b|c|d|e)&REG.keys())==10
    assert any('𗶟𘒂' in v['text'] and '68B22a' in v['location'] for v in E.values())
    focus=set(''.join(CYCLES)+'𗍗𗎒𗴂𗘍𗘓𗍇𗂴𗬩𗲩𘆪𘆷𘍬𘍮𘗔𘗘𗄃𗄅𗄍𗘌𗡮𗋂𘝣𘝤𘍐𘍗𘍖𘓇𘍙𗘾𘛆𗶟𘒂')
    focus.update(r['代表字']for r in read('basis')[:65])  # v1.7 sample
    pairs=collect()+[(r['字'],r['前字'],r['后字'],k) for k in TABS+['lineage_routes']for r in read(k)]
    focus.update(''.join(x+u+v for x,u,v,k in pairs))
    check('lineage_locations','字 凉州录段 珠正文夏词 珠正文左注 俄影夏词 俄影左注',
          [[x,*[','.join(col[x]) for col in cols]]for x in sorted(focus) if x in a|b|c|d|e],save)
    rows=[]
    for name,S in [('碑',a),('正文夏',b),('正文左',c),('正文合',b|c),('俄影合',d|e),
                   ('珠合',b|c|d|e),('碑与珠',a|b|c|d|e)]:
        pieces=set(''.join(Z[x] for x in S))
        # Given witnessed whole graphs, repeatedly close under the recorded two-source hypotheses.
        known=set(S)
        steps=[]
        while True:
            more={x for x,u,v,k in pairs if u in known and v in known}-known
            if not more:
                break
            steps.append(len(more))
            known.update(more)
        rows.append([name,len(S),len(S&SUB),len(S&REG.keys()),len(pieces),
                     sum(set(z)<=pieces for z in Z.values()),len((known-S)&SUB),
                     '+'.join(map(str,steps)),''.join(sorted((known-S)&REG.keys()))])
        print(rows[-1])
    check('lineage_dates','取材 字种 原组见字 余组见字 单件种 单件齐备 双源另排 分层 余组另排',rows,save)
    # Count candidate segment donors including unsolved cases. Never let a target supply itself.
    lookup=defaultdict(set)
    for y,z in Z.items():
        for i in range(len(z)):
            for j in range(i+1,len(z)+1):
                lookup[z[i:j]].add(y)
    extra=[]
    for x in sorted(REG):
        for i in range(1,len(Z[x])):
            h,t=Z[x][:i],Z[x][i:]
            U,V=lookup[h]-{x},lookup[t]-{x}
            def choices(domain):
                return len(domain&U)*len(domain&V)-len(domain&U&V)
            extra.append([x,i,h,t,len(U),len(V),''.join(sorted(U)) if len(U)<=3 else '',
                          ''.join(sorted(V)) if len(V)<=3 else '',choices(VALID),choices(VALID-SUB),
                          choices(a),choices(b|c),choices(b|c|d|e),choices(a|b|c|d|e)])
    check('lineage_segments','字 切位 前段 后段 可供前 可供后 至多三前 至多三后 全表对 组外对 碑对 珠正文对 珠全对 碑珠对',extra,save)

def main(path,save):
    Z,R,_,words,E=inputs(path)
    ids=ids_table(path,Z)
    raw={r[0]:r[7] for r in json.load(gzip.open(path/'entries.json.gz'))['rows']}
    wh={r['char']:r['pos']for r in json.load(gzip.open(path/'wenhai.json.gz'))['heads']}
    alt={r['字']:r.get('结构') for r in json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']}
    word_test(Z,ids,words,wh,raw,alt,save)
    loop_test(Z,ids,raw,R,words,E,save)
    split_family(Z,E,save)
    partials(Z,save)
    witnesses(path,Z,E,save)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    if not __debug__:
        p.error('Keep assertions enabled.')
    main(args.inputs,args.write)
