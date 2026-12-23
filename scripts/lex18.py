"""Test seven hypotheses from the residual cohort.

All filters were designed after examining the cases. Whole-inventory
counts are descriptive and do not measure out-of-sample accuracy.
"""
from collections import defaultdict,Counter
from itertools import product
import gzip,json,argparse
from pathlib import Path
from other16 import load,read,check,spellers

def tests(z,r,w,e,s,db,ti,W,td):
    U=set(z)
    fq={x:spellers(r,z,x) for x in z}
    lex=defaultdict(set)
    for i,t in enumerate(w,1):
        a=t['word']
        if len(a)==2 and set(a)<=U and a[0]!=a[1]:
            lex[a[0]].add(a[1])
            lex[a[1]].add(a[0])
    first=defaultdict(set)
    last=defaultdict(set)
    withc=defaultdict(set)
    for x in z:
        first[z[x][0]].add(x);last[z[x][-1]].add(x)
        for u in z[x]:withc[u].add(x)
    def gloss(x):return ''.join(td.get(x,{}).get('zh',[]))
    def field(x,k):return ti.get(x,{}).get(k,'')
    def known(x):return all(a and '?'not in a for a in s[x])and len(s[x])==4
    def same(x,y,k):return field(x,k)not in ('',None,'?') and field(x,k)==field(y,k)
    def lower(x):return {a[1]for a in fq[x]}
    def upper(x):return {a[0]for a in fq[x]}
    def chars(xs):return ''.join(sorted(xs))
    T=set('𗂌𗕠𗬄𗴆𘅿𘛘𘜰')
    stats=[]
    def count(label,pool,hits):
        assert set(hits)<=pool
        stats.append([label,len(pool),len(hits),chars(pool&T),chars(set(hits)&T)])
    two={x for x in U if len(z[x])==2}
    three={x for x in U if len(z[x])==3}
    four={x for x in U if len(z[x])==4}
    # Input to every count is a set of heads, never a count of alignments.
    pair=defaultdict(set)
    variant=defaultdict(set)
    for i,row in enumerate(w,1):
        word=row['word']
        if len(word)!=2 or len(set(word))<2 or not set(word)<=U:continue
        a,b=word
        pair[a,b].add(i)
        if row['explanationCN'].strip():
            variant[a,row['explanationCN'].strip()].add(b)
    synonyms=defaultdict(set)
    for peers in variant.values():
        for a in peers:synonyms[a]|=peers-{a}
    by_reads=defaultdict(set)
    for x in z:
        if known(x):by_reads[tuple(s[x])].add(x)
    peers={x:by_reads[tuple(s[x])]-{x}for x in z}
    def dual(x):return {y for y in peers[x]if len(fq[x]&fq[y])>=2}
    double={x:dual(x)for x in two}
    # 䪌. Require a word partner for the first component. A second word
    # pair must share both the same first graph and the exact gloss.
    tail_pool={x for x in two if lex[x] and double[x]}
    onset={x:{y for y in lex[x] if z[y][0]==z[x][0]}for x in tail_pool}
    tail_matches={};strong={}
    for x in tail_pool:
        options={(a,b,d)for a in onset[x]for b in double[x]for d in synonyms[b]&last[z[x][-1]] if len({x,a,b,d})==4}
        if options:tail_matches[x]=options
        sub={q for q in options if set(z[q[1]])&set(z[q[2]])}
        if sub:strong[x]=sub
    count('两切及四音同字可查的二件字有词伴，词伴同首件',tail_pool,{x for x in onset if onset[x]})
    count('兼有同音者可换的同首同释词，换字与本字同末',tail_pool,tail_matches)
    count('换前换后另共整件',tail_pool,strong)
    # 哺. Spell the two segments using the lower speller as a pivot.
    lower_pool={x for x in two if lower(x)}
    firsts=defaultdict(set)
    seconds=defaultdict(set)
    joined=defaultdict(set)
    for x in lower_pool:
        for b in lower(x):
            for a in last[z[x][0]]-{x,b}:
                if b not in lower(a):continue
                firsts[x].add((b,a))
                for d in last[z[x][-1]]&first[z[b][-1]]-{x,a,b}:
                    seconds[x].add((b,a,d))
                    if same(d,b,'Cᵢ'):joined[x].add((b,a,d))
    count('切下可查二件字，同下字之末给首',lower_pool,firsts)
    count('又有同末字首取切下之末',lower_pool,seconds)
    count('同末字还与切下同声母栏',lower_pool,joined)
    # 秫. Do not infer a reading for the target from its suppliers.
    names={x for x in U if '姓' in gloss(x)}
    matches=defaultdict(set)
    common=defaultdict(set)
    for x in two&names:
        for a in names&last[z[x][0]]-{x}:
            for b in names&last[z[x][1]]-{x,a}:
                if lower(a)&lower(b):
                    matches[x].add(a+b)
                    if set(z[a][:-1])&set(z[b][:-1]):common[x].add(a+b)
    count('汉释含姓二件字，两供者亦含姓、同下字、各取末件',two&names,matches)
    count('两供者另共非末件',two&names,common)
    # 首. Same rhyme type, outer donors homophonous, a shared classifier frame.
    known_rhyme={x for x in three if same(x,x,'韵类')}
    all_three=defaultdict(set)
    linked=defaultdict(set)
    denom=defaultdict(set)
    for x in known_rhyme:
        P=[{y for y in withc[c]-{x} if same(x,y,'韵类')}for c in z[x]]
        for a,b,d in product(*P):
            if len({a,b,d})!=3 or not same(a,b,'声調')or not same(b,d,'声調'):continue
            denom[x].add(a+b+d)
            if d not in peers[a]:continue
            all_three[x].add(a+b+d)
            if any((t,x)in pair and (t,d)in pair for t in lex[x]&lex[d]-{a,b}):
                linked[x].add(a+b+d)
    count('韵类可查三件字，同韵类三供字彼此同调',known_rhyme,denom)
    count('首末供者又四栏同音',known_rhyme,all_three)
    count('末供者及本字与同字成词且居词尾',known_rhyme,linked)
    # 展. Last 4 or 5 strokes come from the lower speller, 2 or 1
    # from a partner. No sorting by character code to break ties.
    extension={x for x in two if lower(x) and W[x] and lex[x]}
    long_head=defaultdict(set)
    short_head=defaultdict(set)
    for x in extension:
        for a in last[z[x][0]]-{x}:
            if not same(x,a,'韵类'):continue
            for b in lex[x]-{a}:
                for d in lower(x)-{a,b}:
                    for i in (1,2):
                        n=len(W[x])-6
                        if n<4 or not W[a].endswith(W[x][:n])or W[x][n:n+i]not in W[b]or W[x][n+i:] not in W[d]:continue
                        short_head[x].add((a+b+d,i))
                        if n>=8:long_head[x].add((a+b+d,i))
    count('有词伴及切下的二件字，同韵字末给首件且前缀吻合四笔以上，余六笔按一五或二四分给词伴和切下',extension,short_head)
    count('首取八笔以上',extension,long_head)
    # 抄. Lower speller's upper speller, two words with a common initial
    # component. A nested discontiguous extraction is marked separately.
    rep_all={x for x in three if lower(x)}
    bridge=defaultdict(set)
    hybrid=defaultdict(set)
    for x in rep_all:
        for b in lower(x):
            candidates={a for a in first[z[x][0]]-{x,b}if upper(a)&upper(b)}
            for a in candidates:
                if not lex[a]&candidates:continue
                bridge[x].add((b,a))
                for seq in db[x]:
                    if len(seq)!=3 or seq[0]!=z[x][0]:continue
                    for d in withc[seq[1]]&withc[seq[2]]-{x,b,a}:
                        if same(a,d,'韵类') and same(a,d,'声調') and any(z[d][j]==seq[1] and seq[2]in z[d][j+1:]for j in range(len(z[d]))):
                            hybrid[x].add((b,a,d,seq))
    count('三件字有切下，另词两字同起于本字首件并皆与切下同上字',rep_all,bridge)
    count('又有同韵同调供者依序给末两件，计异写容省中',rep_all,hybrid)
    # 刚. Require both leading and middle suppliers to share the initial.
    strength={x for x in four if same(x,x,'Cᵢ') and lex[x]}
    tight=defaultdict(set)
    for x in strength:
        for a in lex[x]&first[z[x][0]]:
            if not same(x,a,'Cᵢ'):continue
            for b in first[z[x][1]]-{x,a}:
                if z[b][:2]==z[x][1:3]and same(x,b,'Cᵢ'):tight[x].add(a+b)
    count('声母可查且有词伴的四件字，词伴同起、另一字首两件给中段，三字同声母栏',strength,tight)
    out=[]
    for x,options in [('𘜰',strong),('𘅿',joined),('𗴆',common),('𗕠',linked),('𘛘',long_head),('𗬄',hybrid),('𗂌',tight)]:
        for target in sorted(options):
            for rec in sorted(options[target]):
                out.append([x,target,' '.join(map(str,rec))if isinstance(rec,tuple)else rec])
    assert all(len(options[x])==1 for x,options in [('𘜰',strong),('𘅿',joined),('𗴆',common),('𗕠',linked),('𗬄',hybrid),('𗂌',tight)])
    assert strong['𘜰']=={('𘜱','𘀋','𘉯')} and joined['𘅿']=={('𘄩','𘒁','𗢩')}
    assert common['𗴆']=={'𗽱𗟓'} and linked['𗕠']=={'𗧌𗾑𘖙'}
    assert long_head['𘛘']=={('𘞒𘙺𘝅',i)for i in (1,2)}
    assert hybrid['𗬄']=={('𗶆','𗬋','𗃰','𘢍𘡝𘡃')} and tight['𗂌']=={'𗃎𘝵'}
    return stats,out

CASES=[
('𗂌','和坛记同段三取','𗃎𘝵𗄎','取𗃎首件𘠁、𘝵首两件𘡎𘠡、𗄎中件𘥍。',
 '和坛记10.2第9格𗄎健悍、12至13格𗂌𗃎刚强、27格𘝵自己。前两供者和本字的声母栏同作y，末供者与强义相邻。词337为刚强。',
 '自己是代词，与本义无涉。检验同首件、同声母只筛出前两供者，第三字据本段取。段内出现无从定创字年代。'),
('𗕠','同韵类三字分取，量词换用','𗧌𗾑𘖙','取𗧌中件𘡎、𗾑末件𘣣、𘖙末件𘣮。',
 '三供者韵类同本字，李音依次no2、mo2、no2。首末供者四栏同音。词1331𗈪𗕠一首与1415𗈪𘖙一疋同起，两下字都作量词，汉释同有段。文海刻①56B12b也两见𗈪𗕠。',
 '三供者皆上声，本字平声。姿色、外甥与量名无义联，取形理由以末件较明。全表检验只要求末供者与本字同词首，不以量词筛选。'),
('𗬄','取族名首件兼海字隔取，限异写','𗬋𗃰','按异写𘢍𘡝𘡃。回𗬋取首𘢍，海𗃰次取第2、4件𘡝、𘡃。',
 '词8358𗬄𗬄抄抄。文海1.24.241下字𗶆的切上𘅰，也切词8364回鹘𗬋𗬊的两个字。回、鹘均首写𘢍。海与回韵类和声调均同，二者均记作汉语借词。',
 '海须去中间的𘠁。通行字末为𘫺，本案不直接生成这个写法。族名只提示首件，不据回鹘推断抄抄族属。'),
('𗴆','两个族姓译字同下字换末','𗽱𗟓','陀𗽱取末𘣂，丹𗟓取末𘫵。',
 '词9667𗴆𗿵秫罨。另含首件和末件的各22字中，汉释带姓的各一字。两供者见词11593陀葛、4796契丹，又同含𘡩、同切下𗱞，李音dã1、tã1。',
 '共切下的是两个供者，本字切作𗌓𘍓。契丹是族名，三者所指有别，不以供者之音补本字。'),
('𘅿','循切下查同韵和同声供者','𘒁𗢩','取𘒁末件𘥀，𗢩末件𘠟。',
 '文海1.65.132、143同以𘄩作下字。𘄩的末件𘢌是𗢩的首件，𘄩和𗢩声母栏都作ts。𘅿及𗢩均用为译音。',
 '相合的是切下和第二供者的声母。𘅿的声母栏为b。𘢌极常见，𗢩与本字也无同义证。'),
('𘛘','同韵类字、词伴和甲下三取','𘞒𘙺𘝅','𘞒末取DCACBAAA，词伴𘙺第5至6笔取EA，甲下𘝅第2至5笔取BEAA。或只取𘙺第5笔E，𘝅取首五笔ABEAA。',
 '𘩮只另见于𘞒，与本字同韵类，龚栏仅调别。词17253𘛘𘙺伸展。𘝅是本字甲下，末六笔的两种分界用的是同一对字。',
 '后两段是笔码，不能独立证明两件的分界。两次相合共享笔序，第一种仍只用到词伴的两笔。'),
('𘜰','词伴共首，循双切同音字查同词换字','𘜱𘉯','取带𘜱首件𘪟，𘉯取末件𘡵。',
 '词17473𘜰𘜱。𘜰与𘀋同有𘔧𘄡、𗥊𗿩两切，四栏同音。词13818𘊂𘀋、13819𘊂𘉯同首同释糞屎。下字还共𘥾。另含𘥾和𘡵的𘊊无此换词。',
 '词义相同只在𘀋和𘉯之间。由同音者换到近义者取末件，经过两次转折，不能以糞屎释肚带。'),
]

def run(folder,save):
    z,r,w,e,s,db,_,ti,W=load(folder)
    td={t['form']:t for t in json.load(gzip.open(folder/'tdo5.gz'))}
    T={x['字']for x in read('seventeenth')if x['分组']=='余'and x['级别']=='待证'}
    assert T=={x[0]for x in CASES}
    fq={x:spellers(r,z,x)for x in z}
    for x,_,seq,*rest in CASES:
        assert len(set(x+seq))==1+len(seq) and set(seq)<=z.keys()
    for n,a in {337:'𗂌𗃎',1331:'𗈪𗕠',1415:'𗈪𘖙',4796:'𗚷𗟓',8358:'𗬄𗬄',8364:'𗬋𗬊',9667:'𗴆𗿵',11593:'𗽱𗳛',13818:'𘊂𘀋',13819:'𘊂𘉯',17253:'𘛘𘙺',17473:'𘜰𘜱'}.items():
        assert w[n-1]['word']==a
    assert w[13817]['explanationCN']==w[13818]['explanationCN']=='糞屎'
    assert any(t['location']=='和坛记10.2' and len(t['text'])==33 and t['text'][8]=='𗄎'and t['text'][11:13]=='𗂌𗃎' and t['text'][26]=='𘝵'for t in e.values())
    assert any(t['location'].replace(' ','')=='文海刻①56B12b'and t['text'].count('𗈪𗕠')==2 for t in e.values())
    assert z['𗃎'][0]+z['𘝵'][:2]+z['𗄎'][1]==z['𗂌']
    assert z['𗧌'][1]+z['𗾑'][-1]+z['𘖙'][-1]==z['𗕠']
    assert z['𗬋'][0]+z['𗃰'][1:4:2]=='𘢍𘡝𘡃'in db['𗬄']
    assert all(z[a][-1]+z[b][-1]==z[x]for a,b,x in ['𗽱𗟓𗴆','𘒁𗢩𘅿'])
    assert W['𘞒'][-8:]+W['𘙺'][4:6]+W['𘝅'][1:5]==W['𘛘']==W['𘞒'][-8:]+W['𘙺'][4]+W['𘝅'][:5]
    assert z['𘜱'][0]+z['𘉯'][-1]==z['𘜰']
    notes={x:take+why+limit for x,_,_,take,why,limit in CASES}
    check('lex18_cases','字 途径 供字 取法 依据 限制 级别',sorted((*c,'宽取')for c in CASES),save)
    check('lex18_notes','字 构件序 试验码 两切及海切 考按',[(x,z[x],W[x],' '.join(sorted(fq[x])),notes[x]) for x in sorted(T)],save)
    stats,hits=tests(z,r,w,e,s,db,ti,W,td)
    check('lex18_test','条件 可检 命中 七字可检 七字命中',stats,save)
    check('lex18_hits','所试字 命中字 供字与中介',hits,save)
    trace=[]
    for x,_,seq,*rest in sorted(CASES):
        more={'𗬄':'𗬊𗶆','𘅿':'𘄩','𘜰':'𘀋𘊊'}.get(x,'')
        for y in x+seq+more:
            info=ti.get(y,{})
            trace.append([x,y,z[y],W[y],'/'.join(s[y]),*[info.get(k,'')for k in ('Cᵢ','韵类','声調')],' '.join(v[21]for v in r[y]if v[21]),' '.join(v[30]for v in r[y]if v[30]),' '.join(sorted(fq[y]))])
    check('lex18_readings','本字 相关字 形 码 四音 声母栏 韵类 调 文海 合编 切语',trace,save)
    print('lex18',len(T),len(stats),len(hits),len(trace))
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--inputs',required=True,type=Path)
    a.add_argument('--write',action='store_true')
    if not __debug__:a.error('Assertions required')
    k=a.parse_args()
    run(k.inputs,k.write)
