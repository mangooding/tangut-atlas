"""Whole-graph additions in the 5,989-head inventory.

Keep IDS geometry, separating exact subtrees from adjacent siblings in
a ternary layout. A pair of sides means two separate extended heads.
A shared speller assignment need not be an independently written fanqie.
"""
from collections import defaultdict
from itertools import product
from hashlib import sha256
from pathlib import Path
import argparse, json, gzip, re
from ring19 import G,T,read,check,index,U,chars
from lex18 import load,spellers
from frames17 import source,tokens
from bridges import partition

def run(folder,save):
    z,r,w,e,s,_,_,ti,W=load(folder)
    ids=source(folder,z)
    ix=index(z)
    fq={x:spellers(r,z,x)for x in U}
    shapes={x:tokens(ids[x])for x in U}
    remove={(a['禁字'],a['可免']) for a in read('late19_edges')}
    edges={(u,v) for v in U for u in G[v]['须经字']}-remove
    assert len(edges)==2059
    reverse={(a['甲'],a['乙'])for a in read('reverse19')}-remove
    assert len(reverse)==28
    def known(x):return len(s[x])==4 and all(a and '?'not in a for a in s[x])
    def same(x,y):return known(x)and s[x]==s[y]
    def info(x,k):return ti.get(x,{}).get(k,'')or ''
    def gloss(x):return info(x,'释义')
    def splice(q):
        parts=[(partition(s[q[0]][i],c)[0],partition(s[q[1]][i],c)[1])for i,c in enumerate((0,1,3,4))]
        return [a+b if a and b else ''for a,b in parts]
    def exact(x,q):return known(x) and splice(q)==list(s[x])
    def proof(x,y):return (x,y) in edges
    # x must have precisely the same operator tree as the remaining block.
    # frames17.tokens allows adjacent siblings only under one ternary operator.
    shots={}
    for x in sorted(U):
        n=len(z[x])
        for y in sorted(ix[z[x]]):
            if len(z[y])!=n+1:continue
            op=ids[y][0]
            if op not in '⿰⿱⿲⿳':continue
            dirs='左右' if op in '⿰⿲'else'上下'
            for j in (0,1):
                if shapes[y].get((1-j,1-j+n))!=ids[x]:continue
                assert shapes[y][j*n,j*n+1]==z[y][j*n]
                shots[x,y,dirs[j]]=z[y][j*n],op in '⿰⿱'
    pairs=[];hits=[];axes=[];summary=[]
    for (x,y,d),(p,b)in sorted(shots.items()):
        common=fq[x]&fq[y]
        stamp='缺'
        if G[x]['见组'] and G[y]['见组']:
            u,v=['瓜碑牌珠'.index(G[k]['见组'])for k in (x,y)]
            stamp='逆'if u>v else'顺'if u<v else'同'
        pairs.append([x,y,d,p,int(b),ids[x],ids[y],int(known(x) and known(y)),int(same(x,y)),
                      ' '.join(sorted(common)),int(any(exact(x,q)for q in common)),int(proof(x,y)),
                      G[x]['见组'],G[y]['见组'],stamp,int(x in T or y in T)])
    check('phon20_pairs','原字 加成 所加位 件 独立子树 原形 加成形 四读齐 四音同 共切 共切可直拼原字 须经 原见 后见 先见 涉本批',pairs,save)
    assert len(shots)==2241
    tested={(x,y) for x,y,d in shots if same(x,y) and fq[x]&fq[y] and proof(x,y)}
    assert len(tested)==33 and tested&reverse=={('𗲾','𗐾'),('𘞈','𗟓')}
    assert len({(x,y)for x,y in tested if G[x]['见组']and G[y]['见组']})==4
    vertical=[]
    for tag in ['全表','多件','子树','多件兼笔','多件排本批']:
        fam=defaultdict(lambda:defaultdict(set))
        for (x,y,d),(p,b)in shots.items():
            if tag.startswith('多件')and len(z[x])<2:continue
            if tag=='子树'and not b:continue
            if tag=='多件排本批'and (x in T or y in T):continue
            if tag=='多件兼笔'and (not W[x]or not W[y]or len(W[y])<=len(W[x])or
               not (W[y].endswith(W[x])if d in '左上'else W[y].startswith(W[x]))):continue
            fam[x][d].add(y)
        for d in '左右上下':
            ny=[(x,y)for x in sorted(fam)for y in sorted(fam[x][d])]
            ok=[(x,y)for x,y in ny if same(x,y)]
            both=[(x,y)for x,y in ok if fq[x]&fq[y]]
            summary.append([tag,d,len({x for x,y in ny}),len(ny),sum(known(x)and known(y)for x,y in ny),
                            len(ok),len(both),sum(proof(x,y)for x,y in both),
                            sum(any(exact(x,q)for q in fq[x]&fq[y])for x,y in both),
                            sum((x,y)in reverse for x,y in both)])
        for a,b in ['左右','上下','左上','右上','左下','右下']:
            groups=[(x,y,v)for x in sorted(fam)for y,v in product(sorted(fam[x][a]),sorted(fam[x][b]))if y!=v]
            ok=[(x,y,v)for x,y,v in groups if same(x,y)and same(x,v)]
            covered=[(x,y,v)for x,y,v in ok if fq[x]&fq[y]&fq[v]]
            must=[(x,y,v)for x,y,v in covered if proof(x,y)and proof(x,v)]
            good=[(x,y,v)for x,y,v in covered if any(exact(x,q)for q in fq[x]&fq[y]&fq[v])]
            axes.append([tag,a+b,len({x for x,y,v in groups}),len(groups),sum(all(known(h)for h in t)for t in groups),
                         len(ok),len(covered),len(good),len(must),len(set(must)&set(good)),
                         chars({x for x,y,v in covered}),chars({x for x,y,v in must})])
            if tag!='全表':continue
            if a+b=='上下':
                vertical.extend(groups)
                assert len(groups)==12
                assert {x+y+v for x,y,v in groups if z[y][0]=='𘡩'and z[v][-1]=='𘣗'}=={'𘛣𗞔𗶯','𘒫𗝈𗶪'}
            for x,y,v in ok:
                common=fq[x]&fq[y]&fq[v]
                hits.append([x,a+b,y,v,ids[x],ids[y],ids[v],'/'.join(s[x]),' '.join(sorted(common)),
                             ' '.join(sorted(q for q in common if exact(x,q))),int(proof(x,y)),int(proof(x,v)),
                             int(x in T or y in T or v in T)])
    check('phon20','范围 位置 原字数 配对 四读齐 四音同 同音共切 再须经 共切可直拼 逆见须经',summary,save)
    check('phon20_axes','范围 两位 原字数 三字组 四读齐 四音同 同音共切 再直拼 再双须经 兼直拼双须经 同音共切原字 双须经原字',axes,save)
    check('phon20_hits','原字 两位 加一 加二 原形 一形 二形 四音 共切 直拼亦合 一须经 二须经 涉本批',hits,save)
    print('axes',*[t for t in axes if t[0]=='多件'],sep='\n')
    assert {t[0]for t in hits if t[8]and t[10]and t[11]}==set('𗰱𘛣')
    # Check explicitly printed vs inherited readings in The Digital Wenhai.
    def raw(name,digest):
        data=(folder/name).read_bytes()
        assert sha256(data).hexdigest()==digest
        return data
    wh=json.loads(gzip.decompress(raw('wenhai.json.gz','0b770ad386dc6157aab220a6ec1f6fe9359a470fed66a62fab6742dbac580361')))
    bypos={t['pos']:t for t in wh['heads']}
    bychar=defaultdict(list)
    for t in wh['heads']:bychar[t['char']].append(t)
    forms=[json.loads(line)for line in raw('whc.jsonl','8a8bc95685fb82d6fae65a1b7302f3b200d96b284c7568d9650d8f270a0efae0').decode('utf8').splitlines()]
    assert len(forms)==60
    schedule={t['字']:t for t in read('gate18_order')}
    def take(x,term):
        # For these nine entries, all selected outer slots are single
        # terminal components or the explicitly designated whole graph.
        if term=='𘓳':return z[x]
        op,slot={'𘊱':('⿰⿲',0),'𗡼':('⿰⿲',-1),'𗥦':('⿱⿳',0),'𘁝':('⿲',1)}[term]
        assert ids[x][0]in op
        j=slot%len(z[x])
        assert shapes[x][j,j+1]==z[x][j]
        return z[x][j]
    old=[]
    for t in forms:
        x=t['character'];f=t['formula'];pos=t['position']
        if x not in '𗩙𘀈𘀔𘏑𗰵𗨣𗰱𗜇𗰴':continue
        a,j,b,k=f
        whole=(a if j=='𘓳'else'')+(b if k=='𘓳'else'')
        assert pos==info(x,'文海')
        src=schedule[x]
        old.append([pos,x,a,j,b,k,whole,ids[x],ids[a],ids[b],
                    int(any(z[x][:p]in z[a] and z[x][p:]in z[b]for p in range(1,len(z[x])))),
                    int(proof(a,x)),int(proof(b,x)),src['供字'],src['生成阶段'],src['阶段内轮次'],take(a,j),take(b,k),int(take(a,j)+take(b,k)==z[x])])
    check('phon20_old','位置 字 供一 取一 供二 取二 取整 字形 供一形 供二形 顺序可合 须经一 须经二 原四组例所取 阶段 轮次 按位一 按位二 按位合',old,save)
    assert [t[1]for t in old if not t[-1]]==['𗰵']
    assert [(t[1],t[6])for t in old if t[6]]==[('𗩙','𘀈'),('𘀔','𘀈'),('𗨣','𗰱'),('𗜇','𗰱')]
    focus=set('𗲾𗐾𘞈𗟓𗼻𗼶𘈙𗳲𘏳𗞼𘏙𗞔𗶯𗻂𗨗𗑠𗶠𗤖𘛢𗧒𗹙')|set(''.join(t[1]+t[2]+t[4]for t in old))
    focus.update(c for t in hits for c in t[0]+t[2]+t[3])
    readings=[]
    # Records added for semantic and structural comparison after the
    # first screen. Only its original 78 cases are withheld in phon20_gloss.
    comparators=set('𗶩𗝼𗞱𗟔𗶨𗽬𗅵𘗺𗼱𗽏𘄆𗬗𗩆𗗒𗹚𗐔')|set(''.join(''.join(t)for t in vertical))
    assert len(focus)==78
    for x in sorted(focus|comparators):
        for h in bychar[x]or [{}]:
            key=h.get('via','')
            top=bypos[key]['char']if key in bypos else ''
            digit=h.get('fanqie','')[:2]
            for q in sorted(fq[x])or['']:
                readings.append([x,info(x,'LFW'),gloss(x)[:15],ids[x],info(x,'结构'),W[x],info(x,'新版同音'),
                                 info(x,'同音'),'/'.join(s[x]),q,'/'.join(splice(q))if q else '',
                                 int(exact(x,q))if q else '',h.get('pos',''),int(h['stated'])if h else '',
                                 key,top,digit,G[x]['见组'],int(x in focus)])
    check('phon20_reads','字 李号 汉释摘 分形 另形 笔码 新同音 同音类 四读 切 直拼 四合 海位 本条明载 承自 领字 数字文海切 原见 初选',readings,save)
    assert [t['char']for t in wh['heads']if t['via']=='26.271']==list('𘏳𗞔𘛣𗶯')
    for x,y,v in vertical:
        if z[y][0]=='𘡩'and z[v][-1]=='𘣗':
            assert W[y]=='ABBB'+W[x]and W[v]==W[x]+'ABBBA'
    assert all(shot in shots for shot in [('𘛣','𗞔','上'),('𘛣','𗶯','下')])
    assert W['𗞔']=='ABBB'+W['𘛣'] and W['𗶯']==W['𘛣']+'ABBBA'
    assert all(ids[x]==info(x,'结构')for x in '𘛣𗞔𗶯𗩙𘀈𘀔𗰱𗨣𗜇')
    assert splice('𗋐𘍻')[0]=='tśhja1' and not exact('𘛣','𗋐𘍻')
    assert exact('𗰱','𘖢𗫐') and exact('𘀈','𘌿𗒿')
    # Selected word and parallel-text coordinates, not redistributed texts.
    places=[]
    for i in [652,1183,1927,2301,3144,3315,3931,4100,4155,4317,4373,4796,4908,5185,5232,5301,5362,7619,
              8410,9162,9169,9509,9578,9629,9632,9708,10246,10260,10653,10887,11386,11558,11814,12075,
              12076,12089,12660,14835,16479,16716,17275,17276,18274]:
        row=w[i-1];q=row['word']
        loc=[t['location']+'·'+str(t['text'].index(q)+1)for t in e.values()if q in t['text']]
        places.append([q,i,row['explanationCN'][:16],len(loc),' | '.join(loc[:5])])
    for q,tag in [('𘛣','文海刻①27A11a'),('𗞔','文海刻①54B13b'),('𗶯','#22'),('𗩙','文海刻①5A43a'),
                  ('𘀈','文海刻①5A51a'),('𘀔','文海刻①5A52a'),('𗨣','文海刻①6A42a'),('𗜇','文海刻①6A52a')]:
        lines=[t for t in e.values() if t['location']==tag and q in t['text']]
        assert len(lines)==1
        t=lines[0]
        places.append([q,'',gloss(q)[:16],1,t['work']+' '+tag+'·'+str(t['text'].index(q)+1)])
    check('phon20_places','检字 词号 释摘 段数 所标位置及段内起格前五处',places,save)
    contexts=['文海刻①5A51a','文海刻①73B22b']
    lines=[next(t['text']for t in e.values()if t['location']==a)for a in contexts]
    land=[]
    for i,row in enumerate(w,1):
        q=row['word']
        if len(q)!=2 or len(set(q))!=2 or not set(q)<=U:continue
        u,v=q;lit=row['explanationCN']=='土地'
        n=sum('𘤏'in z[x]for x in q)
        if n!=2 and not lit:continue
        land.append([i,q,row['explanationCN'][:8],int(lit),ids[u],ids[v],s[u][0],s[v][0],n,
                     *[t.index(q)+1 if q in t else ''for t in lines]])
    assert len(land)==24 and sum(t[3]for t in land)==7 and sum(t[8]==2 for t in land)==20
    assert [t[1]for t in land if t[3] and not t[9]]==['𗼻𗶩']
    assert all(len(set(s[x][i]for x in '𘗺𗿀𗽬𗅵'))==4 for i in range(4))
    assert ids['𗶩']=='⿱'+ids['𗼻']+'𘣗'and not same('𗼻','𗶩')
    check('phon20_land','词号 词 词义摘 恰释土地 上字形 下字形 上字李 下字李 含件字数 刻一5A51a 刻一73B22b',land,save)
    # Treat literal gloss strings as a screen only, with all focal cases
    # and the archived 409 withheld from both sides of every comparison.
    screen=[]
    pool=U-T.keys()-focus
    def unquoted(x):return re.sub('【[^】]*】','',gloss(x))
    pool={x for x in pool if re.search('[一-鿿]',unquoted(x))}
    for part,mode,keyword in [('𘡩','上','木树'),('𘡩','上','香'),('𘣗','下','舆輿辇輦车車'),
                              ('𘤃','左','草'),('𘤆','左','地土山岭陵'),
                              ('𘤏','任','地土山岭陵'),('𘢵','任','和协兴'),('𘢌','左','人')]:
        def has(x):
            t=ids[x]
            if mode=='上':return t[:2]in ('⿱'+part,'⿳'+part)
            if mode=='下':return t[0]in '⿱⿳'and shapes[x].get((0,len(z[x])-1)) and t[-1]==part
            if mode=='左':return t[:2]in ('⿰'+part,'⿲'+part)
            return part in t
        group={x for x in pool if has(x)}
        for label,chosen in [('含',group),('余',pool-group)]:
            found={x for x in chosen if set(keyword)&set(unquoted(x))}
            screen.append([part,mode,keyword,label,len(chosen),len(found),chars(found)if label=='含'else''])
    check('phon20_gloss','件 部位 汉字样 范围 可比 命中 含件例字',screen,save)
    print('gloss',[(a,c,d,e,f)for a,b,c,d,e,f,g in screen])
    print('strict',len(tested),len(focus),len(pool))

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    args=ap.parse_args()
    run(args.inputs,args.write)
