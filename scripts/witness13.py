"""Concordance of public transcriptions, and sensitivity to an early inscription.
No text is redistributed. Positions are one-based among the indexed 5989 signs.
"""
from pathlib import Path
from hashlib import sha256
import argparse
from epoch13 import U,read,check,chars,strings,dating,phases,O,S,T,G,E,J,C
from lock12 import close

SHA='820fe592c8c0b1512867c70e5c84395a042667f3'
NAMES=['《妙法莲华心经》Инв.№4072.md','《妙法莲华心经》天理大学藏残片_编号26-16.md',
       '《妙法莲华心经》英藏No.3862.md','萬病散.md']
LOC=['俄4072','天理26-16','英3862','山嘴沟K2:197']
BRIDGE='𘈩𗾞𗼕'
FOCUS='𘓦𘓧𗟦𗼕𘅝𗞠𗺁𗅁𘕗𘑯'
def study(path,save):
    z=strings(path)
    first={x for x,y in E}
    last={y for x,y in E}
    roots={t['字']:t for t in read('roots12')}
    groups=[set(T),first,last,set(C),set(roots),set(FOCUS)]
    scope=set.union(*groups)
    src=[]
    loci=[]
    for i,name in enumerate(NAMES):
        file=f'lotus13_{i+1}.md'
        s=(path/file).read_text(encoding='utf-8-sig').strip()
        line=''.join(x for x in s if x in U)
        src.append([LOC[i],file,'https://github.com/tinbreaker/tangut-text/blob/'+SHA+'/'+name,
                    sha256(s.encode()).hexdigest(),len(line),len(set(line)),*[chars(set(line)&v) for v in groups]])
        for x in sorted(set(line)&scope):
            at=[str(j+1)for j,c in enumerate(line)if x==c]
            loci.append([x,LOC[i],len(at),','.join(at)])
    assert not any(t[6]for t in src)
    check('witness13','文献 本地文件 出处 规范散列 字次 字种 原77 逆见甲 逆见乙 原53 义音形14 专查',src,save)
    check('witness13_at','字 文献 次数 字位',sorted(loci),save)
    for t in src:print(t[0],t[4:])
    extra=[]
    m=phases()
    assert set(BRIDGE)<=m[1]
    # Liu 2020 pp. 13-14 fig. 10: tentative only, no amended cyclical year.
    for s in ('𘈩𗾞',BRIDGE):
        a=[m[0],set(s),m[1]-set(s),*m[2:]]
        seed,p,_=dating(z,O,a)
        assert len(p)==len(seed)
        extra.append([s,'莫高窟65窟西龛南侧','刘永增，图十。只作试读，福为人名的一部分。',len(seed),len(p),chars(seed-S),chars(S-seed)])
    check('witness13_dunhuang','试纳 位置 说明 最少 不交组 新取 撤去',extra,save)
    print('with inscription',[(r[0],r[3])for r in extra])
    fragments={v['甲']:v['还段']for v in read('contrary12')}|{'𗅠':'𘤘𘠴'}
    out=[]
    for x,v in sorted(fragments.items()):
        assert v in z[x]
        seed,p,_=dating(z,O,m,loans={a:b for a,b in fragments.items()if a!=x})
        assert len(seed)==len(p)
        out.append([x,v,'局部'if len(v)<len(z[x])else '全形',len(seed),len(p),chars(seed-S),chars(S-seed)])
    print('remove each',[(r[0],r[3])for r in out])
    check('witness13_omit','撤回字 片段 长度类 最少 不交组 新取 撤去',out,save)
    data=[]
    new={r['字']:r for r in read('gate13')}
    for x,t in roots.items():
        data.append([x,t['试分'],t['共形'],t['所指'],G[x]['见组'],' '.join(r[1]for r in loci if r[0]==x),
                     G[x]['牵连数'],new[x]['牵连数'],new[x]['最少解'],new[x]['无式'],C.get(x,''),fragments.get(x,''),t['限制']])
    check('witness13_roles','字 试分 共形 所指 四组首见 补见 原牵连 今牵连 最少解 无式 整批片段 预支片段 限制',sorted(data),save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',required=True,type=Path)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    study(a.inputs,a.write)
