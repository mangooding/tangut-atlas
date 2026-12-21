from parts4 import *
from integrate import read
import html
# 依 UTN 42 v2。取件、原书位置、存疑用字分列。
ut={
'𗪣':(65,'取件','第 65 页 C 组把 L3220 分析为取“士”的前两件和“空虚”的上部、下中部。后两处相合成今天的一件。另见第 66 页《同音》甲 06A68、乙五 07A53。','𗧁𗲠'),
'𗞷':(65,'拟构','第 65 页在方括号内拟由“围”取形。现代拆分还多了顶件与内件，不能简化成只加一顶。《同音》甲 28A35、乙二 28B42 见第 72 页。','𗽧𗋪𗨨'),
'𘘠':(72,'书证','《同音》甲 09A11、乙二 09B36，另见《三代相照言文集》37A3。第 65 页把它放进环绕一组，原文加方括号，代词义不直接支持表意。','𗨨'),
'𘟭':(15,'书证','黑水城文献《孝经》草书本，俄藏 Tang. 1，旧号 2627。第 11 页介绍原件，第 15 页图 5 对应《俄藏黑水城文献》卷 11 页 8，照片 45–7。',''),
'𘟴':(35,'疑字','俄藏 Tang. 27《三代相照言文集》2a 第 5 栏，接“赠”字。作者疑为“即刻”的误写，不移植该义。','𗐠𗐡'),
'𗏬':(46,'书证','《同音》甲 27B22、乙二及乙五 28A12。《文海》卷一 90.262。',''),
'𗐃':(47,'书证','《同音》甲 35B22、乙 36A55。《文海》卷一 27.121。',''),
'𘈍':(52,'疑字','李范文 0831。作者未找到原件用例，第 53 页疑是伊凤阁将《杂字》族名末字抄错。排除在造字推演之外。','𘈑'),
'𘟐':(78,'书证','《同音》甲 46A22、乙二 46B11。第 78 页校正第 736 件的上部。','𘟑𘟒'),
'𗳼':(98,'书证','《同音》甲 24B37、乙一二五 25B15。另在《文海》卷一 6.162 的释文中出现，形中取 301，旧码表作 412。',''),
'𘞬':(103,'书证','《文海》析“胖”的四字式末字，指取前字全形。这是构形术语的用例，不能由此给本字指定母字。','𗓳𗓰𘆲')}
def concord():
  source=pages('n4522t');m={}
  for v in '''𗀦53-17027 𗄇76-17108 𗉦113-17253 𗊲120-172A0 𗋧126-172D5 𗎪146-17398 𗏌150-173BA 𗝅245-1773E 𗫘341-17AD2 𗫝342-17AD8 𗬽352-17B37 𗰶378-17C37 𗳰398-17CF0 𗶌414-17D8C 𗶒415-17D92 𗷋421-17DCB 𗷒422-17DD2 𗸧431-17E27 𘎅575-18386 𘏅582-183C5 𘓴613-184F4 𘖡632-185A2 𘖲634-185B3 𘚡659-186A2,186A3 𘜦673-18728 𘝝679-1875F'''.split():
    x=v[0];p,cp=v[1:].split('-');p=int(p);rows=[]
    for q in cp.split(','):
        text=source[p-1].replace('\r','')
        r=re.split(r'(?m)^1[78][0-9A-F]{3}[ \t]*\n',text.split(q+'\n',1)[1])[0]
        rows.append(r)
    assert all(re.search(r'(?<!\d)'+num+r'(?!\d)',' '.join(rows)) for num in U[x]['MergedSrc'].split('-') if num.isnumeric()),x
    m[x]=[p,cp]
  assert set(m)=={x for x in F if indexing(x)!='可检'}
  return m
def trans():
  gr=pages('pre4')+pages('grid4')
  for n,txt in [(6,'番漢合時掌中珠　凡君子者為物豈可忘己故未嘗不學為己亦不絕物故未嘗不教學則以智成己欲襲古迹教則以仁利物以救令時兼番漢文字者論末則殊考本則同何則先聖後聖其揆未嘗不一故也然則今時人者番漢語言可以俱備不學番言則豈和番人之衆不會漢語則豈入漢人之數番有'),(7,'智者漢人不敬漢有賢士番人不崇若此者由語言不通故也如此則有逆前言故愚稍學番漢文字曷敢默而弗言不避慚怍惟三才集成番漢語節略一本言音分辨語句照然言音未切教者能整語句雖俗學人易會號為合時掌中珠賢哲觀斯幸莫哂焉時乾祐庚戌二十一年　月　日　骨勒茂才謹序')]:
    gr.append(dict(n=n,c=9 if n==6 else 0,i=0,box=[300 if n==6 else 1050,418,712,1138],g=txt,h='',w='',s='',m='',a='',src='汉文序'))
  gr.sort(key=lambda d:(d['n'],d['c'],d['i']))
  mp={(v['n'],v['c'],v['i']):v for v in gr}
  assert len(gr)==len(mp)==844
  def put(k,x,n=''):
    d=mp[k];assert not d['w'],k
    d.update(w=x,src='据图试读',note=n)
  for c,i,x in [(4,1,'𗵒'),(4,2,'𗝠'),(4,3,'𗋽'),(4,4,'𗜐'),(4,5,'𗿀')]:
    put((12,c,i),x+'𗵫','五曜末字同形。参照右侧小字及五行义逐项试读。')
  for d in gr:
    n,c,i=d['n'],d['c'],d['i']
    if n<=6 and i==0:continue
    if (n,c,i)==(7,4,1):d['box'][3]=363;d['m']=d['m'][:5]
    if (n,c,i)==(7,5,1) or n==8 and c in [1,3]:d['box'][1:4:2]=[647,246]
    if n==12 and c==3 or n==9 and c==5 or n==30 and c==4:d['m']=d['a']=''
    if n==14 and c==4 and i>3:d['m']='';d['note']='此处西夏词字及汉字注音栏空，勿补写。'
    if n==10 and c==1 and i==1:d['g']='氐宿'
    if n==12 and c==6 and i==3:d['g']='攢昴'
    if n==24 and c==3 and i==3:d['note']='小字注音在图上不见。'
    if n==41 and c==5 and i==3:d['note']='版面只见两个大字与三字小注，汉义、左注两栏空。'
    if d['w']:continue
    if n in [9,10,11,12,13] and d['g'].endswith(('宿','星')) and d['h'].endswith('迎') and (n,c,i)!=(12,5,1):
        put((n,c,i),'□𗵫','同栏末字试读，首字留待查核。')
    if n==17 and c==6 and i in (3,4,5) or n==18 and (c in (1,2) or c==3 and i<=3):
        put((n,c,i),'□□𗤻' if d['g']!='玉花' else '□𗤻','据各花名末字反复出现的字形试读，排除仅因“花斑”匹配的候选。')
  for k,x in [((7,5,1),'𗹦'),((17,6,2),'𗤻𗫴'),((18,6,2),'𗨪𗫴'),((18,6,1),'□𗫴'),((25,6,4),'𘓪𗞔'),((28,1,2),'𗋍𘛨'),((37,5,1),'𗗞□'),((13,2,2),'𘚶𘚩')]:
    put(k,x)
  from collate4 import apply4
  apply4(mp)
  loc={
   (13,2,2):('𘚩','词末候选。前字为风，后字或记北。字头左部同形，右部仍须核版。'),
   (18,6,2):('𗨪','词首试作 L3263。比较本图第 4 栏第 4 格，二词末字同形，第一字却不同。'),
   (25,6,4):('𘓪','首字形近 L4062，檀义相符。右小字与拟音仍须核查。'),
   (28,1,2):('𗋍𘛨','两个西夏字分占“急隨鉢子”上、下段。可能是两种器名，词界待校，不能据此连成一个复合词。'),
   (37,5,1):('𗗞','首字试作 L0663，面食义相合。下字不确定。'),
   (40,3,1):('𗬡','前人拟录在最左注音栏第二位，对应“貧”。L3364 有“頻”译音记录，拟音 bjĩ1。只用作对音线索。'),
   (41,2,1):('𗲬','旧录第三字 L1548 记“岬、峡”音，与“四”义冲突。可比较三个数词写法，待辨。'),
   (41,4,3):('𗽅𘞩','旧录首尾释陡、刻，与文意不合。集成另将两字系于《掌中珠》“爭”“悔”，索引分别作 371、271，编号及版本不一致，保留两读。')}
  mp[41,2,1]['alt']='𗲛𗥃𗝝'
  mp[41,4,3]['alt']='𗏍𘙙'
  # 旧录与校读分开。图 40、41 只取上游四栏的古籍文字，不复用其释文。
  links={}
  for k,(xs,e) in loc.items():
    d=mp[k];d['note']=e
    for x in xs:links[x]=[gr.index(d),e,k in [(41,2,1),(41,4,3)]]
  return gr,links
def make():
  zs=sorted(F);dd={}
  for i,line in enumerate(read('sense4.txt').splitlines()):
    w=line.split();assert w[0]==zs[i*15] and len(w)==16
    dd.update(zip(zs[i*15:],w[1:]))
  assert set(dd)==F
  dd['𗍴']='圭〔另见量名英释，待核〕'
  gr,li=trans();m=concord()
  rec={}
  for x in zs:
    a=by4.get(x,[]);ss=phon4.get(x,[]);st=sem4.get(x,[])
    eq=any(t[2] and t[3] and set(t[2])&set(t[3]) for t in a)
    tier=(0 if x=='𗪣' else 1 if x in ut and ut[x][1]!='疑字' else 2 if x in '𘈍𗭰𘟴' or x in li and li[x][2] else 3 if x in li else 4 if eq or ss or st or any(len(t[2])>=2 and t[1]<=100 for t in a) else 5 if a else 6)
    rec[x]=dict(t=tier,g=dd[x]if dd[x]!='？' else '未见可靠释义',u=ut.get(x),v=m.get(x),r=li.get(x),b=a,p=ss,s=st,sound=sound(x) or [],key=tong(x),ty=old(x),src=U[x]['MergedSrc'])
  print('fourth',Counter(a['t'] for a in rec.values()),len(li),sum(bool(r['w'])for r in gr),sum(bool(r['s'])for r in gr),sum(bool(r['g'])for r in gr),sum(bool(r['h'])for r in gr),sum(bool(r['m'])for r in gr),sum(bool(r['a'])for r in gr))
  print('status',sum(any(t[2]for t in a['b'])for a in rec.values()),sum(any(t[3]for t in a['b'])for a in rec.values()),sum(r['src'].startswith('c')for r in gr))
  assert len(ut)==11 and set(ut)<=F and set(li)<=F
  assert leaves('𗞭')=='𘡩'+leaves('𘍼') and leaves('𗟋')=='𘡩'+leaves('𘎃')
  assert '𘊚'in by4 and len(by4['𘊚'][0][2])==8
  assert all(x in pages('utn42')[v[0]-1] for x,v in ut.items())
  from hold4 import benchmark
  return dict(rec=rec,grid=gr,null=null4,groups=groups4,shapes=pages('shapes4'),hold=benchmark())
def rev4(s,data):
  d=make();data['four']=d
  from fancut4 import solve
  test=d['fan']=solve()
  assert (test['pairs'],test['nt'],test['hits'],len(test['rev']),test['eligible'],test['observed'])==(426,284,6,0,419,6)
  assert Counter(d['rec'][x]['t'] for x in test['cut'])=={6:5,3:1}
  for x in test['cut']:d['rec'][x]['t']=7
  assert sum(z['t']==6 for z in d['rec'].values())==409
  print('fan',test['avg'],test['wt'],Counter(z['t']for z in d['rec'].values()))
  from cross4 import dual4
  d['cross']=dual4(d['rec'],data['nodes'])
  d['xref']={}
  for start,doc,pp in [(0x187f0,'UTN42',[17]),(0x187f8,'5217',[10,12,14,16,17,18,19,21]),(0x18d09,'5217',[23,24,25,26,27,28,29,30,31,33,34,35,36,38,39,40,41,42,43,44]),(0x18d1d,'5286',[3,7]),(0x18d1f,'5303',[3]),(0x18d20,'5314',[5])]:
    for off,page in enumerate(pp):
      x=chr(start+off)
      assert d['cross'][x][2]=='编码文献注记'
      d['xref'][x]=[doc,page,U[x]['MergedSrc'],'']
  sr=pages('n4522t')
  for k in '𗏧153-173D6 𗑢166-17451 𗕊190-17539 𗛳236-176ED 𗞹257-177B3 𗧂312-179BC 𗫆339-17AC0 𗳗395-17CD7 𗷽427-17DFD 𘀱486-18030 𘄐509-18110 𘅦518-18166 𘅽521-1817D 𘑃595-18444 𘒠605-184A1 𘛼668-186FD'.split():
    x=k[0];page,cp=k[1:].split('-');page=int(page)
    src=U[x]['MergedSrc']
    row=re.split(r'(?m)^1[78][0-9A-F]{3}[ \t]*\n',sr[page-1].replace('\r','').split(cp+'\n',1)[1])[0]
    assert ('17-09k' if x=='𗛳' else src.split('-')[-1]) in row and d['cross'][x][2]=='待核',x
    d['xref'][x]=['4522',page,src,cp]
  assert len(d['xref'])==49
  d['extra']=pages('proof26')
  d['extra']['𗋧'][1]='页 126，序 4229'
  for x,y in zip('𗋧𗫘𗰶𗬽','𗋨𗫗𘄛𗬹'):
    assert y in d['extra'][x][2] and R[y][0][0] in d['extra'][x][1]
  print('cross',Counter(t[1]for t in d['cross'].values()),Counter(t[2]for t in d['cross'].values()))
  other={w[0]:w[1:]for w in '𘍼六 𘍽火 𘎃鸟 𘍵领悟 𗟋屋梁 𗞭细 𗧁士 𗲠空虚 𗨨环绕 𗋪圆圈 𗽧围 𘍬记音 𘍨喜 𘍩记音 𗻍蒲 𗺡放牧 𗻑放牧 𗵫星宿 𘙙悔待核 𗲛四 𗥃四 𗝝四 𗤻花 𗫴果 𗟐橘 𗵒金 𗜐火 𗿀土 𗹦天 𗝠木'.split()}
  for z in data['nodes']:
    x=z[0]
    if x in d['rec'] and not z[4] and d['rec'][x]['g']!='未见可靠释义':z[4]=d['rec'][x]['g'].split('〔')[0].split('｜')[0]
    if x in other and not z[4]:z[4]=other[x]
  b=s.index('<div><p class="lead">');e=s.index('<section id="third">',b)
  s=s[:b]+'''<div><p class="lead"><strong>“士”和“空虚”，怎样合成一个“骄矜”？</strong>从前人校过的字形入手，重查 510 个尚未连线的字。</p><p class="small">全谱 6,177 条　·　<a href="#reading4">逐格读《掌中珠》</a>　·　<a href="#find">检索单字</a></p></div></div>'''+read('fourth.inc')+s[e:]
  for a,b in [('733 字复核</title>','510 字续校</title>'),('<a href="#third">续考','<a href="#fourth">新考</a><a href="#third">续考'),('...thirdFilters(x),','...thirdFilters(x),...fourFilters(x),'),('tsearch(x)]','tsearch(x),DB.four.rec[x]?.g||""]'),('out+=thirdShow(x);','out+=fourShow(x);out+=thirdShow(x);'),('function plusrows(k){',"function plusrows(k){if(k==='four')return fourRows();if(k==='txt4')return textRows();"),("third:'余下733字逐字核查'","four:'510字续校',txt4:'掌中珠逐格转写稿',third:'余下733字逐字核查'"),('本轮没有足以建立关系的线索','733 字版未建立关系，续校结论见上'),('暂无线索','上轮未连线'),('<optgroup label="733 字续考"','<optgroup label="510 字续校" id="opts4"></optgroup><optgroup label="733 字续考"'),('startThird();startExtra();roots(0);',read('fourth.js')+'\nstartFourth();startThird();startExtra();roots(0);'),('</style>',read('fourth.css')+'</style>')]:
    assert a in s,a
    s=s.replace(a,b)
  counts=Counter(t[1] for t in d['cross'].values())
  s=s.replace('2,199 条直接',f"{counts['短释命中索引词']:,} 条直接").replace('340 条专名',f"{counts['记音标签相合']+counts['专名标签相合']} 条专名")
  mark="$('tot').textContent=filtered.length"
  assert s.count(mark)==1
  s=s.replace(mark,"""if(query){const order=r=>(r[0]===query||code(r[0]).toLowerCase()===query?3:r[4]===query||DB.four.cross[r[0]]?.[0]===query?2:r[3].toLowerCase()===query?1:0);filtered.sort((a,b)=>order(b)-order(a))}
 """+mark)
  return s.replace("if(k==='four')return fourRows();","if(k==='lex4')return lexRows4();if(k==='four')return fourRows();").replace("four:'510字续校'","lex4:'全谱简释来源',four:'510字续校'").replace("DB.four.rec[x]?.g","DB.four.cross[x]?.[0]")
if __name__=='__main__':make()
