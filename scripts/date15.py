"""Dated samples and the temporary three-source tests in the new edition."""
from nucleus15 import U,read,check,chars,O,strings,index,phases,baseline,dating,closed_inputs,E,Path,Counter,argparse
from fifteenth import fresh
from colophon14 import DATE
from three15 import TRI,PHON,ALL
def run(folder,save):
    z=strings(folder)
    ix=index(z)
    now=O|fresh('全')
    m=phases()
    prev=set.union(*m[:3])
    seal=set('𘀗𘑨𗤁𗤒')-prev
    col=set(DATE)-prev-seal
    assert seal=={'𘑨'} and col=={'𘂶'}
    six=[*m[:3],seal,col,m[3]-seal-col,m[4]-seal-col]
    pairs={(r['甲'],r['乙'])for r in read('gate15_pairs') if r['十四订']=='1'}
    ten={s[0]:s[1:]for s in next(t for t in read('prior14')if t['版本']=='十三订'and t['预给']=='十段甲')['所给或类'].split()}
    results=[]
    cert=[]
    for label,order,loan,rule in [('四组',m,{},''),('加纪年',six,{},''),('十段',m,ten,''),('同音组',m,ten,PHON),
         ('五组甲',m,ten,ALL),('五组乙',m,ten,ALL.replace('𗃱','𗖵'))]:
        ops=now|{x:[TRI[x]]for x in rule}
        ok=closed_inputs(z,ops,ix)
        init={b for b in baseline()if all(not ok(x,b)for x in b)}|{frozenset('𘓦𘓧')}
        d,proof,_=dating(z,ops,order,base=init,loans=loan)
        assert len(d)==len(proof)
        rank={x:i for i,v in enumerate(order)for x in v}
        rev={(a,b)for a,b in pairs if rank[b]<rank[a]<len(order)-1}
        forward={(a,b)for a,b in pairs if rank[a]<rank[b]<len(order)-1}
        assert rev==E
        print(label,len(d),len(rev),len(forward),flush=True)
        results.append([label,' '.join(str(len(v))for v in order),len(loan),rule,len(d),len(proof),len(forward),len(rev),chars(d)])
        cert.extend([label,j,i,y,chars(v),chars(v&d)]for j,(v,i,y)in enumerate(proof,1))
    check('date15','取法 组别含未见 预给段 试三取 最少 不交组 原谱顺 原谱逆 字表',results,save)
    check('date15_proof','取法 序 阶段 指定字 成员 所取',cert,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
