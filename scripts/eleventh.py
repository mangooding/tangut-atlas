"""Eleventh review. Test both the preferred single-source and the expanded readings."""
import argparse
from collections import Counter
from loss11 import R,T,read,check,U,chars
from tenth import OLD,NEW,pool
from ninth import analyze,expand

FILES=['gap11_cases','hard11_cases','lex11_cases']
CASES={r['字']:(k,r)for k in FILES for r in read(k)}
ALT={'𘖡':'𘖩𘖮','𘇾':'𘈂','𘅈':'𘀮'}
def fresh(level):
    d={}
    for x,(tab,t) in CASES.items():
        if level=='留取' and t['级别']!='留取':continue
        if level=='双取' or x not in ALT:d[x]=[t['供字']]
        elif level=='单取' and x!='𘖡':d[x]=[ALT[x]]
        else:d[x]=[t['供字'],ALT[x]]
    return d

def run(save):
    assert len(T)==117 and len(CASES)==sum(len(read(k))for k in FILES)==22
    assert CASES.keys()<=T.keys()
    groups=[('gap11_scan','按语'),('hard11_notes','考按'),('lex11_scan','考按')]
    notes={t['字']:(k,t[n])for k,n in groups for t in read(k)}
    assert set(notes)==set(T) and sum(len(read(k))for k,n in groups)==117
    rare={t['字']:t['考按']for t in read('hard11_rare')}
    assert len(rare)==8
    cases=fresh('全')
    assert all(x not in v and len(set(v))==len(v) and set(v)<=U for x,opts in cases.items() for v in opts)
    rows=[]
    for x,t in sorted(T.items()):
        kind,take=CASES.get(x,('',{}))
        src,detail=notes[x]
        assert detail or take
        rows.append([x,t['分组'],t['构件序'],t['四栏'],t['上轮所缺'],'是' if x in R else '',
                     take.get('级别','待证'),take.get('途径',''),' '.join(cases.get(x,[])),
                     *[take.get(k,'')for k in ('取法','依据','限制')],kind or src,detail,rare.get(x,'')])
    check('eleventh','字 分组 构件序 四栏 原所缺 原无式 级别 途径 供字 取法 依据 限制 依表 核查 少证另按',rows,save)
    print('counts',Counter((r[1],r[6])for r in rows),'remain',Counter(r[4]for r in rows if r[6]=='待证'))
    print('picked',Counter((r[5],r[6])for r in rows),'donors',Counter(len(t[0])for t in cases.values()))
    old=OLD|NEW
    group={r['字']for r in read('tenth_order')}
    assert group==old.keys()|T.keys()
    steps=[]
    cycles=[]
    keys=[]
    for k in ['旧','留取','双取','单取','全']:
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
    check('eleventh_keys','取法 例号 另给 轮数分布',keys,save)
    check('eleventh_cycles','取法 有案 组外起步 再给无案 仍阻 最少 选法 必选 选法共有先后',cycles,save)
    order=[]
    for x in sorted(group):
        order.append([x,'旧' if x in old else '新' if x in cases else '未拟',' '.join(ops.get(x,())),*[t.get(x,'')for t in steps]])
    check('eleventh_order','字 组 供字 旧 留取 双取 单取 全',order,save)
    print('still blocked',cycles[-1][4])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    run(p.parse_args().write)
