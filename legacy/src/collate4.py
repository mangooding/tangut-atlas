"""只接受图版、义项或记音对应可交叉检查的位置。一个格可有局部试读。"""
from bookwork import pages
from collections import defaultdict
def apply4(mp):
    def note(d,t):
        if t not in d.get('note',''):d['note']=(d.get('note','')+t)
    for k,h in {(22,2,1):'人躰上',(27,1,1):'泥舍',(27,2,2):'体工',(27,2,5):'錘子／鈴',(27,3,6):'硃／赤沙',(27,6,5):'盂／盤',(33,5,2):'察檢判憑',(34,5,2):'都案判憑',(34,6,2):'蹤迹見有',(37,1,1):'琵琶',(38,3,5):'韉'}.items():
        d=mp[k]
        if d['g']!=h:
            if '／' in h:note(d,'同格分段，中间斜线是校读所加。')
            else:note(d,'初录作“'+d['g']+'”，此处据图重读。')
            d['g']=h
    for k in [(22,3,i)for i in [1,3,4,5,6]]+[(22,4,2)]:
        note(mp[k],'小注“尼”旁另有近“卒”的字，合注待校。')
    def put(k,word,hint=''):
        d=mp[k]
        if d['src'].startswith('c') or d['src']=='旧谱试读':return
        if d['w'] and d['w']!=word:
            if len(word)!=len(d['w']):return
            word=''.join(v if v!='□' else u for u,v in zip(word,d['w']))
        if word!=d['w']:
            d.update(w=word,src='据图试读')
            if hint:note(d,hint)
    for t in '''7.6.1𗹦𘓷𗨁 7.6.2𗹦𘍦𘇂 7.6.3𗹦□□ 8.2.1□𘓷𗨁 8.2.2□𘍦𘇂 8.3.1𘓐 8.4.1𘓐𘓷𗨁 8.4.2𘓐𘍦𘇂 8.4.3𘓐□□ 8.6.2𘓺𗹦 8.6.3□𗹦 8.6.4□𗹦 8.6.5𗨁𗹦 9.3.5𗵫□ 10.4.2𗼑□ 10.4.3𗼑□ 10.4.4𗼑□ 10.6.3𗩟𗜍 10.6.5𗼑𗜍 11.1.3𗤁□ 11.2.4𗩟𗵫 11.2.5𗹦□ 11.6.1𗵒□ 12.1.1□𗵫 12.1.2□𗵫 12.6.1𗼑□ 13.1.3𘚶□ 13.1.4𘚶□ 13.1.5𘚶□ 13.2.1𗵒𘚶 13.2.3𘚶𗰞 13.6.2𗥃□ 13.6.3𘉋□ 14.1.1𗩟𗼑 15.1.1𗹦□ 15.1.2𗹦□ 15.1.3𗾔□ 15.1.4𗾔□ 15.2.1𗹦□ 15.2.2𘚶□ 15.2.3𘚶□ 15.3.5𗈪□ 15.4.1𗍫□ 15.4.3𗈪□ 15.4.4𗍫□ 16.4.1𘉋𘑗 16.4.2𗥃□ 16.4.5□𗊯 17.1.2𘑗□ 17.4.4𗊯□ 17.5.1𗢌𗈾 17.5.4□𗝒 18.2.3𗵒□𗤻 18.3.1𗱸□𗤻 18.3.4𗤻□ 18.3.5𗝠𗫴 18.4.1□𗫴 18.5.4□𗫴 18.6.3□𗫴 18.6.5𗱸□ 19.3.1𗆶□ 20.2.6𗉄𘌐 20.3.5□𗰞 21.2.4𗿼𘎃 21.5.2𗀝□ 22.3.1𘓐 22.3.3𗼃𘓐 22.3.4□𘓐 22.3.5□𘓐 22.3.6𗭩𘓐 22.4.2□𘓐 23.1.4𗐴□ 23.1.5□𗐉 23.3.2𗤶𗤷 23.5.4𗥛□ 24.5.2𗤁□□□ 25.4.2□□𗤻□ 26.6.3𗱸□ 27.1.4𗝠□ 27.1.5𗝠□ 29.6.2𗐴□ 29.6.4𗐴□ 30.2.4𗁅□ 30.2.5𗵒□ 36.6.4𗤁□□ 37.4.2𗤻□ 37.4.3𗤻□ 37.6.4𗤻□ 38.1.5𗋔𗘧'''.split():
        import re
        u=re.match(r'(\d+)\.(\d+)\.(\d+)(.+)',t);k=tuple(map(int,u.groups()[:3]))
        put(k,u[4])
    for k,d in mp.items():
        n,c,i=k;g=d['g']
        if n==10 and c==6 or n==11 and c==1 and i==1:put(k,'□𗜍')
        if n in [32,33] and g.endswith('司') and d['h'].endswith('囉') and len(d['h'])==3:put(k,'□□𗅂')
        if n==19 and g.endswith('菜') and d['h'].endswith('那'):put(k,'□'*(len(d['h'])-1)+'𗒞')
        if n==20 and c==2 and g.endswith('米'):put(k,'□𘌐')
        if n in [28,29] and g.endswith('床') and '追' in d['h']:put(k,'□𗶧')
    # 不将版刻重复的形直接当成已识文字。只在语词、音注和原栏同时支持时暂拟。
    cuts=pages('cut4');positions={};freq=defaultdict(int)
    for j,(ki,f,box) in enumerate(cuts):
        k=tuple(ki);positions[j]=(k,f,freq[k,f]);freq[k,f]+=1
    for f,t,jj,samples,gl in pages('types4'):
        if f!='m':continue
        opts={'精':('法','𗹙'),'辛':('人','𗢨'),'法':('法','𗹙'),'墨':('日','𗾔'),'盧':('石','𗱸'),'皆':('金','𗵒'),'抽':('六','𗤁'),'名':('不','𗅋'),'寧':('雲','𗋑'),'沒':('天','𗹦'),'泥':('人','𘓐'),'西':('木','𗝠'),'勿':('孝','𘓓'),'聖':('聖','𗼃'),'追':('床','𗶧'),'疾':('白','𗴂'),'黑':('黑','𗰞')}
        if t not in opts:continue
        token,x=opts[t]
        for j in jj:
            k,_,p=positions[j];d=mp[k];l=len(d['h'])
            if token not in d['g'] or d['w'] or p>=l:continue
            put(k,'□'*p+x+'□'*(l-1-p),'参照同一汉字注音下的重复字形，位置待校。')
    for k,d in mp.items():
        if not d['i'] or d['src'].startswith('c')or d['s'] or not d['g']:continue
        g=d['g']
        if len(g)!=len(d['a']):continue
        chars=['□']*len(g)
        for t,x in [('人','𗕌'),('花','𗒆'),('下','𘒂'),('宿','𗍏'),('雨','𗘼'),('五','𘓬')]:
            if t not in g:continue
            js=next(e[2]for e in pages('types4') if e[0]=='a'and e[1]==t)
            for j in js:
                k2,_,p=positions[j]
                if k2==k and p<len(g)and g[p]==t:chars[p]=x
        if set(chars)!={'□'}:
            d['s']=''.join(chars);note(d,'左注据复现位置和译音记录暂拟，字形仍须复核。')
            if not d['src']:d['src']='左注试读'
    return mp
