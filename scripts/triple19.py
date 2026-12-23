"""Separate individual priority pairs from a genuinely joint constraint.
All lower bounds allow each early head its own independent schedule.
All upper bounds use a single schedule withholding the union.
"""
from ring19 import A,S,R,U,G,strings,engine,optimize,read,check,chars,Path,argparse
from itertools import combinations

def run(folder,save):
    z=strings(folder)
    base='𗡼'
    B=set('𗎊𘔺𘘡')
    X={x for x,y in R}
    Y={y for x,y in R}
    plus=S|{t['只添']for t in read('reverse19_union')if t['所限甲']!='𘝵'}
    assert len(plus)==646 and G[base]['见组']=='碑'and all(G[x]['见组']=='珠'for x in B)
    assert not B&X and base not in Y
    cert=[];summary=[];test=[];trace=[]
    for label,new,also in [('原案',False,False),('兼静',True,False),('兼静兼逆',True,True)]:
        env=engine(z,set(),overrides={'𗂌':A['𗂌']+['𗃎𗕓𗄎']}if new else None)
        ref=plus if also else S
        lo,high=(646,647)if also else(629,630)
        other=X if also else set()
        targets=Y|{'𗵐'} if also else set()
        # Even separate tests for single pairs incur at least the
        # 17 unbroken disjoint blocks. Require the original 29+1 too.
        arr=[{base}]+([{b for a,b in R if a==x}for x in sorted(X)]if also else [])+[U]
        bans=[B]+([{x}for x in sorted(X)]if also else [])+[set()]
        paid,proof,_=optimize(z,env,arr,set(),set(),ref=ref,barriers=bans)
        assert len(proof)==len(paid)==high and env[0](ref).keys()==U
        # Remove the sole joint block: all the other disjoint
        # obstructions remain, proving the lower bound in every other row.
        assert sum(i==1 for _,_,i,_ in proof)==1 and high==lo+1
        for j,(g,_,i,x)in enumerate(proof,1):
            cert.append([label,j,chars(bans[i-1]),x,chars(g),chars(g&paid)])
        for n in range(4):
            for h in combinations(sorted(B),n):
                ban=other|set(h)
                seed=paid if n==3 else ref
                have=env[0](seed,ban)
                assert targets|{base}<=have.keys()
                assert len(seed)==(high if n==3 else lo)
                missing=base not in env[0](ref,ban)
                assert missing==(n==3)
                level,p,t=have[base]
                test.append([label,chars(h),len(seed),int(missing),level,p,t,len(have)])
                if n in (0,2,3):
                    todo=targets|{base};seen=set()
                    while todo:
                        x=min(todo);todo.remove(x);seen.add(x)
                        k,q,c=have[x]
                        assert not set(q)&ban and all(have[y][0]<k for y in q)
                        todo.update(set(q)-seen)
                        trace.append([label,chars(h),x,k,q,c])
        summary.append([label,lo,high,chars(ref-S),chars(ref-paid),chars(paid-ref),next(t[4]for t in cert if t[0]==label and t[2]==chars(B))])
    print([(a,b,c,f,g)for a,b,c,d,e,f,g in summary])
    check('triple19','取法 少限一字 三字全限 底例另加 再减 再加 遮三字所闭',summary,save)
    check('triple19_cases','取法 暂缓 最少 底例不通 副轮次 供字 切位 先得数',test,save)
    check('triple19_cert','取法 号 暂缓 指定 组员 给字',cert,save)
    check('triple19_path','取法 暂缓 字 轮次 供字 切位',trace,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
