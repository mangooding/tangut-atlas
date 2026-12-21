"""Reproduce the 336-character study from local, pinned sources (Python 3.10+)."""
import argparse
import csv
import gzip
import io
import json
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from extend import VALID, B, A, DIR, PATCH, load_inputs, read, split
from extract import STOP

I = {r['字']: r for r in read('recheck')}
F = {x for x in I if I[x]['拼法数']==I[x]['词例拼法']=='0'}
H = F & A
S1, S2 = '𘠊𘡃','𘣘𘫿'
STOP2 = STOP - {'𗙏'}
FILE = {
    'rime_sets':'末段 韵 调 余音 同余音字 本批 重点组 同韵调字 全部可比字 可比数',
    'pending':'字 码位 构件序 韵表行 音形可检 试拟声母 可对读的少见共件 同末段余音例',
    'series':'首段 声母 有读字 字数 不同余音 不计调余音 未读字',
    'attested':'字 上字 下字 前段 后段 位置 音韵合 反用为下字',
    'trial':'字 上字 下字 前段 后段 上字所见 下字所见',
    'third':'字 分组 构件序 字书单元 双字词伴 同音参照 双来源途径 构件关系 分配记录数',
    'joins':'字 途径 前字 后字 前段 后段 定位 取法',
    'changes':'字 关系 对字 本序 对序 定位',
    'onsets':'字 首段 后段 读音 组别 韵调 初筛余音数 限后字声母 余音数 合实读 另见下字余音数 另见下字合实读 同声母下字余音数 同声母下字合实读',
    'lost':'字 所试后字 后字读音 韵调 他处被切字举例 字位 与所拟同声母举例',
    'position':'首段 检查 声母 可分 拟合 非QY可分 非QY拟合',
    'recut':'字 出处 上字 下字 上字合形 下字合形 同时合形',
    'collation':'组 字 书类 单元 保留声 有序相邻 层内项 层内命中 原排除表',
    'smallsets':'共件 见字数 字头 重点组 另组',
    'rime_relax':'字 前字 后字 前段 后段 目标读音 前读 后读 综合韵 调 另见上字 另见下字',
}
def inputs(base):
    Z,R,L,words=load_inputs(base)
    for x,(old,new) in PATCH.items():
        assert Z[x]==old
        Z[x]=new
    with (DIR.parent/'legacy'/'inputs.tsv').open(encoding='utf-8-sig') as f:
        manifest={r['name']:r['sha256'] for r in csv.DictReader(f,delimiter='\t')}
    E={}
    for i in range(32):
        name=f'tdo5-examples-{i:02x}.json.gz'
        data=(base/name).read_bytes()
        if sha256(data).hexdigest()!=manifest[name]: raise ValueError(name)
        E.update(json.loads(gzip.decompress(data)))
    assert len(E)==7819
    return Z,R,L,words,E

def assemble(base):
    Z,R,L,words,E=inputs(base)
    out={name:[] for name in FILE}
    def pair(x,donors):
        z=Z[x]
        for i in range(1,len(z)):
            h,k=z[:i],z[i:]
            for u in sorted(donors-{x}):
                if h not in Z[u]: continue
                for v in sorted(donors-{x,u}):
                    if k in Z[v]: yield u,v,h,k
    # All rows that mention x, including rows headed by someone else.
    positions=defaultdict(list)
    close=defaultdict(lambda:defaultdict(set))
    strata=defaultdict(list)
    rec=defaultdict(list)
    def add(x,method,p,loc,comment):
        rec[x].append((method,*p,loc,comment))
    for key,v in sorted(E.items()):
        s=v['text']
        book=v['work']
        for x in sorted(set(s)&F):
            for j,c in enumerate(s):
                if c==x:
                    for y in (set(s[max(0,j-1):j+2])&VALID)-STOP2-{x}:
                        close[x][y].add(book+' '+v['location'])
            if book not in ('同音','文海宝韵'): continue
            pool=(set(s)&VALID)-STOP2-{x}
            positions[x].append((pool,v['location']))
            g='难' if x in H else '余'
            strata[g,book,len(Z[x])].append((x,pool,key,s))
            for p in pair(x,pool):
                u,w=p[:2]
                label='顺邻' if u+w in s else '逆邻' if w+u in s else '分见'
                add(x,'字书',p,v['location'],label)
    for (g,book,_),rows in strata.items():
        for x,donors,key,s in rows:
            hit=sum(any(pair(x,d)) for y,d,j,t in rows)
            matches=list(pair(x,donors))
            out['collation'].append([g,x,book,key.removeprefix('text_'),int(bool(matches)),
                int(any(u+v in s for u,v,h,k in matches)),len(rows),hit,
                int(any('𗙏' not in (u,v) for u,v,h,k in matches))])
    index=defaultdict(list)
    near=defaultdict(set)
    for i,r in enumerate(words,1):
        s=r['word']
        if len(s)!=2 or s[0]==s[1] or not set(s)<=VALID:continue
        x,y=s
        index[x,y].append(i)
        near[x].add(y)
        near[y].add(x)
    def num(x,y):
        return ','.join(map(str,sorted(index[x,y]+index[y,x])))
    changes=defaultdict(list)
    def mark(x,rel,y,where):
        changes[x].append((rel,y,Z[x],Z[y],where))
    for x in sorted(F):
        for y in sorted(near[x]):
            z,t=Z[x],Z[y]
            if z!=t and sorted(z)==sorted(t):
                mark(x,'移位',y,num(x,y))
            elif len(z)==len(t) and sum(c!=d for c,d in zip(z,t))==1:
                mark(x,'换一件',y,num(x,y))
            elif len(z)<len(t) and z in t:
                mark(x,'见于长字',y,num(x,y))
            elif len(z)>len(t) and t in z:
                mark(x,'内含短字',y,num(x,y))
            for other in sorted(near[y]-{x}):
                aligned=(index[x,y] and index[other,y]) or (index[y,x] and index[y,other])
                for p in pair(x,{y,other}):
                    add(x,'联词',p,num(x,y)+' / '+num(y,other),'同位' if aligned else '异位')
        # Reserve the mixed route for pairs that require both sources.
        dictionary=set().union(*(p for p,l in positions[x]))
        for p in pair(x,dictionary|near[x]):
            if set(p[:2])<=dictionary or set(p[:2])<=near[x]:continue
            u,=(set(p[:2])&near[x])
            v,=(set(p[:2])&dictionary)
            for donors,loc in positions[x]:
                if v in donors:add(x,'词与字书',p,num(x,u)+' / '+loc,'词伴'+u)
        peers=set(I[x]['二表同音参照']+I[x]['三表同音参照'])
        for p in pair(x,peers|set(close[x])):
            for u,v in (p[:2],p[1::-1]):
                if u in peers and v in close[x]:
                    add(x,'音与邻字',p,' / '.join(sorted(close[x][v])),'同音'+u)
    # Same inventory, donor exclusions and segmentation as v1.1.
    Q={x for x in VALID if any(r[21]=='QY' for r in R[x])}
    P={x:split(L.get(x,'')) for x in VALID}
    rh={}
    for x in VALID:
        a={(r[22],r[23]) for r in R[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(a)==1 and P[x][1] and P[x][1][-1]==next(iter(a))[1]:
            rh[x]=next(iter(a))
    bank=set(rh)-Q-B
    assert len(bank)==5324
    up,down=defaultdict(set),defaultdict(set)
    listed=defaultdict(set)
    for x in sorted(VALID):
        for r in R[x]:
            for n in (27,35,37):
                u,v=r[n:n+2]
                if u in VALID and v in VALID:
                    loc=r[21] if n==27 else r[33]+('甲' if n==35 else '乙')
                    up[u].add((x,loc))
                    down[v].add((x,loc))
                    listed[x].add((loc,u,v))
    bucket=defaultdict(list)
    for y in sorted(VALID):
        if len(Z[y])>=2:bucket[Z[y][:2]].append(y)
    for h,all_chars in sorted(bucket.items()):
        ys=[y for y in all_chars if P[y][0]]
        tones={P[y][1] for y in ys}
        if len(ys)>=4 and len({P[y][0] for y in ys})==1 and len(tones)>1:
            out['series'].append([h,P[ys[0]][0],''.join(ys),len(ys),len(tones),
                                  len({r[:-1] for r in tones}),''.join(y for y in all_chars if y not in ys)])
    # Require a non-empty remainder on the left. Keep competing pronunciations.
    tails=defaultdict(set)
    for y in rh:
        for i in range(1,len(Z[y])-1):
            tails[Z[y][i:]].add(y)
    for tail,ys in sorted(tails.items()):
        if not ys&F:continue
        for rt,t in sorted({(rh[x],P[x][1]) for x in ys&F}):
            eq={x for x in ys if rh[x]==rt}
            a={x for x in eq if P[x][1]==t}
            if len({P[x][0] for x in a})<2:continue
            out['rime_sets'].append([tail,*rt,t,*(''.join(sorted(g)) for g in (a,a&F,a&H,eq,ys)),len(ys)])
    triples=defaultdict(list)
    for x in sorted(listed):
        for loc,u,v in sorted(listed[x]):
            if len({x,u,v})==3:triples[x,u,v].append(loc)
    assert len(triples)==4755
    for (x,u,v),labels in triples.items():
        for i in range(1,len(Z[x])):
            h,k=Z[x][:i],Z[x][i:]
            if Z[u].startswith(h) and k in Z[v]:
                agreed=({x,u,v}<=rh.keys() and P[x][0]==P[u][0]
                         and P[x][1]==P[v][1] and rh[x]==rh[v])
                back=any(y==v for y,loc in down[x])
                out['attested'].append([x,u,v,h,k,','.join(labels),int(agreed),int(back)])
    # Sensitivity to blocking every residual donor. Only test QY graphs without a
    # previous strict match. Require independent recorded fanqie for both donors.
    strict={r['字'] for r in read('sound_pairs')}
    trial_chars=(Q & set(rh))-strict
    assert len(trial_chars)==15 and len(set(rh)-Q)==5630
    for x in sorted(trial_chars):
        for i in range(1,len(Z[x])):
            h,k=Z[x][:i],Z[x][i:]
            def external(y):
                return [loc for loc,a,b in sorted(listed[y]) if x not in (a,b)]
            pool=sorted(set(rh)-Q)
            us=[u for u in pool if Z[u].startswith(h) and P[u][0]==P[x][0] and P[u][1]!=P[x][1]]
            vs=[v for v in pool if k in Z[v] and P[v][0]!=P[x][0] and P[v][1]==P[x][1] and rh[v]==rh[x]]
            for u in us:
                for v in vs:
                    if external(u) and external(v):
                        out['trial'].append([x,u,v,h,k,external(u)[0],external(v)[0]])
                        if x in F:
                            add(x,'同批参照',(u,v,h,k),external(u)[0]+' / '+external(v)[0],'供字有本条反切')
    for x in sorted(F & set(rh)):
        z=Z[x]
        for y in sorted(bank):
            if P[x]!=P[y] or rh[x]!=rh[y]: continue
            if len(z)==len(Z[y])+1 and z.startswith(Z[y]):
                mark(x,'同音添末',y,L[y])
            if len(z)==len(Z[y]) and sum(c!=d for c,d in zip(z,Z[y]))==1:
                mark(x,'同音换一件',y,L[y])
        if x not in Q:continue
        for j in range(1,len(z)):
            h,k=z[:j],z[j:]
            us=[u for u in sorted(bank) if Z[u].startswith(h) and P[u][0]==P[x][0] and P[u][1]!=P[x][1]]
            vs=[v for v in sorted(bank) if k in Z[v] and P[v][0]!=P[x][0] and rh[v]==rh[x]]
            for u in us:
                for v in vs:
                    assert P[v][1]!=P[x][1]
                    out['rime_relax'].append([x,u,v,h,k,L[x],L[u],L[v],*rh[x],len(up[u]),len(down[v])])
                    add(x,'放宽余音',(u,v,h,k),'综合韵 '+rh[x][0]+' 调 '+rh[x][1],'余音不全同')
    for x in sorted(F):
        methods=sorted(set(p[0] for p in rec[x]))
        rel=sorted(set(p[0] for p in changes[x]))
        out['third'].append([x,'难' if x in H else '余',Z[x],len(positions[x]),len(near[x]),
            len(I[x]['二表同音参照']+I[x]['三表同音参照']),'、'.join(methods),'、'.join(rel),len(set(rec[x]))])
        out['joins'].extend([x,*p] for p in sorted(set(rec[x])))
        out['changes'].extend([x,*p] for p in sorted(set(changes[x])))
    # In the first family ś is an exploratory condition learned from nine matches.
    # Avoid feeding the test character's own reading or its fanqie into retrieval.
    for start,onset in ((S1,'tś'),(S2,'t'),('𘡊𘢉','kh')):
        family={x for x in VALID if Z[x].startswith(start)}
        for sel,slot in ((start[0],0),(start[1],1),(start,0)):
            a={x for x in VALID if Z[x][slot:].startswith(sel) and P[x][0]}
            b={x for x in a if P[x][0]==onset}
            out['position'].append([start,sel,onset,len(a),len(b),len(a-Q),len(b-Q)])
        if start not in (S1,S2):continue
        for x in sorted(family):
            tail=Z[x][2:]
            group='未收' if x not in rh else 'QY' if x in Q else '其余'
            pool={v for v in bank-{x} if tail and tail in Z[v] and P[v][0]!=onset}
            sub={v for v in pool if start==S2 or P[v][0]=='ś'}
            seen={v for v in sub if any(y!=x for y,loc in down[v])}
            same_initial={v for v in seen if any(y!=x and P[y][0]==onset for y,loc in down[v])}
            def endings(vs):
                return {(P[v][1],rh[v]) for v in vs}
            def ok(vs):
                return int((P[x][1],rh[x]) in endings(vs)) if x in rh else ''
            out['onsets'].append([x,start,tail,L.get(x,''),group,'/'.join(rh.get(x,())),
                    len(endings(pool)),'ś' if start==S1 else '异于t',len(endings(sub)),ok(sub),
                    len(endings(seen)),ok(seen),len(endings(same_initial)),ok(same_initial)])
            if x not in rh:
                for v in sorted(sub):
                    used=sorted(down[v])
                    same=[(y,m) for y,m in used if P[y][0]==onset]
                    y,m=(same or used or [('','')])[0]
                    out['lost'].append([x,v,L[v],'/'.join(rh[v]),y,m,same[0][0] if same else ''])
            for loc,u,v in sorted(listed[x]):
                for_first=Z[u].startswith(start)
                for_last=bool(tail) and tail in Z[v]
                out['recut'].append([x,loc,u,v,int(for_first),int(for_last),int(for_first and for_last)])
    for x in ('𘏋','𗒮','𘊾'):
        for loc,u,v in sorted(listed[x]):
            i=2 if x=='𗒮' else 1
            left=Z[u].startswith(Z[x][:i])
            right=Z[x][i:] in Z[v]
            out['recut'].append([x,loc,u,v,int(left),int(right),int(left and right)])
    # Exhaustive register of small component families touched by the residual sample.
    members=defaultdict(set)
    for x,z in Z.items():
        for i in range(len(z)):
            for j in range(i+1,len(z)+1):
                members[z[i:j]].add(x)
    for h,xs in sorted(members.items()):
        if len(xs)<=5 and xs&F and (len(xs)>=2 or len(h)==1):
            out['smallsets'].append([h,len(xs),''.join(sorted(xs)),len(xs&H),len(xs&(F-H))])
    for x,g,z,n,m,o,j,c,_ in out['third']:
        if g=='难' and not any((n,m,o,j,c)):
            rare='、'.join(h for h,count,chars,*_ in out['smallsets'] if x in chars and count>1)
            end='、'.join(s[4] for s in out['rime_sets'] if x in s[4])
            out['pending'].append([x,f'U+{ord(x):05X}',z,I[x]['韵表行'],I[x]['音形可检'],I[x]['试拟声母'],rare,end])
    return out

def verify():
    assert len(F)==336 and len(H)==142
    summary={r['字']:r for r in read('third')}
    assert summary.keys()==F
    j=defaultdict(set)
    c=defaultdict(set)
    for r in read('joins'):
        x=r['字']
        assert r['前段']+r['后段']==summary[x]['构件序']
        assert len({x,r['前字'],r['后字']})==3
        j[x].add(r['途径'])
    for r in read('changes'):
        x=r['字']
        assert summary[x]['构件序']==r['本序']
        if r['关系']=='移位':assert sorted(r['本序'])==sorted(r['对序'])
        if '换一件' in r['关系']:
            assert len(r['本序'])==len(r['对序']) and sum(a!=b for a,b in zip(r['本序'],r['对序']))==1
        c[x].add(r['关系'])
    for x,r in summary.items():
        assert r['双来源途径']=='、'.join(sorted(j.get(x,set())))
        assert r['构件关系']=='、'.join(sorted(c.get(x,set())))
        assert (r['分组']=='难')==(x in H)
    for sample in (H,F-H,F):
        print(len(sample),'双来源、另见构件关系、其余',len(set(j)&sample),len((set(c)-set(j))&sample),len(sample-j.keys()-c.keys()))
        print(Counter(t for x in set(j)&sample for t in j[x]),Counter(t for x in set(c)&sample for t in c[x]))
    missing={x for x in H if all(summary[x][k]=='0' for k in ('字书单元','双字词伴','同音参照'))}
    assert len(missing)==49 and missing & (set(j)|set(c))==set('𗊤𗊳𗷊𘍜')
    pending=read('pending')
    assert len(pending)==45 and {r['字'] for r in pending}==missing-set(c)-set(j)
    assert sum(not r['韵表行'] for r in pending)==26 and sum(r['音形可检']=='1' for r in pending)==8
    notes=read('judgments')
    assert {r['字'] for r in notes}==set(j) and len(notes)==len(j)==32
    assert len(set(c)-set(j))==36 and len(set(j)&H)==12 and len((set(c)-set(j))&H)==10
    assert all(len(r['全部可比字'])==int(r['可比数']) and set(r['同余音字'])<=set(r['同韵调字'])<=set(r['全部可比字']) for r in read('rime_sets'))
    print('同末异声母且余音合，重点组', ''.join(sorted(set(''.join(r['重点组'] for r in read('rime_sets'))))))
    vec=read('collation')
    for book in ('同音','文海宝韵','合计'):
        cases=[r for r in vec if book=='合计' or r['书类']==book]
        expected=sum(Fraction(int(r['层内命中']),int(r['层内项'])) for r in cases)
        print(book,'字与条、原排除、放回、顺邻、均数',len(cases),sum(int(r['原排除表'])for r in cases),
              sum(int(r['保留声'])for r in cases),sum(int(r['有序相邻'])for r in cases),round(float(expected),3))
    assert {r['字'] for r in vec if r['保留声']=='1'}=={x for x in j if '字书'in j[x]}
    for head in (S1,S2):
        rows=[r for r in read('onsets') if r['首段']==head]
        q=[r for r in rows if r['组别']=='QY']
        if head==S1:assert not any(r['同声母下字合实读']=='1' for r in q)
        print(head,len(rows),len(q),'余音命中、单解命中、下字复见命中',sum(int(r['合实读']) for r in q),
            sum(r['余音数']==r['合实读']=='1' for r in q),sum(int(r['另见下字合实读']) for r in q))
    rows=read('attested')
    long=[r for r in rows if len(r['前段'])>=2]
    assert len(long)==5 and len(read('series'))==6
    assert {r['字'] for r in long if r['音韵合']==r['反用为下字']=='1'}==set('𗷈𗒮')
    assert [(r['字'],r['上字'],r['下字'])for r in read('trial')]==[('𘍜','𘍚','𗪭')]
    print('传本能合的分界',len(rows),'异组数',len({(r['字'],r['上字'],r['下字'])for r in rows}))
    print('复核通过')

def main():
    if not __debug__:raise RuntimeError('请关闭 -O。')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path)
    ap.add_argument('--write',action='store_true')
    args=ap.parse_args()
    if args.write and not args.inputs:ap.error('specify --inputs')
    if args.inputs:
        for name,rows in assemble(args.inputs).items():
            path=DIR/(name+'.tsv')
            buf=io.StringIO()
            writer=csv.writer(buf,delimiter='\t',lineterminator='\n')
            writer.writerow(FILE[name].split())
            writer.writerows(rows)
            if args.write:path.write_text(buf.getvalue(),encoding='utf8',newline='\n')
            if path.read_text('utf8')!=buf.getvalue():raise ValueError('Mismatch '+name)
    verify()
if __name__=='__main__':
    main()
