"""图号沿用贻安堂本 IIIF manifest。一格保留两种文本和两种注音。"""
from folio import *
import re
from collections import defaultdict,Counter
from bookwork import palm,cnkeys,cc,valid,eng,S,level
F={x for x in S if level(x)==5}
cells={}
for line in (root/'key4.txt').read_text(encoding='utf8').splitlines():
    n,lines=line.split(' ',1);n=int(n)
    if n==29:lines=lines.replace('斧菱/亭弱 襪襠/李浪 裙衫/李浪','襖襴/亭弱 褐衫/李浪').replace('鈍劍','脫劍')
    if n==41:lines=lines.replace(' □|合時',' _/名托勤|合時')
    assert len(lines.split('|'))==6
    for c,words in enumerate(lines.split('|'),1):
        for i,w in enumerate(words.split(),1):
            g,_,h=w.partition('/')
            if g=='_' and not h:continue
            cells[n,c,i]=dict(n=n,c=c,i=i,h=h,g=g.strip('_'),w='',s='',src='',m='',a='')
for n,l,gl,xx in palm:
    c='右中左'.index(l[2])+1+(3 if l[0]=='左' else 0);i='一二三四五'.index(l[-1])+1
    d=cells[n,c,i];d['w']=xx+('□' if '首字' in gl else '');d['src']='旧谱试读'
for name in ('c40b1','c40b2','c41b1','c41b2','c41b3'):
    for l in (root/(name+'.tsv')).read_text(encoding='utf8').splitlines():
        if not l[:1].isdigit():continue
        z=l.split('\t');n,i,j=map(int,z[:3]);c=(j-1)//4+1
        d=cells[n,c,i]
        role={'transcription':'h','gloss':'g','tangut':'w','spelling':'s'}[z[3]]
        v=z[4] if role in 'hg' else ''.join(chr(int(t,16)) for t in re.findall(r'U\+([1-9A-F][0-9A-F]{4})',z[5]))
        if (n,i,role)==(40,2,'s'):v=[v+'□',v[0]+'□'+v[1:],v+'□□□'][c-1]
        if (n,i,c,role)==(41,1,5,'s'):v+='□'
        d[role]=v;d['src']=name
for k,s in {(40,4,2):'勒喜勒麻',(40,5,2):'骨割托骨',(40,6,2):'番精為喂',(40,1,3):'沒貴',(40,2,3):'浪坦謀皮',(40,3,3):'桑耿囉乙',(40,4,3):'午頓貴魯',(40,5,3):'精截泥',(40,6,3):'桑'}.items():cells[k]['h']=s
for i,(g,h) in enumerate([('合時掌中珠','精謀巴悟溺'),('天','沒')],1):cells[7,i,1]=dict(n=7,c=i,i=1,g=g,h=h,w='',s='',src='',m='',a='')
for i,(g,h) in enumerate([('天體上','沒各普'),('天相中','沒盈悟'),('天變下','沒勿名')],1):cells[7,3,i]=dict(n=7,c=3,i=i,g=g,h=h,w='',s='',src='',m='',a='')
# 图 7 左叶移到第 4–6 栏
for k in list(cells):
    if k[0]==7:
        d=cells.pop(k);d['c']+=3;cells[7,d['c'],d['i']]=d
edge={5:[10,149,302,454,607,750],3:[7,244,523,750],4:[10,146,307,535,750],1:[8,750],2:[8,151,304]}
alt={(9,1):edge[5][:4],(11,6):edge[5][:4],(15,4):[12,146,331,408,542,745],(15,6):[13,150,300,552,745],(20,1):[13,153,305,459,604,677,744],(20,2):[13,125,220,315,461,607,745],(20,3):[13,152,315,389,527,637,745],(21,1):[13,96,165,235,311,383,473,603,745],(21,4):[13,154,308,465,617,683,745],(22,3):[13,76,209,358,505,641,745],(25,4):[13,239,460,598,745],(27,3):[13,127,262,417,576,678,744],(29,4):[13,154,230,335,477,616,745],(31,1):[13,85,163,330,520,744],(32,3):[13,161,330,527,746],(32,6):[13,161,330,527,746],(36,6):[13,238,465,605,744],(37,4):[13,211,383,557,745],(38,2):[13,204,387,552,744],(38,3):[13,105,242,393,542,658,746],(38,4):[13,121,314,530,744]}
alt[20,2]=[10,103,155,225,332,464,605,748]
alt[20,3]=[10,150,288,361,460,604,748]
def generate():
    samples=[]
    for n in range(7,42):
        a=original(n);two=bounds(a,n)
        v=np.convolve((a[452:1510]<138).sum(0),np.ones(5),'same')
        for c in range(1,7):
            keys=[k for k in cells if k[:2]==(n,c)]
            if not keys:continue
            j=2-(c-1)%3;xs=two[int(c<=3)]
            l,r=map(int,xs[j:j+2]);width=r-l
            cnt=max(k[2]for k in keys);e=alt.get((n,c),edge.get(cnt))
            for k in keys:
                d=cells[k];i=k[2]
                y,b=[round((282+z)*2150/1440)for z in e[i-1:i+1]]
                if n==30 and c==4:l=int(xs[0])
                if n==9 and c==5:r=int(xs[3])
                d['box']=[l,y,r-l,b-y]
            if cnt==1 and (n,c) not in [(7,4),(7,5),(8,1),(8,3)]:continue
            for slot,kind in [(2,'m'),(0,'a')]:
                mid=l+width*(slot+.5)/4
                left=round(mid-width/8);right=round(mid+width/8)
                if slot==0:left+=5
                else:left+=int((v[left-11:left+13]).argmin())-11
                right+=int(v[right-11:right+13].argmin())-11
                if not 40<=right-left<=74:left=round(mid-27);right=left+55
                cuts=[]
                block(a,[left,442,right,1532],[n,c,kind],cuts)
                for meta,t in cuts:
                    cen=meta[4]+meta[6]/2
                    for k in keys:
                        d=cells[k];_,y,_,h=d['box']
                        if y<=cen<y+h:
                            samples.append((k,kind,t,meta));break
    X=np.stack([t for k,f,t,m in samples]);T=np.load(root/'templates.npy')
    score=np.maximum(X@T[0].T,X@T[1].T)
    np.save(root/'query4.npy',X)
    (root/'cut4.json').write_text(json.dumps([[k,f,m] for k,f,t,m in samples],ensure_ascii=False),encoding='utf8')
    by=defaultdict(list)
    for x in valid:
        if not 0x17000<=ord(x)<0x187f8:continue
        for h in set(''.join(cnkeys[x])):by[h].append(ord(x)-0x17000)
    cand=[];bench=[];hit=[];dups=[]
    for (k,f,t,meta),sc in zip(samples,score):
        d=cells[k];gl=d['g'];ix=len(d[f]);v=int(sc.argmax())
        # 取词义作弱提示，只给处于前 50 的字加权。注音栏绝不用词义重排。
        best=v; rel=False; test=[q for h in gl for q in by[h]] if f=='m' else []
        if test:
            u=max(test,key=sc.__getitem__);rank=int(np.count_nonzero(sc>sc[u]))
            if rank<50 and sc[u]>sc[v]-.125:
                best=u;rel=True
                x=chr(u+0x17000)
                cand.append([*k,ix,x,rank,round(float(sc[u]),3),gl,eng(x)[:18]])
        x=chr(best+0x17000)
        d[f]+=x if sc[best]>.54 else '□'
        if f=='m' and d['src']=='旧谱试读' and ix<len(d['w']) and d['w'][ix]!='□':
            bench.append((d['w'][ix],x,chr(v+0x17000)))
    print(len(cells),len(samples),len(cand),'test',len(bench),sum(x==y for x,y,z in bench),sum(x==z for x,y,z in bench))
    print('510',[(r[:5],r[-2:])for r in cand if r[4]in F])
    for name,obj in [('grid4',[cells[k]for k in sorted(cells)]),('cand4',cand)]:
        (root/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':generate()
