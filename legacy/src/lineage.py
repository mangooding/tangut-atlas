"""保留全形、同音替换与候选起点。仅使用 Python 标准库。"""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations
import csv,json,gzip,re,hashlib
base=Path(__file__).resolve().parent
def load(name):
    return json.load(gzip.open(base/(name+'.json.gz')))
def multi():return defaultdict(list)
def fmt(x):return f'U+{ord(x):05X}'
IDS={r[1]:r[2] for r in csv.reader((base/'TangutIDS.txt').open(encoding='utf-8-sig'),delimiter='\t') if r}
sup={r['char']:r for r in load('sup')['characters'] if r['block']=='supplement'}
for x,r in sup.items():
    assert x not in IDS or IDS[x]==r['ids']
    IDS[x]=r['ids']
data={r[0]:r for r in load('entries')['rows']}
mapping=load('ids')['chars']
short={r[0]:r[1] for r in csv.reader((base/'xh.txt').open(encoding='utf-8-sig'),delimiter='\t') if len(r)>1}
W=multi()
for row in load('wenhai')['heads']:
    if row['char'] in IDS: W[row['char']].append(row)
R=multi()
for r in list(csv.reader((base/'rhyme.csv').open(encoding='utf-8-sig')))[1:]:
    if r[1] in IDS:R[r[1]].append(r)
def L(x):
    return sorted(set(r[1] for r in mapping.get(x,[]) if r[0]=='lfw')|set(r[6] for r in R[x] if re.fullmatch(r'L[0-9]{4}',r[6])))
def eng(x):
    return ' / '.join(short.get(i[1:],'') for i in L(x))
def reading(x):return data[x][7][1] if x in data else ''
def tong(x):
    if len(R[x])!=1:return ''
    r=R[x][0]
    if not (r[12] and r[13] in ['Ⅰ','Ⅱ','Ⅲ','Ⅳ','Ⅴ','Ⅵ','Ⅶ','Ⅷ','Ⅸ'] and r[14].isdecimal()):return ''
    return r[13]+'·'+r[14]
def where(x):return ', '.join(sorted(set(r[12] for r in R[x] if r[12])))
def pos(x):return ', '.join(r['pos'] for r in W[x])
def toneq(a,b):return bool(tong(a)) and tong(a)==tong(b)
def weq(a,b):
    return len(W[a])==len(W[b])==1 and W[a][0]['via'] and W[a][0]['via']==W[b][0]['via']
def linkv(x):
    return sorted({chr(int(r[3][2:],16)) for r in R[x] if r[3].startswith('U+') and r[3]!=fmt(x)})
var={x:linkv(x) for x in IDS if linkv(x)}
ops={c:2 for c in '⿰⿱⿺⿸⿵⿻'}
ops.update({'⿲':3,'⿳':3})
def parse(s):
    it=iter(s)
    def node():
        c=next(it)
        if c in ops:
            z=[]
            for _ in range(ops[c]):z.append(node()[0])
            return c+''.join(z),z
        if not 0x18800<=ord(c)<=0x18aff:raise ValueError
        return c,[]
    form,parts=node()
    if form!=s:raise ValueError
    return parts
trees={}
bad={}
for x,s in IDS.items():
    try:trees[x]=parse(s)
    except (ValueError,StopIteration):bad[x]='含未识别部件' if '？' in s else '运算符与项数不合'
def leaves(x):return ''.join(c for c in IDS[x] if c not in ops and c!='？')
N={x:len(leaves(x)) for x in trees}
idx=multi()
for x in trees:idx[IDS[x]].append(x)
dups={x for group in idx.values() if len(group)>1 for x in group}
from functools import lru_cache
@lru_cache(None)
def canonical(s):
    if len(s)==1:return s
    op={'⿲':'⿰','⿳':'⿱'}.get(s[0],s[0])
    out=[]
    for chunk in parse(s):
        item=canonical(chunk)
        if op in '⿰⿱' and item[0]==op:out.extend(item[1:])
        else:out.append(item)
    return (op,*out)
norm=multi()
for x in trees:norm[canonical(IDS[x])].append(x)
valid=set(trees)-set(var)-dups
loose=set(trees)
def extensions(x):
    s=IDS[x];t=trees[x]
    if len(t)==2:
        for i,c in enumerate(t):
            if len(c)==1:yield t[1-i],c,s[0],i,0
    if len(t)==3:
        for i in (0,2):
            c=t[i]
            if len(c)==1:
                keep=t[0:2] if i==2 else t[1:3]
                yield ('⿰' if s[0]=='⿲' else '⿱')+''.join(keep),c,s[0],i,1
def graph(allowed,expand=2):
    E={}
    for x in sorted(allowed):
        for source,part,op,i,t in extensions(x):
            if t and not expand:continue
            for y in idx.get(source,[]):
                if y in allowed:
                    assert N[y]+1==N[x]
                    E.setdefault((y,x),(part,op,i,t))
        if expand==2 and N[x]>1:
            op,*pieces=canonical(IDS[x])
            if op not in '⿰⿱':continue
            for i in (0,len(pieces)-1):
                if type(pieces[i])!=str:continue
                z=pieces[:i]+pieces[i+1:]
                key=z[0] if len(z)==1 else (op,*z)
                for y in norm.get(key,[]):
                    if y in allowed:
                        assert N[y]+1==N[x]
                        E.setdefault((y,x),(pieces[i],op,i,2))
    return E
def reverse_index(E):
    par,kids=multi(),multi()
    for a,b in sorted(E):
        par[b].append(a);kids[a].append(b)
    return par,kids
def reach(X,kids):
    q=list(X);acc=set(X)
    while q:
        x=q.pop()
        for y in kids.get(x,[]):
            if y not in acc:acc.add(y);q.append(y)
    return acc
def change(allowed):
    buckets=multi()
    for x in sorted(allowed):
        if not tong(x) or N[x]<2:continue
        for i,c in enumerate(IDS[x]):
            if c not in ops:
                buckets[(tong(x),IDS[x][:i]+'*'+IDS[x][i+1:])].append(x)
    return sorted({(x,y) for group in buckets.values() for x,y in combinations(group,2)})
def structure(x):
    return ''.join(c if c in ops else '.' for c in IDS[x])
def sc(x):return data[x][2] if x in data else sup[x]['strokes']
def counts(E,allowed):
    par,kids=reverse_index(E)
    A={a for a,b in E};B={b for a,b in E}
    ls=Counter()
    for x in allowed:
        ls[N[x]]+=1
    return [len(allowed),len(E),len(A),len(B),len(A-B),len(A&B),len(B-A),len(allowed-A-B),sum(len(v)>1 for v in par.values()),sum(toneq(a,b) for a,b in E)]
E=graph(valid)
par,kids=reverse_index(E)
swap=change(valid)
alt=multi()
for a,b in swap:alt[a].append(b);alt[b].append(a)
def nty(x):return sum(toneq(x,y) for y in kids[x])
def nwh(x):return sum(bool(weq(x,y)) for y in kids[x])
def signals(x):return [y for y in kids[x] if toneq(x,y)]
def label(x):return (x,eng(x),L(x),IDS[x],reading(x),tong(x),pos(x))
def candidates(g,allow,require_w=False):
    p,k=reverse_index(g)
    return {x for x in allow if not p[x] and sum(1 for y in k[x] if toneq(x,y)
             and (not require_w or weq(x,y)))>=2}
modes=[graph(valid,i) for i in range(3)]
rank=[candidates(g,valid) for g in modes]
both=[candidates(g,valid,True) for g in modes]
all3=set.intersection(*rank)
both3=set.intersection(*both)
two=[a+b+c for a,b in E for c in kids[b]]
twosound=[s for s in two if len({tong(x) for x in s})==1 and tong(s[0])]
def matched():
    pairs=[(a,b) for a,b in E if tong(a) and tong(b)]
    def binof(x):return (tong(x).split('·')[0],structure(x))
    groups=Counter(binof(x) for x in valid if tong(x))
    sub=Counter((binof(x),tong(x)) for x in valid if tong(x))
    return len(pairs),sum(toneq(a,b) for a,b in pairs),sum(
        sub[binof(b),tong(a)]/groups[binof(b)] for a,b in pairs)
if __name__=='__main__':
    print('candidate sets',list(map(len,rank)),len(all3),len(both3),''.join(sorted(both3)))
    print('paths',len(two),twosound,'matched',matched())
    print('total',len(IDS),'incomplete',len(bad),'var',len(var),'doubles',dups,'excluded overlaps',len(set(var)&(dups|set(bad))))
    for v in (loose,valid):
        for more in (0,1,2):print(len(v),more,counts(graph(v,more),v))
    print('layers',Counter(N[x] for x in valid));print('ty coverage',sum(bool(tong(x)) for x in valid),'swaps',len(swap),len(alt))
    print('singletons',sum(N[x]==1 for x in valid))
    for x in '𗢨𗘋𗘎𗘍𗜓𗢯𗎃𗎍𗗘𗤰𗎄𗹭𘉋𘑞':
        print(x,eng(x),'PAR',''.join(par[x]),'KIDS',len(kids[x]),'Ty',nty(x),'WH',nwh(x),'alt',''.join(alt[x]),'reach',len(reach(x,kids))-1)
    print('ty candidates')
    for x in sorted([x for x in valid if not par[x] and nty(x)],key=lambda x:(-nty(x),-nwh(x),-len(kids[x]),x))[:18]:
        print(x,eng(x),IDS[x],tong(x),len(kids[x]),nty(x),nwh(x),''.join(signals(x)))
