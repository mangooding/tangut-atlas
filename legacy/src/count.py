from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
from fractions import Fraction
import gzip,json,hashlib
base=Path(__file__).resolve().parent
def load(n):
    return json.load(gzip.open(base/(n+'.json.gz')))
w=load('wenhai')
h=[a for a in w['heads'] if a['tr'].startswith('1.')]
ids={r[0]:r[1] for r in load('entries')['rows']}
occ=Counter(a['char'] for a in h)
rows=[]
skips=Counter()
for a in h:
    c=a['char']
    if not a['via']: skips['via']+=1
    elif c not in ids: skips['id']+=1
    elif occ[c]>1: skips['dup']+=1
    elif not ids[c] or '？' in ids[c]: skips['missing']+=1
    else:
        s=ids[c]
        parts=''.join(t for t in s if 0x18800<=ord(t)<=0x18aff)
        assert parts
        rows.append(dict(char=c,tr=a['tr'],via=a['via'],p=a['pos'],ty=a['ty'],parts=set(parts),n=len(parts),layout=s[0] if len(s)>1 else 'simple'))
freq=Counter(p for a in rows for p in a['parts'])
hot=set(sorted(freq,key=lambda p:(-freq[p],p))[:10])
def test(keys=('tr',),ignore=set(),drop=0,detail=False):
    group=defaultdict(list)
    vcount=Counter(a['via'] for a in rows)
    for a in rows:
        if drop and vcount[a['via']]>drop:continue
        group[tuple(a[k] for k in keys)].append(a)
    t=Counter()
    agg=Counter()
    items=[]
    for k,g in sorted(group.items()):
        q=Counter()
        for a,b in combinations(g,2):
            same=a['via']==b['via']
            share=bool((a['parts']&b['parts'])-ignore)
            q['A' if same else 'C']+=1
            if share:q['B' if same else 'D']+=1
        if q['A'] and q['C']:
            t.update(q)
            t['rows']+=len(g)
            t['groups']+=1
            t['win']+=q['B']*q['C']>q['A']*q['D']
            t['loss']+=q['B']*q['C']<q['A']*q['D']
            t['exp']+=Fraction(q['A']*q['D'],q['C'])
            items.append([k[0],len(g),q['A'],q['B'],q['C'],q['D']])
        agg.update(q)
    summary=[t[s] for s in ['groups','rows','A','B','C','D','win','loss']]+[float(t['exp']),100*t['B']/t['A'],float(100*t['exp']/t['A']),float(t['B']/t['exp'])]
    if __name__=='__main__':
        print(keys,len(ignore),drop,[round(i,4) for i in summary],dict(agg))
    return items,summary
if __name__=='__main__':
    print(len(h),len(rows),skips, len(set(a['tr'] for a in rows)),len(set(a['via'] for a in rows)),freq.most_common(12))
    test()
    test(('tr','layout','n'))
    test(('tr','ty'))
    test(ignore=hot)
    test(drop=6)
    for p in '𘦮𘣀𘠐':
        sel=[a for a in rows if p in a['parts']]
        print(p,len(sel),len(set(a['via'] for a in sel)),Counter(a['via'] for a in sel).most_common(3))
    for f in base.glob('*.json.gz'):print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
