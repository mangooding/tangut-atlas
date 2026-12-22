"""Test positional concentration over all single pieces, plus a word check."""
from nucleus15 import U,chars,check,read,Path,argparse,index,Counter
from revisit import inputs
from contrary12 import sources

def run(folder,save):
    z,r,l,w,_=inputs(folder)
    ix=index(z)
    snd,_=sources(folder)
    def fq(x):
        return {v[27]+v[28]for v in r[x]if v[27]in U and v[28]in U}
    def sig(x):
        if len(snd[x])==4 and all(a and '?'not in a for a in snd[x]):
            return tuple(snd[x])
    def mode(s):
        c=Counter(sig(x)for x in s if sig(x))
        if not c:return [],''
        top=min(c,key=lambda key:(-c[key],key))
        return [x for x in sorted(s) if sig(x)==top],'/'.join(top)
    out=[]
    singles={t['改一段'] for t in read('reduce15_seed') if t['件数']=='1'}
    pieces=sorted(set(''.join(z.values())))
    for part in pieces:
        members=ix[part]
        mid={x for x in members if z[x].count(part)==1 and not z[x].endswith(part)}
        final={x for x in members if z[x].count(part)==1 and z[x].endswith(part)}
        for name,g in [('全',members),('非末',mid),('末',final)]:
            same,sound=mode(g)
            shared=set.intersection(*(fq(x)for x in same))if same else set()
            out.append([part,int(part in singles),name,len(g),sum(bool(sig(x))for x in g),len(same),sound,
                        chars(same),' '.join(sorted(shared)),chars(g-set(same))])
    check('role15','件 今给单件 位置 参字 可比 最大同音数 四栏 众数诸字 共切 余字',out,save)
    # All examples of five pieces; supply dictionary word indices, not the corpus.
    refs=[]
    for p in '𘧫𘫨𘧖𘨅𘧛':
        for x in sorted(ix[p]):
            words=[str(i)for i,t in enumerate(w,1) if x in t['word']]
            refs.append([p,x,z[x],l.get(x,''),'/'.join(sig(x)or()),' '.join(sorted(fq(x))),len(words),' '.join(words)])
    check('role15_at','件 字 形 李音 四栏 反切 词数 词号',refs,save)
    perfect=[t for t in out if t[2]=='非末'and t[3]==t[4]==t[5]>=7 and t[8]]
    print(len(singles),len(pieces),[(t[0],t[5])for t in perfect])
    print([(t[0],t[2],t[3:6],t[8])for t in out if t[0]in '𘧫𘫨'])
    print([(v['字'],v['参字'],v['同词号'])for v in read('reduce15_pairs') if ' 'in v['同词号']])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    run(a.inputs,a.write)
