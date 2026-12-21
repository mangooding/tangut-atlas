"""沿用 lineage.py。只给基线添加证据，字书引据和结构配对各自保留。"""
from lineage import *
import unicodedata
from urllib.parse import unquote
from functools import lru_cache
U=defaultdict(dict)
for l in (base/'unicode.txt').read_text(encoding='utf8').splitlines():
    if not l.startswith('U+'):continue
    c,k,v=l.split('\t')
    U[chr(int(c[2:],16))][k[5:]]=v
new=sorted(set(U)-set(IDS))
assert len(U)==6177 and not set(IDS)-U.keys() and len(new)==8
for x in U:
    if U[x]['MergedSrc'].startswith('L2008-'):
        assert all('L'+n in L(x) for n in U[x]['MergedSrc'][6:].split('-'))
orig={x for e in list(E)+swap for x in e}
isol=valid-orig
assert len(isol)==2581
cc=load('ccidx')['meanings']['zh']
# 文海·字书引据，保留条目和取用部位
def read_forms():
    out=[]
    web=(base/'web.html').read_text(encoding='utf8')
    section=re.findall('<table.*?</table>',web,re.S)[1]
    parts={'Left side':'左','Right side':'右','Left or right side':'左或右','Middle':'中','Bottom':'下','Whole':'全','Surrounding part':'外围'}
    terms=dict(zip('𘓳𘊱𘁝𗡼𗥦𗘡𘍞','全左中右上下围'))
    for row in re.findall('<tr>(.*?)</tr>',section,re.S)[1:]:
        s,l,x=re.findall(r'class="centre">(.*?)<',row)[:2]+re.findall('tangut big[^>]*>(.)',row)
        s=s.replace('P ','1.').replace('Z ','M')
        l='L'+l.zfill(4)
        if l=='L3435' and x=='𗼍': x='𘴂'
        assert l in L(x),(l,x)
        pp=[]
        for d,n,y in re.findall(r'<p>(.*?)<span class="tangut mid" title="(L[0-9]+)">(.)',row):
            if n=='L1106' and y=='𘓱':
                pp+= [['𘴇','右？'],['𘓱','右？']]
                continue
            assert n in L(y),(x,y,n)
            label=re.sub(r'<[^>]+>','',d).strip().removesuffix(' of')
            pp.append([y,parts[label] if '<' not in d else {'𘖁':'中（推）','𗿮':'右（校）','𗿌':'右（校）','𘍿':'左（校）','𗾆':'去头'}[x]])
        assert len(pp)>=1 and len(pp)==row.count('tangut mid')+int(x=='𗿦')
        out.append([x,s,pp,0])
    for row in map(json.loads,(base/'whc.jsonl').read_text(encoding='utf8').splitlines()):
        x=row['character']; pp=[]
        for c in row['formula']:
            if c in terms:pp[-1][1]=terms[c]
            else:pp.append([c,'未标'])
        out.append([x,row['position'],pp,1])
    assert len(out)==162 and len(set(r[0] for r in out))==162
    return out
forms=read_forms()
doc=defaultdict(list)
for i,(x,s,ps,f) in enumerate(forms):
    doc[x].append(i)
    for y,n in ps:
        if not n.endswith('？') and i not in doc[y]:doc[y].append(i)
# 《掌中珠》按国书数据库影印图序。每条只录确能辨认的字位，汉栏用通行简体
palm=[
 (9,'右页左栏一','日月',[3988,3857]),
 (17,'右页左栏一','锡铁',[5573,6122]),
 (17,'右页中栏四','金银',[3410,4767]),
 (17,'右页中栏五','铜… · 首字',[5578]),
 (17,'左页中栏五','石炭',[3192,1874]),
 (18,'左页右栏二','栗杏',[1729,1952]),
 (18,'左页右栏三','梨',[1934,2804]),
 (18,'左页右栏四','橘',[2000,2804]),
 (18,'左页右栏五','樱桃 · 首字',[1939]),
 (18,'左页中栏一','胡桃 · 首字',[1873]),
 (18,'左页中栏二','蒲桃 · 首字',[1928]),
 (18,'左页中栏五','李子',[1883,2804]),
 (23,'右页右栏一','咽喉',[2063,834]),
 (23,'右页右栏三','耳聋',[1076,5730]),
 (23,'右页中栏一','眉毛',[3455,1033]),
 (23,'右页中栏二','眼… · 首字',[1097]),
 (23,'右页左栏三','肺胆',[3002,2570]),
 (23,'右页左栏五','脾肝',[2998,2992]),
 (23,'左页右栏一','腹肚',[4127,4133]),
 (23,'左页中栏一','手掌',[69,4302])]
palm=[[n,a,z,''.join(chr(0x17000+i) for i in os)] for n,a,z,os in palm]
pchars=set(''.join(r[-1] for r in palm))
# 避免把同一底本的多次收录当成独立实验。只取原始字符串出现与转录定位。
D=load('attest')
sources=D['sources']
shortnames=['入菩萨行论 · 第二品','龙王所问经','高王观世音经','金刚经','二十五问答','大悲陀罗尼','夏圣根赞歌','金碎掌置','月月乐诗','类林','凉州碑','新集锦合辞','同音序','洛桑语料','MiCA']
witness=defaultdict(dict)
for key,line in D['lines'].items():
    sid,at=key.split(':',1)
    n=next(i for i,t in enumerate(sources) if t['id']==sid)
    for x,cnt in Counter(line['text']).items():
        if x not in U:continue
        info=witness[x].setdefault(n,[0,at])
        info[0]+=cnt
sets=[{x for x in witness if i in witness[x]} for i in range(len(sources))]
# 保存洛桑各书独立位置，同一字在汇编中的总数不再累加
subbooks=defaultdict(dict)
for k,l in D['lines'].items():
    if not k.startswith('lcdtt:'):continue
    _,book,part=k.split(':',2)
    for x,n in Counter(l['text']).items():
        if x in U:subbooks[x].setdefault(book,[0,part])[0]+=n
law={x for x in subbooks if 'tiansheng-kinship' in subbooks[x]}
assert len(law&isol)==36 and (law&isol)-(sets[7]|sets[11])==set('𗼘𘇻')
# 检查转录行号，不把转录分段当作碑文的行号
def sig(x):return set(witness[x])
# 形似只用来找候选。规范同轴括号后，试删一叶，或交换一个子树。
@lru_cache(None)
def lengths(t):return 1 if type(t)==str else sum(lengths(u) for u in t[1:])
def fold(op,parts):
    if len(parts)==1:return parts[0]
    z=[]
    for p in parts:
        if type(p)==tuple and op in '⿰⿱' and op==p[0]:z+=p[1:]
        else:z.append(p)
    return (op,*z)
def cuts(t):
    if type(t)==str:return
    op,*parts=t
    for i,b in enumerate(parts):
        pre,post=parts[:i],parts[i+1:]
        yield (op,*pre,'*',*post),fold(op,pre+post),b
        for w,z,c in cuts(b):
            yield (op,*pre,w,*post),fold(op,pre+[z]+post),c
def showtree(t):
    if isinstance(t,str):return t
    if len(t)==3:return t[0]+''.join(map(showtree,t[1:]))
    return t[0]+showtree(t[1])+showtree((t[0],*t[2:]))
# 《古今文字集成》检字说明第 6 项，限定这一组作模拟。按该站说明不合并异位部件。
def ccform(x):
    t=canonical(IDS[x].replace('𘤅','⿰𘢋𘠁'))
    return t
def build_pairs():
    comp=multi(); masks=multi(); words=multi(); bag=defaultdict(set)
    for x in sorted(valid):
        t=canonical(IDS[x])
        comp[t].append(x)
        for mask,keep,part in cuts(t):
            masks[mask].append((x,part))
            if lengths(part)==1 or lengths(keep)>=2:
                for y in norm.get(keep,[]):
                    if y in valid and (y in isol or x in isol):
                        bag[tuple(sorted((x,y)))].add(0 if lengths(part)==1 else 1)
        for a in set(leaves(x)):words[a].append(x)
    for group in masks.values():
        for (x,b),(y,c) in combinations(group,2):
            if x==y or (x not in isol and y not in isol):continue
            if lengths(b)==lengths(c)==1:bag[x,y].add(2)
            elif N[x]-lengths(b)>=2:bag[x,y].add(3)
    # 部件移位，保留一个较少见的部件，或至少两个不同的共有部件。必须经音义过滤，不视为字源。
    for c,xs in words.items():
        if len(xs)>100:continue
        for x,y in combinations(xs,2):
            if x in isol or y in isol:
                if len(xs)<=25 or len(set(leaves(x))&set(leaves(y)))>=2:bag[x,y].add(4)
    for x in sorted(isol):
        a=trees[x]
        if len(a)==2 and IDS[x][0]=='⿰' and a[0]!=a[1]:
            for y in idx.get('⿰'+a[1]+a[0],[]):
                if y in valid:bag[tuple(sorted((x,y)))].add(5)
    return {p:5 if 5 in m else min(m) for p,m in bag.items()}
pairs=build_pairs()
def old(x):
    if len(R[x])!=1:return None
    r=R[x][0]
    return (r[17],r[18]) if r[16] and r[17] in list('ⅠⅡⅢⅣⅤⅥⅦⅧⅨ') and r[18].isdecimal() else None
def hb(x):
    if len(R[x])!=1:return None
    r=R[x][0]
    if r[33] and r[35] in IDS and r[36] in IDS and not r[37] and not r[38] and not r[39]:return r[35]+r[36]
def sound(x):
    if x not in data:return None
    s=[unicodedata.normalize('NFC',data[x][7][i]) for i in (0,1,2)]
    return tuple(s) if all(t and t[-1] in '12' for t in s) else None
stop=set('名詞 形容詞 動詞 副詞 量詞 代詞 助詞 介詞 連詞 姓 姓氏 譯音 音譯 國名 地名 人名 漢語借詞 語助詞 虛詞 數詞 專名 草名 樹名 鳥名 菜名 魚名 蟲名 梵語 音 姓氏名 支分字 俗字 未詳 族名 植物名'.split())
def words(x):
    return {s for ln in cc.get(x,[]) for s in ln.split() if re.fullmatch('[一-龥]{1,5}',s) and s not in stop and not s.endswith(('詞','借詞','音譯','譯音'))}
cnkeys={x:words(x) for x in valid}
freq=Counter(t for x in valid for t in cnkeys[x])
engf=Counter(eng(x) for x in valid)
@lru_cache(None)
def feats(x):return (tong(x),old(x),W[x][0]['via'] if len(W[x])==1 else '',hb(x),sound(x))
def check(x,y):
    flag=sum(1<<i for i,(a,b) in enumerate(zip(feats(x),feats(y))) if a and a==b)
    if any(freq[t]<=8 for t in cnkeys[x]&cnkeys[y]):flag|=32
    if eng(x) and eng(x)==eng(y) and engf[eng(x)]<=8 and 'a kind of' not in eng(x) and 'name' not in eng(x) and ' / ' not in eng(x):flag|=64
    return flag
def links():
    out=[]
    for (x,y),t in sorted(pairs.items()):
        f=check(x,y)
        if not f:continue
        tier=1 if t<4 and (f&15 or (f&96)==96) else 2
        out.append([x,y,t,f,tier])
    return out
extra=links()
by=defaultdict(list)
for i,(x,y,*etc) in enumerate(extra):
    by[x].append(i);by[y].append(i)
strong={x for x in isol if any(extra[i][-1]==1 for i in by[x])}
def stage(x):
    if x not in isol:return -1
    if doc.get(x):return 0
    if x in strong:return 1
    if by[x]:return 2
    if x in witness or x in pchars:return 3
    return 4
counts2=Counter(stage(x) for x in isol)
if __name__=='__main__':
 print('counts',counts2,'candidates',len(pairs),Counter(pairs.values()),'matched',len(extra),Counter((e[2],e[4])for e in extra))
 print('direct',len(set(doc)&isol),'strong',len(strong),'all comp',len({x for x in isol if by[x]}),'cov',len(set(witness)&isol),'palm',len(pchars),len(pchars&isol))
 print('source coverage',[(i,len(s&isol)) for i,s in enumerate(sets)])
 print('forms',sum(len(f[2])for f in forms),'unresolved',set(doc)-valid)
 print('examples',[(x,eng(x),len(doc.get(x,[])),len(by[x]),stage(x)) for x in '𘴂𘴇𗿉𘔳𘗅𘟪𗵒𘛣𗶠𘝑'])
