from bridge import *
from itertools import chain
def used(x):
    return {forms[i][0] for i in doc.get(x,[]) if forms[i][0]!=x}
repeat={x for x in isol if len(used(x))>=2}
chosen=repeat&sets[7]&sets[10]&sets[11]
known={tuple(sorted((x,y))) for x,s,p,i in forms for y,n in p if not n.endswith('？') and x in valid and y in valid and (x in isol or y in isol) and x!=y}
def linked(i):
    adj=multi()
    for a,b in list(known)+[e[:2]for e in extra if e[-1]<=i]:
        adj[a].append(b);adj[b].append(a)
    return reach(orig,adj)&isol
connected=[linked(k) for k in range(3)]
assert len(chosen)==5
def evidence(x):
    u=U[x]
    return [u['MergedSrc'],u['RSUnicode'],stage(x),witness.get(x,{}),int(x in cc),
        ''.join(sorted(used(x))),next((i for i,t in enumerate(connected) if x in t),-1),u.get('Numeric',''),
        ', '.join(sorted({r[21]for r in R[x] if r[21]}))]
def serialize():
    return dict(v={x:evidence(x) for x in U},forms=forms,pairs=extra,palm=palm,books=subbooks,
        names=shortnames,urls=[unquote(s['url']) for s in sources],first='𗝠𗿳𘟪𘜶𗿒',
        added=''.join(new), sizes=[len(g)for g in connected], cnt=[counts2[i]for i in range(5)])
if __name__=='__main__':
    print('reach',[(len(c),[len({x for x in c if stage(x)==t}) for t in range(3)])for c in connected],len(repeat))
    print('iso direct',Counter(stage(y)for y in isol if not y in witness),len(set(doc)&isol))
    print('extra labels',[(i,sum(bool(e[3]&(1<<i))for e in extra))for i in range(7)])
    print('a+b',len([x for x in isol if x in witness or x in pchars]),len([x for x in isol if not x in pchars and x in witness]))
    print('check stage',sum(x in isol for x in set(doc)),len({x for x in isol if by[x]}))
    print('direct without cc', len({x for a,b,t,f,k in extra if k==1 and f&15 for x in [a,b]}&isol))
    print('sample source',[(x,eng(x),N.get(x),len(used(x)))for x in sorted(repeat)])
    print('blind',len(known),len(known&pairs.keys()),len(known&{tuple(e[:2])for e in extra}),len(known&{tuple(e[:2])for e in extra if e[-1]==1}))
    print('punc',[(x,evidence(x)[-1])for x in '𘴂𗼍𗿻𗿼𘟪𘖬𘖺'])
    print('extra',[(x,U[x])for x in new][:1])
