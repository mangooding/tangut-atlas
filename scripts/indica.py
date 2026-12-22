"""Check final substitutions, the separate length sign, and ordered borrowings in glosses."""
import argparse
import gzip
import json
import re
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
from lineage import VALID, check, read, inputs, ids_table, subtrees, HEAD

LEFT = {r['字'] for r in read('eighth') if not r['途径']}
GROUP = '𗠝𗠴𗖛𗖧𗖱𗗃𗈩𗈳𗖽𘑤'
THREE = [
    ['𘑤','释首三字','𘑠𗗙𘗒','𘦹𘡔𘡯','文海刻③20A12b','犊、之、呼连续出现，各取首、首、末。杂 M20.112 又有梵语一用，与 M09.221 同用切上𗖛。','中件取自高频虚词。𗗙与𗖽的综合韵分属37与36，不据二家同音定声符。'],
    ['𗯇','分句前三字','𗯋𗯴𗍫','𘢦𘢬𘥜','文海刻①49A51a','根、下、二独立成字，次第取首、首、末，保留首字的包围位置。词序8828首字亦为𗯋。','在释句中部起取，略去后文圆球二字。词序466又以𗂫居前，两词不能独证此拆法。']
]
TWO = [
    ['𘙼','互释省中','𘙲','𗽿','𘨼','𘤇𘤧','刻①10A52a嘴、③15B41a尖互释。①58A71a细长条并用尖与长。尖省中一件，余两件在本字仍为上下关系。','首件也可来自条、带等字。带与尖承同小韵切，不能把它们算作两条独立反切。']
]


def inspect_text(path, sheet, save):
    b=(path/'attest.json.gz').read_bytes()
    assert sha256(b).hexdigest()=='a2bae2cfbd4e1b7e353015b23e462981daee099d55fd5b0ff7d1afcdcfa8a1c2'
    lines=json.loads(gzip.decompress(b))['lines']
    a=[lines['wikisource-dharani:line-'+str(i)] for i in range(1,48)]
    assert all(t['revision']==909689 for t in a)
    if sheet:
        s=sheet.read_text('utf-8')
        # HTML of the pinned revision (template markup can change).
        pairs=re.findall(r'upright;">([^\n]*?)</span>(?:<sup .*?</sup>)?\s*</p><p><i>([^\n]*?)</i>',s)
        assert len(pairs)==46
        for i,(p,b) in enumerate(pairs):
            st=re.sub('<[^>]+>','',re.sub('(?s)<sup .*?</sup>','',p))
            assert st==a[i]['text'] and p.count('<small>𗓌</small>')==st.count('𗓌')
            assert st.count('𗡿𗶴')==b.count('svāhā')+b.count('svahā')
            assert b.count('svahā')==int(i==36)
        assert 'bodhaya bodhaya bodhayā' in pairs[26][1]
        print('Checked small type and Sanskrit for',len(pairs),'parallel lines.')
    rows=[]
    for i,t in enumerate(a,1):
        s=t['text']
        attested=re.sub(r'\[.*?\]','',s)
        rows.append(['𗓌',i,s.count('𗓌'),attested.count('𗓌'),''.join(re.findall('(.)𗓌',attested)),
                     s.count('𗡿𗶴'),s.count('𗡿𗓌𗶴')+s.count('𗡿𗶴𗓌'),
                     *[attested.count(x)for x in GROUP+'𘙲']])
    assert [sum(r[i] for r in rows) for i in [2,3,5,6]]==[72,71,26,0]
    assert '𗆠𗞞𘁂　𗆠𗞞𘁂　𗆠𗞞𘁂𗓌' in a[26]['text']
    print('small, unbracketed, svaha, marked, pairs', [sum(r[i]for r in rows) for i in [2,3,*range(5,len(rows[0]))]])
    check('indica_lines','字 行 含方括号 去方括号 所附前一字 莎诃 莎诃见长注 '+' '.join(GROUP+'𘙲'),rows,save)


def substitution(Z,ids,words,save):
    idx=defaultdict(list)
    for x in sorted(Z):
        idx[ids[x]].append(x)
    rows=[]
    for i,w in enumerate(words,1):
        s=w['word']
        if len(s)!=2 or len(set(s))!=2 or not set(s)<=VALID:
            continue
        a,x=s
        if len(Z[a])<2 or Z[a][-1]=='𘨼':
            continue
        proposal=ids[a][:-1]+'𘨼'
        predict=''.join(idx.get(proposal,()))
        if predict or '梵' in w['explanationCN']:
            rows.append([x,i,a,ids[a],proposal,predict,int(x in predict),int('梵' in w['explanationCN'])])
    assert {r[1]for r in rows if r[6] and r[7]}=={1304,4215,4254,5602}
    assert next(r[5]for r in rows if r[1]==4289)=='𗖧'
    assert ids['𘑤']!='⿰𘡒𘨼'==ids['𗖧'] and ids['𗓌']=='⿱𘡊'+ids['𘙲']
    print('projection',Counter((r[-1],bool(r[-3]),r[-2])for r in rows))
    check('indica_replace','字 词序 首字 首字形 预期形 同形字 命中 汉释有梵',rows,save)


def readings(path,Z,save):
    raw={r[0]:r[7] for r in json.load(gzip.open(path/'entries.json.gz'))['rows']}
    wh={r['char']:r for r in json.load(gzip.open(path/'wenhai.json.gz'))['heads']}
    rows=[]
    for group,chars in [('同左','𗰵𗰱𗰴'),('同末二件','𗅻𗿘'),('口与带参照','𗽿𘙵'),('盈盈','𗖽𘑤')]:
        origin=wh[chars[0]]
        for x in chars:
            a=wh[x]
            if group!='盈盈':
                assert a['via']==origin['via'] and a['fanqie']==origin['fanqie']
            if group in ('同左','同末二件'):
                assert all(raw[x][j]==raw[chars[0]][j] for j in (0,1,3,4))
            if group=='同末二件':
                assert Z[x].endswith('𘢡𘤺')
            assert wh[x]['stated']==(a['pos']==a['via'])
            rows.append([x,group,Z[x],a['pos'],a['via'],'明载' if a['stated'] else '承用',a['fanqie'][:2],
                         *[raw[x][j] for j in (0,1,3,4)]])
    check('indica_sounds','字 比较 构件序 字位 切语所出 所据 切字 李 龚 三宅 克',rows,save)


def retest(Z,R,L,save):
    # Check structural competitors for the five persistent relations. Hold the
    # cut and other source fixed, allow one internal omission in the tested span.
    def rt(x):
        v={(r[22],r[23])for r in R[x]if r[22].isdecimal() and r[23] in ('1','2')}
        return '/'.join(next(iter(v))) if len(v)==1 else ''
    rows=[]
    for x,y,h in [('𗎬','𗯂','𘤃𘡤'),('𗑼','𘑎','𘡊𘦳𘠢'),('𗘏','𗄏','𘠁𘥦'),('𗦩','𗑖','𘠐𘥤'),('𘍚','𘍜','𘦦𘣍'),('𗁄','𗂾','𘠁𘦧')]:
        assert h in Z[y] or (x=='𗁄' and h.replace('𘦧','𘦦') in Z[y])
        direct={u for u,z in Z.items()if h in z and u!=y}
        skip={u for u,z in Z.items()if u!=y and u not in direct and
              any(h[:i]+c+h[i:] in z for c in set(z) for i in range(1,len(h)))}
        assert x in direct|skip
        for u in sorted(direct|skip):
            rows.append([x,y,h,u,Z[u],'连取' if u in direct else '省中',rt(u),rt(y),L.get(u,''),L.get(y,'')])
    check('indica_compete','字 后字 据段 候选 候选形 取法 候选韵调 后字韵调 候选李 后字李',rows,save)
    print('competitors',Counter(r[0] for r in rows))


def endpoint_test(obs,Z,ids,save):
    # All eight first/last choices. For each, also match texts within groups
    # of graphs sharing the first component and the outer IDS operator.
    from fractions import Fraction
    heads=defaultdict(set)
    strata=defaultdict(set)
    for i,(x,_,_) in enumerate(obs):
        heads[Z[x]].add(i)
        strata[Z[x][0],ids[x][0]].add(i)
    rows=[]
    for rule in product('首末',repeat=3):
        got=[]
        groups={}
        alt=0
        exp=Fraction()
        for i,(x,s,_) in enumerate(obs):
            matched=set()
            for j in range(len(s)-2):
                u=s[j:j+3]
                if not set(u)<=VALID or len(set(u))!=3:
                    continue
                p=''.join(Z[d][0 if a=='首' else -1] for d,a in zip(u,rule))
                matched.update(k for k in heads.get(p,()) if obs[k][0] not in u)
            alt+=len(matched)
            group=strata[Z[x][0],ids[x][0]]
            exp+=Fraction(len(matched&group),len(group))
            if i in matched:
                got.append(x)
                groups[x]=len(group)
        rows.append([''.join(rule),len(obs),len(got),''.join(sorted(got)),alt,
                     len(strata),sum(len(v)==1 for v in strata.values()),format(float(exp),'.6f'),
                     ''.join(sorted(x for x in got if x in LEFT)),
                     ' '.join(x+str(n) for x,n in sorted(groups.items()))])
    assert rows[1][2:5]==[2,'𗯇𘑤',17]
    check('indica_endpoints','取位 条数 合于本释 本释字 全体可合格数 同首件同结构类 其中单条类 类内互换期望 命中余字 本释字各类条数',rows,save)


def gloss_test(Z,ids,words,E,save):
    data=[(t['text'][0],t['text'][2:],t['location']) for t in E.values()
          if t['work']=='文海宝韵' and t['text'][1:2]=='𗫂' and t['text'][0] in VALID]
    obs=[r for r in data if len(Z[r[0]])==3]
    print('definitions',len(data),len(obs),len({x for x,_,_ in obs}),len(LEFT&{x for x,_,_ in obs}))
    assert len(obs)==849
    endpoint_test(obs,Z,ids,save)
    summary=[]
    pos=[]
    pool=defaultdict(list)
    for i,(x,_,_) in enumerate(obs):
        pool[Z[x]].append(i)
    for mode in ['原次序','首首末','异序','去三虚字','仅释首','分句起']:
        rows=[]
        for i,(x,s,loc) in enumerate(obs):
            matches=set()
            for j in range(len(s)-2):
                u=s[j:j+3]
                if not set(u)<=VALID or len(set(u))!=3:
                    continue
                if mode=='去三虚字' and set(u)&set('𗗙𘃞𘘥'):
                    continue
                if mode=='仅释首' and j or mode=='分句起' and j and s[j-1]!='𘃞':
                    continue
                for seq in ([''.join(t)for t in permutations(u)if ''.join(t)!=u] if mode=='异序' else [u]):
                    parts=[set(Z[d])for d in seq]
                    if mode=='首首末':
                        parts=[Z[d][p]for d,p in zip(seq,[0,0,-1])]
                    for a in product(*parts):
                        for k in pool.get(''.join(a),()):
                            if obs[k][0] not in u:
                                matches.add(k)
                                if k==i and mode=='原次序':
                                    pos.append([x,loc,ids[x],j+1,u,*[ids[d]for d in u],
                                        int(not j or s[j-1]=='𘃞'),int(''.join(Z[d][q]for d,q in zip(u,[0,0,-1]))==Z[x]),
                                        int(x in LEFT)])
            rows.append(matches)
        for label,idx in [('全部',list(range(len(obs)))),('余字',[i for i,(x,_,_)in enumerate(obs) if x in LEFT])]:
            # Uniform bijection of heads onto texts within this sample. E is exact by linearity.
            targets=set(idx)
            got=[obs[i][0]for i in idx if i in rows[i]]
            summary.append([mode,label,len(idx),len(got),sum(len(rows[i]&targets) for i in idx),''.join(sorted(got))])
    print(summary)
    assert {r[0] for r in pos if r[-1]}=={r[0]for r in THREE}
    for x,_,u,z,loc,*_ in THREE:
        assert x in LEFT and Z[x]==z and any(r[:2]==[x,loc] and r[4]==u and r[-2] for r in pos)
    check('indica_frames','字 释文位置 目标形 起位 连续字 第一形 第二形 第三形 分句起 首首末 余字',sorted(pos),save)
    check('indica_controls','方式 样本 条数 实合条数 可合格数 实合字',summary,save)
    check('indica_three','字 途径 供字 构件序 释文位置 依据 限制',THREE,save)
    gloss=defaultdict(set)
    for x,s,loc in data:
        gloss[x].update(set(s)&VALID-{x})
    # Reciprocal headword reference plus internal omission; keep both end components.
    hits=[]
    for x in sorted(gloss):
        if len(Z[x])!=3:
            continue
        for y in sorted(gloss[x]):
            if x not in gloss.get(y,()) or len(Z[y])!=3:
                continue
            for a,b in [(0,2),(1,3)]:
                p=Z[x][a:b]
                if p!=Z[y][::2]:
                    continue
                hits.append([x,y,ids[x],ids[y],a+1,p,int(p in subtrees(ids[x])),int(x in LEFT)])
    print('mutual',hits[:8],len(hits))
    assert words[8827]['word']=='𗯋𗯇' and words[465]['word']=='𗂫𗯇'
    assert any(r[:2]==['𘙼','𗽿']for r in hits) and {'𘙲','𗽿'}<=gloss['𘘲']
    check('indica_drop','字 互释字 本形 对形 起位 省后两件 本形独立成块 余字',hits,save)
    check('indica_cases',HEAD,TWO,save)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--html',type=Path,help='optional Wikisource oldid=909689 HTML check')
    p.add_argument('--write',action='store_true')
    a=p.parse_args()
    if not __debug__:
        p.error('Keep assertions enabled.')
    Z,R,L,words,E=inputs(a.inputs)
    readings(a.inputs,Z,a.write)
    retest(Z,R,L,a.write)
    ids=ids_table(a.inputs,Z)
    inspect_text(a.inputs,a.html,a.write)
    substitution(Z,ids,words,a.write)
    gloss_test(Z,ids,words,E,a.write)
