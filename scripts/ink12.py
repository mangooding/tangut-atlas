"""Extract loci only from the West huaya catalogue. Separate writing, printing and supplied names."""
import re,argparse
from pathlib import Path
from hashlib import sha256
from collections import defaultdict,Counter
from twig12 import G,U,T,B,E,read,check,chars,P

def samples(folder):
    blob=(folder/'ink12.html').read_bytes()
    assert sha256(blob).hexdigest()=='4f1e4008585c84d3f80b3c24b2383fe4d0ec843a778a1c51def6a91949fd7873'
    content=blob.decode('utf8')
    sec={k:b.split('<h3')[0] for k,b in re.findall(r'<h3 id="([^"]+)">[^<]*</h3>(.*?)(?=<h3|$)',content,re.S)}
    tags=lambda s:re.findall('<span class="tangut">([^<]+)</span>',s)
    def lines(k):
        for i,t in enumerate(re.findall('<li>(.*?)</li>',sec[k],re.S),1):
            for j,v in enumerate(tags(t)):
                # drop supplied/doubtful strings without shifting the slot
                yield str(i)+('名'if not j else '职'),re.sub(r'\[.*?\]|\(.*?\)',lambda a:'□'*(len(a[0])-2),v)
    sign=tags(sec['Academia_Sinica_188119'])
    assert sign==['𗸐𗍶']
    date=tags(sec['Or_12380_2349'])
    assert date[:2]==['𘓺𘃸𗍫𗰗𗤒','𗍫𗰗']
    d=tags(sec['B11_023'])
    assert d[-2:]==['𘓞𗄈𗇋','𗥚𗳩𗵆𗰔𘏨']
    out=[('Academia_Sinica_188119','瓜州同批','押上两见合一',[('押',sign[0])]),
         ('Or_12380_2349','1168','年款，三字预印、二字填墨',[('印',date[0][:2]+'□□'+date[0][-1]),('墨','□□'+date[1])]),
         ('IOM_5949_29','1184','契尾',list(lines('IOM_5949_29'))),
         ('IOM_4597','1199','契尾',list(lines('IOM_4597'))),
         ('G31_003','1225','契尾',list(lines('G31_003'))),
         ('B11_023','未系年','卷三百五十五末',[('题',d[-2]),('名',d[-1])])]
    assert ('4名','𗢻𘑻𘟛𗮀')in out[2][-1]and ('6职','𘍴𗏫𘅤𗇋')in out[3][-1]
    return out

def main(folder,save):
    data=samples(folder)
    positions=defaultdict(list)
    counts=[]
    seen=set()
    inv={x for xy in E for x in xy}
    timed=[]
    for name,era,t,seq in data:
        v=Counter()
        for loc,s in seq:
            for j,x in enumerate(s,1):
                if x not in U:continue
                v[x]+=1
                positions[x].append(name+'·'+loc+str(j))
        assert v
        words=set(v)
        counts.append([name,era,t,sum(v.values()),len(v),chars(B&words),chars(T.keys()&words),chars(inv&words),chars({x for x in words if not G[x]['见组']})])
        timed.append(words)
        seen|=words
    print('counts',counts,len(seen),sum(len(v)for v in positions.values()))
    check('ink12_count','网页定位 所系 选段 字次 字种 入72 入95 逆对端 旧四组未见',counts,save)
    check('ink12','字 旧四组 入72 入95 逆见两端 位置',[[x,G[x]['见组'],int(x in B),int(x in T),int(x in inv),' '.join(positions[x])]for x in sorted(positions)],save)
    rows=[]
    pairs={(t['甲'],t['乙'])for t in read('gate12_pairs')if t['十一订']=='1'}
    stages=[{x for x in U if G[x]['见组']==c}for c in '瓜碑牌珠']
    for label,edges in [('十订',P),('十一订',pairs)]:
        for k,first in [('原',set()),('兼押上',timed[0])]:
            gx,b,p,w=stages
            for level in (0,1):
                a=[gx|first,b,p]+([timed[1],timed[2],w,timed[3],timed[4]]if level else [w])
                early={x:next((i for i,m in enumerate(a,1)if x in m),0)for x in U}
                c=Counter()
                for x,y in edges:
                    r,h=early[x],early[y]
                    c['缺'if not r*h else '同'if r==h else '顺'if r<h else '逆']+=1
                rows.append([label,k,level,sum(bool(y)for y in early.values()),*[c[m]for m in '顺逆同缺']])
    print(rows)
    check('ink12_test','依表 瓜州 再加四契 不同字 顺见 逆见 同组 缺证',rows,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    main(a.inputs,a.write)
