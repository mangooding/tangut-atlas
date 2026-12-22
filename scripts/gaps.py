"""A short segment inventory suffices to identify unavoidable donors, including swaps."""
from collections import defaultdict,Counter
import argparse
from pathlib import Path
from lineage import read,check


def need(row):
    # A donor d is necessary iff removing d from both pools leaves no distinct pair.
    # Once each side is nonempty this only happens when both become the same singleton.
    # Thus one initial singleton or two identical two-element pools are the only cases.
    def side(k):
        count=int(row['可供'+k])
        tiny=set(row['至多三'+k])
        if count<=3:
            assert count==len(tiny)
        return count,tiny
    a,A=side('前')
    b,B=side('后')
    if a==1:
        return A|(B-A if len(B-A)==1 and b<=2 else set())
    if b==1:
        return B|(A-B if len(A-B)==1 and a<=2 else set())
    return A if a==b==2 and A==B else set()


def control(folder,save):
    from revisit import inputs
    Z,*_=inputs(folder)
    idx=defaultdict(set)
    for x,z in Z.items():
        for i in range(len(z)):
            for j in range(i+1,len(z)+1):
                idx[z[i:j]].add(x)
    def recover(x):
        z=Z[x]
        always=None
        n=0
        for j in range(1,len(z)):
            a,b=idx[z[:j]]-{x},idx[z[j:]]-{x}
            nt=len(a)*len(b)-len(a&b)
            if not nt:continue
            n+=nt
            # For each individual donor, delete it from both sides and recount.
            overlap=len(a&b)
            hits={t for t in a|b if (len(a)-int(t in a))*(len(b)-int(t in b))
                  ==overlap-int(t in a and t in b)}
            always=hits if always is None else always&hits
        return n,''.join(sorted(always or ()))
    resolved={x:recover(x) for x in sorted(Z)}
    print('full',Counter((bool(n),len(h)) for n,h in resolved.values()))
    must={x:h for x,(n,h) in resolved.items() if h}
    def trace(x):
        # Each edge on a return path belongs to a cycle.
        seen=set()
        todo=[x]
        while todo:
            u=todo.pop()
            if u not in seen:
                seen.add(u)
                todo.extend(must.get(u,''))
        return seen
    reaches={x:trace(x) for x in must}
    circles={''.join(sorted(y for y in reaches[x] if x in reaches.get(y,set()))) for x in must}
    print('cycles',Counter(len(c)for c in circles if len(c)>1))
    cycle={y:c for c in circles if len(c)>1 for y in c}
    keep={r['字']:r['原对'] for r in read('control')}
    members={r['字'] for r in read('ninth')}
    test={r['后字']:r['字'] for r in read('ninth_required')if r['恒先条件数']=='32'}
    rows=[[x,resolved[x][0],h,cycle.get(x,''),keep.get(x,''),int(x in members),test.get(x,'')]
          for x,h in must.items()]
    print('fixed cases',[(x,h,cycle.get(x,'')) for x,h in must.items()if x in members or x in test])
    print('pairs',[(a+b,must.get(a),must.get(b))for a,b in ['𗁹𗙉','𗮋𘚄','𗳲𗼶','𗑦𗔜','𘇎𘇏']])
    check('ninth_fixed','字 拼法数 必含供字 同循环诸字 原录对 本批 六对中的前字',rows,save)
    out=[]
    stats=Counter()
    for r in read('control'):
        x=r['字']
        u,v=r['原对']
        if x in Z:
            n,h=resolved[x]
        else:
            n,h='',''
        valid={x,u,v}<=Z.keys() and len({x,u,v})==3
        label=('原对有表外字' if not {x,u,v}<=Z.keys() else '原对重字') if not valid else (
               '无可行式' if not n else '无必含字' if not h else
               '均在原对' if set(h)<={u,v} else '有异于原对')
        stats[label]+=1
        out.append([x,r['拆字位置'],u+v,n,h,label,Z.get(x,''),Z.get(u,''),Z.get(v,''),
                    ' '.join(Z[w] for w in h)])
    assert len(out)==90
    print(stats)
    check('ninth_control','字 拆字位置 原对 拼法数 必含供字 比较 本字序 原前字序 原后字序 必含供字序',out,save)
    raw={r['字']:r for r in read('ninth')if not r['途径']}
    for r in read('ninth_gaps'):
        assert recover(r['字'])==(int(raw[r['字']]['全表形式']),r['必含供字'])


def run(save):
    R={r['字']:r for r in read('ninth')if not r['途径']}
    M={r['字']:r for r in read('motives_audit')}
    P={r['字']:r for r in read('redivide_scan')}
    C={r['字']:r for r in read('minor9_notes')}
    D=defaultdict(list)
    for v in read('lineage_segments'):
        D[v['字']].append(v)
    rows=[]
    for x,q in R.items():
        valid=[v for v in D[x] if int(v['全表对'])]
        assert sum(int(v['全表对'])for v in valid)==int(q['全表形式'])
        sure=set.intersection(*map(need,valid))if valid else set()
        gaps=[]
        cues=[]
        details=[]
        for v in D[x]:
            parts=[]
            for k in ['前','后']:
                segment,n,short=v[k+'段'],int(v['可供'+k]),v['至多三'+k]
                parts.append(segment+'('+str(n)+(' '+short if short else '')+')')
                if not n:gaps.append(v['切位']+k+segment)
            details.append(v['切位']+' '+' + '.join(parts))
        if valid:
            m=M[x]
            cues=[m[k] for k in ('单侧直连','同位同译词序','同伴见释明细','其中整形互不包含') if m[k]]
            label='供字固定' if sure else '切口固定' if len(valid)==1 else '两处分界'
        else:
            assert gaps and all(not int(r['可供前'])*int(r['可供后'])for r in D[x])
            p=P[x]
            cues=[k+' '+p[k] for k in ('词例切音来源数','四码起词例切音原码','词例切音差一码')]
            label='缺段，笔码可拼' if int(p['三码起任意拼法']) else '缺段，笔码仍缺'
        rows.append([x,q['分组'],label,' '.join(r['切位'] for r in valid),''.join(sorted(sure)),
                     ' '.join(gaps),' / '.join(details),' / '.join(cues),C.get(x,{}).get('提案来源号',''),q['另考']])
    assert len(rows)==137
    print('groups',Counter(r[2]for r in rows),Counter(r[2]for r in rows if r[1]!='余'))
    check('ninth_gaps','字 分组 所缺 可行切位 必含供字 无来源的段 全部切口 词例与笔段 少证来源 另考',rows,save)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    if not __debug__:
        p.error('Keep assertions enabled.')
    p.add_argument('--inputs',type=Path)
    args=p.parse_args()
    run(args.write)
    if args.inputs:
        control(args.inputs,args.write)
