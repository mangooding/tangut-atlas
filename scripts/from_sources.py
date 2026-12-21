"""从 36 个外部文件重新做释文试验，不依赖完整旧网页。
python scripts/from_sources.py 外部缓存目录 [--fetch]
目录由使用者指定。仅当 --fetch 时下载缺项。上游变更时以指纹为准，不覆盖已有文件。
"""
from pathlib import Path
from collections import defaultdict, Counter
from argparse import ArgumentParser
from itertools import permutations
import csv, gzip, hashlib, json, re, sys
from urllib.request import urlopen, Request
from urllib.parse import urlsplit
from analyze import DIR, read
from extract import parse, STOP

def files(base, fetch):
    sources=['TangutIDS.txt','sup.json.gz','web.html','whc.jsonl']+[f'tdo5-examples-{i:02x}.json.gz' for i in range(32)]
    if fetch:
        if base.resolve().is_relative_to(DIR.parent):raise ValueError('请将外部资料留在仓库以外。')
        base.mkdir(exist_ok=True,parents=True)
    with (DIR.parent/'legacy'/'inputs.tsv').open(encoding='utf8')as f:
        facts={r['name']:r for r in csv.DictReader(f,delimiter='\t')}
    for item in sources:
        path=base/item
        record=facts[item]
        if not path.exists() and fetch:
            addr=record['source'].replace('https://github.com/','https://raw.githubusercontent.com/').replace('/blob/','/')
            if urlsplit(addr).hostname not in {'raw.githubusercontent.com','babelstone.co.uk','www.babelstone.co.uk'} or not addr.startswith('https://'):
                raise ValueError(addr)
            print('获取',item)
            with urlopen(Request(addr,headers={'User-Agent':'TangutAtlas/1.0'}),timeout=40) as src:
                data=src.read(int(record['bytes'])+1)
            if hashlib.sha256(data).hexdigest()!=record['sha256']:
                raise ValueError(f'{item} 与实验所用版本不同，请依清单核查。')
            with path.open('xb') as output:output.write(data)
        if not path.exists():raise FileNotFoundError(f'缺 {item}。请据 legacy/inputs.tsv 备妥或加 --fetch。')
        if hashlib.sha256(path.read_bytes()).hexdigest()!=record['sha256']:raise ValueError(item+' 指纹不符')
    return [base/k for k in sources]

def known(site,lines):
    body=re.findall('<table.*?</table>',site.read_text('utf8'),re.S)[1]
    result={}
    for row in re.findall('<tr>(.*?)</tr>',body,re.S)[1:]:
        ref,n=re.findall(r'class="centre">(.*?)<',row)[:2]
        x,=re.findall('tangut big[^>]*>(.)',row)
        if n.zfill(4)=='3435'and x=='𗼍':x='𘴂'
        pair=''
        for no,y in re.findall(r'<span class="tangut mid" title="(L[0-9]+)">(.)',row):
            # 两个可能读法并列，含歧义的三项记录不作为双来源。
            pair+='𘴇𘓱'if no=='L1106'and y=='𘓱'else y
        result[x]=(ref.replace('P ','1.').replace('Z ','M'),pair,0)
    assert len(result)==102
    for r in map(json.loads,lines.read_text('utf8').splitlines()):
        result[r['character']]=(r['position'],''.join(c for c in r['formula']if c not in '𘓳𘊱𘁝𗡼𗥦𗘡𘍞'),1)
    assert len(result)==162
    return result

def main(base,fetch):
    ids,extra,site,lines,*shards=files(base,fetch)
    table={r[1]:r[2]for r in csv.reader(ids.read_text('utf-8-sig').splitlines(),delimiter='\t')if r}
    table.update({r['char']:r['ids']for r in json.load(gzip.open(extra))['characters'] if r['block']=='supplement'})
    sample={r['字']for r in read('inventory')if r['状态']=='纳入'}
    subjects={r['字']for r in read('review')}
    form={x:parse(table[x])for x in sample}
    Z={x:v[0]for x,v in form.items()}
    G=defaultdict(list)
    for shard in shards:
        for _,v in json.load(gzip.open(shard)).items():
            s=v['text']
            if v['work']=='文海宝韵'and s[1:2]=='𗫂':G[s[0]].append((v['location'],s[2:]))
    ref={x:v for x,v in known(site,lines).items()if len(v[1])==2 and x in G}
    assert Counter(c for p,y,c in ref.values())=={0:52,1:38}
    assert not subjects.intersection(ref)
    def splits(x,y,w):
        s=Z[x]
        for j in range(1,len(s)):
            if s[:j]in Z.get(y,'') and s[j:]in Z.get(w,''):yield s[:j],s[j:]
    def possible(x,line):
        for y,w in permutations((set(line)&sample)-STOP-{x},2):
            for h,k in splits(x,y,w):
                sub=int(h in form[x][1] and k in form[x][1] and h in form[y][1] and k in form[w][1])
                yield (y,w,h,k,str(int(any(y in p and w in p for p in line.split('𘃞')))),
                       str(int(y+w in line or w+y in line)),str(sub))
    ctrl=set();cuts=set();head=set();hits=set()
    for x,(pos,pair,_)in ref.items():
        (loc,line),=G[x]
        ctrl.add((x,pos,loc,pair,str(sum(y in line for y in pair)),str(int(any(splits(x,*pair))))))
        cuts.update(('对照',x,loc,*p)for p in possible(x,line))
    for x in subjects.intersection(G):
        loc,line=G[x][0]
        vol=next(v for v in '①③'if v in loc)
        head.add((x,vol,loc,str(len(G[x]))))
        cuts.update(('考察',x,loc,*p)for p in possible(x,line))
        if len(G[x])>1:assert x=='𗼣' and not any(possible(x,G[x][1][1]))
    for x,v,_,_ in head:
        for y,w,_,_ in head:
            if v!=w:continue
            n=sum(1 for _ in possible(x,G[y][0][1]))
            if n:hits.add((v,x,y,str(n)))
    for key,val in [('heads',head),('control',ctrl),('cuts',cuts),('hits',hits)]:
        rows=read(key)
        assert len(rows)==len(val)and val=={tuple(z.values())for z in rows},key
        print(key,len(val),'逐行一致')
    assert [sum(part in s for s in Z.values())for part in '𘠐𘪴𘥇𘨰']==[273,20,90,20]

if __name__=='__main__':
    if not __debug__:raise RuntimeError('请关闭 -O。')
    p=ArgumentParser(description=__doc__)
    p.add_argument('inputs',type=Path)
    p.add_argument('--fetch',action='store_true')
    args=p.parse_args()
    main(args.inputs,args.fetch)
