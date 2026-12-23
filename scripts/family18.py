"""Check positional families against spellers, two Tongyin indexes and nonstandard glyphs.
Keep dictionary spelling tests apart from the role of a graphic component.
"""
from small18 import U,read,check,labels,chars,Path,argparse,defaultdict,Counter
from frames17 import source
from revisit import inputs
from contrary12 import sources
from other16 import spellers
from bridges import partition
import json

def run(folder,save):
    z,r,l,w,e=inputs(folder)
    snd,_=sources(folder)
    ids=source(folder,z)
    db,src=labels(folder,z)
    ti={t['字']:t for t in json.loads((folder/'tin6.json').read_text('utf-8-sig'))['characters']}
    F={t['字']for t in read('family17_heads')}
    ff={c:{x for x in F if ids[x][:-1]==c} for c in sorted({ids[x][:-1] for x in F})}
    def cuts3(x):
        return tuple({t[j]+t[j+1]for t in r[x]if t[j]in U and t[j+1]in U and len({x,t[j],t[j+1]})==3}for j in (27,35,37))
    def field(x,k):return ti.get(x,{}).get(k)or ''
    def ty(x,old):
        if not field(x,'旧版同音' if old else '新版同音'):return ''
        return field(x,'旧版同音 声母')+'-'+field(x,'旧版同音 小類') if old else field(x,'同音')
    def sound(x):
        if len(snd[x])==4 and all(t and '?'not in t for t in snd[x]):return tuple(snd[x])
    columns=(0,1,3,4)
    def join(u,v,i):
        a=partition(snd[u][i],columns[i])[0]
        b=partition(snd[v][i],columns[i])[1]
        return a+b if a and b else ''
    def data(x):
        return [x,ids[x],field(x,'旧版同音'),ty(x,True),field(x,'新版同音'),ty(x,False),
                field(x,'Cᵢ'),field(x,'Cₘ'),field(x,'韵类'),'/'.join(snd[x])]
    panel=[];trials=[];others=[];aliases=[]
    for b,g in ff.items():
        for x in sorted(g):panel.append(data(x))
        for j,name in enumerate(['文海','甲','乙']):
            for p in sorted(set.intersection(*(cuts3(x)[j]for x in g))):
                u,v=p
                for i in range(4):
                    a=join(u,v,i)
                    match=chars(x for x in g if a and a==snd[x][i])
                    trials.append([b,name,p,i+1,snd[u][i],snd[v][i],a,match,len(match),len(g),int(len(match)==len(g))])
        for x in sorted(g):
            for t in sorted(db[x]-{z[x]}):
                for no,shape,title in src[x,t]:
                    more={y for y in U-g if any(h.startswith(t[:-1])and len(t)==len(h)for h in db[y])}
                    aliases.append([x,ids[x],shape,no,title,chars(more)])
                    for y in sorted(more):
                        for h in sorted(db[y]):
                            if h[:-1]!=t[:-1]:continue
                            for c,alt,att in src[y,h]or [('',ids[y],'通行')]:
                                if alt[:-1]==shape[:-1]:others.append([x,y,c,alt,att,*data(y)[2:]])
    check('family18_heads','字 构形 旧同音 旧类 新同音 新类 母 介 韵类 四音',panel,save)
    check('family18_join','固定形 来源 切字 栏 上读 下读 直拼 合字 合数 组数 全合',trials,save)
    check('family18_forms','字 通行 异写 异号 异写所据 另有相同前序',aliases,save)
    check('family18_more','原字 另字 异号 同框 所据 旧同音 旧类 新同音 新类 母 介 韵类 四音',others,save)
    print('joined',[(t[2],t[3],t[6],t[8])for t in trials if t[3]==1],Counter(t[8]for t in trials))
    print('more',[(t[0],t[1])for t in others][:12])
    alls=defaultdict(set)
    for x in sorted(U):
        if len(z[x])<2:continue
        loc=[i for i,c in enumerate(ids[x])if c in z[x]]
        assert ''.join(ids[x][i]for i in loc)==z[x],x
        for j,i in enumerate(loc):
            slot='首'if not j else '末' if j+1==len(loc)else '中'
            alls[slot,ids[x][:i]+'□'+ids[x][i+1:]].add(x)
    rows=[];out=[]
    for a in '首中末':
        frames={b:g for (slot,b),g in alls.items()if slot==a and len(g)>=3}
        usable=0
        for b,h in sorted(frames.items()):
            buckets=defaultdict(set)
            usable+=sum(bool(sound(x))for x in h)>=3
            for x in h:
                if not sound(x):continue
                for cut in spellers(r,z,x):buckets[cut,sound(x)].add(x)
            matches=defaultdict(set)
            for (cut,key),g in buckets.items():
                if len(g)>=3:matches[chars(g)].add(cut)
            def same(g,old):
                q={ty(x,old) for x in g}
                return int(''not in q and len(q)==1)
            for g,v in sorted(matches.items()):
                valid=[p for p in sorted(v) if all(join(*p,i)==snd[g[0]][i]for i in range(4))]
                out.append([a,b,len(h),len(g),g,' '.join(sorted(v)),' '.join(valid),same(g,1),same(g,0),'/'.join(snd[g[0]])])
        q=[v for v in out if v[0]==a]
        rows.append([a,len(frames),usable,len({v[1]for v in q}),len(q),sum(bool(t[6])for t in q),sum(t[7]*t[8]for t in q)])
    print(rows)
    check('family18_slots','换位 三字以上框 具四读者足三 同切同音框 组数 直拼全合组 两版同类组',rows,save)
    check('family18_hits','换位 框 框字数 合数 同切四音同 切字 直拼全合 旧同类 新同类 四音',out,save)
    # The printed-initial test skips bare-vowel lower spellers. Vary only
    # this condition for the third column; leave upper spellers unchanged.
    from re import fullmatch
    vari=[]
    for v in trials:
        b,name,p,col,upper,lower,a,hit,n,N,yes=v
        if col!=3 or a or not fullmatch('[aeiouy][^? /]*[1-4]',lower):continue
        ons=partition(upper,3)[0]
        if not ons:continue
        got=ons+lower
        x=chars(x for x in ff[b]if snd[x][2]==got)
        vari.append([b,name,p,upper,lower,got,x,len(x)])
    check('family18_zero','固定形 来源 切字 上读 下读 接全下字 合字 合数',vari,save)
    sample=[]
    for slot,b,N,n,g,cuts,ok,both,new,form in out:
        if N!=n:continue
        for x in g:
            sample.append([slot,b,x,ids[x],field(x,'LFW'),field(x,'释义')[:15],*data(x)[2:],cuts,ok])
    check('family18_full','换位 框 字 构形 李号 义摘 旧同音 旧类 新同音 新类 母 介 韵类 四音 切字 直拼全合',sample,save)
    # Test the written gloss marker, keeping every nonhit in the denominator.
    evidence=[];example=[]
    for c in '𘠱𘢚𘤃𘢌':
        for k,grp in [('含件',{x for x in U if c in z[x]}),('其余',{x for x in U if c not in z[x]})]:
            gloss={x for x in grp if field(x,'释义') and field(x,'释义')not in ('?','？','???')}
            for word in ('草','冷','知','人'):
                hit=chars(x for x in gloss if word in field(x,'释义'))
                evidence.append([c,k,word,len(grp),len(gloss),len(hit),hit])
                if k=='含件' and word=='草' and c=='𘤃':
                    for x in hit:
                        example.append([x,field(x,'LFW'),ids[x],field(x,'释义')[:15]])
    print('direct',[(v[0],v[2],v[4],v[5])for v in evidence if v[1]=='含件' and ('𘠱𘢚𘤃𘢌'.index(v[0])=='冷知草人'.index(v[2]))],vari)
    check('family18_gloss','件 组 检索字 组数 有释 命中 字',evidence,save)
    check('family18_grass','字 李号 形 义摘',example,save)
    import re
    tests=[]
    for a,b,place in [('𘠱','冷','左'),('𘢚','知','中'),('𘤃','草','右')]:
        for kind in ['任位','同列','同列且三列','无顶三列']:
            pick=set()
            for x in U-set('𗀦𗎒𗄻𗉝𗺣'):
                if not field(x,'释义') or field(x,'释义') in ('?','？','???'):continue
                shape=ids[x]
                if kind=='任位':hit=a in z[x]
                elif kind=='同列':
                    hit=any(re.search(pat,shape) for pat in {'左':['[⿰⿲]'+a],'中':['⿲[^⿰-⿿]'+a],'右':['⿰[^⿰-⿿]'+a,'⿲[^⿰-⿿]{2}'+a]}[place])
                else:
                    hit=re.search('⿲[^⿰-⿿]{3}$',shape)and shape[-3+'左中右'.index(place)]==a
                    if kind=='无顶三列':hit=hit and len(shape)==4
                if hit:pick.add(x)
            raw={x for x in pick if b in field(x,'释义')}
            clean={x for x in raw if b in re.sub('【[^】]*】','',field(x,'释义'))}
            dist=Counter(ty(x,False)for x in pick if ty(x,False))
            tests.append([a,b,place,kind,len(pick),len(raw),len(clean),chars(clean),sum(dist.values()),len(dist),max(dist.values(),default=0)])
    print([t[:7]+t[8:]for t in tests])
    check('family18_position','件 字样 取位 方式 可检 见字 去括注后 例 有新类 类数 最大同类',tests,save)
    tables=[]
    for a,b in [('𘫺','𘡃'),('𘣑','𘠊𘡃'),('𘤱','𘡊𘠩')]:
        heads={x for x in U if a in z[x]}
        keep={x for x in heads if z[x].replace(a,b)in db[x]}
        tables.append([a,b,len(heads),len(keep),chars(keep),chars(heads-keep)])
    print([t[:4]for t in tables])
    check('family18_swap','原件 另写 有此件 有另写 例字 余字',tables,save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
