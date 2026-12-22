"""Separate model sensitivity to the proposed readings for 尾, 梁 and 幸."""
import argparse
from pathlib import Path
from epoch13 import U,S,O,chars,check,strings,index,closed_inputs,baseline,dating,phases
from thirteenth import fresh

def run(folder,save):
    z=strings(folder)
    ix=index(z)
    new=fresh('全')
    other={k:v for k,v in new.items()if k not in '𘓧𗳐𘟕'}
    rows=[]
    for name,add in [('旧',{}),('只留取',fresh('留取')),('另十五',other),
                     *[(k,{k:new[k]}) for k in '𘓧𗳐𘟕'],
                     *[('去'+k,{x:v for x,v in new.items() if x!=k})for k in '𘓧𗳐𘟕'],('十八',new)]:
        ops=O|add
        ok=closed_inputs(z,ops,ix)
        base={b for b in baseline() if all(not ok(x,b)for x in b)}
        if '𘓧' in ops:
            b=frozenset('𘓧𘓦')
            assert all(not ok(x,b)for x in b)
            base.add(b)
        out=[name,chars(add)]
        for order in [[U],phases()]:
            s,p,_=dating(z,ops,order,base=base)
            assert len(s)==len(p)
            out.extend((len(s),len(p),chars(s-S),chars(S-s)))
        rows.append(out)
        print(name,out[2],out[6],flush=True)
    check('sensitivity13','选案 新案 最少 不交组 新取 撤去 依序最少 依序不交组 依序新取 依序撤去',rows,save)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
