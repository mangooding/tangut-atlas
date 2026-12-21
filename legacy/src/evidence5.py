from infer5 import *
from random import Random
def diagnostics(heads,go):
    # same-group shuffled glosses. First example per headword, grouping by the encoded source volume.
    sets=defaultdict(list);rng=Random(409);scores=[0]*1999;n=0
    for x in sorted(heads):
        loc,line,_=heads[x][0]
        sets[next((k for k in '①②③'if k in loc),'?')].append((x,line))
    for g in sets.values():
        M=[[int(bool(go(x,t)))for _,t in g]for x,_ in g]
        n+=sum(a[i]for i,a in enumerate(M));idx=list(range(len(g)))
        for k in range(len(scores)):
            rng.shuffle(idx);scores[k]+=sum(a[j]for j,a in zip(idx,M))
    scores.sort()
    return [len(heads),n,round(sum(scores)/len(scores),2),scores[49],scores[1949],scores[-1],sum(v>=n for v in scores)]
def gather():
    heads,test,go=within();cnt=diagnostics(heads,go)
    allh=defaultdict(list);books=defaultdict(list);att=defaultdict(list)
    for eid,v in E.items():
        for x in F&set(v['text']):
            i=v['text'].index(x)
            allh[x].append([v['work'],v['location'],v['text'][max(0,i-4):i+5],eid[5:]])
    for title,seq in [('俄藏刻本',W),('排印研究',T)]:
        for eid,p,l,r,t in seq:
            for x in set(t)&F:
                i=t.index(x)
                books[x].append([title,p,l or '',r or '',t[max(0,i-3):i+4],eid.split('_')[-1]])
    for g in edition():
        for k in ['w','s']:
            for x in F&set(g[k]):att[x].append([oldkey(g),k])
    stats=Counter();rec={};refs=Counter();edges=defaultdict(list)
    for x in sorted(F):
        af,ap=fan5(x);r=rel(x)
        w=[]
        for loc,line,eid,forms in test.get(x,[]):
            c=[]
            for u,v,a,b,j in forms:
                if [u,v,a,b]not in c:c.append([u,v,a,b])
            w.append([loc,line,eid,c])
        labels=[]
        if x in '𘜊𘜋':labels.append('整字压缩')
        if af:labels.append('反切隔取')
        if w:labels.append('释文取件')
        if r:labels.append('换件与音义')
        if att[x]or books[x]:labels.append('掌中珠')
        if allh[x]:labels.append('可定位用例')
        if not labels:labels.append('仅计数'if S[x]['count']else '缺可核用例')
        links=[]
        if x in '𘜊𘜋':
            v={'𘜊':'𘋮','𘜋':'𗶕'}[x]
            links=[['𘜉',v,Z[x][0],Z[x][1],'合编首行 · 整字窄化']]
        for ref,u,v,a,b,k,ii in af:links.append([u,v,a,b,ref+' · '+k])
        for loc,line,eid,cs in w:
            for u,v,a,b in cs:links.append([u,v,a,b,loc+' · 释文回推'])
        for u,v,a,b,src in links:
            assert a+b==Z[x] and (a in B[u] or u=='𘜉' and a=='𘪎')and subseq(b,Z[v])
            edges[u].append([x,a,src]);edges[v].append([x,b,src])
        stats[labels[0]]+=1;refs.update(labels)
        rec[x]=dict(gr=labels,proof=w,links=links,rel=r,att=att[x],book=books[x],examples=allh[x],num=S[x]['count'],head=heads.get(x,[]))
    print('check',cnt,stats,refs)
    print('evidence',sum(map(len,allh.values())),len(set(k[3]for ex in allh.values()for k in ex)),len({k[0]for ex in allh.values()for k in ex}),len({x for x in rec if rec[x]['links']}),sum(len(y['links'])for y in rec.values()))
    print('no evidence',''.join(x for x,y in rec.items()if y['gr'][0]=='缺可核用例')[:100])
    print('cases',[(x,len(y['links'])) for x,y in rec.items()if y['links']])
    return dict(rec=rec,edges=edges,null=cnt)
if __name__=='__main__':
    result=gather()
    (root/'evidence5.json').write_text(json.dumps(result,ensure_ascii=False,separators=(',',':')),'utf8')
