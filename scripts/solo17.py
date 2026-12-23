"""Audit component singletons against excluded heads, variant sequences
and independent shared stroke segments. Keep three tests separate.
"""
from frames17 import U,chars,strings,read,check,source,flat,Path,argparse,defaultdict,Counter,tokens
from other16 import load
# Unicode 18 NamesList, 18800..18AFF. Use the explicit exceptions at the end.
from bisect import bisect_right
def strokes(u):
    i=ord(u)
    assert 0x18800<=i<0x18b00
    if i>=0x18AF3:return [2,8,7,8,6,7,10,2,2,3,3,4,4][i-0x18AF3]
    if i==0x18AF2:return 16
    return bisect_right([0x18800,0x1880A,0x18826,0x18860,0x188CC,0x18959,0x189DB,0x18A41,0x18A99,0x18AC1,0x18AD5,0x18AE3,0x18AEC],i)
def stroke_map(z,W):
    codes=defaultdict(lambda:defaultdict(set))
    for x,s in sorted(z.items()):
        if sum(map(strokes,s))!=len(W[x]):continue
        j=0
        for u in s:
            k=j+strokes(u)
            codes[u][W[x][j:k]].add(x)
            j=k
    return codes

def run(folder,save):
    z,r,w,e,snd,db,_,_,W=load(folder)
    W.update({t['字']:t['笔画码']for t in read('strokes')})
    ids=source(folder,z)
    codes=stroke_map(z,W)
    share={u:next(iter(d))for u,d in codes.items()if len(d)==1 and len(next(iter(d.values())))>=2}
    heads=defaultdict(set)
    var=defaultdict(set)
    pool=defaultdict(set)
    for x,s in z.items():
        for u in s:heads[u].add(x)
        for b in db[x]-{s}:
            for u in b:var[u].add(x)
        for b in tokens(ids[x]).values():
            t=flat(b)
            if all(u in share and x in codes[u][share[u]]for u in t):
                pool[t].add(x)
    bycode=defaultdict(set)
    for s in pool:
        bycode[''.join(share[u]for u in s)].add(s)
    target={r['独件']for r in read('pieces16_unique')if r['独件']}
    results=[]
    pairs=[]
    options=[]
    for c in sorted(heads):
        if len(heads[c])!=1:continue
        x,=heads[c]
        outside={y for y in ids.keys()-U if c in ids[y]}
        more=var[c]-{x}
        alt=sorted(s for s in db[x] if c not in s)
        for y in sorted(outside):
            try:tokens(ids[y]);valid=1
            except (AssertionError,StopIteration):valid=0
            pairs.append([c,x,y,ids[x],ids[y],valid,'字头'])
        for y in sorted(more):
            pairs.append([c,x,y,ids[x],' '.join(sorted(s for s in db[y] if c in s)),'','异写'])
        code=next(iter(codes[c]))if len(codes[c])==1 else ''
        choices=[]
        for t in sorted(bycode[code],key=lambda t:(len(t),t)):
            if not pool[t]-{x}:continue
            choices.append(t)
            new=z[x].replace(c,t)
            options.append([c,x,code,t,chars(pool[t]-{x}),new,int(new in db[x]),int(c in target)])
        results.append([c,x,ids[x],int(c in target),chars(outside),chars(more),' '.join(alt),code,' '.join(choices)])
    check('solo17','件 字 构形 原85 另字头 他字异写 本字免件异写 笔码 别字同码段',results,save)
    check('solo17_other','件 字 另字 本形 另形或序 结构可读 类型',pairs,save)
    check('solo17_code','件 字 笔码 同码段 所见 别序 另见该异写 原85',options,save)
    print('code universe',len(share),len({x for d in codes.values()for a in d.values()for x in a}))
    for rows in (results,[t for t in results if t[3]]):
        print('n',len(rows),'count cols',[sum(bool(t[i])for t in rows)for i in range(4,9)],'union',sum(bool(t[4]or t[5])for t in rows),'own or other',sum(any(t[4:7])for t in rows),'no clue',sum(not any(t[4:7]+t[8:])for t in rows))
    print('confirmed',[(t[1],t[3]) for t in options if t[6]],'types',Counter(len(t[3])for t in options if t[7]))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
