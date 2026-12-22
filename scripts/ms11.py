"""Position index of five British Library fragments. No diplomatic edition or dating implied."""
import argparse
from itertools import combinations
from loss11 import U,R,T,strings,chars,read,check
from pathlib import Path
from collections import Counter,defaultdict
from html import unescape
from hashlib import sha256
import re

DIGESTS={
    '1842':'d1e851bf60015dfd1cb52944f55660f6e2db8562c2137f12863c9a33b5d7bf8c',
    '3495':'842d51d708b1e598f6232d70ffcb8d06d587b107fd1196f4d014a891517e69d5',
    '3909':'427dbe806f5b1bf6645bb77e4e1162aeed4d699818440833c43d916685652ca6',
    '3910':'cd894ffb09e0bf6d29fcc765cbf3b7b57afda7be4c3194d51221e07b87ae26be',
    '3911':'a19e7ddc3800b19bc4723a18eccd040d074d8e346404194ba48915cd1a64b1a8',
    'C':'1e0343ed7ebae1292b9ad74a29162f07d6da74a1a32c3f374f045a5f9d0a20ff'
}
# Four legible characters of the final line, West F027. Do not infer the owner's personal name.
END='𗩍𗇋𘚿𗌰'

def tables(path):
 for n in ['1842','3495','3909','3910','3911','C']:
    f=path/('ms11_'+('CursiveExamples' if n=='C' else 'Or_12380_'+n)+'.html')
    raw=f.read_bytes()
    s=raw.decode('utf-8-sig')
    rows=[]
    for tr in re.findall(r'<tr\b.*?</tr>',s,re.S):
        c=[unescape(re.sub('<[^>]+>','',a)).strip()for a in re.findall(r'<td[^>]*>(.*?)</td>',tr,re.S)]
        if not c:continue
        if n=='C':
            rows.append((c[0],c[1],str(tr.count('<img')),'',''))
        else:
            j=2 if n in ('1842','3495') else 1
            rows.append((c[0],c[j],c[j+1],c[-3],c[-1]))
    yield n,sha256(raw).hexdigest(),rows

def run(path,save):
    z=strings(path)
    old={t['字']:t['首见组']for t in read('early10')}
    face=defaultdict(int)
    refs=defaultdict(list)
    gloss=defaultdict(set)
    compare=[]
    detail=[]
    seen=set()
    totals=[]
    for n,h,rr in tables(path):
        assert DIGESTS[n]==h,(n,h)
        if n=='C':
            for i,x,num,_,_ in rr:
                assert int(i,16)==ord(x)
                face[x]=int(num)
            continue
        a=set()
        for i,x,num,t,fn in rr:
            if x not in U: continue
            refs[x].append(n+'·'+i)
            a.add(x)
            if t and '?' not in t:gloss[x].add(t)
            if x in R:detail.append((x,n,i,num,t,int(bool(fn)),old[x]))
        totals.append([n,len(rr),sum(x in U for i,x,*_ in rr),len(a),len(a&R),len(a&T.keys()),sum(x in R for i,x,*_ in rr),chars(a&R)])
        seen|=a
    assert sum(len(v) for v in refs.values())==473 and not seen&T.keys()
    check('ms11_counts','馆号 表列位 入谱位 不同字 入344 入117 属344字次 所见起字',totals,save)
    check('ms11_root','字 馆号 位 李号 校录拉丁字母 另有注 先前见组',detail,save)
    loc=[]
    for x in sorted(seen|set(END)|set(face)):
        loc.append((x,z[x],old[x],int(x in R),' '.join(refs.get(x,())),face.get(x,''),END.index(x)+1 if x in END else ''))
    check('ms11','字 构件序 先前见组 原无式 英藏位置 草体图数 F027尾行位',loc,save)
    assert len(face)==108 and len(refs)==len(seen)
    for a,b in combinations(sorted(seen),2):
        if len(z[a])>len(z[b]):a,b=b,a
        if len(z[a])==1 and z[a] in z[b] and len(z[b])>1:
            have=bool(gloss[a] and gloss[b])
            compare.append((a,b,z[a],z[b],int(a in R),int(b in R),'相交' if gloss[a]&gloss[b] else '不交' if have else '缺',int(bool(set(r[:4]for r in refs[a])&set(r[:4]for r in refs[b])))))
    check('ms11_compare','单件字 含件字 前形 后形 前入344 后入344 注音字串 同一馆号',compare,save)
    print('BL',len(seen),len(detail),len(seen&R),len(seen&T.keys()),'new',chars(x for x in seen&R if not old[x]),'C',len(face),len(set(face)&R),'both',chars(R&seen&set(face)))
    print('pairs',Counter(t[-2]for t in compare),'both344',[(t[0],t[1],t[-2])for t in compare if t[4] and t[5]])
    print('owner',[(x,x in R,old[x])for x in END], 'index total',len(loc))

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    a=ap.parse_args()
    run(a.inputs,a.write)
