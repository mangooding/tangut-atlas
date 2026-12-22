"""Which of the 14 reversed groups resist all proper earlier pieces?
A separator not in the alphabet puts all proper substrings into one source.
"""
from return14 import U,S,G,E,X,Y,C,O,index,strings,closed_inputs,phases,baseline,dating,chars,check,read,segments
from fourteenth import fresh
from pathlib import Path
import argparse

def test(path,save):
    z=strings(path)
    assert all('|'not in q for q in z.values())
    # A prefix with the last sign removed, and a suffix without
    # the first sign, together contain every strict substring.
    proper={x:q[:-1]+'|'+q[1:]for x,q in z.items() if len(q)>1 and G[x]['见组']}
    for x,s in proper.items():
        assert {p for p in segments(s) if '|'not in p}==segments(z[x])-{z[x]}
    reformed={r['字']:r['最短另给']for r in read('return14')if r['最短另给']}
    old={r['甲']:r['还段'] for r in read('contrary12')}
    short={x:f for x,f in old.items()if len(f)<len(z[x])}
    five=old.keys()-short.keys()-{'𘝻'}
    ten=short|{'𗅠':'𘤘𘠴','𗜆':'𘪸'}
    twin=short|{'𗅠':'𘤘𘠴','𗨞':'𘪸'}
    assert len(five)==5 and len(ten)==len(twin)==10
    for x,s in (ten|twin).items():assert s in z[x] and s!=z[x]
    settings=[('无',{}),('旧53',C),('返49',reformed),('十段甲',ten),('十段乙',twin),
              ('全局部',proper),('十段补五',ten|{x:z[x]for x in five}),('全形',z)]
    cases=[]
    proof=[]
    back=[]
    ix=index(z)
    for ed,o in [('十二订',O),('十三订',O|fresh('全'))]:
        ok=closed_inputs(z,o,ix)
        base={g for g in baseline()if all(not ok(c,g)for c in g)}|{frozenset(X+Y)}
        for mode,loans in settings:
            d,pr,_=dating(z,o,phases(),base=base,loans=loans)
            assert len(d)==len(pr)
            print(ed,mode,len(d),flush=True)
            code=' '.join(x+loans[x]for x in sorted(loans)) if len(loans)<60 else mode
            cases.append([ed,mode,len(d),len(pr),chars(d-S),chars(S-d),code])
            if mode=='全局部':
                # These groups remain closed even if every other graph
                # outside the group and the single late donor is given.
                blocked={}
                for x in sorted(five):
                    can=closed_inputs(z,o,index(z|{'*':proper[x]}))
                    b,=[g for g,_,_ in pr if any((x,y)in E for y in g)]
                    assert x not in b and all(not can(y,b|{x})for y in b)
                    blocked[x]=b
                for j,(b,i,y)in enumerate(pr,1):
                    proof.append([ed,j,chars(b),i,y,chars(b&d),chars(x for x in five if b==blocked[x])])
                assert len(set(blocked.values()))==5
        for x in sorted(old):
            what='须全形'if x in five else '另字可出'if x=='𘝻'else '可取局部'
            back.append([ed,x,chars(y for a,y in E if a==x),z[x],old[x],what,chars(blocked.get(x,())),
                         C.get(x,''),reformed.get(x,''),chars(ix[old[x]])])
    check('prior14','版本 预给 最少 不交组 新取 撤去 所给或类',cases,save)
    check('prior14_groups','版本 甲 先见乙 甲形 旧所需 形段 仍闭 原短段 回造段 旧段所有供者',back,save)
    check('prior14_proof','版本 号 成员 截止阶段 指定字 例取 仍须全形的甲',proof,save)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    test(a.inputs,a.write)
