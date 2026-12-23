"""Nine individual changes, their power set, and complete forward witnesses."""
from cycle20 import ops,trials,ADD,expand,F,T,S,U,chars,strings,engine,optimize,read,check,Path,argparse
from joint20 import plans
def run(folder,save):
    z=strings(folder)
    start=ops('',True)
    extra={x:q for g in trials()[-1] for x,q in ADD[g].items()}
    assert len(extra)==9 and set(extra)<=F
    rows=[];win=[]
    for i in range(512):
        new={x:start[x]+extra[x]for j,x in enumerate(extra) if i>>j&1}
        p={x:[(u,'')for u in v]for x,v in (start|new).items()}
        h=expand(p,p.keys())
        miss=p.keys()-h.keys()
        assert miss<=F
        rows.append([i,len(new),chars(new),len(h),chars(miss)])
        if not miss:win.append(new)
    minimum=min(map(len,win))
    assert minimum==7
    compare=[]
    for name in ['压','说迫岭刺斜高']:
        env=engine(z,set(),overrides=ops(name))
        seed,proof,_=optimize(z,env,[U],set(),set())
        assert len(seed)==len(proof) and env[0](seed).keys()==U
        assert seed==S-({'𘇏'}if name=='压'else set())
        for i,(g,w,j,x)in enumerate(proof,1):
            compare.append([name,len(seed),chars(S-seed),i,chars(g),chars(g&seed)])
    check('route20_swap','通取增案 最少 例一减 组号 闭组 先给',compare,save)
    out=[];paths=[];proofs=[]
    for changes in win:
        if len(changes)!=minimum:continue
        trial=ops()|changes
        close=engine(z,F,overrides=trial)[0]
        seed=S-set('𗑦𘇏')|{'𗤲'}
        h=close(seed)
        out.append([chars(changes),len(seed),len(h),chars(U-h.keys()),max(j for j,a,t in h.values())])
    for name in ('无年代','后序纸券'):
        rules=ops(trials()[-1])
        env=engine(z,F,overrides=rules)
        if name=='无年代':
            seed=S-set('𗑦𘇏')|{'𗤲'}
            tags,order=['全'],[U]
        else:
            tags,order=plans(folder)[name]
            seed,proof,_=optimize(z,env,order,set(),F)
            assert len(seed)==len(proof)
            for i,(b,w,j,x)in enumerate(proof,1):
                proofs.append([i,j,x,chars(b),chars(w),chars(w&seed)])
        assert not seed&F
        have=set()
        for i,g in enumerate(order):
            ban=set().union(*order[i+1:-1])
            h=env[0](seed,ban)
            assert g<=h.keys()
            for x,(j,a,t)in sorted(h.items(),key=lambda it:(it[1][0],it[0])):
                if x in have:continue
                assert set(a)<=have and x not in ban and all(h[u][0]<j for u in a)
                if x in F:assert a in rules[x] and t=='案'
                if t=='给':assert x in seed and j==0
                elif t=='案':assert a in rules[x]
                else:
                    v=z[x];k=int(t)
                    assert v[:k] in z[a[0]] and v[k:] in z[a[1]] and a[0]!=a[1]
                have.add(x)
                paths.append([name,x,z[x],tags[i],i+1,j,a,t,int(x in F)])
        assert have==U
        print(name,len(seed),len(have),[(t[1],t[3],t[5],t[6]) for t in paths if t[0]==name and t[-1]],flush=True)
    print(len(win),minimum,out)
    check('route20','范围 字 形 一例写成 阶段 轮次 供字 切位 十四字',paths,save)
    check('route20_proof','号 阶段 指定 闭组 可选 给字',proofs,save)
    check('route20_cases','号 添数 替代字 接通 仍待',rows,save)
    check('route20_min','替代字 整给 已通 仍待 最末',out,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
