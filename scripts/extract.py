"""从本地完整图谱和合编字典的例句分片产生无原文的分析表。Python 3.10+。
python scripts/extract.py path/to/atlas.html path/to/tdo-shards --out scratch
仅导出位置、分类、计算的关系和实验结果。分析样本不可按网页搜索结果重选。
"""
from collections import defaultdict
from pathlib import Path
from argparse import ArgumentParser
import csv, json, gzip, re

OPS={**dict.fromkeys("⿰⿱⿺⿸⿵⿻",2), **dict.fromkeys("⿲⿳",3)}
STOP=set('𘃞𗗙𘘥𗫂𗙏𗏆𗟲𘟂𗋚𗅉')

def parse(ids):
    """返回按 IDS 读取的末端部件序列和完整子树的末端部件序列集合。"""
    seq=iter(ids)
    sub=set()
    def node():
        x=next(seq)
        z=''.join(node() for _ in range(OPS[x])) if x in OPS else x
        sub.add(z)
        return z
    z=node()
    assert not list(seq)
    return z, sub

def extract(db, examples, out):
    out.mkdir(parents=True,exist_ok=True)
    def save(file,header,rows):
        with (out/(file+'.tsv')).open('w',encoding='utf8',newline='') as h:
            w=csv.writer(h,delimiter='\t',lineterminator='\n')
            w.writerow(header.split())
            w.writerows(rows)
    nodes={r[0]:r for r in db['nodes']}
    a,t,f,u=[db[k]for k in ('add','third','four','five')]
    active={x for x,r in nodes.items()if not r[10]}
    shape={x:parse(nodes[x][1]) for x in active}
    Z={x:v[0] for x,v in shape.items()}
    def inv(x,r):
        state=('合编有中文' if x in u['zh'] else '明标无释' if f['cross'][x][1]=='空释'
               else '中文空栏' if x in examples['dict'] else '未收')
        return [x,'U+%05X'%ord(x),r[10] or '纳入',r[12],a['v'][x][2],
                t['rec'].get(x,{}).get('l',''),f['rec'].get(x,{}).get('t',''),
                state,int(x in u['mixed']),int(bool(r[6]))]
    save('inventory','字 码位 状态 件数 孤字批 复核733 复核510 中文 并列来源 同音可比',
         (inv(x,r) for x,r in sorted(nodes.items())))
    def edge(row):
        x,y,part,where,_=row
        left,right=nodes[x],nodes[y]
        both=int(bool(left[6] and right[6]))
        same=int(bool(both and left[6]==right[6]))
        wh=int(bool(left[9] and left[9]==right[9]))
        troot=parse(right[1])[0]
        assert len(troot)==len(Z[x])+1
        i=right[1]
        children=[]
        def read(it):
            c=next(it)
            return c+''.join(read(it) for _ in range(OPS.get(c,0)))
        it=iter(i[1:])
        for _ in range(OPS[i[0]]):children.append(read(it))
        strict=bool(len(children)==2 and left[1] in children and part in children)
        three=(len(children)==3 and any(
            ('⿰' if i[0]=='⿲' else '⿱')+''.join(children[j:j+2])==left[1]
            and len(children[2 if not j else 0])==1 for j in (0,1)))
        return [x,y,part,where,1 if strict else 2 if three else 3,both,same,wh]
    save('addition','前项 后项 增件 位置 首次规则 两端可比 同组 共反切',map(edge,db['edges']))
    save('substitution','甲 乙',db['swap'])
    save('near','甲 乙 操作 依据位码 级别',a['pairs'])
    fan=f['fan']['audit']
    save('fanqie','字 位置 上 下 可比', ([x,r[0],r[1],r[2],int(r[1]in Z and r[2]in Z)]
        for x in sorted(u['rec']) for r in fan.get(x,[])))
    protect=examples['heads']
    def score(x,line):
        z=Z[x]
        ys=sorted(set(line).intersection(Z)-STOP-{x})
        hits=[]
        for j in range(1,len(z)):
            h,k=z[:j],z[j:]
            for y in ys:
                if h not in Z[y]: continue
                for w in ys:
                    if w==y or k not in Z[w]: continue
                    # 相邻指原录文相邻，不拼接去掉虚词后的片断。子树按末端序列同一性比较。
                    same_group=int(any(y in q and w in q for q in line.split('𘃞')))
                    adjacent=int(y+w in line or w+y in line)
                    whole=int(h in shape[x][1] and k in shape[x][1] and h in shape[y][1] and k in shape[w][1])
                    hits.append([y,w,h,k,same_group,adjacent,whole])
        return hits
    def vol(l):return next(v for v in '①③' if v in l)
    lookup={x:(item['head'][0][0],item['head'][0][1])for x,item in u['rec'].items() if item['head']}
    save('heads','字 卷 释文位置 段数',([x,vol(ref),ref,len(u['rec'][x]['head'])]for x,(ref,_)in sorted(lookup.items())))
    cells=[];cand=[];ctrl=[]
    for x,(loc,_)in sorted(lookup.items()):
        for y,(ref,text)in sorted(lookup.items()):
            if vol(loc)!=vol(ref):continue
            hits=score(x,text)
            if hits:cells.append([vol(loc),x,y,len(hits)])
            if x==y:cand.extend([['考察',x,loc,*row]for row in hits])
    for x,ref,pair,pred,kind,loc in u['ctrl']:
        assert len(protect[x])==1 and protect[x][0][0]==loc
        line=protect[x][0][1]
        hits=score(x,line)
        assert {h[0]+h[1]for h in hits}==set(pred.split())
        y,w=pair
        allow=int(any(Z[x][:j]in Z.get(y,'') and Z[x][j:]in Z.get(w,'')for j in range(1,len(Z[x]))))
        ctrl.append([x,ref,loc,pair,int(y in line)+int(w in line),allow])
        cand.extend([['对照',x,loc,*row]for row in hits])
    save('control','字 拆字位置 释文位置 原对 出现数 形可合',ctrl)
    save('hits','卷 字头 释文所属 分配数',cells)
    save('cuts','样本 字 位置 来源甲 来源乙 取甲 取乙 同段 相邻 子树',cand)
    save('proposals','字 方法 参考 来源甲 来源乙 取甲 取乙',
        ([x,z['gr'][0],ref,l,r,h,k]for x,z in sorted(u['rec'].items()) for l,r,h,k,ref in z['links']))
    save('review','字 主类 反切行 释文段 关联数 贻安堂栏 俄藏排印栏 例句数 缺可靠释义',
        ([x,z['gr'][0],len(fan.get(x,[])),len(z['head']),len(z['rel']),len(z['att']),len(z['book']),
          len(z['examples']),int(f['rec'][x]['g']=='未见可靠释义')] for x,z in sorted(u['rec'].items())))
    save('witness','字 书名 字位 单元',([x,b,l,k]for x,z in sorted(u['rec'].items())for b,l,_,k in z['examples']))
    save('palm','图 栏 格 右注 词 字 左注 词栏有字 左栏有字 疑字数 参考格 栏标',
        ([g['n'],g['c'],g['i'],*(g['kinds'].get(k,'')for k in 'hwgs'),int(bool(g['i']and g['w'])),
          int(bool(g['s'])),sum(g[k].count('□')for k in 'hwgs'),' '.join('.'.join(map(str,w[:3]))for w in g['wit']),
          ' '.join(g['pins'])] for g in f['grid']))
    save('palm_refs','字 图 栏 格 角色',([x,*k.split('.'),s]for x,z in sorted(u['rec'].items()) for k,s in z['att']))
    save('related','字 对读 操作 共有 含该段字数 关系',([x,y,typ,parts,n,m]for x,z in sorted(u['rec'].items())for y,typ,parts,n,_,m in z['rel']))

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('atlas',type=Path)
    p.add_argument('shards',type=Path)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    text=args.atlas.read_text('utf8')
    db=json.JSONDecoder().raw_decode(text,text.index('const DB=')+len('const DB='))[0]
    heads=defaultdict(list)
    for path in sorted(args.shards.glob('tdo5-examples-*.gz')):
        for v in json.load(gzip.open(path)).values():
            if v['work']=='文海宝韵' and v['text'][1:2]=='𗫂':
                heads[v['text'][0]].append([v['location'],v['text'][2:]])
    lex={t['form']for t in json.load(gzip.open(args.shards/'tdo5.gz'))}
    extract(db,{'heads':heads,'dict':lex},args.out)
