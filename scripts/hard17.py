"""第十七轮五字校核。先列检索条件与反例，再分开记录试案和宽取。
各次检索均为观察已知字形后提出，数目不作独立显著性检验。
"""
import argparse
import json
from pathlib import Path
from collections import defaultdict, Counter
from loss11 import read, check, U
from revisit import inputs
from extend import split
from contrary12 import sources
from lex15 import TRUNCATED

A,B,C,D,H='𗀦𗃧𗈖𗶢𘝝'
X,Y='𘓦𘓧'
CASES=[
 [B,'富字省一件与逆序拼音','𗃚𗴽 𗃠𗴽',
  '富𗴽的下排去左𘢤，留𘣍、𘢱上下两件。左补聵𗃚或皇城𗃠的𘠈。',
  '删去一内件而能留下右列者只有富。读音先取右列所从富的l，再取左旁供字的含调余音。两案各合四栏，得le̱j2、le̱j2、le’1、lai2。',
  '富的龚栏带疑号，另有两栏无调。所取仅为拼写开头l，字表声母栏富作l、依赖作ll。两供字皆非本字实录反切，怙恃义也未获解释。','宽取'],
 [C,'怒字上件与丘陵全形','𗕣𗳇',
  '取怒𗕣上件𘡎的EAA，下接丘陵𗳇全码。第三笔横改属左下，𘢼加横成𘣫，上余𘠛。',
  '怒去上即愚𗅝。词4035生怒与1233生怨同以下字𗄈收尾，后一词的上字𗈄也能从𗖣加𘠛写出，二字又合成词4242叱责。𗳇是能给本字最长笔码后段的唯一别字。',
  '《格言诗》6B2长段中坡与怨分属两联，短段不见坡。所据是横笔重分与叱责一组的类比，未核陵墓残碑原拓，不据丘陵字定音义。','宽取'],
 [D,'两字同尾分取中件','𗈔𘃇𗶰',
  '𗈔、𘃇各三件，共尾𘨱。分取两字中件𘢼、𘢷并排，下置𗶰末件𘣗。',
  '三件字同末而各从中位给形者只此一对。末件同居末位、李音以n起者，别字仅𗶰。按𗶰取n、𘃇取余音调，李、龚两栏均得njijr2，三宅栏得ner4。',
  '𗶰第四栏缺音，𗈔不参与拼音。鹞鸱、鬼名、暴露未与嗔怒义相接。生气𘄸虽与本字四栏同音，无一整件可取。','宽取'],
 [H,'去左后上盖收窄','𗫂',
  '𗫂去左𘢌，余DCABCCQCQAMC。把上盖𘡊的范围收至左侧，连下两件合记为𘪬，右留𘠴。',
  '较长笔码中只有𗫂包有全串。从四件以上的字出发，省左后余码另分作两件的还有𗦾与𘋐、𗫊与𘞯。三列字𗭴也与本字全码相合，但左列自成𘢡。',
  '两组对照字均异音，笔码不能证明上盖范围。N4522页679的李氏2006年5998与页357的5087仍分列。只收省形假说，不据同码归并、定音或排年代。','宽取']]
NOTES={
 A:'冬草𗈋𗉝可分给AABO、CCBEA。《律令》⑮44B4同段尚有𘝵和𗭊，四栏同音，均可补DABE。但二字分居冬草之前与之后，词义无涉。⑮29B1、29B3同有冬草，均无此段笔码。三个字未连用，仍待证。',
 B:'词642、15012都训怙恃，同以下字𘎉收尾。替换上字所得𘑏与本字不共整件。聵、皇城在四栏同音，不能借拼音从两者中择一。',
 C:'北𗈇的反切下字恰为怒𗕣。北只换左下即可成此字，但下字的意义不能由反切传给北。𘡎与𘠛之差在横笔归属，通行分件仍依后者。',
 D:'三字取件避开穷尽𗶫。若只求形，𗶫可独供后两件，然而它的李音ljiw2既不给n，也不给jijr2。两种切法所能说明的层次不同。',
 H:'𗨉去左得𗐴，仍由𘡊盖住下排三件。省左不必缩盖。此处只讨论可能的改写，不能把𗫂的读音移给𘝝，也不能用李氏1997年本的同号字相配。'}

def run(path,save):
    z,r,l,w,e=inputs(path)
    snd,_=sources(path)
    f={t['字']:t for t in json.loads((path/'tin6.json').read_text('utf-8-sig'))['characters']}
    def fld(x,k):return f.get(x,{}).get(k,'') or ''
    st={x:fld(x,'N4522笔画码')for x in z}
    st.update({t['字']:t['笔画码']for t in read('strokes')})
    # Retain the corrections made in lex14 / lex15 and used in other16.
    for x,_,code in TRUNCATED:
        assert st[x] in (code,code[:-1])
        st[x]=code
    st.update({'𗒏':'DCAEANKBOEAA','𘐮':'DCGCCQABBKBOEAA','𘝴':'DCGQQCCCQDCJCMC',
               '𗼤':'CCCQBABEAAAMC','𘋚':'DCABEAABRABFC'})
    def cut(x,j=27):return {q[j]+q[j+1] for q in r[x]if q[j] in U and q[j+1] in U}
    def allcuts(x):return cut(x)|cut(x,35)|cut(x,37)
    def phon(x):return '/'.join(snd[x])
    assert set(NOTES)=={t['字']for t in read('sixteenth')if t['级别']=='待证' and t['分组']in ('少','难')}
    gate={t['字']:set(t['牵连字'])for t in read('gate16')}
    for x,_,providers,*_ in CASES:
        for p in providers.split():
            assert len(set(p))==len(p) and not (set(p)&(gate[x]|{x}))
    words={i:t['word']for i,t in enumerate(w,1)}
    assert [words[i]for i in (642,15012,4035,1233,4242,10236)]==['𗃧𘎉','𘑏𘎉','𗕣𗄈','𗈄𗄈','𗖣𗈄','𗶢𗹷']
    assert set(z[B]).isdisjoint(z['𘑏'])
    codes=defaultdict(list)
    for x,t in st.items():
        if t:codes[t].append(x)
    audit=[]
    def log(x,rule,domain,hits):
        hits=sorted(hits)
        audit.append([x,rule,domain,len(hits),' '.join(hits)])
    log(A,'无有效笔码，排除于笔码比较',len(z),[x for x in z if not st[x]])
    # Exhaustively test the two-character anchor in both edge pools.
    p,q,v=[{x for x in z if x!=A and s in st[x]}for s in ('AABO','DABE','CCBEA')]
    assert st[A]=='AABODABECCBEA'
    pairs=[u for u in words.values() if len(u)==2]
    assert [i for i,u in words.items()if len(u)==2 and u[0]in p and u[1]in v]==[1259]
    log(A,'词首有AABO、词尾有CCBEA',len(pairs),[words[1259]])
    trial=[]
    for t in sorted(e.values(),key=lambda t:t['location']):
        s=t['text']
        if words[1259]not in s:continue
        for x in sorted(set(s)&q)or ['']:
            trial.append([A,t['location'],len(s),s.index(words[1259])+1,x,s.index(x)+1 if x else '',
                          phon(x)if x else '', '𗈋'+x+'𗉝' if x else '','待证'])
    assert [(t[1],t[4])for t in trial]==[('律令⑮29B1',''),('律令⑮29B3',''),('律令⑮44B4','𗭊'),('律令⑮44B4','𘝵')]
    assert snd['𘝵']==snd['𗭊']and all(snd['𗭊'])
    check('hard17_trial','字 位置 段长 冬草起位 补字 补字起位 补字四栏 试取 状态',trial,save)
    # Four local splits require only a one-letter onset. Do not borrow a
    # missing tone from the onset donor or infer an attested fanqie.
    voices=[]
    def compose(x,a,b,initial,second,n):
        for i in range(4):
            u,v=snd[a][i],snd[b][i]
            val=''
            if i<n:
                assert u.startswith(initial)and v.startswith(second)
                val=initial+v[len(second):]
                assert val==snd[x][i]
            voices.append([x,a,b,i+1,u,v,val,snd[x][i],'合'if val else '上缺'])
    base=[x for x,t in z.items()if len(t)==3 and t[::2]==z[B][1:]and x!=B]
    assert base==['𗴽'] and fld('𗴽','Cᵢ')=='l' and fld(B,'Cᵢ')=='ll'
    log(B,'三件去中恰余右列',sum(len(t)==3 for t in z.values())-1,base)
    left=[x for x,t in z.items()if x!=B and t[0]==z[B][0]]
    rhs=[x for x in left if split(l[x])[1]==split(l[B])[1]]
    assert sorted(rhs)==list('𗃚𗃠')
    log(B,'同首件又同李余音调',len(left),rhs)
    for x in sorted(rhs):compose(B,'𗴽',x,'l','n',4)
    # Separate a stroke-preserving rebracketing from a whole-component match.
    suffix=[x for x in z if x!=C and st[x]and st[C].endswith(st[x])]
    best=max(len(st[x])for x in suffix)
    long=[x for x in suffix if len(st[x])==best]
    assert long==['𗳇']and st[C]=='EAA'+st['𗳇'] and st['𗕣']=='EAA'+st['𗅝']
    assert z['𗕣']=='𘡎'+z['𗅝']and z['𗈄']=='𘠛'+z['𗖣']
    assert z[C]=='𘠛𘣫'+z['𗳇'][1:]and z['𗳇'][0]=='𘢼'
    assert cut('𗈇')=={'𗯾𗕣'}
    assert sorted('𗳇'in t['text'] for t in e.values()if t['location']=='格言诗6B2'and set('𗈄𗖣')<=set(t['text']))==[False,True]
    log(C,'最长整字后缀，分母为全部非空整字后缀',len(suffix),long)
    ps=[[x for x,t in z.items()if x!=D and len(t)==3 and t[1]==c]for c in z[D][:2]]
    shared=[a+b for a in ps[0]for b in ps[1]if z[a][-1]==z[b][-1]]
    assert shared==['𗈔𘃇'] and z['𗈔'][-1]=='𘨱'
    log(D,'取中件的三件字对又同末',len(ps[0])*len(ps[1]),shared)
    ends=[x for x in z if x!=D and z[x][-1]==z[D][-1]]
    ons=[x for x in ends if split(l[x])[0]=='n']
    assert ons==['𗶰'] and not snd['𗶰'][-1]
    log(D,'同末又同李声母',len(ends),ons)
    compose(D,'𗶰','𘃇','n','r',3)
    assert snd['𘄸']==snd[D] and not set(z[D])&set(z['𘄸']) and z['𗶫'].endswith(z[D][1:])
    check('hard17_sound','字 拟上 拟下 栏 上音 下音 拼合 字表拟音 核验',voices,save)
    longer=[x for x,t in st.items()if st[H] in t and len(t)>len(st[H])]
    assert longer==['𗫂']and st['𗫂']=='CCCQ'+st[H]and st['𗭴']==st[H]
    log(H,'较长整字含全码',sum(len(u)>len(st[H])for u in st.values()),longer)
    controls=[]
    for x,u in st.items():
        if len(z[x])<4 or not u.startswith('CCCQ') or not fld(x,'结构').startswith('⿰𘢌⿱'):continue
        for y in codes.get(u[4:],[]):
            if z[x][-1]!=z[y][-1]:continue
            controls.append([x,fld(x,'结构'),l[x],y,fld(y,'结构')or '⿰'+z[y],l[y],st[y],len(z[y])])
    assert {t[0]+t[3]for t in controls if t[-1]==2}=={'𗫊𘞯','𗦾𘋐','𗫂𘝝'}
    assert any(t[0]+t[3]=='𗨉𗐴' for t in controls)
    check('hard17_reduce','长字 长式 李长 短字 短式 李短 余码 短件数',sorted(controls),save)
    check('hard17_search','字 检索 分母 命中 字或字序',audit,save)
    check('hard17_notes','字 构件序 考按',[[x,z[x],NOTES[x]]for x in NOTES],save)
    check('hard17_cases','字 途径 供字 取法 依据 限制 级别',CASES,save)
    # The two dictionary entries must never be joined on the shared prefix.
    used=sorted((x,p) for x in z for p in cut(x) if X in p or Y in p)
    assert not allcuts(Y) and allcuts(X)=={'𗶤𗟥'}
    assert sorted((x,p)for x in z for p in cut(x,35)if X in p or Y in p)==used
    assert not any(X in p or Y in p for x in z for p in cut(x,37))
    assert not any(Y in t[j:j+2]for rows in r.values()for t in rows for j in (27,35,37))
    assert Counter(p for _,p in used)==Counter({'𘔧𘓦':3,'𗴿𘓦':4})
    assert all(split(l[p[0]])[0]+split(l[p[1]])[1]==l[x]for x,p in used)
    assert all(not set(z[x])&set(z[Y]) for x,p in used)
    active={x for x,t in z.items() if len(t)==3 and t[1]==z[Y][1] and x!=Y}
    assert not any('𘢔𘫿'in t or '𘢔𘤻'in t for x,t in z.items()if x!=Y)
    def tone(x):return split(l[x])[1][-1:]
    assert Counter(tone(x)for x in active)=={'1':17,'2':3,'':2}
    assert all(tone(x)=='1' for x in active if cut(x))
    assert {x for x in active if allcuts(x) and not cut(x)}=={'𗎋'} and tone('𗎋')=='2'
    rows=[]
    for kind,group in [('字头',[Y,X]),('以悟为切下',[x for x,p in used]),('同中件',sorted(active))]:
        for x in group:
            parts=[' '.join(sorted(cut(x,j))) for j in (27,35,37)]
            rows.append([kind,x,z[x],fld(x,'文海'),*parts,l[x],tone(x),fld(x,'韵类'),
                         ' '.join(sorted(set(z[x])&set(z[Y])))])
    check('hard17_luck','项目 字 构件序 文海 文海切 合编甲切 合编乙切 李音 李调 韵类 与幸共有件',rows,save)
    print('5 forms',len(CASES),'tentative',len(controls),'controls',
          len(used),'lower uses',sum(bool(cut(x))for x in active),'middle with Wenhai cuts',sum(bool(allcuts(x))for x in active),'overall')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    a=parser.parse_args()
    run(a.inputs,a.write)
