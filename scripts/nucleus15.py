"""Tight whole-graph counts for the fixed 644 initial identities of v1.13.
No resizing the set or splitting one anonymous identity into several.
"""
import argparse
from return14 import U,read,E,index,strings,check,chars,phases,segments,close,closed_inputs,O as prev,baseline,dating,X,Y,play,C,Counter,defaultdict
from fourteenth import fresh
from pathlib import Path
G={r['字']:r for r in read('gate14')}
K={r['字']:r for r in read('fourteenth') if r['级别']=='待证'}
S={x for x in U if G[x]['例一起字']}
A={x for x in U if G[x]['最少解']!='不用'}
R={t['字']:t['最短另给'] for t in read('return14')if t['最短另给']}
W=S-set('𘁩𗨅')|set('𗴅𗝲')
F={r['甲']:r['先见乙'] for r in read('prior14_groups') if r['版本']=='十三订'and r['形段']=='须全形'}
O=prev|fresh('全')
from loss11 import D,R as ROOT
from twig12 import recover
from loss11 import masks
def blocks14():
    prior={t['组号']:set(t['成员'])for t in read('seed_blocks') if t['模式']=='E'}
    skip={'EB132','EB119','EB299','ES262','EB128','EB311','EO061'}
    skip.update(k for k,t in prior.items() if t<=D|(ROOT&O.keys()))
    held={t['组号']for t in read('seed_blocks')if t['模式']=='E' and t['选择']}-{'EB302'}|{'EO004','EO077'}
    blocks={k:b for k,b in prior.items() if k not in skip and k in held}
    blocks['幸']=set('𘓦𘓧')
    return blocks
B=blocks14()
assert len(B)==len(W) and all(len(b&W)==1 for b in B.values())
rev={x:k for k,b in B.items()for x in b}

# Witness from a search over the two maximal proper ends followed by
# shortening. Only differences from shortest-first need to be specified.
PATCH={s[0]:s[1:]for s in '𗃢𘠐𘦃 𗇸𘫺𘧓 𗈢𘠵𘦽𘣡 𗍌𘡯𘣒 𗍥𘠫𘡤𘢒 𗏂𘢌𘡥 𗐃𘢅𘫱 𗑜𘠒𘫺𘠴 𗓳𘥇𘦼 𗔎𘥔𘧸 𗘮𘡛𘤅𘡃 𗛤𘥥𘡆 𗜍𘣀𘣞 𗝲𘦹𘤋 𗞻𘩣𘦲 𗟅𘣔𘦑 𗨹𘡸𘣈 𗳂𘢻𘡔𘡱 𗵸𘣎𘪼 𗸱𘤏𘣮 𗼁𘠐𘥄𘠒 𗼮𘠛𘤊𘠢 𘄌𘢡𘤺 𘇍𘤛𘠨𘡨 𘈗𘠊𘢏𘢡 𘈢𘥡𘤰 𘊿𘦌𘥉 𘋈𘦐𘤇 𘔹𘧳𘠀𘡃 𘚗𘩍𘦈 𘝷𘪶𘠀𘤄'.split()}

def run(folder,save):
    z=strings(folder)
    ix=index(z)
    assert len(W)==644 and R.keys()<=W and close(z,O,W,set())==U
    full,lost=masks(z,O,W,sorted(W))
    assert full==U
    tests=[]
    choices={}
    def viable(x,no,group):
        good=[]
        for p in sorted(segments(z[x])-{z[x]},key=lambda v:(len(v),v)):
            success=x in recover(z,O,ix,no,set(),p)
            tests.append([group,x,z[x],p,int(success)])
            if success:good.append(p)
        return good
    for x in sorted(W):choices[x]=viable(x,lost[x]|{x},'定例')
    shortest={x:c[0]for x,c in choices.items()if c}
    stuck=W-shortest.keys()
    assert len(stuck)==69
    # A more generous trial. Every minimum contains one member of
    # each disjoint closed block. Give all eligible starts OUTSIDE it.
    ok=closed_inputs(z,O,ix)
    assert all(not ok(x,b)for b in B.values()for x in b)
    base,fail=masks(z,O,A,[chars(B[rev[x]])for x in sorted(stuck)],True)
    assert base==U
    universal=[]
    for x in sorted(stuck):
        b=B[rev[x]]
        h=b|fail[chars(b)]
        alt=chars(u for u in sorted(b&A)if viable(u,h,'放宽'))
        universal.append([x,rev[x],chars(b),chars(b&A),alt,int(not alt)])
    check('nucleus15_bound','原起字 组号 同组 可选 放宽可返 全组仍须整字',universal,save)
    check('nucleus15_test','条件 出处 原形 试段 可返',tests,save)
    # For the two conflicts test even with ALL other starts whole.
    # Only possible fragments are subsets of the tested maxima.
    assert set(choices['𘉧'])=={'𘥼'} and set(choices['𘞻'])<=segments('𘫔𘡎')
    assert set(choices['𘆕'])=={'𘥅'} and R['𗈢']=='𘠛𘠵𘦽'
    assert not set('𘉧𘞻𘆕𗈢')&stuck
    assign=shortest|PATCH
    del assign['𘉧']
    assert all(t in choices[x]for x,t in assign.items()) and len(assign)==574
    assert {x for x in R if assign[x]!=R[x]}=={'𗈢'}
    fixed=assign|R
    del fixed['𘆕']
    assert fixed.items()>=R.items()
    results=[]
    def trial(label,t,goal,ops=O):
        h=play(z,ops,W-t.keys(),t)
        assert len(h)==goal,(label,len(h))
        inputs=[t.get(x,z[x])for x in sorted(W)]
        results.append([label,len(W)-len(t),len(t),sum(map(len,inputs)),len(set(''.join(inputs))),len(h),chars(W-h.keys()),chars(U-h.keys()),' '.join(str(v)for k,v in sorted(Counter(v[0]for v in h.values()).items()))])
        return h
    trial('整字',{},5989)
    trial('原四十九',R,5989)
    trial('各取最短',shortest,5429)
    trial('仅限共末一',{'𘉧':'𘥼','𘞻':'𘫔𘡎'},5965)
    trial('仅限共末二',{'𗈢':R['𗈢'],'𘆕':'𘥅'},5967)
    trial('仍用旧段',assign|R,5967)
    trial('保留四十九',fixed,5989)
    d=trial('改一段',assign,5989)
    no={x:v for x,v in O.items()if x!=Y}
    trial('撤幸',assign,5988,no)
    trial('留幸整字',{x:t for x,t in assign.items()if x!=Y},5989,no)
    check('nucleus15','条件 整字 段 输入总件 输入异件 总得 缺起字 缺字 各轮含零',results,save)
    rows=[]
    for x in sorted(W):
        p=assign.get(x,'')
        rows.append([x,z[x],rev[x],G[x]['最少解'],G[x]['见组'],R.get(x,''),' '.join(choices[x]),fixed.get(x,''),p,
                    len(p)if p else '',len(ix[p]-{x})if p else '',*d[x][:4]])
    check('nucleus15_seed','字 形 组号 地位 初见 旧四十九 单试可用 留旧段 改一段 所给件数 别字所含数 轮次 供者 切位 身份',rows,save)
    check('nucleus15_order','字 轮次 供者 切位 身份 两段',[[x,*d[x]]for x in sorted(d,key=lambda x:(d[x][0],x))],save)
    print('tight',len(stuck)+1,len(stuck)+2,'universal lower',sum(r[-1] for r in universal),len(tests))
    print([(t[0],*t[1:6])for t in results])
    print('singletons',Counter(len(v)for v in assign.values()),'shared',sum(bool(ix[p]-{x})for x,p in assign.items()))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
