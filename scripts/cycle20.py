"""Pay for the six (or fewer) local inputs in the whole graph.
Compare nested hypotheses. The letter codes denote hypotheses, not dates.
"""
from joint20 import E,F,P,new
from ring19 import (A,T,S,U,K,G,strings,chars,engine,optimize,phases,read,check,
                    Path,argparse,Counter,defaultdict)
from ninth import analyze,expand
from itertools import combinations
# Parallel paths are possible; none of these alternatives replaces a transcription.
ADD={'底':{'𗄡':['𗄨𗱑']},'说':{'𗑦':['𗐭𗣃'],'𗔜':['𗐭𗫧']},
     '迫':{'𗁹':['𗙑𗦛']},'压':{'𘇏':['𘒲𘛐']},
     '岭':{'𗼶':['𗼻𗛄'],'𘈙':['𗹭𘁙𗴀']},'刺':{'𗠶':['𗝍𗮍']},'斜':{'𗳕':['𘂜𗦢']},'高':{'𘚄':['𘚅𗴀']}}
def ops(names='',ext=False):
    rules=(T|{'𗂌':new['𗂌']})if ext else new.copy()
    for k in '底'+names:
        for x,v in ADD[k].items():rules[x]=rules[x]+v
    return rules
def local(names):
    p={x:[(a,'')for a in b]for x,b in ops(names,True).items()}
    lv,cond,b,keys,_=analyze(p)
    return cond,b,keys or ['']
def trials():
    return ['','说','说迫','说迫压','说迫压岭','说迫压岭刺','说迫压岭刺斜','说迫压岭刺斜高']

def run(folder,save):
    z=strings(folder)
    rows=[];summary=[];cert=[];order=[];supply=[];traces=[];options=[]
    for r in range(8):
        for combo in combinations('说迫压岭刺斜高',r):
            name=''.join(combo)
            cond,b,keys=local(name)
            options.append([name or '底',len(cond),len(b),chars(b),len(keys[0]),len(keys),chars(set.intersection(*map(set,keys)))])
    for name in trials():
        cond,b,keys=local(name)
        tag=name or '底'
        c=ops(name,True)
        p={x:[(a,'')for a in v]for x,v in c.items()}
        issued=[]
        for x in sorted(c):
            order.append([tag,x,' '.join(c[x]),cond.get(x,''),sum(x in k for k in keys)])
        for i,key in enumerate(keys,1):
            h=expand(p,p.keys()-set(key))|dict.fromkeys(key,0)
            assert h.keys()==p.keys()
            issued.append([i,key,chars({x for x in key if G[x]['最少解']=='必给'}),max(h.values())])
        print(tag,len(cond),len(keys),flush=True)
        for label,strict in [('十四',F),('四百九',set(T)),('通取',set())]:
            env=engine(z,strict,overrides=ops(name))
            root={'𗷊'}&strict
            groups=defaultdict(list)
            for i,k,f,r in issued:
                groups[chars(set(k)&set('𗑦𗔜𘇎𘇏'))if strict else ''].append((i,k,f,r))
            for g,vals in groups.items():
                fixed=(set(vals[0][1])&strict)|root
                seed,proof,_=optimize(z,env,[U],fixed,strict-fixed)
                outside=seed-strict
                assert len(outside)==len(proof)
                for j,(a,w,_,_)in enumerate(proof,1):
                    cert.append([tag,label,g,j,chars(a),chars(w),chars(outside&w)])
                supply.append([tag,label,g,len(outside),chars(outside-S),chars(S-outside),chars(root)])
                for i,k,f,r in (vals if strict else [(0,'','',0)]):
                    key=set(k)
                    assert all(not a&(key|root)and a-strict==w for a,w,_,_ in proof)
                    paid=outside|root|key
                    h=env[0](paid)
                    assert h.keys()==U and len(paid)==len(proof)+len(key)+len(root)
                    if strict:assert all(h[x][1]in c[x] for x in F-key)
                    for x in sorted(F|set('𗣃𗤲𗐭𗦛𗙑𘛐𘒲𗆹𗅌𗼻𗛄𗝍𗮍𗴀𗹭𘁙𘂜𗦢𘚅')):
                        j,a,t=h[x];traces.append([tag,label,i,x,j,a,t])
                    rows.append([tag,label,i,k,g,len(key),len(outside),len(root),len(paid),max(h[x][0]for x in F),sum(h[x][0]for x in F),r])
            costs=Counter(t[8]for t in rows if t[:2]==[tag,label])
            best=[set(t[3])for t in rows if t[:2]==[tag,label]and t[8]==min(costs)]
            summary.append([tag,label,len(cond),len(b),chars(b),len(keys[0]),len(keys),min(costs),len(best),chars(set.intersection(*best)),' '.join(str(v)+'×'+str(n)for v,n in sorted(costs.items()))])
            print(label,summary[-1][-4:],flush=True)
    check('cycle20','增案 范围 例 起字 两处 整给 另给圈外 另给表外缺口 最少 十四末轮 十四轮次和 仅本批末轮',sorted(rows),save)
    check('cycle20_summary','增案 范围 已通 仍待 互待组 最少起字 选法 下限 最省例 最省皆取 整字数与例数',summary,save)
    check('cycle20_orders','增案 字 可用诸案 轮次 入选',order,save)
    check('cycle20_options','独立选案 已通 仍待 互待组 起字 例数 共取',options,save)
    check('cycle20_supply','增案 范围 两处 圈外数 旧例添 旧例减 另给',supply,save)
    check('cycle20_cert','增案 范围 两处 组号 闭组 可选 取字',cert,save)
    check('cycle20_path','增案 范围 例 字 轮次 供字 切位',sorted(traces),save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
