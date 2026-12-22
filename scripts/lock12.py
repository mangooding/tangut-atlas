"""Confront the attestation order with omissions of whole groups, not just single donors."""
import argparse
from pathlib import Path
from collections import Counter,defaultdict
from twig12 import G,E,P,B,T,index,maximum,read,check,chars,U,rules,strings,segments,recover
from twelfth import fresh
from contrary12 import sources
from revisit import inputs

def close(z,ops,initial,forbid):
    got=set(initial)-forbid
    todo=U-got-forbid
    stores=defaultdict(set)
    front=got
    while front:
        for x in front:
            for s in segments(z[x]):
                if len(stores[s])<2:stores[s].add(x)
        front=set()
        for x in todo:
            s=z[x]
            for j in range(1,len(s)):
                a,b=stores[s[:j]],stores[s[j:]]
                if a and b and len(a|b)>1:
                    front.add(x)
                    break
            else:
                if any(set(v)<=got for v in ops.get(x,())):front.add(x)
        todo-=front
        got|=front
    return got

def audit(folder,save):
    z,r,l,words,e=inputs(folder)
    ix=index(z)
    vals,wh=sources(folder)
    current={r['字']:r for r in read('gate12')}
    new={(r['甲'],r['乙'])for r in read('gate12_pairs')if r['十一订']=='1'}
    early={r['字']:r for r in read('early10')}
    ans=[]
    fixed='𘙦'
    cluster=ix['𘤘𘠴']
    six={x for x in cluster if G[x]['见组']=='珠'}
    assert len(six)==6 and len(cluster)==13
    hold=[]
    tt=[]
    for version,ops,starts,edges in [('十订',rules(),maximum,P),('十一订',rules()|fresh('全'),{x for x in U if current[x]['最少解']!='不用'},new)]:
        for mode in ('原','去左注','仅正文','试读'):
            rank={}
            for x,t in early.items():
                hits=[x in ('𗽝𗉔𘒏𗦳𗅂'if mode=='试读'else '𗽝𗉔𘒏𗧼𗅂')or t['瓜年号'],t['碑段'],t['牌日期'],
                      t['珠正文夏词']or (mode!='仅正文'and t['珠俄影夏词'])or
                      (mode not in ('去左注','仅正文')and(t['珠正文左注']or t['珠俄影左注']))]
                rank[x]=next((i for i,h in enumerate(hits,1)if h),0)
            for i,phase in enumerate('瓜碑牌',1):
                forbid={x for x in U if rank[x]>i}
                need={x for x in U if rank[x]==i}
                got=close(z,ops,starts,forbid)
                single={y for x,y in edges if x in forbid and y in need}
                lost=need-got
                assert single<=lost
                ans.append([version,mode,phase,len(forbid),len(need),len(lost),chars(single),chars(lost-single)])
                if mode=='原' and i==2:
                    assert lost-single=={fixed}
                    group=U-close(z,ops,starts,six)
                    for u in sorted(six):
                        assert fixed in group
                        one=recover(z,ops,ix,group,six-{u},plus=u)
                        permit=close(z,ops,starts,six-{u})
                        hold.append([version,u,chars(group),int(fixed in one),int(fixed in permit),int(u in starts),chars(cluster&permit)])
                    print(version,'joint six',chars(group),[v[1]for v in hold if v[-3]and v[0]==version])
    check('lock12','版本 取样 早组 禁用数 本组数 未得数 逐字禁用已见 合禁才见',ans,save)
    print('combined',ans[-12:])
    check('lock12_six','版本 放回 禁六字所失 直接给可得 仅解禁可得 可起 仅解禁同尾可得',hold,save)
    for x in sorted(cluster):
        t=early[x]
        refs=[str(i+1) for i,v in enumerate(words)if x in v['word']]
        tt.append([x,z[x],'/'.join(v or '—'for v in vals[x]),G[x]['见组'],t['碑段'],t['珠正文夏词'],t['珠正文左注'],
                   t['珠俄影夏词'],t['珠俄影左注'],G[x]['最少解'],current[x]['最少解'],int(x in T),' '.join(refs)])
    check('lock12_family','字 构件序 四栏 见组 碑段 珠夏词 珠左注 俄影夏词 俄影左注 十订 十一订 入95 词序',tt,save)
    assert vals['𗌝']==vals[fixed] and all(vals[fixed])
    assert words[12055]['word']=='𘀎𘙦' and words[2292]['word']=='𗌝𗰝'
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    audit(a.inputs,a.write)
