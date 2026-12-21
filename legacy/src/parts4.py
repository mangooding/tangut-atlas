"""保留 733 字版的 510 字划分。禁止同批字互相作统计对照。"""
from bookwork import *
from math import comb
F={x for x in S if level(x)==5}
rest=valid-F
def rr(z):
    if not sound(z):return
    s=unicodedata.normalize('NFD',sound(z)[0])
    if '(' in s:return
    m=re.search('[aeiouəɨ]',s)
    if not m:return
    return tuple(unicodedata.normalize('NFC',v)for v in (s[:m.start()],s[m.start():]))
def prob(N,M,n,k):
    return sum(comb(M,j)*comb(N-M,n-j)for j in range(k,min(n,M)+1)if 0<=n-j<=N-M)/comb(N,n)
def shared():
    # 以训诂和拟音合看，移位不作历时解释
    a=defaultdict(set);b=defaultdict(set);h=defaultdict(set);out=defaultdict(list)
    for y in rest:
        for t in set(leaves(y)):
            a[t].add(y)
            if sig3(y):b[t,sig3(y)].add(y)
            if sound(y):h[t,sound(y)].add(y)
    for x in sorted(F-{'𘈍','𗭰'}):
        for t in sorted(set(leaves(x))):
            near=sorted(h[t,sound(x)])
            same=sorted(b[t,sig3(x)])
            meaning=sorted(y for y in a[t] if (check(x,y)&96)==96 and gloss(x) and gloss(y) and any(freq[k]<=8 for k in (cnkeys[x]&cnkeys[y])-{'不識','所屬不詳','同音'}))
            if same or meaning or near and len(a[t])<=85:out[x].append([t,len(a[t]),''.join(same),''.join(meaning),''.join(near)])
    return out
def split():
    # 比较首件和声母、末件和韵调。取拟音第一个元音为界。阈值用于筛选，非推断显著性。
    z={x:rr(x) for x in valid if rr(x)}
    res=defaultdict(list);strong=[]
    for i in range(2):
        pool={x:z[x][i]for x in z if x in rest}
        nt=Counter(pool.values());tot=len(pool);tab=defaultdict(set);t0=Counter()
        for y,s in pool.items():
            k=ends(y)[i];tab[k,s].add(y);t0[k]+=1
        keep={}
        for (k,s),ys in sorted(tab.items()):
            n=t0[k];d=len(ys);m=nt[s]
            if not s or d<3 or d*tot<4*m*n:continue
            p=prob(tot,m,n,d)
            if p>.005:continue
            keep[k,s]=[i,k,s,''.join(sorted(ys)),n,m,tot,float('%.3g'%p)]
        targets=sorted(z.keys()&F);w=[z[x][i] for x in targets];ps=[ends(x)[i]for x in targets]
        for x,k,s in zip(targets,ps,w):
            if (k,s)in keep:res[x].append(keep[k,s])
        # 保持每字首末件；乱序检验只针对该批字的单项预测。
        r=Random(510+i);obs=sum((k,s)in keep for k,s in zip(ps,w));null=[]
        for _ in range(999):
            r.shuffle(w);null.append(sum((k,s)in keep for k,s in zip(ps,w)))
        null.sort()
        strong.append([len(targets),obs,round(sum(null)/999,1),null[24],null[974],len(keep)])
    return res,strong
def family():
    fam=[];ph=defaultdict(list)
    for g,z,k,rg in fields:
        theme={x for x in valid if re.search(rg,gloss(x))}
        group={x for x in valid if k in leaves(x) and indexing(x)=='可检'}
        den={x for x in rest if indexing(x)=='可检'}
        kids=sorted(F&group&theme)
        for x in kids:ph[x].append([z,k,g])
        fam.append([z,k,g,len(den&group&theme),len(den&group),len(den&theme),len(den),''.join(kids)])
    return fam,ph
by4=shared()
phon4,null4=split()
groups4,sem4=family()
if __name__=='__main__':
 print('shared',len(by4),'split',len(phon4),null4)
 for x,a in by4.items():
    for t,n,b,m,h in a:
        if b or m:print(x,eng(x)[:9],t,n,b,m)
 for x,a in phon4.items():
    print(x,' '.join(k+s+str(len(ys))+'/'+str(n)+ys[:4]for i,k,s,ys,n,*_ in a))
 print(groups4[-4:])
