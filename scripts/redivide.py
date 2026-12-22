"""Audit subcomponent joins in the 49 heads without any two-piece IDS join.

python scripts/redivide.py --inputs ../.tangut [--write]
Uses the same files and headword universe as resound.py, plus tin6.json
and the checksummed West variant inventory used by few.py. The target's
two IDS columns index the resulting shape. Actual cuts are in N4522 codes.
A code match does not show layout, stroke identity or design chronology.
"""
import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path

from bridges import partition
from extend import split, VALID, read
from few import variants, table
from revisit import inputs


def single_edit(a,b):
    if len(a)>len(b):
        a,b=b,a
    if len(a)==len(b):
        return sum(c!=d for c,d in zip(a,b))==1
    return len(a)+1==len(b) and any(b[:j]+b[j+1:]==a for j in range(len(b)))


def build(base,write):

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
    on = {x:tuple(m[x][0] for m in fields) for x in strict}
    en = {x:tuple(m[x][1] for m in fields)+(rh[x],) for x in strict}
    X = {r['字']:r['分组'] for r in read('eighth') if not r['途径'] and int(r['全表形式'])==0}
    assert len(X)==49 and len(strict)==5182
    tin = {r['字']:r for r in json.loads((base/'tin6.json').read_text('utf-8-sig'))['characters']}
    st = {x:r['N4522笔画码'] for x,r in tin.items() if r.get('N4522笔画码') and x in VALID}
    st.update({r['字']:r['笔画码'] for r in read('strokes') if r['字'] in VALID})
    assert len(st)==5920 and set(X)<=st.keys()
    db,alt = variants(base/'few11var.html',Z)
    lex,loc = defaultdict(set),defaultdict(set)
    for w in words:
        if len(w['word'])==len(set(w['word']))==2 and set(w['word'])<=st.keys():
            a,b=w['word']
            lex[a].add(b)
            lex[b].add(a)
    for t in E.values():
        heads = set(t['text']) & st.keys()
        for x in heads:
            loc[x].update(heads-{x})
    def inverted(data):
        idx = defaultdict(set)
        for x,vals in data.items():
            for v in vals:
                idx[v].add(x)
        return {x:set().union(*(idx[v] for v in vals))-{x} for x,vals in data.items()}
    att = inverted({x:{('切',s) for s in cuts[x]} | {('新',r[13],r[14]) for r in R[x]
                    if r[13] and r[14].isdecimal()} for x in st})
    dual = inverted({x:{(L[x],raw[x][3])} if x in raw and L.get(x) and raw[x][3]
                     and L[x][-1] in '12' and raw[x][3][-1].isdigit() else set() for x in st})
    sound = inverted({x:{(on[x],en[x])} if x in strict else set() for x in st})
    sr = defaultdict(set)
    for y,z in st.items():
        for i in range(len(z)):
            for j in range(i+3,len(z)+1):
                sr[z[i:j]].add(y)
    # Complete, unrestricted stroke-code joins. Counts are per cut and donor pair.
    def joins(x,n):
        z=st[x]
        for i in range(n,len(z)-n+1):
            h,t=z[:i],z[i:]
            a,b=sr[h]-{x},sr[t]-{x}
            if a and b:
                yield h,t,a,b
    def ncomb(a,b):
        return len(a)*len(b)-len(a&b)
    # Matched-source controls. No independence or significance implied.
    controls = defaultdict(lambda: defaultdict(set))
    cnames = ['同切或新同音两源','同切或新同音前加同词后','同例前加同词后',
              '李三宅同音整前加同李声母后','四套同音整前换一码加同词后','再限同位异写有旁例']
    for x in sorted(st):
        for h,t,a,b in joins(x,4):
            forms=[(a&att[x],b&att[x]),(a&att[x],b&lex[x]),(a&loc[x],b&lex[x]),
                   ({u for u in a&dual[x] if h==st[u]},
                    {v for v in b if P[x][0] and P[x][0]==P[v][0]})]
            for name,(aa,bb) in zip(cnames,forms):
                for u in aa:
                    for v in bb-{u}:
                        controls[name][x].add((u,v,h,t))
        for u in sound[x]:
            h,t=st[x][:len(st[u])],st[x][len(st[u]):]
            if min(len(h),len(t))<4 or not single_edit(st[u],h):
                continue
            for v in sr[t]&lex[x]-{u,x}:
                controls[cnames[4]][x].add((u,v,h,t))
                p,q=Z[u],Z[x][:len(Z[u])]
                diff=[(c,d) for c,d in zip(p,q) if c!=d]
                if (len(p)==len(q) and len(diff)==1 and set(alt[diff[0]])-{x,u,v}
                        and Z[x][len(p):] and Z[v].endswith(Z[x][len(p):]) and st[v].endswith(t)):
                    controls[cnames[5]][x].add((u,v,h,t))
    summary=[]
    for name in cnames:
        d=controls[name]
        summary.append([name,len(st),len(d),sum(map(len,d.values())),len(X),len(set(d)&set(X)),
                        ''.join(sorted(set(d)&set(X))),''.join(sorted(set(d)-set(X))[:8])])
    # For the 49 only, compare unanchored and phonologically anchored spans,
    # and collect independently locatable lexical and contextual alternatives.
    scans,details=[],[]
    for x in sorted(X):
        n4,n3,sy,full=0,0,0,0
        union=loc[x]|lex[x]
        pool=union|att[x]|set(''.join(cuts[x]))&st.keys()
        pool.discard(x)
        for h,t,a,b in joins(x,3):
            n=ncomb(a,b)
            n3+=n
            if min(len(h),len(t))>=4:
                n4+=n
            if x in strict:
                aa={u for u in a if on.get(u)==on[x]}
                bb={v for v in b if en.get(v)==en[x]}
                sy+=ncomb(aa,bb)
                for u in aa:
                    for v in bb-{u}:
                        if u in sound[x] or v in sound[x]:
                            full+=1
                            details.append([x,'四声韵且一全同',u,v,h,t,h,t])
        # Both target parts at least four codes, one wholly preserved and
        # the other at most one insertion, deletion, or substitution away.
        def close_to(h):
            for y in sorted(pool):
                if h in st[y]:
                    yield y,h
                else:
                    options={st[y][i:i+j] for j in (len(h),len(h)-1,len(h)+1) if j>=3
                             for i in range(len(st[y])-j+1) if single_edit(h,st[y][i:i+j])}
                    if options:
                        yield y,min(options,key=lambda p:(abs(len(h)-len(p)),p))
        exact,near=0,0
        for i in range(4,len(st[x])-3):
            h,t=st[x][:i],st[x][i:]
            if not ((sr[h]|sr[t])&pool):
                continue
            left,right=list(close_to(h)),list(close_to(t))
            for u,p in left:
                for v,q in right:
                    if u==v or (h!=p and t!=q):
                        continue
                    if h==p and t==q:
                        exact+=1
                        kind='词例切音原码'
                    else:
                        near+=1
                        kind='词例切音差一码'
                    details.append([x,kind,u,v,h,t,p,q])
        scans.append([x,X[x],Z[x],st[x],len(pool),n4,n3,sy if x in strict else '',
                      full if x in strict else '',exact,near])

    # Separate control. Hold back all 49 targets when inferring the component
    # codebook. A component gets a provisional code only where all other
    # components are mapped and one residual string has an absolute majority.
    # A donor is admissible only if its WHOLE code is recovered exactly.
    cmap={}
    while True:
        candidates=defaultdict(Counter)
        for u in sorted(st.keys()-X.keys()):
            z=Z[u]
            unknown=[j for j,c in enumerate(z) if c not in cmap]
            if len(unknown)!=1:
                continue
            j=unknown[0]
            a,b=(''.join(cmap[c] for c in s) for s in (z[:j],z[j+1:]))
            t=st[u]
            if t.startswith(a) and t.endswith(b) and len(t)>len(a)+len(b):
                candidates[z[j]][t[len(a):len(t)-len(b)]]+=1
        before=len(cmap)
        for c,freq in candidates.items():
            code,n=freq.most_common(1)[0]
            if 2*n>sum(freq.values()):
                cmap[c]=code
        if len(cmap)==before:
            break
    known={u for u in st if ''.join(cmap.get(c,'?') for c in Z[u])==st[u]}
    omit=defaultdict(list)
    spans=defaultdict(set)
    for u in sorted(known):
        z=Z[u]
        for j in range(1,len(z)-1):
            a,b=(''.join(cmap[c] for c in s) for s in (z[:j],z[j+1:]))
            omit[a+b].append((u,z[j],a,b))
        for i in range(len(z)):
            for j in range(i+1,len(z)+1):
                spans[''.join(cmap[c] for c in z[i:j])].add(u)
    # One source loses precisely one internal component. The other source
    # supplies a contiguous span. Require >=4 retained and >=3 other codes.
    dn=['去中一件两源成词','去中一件两源成词且另源取整件','同音去中一件另源与目标成词且取整件']
    deletions=defaultdict(lambda:defaultdict(set))
    traces=[]
    for x in sorted(st):
        for side,z in [('前',st[x]),('后',st[x][::-1])]:
            for j in range(4,len(z)-2):
                h,t=z[:j],z[j:]
                if side=='后':
                    h,t=h[::-1],t[::-1]
                for u,m,a,b in omit.get(h,()):
                    if u==x:
                        continue
                    for v in (sr[t]&lex[u])-{x,u}:
                        line=(x,side,u,v,m,a,b,t)
                        deletions[dn[0]][x].add(line)
                        if v in spans[t]:
                            deletions[dn[1]][x].add(line)
                    if u in sound[x]:
                        for v in (spans[t]&lex[x])-{x,u}:
                            deletions[dn[2]][x].add((x,side,u,v,m,a,b,t))
    for name in dn:
        d=deletions[name]
        summary.append([name,len(st),len(d),sum(map(len,d.values())),len(X),len(set(d)&set(X)),
                        ''.join(sorted(set(d)&set(X))),''.join(sorted(set(d)-set(X))[:8])])
    for name in (dn[0],dn[2]):
        d=deletions[name]
        for x in sorted(set(d)&set(X)):
            for line in sorted(d[x]):
                _,side,u,v,m,a,b,t=line
                w=(v+u if side=='后' else u+v) if name==dn[0] else x+v
                ids='、'.join(str(i) for i,r in enumerate(words,1) if r['word'] in (w,w[::-1]))
                assert ids
                traces.append([*line,name,ids,'是' if v in spans[t] else '否',len(cmap),len(known)])
    table('redivide_omit','字 省件侧 省件字 另字 所省件 省前留码 省后留码 另取码 条件 词号 另源取整件 推得件码数 可整拆字数',traces,write)
    table('redivide_scan','字 分组 本序 笔码 词例切音来源数 四码起任意拼法 三码起任意拼法 三码起四声韵 其中一源同音 四码起词例切音原码 词例切音差一码',scans,write)
    table('redivide_comparison','条件 码表字数 命中字数 切分来源组合数 待考字数 待考命中字数 待考命中字 其他命中字前八',summary,write)
    table('redivide_choices','字 依据池 前字 后字 前段码 后段码 前取码 后取码',sorted(details),write)

    # These are interpretations of the search results, not automatic acceptances.
    assert alt['𘦧','𘦦']['𗙃']=='𗙃(F0530→本表)'
    assert alt['𘠋𘧀','𘩐']['𘚡']=='𘚡(F15AF→本表)'
    assert set(controls[cnames[5]])=={'𗂾'}
    assert '𗁄' in sound['𗂾'] and '𘚠' in dual['𘚡']
    assert cuts['𘞴']==cuts['𘞳']=={'𗎆𗌥','𗵃𗕹'}
    assert cuts['𗟝']==cuts['𗔎']==cuts['𘝐']=={'𗵼𗑌'}
    assert cuts['𗃖']==cuts['𗤔']=={'𗼇𗍊','𗫉𘆶'}
    assert cuts['𘞎']==cuts['𗶦']=={'𗏡𗰗','𗪂𗰗'}
    assert '𗶦' in sound['𘞎']
    assert '𘚤' in deletions[dn[2]] and {'𗏃','𘝝'}<=set(deletions[dn[1]])
    assert '𗟙' in sound['𘚤']
    assert '𘔮' in loc['𘜛'] and '𘓅' in loc['𘍙']
    for n,w in [(2832,'𗏁𘌎'),(17075,'𘚤𗥣'),(490,'𗂰𗿀'),(547,'𗂾𘊍'),(678,'𗃺𗅶'),(889,'𗅡𗟝'),(4328,'𗗔𘞎'),
                (4410,'𗗰𘞴'),(4450,'𗘂𘚡'),(5632,'𗠾𗠌'),(5901,'𗢥𘝌'),
                (9210,'𗰿𘜛'),(12098,'𘀚𗇽'),(14472,'𘍗𘍙'),(17070,'𘚡𗯁'),(17450,'𘜛𗓆')]:
        assert words[n-1]['word']==w
    # a,b are target IDS fields. h,t are target codes. p,q are donor codes.
    # Code intervals are one-based, inclusive. Report every occurrence.
    cases=[]
    def intervals(code,z):
        return '、'.join(f'{j+1}–{j+len(code)}' for j in range(len(z)) if z.startswith(code,j))
    def case(xuv,method,k,i,p,q,basis,limit):
        x,u,v=xuv
        assert x in X and len({x,u,v})==3
        a,b=Z[x][:k],Z[x][k:]
        h,t=st[x][:i],st[x][i:]
        assert a and b and h and t and p in st[u] and q in st[v]
        if x in '𘞎𘚤':
            assert len(Z[u])==3 and p==st[u] and cmap[Z[u][0]]+cmap[Z[u][2]]==h and q==t
        elif x=='𗏃':
            assert len(Z[v])==3 and q==st[v] and cmap[Z[v][0]]+cmap[Z[v][2]]==t and p==h
        else:
            assert (h==p and (q==t or single_edit(q,t))) or (q==t and single_edit(p,h))
        if x not in '𗂾𘚡𘞎𘚤𗏃':
            assert any(r[0]==x and r[2:]==[u,v,h,t,p,q] for r in details)
        cases.append([x,method,u,v,a,b,basis,limit,h,t,p,q,intervals(p,st[u]),intervals(q,st[v]),X[x]])
    case('𗂾𗁄𘊍','同音整字异写加件',2,7,'BDCBFAA','EAMAAAA',
         '魔与疲四套同音，新Ⅰ76（05B74、75）旧Ⅰ66。整取𗁄换F为E，𘦧换𘦦又见𗙃（West F0530与本表）。词547鬼名的下字供末件。',
         '异写旁例在𗙃，未见𗁄本字如此写。全码对照条件由本例提出，不能据唯一命中断定取件方向。')
    case('𘞴𘞳𗗰','同切整字并件',1,10,'EACGABCCCQ','CCBEA',
         '草名词4410的上字供末件𘤃。前十码等于𘞳全字，𘡐𘨷合记为𘫐。新Ⅱ31（10B56、57）旧Ⅱ22，《合编》A03.183、184同用𗎆𗌥、𗵃𗕹两切。',
         '三宅vaq3、waq4有别。另有八、九码处分界，同一对来源，仅十码处保留整字。')
    case('𗟝𗔎𘝐','同切双源与重叠',1,5,'BAEAA','BAEAAABBB',
         '鹿角、整、旋转同在新Ⅷ40、旧Ⅷ30，同切𗵼𗑌。取𗔎末五码、𘝐首九码，𘪥重分为𘣴𘡪。词889鹿角另证义。',
         '𘝐首五码也能重用，无从排除单源重叠。克氏目标ꞏei1与两源ꞏêi1有别。')
    case('𘜛𘔮𗰿','同例与同词重分',1,8,'GABBEABF','DCCCQ',
         '交换，《法则》⑨6A1谷物交易同例的𘔮财物末八码与𘪔同码，词9210的𗰿供末件。两字分写𘫴、𘪔。',
         '词17450的𗓆也有末件，《文海》刻①48B11a还见𘆒。码同不能排除位置或笔形差异。')
    case('𘚡𘚠𘚴','双音整字与虫名',1,8,'ABEABEAA','CCCQCQ',
         '词4450犬蚤、17070蚤虱。𘚠与蚤李音lə2、三宅ly1相同，八码整取。West F15AF把𘩐分作𘠋𘧀。虫名𘚴末𘥿，李音亦起l，两字末十一码相同。',
         '𘚠本序作𘠀𘠁𘧀，龚、克读音存疑。虫名只是同类，后件来源不唯一。')
    case('𘟜𘗄𗷮','跨件四套声韵',1,7,'DCGABBB','BEAAAMC',
         '智慧与𘗄四套同音，取其首七码。𗷮四套同余音，亦为56平，去首A。三种四套声韵拼法中仅本式兼有一源全同。',
         '𘗄、𘟜新同音分在Ⅵ45、Ⅵ77。实际7加7的切口落在𘫥内部，不能读作原有反切。')
    case('𗃖𗎑𗤔','跨件四套声韵',1,3,'OAA','BJC',
         '穆与舞新Ⅰ90、旧Ⅰ77，四套同音。《合编》B04.A22、A21同用𗼇𗍊、𗫉𘆶。𗎑四套同声母，874种三码起拼法中仅此一式合声韵。',
         '两段都只取字内三码，切口在𘠨内。四套声韵吻合不能证明𗎑为实际供字。')
    case('𗃺𗤷𗅶','释语连文省笔',2,5,'ODCBF','DABDCGCCQ',
         '《文海》刻①34B13a释嗝，𗤷𗅶相连。取𗤷中段和𗅶末九码省第三码B。词678𗃺𗅶抽噎又见后字。',
         '省B为推定。前字所取未到末笔，释语的出现次序不能定造字先后。')
    case('𘍙𘍗𘓅','同释劳苦补笔',1,8,'DCBEAADC','ADCBFA',
         '疲倦，词14472辛苦的上字𘍗与之四套同声母。《文海》刻①77A23a同释见𘍗𘍙、𘓅𘍖。取𘓅中六码在C后补A。',
         '𘍗、𘍙分属3、62韵。八码切口在𘡊内，补笔与切界均待字形核验。')
    case('𗠾𗠌𘅥','同词与医例换笔',2,6,'ABGQHB','CCQCCCQ',
         '词5632咳嗽并见《同音》丁12B28背隐。𗠌吐首六码H换A，𘅥患病与目标李音同起ts，取其中七码。《医方》②2A4三字并见。',
         '医例中非三字连词。𘅞也能供后段，换笔方向无独立异写支持。')
    case('𗇽𗇩𘀚','同释并列换笔',2,6,'EAABBB','BECCQC',
         '《文海》刻③3B22a以𘀚𗇽、𗦯𗇩并列释族。𗇩先人供首两件，词12098上字𘀚中段末C换H。',
         '词12098为族名，不能从本源之训直推字义。后字取笔跨件，末笔换形未得旁例。')
    case('𗢥𗈍𘝌','鬼名同释换笔',2,11,'CCBBEAMAAAA','CCQEA',
         '《文海》刻①30A22a、①28B62b互见𗈍𗈆、𗢥𘝌。𗈍魑魅末十一码原取。词5901鬼魅的下字中段Q换B。',
         '𗈧、𗟏同有CCQEA，亦见释文。后段另可自反切上字𘚾取CQBEA改Q为C。')
    case('𘈹𘈷𗸱','相邻文例补笔',1,6,'AKDBBB','EAMAAA',
         '爱。《立》⑤32A4a、5a连续叙乳母爱子。两例各见释子的一字，𘈷供首件，𗸱末六码增A。',
         '不是同条三字相连。另有𗿳可供首段，语境及补笔只支持弱案。')
    case('𗆙𗱵𗎒','冷热对举补笔',2,4,'BBO','CCQCCQMC',
         '《同音》一33B24背隐冷暖相连，𗎒冷供末两件。《热病》33.3沸与暖相连，取𗱵内BBO补H。',
         '前字只取三码，补H无异写旁证。可把冷暖共件与前字的弱推测分开考察。')
    case('𘚤𗟙𗥣','同音去中件加同词件',1,8,'ABGQGCQABBB','DCABABE',
         '跃起与𗟙四套同音，新Ⅲ187（18B12、11）、旧Ⅲ183。𗟙去中件𘡖后，首尾𘡯𘡪合为𘩒同码。词17075跃起的下字𗥣供末件𘨃。',
         '并件关系是由笔码推得，尚未见𘩒直接分写的异本。')
    case('𗏃𗏁𘌎','整词去中件',1,3,'CBB','DCBABEGCCQMC',
         '词2832五谷亦见《类林》④33A5。上字取首𘡀，下字去中𘣀留𘦞𘠢，三件与铢逐件相等。《文海》刻①48A51a以黍起算镒、铢。',
         '数与谷物只在度量语境有联系，不能由五谷推得铢的数值。去中件属形体假说。')
    case('𘞎𗶦𘒯','同切去中件加件',1,9,'GCCQDCGCQABBBA','DABFC',
         '耙与等齐四套同音，新Ⅴ21、旧Ⅴ18，《合编》A08.084、083同用𗏡𗰗、𗪂𗰗。删𗶦中件𘤬余𘣀𘣗，与𘫀同码。耒供末件𘤔。',
         '耒仅有农具类义，词4328另训刨，末件也见于槌等字。删中件与取耒均待实证。')
    assert len({r[0] for r in cases})==len(cases)
    table('redivide_cases','字 途径 前字 后字 前段 后段 依据 限制 前段码 后段码 前取码 后取码 前取位 后取位 分组',sorted(cases),write)

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    build(args.inputs,args.write)
