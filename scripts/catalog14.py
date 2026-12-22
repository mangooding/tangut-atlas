"""Catalogue evidence only. Do not treat normalized pressmark titles as folio readings."""
from pathlib import Path
from hashlib import sha256
import re, argparse
from return14 import T,G,U,E,C,X,Y,check,read,chars
from collections import Counter
def collect(folder,save):
    def load(name,digest):
        data=(folder/name).read_bytes()
        assert sha256(data).hexdigest()==digest
        return data.decode('utf-8-sig')
    a=load('IOM14.html','a344fbefab85d26e2dd6e3fa0591731239ac0a33a83dce7754bdd4564db99930')
    b=load('IOM14old.html','bb59fa25d2f070a7d1e918020304a23e3f121b727c93c8d38a9341ff3ee9bff3')
    groups=[set(T),{X,Y},set(C),{x for x,y in E},{y for x,y in E}]
    scope=set.union(*groups)
    titles=[]
    relevant=[]
    history=[]
    def title(body):
        m=re.search(r'<p class="tangut [^"]*">(.*?)</p>',body,re.S)
        return ''.join(c for c in re.sub('<[^>]+>','',m[1]) if c in U or c=='□')if m else ''
    blocks=re.findall(r'<h3 id="Tang_([^"]+)">(.*?)(?=<h3|<h2|$)',a,re.S)
    for k,s in blocks:
        if '{ms.' not in s:continue
        t=title(s.split('<h4')[0])
        slots=re.findall(r'<h4 id="No_([^"]+)">(.*?)(?=<h4|$)',s,re.S)
        nums=[n for n,v in slots if '{ms.'in v]
        if not nums:continue
        titles.append([k,' '.join(nums),len(t),*[chars(set(t)&g)for g in groups]])
        for x in sorted(set(t)&scope):
            relevant.append([x,k,' '.join(nums),','.join(str(i)for i,w in enumerate(t,1)if w==x)])
        if k=='315':
            assert '751'in nums and '6382' in s and t=='𘓺𗫱𘚐𗵫𗧬𗪼'
            history.append(['1999','Tang. 315','751','6382','3091',t[1],'險','34 叶写本，见目录 611 页'])
    for k,s in re.findall(r'id="No_([0-9]+)">.*?</td>(.*?)</tr>',b,re.S):
        if '6382'not in s:continue
        if k=='315':
            assert title(s)=='𘓺𗢯𘚐𗵫𗧬𗪼'
            history.append(['1963','Tang. 315',k,'6382','3190','𗢯','舌','与新目同架号，题名第二字异读'])
        elif k=='283':history.append(['1963','另条',k,'6382','','','','同一藏号另列，题名不同，不与上条并作证'])
    assert len(history)==3 and {r[0] for r in relevant if r[0]in T}=={'𗫱'}
    print('catalogue',len(blocks),len(titles),sum(t[2]>0 for t in titles),len(relevant),len({r[0] for r in relevant}))
    print([chars(set(x[0]for x in relevant)&g) for g in groups])
    check('catalog14','新目架号 新目序号 题名计字 余59 悟幸 原53 逆甲 逆乙',titles,save)
    check('catalog14_at','字 架号 序号 题名字位',sorted(relevant),save)
    check('catalog14_diff','目录 架号 条号 藏号 李号 次字 汉题 说明',sorted(history),save)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,required=True)
    p.add_argument('--write',action='store_true')
    if not __debug__:p.error('Assertions required')
    a=p.parse_args()
    collect(a.inputs,a.write)
