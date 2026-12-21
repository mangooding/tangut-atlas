"""独立译写已有简明英释。中文索引仅用于匹配，不在 HTML 中复制检索库。"""
import re, json, ctypes
from bookwork import base,U,cc,eng,L,IDS,indexing,tags,pages,shortnames
from integrate import read
from functools import lru_cache
@lru_cache(None)
def han(s):
    if not s:return ''
    if hasattr(ctypes,'windll'):
        b=ctypes.create_unicode_buffer(16+2*len(s))
        n=ctypes.windll.kernel32.LCMapStringW(0x0804,0x02000000,s,-1,b,len(b))
        if n:return b.value
    return s
def dual4(rec,nodes):
    source=pages('terms4');zh=[]
    for i in range(4):
        for l in read(f'cn4-{i}.txt').splitlines():
            assert len(l.split())==(4 if len(zh)==2325 else 15),l
            zh.extend(l.split())
    assert len(source)==len(zh)==2329
    z=dict(zip(source,zh))
    assert all(z[t]==u for t,u in [('mother','母'),('father','父'),('to cut','切'),('rice','米'),('six','六'),('to sacrifice','祭祀'),('west','西'),('to think','想'),('sun','太阳')]if t in z)
    fixed={s[0]:s[1:] for s in '''𗆃纬线或井〔歧义〕 𗕬轻 𗥫轻 𗉗躺卧 𘅲普遍 𘏑普遍 𘋼记号 𘌖秫米 𗙝声息 𗗟将要 𘜍日期 𗞭细 𗡱细 𗞚瘦 𗪧瘦 𗸚瘦 𘆕瘦 𗻬稀薄 𗣧薄 𗘢稀薄 𗵪春 𗸴春 𘘘缗 𗁙栏圈 𗁚栏圈 𗁰叔母 𗄲青黑 𗈊焖煎 𗉒灯待核 𗌕网 𗌖网 𗏍争待核 𗏐讹形 𗖃各 𗡌饮 𗡲谐音待核 𗤗未识 𗧧溺爱 𗨢溺爱 𗩺甥 𗫪忘待核 𗮑求取 𗴶上衣 𗶬车舆 𗽎凸出 𗾰髓 𘆉巡行 𘎂泥 𘐃分段待核 𘔆起火 𘕦何 𘗦怜悯 𘙙悔待核 𘚞记音·正 𘝩镰 𘟮音·社 𘟯音·稷 𘟱音·顾谷 𘟲梵语音写 𘟳梵语音写 𘟵鬼待核 𘟶构字待核 𘟷文例待核 𗀣张口 𗅡角 𗢆姓氏 𗩍拥有 𗵷舍弃 𗸢音·怛 𗸤音·等 𗺑限度 𗍴圭或量名'''.split()}
    proposals={'𘟰':'梵语音写·vajra'}
    for start,labels,sz in [
        (0x187f8,'《孝经》写本字形待核 《论语》刻本字形有异 梵语音写·djo² 梵语音写·nja² 梵语音写·sja² 《华严经》待释 疑为𘊄左右互换 疑为汉之异写',8),
        (0x18d09,'疑为蕃之异写 疑为题之异写 疑为琥珀义字𗿠的讹写 phji同音组待释 lu同音组待释 鹅字同音组待释 麽竭之竭的注音 騰蛇之蛇的注音 㘅鐵之㘅的注音 疑为驯之异写 树木名次字 植物名次字 韵图第60图用字 韵图拟读tjwị¹ 疑为𗶑讹写 疑为𘁀省件 韵图𗫣异写 题记待释 俄藏Tang.27待释 六字真言末音异写 小〔韩小忙释〕 反切拟读tjị 韵图拟读tśia̱² 反切补拟字',24)]:
        assert len(labels.split())==sz
        proposals.update({chr(start+i):v for i,v in enumerate(labels.split())})
    fixed.update(proposals)
    pairs={}
    for x in IDS:
        for num in L(x):pairs[num[1:]]=x
    def xt(x,seen=()):
        if x in seen:return ''
        if x in rec:return rec[x]['g']
        if x in fixed:return fixed[x]
        a=eng(x) if x in IDS else ''
        if a in z:return z[a]
        if m:=re.fullmatch(r'= #(\d+)(\??)',a):
            y=pairs.get(m[1]);g=xt(y,seen+(x,))if y else ''
            return ('参'+g if g and len(g)<9 else '参L'+m[1])+('？'if m[2]else '')
        return ''
    res={}
    for n in nodes:
        x=n[0];q=xt(x)
        if x not in rec and not q:q=n[4] if n[4] else ''
        s=' '.join(cc.get(x,[]))
        matches=set(han(t) for t in re.findall('[\u3400-\u9fff]+',s))
        g=q.split('〔')[0].split('｜')[0]
        t=indexing(x)
        if t=='可检':
            if g and g in matches:t='短释命中索引词'
            elif '译音' in q or '音·' in q:
                if '记音' in tags(x):t='记音标签相合'
            elif '姓氏' in q and '专名' in tags(x):t='专名标签相合'
        if x in rec:w='本轮逐字归纳'
        elif x in proposals:w='编码文献注记'
        elif x in fixed:w='本谱校读'
        elif eng(x) and '#' in eng(x):w='李范文号转参'
        elif x in IDS and eng(x) in z:w='据英释简译'
        elif q:w='原谱'
        else:w='待核'
        res[x]=[q,t,w]
        if not n[4] and q and len(q)<=8 and w!='待核' and not q.startswith(('未见','未识','疑误','待考','参L')):n[4]=q
    return res
