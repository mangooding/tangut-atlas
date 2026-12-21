from infer5 import *
def verify(forms):
    heads,test,go=within();out=[]
    by=defaultdict(list)
    for v in E.values():
        if v['work']=='文海宝韵' and v['text'][1:2]=='𗫂':
            by[v['text'][0]].append(v)
    for x,ref,t,c in forms:
        if len(t)!=2 or not by[x]:continue
        assert x not in F
        true=[a[0] for a in t]
        hits=[]
        for item in by[x]:
            for a,b,*_ in go(x,item['text'][2:]):
                if a+b not in hits:hits.append(a+b)
        tag='未拼出' if not hits else '同序'if ''.join(true)in hits else '逆序'if ''.join(true[::-1])in hits else '另解'
        out.append([x,ref,''.join(true),' '.join(hits),tag,by[x][0]['location']])
    return out
if __name__=='__main__':
    # The original offline HTML serialized bridge.forms in full.
    from bridge import forms
    out=verify(forms)
    print(len(out),len(set(x[0]for x in out)),Counter(t[4]for t in out))
    print(Counter(t[4]for t in out if t[3]and ' ' not in t[3]))
    print([t for t in out if t[4]=='另解'][:3])
    print([t for t in out if t[4]=='同序'][:3])
    (root/'ctrl5.json').write_text(json.dumps(out,ensure_ascii=False),'utf8')
