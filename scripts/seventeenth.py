"""Combine the new case lists, retaining the seventeenth-round cohort."""
from collections import Counter
import argparse
from pieces16 import U,chars
from loss11 import check,read
from tenth import pool
from ninth import analyze,expand
FILES=['hard17','lex17']
T={r['字']:r for r in read('sixteenth')if r['级别']=='待证'}
G={r['字']:r for r in read('gate16')}
CASES={r['字']:(k,r)for k in FILES for r in read(k+'_cases')}

def fresh(level):
    return {x:r['供字'].split()for x,(_,r) in CASES.items()if level=='全'or r['级别']=='留取'}

def run(save):
    assert len(T)==21 and len(CASES)==sum(len(read(k+'_cases'))for k in FILES)
    rows=[]
    for k in FILES:
        notes=read(k+'_notes')
        expected={x for x,t in T.items()if (t['分组']!='余')==(k=='hard17')}
        assert len(notes)==len(expected)and {r['字']for r in notes}==expected
        for r in notes:
            x=r['字']
            h,v=CASES.get(x,(k,{}))
            assert h==k and r['考按'] and (not v or v['级别']in ('留取','宽取'))
            t=T[x]
            rows.append([x,t['分组'],t['构件序'],t['四栏'].replace('??<sub>?</sub>0','—'),t['原所缺'],'是'if G[x]['无式']=='1'else '',
                         v.get('级别','待证'),*[v.get(n,'')for n in ('途径','供字','取法','依据','限制')],
                         k+('_cases'if v else '_notes'),r['考按']])
    check('seventeenth','字 分组 构件序 四栏 原所缺 原无式 级别 途径 供字 取法 依据 限制 依表 核查',sorted(rows),save)
    print('counts',Counter((r[1],r[6])for r in rows),'remain',Counter(r[4]for r in rows if r[6]=='待证'))
    old={r['字']:r['供字'].split()for r in read('sixteenth_order')if r['供字']}
    group={r['字']for r in read('sixteenth_order')}
    cases=fresh('全')
    assert group==old.keys()|T.keys() and cases.keys()<=T.keys()
    assert all((len(v)>=1) and x not in v and len(set(v))==len(v)and set(v)<=U for x,opts in cases.items()for v in opts)
    steps=[]
    cycles=[]
    keys=[]
    for k in ['旧','留取','全']:
        ops=old if k=='旧' else old|fresh(k)
        rules={x:[(u,'')for u in opt]for x,opt in ops.items()}
        free,known,blocked,choices,counts=analyze(rules)
        levels=pool((U|{'𘈥'})-group,ops)
        assert set(free)==levels.keys()&group
        steps.append(levels)
        forces=chars(set.intersection(*map(set,choices)))
        must=' '.join(sorted(x+y for (x,y),n in counts.items()if n==len(choices)))
        cycles.append([k,len(ops),len(free),len(known),chars(blocked),len(choices[0]),len(choices),forces,must])
        for i,c in enumerate(choices,1):
            when=expand(rules,ops.keys()-set(c))
            assert len(when)+len(c)==len(ops)
            levels2=Counter(when.values())
            keys.append([k,i,c,' '.join(str(levels2[i])for i in sorted(levels2))])
        print(k,len(ops),Counter(free.values()),len(known),len(choices),forces,len(must.split()))
    check('seventeenth_keys','取法 例号 另给 轮数分布',keys,save)
    check('seventeenth_cycles','取法 有案 组外起步 再给无案 仍阻 最少 选法 必选 选法共有先后',cycles,save)
    order=[]
    for x in sorted(group):
        order.append([x,'旧' if x in old else '新' if x in cases else '未拟',' '.join(ops.get(x,())),*[t.get(x,'')for t in steps]])
    check('seventeenth_order','字 组 供字 旧 留取 全',order,save)
    print('still blocked',cycles[-1][4])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    run(p.parse_args().write)
