"""六字复核。连续录文作索引，不把相邻两字一律当词。
汉文释义、查询及辨误见按语。所引三字不要求同时出现于同一行。
"""
import argparse
from pathlib import Path
from collections import defaultdict
from itertools import combinations
from loss11 import read,check,U
from revisit import inputs
from extend import split
from contrary12 import sources

A='𗀦𗈖𗊲𗎪𗳰𘝝'
X,Y='𘓦𘓧'
CASES=[
 ['𗊲','其罪、获罪共用罪字','𗋕𗐗𘕋',
  '取其𗋕左𘠣，获𗐗上𘡅，罪𘕋右𘡫。第一件居左，后两件上下叠置。',
  '词2031其罪、16172获罪，𗋕𘕋与𘕋𗐗分别又见于四段和五段录文。后者见《文海》刻①70B32、③3B51a及《同音》丁33B73背隐。三处皆可取整件，无须假定𘢌改作𘡃。',
  '其与获未连写。词1960口祸的口也可供首，只有一段录文见此词。所据词组不能证明本字也表罪。','宽取'],
 ['𗎪','性字之左与否定字之右','𗎫𗅔',
  '取𗎫最左𘠵、𗅔右𘩁。',
  '对录文逐段检索，能依次供形的相邻字只𗎫𗅔一对。《大般若波罗蜜多经》卷96所录段内两见，《黄石公三略》刻⑥29A5a一见。',
  '性和否定词相接也可能只是句法现象，词表未独立收录此序。本字无可靠音义，不能由此补非性之类的释义。','宽取'],
 ['𗳰','番姓两字以次字末件嵌入首字','𗳩𘄄',
  '分开𗳩的𘣀、𘦜，嵌入𘄄末件𘨷。反向去中即得原首字。',
  '词9568番姓𗳩𘄄，亦在9569人名之首。取遍含𗳩的双字词，仅此一词的另一字能供中件。',
  '9569包含9568，不算两次独立见证。文书⑦1.1的𗥚𗳩𗣆𘄄分属姓与名，不作同姓旁证。仅为取形线索，不以短形移读。','宽取']]
NOTES={
 '𗀦':'上横以下三件互不连见，分三处连续取段至少有一处须兼供两件。即使把全表都算作供字，仍缺这一段。草名𗺣的𘤃、𘢚次序相反。',
 '𗈖':'《华严经》卷16灭除众暗冥一句，末三字倒读能分供上、左下、右下。除字𗹗却在前谱须经本字才能写出之列。句意亦与责骂不相及，故不取。',
 '𗊲':'《贞观政要》能⑤41A7有𘕋𗐗𗂧。连下句国字倒取三字也合形，实跨越获罪与国家的句界。今从两个各有词证的字组查取。',
 '𗎪':'经文一段的两次连续出现，合计只算一段。两处书证均见性字在前。否定词的右件虽同，未据此拟读。',
 '𗳰':'词6124番姓梅寂也能依一字嵌入另一字的一件合成病字𗥓。成形和姓氏用字未必有关，故不由9568拟释本字为姓。',
 '𘝝':'整件𘪬仍专属此字，增加供者也无第二出处。𗭴三列同码是另一种分法，不能用同一串笔码另计一条异写书证。'}

def run(path,save):
    z,r,l,w,e=inputs(path)
    assert set(A)=={t['字']for t in read('fifteenth') if t['分组']=='少'and t['级别']=='待证'}
    assert z['𗊲']==z['𗋕'][0]+z['𗐗'][0]+z['𘕋'][-1]
    assert z['𗎪']==z['𗎫'][0]+z['𗅔'][-1]
    assert z['𗳰']==z['𗳩'][0]+z['𘄄'][-1]+z['𗳩'][1]
    assert '𗹗'in next(t['牵连字']for t in read('gate15')if t['字']=='𗈖')
    assert w[9567]['word']=='𗳩𘄄' and w[9568]['word'].startswith('𗳩𘄄')
    assert any(t['location']=='文书⑦1.1'and '𗥚𗳩𗣆𘄄'in t['text']for t in e.values())
    check('rare16_notes','字 构件序 考按',[[x,z[x],NOTES[x]]for x in A],save)
    check('rare16_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    # Distinct sentence units, even when a pair occurs twice.
    seg=defaultdict(list)
    for k,t in sorted(e.items()):
        s=t['text']
        for i in range(len(s)-1):
            u=s[i:i+2]
            if set(u)<=U:seg[u].append((k,t['work'],t['location'],i+1))
    def count(u):return len({v[0]for v in seg.get(u,[])})
    words=defaultdict(list)
    for i,t in enumerate(w,1):
        s=t['word']
        if len(s)==2 and set(s)<=U:words[s].append(i)
    witnesses={'𗋕𘕋','𘕋𗐗','𗋈𘕋','𗎫𗅔','𗳩𘄄'}
    assert [count(k)for k in ('𗋕𘕋','𘕋𗐗','𗋈𘕋','𗎫𗅔','𗳩𘄄')]==[4,5,1,2,0]
    assert [u for u in seg if '𘠵'in z[u[0]]and '𘩁'in z[u[1]]]==['𗎫𗅔']
    at=[]
    for u in sorted(witnesses):
        for k,work,pos,i in seg.get(u,[]):
            at.append([u,work,pos,i,' '.join(map(str,words.get(u,[])))])
    check('rare16_at','字序 作品 位置 段内起位 词号',at,save)
    # All contiguous donors for each split; 3 donors for 3/4 parts, 2 for 2.
    hist=[]
    for x in A+'𘓧':
        m=min(3,len(z[x]))
        for k in combinations(range(1,len(z[x])),m-1):
            cuts=(0,*k,len(z[x]))
            parts=[z[x][i:j]for i,j in zip(cuts,cuts[1:])]
            pools=[{y for y,s in z.items()if y!=x and a in s}for a in parts]
            vals=defaultdict(list)
            for v in e.values():
                s=v['text']
                for i in range(len(s)-m+1):
                    u=s[i:i+m]
                    if len(set(u))!=m:continue
                    for lab,c in [('正',u),('倒',u[::-1])]:
                        if all(b in pool for b,pool in zip(c,pools)):
                            vals[lab,c].append(v['location']+'#'+str(i+1))
            first=[x,' '.join(parts),' '.join(str(len(a))for a in pools)]
            if not vals:hist.append(first+['','',''])
            for (lab,c),at in sorted(vals.items()):hist.append(first+[lab,c,' / '.join(sorted(at))])
    check('rare16_scan','字 各段 出处数 方向 供字 录文及段内位',hist,save)

    # Try two words sharing a pivot. Word order a-h, h-b. Supply order a,b,h.
    follow=defaultdict(set)
    for a,b in words:follow[a].add(b)
    links=[]
    for x in '𗊲𗳰𘓧':
        left,up,last=z[x]
        for a,h in sorted(words):
            if left not in z[a]or last not in z[h]:continue
            for b in sorted(follow[h]):
                if up in z[b] and len({x,a,h,b})==4:
                    links.append([x,a+b+h,a+h,h+b,' '.join(map(str,words[a+h])),
                                  ' '.join(map(str,words[h+b])),count(a+h),count(h+b)])
    assert {s[1]for s in links}=={'𗋈𗐗𘕋','𗋕𗐗𘕋'}
    assert all(s[0]=='𗊲'for s in links)
    check('rare16_links','字 供字 词甲 词乙 甲号 乙号 甲见段 乙见段',links,save)
    # Every two-character lexical item with a two-part graph enclosing one
    # part of its partner. A hit in the reassorted corpus need not share a sense.
    ix=defaultdict(set)
    for x,s in z.items():
        if len(s)==2:ix[s].add(x)
    touch=defaultdict(set)
    for pair in words:
        for letter in pair:touch[letter].add(pair)
    ins=[]
    for x,s in sorted(z.items()):
        if len(s)!=3:continue
        for parent in sorted(ix[s[0]+s[-1]]):
            for u in sorted(touch[parent]):
                if len({u[0],u[1],x})!=3:continue
                y=u[1]if u[0]==parent else u[0]
                if s[1]in z[y]:
                    for n in words[u]:
                        ins.append([x,s,parent,y,u,n,w[n-1]['explanationCN'],z[y],s[1],count(u)])
    assert [(row[0],row[5])for row in ins if '番姓'in row[6]]==[('𗥓',6124),('𗳰',9568)]
    assert [k for k in words if '𗳩'in k and any(c!='𗳩'and '𘨷'in z[c] for c in k)]==['𗳩𘄄']
    check('rare16_insert','字 构件序 分开字 插入来源 双字词 词号 词译 来源形 插入件 见段',ins,save)
    # In the Li column require an exact match of the mechanically segmented
    # whole remainder including tone. Compare the other columns without inferring
    # readings for L1334. An empty fanqie cell means no pair in this table.
    audio,_=sources(path)
    def cut(c):
        return ' '.join(sorted({v[27]+v[28]for v in r[c]if v[27]and v[28]}))
    def pron(c):
        return split(l.get(c,''))
    assert [(i,t['word'])for i,t in enumerate(w,1)if '幸'in t['explanationCN']]==[(3065,'𗐥𗇌'),(17567,'𘜶𗼕')]
    assert pron(X)[0]=='l'and not pron(Y)[0]
    pool={c for c in z if pron(c)[0]=='l'}
    luck=[];stats=[]
    for tail in '𘫿𘤻':
        peers={x for x,t in z.items()if t.endswith(tail)and pron(x)[1]}
        keys={pron(x)[1]for x in peers}
        same={x for x in pool if pron(x)[1] in keys}
        stats.append([tail,len(peers),len(keys),len(pool),len(same),
                      len({pron(x)[1]for x in pool}),len({pron(x)[1]for x in same})])
        for src,c in [('词3065幸运','𗐥'),('词3065幸运','𗇌'),('词17567大幸','𘜶'),
                      ('词17567大幸','𗼕'),('悟',X)]:
            a,b=pron(c)
            matches=sorted(k for k in peers if k!=c and pron(k)[1]==b)
            base=[src,c,'/'.join(audio[c]),cut(c),int(a=='l'),tail,b,len(matches)]
            if not matches:luck.append(base+['','',''])
            for k in matches:luck.append(base+[k,'/'.join(audio[k]),cut(k)])
    assert [q[4]for q in stats]==[81,226]and len(pool)==516
    assert [(s[1],s[8])for s in luck if s[1]in '𗇌𗼕𘓦' and s[4] and s[8]]==[('𗇌','𗢐'),('𗼕','𗔆'),(X,'𗩟')]
    assert {x for x,t in z.items()if t.endswith('𘤜𘤻')}==set('𗿩𗩟')
    assert z['𘓧'][1]=='𘢔' and z['𘓧'][-1]=='𘫿'
    assert w[17501]['word']=='𘜶𗀐'and w[17501]['explanationCN']=='大寒'
    assert w[7470]['word']=='𗧹𗼕'and w[7470]['explanationCN']=='禍福'
    notes={
      '𗐥':'首字声母与悟有别，和𗇌同列，双字汉译不能直接配给单字。',
      '𗇌':'词3065下字。对字李音合余音调，龚栏有别，不能据此读作lu2。',
      '𘜶':'词17502大寒亦以此字居首。大字同样能合，故作反例。对字𗿩与𗩟共末两件𘤜𘤻，幸的中件却是𘢔。',
      '𗼕':'词7471祸福的下字。对字三宅栏末数有别，反切下字亦异。',
      X:'悟与大在李栏仅调异。二字按异末都能找到余音调相合的字，不能凭这项检验得出幸的读音。'}
    for row in luck:
        row.extend([z[row[8]]if row[8]else '',notes[row[1]]if row[5]=='𘤻'else '通行末件无合者'])
    assert not any(row[7]for row in luck if row[5]=='𘫿')
    check('rare16_luck','取样 参字 四栏 反切 李声同悟 末件 李余含调 合数 对字 对字四栏 对字反切 对字形 按语',luck,save)
    check('rare16_tail','末件 有读字 李余含调种 李声同悟字 可合字 同悟声中余音种 可合种',stats,save)
    print('two words',len(links),'insertions',len(ins),'tail',stats)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    a=parser.parse_args()
    run(a.inputs,a.write)
