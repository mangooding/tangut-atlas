from supplement import *
import html
def read(k):return (base/k).read_text(encoding='utf8')
words='''𗝠树 𗿳时 𘟪铁 𘗅锡 𘖬针 𘖺钻 𗿒大 𗛭树名 𗜇木名 𗾓午 𗾮何时 𗿮父辈 𗬴等同 𗳥忍耐 𘆃猿 𗾖男子 𗿷有 𘞃旗 𗿻凤凰 𗿼鸟 𘎃鸟 𗿉烟雾 𘔳烟气 𗊌汗 𗊻汗 𗞦熏 𘴂神 𗼍近亲 𘴇燕 𘓱天 𗿦雌 𗿽鸟名 𗼙帝 𗶠坐 𘝑坐 𗑷全 𗊃酒 𗊖酒 𘗴腰 𗾆腰 𗁮肉 𗊉油滑 𘋩后缀 𘌤条 𗅏穿透 𘂆亦 𗜋海棠 𗝑胡桃 𗞎梨 𗫴果 𗝛李 𗾔日 𗼑月 𗵒金 𘊟银 𘗊铜 𗱸石 𗝒木炭 𗛁栗 𗞠杏 𗞓樱桃 𗞈葡萄 𗠏咽 𗍂喉 𗐴耳 𘙢聋 𗵿眉 𗐉毛 𗑉眼 𗮺肺 𗨊胆 𗮶脾 𗮰肝 𘀟腹 𘀥肚 𗁅手 𘃎掌 𗸍勤 𗸐勤 𘊵技 𘝦技 𘛍幼儿 𘛜幼儿'''
extra_names={s[0]:s[1:] for s in words.split() if len(s)>1}
extra_names.update(dict(zip('𗐛𗽹𘒞𗼘𘇻𘟄𗪂𗪉',['众多','市场','聚集','月','舅','舅','舅','外甥'])))
def page(s,data):
    assert chosen==set('𗝠𗿒𗿳𘜶𘟪') and len(extra)==1201 and len(pairs)==45202
    assert [len(c)for c in connected]==[127,272,752]
    assert [counts2[k] for k in range(5)]==[135,281,664,768,733]
    assert known&pairs.keys() and len(known)==176
    assert len({x for x in valid if '𘤅' in IDS[x]})==111
    assert sum(bool(x in cc) for x in isol)==2553
    assert len(isol&(sets[7]|sets[11]))==725 and len(sets[10]&isol)==217
    assert len(set(witness)&isol)==1307
    assert new==list(map(chr,range(0x187f8,0x18800)))
    assert all(x in U and y in U for x,_,ps,_ in forms for y,_ in ps)
    assert all(x in IDS for x in extra_names)
    for r in data['nodes']:
        if r[0] in extra_names:r[4]=extra_names[r[0]]
    for x in new:data['nodes'].append([x,'',int(U[x]['RSUnicode'].split('.')[-1]),'','','','','','','','新补码位，留待拆分','',0,0,0,'',1])
    data['add']=serialize()
    s=s.replace('从 6,169 个字形反推','2,581 字补证').replace('卷二</span>','补证</span>').replace('<a href="#roots">候选字','<a href="#updates">补证</a><a href="#roots">原谱')
    start=s.index('<div><p class="lead">')
    end=s.index('<figure class="panel ink"',start)
    s=s[:start]+'<div><p class="lead"><strong>一批字可以只贡献一部分笔画。</strong>把早期碑刻、字书的拆字说解和词汇用例放在一起，就能找回被整字比对遗漏的线索。</p><p class="small">原谱 6,169 条，按 Unicode 18.0 补齐至 6,177 条可查记录。旧谱关系原样保留。</p></div></div>'+read('reading.inc')+s[end:]
    s=s.replace('</style>',read('extra.css')+'</style>').replace("roots(0);setcase(0);",read('extra.js')+'\nstartExtra();roots(0);setcase(0);')
    s=s.replace('旧谱共','旧谱共').replace('五个优先候选','原谱五个表音候选').replace('两种关系均未找到','原谱未连线 · 2,581 字').replace('主比较暂排除','旧谱主比较暂排除')
    s=s.replace('全部 6,169 条</option>','''全部 6,177 条</option><option value="eb">五个早见候选</option><option value="recur">字书反复取用 · 10 字</option><option value="s0">旧谱孤立 · 有字书依据</option><option value="s1">旧谱孤立 · 优先比对</option><option value="s2">旧谱孤立 · 宽松线索</option><option value="s3">旧谱孤立 · 仅有用例</option><option value="s4">旧谱孤立 · 尚待补证</option><option value="reach">字书接回旧图 · 127 字</option><option value="zz">掌中珠抽样</option><option value="st">凉州碑 · 原孤立字</option><option value="gold">金碎掌置 · 原孤立字</option><option value="maxims">新集锦合辞 · 原孤立字</option><option value="u18">补入八个码位</option>''')
    s=s.replace('const ok={all:true,',"""const e=v(x),st=e[2],ok={all:true,eb:EV.first.includes(x),recur:st>=0&&[...e[5]].length>=2,s0:st===0,s1:st===1,s2:st===2,s3:st===3,s4:st===4,reach:e[6]===0,zz:eg(x).palm.length,st:st>=0&&e[3][10],gold:st>=0&&e[3][7],maxims:st>=0&&e[3][11],u18:enew(x),""")
    s=s.replace("bad:r[10],sup:","bad:r[10]&&!enew(x),sup:").replace("return [x,code(x),r[1],","return [x,code(x),r[1],r[1].replaceAll('𘤅','𘢋𘠁'),e[8],e[0],e[1],")
    s=s.replace('227 条提示词',str(sum(bool(r[4])for r in data['nodes']))+' 条提示词')
    s=s.replace(" if(a[16])out+=", """ out+=annex(x);
 if(enew(x))out+='<p class="small">查 '+outlink('https://www.unicode.org/Public/18.0.0/charts/PDF/U17000.pdf#page=63','主区末页原字')+'</p>';
 else if(a[16])out+=""")
    s=s.replace("out+='<div class=\"shared\">", "if(bits.length)out+='<div class=\"shared\">")
    s=s.replace(" let rows;\n if(type==='edges')"," let rows=plusrows(type);\n if(rows){}else if(type==='edges')").replace("nodes:'西夏字形记录'","isol:'未连线字补证',forms:'字书取件依据',pair:'音义对照',palm:'掌中珠抽核',nodes:'西夏字形记录'")
    s=s.replace('其中 24 个补充区字','旧谱中 24 个补充区字').replace('全部记录可查。','全部记录可查。',1)
    hashes='\n'.join(hashlib.sha256((base/k).read_bytes()).hexdigest()+'  '+k for k in ('unicode.txt','web.html','whc.jsonl','ccidx.json.gz','attest.json.gz'))
    s=s.replace('<option value="u18">','<option value="kin">节亲门 · 原孤立字</option><option value="u18">').replace('u18:enew(x)','kin:st>=0&&EV.books[x]?.["tiansheng-kinship"],u18:enew(x)')
    s=s.replace("当前转录无唯一可用字位","当前反切数据缺唯一字位").replace('两套规则均未找到可比较字对。可以从部件继续查阅。无匹配不能证明这是首创字。','原谱的整字增件、同音换件均未命中。本轮补证另列在上方。')
    s=s.replace('全文中没有','全文中没有').replace("+(note?'<em>'", "+(note&&note!==gl(x)?'<em>'")
    s=s.replace("'+(a[8]||'当前反切数据缺唯一字位')+", "'+(a[8]||v(x)[8]||'当前反切数据缺唯一字位')+")
    return s.replace('@@BHASH@@',hashes).replace('@@BRIDGE@@',html.escape(read('bridge.py'))).replace('@@SUPP@@',html.escape(read('supplement.py')))
