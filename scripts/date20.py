"""Dates of attestation converted to conditional precedence tests.
Keep the 2059 pairs fixed for every comparison, including sensitivity runs.
"""
from joint20 import plans,E,new,F,R20
from cycle20 import ops,trials
from ring19 import (U,read,check,Path,argparse,chars,strings,index,Counter,engine,defaultdict)
from gate18 import closed_inputs,baseline,dating,reduce_edges

def run(folder,save):
    z=strings(folder);ix=index(z)
    schemes=plans(folder)
    out=[];edges=[];cert=[];routes=[];early={};detail=[];base=[];changed=[]
    near=reduce_edges(E)
    pre={x:set()for x in z};post={x:set()for x in z}
    for a,b in E:pre[b].add(a);post[a].add(b)
    for label,(tags,order) in schemes.items():
        rank={x:i for i,g in enumerate(order) for x in g}
        assert len(rank)==sum(map(len,order))==len(U) and F<=order[-1]
        count=Counter()
        for a,b in sorted(E):
            i,j=rank[a],rank[b]
            kind='缺'if max(i,j)==len(tags)-1 else '同'if i==j else '顺'if i<j else '逆'
            count[kind]+=1
            if label=='四组':base.append([a,b,int((a,b)in near),tags[i],tags[j],kind])
            if kind!='缺':edges.append([label,a,b,int((a,b)in near),tags[i],tags[j],kind])
        if label=='后序纸券':early={x:tags[rank[x]]for x in z}
        for key,rule in [('兼静',new),('七案并试',ops(trials()[-1]))]:
            if key!='兼静' and label not in ['四组','后序纸券']:continue
            ok=closed_inputs(z,rule,ix)
            blocks={b for b in baseline() if all(not ok(x,b)for x in b)}|{frozenset('𘓦𘓧')}
            seed,proof,_=dating(z,rule,order,base=blocks)
            assert len(seed)==len(proof)
            cert.extend([label,key,j,i,x,chars(g),chars(g&seed)]for j,(g,i,x)in enumerate(proof,1))
            print(label,key,len(seed),count,flush=True)
            out.append([label,key,' '.join(tags),' '.join(map(str,map(len,order))),len(seed),len(seed&order[-1]),*[count[c]for c in '顺逆同缺'],chars(seed)])
            if key!='兼静' or label not in ('后序纸券','四组'):continue
            close=engine(z,set(),overrides=rule)[0]
            first={}
            for i,g in enumerate(order):
                ban=set.union(set(),*order[i+1:-1])
                h=close(seed,ban)
                assert g<=h.keys()
                for x,(j,a,t)in sorted(h.items(),key=lambda it:(it[1][0],it[0])):
                    if x in first:continue
                    assert all(y in first for y in a) and x not in ban
                    first[x]=i,j
                    if label=='后序纸券':routes.append([x,tags[rank[x]],tags[i],i+1,j,a,t])
            assert len(first)==len(U)
            if label=='四组':assert all(first[b]<first[a]for a,b in R20)
    table=[]
    for x in sorted(z):
        table.append([x,z[x],early[x],len(pre[x]),chars(pre[x]),len(post[x]),chars(post[x]),chars(a for a in pre[x]if (a,x)in near),chars(b for b in post[x]if (x,b)in near)])
    check('date20','分组 取法 先后 各组增数 最少 未见起字 旧谱顺 旧谱逆 旧谱同 缺 起字',out,save)
    check('date20_proof','分组 取法 号 先见批 指定 闭组 给字',cert,save)
    check('date20_pairs','甲 乙 近邻 甲见 乙见 先见',base,save)
    check('date20_links','分组 甲 乙 近邻 甲见 乙见 先见',edges,save)
    check('date20_order','字 最早见 一例写成 阶段 轮次 供字 切位',routes,save)
    check('date20_heads','字 形 最早见 须经数 须经 牵连数 牵连 近前 近后',table,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
