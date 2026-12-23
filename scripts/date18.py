"""Date constraints for round 18 and one-admission-at-a-time sensitivity.

Only the five dated characters of Tang.22/1, leaf 39a, enter as 1173.
The 1175 inscription adds no new head, so 1173 keeps the old slot.
Minimum certificates and witnesses are computed for each model afresh.
All signed comparisons use the same gate18 graph, irrespective of dates.
"""
from nucleus15 import U,read,check,chars,strings,index,phases,baseline,dating,closed_inputs,Path,argparse
from gate18 import O,fresh
from hand18 import DATE as flute
from hand17 import ode
from hand16 import load
from colophon14 import DATE
from three15 import TRI,PHON,ALL


def timelines(folder):
    m=phases()
    prev=set.union(*m[:3])
    early=set(flute)-prev
    seal=set('𘀗𘑨𗤁𗤒')-prev
    col=set(DATE)-prev-early
    assert len(flute)==5 and early==seal=={'𘑨'} and col=={'𘂶'}
    six=[*m[:3],early,col,m[3]-early-col,m[4]-early-col]
    poem,line=ode(folder)
    def place(data,late=None):
        middle=(set(data)&U)-prev-early
        tail=(late or set())-prev-early-middle
        end=col-middle-tail
        used=middle|tail|end|early
        return [*m[:3],early,middle,*([tail]if tail else []),end,m[3]-used,m[4]-used]
    # The 1187 collation is explicitly a counterfactual, not a dated witness.
    main=load(folder)[2]
    text=set(''.join(main))&U
    assert len(text)==1425
    return {'四组':m,'加纪年':six,'只加款':place(line),'加月诗':place(poem+line),
            '合校假设':place(poem+line,text)}


def calculate(folder):
    z=strings(folder)
    ix=index(z)
    group=fresh('全')
    assert len(group)==8 and not O.keys()&group.keys()
    now=O|group
    orders=timelines(folder)
    ten={s[0]:s[1:]for s in next(t for t in read('prior14')if t['版本']=='十三订'and t['预给']=='十段甲')['所给或类'].split()}
    def solve(ops,order,loan=None):
        assert set.union(*order)==U and sum(map(len,order))==len(U)
        ok=closed_inputs(z,ops,ix)
        init={b for b in baseline()if all(not ok(x,b)for x in b)}|{frozenset('𘓦𘓧')}
        d,proof,_=dating(z,ops,order,base=init,loans=loan)
        assert len(d)==len(proof)
        return d,proof
    cert=[]
    def record(tag,d,proof):
        cert.extend([tag,j,i,y,chars(v),chars(v&d)]for j,(v,i,y)in enumerate(proof,1))
    results=[]
    compare=[]
    for label,order in orders.items():
        d,proof=solve(now,order)
        record(label,d,proof)
        print(label,len(d),flush=True)
        results.append([label,' '.join(str(len(v))for v in order),0,'',len(d),len(proof),chars(d)])
        if label not in ('四组','加月诗'):continue
        old,proof=solve(O,order)
        record(label+'原',old,proof)
        print(label+'原',len(old),flush=True)
        for x in sorted(group):
            one,proof=solve(O|{x:group[x]},order)
            record(label+'单纳'+x,one,proof)
            drop,proof=solve({a:v for a,v in now.items()if a!=x},order)
            record(label+'单撤'+x,drop,proof)
            assert len(d)<=min(len(one),len(drop))<=max(len(one),len(drop))<=len(old)
            compare.append([label,x,len(old),len(one),len(old)-len(one),len(d),len(drop),len(drop)-len(d),
                            chars(one-old),chars(old-one),chars(drop-d),chars(d-drop)])
            print(label,x,len(one),len(drop),flush=True)
    for label,rule in [('十段',''),('同音组',PHON),('五组甲',ALL),('五组乙',ALL.replace('𗃱','𗖵'))]:
        order=orders['四组']
        d,proof=solve(now|{x:[TRI[x]]for x in rule},order,ten)
        record(label,d,proof)
        results.append([label,' '.join(str(len(v))for v in order),len(ten),rule,len(d),len(proof),chars(d)])
        print(label,len(d),flush=True)
    return results,compare,cert


def publish(folder,save,results,compare,cert):
    orders=timelines(folder)
    pairs={(r['甲'],r['乙'])for r in read('gate18_pairs') if r['十七订']=='1'}
    summary=[]
    links=[]
    for label,counts,n,rule,total,bound,held in results:
        order=orders.get(label,orders['四组'])
        rank={x:i for i,v in enumerate(order)for x in v}
        rev={(a,b)for a,b in pairs if rank[b]<rank[a]<len(order)-1}
        forward={(a,b)for a,b in pairs if rank[a]<rank[b]<len(order)-1}
        for x,y in sorted(rev|forward):links.append([label,x,y,rank[x]+1,rank[y]+1,'逆'if (x,y)in rev else '顺'])
        summary.append([label,counts,n,rule,total,bound,len(forward),len(rev),held])
        print('links',label,len(forward),len(rev))
    check('date18','取法 组别含未见 预给段 试三取 最少 不交组 原谱顺 原谱逆 字表',summary,save)
    check('date18_links','取法 甲 乙 甲组 乙组 比较',links,save)
    check('date18_sensitivity','组别 字 原八案未纳 单纳 单纳减 全纳 单撤 单撤增 单纳添给 单纳免给 单撤添给 单撤免给',compare,save)
    check('date18_proof','取法 序 阶段 指定字 成员 所取',cert,save)


def run(folder,save):
    publish(folder,save,*calculate(folder))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
