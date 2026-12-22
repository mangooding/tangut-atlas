"""The 16 reversals of 1.10, read against word, phonetic and variant evidence."""
import argparse,csv,gzip,json
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
from few import variants
from revisit import inputs
from twig12 import G,E,P,B,T,read,check,chars,reduce_edges
from extend import DIR

NOTES={
'𗃗𗃱':('593 663 664','四栏俱同，后字又从𗖵承切。两者全形嵌合，前字在所检词表仅见星名，未定取音方向。'),
'𗃗𗖵':('593 4267','中隔𗃱。后两字共末三件，𗖵明切而𗃱承切，次序与取件方向相反。与上对合看。'),
'𗃡𗃵':('635 638 667 669','覆盖、戴冠与宫殿用字四栏同音。只还前两件即可，覆与宫义亦可相联，不能专主取音。'),
'𗍠𗙏':('2485 2486 2780','琴声二字连用，琴字的珠证只取左注。还末一件可写声，也可设想声件先用于琴。'),
'𗡱𗡶':('5761 939 4267','前者全形入后者，李栏 sjij 与 śjij 有别，不能抹去声母差别；英藏对音字串未交。'),
'𗦳𗧼':('418 7485 3291','三栏同，克栏不全。若依律文官称改读，瓜州证落在甲。原迹未决，保留两读。'),
'𗪛𗧊':('7308 14619 1920 4614','扬名、宣说与出声的语境相近，二字读音相隔。共同的末部仅需一件，不必整字相承。'),
'𗰟𗳺':('10252 9614 9615','碾场与彼此义远，场又有异写换末的试案，勿把共末两件释作同音。'),
'𗲾𗐾':('1183 9492 3144 3145','猿猴与宋、孙所用两字同音同切，后字添首。前字珠证来自左注，不能以左注代用词。'),
'𘅙𘅤':('16139 16519 2879 6195','行迹、足迹与写字、书写义近。李、龚调不同，克栏元音有别。俄藏4597的书手称谓另证乙义。'),
'𘖻𘕕':('18265 2581 9077','三棱镞与数词三异读。可反设借三之件写镞，惟汉译含三不足以证明取件。'),
'𘙰𗴮':('9761 16972','同类两序同译，后字在前字上加件。语序可倒，形序与用字早晚仍须分查。'),
'𘛦𗦖':('13411 14102 4486 7178','与下对同缺末件。朝夕和宫室两边不同音，末件不能一概作音符。'),
'𘛦𗫈':('13411 17279 4182 8114','两端同音同切。明切在今，承切在另一字。同一末件也进入异音的宫字。'),
'𘝻𗂧':('357 17892 17905','郭国、孤竹国都以甲居首乙居末。词可同见，汉语转写和西夏语国名通称分用。甲本来只有一件。'),
'𘞈𗟓':('12761 12779 5348 17973','田单、丹阳两词，前后两位置俱可换。两字同承一切，所见支持同音代书，仍不定谁先加件。')}

def sources(path):
    meta={r['name']:r['sha256']for r in csv.DictReader((DIR.parent/'legacy'/'inputs.tsv').open(encoding='utf-8-sig'),delimiter='\t')}
    for f in ('entries.json.gz','wenhai.json.gz'):
        assert sha256((path/f).read_bytes()).hexdigest()==meta[f]
    raw={r[0]:r[7]for r in json.load(gzip.open(path/'entries.json.gz'))['rows']}
    wh={r['char']:r for r in json.load(gzip.open(path/'wenhai.json.gz'))['heads']}
    vals={x:[raw[x][i]for i in (0,1,3,4)]if x in raw else ['']*4 for x in G}
    return vals,wh

def relate(x,y):
    a,b=[G[c]['见组'] for c in (x,y)]
    if not a or not b:return '缺'
    if a==b:return '同'
    return '顺'if '瓜碑牌珠'.index(a)<'瓜碑牌珠'.index(b)else '逆'

def components(pairs):
    groups=[]
    for x,y in sorted(pairs):
        g={x,y}
        for c in groups[:]:
            if g&c:g|=c;groups.remove(c)
        groups.append(g)
    return groups

def report(path,save):
    z,r,l,words,e=inputs(path)
    vals,wh=sources(path)
    vf,_=variants(path/'few11var.html',z)
    eras={v['字']:v for v in read('early10')}
    twig={(v['甲'],v['乙']):v for v in read('twig12')}
    assert set(NOTES)=={x+y for x,y in E}
    def fq(c):
        t=wh.get(c)
        if not t:return ''
        return ('明'if t['stated']else '承')+t['via']+' '+t['fanqie'][:2]
    def loc(c):
        row=eras[c]
        return ' '.join(k+row[h]for k,h in zip(['司','款','碑','牌','词','注','俄词','俄注'],list(row)[3:11]) if row[h])
    def equal(a,b):
        v,w=vals[a],vals[b]
        return ''.join('缺'if not i or not j else '同'if i==j else '异'for i,j in zip(v,w))
    def fmt(x):return '/'.join(s or '—'for s in vals[x])
    rows=[]
    for x,y in sorted(E):
        u=twig[x,y]
        ids,note=NOTES[x+y]
        refs=[]
        for i in ids.split():
            s=words[int(i)-1]['word']
            assert x in s or y in s,(x,y,i,s)
            refs.append(i+s)
        token=u['最短各段']
        assert len(token.split())==1
        rows.append([x,y,loc(x),loc(y),z[x],z[y],fmt(x),fmt(y),equal(x,y),fq(x),fq(y),u['邻接'],token,
            ' '.join(c+'='+s for c in (x,y) for s in sorted(vf[c]) if token not in s),
            ' '.join(refs),note])
    check('contrary12','甲 乙 甲位 乙位 甲形 乙形 甲四栏 乙四栏 逐栏 甲切 乙切 邻接 还段 失段异形 参词 考按',rows,save)
    edges=reduce_edges(P)
    group=[]
    for title,pool in [('原',P),('去传递',edges),('只计碑珠',[(x,y)for x,y in P if {G[x]['见组'],G[y]['见组']}==set('碑珠')])]:
        for mode in ('顺','逆','同','缺'):
            pairs=[(x,y)for x,y in pool if relate(x,y)==mode]
            if not pairs:continue
            flags=Counter(equal(x,y)for x,y in pairs)
            group.append([title,mode,len(pairs),len(components(pairs)),sum(a[0]!='缺'for a in map(lambda p:equal(*p),pairs)),
                sum(equal(x,y)[0]=='同'for x,y in pairs),sum('缺'not in equal(x,y) for x,y in pairs),flags['同'*4],
                sum(z[x]in z[y]for x,y in pairs),sum(wh.get(x,{}).get('via','!')==wh.get(y,{}).get('via','?')for x,y in pairs)])
    print(group)
    check('contrary12_count','范围 方向 对数 不重字组 李可比 李同 四栏可比 四栏同 甲形全入乙 同切源',group,save)
    out=[]
    for i,c in enumerate(sorted(map(chars,components(E))),1):
        a=[(x,y)for x,y in sorted(E)if x in c]
        out.append([i,c,' '.join(x+y for x,y in a),sum((x,y)in edges for x,y in a),
                    sum(equal(x,y)=='同'*4 for x,y in a),' '.join(sorted({twig[x,y]['最短各段']for x,y in a}))])
    check('contrary12_groups','组 字 逆对 邻接数 四栏同 还段',out,save)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,required=True)
    ap.add_argument('--write',action='store_true')
    if not __debug__:ap.error('Assertions required')
    a=ap.parse_args()
    report(a.inputs,a.write)
