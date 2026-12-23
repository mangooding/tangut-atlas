"""Distinguish paying for an entire start from independently building it."""
from ring19 import (K,C,T,A,U,chars,read,check,Path,argparse,strings,G,S,engine,segments,
                    defaultdict,Counter)
from pieces16 import cuts,distinct
from itertools import product

def candidates(z,h,tokens,x,n):
    holders=defaultdict(dict)
    for y in sorted(tokens):
        for s in segments(tokens[y]):
            holders[s][y]=0
    for y in h:
        for s in segments(z[y]):
            holders[s].setdefault(y,h[y][0])
    best=[]
    for q in cuts(z[x],n):
        def head(t):
            return sorted(holders[t],key=lambda y:(holders[t][y],y))[:len(q)]
        for p in product(*(head(t)for t in q)):
            if len(set(p))!=len(p):continue
            k=1+max(holders[t][y]for t,y in zip(q,p))
            best.append((k,len(q),''.join(p),' '.join(q)))
    return min(best) if best else ()

def pieces(z,start,tok):
    # Mask all sixteen during the entire outside construction.
    seen=defaultdict(list)
    def add(x,t):
        for s in segments(t):
            if len(seen[s])<3 and x not in seen[s]:seen[s].append(x)
    for x,v in sorted(tok.items()):add(x,v)
    h={x:(0,'','')for x in start}
    batch=start
    i=0
    while batch:
        for y in sorted(batch):add(y,z[y])
        i+=1;batch=set()
        for x in sorted(U-h.keys()-C):
            for cuts0 in cuts(z[x],3):
                p=distinct([seen[t]for t in cuts0])
                if p:
                    h[x]=(i,p,' '.join(cuts0))
                    assert all(t in (tok[y] if y in tok and t in tok[y] else z[y]) for y,t in zip(p,cuts0))
                    batch.add(x)
                    break
    return h

def run(folder,save):
    z=strings(folder)
    close=engine(z,set())[0]
    strong={x for x in G if G[x]['最少解']=='必给'}
    block,=[set(t['成员'])for t in read('gate18_blocks')if t['组号']=='EB205']
    assert len(block)==4 and all('𘣁'in z[x]for x in block)
    assert strong&C==set('𗑦𘇏') and S&C==strong&C
    # Choice of seed in this disjoint block is unrestricted here.
    orig=close(S,C)
    minset=close(strong,C)
    demo={t['字']:t['所用形']for t in read('small18_order')}
    supply=read('small18_supply')
    heads={t['出处']for t in supply if t['起始类别']=='整字'}
    tok={t['出处']:t['形']for t in supply if t['起始类别']!='整字'}
    seg=pieces(demo,heads,tok)
    assert U-seg.keys()-C=={'𗈕'}
    assert demo['𗈕']=='𘠛𘧥𘡃𘠡' and '𘡃𘠡'in demo['𗱓'] and tok['𘠛']=='𘠛' and tok['𘧥']=='𘧥'
    assert all(demo[x]==z[x]for x in C)
    full=[];trial=[];results=[];each=[];heads_out=[];stock=[]
    for tag,form,h,parts,n in [('必给',z,minset,{},2),('例一',z,orig,{},2),('选形',demo,seg,tok,3)]:
        assert not C&h.keys()
        pool={x:candidates(form,h,parts,x,n)for x in sorted(C)}
        print(tag,len(h),chars(x for x in C if not pool[x]))
        for x,v in pool.items():
            row=[tag,x,z[x],len(h),*(v or ['']*4)]
            trial.append(row)
            if v:
                k,_,p,t=v
                assert not set(p)&C
                for y,r in zip(p,t.split()):
                    assert r in parts.get(y,'')or y in h and h[y][0]<k and r in form[y]
        if tag=='必给':
            assert {x for x in pool if pool[x]}==C-set('𗑦𗔜𗠶𗳲𗼶𘇎𘇏𘈙')
            y=min(x for x in strong-C if '𘣵'in z[x])
            for b in sorted(block):
                assert '𘣁'in z[b]and b!=y and z['𗳲']=='𘣁𘣵'
                stock.append([b,z[b],y,z[y],'𗳲'])
            continue
        for j,key in enumerate(K,1):
            required=key&S if tag=='例一' else set()
            if tag=='例一' and required!=strong&C:continue
            chosen={x:((0,'给','')if x in required else (pool[x][0],pool[x][2],pool[x][3]))for x in key if x in required or pool[x]}
            if set(chosen)!=key:raise ValueError((tag,j,key-chosen.keys()))
            # Ban all C for external supplies. Allow the two compulsory
            # inputs to feed outsiders only after the independent check.
            if tag=='例一':
                outside=close(S,C-required)
                if j==min(i for i,v in enumerate(K,1)if required<=v):
                    print('outside after two',len(outside))
            else:outside=h
            out={x:v[0]for x,v in outside.items() if x not in C}
            while True:
                old=chosen.copy()
                for x in sorted(C-key):
                    for p in T[x]:
                        if any(y not in old and y not in out for y in p):continue
                        k=1+max(old[y][0]if y in old else out[y]for y in p)
                        if x not in chosen or k<chosen[x][0]:chosen[x]=(k,p,'指定')
                if old==chosen:break
            missing=C-chosen.keys()
            assert not missing
            if tag=='选形':
                # The one outsider left can borrow only after its supplier.
                assert len(h)+len(chosen)+1==len(U)
                full.append([j,chars(key),len(h),len(chosen),'𗈕',chosen['𗱓'][0]+1,
                             max(max(r[0]for r in h.values()),max(r[0]for r in chosen.values()),chosen['𗱓'][0]+1),len(U)])
            else:
                assert set(out)|set(chosen)==U
            each.append([tag,j,chars(key),len(required),chars(missing),len(chosen),max(v[0]for v in chosen.values()),sum(v[0]for v in chosen.values())])
            for x in sorted(C):
                k,p,t=chosen.get(x,('','',''))
                if t=='指定':assert all((chosen[y][0]if y in chosen else out[y])<k for y in p)
                results.append([tag,j,x,int(x in key),k,p,t])
    check('unlock19_tail','例号 七字 先算组外 环字 回补 回补轮 全谱末轮 总字数',full,save)
    print(Counter((t[0],t[4])for t in each))
    check('unlock19','方法 字 形 先除十六得字 首轮 来源数 外取 取段',trial,save)
    check('unlock19_stock','组内起字 序 必给字 序二 可拼',stock,save)
    check('unlock19_keys','方法 例号 七字 其中整给 未得 可得 末轮 轮次和',each,save)
    check('unlock19_path','方法 例号 字 七字 轮次 取自 取段或取法',results,save)
    for x in sorted(C):
        vals=[t for t in read('ring19_steps')if t['字']==x and t['约束']=='十六' and t['先见']=='无期']
        a,b,c=[t for t in trial if t[1]==x]
        heads_out.append([x,z[x],*[v for t in [a,b,c]for v in (t[4],t[6],t[7])],
                          min(int(t['取消时限轮次'])for t in vals),max(int(t['取消时限轮次'])for t in vals)])
    check('unlock19_heads','字 形 必给轮 必给取 必给段 例一轮 例一取 例一段 选形轮 选形取 选形段 环最早 环最迟',heads_out,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
