"""A three-column alternative. Keep the inference separate from the 22 adopted proposals."""
from collections import defaultdict
from pathlib import Path
import argparse
from loss11 import check,read,U,R,T,D,W,segments,chars,masks
from revisit import inputs
from few import variants
from lineage import ids_table
from gate11 import rules
from minimum import lower,expand

X,Y='𘓧𘓦'
def inspect(path,save):
    z,_,_,words,E=inputs(path)
    ids=ids_table(path,z)
    db,alt=variants(path/'few11var.html',z)
    assert db[X]=={'𘧛𘢔𘫿','𘧛𘢔𘤻'}
    focus='𘓦𗅋𘏚'
    wx=[v for v in E.values()if focus in v['text']]
    assert len(wx)==1 and wx[0]['work']=='德行集' and wx[0]['location']=='#16'
    assert z[Y][0]+z['𗅋'][1]+z['𘏚'][-1]=='𘧛𘢔𘤻'
    assert all(X not in a['word']for a in words)
    assert all(X not in r['text'] for r in E.values())
    target=defaultdict(list)
    for x in sorted(U):
        for a in sorted(db[x]):
            if len(a)==3:
                target[a].append((x,'通行' if a==z[x] else '异写'))
    series=[]
    total=[]
    for reverse in (False,True):
        hits=[]
        frames=set()
        for t in E.values():
            s=t['text']
            for j in range(len(s)-2):
                w=s[j:j+3]
                if not (len(set(w))==3 and set(w)<=U):continue
                a,b,c=w[::-1] if reverse else w
                if len(z[b])!=3:continue
                frames.add(w)
                shape=z[a][0]+z[b][1]+z[c][-1]
                for x,form in target.get(shape,[]):
                    if x in w:continue
                    frame=ids[x]=='⿲'+z[x]
                    row=[x,form,shape,'倒' if reverse else '正',w,t['work'],t['location'],j+1,int(frame),int(x in T)]
                    hits.append(row)
                    if x in T or frame and form=='异写':series.append(row)
        for form in ('通行','异写'):
            for label in ('三件','三列','待考'):
                possible=[(x,a) for a,lst in target.items()for x,f in lst if form==f and (label=='三件' or (label=='三列' and ids[x]=='⿲'+z[x])or (label=='待考' and x in T))]
                selected=[r for r in hits if r[1]==form and (label=='三件' or r[8] and label=='三列' or r[9] and label=='待考')]
                total.append(['倒' if reverse else '正',form,label,len(frames),len(possible),len(selected),len({(r[0],r[2],r[4])for r in selected}),len({r[0]for r in selected}),chars(set(r[0]for r in selected)&T.keys())])
    check('xing11_scan','词序 形别 范围 连续三字数 目标字形 位置 组合 字数 其中待考',total,save)
    check('xing11_hits','字 形别 构件序 取序 连文 书 字位 起位 通行作三列 其中待考',series,save)
    print('control',total,flush=True)
    parts={x:segments(s)for x,s in z.items()}
    ix=defaultdict(set)
    for x,ss in parts.items():
        for s in ss:ix[s].add(x)
    assert ix['𘧛']=={X,Y}
    ops=rules()
    assert not {X,Y}&ops.keys()
    opt=ops|{X:[focus]}
    lower({X,Y},z,ix,opt)
    w=W[0]-D-(R&ops.keys())
    assert X in w and Y not in w
    records=[]
    for start in (w,w-{X}|{Y}):
        nums,hist=expand(start,z,parts,opt)
        dep=[hist[a][0]if a in hist else '补案'for a in focus]
        records.append([chars(start&{X,Y}),len(start),' '.join(map(str,nums)),*dep])
    check('xing11_switch','给字 总数 逐轮 悟轮 不轮 可轮',records,save)
    # EO004 and EO077 do not contain X or Y. Replacing the singleton
    # by {X,Y} preserves the lower bound, and every old schedule stays valid.
    ex=[t for t in read('seed_blocks')if t['模式']=='E' and set(t['成员'])&{X,Y}]
    assert len(ex)==1 and ex[0]['成员']==X
    status={t['字']:t for t in read('gate11')}
    possible={x for x,t in status.items() if t['最少解']!='不用'}
    assert X in possible and Y not in possible
    current={(t['禁字'],t['所考字']) for t in read('gate11_pairs')if t['十订']=='1'}
    assert (X,Y) in current
    base,drop=masks(z,opt,possible|{Y},sorted({x for x,y in current}))
    assert base==U
    lowerbound={(x,y)for x,t in drop.items()for y in t}
    assert lowerbound==current-{(X,Y)}
    print('conditional',records,len(lowerbound))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    inspect(a.inputs,a.write)
