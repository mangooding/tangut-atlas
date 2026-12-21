"""固定旧谱余数，分离书证、形义共现、形音共现。"""
from bridge import *
from random import Random
S={x for x in isol if stage(x)==4}
C=valid-S
assert len(S)==733 and len(C)==5256
def indexing(x):
 s=' '.join(cc.get(x,[]))
 if x not in cc:return '无索引'
 if not s or not s.replace('暫無解釋','').strip():return '空释'
 return '可检'
def tags(x):
 t=' '.join(cc.get(x,[]))
 return [b for a,b in [('譯音|音譯|用於轉寫','记音'),('漢語借詞','汉语借词'),('族姓|姓氏|人名|地名|國名','专名'),('名詞','名词'),('動詞','动词'),('形容詞','形容词'),('副詞','副词'),('數詞|量詞','数量'),('助詞|連詞|介詞','虚词')] if re.search(a,t)]
# 义场只用汉语释义索引。多个义项的书写用途可能不同，排除有明确记音、专名标记的条目。
fields=[
 ('木果','𗝠','𘡩',r'樹|木|果|梨|桃|杏|柳|楊|枝|松|竹|杉|柏|棗|栗|柿|桐|桑|榆|槐|橘|梅|楓|樺|核桃|藤|棘|枯|柴|薪|炭'),
 ('禽鸟','𗿼','𘤊',r'鳥|禽|鶴|鷹|烏鴉|雀|鳳|凰|鴿|鵝|雁|燕|鴨|雞|雛|鵲|鸚|鶯|鵬|隼|鷗|鷲|鳩|鶉|鴛|鴦|孔雀|翅|羽|飛'),
 ('金工','𘟪','𘨝',r'鐵|銅|鋼|銀|黃金|金屬|錫|鉛|刀|劍|針|釘|鏡|鐘|鈴|鏃|鍋|斧|錘|鉤|鍊|鐮|鑽|鎖|鍛|鋒|鋸|鑰|鎧|錢'),
 ('水液','𗋽','𘠣',r'水|液|流|河|海|溪|江|泉|波|湖|池|潭|湯|飲|酒|濕|溼|濺|洗|澡|沐|淚|汗|油|漿|尿|冰|凍|泥|渡|泊|漁|沉|浮|漲'),
 ('草蔬','𗺕','𘤃',r'草|菜|蔬|苗|藥|花|菊|荷|蔥|蒜|苔|芹|茅|蒲|葦|麻|芥|蔓菁|蕪|藍靛|蘆|芽|蘭|葵|菇|菌|根莖|稗|荊|蓮'),
 ('田土','𗼻','𘤆',r'田|地|土|坡|壤|耕|犁|畝|農|種植|耙|耘|播種|壟|溝|墾|畦|塵|沙|泥'),
 ('时日','𗿳','𘫽𘠁',r'時|晝|春|夏|秋|冬|曆|午|暮|旦|夕|夜|早|晚|晨|今|昨|明日|年月|月亮|太陽|日期|晌|節氣|歲')]
fields.append(('骨髓','𗥛','𘫽𘠢',r'骨|髓|骼|髏|骷'))
def gloss(x):
 if set(tags(x))&{'记音','专名'}:return ''
 return ' '.join(k.split(' 注 ')[0] for k in cc.get(x,[]) if '轉寫' not in k)
def semantics():
 lab={x:gloss(x) for x in valid if indexing(x)=='可检'}
 res=[];hits=defaultdict(list)
 for i,(g,z,k,rg) in enumerate(fields):
  fam={x for x in lab if (leaves(x).endswith(k) if z=='𗥛' else leaves(x).startswith(k))}
  meaning={x for x in lab if re.search(rg,lab[x])}
  examples=sorted(S&fam&meaning)
  for x in examples:hits[x].append(i)
  links=[(x,d)for x,p,ls,_ in forms for y,d in ls if y==z]
  res.append([g,z,k,len(fam&C&meaning),len(fam&C),len(meaning&C),len(C&lab.keys()),len(fam&S),''.join(examples),links])
 return res,hits
# 同音新旧两本的组号各自相合，三套拟音在各自体系内连调相同。两端只比较同一端。
def ends(x):
 s=leaves(x)
 return (s[0],s[-1])
def sig3(x):
 if tong(x) and old(x) and sound(x):return (tong(x),old(x),sound(x))
def phonetics():
 pool=defaultdict(set);nc=Counter();targets=defaultdict(list)
 for x in sorted(C):
  if not (s:=sig3(x)):continue
  for i,a in enumerate(ends(x)):
   pool[(i,a),s].add(x);nc[i,a]+=1
 for x in sorted(S):
  if (s:=sig3(x)):targets[s[0].split('·')[0]].append((x,list(enumerate(ends(x))),s))
 hits=defaultdict(list)
 for rows in targets.values():
  for x,parts,s in rows:
   for k in parts:
    if y:=pool.get((k,s)):hits[x].append([*k,''.join(sorted(y)),nc[k]])
 rng=Random(733);null=[]
 for _ in range(999):
  cnt=0
  for rows in targets.values():
   alt=[s for _,_,s in rows];rng.shuffle(alt)
   cnt+=sum(any(len(pool.get((k,s),()))>=2 for k in parts) for (_,parts,_),s in zip(rows,alt))
  null.append(cnt)
 null.sort()
 return hits,[sum(map(len,targets.values())),sum(any(len(a[2])>=2 for a in b)for b in hits.values()),round(sum(null)/999,2),null[24],null[974],null[-1]]
sem,sh=semantics()
ph,null=phonetics()
def ordered():
 index=defaultdict(set)
 for x in valid:
  for k in combinations(leaves(x),2):index[k].add(x)
 out=defaultdict(list)
 for x in sorted(S):
  keys=set(combinations(leaves(x),2))
  for y in sorted({y for k in keys for y in index[k]}-{x}):
   f=check(x,y)
   omit={'同音','所屬不詳','掌中珠','流風音類','正齒音類','漢語','文海'}
   if not any(freq[t]<=8 for t in (cnkeys[x]&cnkeys[y])-omit):f&=~32
   if not f:continue
   k=min((k for k in keys if y in index[k]),key=lambda k:(len(index[k]),k))
   out[x].append([y,''.join(k),f,len(index[k])])
 return out
seq=ordered()
highseq={x for x,rows in seq.items() if any((f&19)==19 or (f&96)==96 for y,k,f,n in rows)}
if __name__=='__main__':
 print('标签',Counter(indexing(x)for x in S),Counter(k for x in S for k in tags(x)))
 print('义',len(sh))
 for a in sem:
  print(a[:8],len(a[8]),' '.join(x+eng(x)[:12] for x in a[8]))
 print('音',len(ph),null,'交',len(ph.keys()&sh.keys()))
 for x,b in ph.items():
  for i,a,ys,m in b:
   if len(ys)>1:print(x,IDS[x],eng(x)[:12],i,a,ys,m,sound(x)[0])
