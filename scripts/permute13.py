"""All permutations of the four source samples, including reassigning first hits.
The dates are fixed historically. These permutations are model diagnostics only.
"""
import argparse
from itertools import permutations
from pathlib import Path
from epoch13 import U, S, G, O, P, E, dating, strings, phases, chars, read, check

def run(folder,save):
    z=strings(folder)
    hits={}
    for r in read('early10'):
        hits[r['字']]=[r['瓜司名']or r['瓜年号'],r['碑段'],r['牌日期'],
                   any(r[k]for k in ('珠正文夏词','珠正文左注','珠俄影夏词','珠俄影左注'))]
    text='瓜碑牌珠'
    rows=[]
    for idx in permutations(range(4)):
        ord0=''.join(text[i]for i in idx)
        rank={x:next((j for j,i in enumerate(idx)if v[i]),4)for x,v in hits.items()}
        order=[{x for x in U if rank[x]==i}for i in range(5)]
        reverse={(x,y)for x,y in P if rank[y]<rank[x]<4}
        normal={(x,y)for x,y in P if rank[x]<rank[y]<4}
        seed,pr,_=dating(z,O,order)
        if ord0==text:assert reverse==E and order==phases() and len(seed)==665
        assert len(seed)==len(pr)
        rows.append([ord0,*map(len,order[:4]),len(normal),len(reverse),len(set(x for x,y in reverse)),
                     len(seed),len(pr),chars(seed-S),chars(S-seed)])
    check('permute13','文献序 第一组 第二组 第三组 第四组 顺见 逆见 逆见各甲 最少 不交组 新取 撤去',rows,save)
    print('sorted',sorted((r[8],r[0],r[6])for r in rows))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
