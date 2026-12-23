"""Withhold the entire 409-head test set and audit external support.
The two projections (a literal gloss and shared spellers) are independent
of graph reachability as criteria, not assumed independent as sources.
"""
from ring19 import C,T,U,G,read,check,chars,Path,argparse,Counter,defaultdict,index
from lex18 import load,spellers
from bridges import partition
import re
def run(folder,save):
    z,r,w,e,s,_,_,ti,W=load(folder)
    ix=index(z)
    def gloss(x):return re.sub('【[^】]*】','',ti.get(x,{}).get('释义',''))
    def four(x,k):
        a=tuple(partition(s[x][i],j)[k] for i,j in enumerate((0,1,3,4)))
        return a if all(a)else None
    ph={x:(four(x,0),four(x,1))for x in U}
    fq={x:set(spellers(r,z,x))for x in U}
    def sound(x):
        return '/'.join(s[x]) if any(s[x])else ''
    rows=[]
    for x in sorted(set(t['字']for t in read('root18'))|set('𗅋𗍫𘙲𘈷𗙏𗄐𗢪𘔥𗃎𗚐𘛣')):
        others=ix[z[x]]-T.keys()-{x}
        same={y for y in others if all(s[x]) and all('?'not in a for a in s[x]) and s[x]==s[y]}
        match={y for y in same if fq[x]&fq[y]}
        both={y for y in match if x in G[y]['须经字']}
        rows.append([x,z[x],gloss(x),sound(x),G[x]['见组'],G[x]['最少解'],len(others),chars(same),chars(match),chars(both),chars(y for y in others if x in G[y]['须经字'])])
    check('role19','字 形 释摘 四读 初见 整字地位 外字数 四音同 兼共切 再须经 外须经',rows,save)
    print('shared',[(t[0],t[8],t[9])for t in rows if t[8]])
    census=[];hits=[]
    for h,q in [('𘠱','寒冷冰雪冬'),('𘢚','寒冷冰雪冬'),('𘢚','知'),('𘤃','草'),('𘩁','穿刺高'),('𘣵','高岭陵峰脊'),('𘣁','高岭陵峰脊'),('𘥈','正直平'),('𘨁','正直平'),('𘢸𘠡','焦糊'),('𘠁𘧀','噎迫'),('𘥺','迫胁'),('𘨻','虫'),('𘨎','树木'),('𘧫𘪣','鹦鹉')]:
        for tag,g in [('含段',ix[h]-T.keys()),('无段',U-ix[h]-T.keys())]:
            known={y for y in g if re.search('[一-鿿]',gloss(y))}
            items={y for y in known if set(gloss(y))&set(q)}
            census.append([h,q,tag,len(g),len(known),len(items),chars(items) if tag=='含段'else ''])
            if tag=='含段':
                for y in sorted(items):
                    hits.append([h,q,y,z[y],gloss(y)[:20],G[y]['见组']])
    print('meaning',[(t[0],t[1],*t[4:6]) for t in census])
    check('role19_counts','形段 字样 范围 字数 有汉释 合数 例字',census,save)
    check('role19_hits','形段 字样 字 形 释摘 初见',hits,save)
    examples=[]
    for h,base in [('𘩁','𗮋𘚄'),('𘢿','𗳕𘔱'),('𘧳','𗳕𘔱'),('𘠁𘧀','𗁹𗙉'),('𘢸𘠡','𗄡'),('𘡊𘢤','𗑦𗔜'),('𘥈','𘇏𘇎'),('𘨁','𘇏'),('𘣵','𘚄𗳲𘈙'),('𘣁','𗳲𗼶')]:
        for y in sorted(ix[h]):
            examples.append([h,y,z[y],int(y in T),gloss(y)[:20],sound(y),ti.get(y,{}).get('Cᵢ',''),G[y]['见组'],chars(x for x in base if x!=y and ph[x][0] and ph[x][0]==ph[y][0])])
    print('onsets',[(t[0],t[1],t[-1])for t in examples if t[-1]])
    check('role19_pieces','形段 字 形 本批 释摘 四读 分类声母 初见 四栏声母同于',examples,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
