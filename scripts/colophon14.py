"""Integrate the 1188 colophon only. An undated copy does not set a deadline."""
import argparse
from pathlib import Path
from return14 import U,G,E,T,O,phases,chars,strings,index,dating,baseline,closed_inputs,read,check
from fourteenth import fresh
# Synonyms ms. A, IOM RAS Tang. 24/1, 32B4. Zaytsev and West p.347 n.7.
DATE='𘀗𘑨𗍗𘂶𗰗𗢭𗤒𘕕𗼑𗰭𗏁𗾞𘃪'
# Scribe's name, not a date. West, Grains of Gold, IOM RAS Tang.30 Inv.741.
NAME='𘁂𗰔𘄒𘎑𗯿'
def study(folder,save):
    z=strings(folder)
    ix=index(z)
    m=phases()
    assert set(DATE+NAME)<=U and len(DATE)==13 and DATE[4]!=DATE[9]
    rows=[]
    for k,t in [('同义32B4',DATE),('碎金抄者',NAME)]:
        for i,x in enumerate(t,1):
            rows.append([k,i,x,z[x],G[x]['见组'],int(x in T),chars(a for a,b in E if b==x),chars(b for a,b in E if a==x)])
    check('colophon14_at','位置 序 字 形 四组 本轮 逆见甲 逆见乙',rows,save)
    d=set(DATE)-set.union(*m[:3])
    print('advance',chars(d&m[3]),chars(d&m[-1]),[(v[2],v[4])for v in rows[:13]])
    trials=[]
    for ed,o in [('十二订',O),('十三订',O|fresh('全'))]:
        ok=closed_inputs(z,o,ix)
        groups={b for b in baseline()if all(not ok(x,b)for x in b)}|{frozenset('𘓦𘓧')}
        pairs={(r['甲'],r['乙'])for r in read('gate13_pairs'if ed=='十二订'else 'gate14_pairs') if r[ed]=='1'}
        for mode,a in [('原四组',m),('加入同义',[*m[:3],d,m[3]-d,m[4]-d])]:
            s,p,_=dating(z,o,a,base=groups)
            assert len(s)==len(p)
            rank={x:i for i,b in enumerate(a)for x in b}
            assert rank.keys()==U and sum(map(len,a))==len(U)
            rev={x+y for x,y in pairs if rank[y]<rank[x]<len(a)-1}
            forward={x+y for x,y in pairs if rank[x]<rank[y]<len(a)-1}
            trials.append([ed,mode,' '.join(str(len(g))for g in a),len(s),len(p),len(forward),len(rev),
                ' '.join(sorted(rev-{x+y for x,y in E})),' '.join(sorted({x+y for x,y in E}-rev)),chars(s)])
            print(trials[-1][:-1],flush=True)
    check('colophon14','版本 取样 分组末组未见 最少 不交组 顺 逆 新逆见 撤逆见 起字',trials,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    study(a.inputs,a.write)
