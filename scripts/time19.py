"""Use mutually exclusive datings for IOM 5949-29.
All directed comparisons refer to the 2,071 edges in the frozen atlas.
No assignment of a date to an unattested head.
"""
from date18 import timelines
from gate18 import (Path,argparse,U,read,chars,strings,check,index,closed_inputs,baseline,
    O,fresh,phases,dating,Counter)
from early19 import COIN,SEAL,DEED
from ring19 import R,C

def ranges(folder):
    m=phases()
    a=timelines(folder)['加月诗']
    assert len(a)==8
    def enrich(t,early=False,coin=True,seal=True,late=False):
        blocks=[('瓜',t[0])]
        if coin:blocks.append(('钱',set(COIN)))
        blocks.extend([('碑',t[1]),('牌',t[2])])
        if seal:blocks.append(('印',set(SEAL)))
        if len(t)>5:blocks.append(('笛',t[3]))
        if early:blocks.append(('契甲',set(DEED)))
        if len(t)>5:blocks.extend([('诗',t[4]),('题',t[5])])
        blocks.append(('珠',t[-2]))
        if late:blocks.append(('契乙',set(DEED)))
        used=set();names=[];order=[]
        for k,b in blocks:
            p=b&U-used
            if p:
                names.append(k)
                order.append(p)
                used.update(p)
        return names+['未'],order+[U-used]
    return {'四组':(list('瓜碑牌珠未'),m),'加钱':enrich(m,seal=False),'钱印':enrich(m),
            '加月诗':(list('瓜碑牌笛诗题珠未'),a),'钱印月诗':enrich(a),
            '契1184':enrich(a,early=True),'契1196':enrich(a,late=True)}

def run(folder,save):
    z=strings(folder);ix=index(z)
    pairs={(q['甲'],q['乙'])for q in read('gate18_pairs')if q['十七订']=='1'}
    plans=ranges(folder)
    cert=[];out=[];edges=[];touched=[]
    for mode in ['原案','兼取静','未见后置']:
        ops=O|fresh('全')
        if mode=='兼取静':ops['𗂌']=ops['𗂌']+['𗃎𗕓𗄎']
        possible=closed_inputs(z,ops,ix)
        pre={b for b in baseline() if all(not possible(x,b) for x in b)}|{frozenset('𘓦𘓧')}
        for label,(names,t)in plans.items():
            if mode!='原案'and label not in ('四组','钱印月诗','加月诗'):continue
            order=t+([set()]if mode=='未见后置' else [])
            assert sum(map(len,order))==len(U)==len(set.union(*order))
            seed,bound,_=dating(z,ops,order,base=pre)
            assert len(seed)==len(bound)
            cert.extend([mode,label,j,i,y,chars(g),chars(g&seed)]for j,(g,i,y)in enumerate(bound,1))
            rank={x:i for i,p in enumerate(t)for x in p}
            counts=Counter()
            for x,y in sorted(pairs):
                i,j=rank[x],rank[y]
                kind='缺' if max(i,j)==len(t)-1 else '同' if i==j else '顺' if i<j else '逆'
                counts[kind]+=1
                if mode=='原案' and kind in ['顺','逆']:
                    edges.append([label,x,y,names[i],names[j],kind,int((x,y)in R)])
            print(mode,label,len(seed),counts['顺'],counts['逆'],flush=True)
            out.append([mode,label,' '.join(names),' '.join(str(len(p))for p in t),len(seed),len(bound),
                        counts['顺'],counts['逆'],counts['同'],counts['缺'],len(seed&t[-1]),chars(seed)])
            if mode=='原案':
                for x in sorted((set(COIN+SEAL+DEED)|C)&U):
                    touched.append([label,x,names[rank[x]],int(x in seed)])
    check('time19','取法 范围 组次 各组字数 最少 不交组 旧谱顺 旧谱逆 旧谱同 缺 未见起字 一例',out,save)
    check('time19_proof','取法 范围 序 阶段 指定 组员 所取',cert,save)
    check('time19_pairs','范围 甲 乙 甲见 乙见 旧谱比较 原逆',edges,save)
    check('time19_at','范围 字 所见 起字',touched,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
