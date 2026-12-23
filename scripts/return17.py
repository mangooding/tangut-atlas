"""Fixed identities after thirteen further changes. Keep the earlier rules for comparison."""
from pieces16 import U,O,W,H,p,D,N,K,Counter,chars,strings,index,segments,play,Path,read,check,argparse
from sixteenth import fresh as f16
from seventeenth import fresh
from twig12 import recover
from loss11 import masks

def run(folder,save):
    z=strings(folder)
    ix=index(z)
    ops=O|f16('全')|fresh('全')
    w=W-set('𗊲𗓧𗗭𗝉𗳰𘈾𗈖𗬱𘐺𘝝𗃧')
    b,t=masks(z,ops,w,sorted(w))
    assert b==U and len(w)==632
    opts={x:[v for v in sorted(segments(z[x])-{z[x]},key=lambda v:(len(v),v))
            if x in recover(z,ops,ix,t[x]|{x},set(),v)]for x in sorted(w)}
    hold={x for x in w if not opts[x]}
    assert hold==H-{'𘉧'}|{'𘗧'} and len(hold)==68
    assert opts['𘉧']==['𘥼'] and set(opts['𘞻'])=={'𘫔','𘫔𘡎'}
    tests=[]
    def test(name,whole,frag,remove=''):
        active={x:v for x,v in ops.items() if x not in remove}
        d=play(z,active,whole,frag)
        lost=U-d.keys()
        ids=whole|frag.keys()
        assert not whole&frag.keys()
        parts=[frag.get(x,z[x])for x in sorted(ids)]
        counts=Counter(r[0]for r in d.values())
        tests.append([name,remove,len(whole),len(frag),len(ids),sum(map(len,parts)),len(set(''.join(parts))),
            len(d),chars(ids&lost),chars(lost),' '.join(str(counts[i])for i in sorted(counts))])
        return d
    assert len(test('合禁一对',w-set('𘉧𘞻'),{'𘉧':'𘥼','𘞻':'𘫔𘡎'}))<len(U)
    assert len(test('起字整给',w,{}))==len(U)
    loose={x:v for x,v in p.items() if x in w}
    hole=test('撤十一段',H,loose)
    print('hole',len(hole),chars(w-hole.keys()))
    new={x:v for x,v in loose.items()if x!='𘗧'}
    assert all(v in opts[x]for x,v in new.items())
    d=test('改给整形',w-new.keys(),new)
    assert d.keys()==U
    order=sorted(d,key=lambda x:(d[x][0],x))
    check('return17_order','字 轮次 供者 切位 身份 所取',[[x,*d[x]] for x in order],save)
    check('return17_seed','字 形 原段 改给 单试可用 单试须整 他字有此段 轮次 供字 切位 身份',[
        [x,z[x],p.get(x,''),new.get(x,''),' '.join(opts[x]),int(x in hold),
         len(ix[new[x]]-{x})if x in new else '',*d[x][:4]] for x in sorted(w)],save)
    must=[]
    for x in sorted(set(fresh('全'))|{'𘓧'}):
        if len(test('撤一案',w-new.keys(),new,x))<len(U):must.append(x)
    test('只留有缺案',w-new.keys(),new,chars(set(fresh('全'))-set(must)))
    test('容许多一处',H,new|{'𗗭':p['𗗭'],'𘗧':p['𘗧']})
    test('留幸整字',w-new.keys()|{'𘓧'},{x:v for x,v in new.items()if x!='𘓧'},'𘓧')
    check('return17','条件 撤案 整字 形段 输入数 字件总数 字件种数 字数 缺起字 缺字 逐轮含零',tests,save)
    print('fixed',len(hold)+1,len(new),len(N&new.keys()),len(set(new.values())))
    print([(r[0],r[1],r[2:8])for r in tests if r[0]!='撤一案'or r[7]<5989])
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,required=True)
    parser.add_argument('--write',action='store_true')
    if not __debug__:parser.error('Assertions required')
    a=parser.parse_args()
    run(a.inputs,a.write)
