"""Replay the supplemental study. No network. Python 3.10+, standard library only."""
import argparse
import csv
from collections import Counter, defaultdict
from fractions import Fraction
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import unicodedata as ud
from analyze import DIR, read

VALID = {r['字'] for r in read('inventory') if r['状态']=='纳入'}
B = {r['字'] for r in read('review')} - {r['字'] for r in read('proposals')}
A = B - {r['字'] for r in read('heads')} - {r['字'] for r in read('fanqie') if r['可比']=='1'}
TIN = '573bd4b7075b0a053e300c18e8f75d04a4b3f997ea5c46c2e6e0e4d422f6aa6d'
# West, WG2 N5206, pp. 3–6, 11–16. Never change the source file or infer a reading from an emendation.
PATCH={'𗄅':('𘠊𘡃𘣑','𘠊𘡃𘡱'),'𗊤':('𘠣𘫿𘠉','𘠣𘫿𘠈'),
       '𘄶':('𘫿𘠁𘢷','𘤻𘠁𘢷'),'𘅱':('𘫿𘠐𘩁','𘤻𘠐𘩁')}
FILES = {
    'variants':'字 旧序 校序 校前拼法 校后拼法 旧配对 校后配对 文献页',
    'unplaced':'字 构件序 同序换一件 前段全字 后段全字 全字双拼 末段供字数 末段余音种数',
    'whole_test':'字 组 前字 后字 同声母 同余音',
    'recheck':'字 组 韵表行 QY 音形可检 拼法数 见词条数 词例拼法 新同音 旧同音 文海宝韵 二表同音参照 三表同音参照 试拟声母 同首段例 首段',
    'sound_pairs':'字 组 前字 后字 前段 后段 本音 前音 后音 综合韵 调 前字取法 后字取法',
    'word_pairs':'字 前字 后字 前段 后段 前字词序 后字词序 前段见字 后段见字',
    'exchange':'组 字 供音字 命中',
    'prefix_test':'字 类别 首段 同形数 试拟声母 符合',
    'lex_test':'组 字 同伴数 层内字数 层内命中数 实得',
}
def split(s):
    # Mechanical segmentation of this particular romanization only.
    m = re.fullmatch(r'([^aeiouɨəjw\-]+|w)([jw]*[aeiouɨə].*[12])', ud.normalize('NFD',s))
    return tuple(ud.normalize('NFC',v) for v in m.groups()) if m else ('','')

def load_inputs(base):
    with (DIR.parent/'legacy'/'inputs.tsv').open(encoding='utf-8-sig') as f:
        checks = {r['name']:r['sha256'] for r in csv.DictReader(f,delimiter='\t')}
    checks['tin6.json'] = TIN
    for name in ('TangutIDS.txt','sup.json.gz','entries.json.gz','rhyme.csv','tin6.json'):
        if sha256((base/name).read_bytes()).hexdigest().lower()!=checks[name].lower():
            raise ValueError('Check edition of '+name)
    with (base/'TangutIDS.txt').open(encoding='utf-8-sig') as f:
        ids = {r[1]:r[2] for r in csv.reader(f,delimiter='\t') if r}
    ids.update({r['char']:r['ids'] for r in json.load(gzip.open(base/'sup.json.gz'))['characters']
                if r['block']=='supplement'})
    Z = {x:''.join(c for c in ids[x] if 0x18800<=ord(c)<=0x18aff) for x in VALID}
    assert all(len(Z[r['字']])==int(r['件数']) for r in read('inventory') if r['字'] in VALID)
    R = defaultdict(list)
    with (base/'rhyme.csv').open(encoding='utf-8-sig') as f:
        rows=csv.reader(f)
        next(rows)
        for r in rows:
            R[r[1]].append(r)
    L = {r[0]:r[7][0] for r in json.load(gzip.open(base/'entries.json.gz'))['rows']}
    words = json.loads((base/'tin6.json').read_text('utf-8-sig'))['words']
    assert len(words)==18292
    return Z,R,L,words

def position(part,whole):
    if part==whole: return '全'
    if whole.startswith(part): return '首'
    if whole.endswith(part): return '末'
    return '中'

def build(base):
    Z,R,L,words=load_inputs(base)
    out={k:[] for k in FILES}
    Q={x for x in VALID if any(r[21]=='QY' for r in R[x])}
    assert len(Q)==50 and len(Q&A)==29 and not Q&(B-A)
    P={x:split(L.get(x,'')) for x in VALID}
    def rhyme(x):
        z={(r[22],r[23]) for r in R[x] if r[22].isdecimal() and r[23] in ('1','2')}
        return next(iter(z)) if len(z)==1 else ('','')
    rh={x:rhyme(x) for x in VALID}
    good={x for x in VALID if P[x][0] and rh[x][0] and P[x][1][-1]==rh[x][1]}
    bank=good-B-Q
    print('供字库',len(bank))
    first,last=defaultdict(set),defaultdict(set)
    for x in bank:
        for j in range(1,len(Z[x])+1):
            first[Z[x][:j],P[x][0]].add(x)
            for k in range(j):
                last[Z[x][k:j],P[x][1],rh[x]].add(x)

    def match(x,y,allow_same=False):
        z=Z[x]
        for i in range(1,len(z)):
            h,k=z[:i],z[i:]
            for u in sorted(first[h,P[x][0]]):
                if not allow_same and P[u][1]==P[y][1]: continue
                for v in sorted(last[k,P[y][1],rh[y]]):
                    if P[v][0]!=P[x][0]:
                        yield u,v,h,k

    # Only QY targets change. The independent donor bank remains identical.
    for x,(before,after) in PATCH.items():
        assert Z[x]==before and x in Q
        original=list(match(x,x))
        Z[x]=after
        updated=list(match(x,x))
        def show(options):
            return ','.join(u+v for u,v,h,k in options)
        page={'𗄅':'3–4','𗊤':'5–6','𘄶':'11–13','𘅱':'14–16'}[x]
        out['variants'].append([x,before,after,len(original),len(updated),show(original),show(updated),page])
    groups={'甲':A&Q,'乙':A-Q,'丙':B-A,'旁':Q-A}
    label={x:g for g,xs in groups.items() for x in xs}
    n=Counter()
    for g,xs in groups.items():
        strata=defaultdict(list)
        for x in sorted(xs&good):
            strata[P[x][0],rh[x][1]].append(x)
            for u,v,h,k in match(x,x):
                n[x]+=1
                out['sound_pairs'].append([x,g,u,v,h,k,L[x],L[u],L[v],*rh[x],
                                           position(h,Z[u]),position(k,Z[v])])
        for members in strata.values():
            for x in members:
                for y in members:
                    out['exchange'].append([g,x,y,int(any(match(x,y)))])
    example='𗨑'
    assert ('𗫬','𗓍','𘢌','𘡊𘠣𘡤') in set(match(example,example,True))
    print('L6044 放宽同音上字后的组合数',len(list(match(example,example,True))))

    # Longest shared initial string. Keep a shorter one only if it too meets all criteria.
    prefixes=defaultdict(set)
    for x in VALID:
        if P[x][0]:
            for i in range(2,len(Z[x])+1):
                prefixes[Z[x][:i]].add(x)
    guess={}
    for x in sorted(VALID):
        if not P[x][0] and (x not in A or R[x]): continue
        for i in range(len(Z[x])-1,1,-1):
            z=Z[x][:i]
            peers=prefixes[z]-{x}
            if len(peers)<3 or not peers-Q: continue
            initials,ends=zip(*(P[y] for y in peers))
            if len(set(initials))!=1 or len(set(ends))<2: continue
            if P[x][0]:
                out['prefix_test'].append([x,'QY' if x in Q else '其余',z,len(peers),initials[0],
                                           int(initials[0]==P[x][0])])
            else:
                guess[x]=(initials[0],''.join(sorted(peers)),z)
            break

    # Compare only unequivocal rows with a fully identical attested transcription.
    def keys(x):
        if len(R[x])!=1: return ('','','')
        r=R[x][0]
        def tong(i):
            if r[i] and r[i+1] in 'ⅠⅡⅢⅣⅤⅥⅦⅧⅨ' and r[i+1] and r[i+2].isdecimal():
                return r[i+1]+'·'+r[i+2]
            return ''
        wh='·'.join((r[30][0],r[22],r[23],r[31])) if (r[30] and r[30][0].isdigit()
                and r[22].isdigit() and r[23].isdigit() and r[31].isdigit()) else ''
        return tong(12),tong(16),wh
    keys_by_char={x:keys(x) for x in VALID}
    def related(x):
        peers=defaultdict(list)
        if x in good:
            for y in sorted(bank):
                if P[y]!=P[x] or rh[y]!=rh[x]: continue
                total=sum(bool(a) and a==b for a,b in zip(keys_by_char[x],keys_by_char[y]))
                peers[total].append(y)
        return ''.join(peers[2]),''.join(peers[3])

    # A separate, length-preserving test disregards layout and every phonetic key at retrieval.
    shaped=defaultdict(list)
    for x in sorted(bank):
        shaped[Z[x]].append(x)
    for x in sorted(VALID):
        z=Z[x]
        a,b,ab=[],[],[]
        for i in range(1,len(z)):
            u0,v0=shaped[z[:i]],shaped[z[i:]]
            a.extend(u0)
            b.extend(v0)
            for u in u0:
                for v in v0:
                    ab.append(u+v)
                    if x in good:
                        out['whole_test'].append([x,'QY' if x in Q else '余385' if x in B else '其余',
                            u,v,int(P[u][0]==P[x][0]),int(P[v][1]==P[x][1])])
        if x in A and not R[x]:
            one=''.join(y for y in sorted(VALID) if len(Z[y])==len(z)
                        and sum(c!=d for c,d in zip(Z[y],z))==1)
            tail=Z[x][len(guess[x][2]):] if x in guess else ''
            possible=[y for y in bank if tail and tail in Z[y]]
            out['unplaced'].append([x,z,one,''.join(a),''.join(b),','.join(ab),
                len(possible) if tail else '',len({P[y][1] for y in possible}) if tail else ''])
    near=defaultdict(set)
    refs=defaultdict(list)
    hits=Counter()
    for j,r in enumerate(words,1):
        chars=set(r['word'])&VALID
        for x in chars&B:
            hits[x]+=1
            for y in chars-{x}:
                near[x].add(y)
                refs[x,y].append(str(j))
    def word_pairs(x,y):
        for i in range(1,len(Z[x])):
            h,k=Z[x][:i],Z[x][i:]
            for u in sorted(near[y]-{x}):
                if h not in Z[u]: continue
                for v in sorted(near[y]-{x,u}):
                    if k in Z[v]:
                        yield u,v,h,k
    count=Counter()
    strata=defaultdict(list)
    for x in sorted(B):
        for u,v,h,k in word_pairs(x,x):
            out['word_pairs'].append([x,u,v,h,k,','.join(refs[x,u]),','.join(refs[x,v]),
                sum(h in z for z in Z.values()),sum(k in z for z in Z.values())])
            count[x]+=1
        if len(near[x])>=2:
            strata['缺' if x in A else '有',len(near[x])].append(x)
        out['recheck'].append([x,label[x],','.join(r[0] for r in R[x]),int(x in Q),
            int(x in good),n[x],hits[x],count[x],*keys_by_char[x],*related(x),*guess.get(x,('','',''))])
    for (g,d),members in strata.items():
        for x in members:
            total=sum(any(word_pairs(x,y)) for y in members)
            out['lex_test'].append([g,x,d,len(members),total,int(bool(count[x]))])
    return out

def run():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,help='local directory with the five source files')
    ap.add_argument('--write',action='store_true',help='replace supplemental tables after recomputation')
    args=ap.parse_args()
    if args.write and not args.inputs: ap.error('--write requires --inputs')
    if args.inputs:
        for name,rows in build(args.inputs).items():
            f=io.StringIO()
            writer=csv.writer(f,delimiter='\t',lineterminator='\n')
            writer.writerow(FILES[name].split())
            writer.writerows(rows)
            path=DIR/(name+'.tsv')
            if args.write: path.write_text(f.getvalue(),encoding='utf8',newline='\n')
            if f.getvalue()!=path.read_text(encoding='utf8'): raise ValueError('Mismatch '+name)
    check()

def tail_probability(rows):
    # Count all labelled permutations by number of successful matches in each small stratum.
    dist=Counter({0:1})
    for members in {tuple(sorted(r)) for r in rows.values()}:
        ways={0:Counter({0:1})}
        for x in members:
            nxt=defaultdict(Counter)
            for used,counts in ways.items():
                for j,y in enumerate(members):
                    if used & (1<<j): continue
                    for k,c in counts.items():
                        nxt[used | (1<<j)][k+rows[x][y]]+=c
            ways=nxt
        merged=Counter()
        for i,ni in dist.items():
            for j,nj in ways[(1<<len(members))-1].items():
                merged[i+j]+=ni*nj
        dist=merged
    obs=sum(row[x] for x,row in rows.items())
    assert Fraction(sum(k*c for k,c in dist.items()),sum(dist.values()))==sum(
        Fraction(sum(row.values()),len(row)) for row in rows.values())
    return Fraction(sum(c for k,c in dist.items() if k>=obs),sum(dist.values()))

def check():
    review={r['字']:r for r in read('recheck')}
    assert len(A)==182 and len(B)==385 and review.keys()==B
    assert A=={x for x,r in review.items() if r['组'] in '甲乙'}
    assert sum(not review[x]['韵表行'] for x in A)==26
    pairs=read('sound_pairs')
    n=Counter(r['字'] for r in pairs)
    wc=Counter(r['字'] for r in read('word_pairs'))
    for x,r in review.items():
        assert (n[x],wc[x])==(int(r['拼法数']),int(r['词例拼法']))
    for r in pairs:
        x,u,v=map(split,(r['本音'],r['前音'],r['后音']))
        assert u[0]==x[0]!=v[0] and u[1]!=x[1]==v[1]
        assert not {r['前字'],r['后字']}&B
    candidates={r['字'] for r in pairs if r['组']!='旁'}
    assert len(candidates)==43 and len(candidates&A)==37 and len(wc)==6 and len(wc.keys()&A)==3
    assert not candidates&wc.keys() and len(B-candidates-wc.keys())==336
    assert {x for x in A if review[x]['试拟声母']}==set('𗄇𗷋𗷒')
    assert sum(bool(review[x]['二表同音参照']+review[x]['三表同音参照']) for x in A)==64
    originals={(r['字'],r['上'],r['下']) for r in read('fanqie') if r['可比']=='1' and r['字'] in candidates}
    computed={(r['字'],r['前字'],r['后字']) for r in pairs if r['组']=='丙'}
    assert {r[0] for r in originals}=={r[0] for r in computed} and len(originals)==8 and not originals&computed
    assert {(x,v) for x,u,v in originals}&{(x,v) for x,u,v in computed}=={('𗷠','𗙜')}
    assert all(r['前字']=='𗄐' and split(r['后音'])[0]=='ś' for r in pairs if r['字'] in '𗄂𗄃𗄅𗄆𗄌𗄍𗄏𗄗𗄚')
    for g in ('甲','乙','丙','旁','甲去首族'):
        rows=defaultdict(dict)
        for r in read('exchange'):
            x,y=r['字'],r['供音字']
            if r['组']!=g[0]: continue
            if len(g)>1 and {x,y}&set('𗄂𗄃𗄅𗄆𗄌𗄍𗄏𗄗𗄚'): continue
            rows[x][y]=int(r['命中'])
        if g in ('甲','乙','丙'):
            assert set(rows)=={x for x,r in review.items() if r['组']==g and r['音形可检']=='1'}
        assert all(row[x]==bool(n[x]) and all(rows[y].keys()==row.keys() for y in row)
                   for x,row in rows.items())
        expected=sum(Fraction(sum(row.values()),len(row)) for row in rows.values())
        if g in ('甲','甲去首族','旁'):
            print('  层内置换达到实得或以上的比例',tail_probability(rows))
        print(g,'可检、命中、单解、置换均值、单字层、拼法',len(rows),sum(n[x]>0 for x in rows),
              sum(n[x]==1 for x in rows),round(float(expected),3),
              sum(len(row)==1 for row in rows.values()),sum(n[x] for x in rows))
    for g in ['缺','有']:
        tests=[r for r in read('lex_test') if r['组']==g]
        expect=sum(Fraction(int(r['层内命中数']),int(r['层内字数'])) for r in tests)
        print(g,'词例可检、命中、置换均值',len(tests),sum(int(r['实得']) for r in tests),round(float(expect),3))
    for group in ['QY','其余']:
        tests=[r for r in read('prefix_test') if r['类别']==group]
        print('首段留一',group,len(tests),sum(int(r['符合']) for r in tests))
    assert {r['字'] for r in read('unplaced')}=={x for x in A if not review[x]['韵表行']}
    for r in read('variants'):
        assert tuple(PATCH[r['字']])==(r['旧序'],r['校序']) and n[r['字']]==int(r['校后拼法'])
    print('双全形对照',Counter((r['组'],r['同声母']+r['同余音']) for r in read('whole_test')))
    basis=read('basis')
    assert len(basis)==len({r['代表字'] for r in basis})==36
    for r in basis:
        x,h,others=r['代表字'],r['所取'],r['参看字']
        assert x in VALID and set(others)<=VALID and all(0x18800<=ord(c)<=0x18aff for c in h)
        if x in '𗄐𗢪𗶲':
            assert {v['字'] for v in pairs if v['前字']==x and v['前段']==h}<=set(others)
        if x in '𗅋𘄎𘆝𘘄𘜉':
            assert any(v['字'] in others and (x,h) in [(v['来源甲'],v['取甲']),(v['来源乙'],v['取乙'])]
                       for v in read('proposals'))
    print('复核通过。')

if __name__=='__main__':
    run()
