"""Join v1.6 evidence without counting alternatives twice. Python 3.10+."""
import argparse
import csv
import gzip
import json
from itertools import combinations
from collections import Counter, defaultdict
from pathlib import Path
from extend import DIR, VALID, read, split
from revisit import inputs
from pearl import collate, write

prior={r['字']:r for r in read('sixth') if not r['取件途径']}
A=set(prior)
few={r['字']:r for r in read('few_notes')}
hits=defaultdict(list)
for r in read('palm_hits'):
    hits[r['字']].append(r['位号']+r['栏'])
assert len(A)==239 and len(hits)==12 and set(few)=={x for x in A if prior[x]['分组']=='少'}


def check(name,head,rows,save):
    if save:
        write(DIR/(name+'.tsv'),head,rows)
    assert [list(r.values()) for r in read(name)] == [list(map(str,r))for r in rows],name


def sources(path,save):
    Z,R,L,words,_=inputs(path)
    G=json.load(gzip.open(path/'entries.json.gz'))
    second={a[0]:a[7][1].replace('ˑ','ꞏ') for a in G['rows']}
    P={x:split(L.get(x,'')) for x in VALID}
    Q={x:split(second.get(x,'')) for x in VALID}
    rh={}
    for x in sorted(VALID):
        a={(r[22],r[23]) for r in R[x] if r[22].isdecimal() and r[23] in ('1','2')}
        if len(a)==1:
            rh[x]=next(iter(a))
    both={x for x in rh if all(m[x][0] and m[x][1][-1]==rh[x][1] for m in (P,Q))}
    assert len(both)==5583 and len(A&both)==191
    main,wb,*_=collate(path)
    rows=[]
    for kind,pool in [('正文',main),('俄影',wb)]:
        test=[(r[0],r[4],r[5]) for r in pool if r[3]==kind and len(r[4])==len(r[5])>=2
              and set(r[5])<=Z.keys() and not set(r[4])&set('□〔〕／')]
        print(kind,'等长',len(test))
        for (k,h,w),(j,t,u) in combinations(test,2):
            if h!=t or w==u:
                continue
            v=[(x,y) for x,y in zip(w,u) if x!=y]
            if len(v)!=1:
                continue
            x,y=v[0]
            def shared(a,b):
                return max((a[:i]for i in range(1,min(len(a),len(b))+1)if a[:i]==b[:i]),key=len,default='')
            rows.append([kind,k,j,x,y,Z[x],Z[y],shared(Z[x],Z[y]),shared(Z[x][::-1],Z[y][::-1])[::-1],
                         L.get(x,''),L.get(y,''),'/'.join(rh.get(x,())),'/'.join(rh.get(y,()))])
    assert [r[3:5] for r in rows if max(map(len,r[7:9]))>1]==[['𗊰','𘀥']]
    check('palm_pairs','部位 甲位 乙位 甲 乙 甲序 乙序 同首 同末 甲音 乙音 甲韵调 乙韵调',rows,save)
    # Remove one interior component, with no reordering, from a putative sound source.
    # Index all options before testing the actual (Li) final, rhyme and tone.
    deletions=defaultdict(list)
    for y in sorted(both):
        for j in range(1,len(Z[y])-1):
            deletions[Z[y][:j]+Z[y][j+1:]].append((y,j))
    result=[]
    for x in sorted(A&both):
        z=Z[x]
        for i in range(1,len(z)):
            for side,s,new in [('前',z[:i],z[i:]),('后',z[i:],z[:i])]:
                for y,j in deletions[s]:
                    if x!=y and rh[x]==rh[y] and P[x][1]==P[y][1] and P[x][0]!=P[y][0]:
                        result.append([x,z,side,new,y,Z[y],j+1,Z[y][j],s,L[x],L[y],second[x],second[y],'/'.join(rh[x])])
    check('palm_elision','字 本序 省形居 余段 对字 对序 省位 所省 留段 李本 李对 龚本 龚对 韵调',result,save)
    for x,y,z in [('𗊰','𗊮','𘀥'),('𘈄','𘇹','𘆏')]:
        assert Z[x][0] in Z[y] and (Z[x][1:] in Z[z] or Z[x][1:]==Z[z][0]+Z[z][2:])
    for key,s in [('𘠣𘠁','𗊖𗊗𗊙𗊚𗊛𗊮𗊰𗛘'),('𘠁𘧃','𗊰𗞩𗢤𗯾𗽑𘀥𘋯')]:
        assert sorted(x for x in Z if key in Z[x])==sorted(s)
    for k,v in [(1792,'𗊖𗊮'),(1899,'𗊰𗞙'),(1900,'𗊰𗵫'),(12129,'𘀥𗵫'),(12130,'𘀥𘋯'),(13340,'𘈄𗬻')]:
        assert words[k-1]['word']==v
    for name in ('tone_cases','word_cases'):
        for r in read(name):
            for pos in '前后':
                assert r[pos+'段'] in Z[r[pos+'字']]
    for r in read('basis'):
        assert r['代表字']=='𘜉' or r['所取'] in Z[r['代表字']]


def compile_rows(save):
    assert len(read('palm_pairs'))==10 and len(read('palm_elision'))==2
    cases=defaultdict(list)
    for kind,name in [('词','word_cases'),('音','tone_cases'),('少','few_notes')]:
        for r in read(name):
            if not r['前字']:
                continue
            x=r['字']
            cases[x].append([kind,r.get('途径',r.get('判断')),*[r[z]for z in '前字 后字 前段 后段'.split()],
                             r.get('定位') or (r['依据']+' '+r['出处']),r.get('限制',r.get('限度'))])
    cases['𗊰'].append(['珠','共注与换首','𗊮','𘀥','𘠣','𘠁𘧃',
        '10.3.3与10.3.5同注六迎，28.2.5瓶盞首注六。𗊖𗊮酒醉同首两件，𘀥𘋯胃囊同末两件。首段取醉，与本字同声母。',
        '𘀥为62韵，本字2韵。亦可取酒字之首。两件交叠不能定先后或专指容器。'])
    cases['𘈄'].append(['珠','线义与省中','𘇹','𘆏','𘥖','𘥄𘠒𘠉',
        '30.1.4針線、30.3.2繡錦。𘆏省第二件𘠈，留三件。李栏同余音及韵调，韵表1.41.211、222。',
        '龚栏余音不同，非本字切语。后段在另四字也连续出现。仅作宽式。'])
    assert set(cases)<=A
    rows=[]
    for x in sorted(A):
        r=prior[x]
        v=cases.get(x,[])
        if x=='𗕺':
            v.sort(key=lambda q:q[2:4]!=['𗖸','𗟲'])
        for _,_,a,b,p,q,note,limit in v:
            assert len({x,a,b})==3 and p and q and p+q==r['原构件序'] and note and limit
        tags=''.join(dict.fromkeys(z[0] for z in v))
        example=v[0][1:] if v else ['','','','','',few[x]['依据'] if x in few else '',few[x]['限制']if x in few else '']
        rows.append([x,r['分组'],r['原构件序'],r['李栏'],r['龚栏'],r['本切数'],r['可拼方案'],
                     ' '.join(hits[x]),len(v),tags,*example])
    check('seventh','字 分组 原构件序 李栏 龚栏 本切数 旧池可拼 掌中珠位 记录数 路径 试案 前字 后字 前段 后段 依据 限制',rows,save)
    assert len(cases)==32 and sum(len(v) for v in cases.values())==114
    assert sum(prior[x]['分组']!='余' for x in cases)==17 and len(set(cases)&few.keys())==4
    print('组合',Counter(r[9]for r in rows))
    for group in ['余难少','难少','少']:
        rr=[r for r in rows if r[1] in group]
        print(group,len(rr),sum(bool(r[9]) for r in rr),sum(not r[9] for r in rr),sum(r[8] for r in rr))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path)
    parser.add_argument('--write',action='store_true')
    opts=parser.parse_args()
    if not __debug__ or (opts.write and not opts.inputs):
        parser.error('Keep assertions enabled. Regeneration requires --inputs.')
    if opts.inputs:
        sources(opts.inputs,opts.write)
    compile_rows(opts.write)
