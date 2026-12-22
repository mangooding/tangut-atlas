"""Tenth review. Test the 389 shared seeds, homophonous pairs and an old index."""
import argparse
import gzip
import json
import re
from collections import defaultdict
from html import unescape
from itertools import permutations
from hashlib import sha256
from pathlib import Path

from lineage import read,check,inputs,ids_table
from few import variants

NOTES={
'𗀦':'上横与下排三件单取各有起字可供。下排整段不见于起字，最短切口仍留三件无从连取。',
'𗈖':'旧索引1555音韵俱空。𘣫在其余388起字中无例，𗈇所能说明的另三件不足以连写前段。',
'𗊲':'词序2031“其罪”，𗋕另形前两件与𘕋末件合得𘠣𘢌𘡫。尚须𘢌换作𘡃才能合索氏另形，未见罪义旁证。',
'𗍯':'旧索引4086未记音韵。起字分取不能连得𘢌𘤘，原比的𗋜、𗍗、𗿸均不在起字中。',
'𗎪':'起字供首只余𗈢，供末可取𗀭、𗆞。三字李栏tshu1、thjwu2、mjij2，不能由此定舌根音。',
'𗏌':'𘠚、𘠩在余起字只分别见于𗌠、𗖪。英藏Or.12380/3875的𘊝与𗋃另写仍是另一个层次的材料。',
'𗝅':'末件在起字中只见𘗩。旧比𗝴不可充前两件的起字，末笔换写尚未说明应取何字。',
'𗫘':'N4522页341、342，拟17AD2、17AD7，索氏栏分别3449、3427，韵表将𗫗系于3449。首四码后A、D之分与两号分列须并看。',
'𗬽':'𗬺与𘌫、𘍋四栏同音，都可取前一字外件、后一字首件。可是𗬺的克栏rạ2与本字ri̯ẹ不合。类林⑥34A6、7实作𗭀𗬺，不能换入本字。',
'𗰶':'页510拟1811B的𘄛索氏栏为4422，韵表却列4699。页378拟17C37才标4699。异号关系不能由韵表同号一项决定。',
'𗳰':'去中得𗳩。中件在另六个起字中可单取，仍未见能连带左右任一件的起字。补中没有指定的供字。',
'𗶒':'𗐟、𗶉都可供首件，后两件连写却无起字可供。不能把同顶异位的𗝴、𗝵、𗞙算作同一层的证据。',
'𗷒':'𗷊能供前两件，𗰮能供末件，但后者的𘠐与𘦗隔一件。原先两全形𗶲与𗄼不在起字中。',
'𗺒':'旧索引2591无音韵。三式共取𗺔。供末的𘌕、𗌩可组成词序14312“麵湯”，两者关系无助于说明楣义。',
'𘅈':'West校录旧索引5997的音和韵与3932、2240同，0796另韵。只记首笔异写的可能。见单源校记。',
'𘏅':'𗧇全含𗔿构件序。两式不宜看成互相独立的证据。两本《同音》都先列𗔿，紧接着列𗖰。',
'𘓧':'旧索引1334仍缺音韵。𘧛在其余388起字中无例。𘓦虽可供这一件，未得𘢔与末件连写。',
'𘖡':'起字𗗢可同时供𘡔、𘨝，却须倒次序并分置上下，再补𘡑。不见同义或同词证据。',
'𘝝':'韵表将1997年版5998系于𗤗，见提案页293拟1790F。本字在页679用2006年版5998，不按同号移读。独件𘪬仍待证。'
}

CASES=[
('𘏅','两本同音共末','𗖰𗔿','𘦳𘠢、𘠮𘠢共末，合𘦳𘠮𘠢','新《同音》49A44至46、旧48B55至57同列𗧇𗔿𗖰。四栏各自同音。𗖰末二件本为左右一组，𗔿以𘡋围𘠮，另有末件𘠢。','𗔿末二件跨结构。另有𘏣的近笔解释。供字同读不足以推本字音。','宽取'),
('𗰶','起字取生灭','𗧒𘄛','𘢵＋𘧥𘣩','389字内独此一式。刻①39A63a以𗧒𗈰释生，T0279卷35有𘜤𘄛速灭。二字相反，另有词序4962火灭。','未得生灭连文。𘄛首段EAAJC省一A即合全形，单源已足，不能断为借生表灭。','宽取')
]


def index_rows(path,A):
    # West's electronic 1997 index contains unmarked emendations (notes 4, 5).
    raw=(path/'few11xh.html').read_bytes()
    assert sha256(raw).hexdigest()=='1b1bd0bade74c1ebfc282c5fc832c3df0a23fc5623ff5d1276197072752f261a'
    index={}
    for row in re.findall(r'<tr\b.*?</tr>',raw.decode('utf8'),re.S):
        cells=[unescape(re.sub('<[^>]+>','',c)).strip() for c in re.findall('<t[dh][^>]*>(.*?)</t[dh]>',row,re.S)]
        if len(cells)==6 and cells[-1].isdigit():
            index[cells[-1]]=cells[2:4]
    assert sorted(n for n,v in index.items()if v==['lhə','1.27'])==['2240','3932','5997']
    rows=[]
    for x in '𘅈𘀮𗿓𘙝𗈖𗍯𗺒𘓧':
        r=A[x][0]
        k=r[8][1:]
        rows.append((x,k,*index[k],r[21],r[27]+r[28]))
    return rows


def main(F,save):
    Z,A,L,W,T=inputs(F)
    db,alt=variants(F/"few11var.html",Z)
    assert "𘠣𘢌𘡧"in db["𗋕"] and "𘠣𘡃𘡫"in db["𗊲"] and alt["𘢌","𘡃"]
    assert A["𗤗"][0][8]=="L5998"
    S={r['字']for r in read('seed_status')if r['五法必给']}
    ids=ids_table(F,Z)
    R={r['字']:r for r in read('ninth_gaps')if r['分组']=='少'}
    assert set(R)==set(NOTES) and len(S)==389
    for loc,seq in [('类林⑥34A6','𗭀𗬺'),('类林⑥34A7','𗭀𗬺'),('文海刻①39A63a','𗧒𗈰'),('T0279 卷35','𘜤𘄛')]:
        assert any(t['location']==loc and seq in t['text'] for t in T.values())
    assert W[2030]['word']=='𗋕𘕋' and W[14311]['word']=='𘌕𗌩'
    assert (A['𗫗'][0][9],A['𘄛'][0][9])==('S3449','S4699')
    sr={r['字']:r for r in read('strokes')}
    check('rare10_index','字 李氏旧号 校录音 校录韵 韵表位 韵表切字',index_rows(F,A),save)
    check('rare10_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    check('rare10_variant','字 比照字 取法 依据 限制',[
        ('𘅈','𘀮','𘤕换𘤻，首笔D换E','同版索引5997、3932均为lhə 1.27，另合2240。后两字俱切𘙎𗸣。N4522页515、486。','校录者有未注明的改动，未见5997原条，不把邻字反切移作本字反切。')
    ],save)
    G={r[0]:r[7] for r in json.load(gzip.open(F/'entries.json.gz'))['rows']}
    def ph(x):return tuple(G[x][i] for i in (0,1,3,4))if x in G else ('','','','')
    P={x for x in Z if all(re.search('[1-4]$',t)and '?'not in t for t in ph(x))}
    groups=defaultdict(list)
    for x in sorted(P):
        if len(A[x])!=1:
            continue
        r=A[x][0]
        group=tuple(r[k] for k in (13,14,17,18))
        if all(group) and all(r[k].isdigit() for k in (15,19)):
            groups[ph(x)+group].append(x)

    def adjacent(x,y):
        a,b=A[x][0],A[y][0]
        return abs(int(a[15])-int(b[15]))==abs(int(a[19])-int(b[19]))==1

    # AC and BC form ABC. Keep results for linear strings and separately flag ⿲.
    idx=defaultdict(list)
    for x in sorted(Z):
        if len(Z[x])==3 and len(set(Z[x]))==3:
            idx[Z[x]].append(x)
    edges=[]
    for gr,X in sorted(groups.items()):
        for x,y in permutations(X,2):
            u,v=Z[x],Z[y]
            if min(len(u),len(v))<2 or u[-1]!=v[-1] or u[-2]==v[-2]:
                continue
            for t in idx[u[-2]+v[-2]+u[-1]]:
                if t not in (x,y):
                    edges.append((t,x,y,ids[t]=='⿲'+Z[t],adjacent(x,y),ph(t)==ph(x)))
    assert len(P)==5452 and sum(map(len,groups.values()))==5137
    assert len(edges)==18 and sum(a and b for _,_,_,a,b,_ in edges)==4
    controls=[(t,x,y,Z[x],Z[y],Z[t],ph(x)[0],ph(t)[0],int(a),int(b),int(c))for t,x,y,a,b,c in edges]
    check('rare10_tail','字 前供 后供 前序 后序 本序 供李音 本李音 三列 两本相邻 四栏随同',controls,save)
    table=[]
    subs=defaultdict(set)
    for x in sorted(P):
        for a in range(len(Z[x])):
            for b in range(a+1,len(Z[x])+1):
                subs[Z[x][a:b]].add(x)
    member={x:g for g,X in groups.items()for x in X}
    for r in read('ninth_gaps'):
        t=r['字']
        for j in range(1,len(Z[t])):
            u,v=Z[t][:j],Z[t][j:]
            for x in sorted(subs[u]-{t}):
                for y in sorted(subs[v]-{x,t}):
                    if ph(x)!=ph(y):continue
                    same=x in member and member[x]==member.get(y)
                    adj=same and adjacent(x,y)
                    tail=(len(set(Z[t]))==3 and len(u)==1 and len(v)==2 and ids[t]=='⿲'+Z[t]
                          and Z[x].endswith(u+v[-1]) and Z[y].endswith(v))
                    def refs(h):return ','.join(s[12]+'/'+s[16] for s in A[h])
                    table.append((t,x,y,j,u,v,'/'.join(ph(x)),refs(x),refs(y),int(same),int(adj),int(tail)))
    assert len(table)==57 and sum(r[9] for r in table)==38 and sum(r[10] for r in table)==7
    assert [len({r[0] for r in table if r[k]}) for k in [0,9,10,11]]==[26,18,6,1]
    check('rare10_pairs','字 前供 后供 切口 前段 后段 供字四栏 前字新旧 后字新旧 两本同组 两本相邻 三列共末',table,save)
    rows=[]
    for x in sorted(R):
        donors=[]
        for j in range(1,len(Z[x])):
            a,b=Z[x][:j],Z[x][j:]
            donors.extend(y+z for y in sorted(S-{x})if a in Z[y]for z in sorted(S-{x,y})if b in Z[z])
        counts=' '.join(str(sum(c in Z[t]for t in S-{x}))for c in Z[x])
        rows.append([x,sr[x]['来源号'],sr[x]['页'],ids[x],int(x in S),counts,' '.join(donors),
                     ' '.join(y+z for t,y,z,*rest in table if x==t),NOTES[x]])
    check('rare10_notes','字 来源号 拟案页 构形 五法必给 其余起字逐件频数 起字供对 四栏同读供对 考按',rows,save)
    print('rare10',len(rows),len(table),len(controls),len(P),sum(map(len,groups.values())),len(groups))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    if not __debug__:p.error('Enable assertions')
    main(args.inputs,args.write)
