"""Compare attested component use and alternative starts for the Guazhou date."""
from gate18 import (argparse,Path,read,check,U,O,fresh,chars,phases,strings,schedule)
from nucleus15 import close
from hand18 import DATE
from hand17 import ode
from colophon14 import DATE as col

def run(folder,save):
    z=strings(folder)
    ops=O|fresh('全')
    g={r['字']:r for r in read('gate18')}
    roots={t['字']:t for t in read('hand18_heads') if t['组']=='单件'}
    whole={t['字']:t['位置']for t in read('hand18_whole') if t['整作旁']=='1'}
    sounds=read('roots17_sound')
    eq={(t['甲'],t['乙']) for t in read('gate18_pairs') if t['十七订']=='1'}
    out=[]
    for x,t in sorted(roots.items()):
        same={p['乙']for p in sounds if p['甲']==x}
        have=whole.get(x,'')
        status='整作旁' if have else '另举例' if int(t['可取数']) else '只列件' if t['各件序']!='·' else '未对上'
        out.append([x,z[x],status,have,t['各件序'],t['可取例字'],chars(same),chars(y for y in same if (x,y)in eq),
                    g[x]['见组'],g[x]['牵连数'],g[x]['牵连字']])
    assert len(out)==28
    check('root18','字 件 书中用法 整旁格 另列序 例字 同切四音同 兼须经 原先见 牵连数 牵连字',out,save)
    print({a:chars(t[0]for t in out if t[2]==a) for a in sorted({t[2]for t in out})})
    print([(t[0],t[2],t[6],t[7])for t in out if t[6]])
    m=phases()
    f=set(DATE)-set.union(*m[:3])
    a,b=ode(folder)
    p=(set(a+b)&U)-set.union(*m[:3])-f
    c=set(col)-set.union(*m[:3])-p-f
    late=[*m[:3],f,p,c,m[3]-p-c-f,m[4]-p-c-f]
    rows=[];paths=[]
    for name,groups in [('四组',m),('加月诗',late)]:
        cert=[t for t in read('date18_proof') if t['取法']==name]
        seeds={t['所取']for t in cert}
        h,=[r for r in cert if r['指定字']=='𗴴']
        assert sum(map(len,groups))==len(U)==len(set.union(*groups))
        assert len(seeds)==len(cert) and h['所取']=='𗂌'
        for x in h['成员']:
            start=seeds-{'𗂌'}|{x}
            missing=0
            for i,batch in enumerate(groups,1):
                got=close(z,ops,start,set().union(*groups[i:-1]))
                if batch-got:
                    missing=i
                    break
            rows.append([name,x,len(start),missing or '',chars(batch-got),len(got),int('𗴴'in got)])
            if name=='四组' and not missing:
                witness,ordr=schedule(z,ops,start,m)
                assert ordr['𗴴']<ordr['𘝵']
                for item in witness:
                    if item[0] in h['成员']+'𘝵':paths.append([x,*item])
        print([v[:4] for v in rows if v[0]==name])
    check('root18_swap','组别 改给 起字数 首阻组 本组缺 至此得字 已得乐',rows,save)
    check('root18_path','先给 字 首见 生成阶段 阶段内轮次 供字 切位 取法',paths,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
