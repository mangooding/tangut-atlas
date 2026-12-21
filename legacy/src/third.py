from bookwork import *
from integrate import read
import base64,html,hashlib
terms='''𗥛骨 𗁻骨骼 𗟂骨架 𗾰髓 𗧜髓 𘗛骨 𘚷圆骨 𗼝圆骨 𗀪孔雀 𗀝鸡 𗿤生育 𗋽水 𗺕草 𗼻土地 𗗚海 𗄊全 𗩾极 𘑽旋转 𘛣译音 𗞔香 𗶯车驾 𗒔姓氏 𘃻姓与译音 𘔗音写 𘝰音写 𘄎清 𘔚红 𗨑音写 𗶃姓氏 𗫬痛苦 𗓍急流 𗄙音写 𗄐音写 𗮯上身 𘙌助词 𘙘高歌 𘘹姓氏 𘘺宠爱 𘙖瓮 𗘔发誓 𗘗虹 𗘚青绿 𗘛染色 𗼉岁 𗙙记音 𗌦水泊 𗉄炒 𗆶芜菁 𗙘钟 𗉒灯待核 𗏍争待核 𗫪忘待核 𗉃灯 𗸤记音 𘞉石料 𗜁墨 𗲉有 𗸈两读 𗚋枝 𗚵柳 𗛼树瘤 𘖻箭头 𗊁泥类 𗋝洗涤 𗺗青草 𗺤药草 𗺰毒草 𗽋亩 𗀥卵 𗇱卵 𗈈卵 𗂂肉 𗜢梁木 𗛩梁木 𗪑圈 𗫚圈 𗮕夜 𗪬夜 𘐽雷声 𘐼雷声 𘄹拂拭 𘴅跳 𗱸石 𘟪铁 𗵆成就 𘀹虫名 𘁎地名 𘅬围 𗿱母 𗙪音写'''
# 三个有反切或据以反推构形的例组，按论文校核左右、上下部件
assert leaves('𘄎')[1]+leaves('𘃻')[0]==leaves('𘝰')
assert leaves('𘔚')[0]+leaves('𘃻')[0]==leaves('𘔗')
assert leaves('𗟩')[0]+leaves('𘃻')[0]==leaves(c(32))
assert all(leaves(x)[0]+leaves('𗓍')[:-1]==leaves(y)for x,y in [('𗫬','𗨑'),('𗶃',c(31))])
assert leaves('𗄐')[:2]+leaves('𗮯')==leaves('𗄙')
assert leaves(c(16))[1:]==leaves('𗵆')[1:]
assert len(edges3)==len({(r[0],r[1])for r in edges3})==45
assert len(cc)==6130 and sum(x in cc for x in S)==713
assert [sum(level(x)==k for x in S)for k in range(6)]==[35,44,39,48,57,510]
assert len(strongph)==23 and len(seq)==40 and len(sh)==14 and len(ph)==97
assert len([x for x in S if '记音' in tags(x)])==134
def latest(s,data):
 names={w[0]:w[1:]for w in (terms+' 𗗵牦牛 𗗹腹带 𗾑甥 𗯈踪迹 𗿚音写 𘅒额 𗙮脚印 𘁰筋节').split()}
 for r in data['nodes']:
  if r[0] in names and not r[4]:r[4]=names[r[0]]
 rec={}
 for x in sorted(S):
  rec[x]=dict(l=level(x),status=indexing(x),tag=tags(x),refs=refs.get(x,[]),sem=sh.get(x,[]),ph=ph.get(x,[]),seq=seq.get(x,[]),hi=x in strongph,match=x in highseq,sg=sig3(x))
  assert x in U and all(y in U for ys in rec[x]['ph'] for y in ys[2])
 imgs=pages('rasterhits');assert len(imgs)==282 and len(set(a[0]for a in imgs))==139
 counts=Counter(a[0]for a in pages('meta'))
 assert sum(counts.values())==3842 and len(counts)==34
 data['third']=dict(rec=rec,edges=edges3,fields=sem,null=null,imgs=imgs,counts=dict(counts),controls=pages('ocrcheck')[1],plates=plates)
 intro=s.index('<div><p class="lead">');end=s.index('<section id="updates"')
 s=s[:intro]+'''<div><p class="lead"><strong>从“骨”字的右半边，找回三个失去联系的字。</strong>沿着古字书留下的取件记录，再去核对词义、读音和传本。每个字都能点开查证。</p><p class="small">本轮逐字复查 733 字　·　全谱收录 6,177 条　·　<a href="#whole">翻阅《掌中珠》</a></p></div></div>'''+read('third.inc')+s[end:]
 s=s.replace('2,581 字补证</title>','733 字复核</title>').replace('西夏文字考察　补证','西夏文字考察　续考').replace('<a href="#updates">补证','<a href="#third">续考</a><a href="#updates">补证')
 s=s.replace('补证　／　从旧谱','上轮补证　／　从旧谱').replace('旧谱孤立 · 尚待补证','上轮余数 · 733 字').replace('本轮未命中','上轮未命中').replace("'尚待补证'","'上轮待补证'")
 s=s.replace('<option value="eb">','''<optgroup label="733 字续考" id="newoptions"></optgroup><option value="eb">''')
 s=s.replace('st=e[2],ok={all:true,','st=e[2],ok={all:true,...thirdFilters(x),')
 s=s.replace('...r.slice(3,10),r[15]','...r.slice(3,10),r[15],tsearch(x)')
 s=s.replace(' out+=annex(x);',' out+=thirdShow(x);out+=annex(x);')
 s=s.replace("function plusrows(k){","function plusrows(k){if(k==='third')return thirdRows();")
 s=s.replace("isol:'未连线字补证'","third:'余下733字逐字核查',isol:'未连线字补证'")
 s=s.replace('startExtra();roots(0);',read('third.js')+'\nstartThird();startExtra();roots(0);')
 s=s.replace('</style>',read('third.css')+'</style>')
 dig='\n'.join(hashlib.sha256((base/f).read_bytes()).hexdigest()+'  '+f for f in ['n5031.pdf','n5217.pdf','n144.pdf','n5314.pdf','zzmanifest.json','ccidx.json.gz','rasterhits.json'])
 s=s.replace('@@THIRDSRC@@',html.escape(dig+'\n\n'+'\n\n'.join(read(f) for f in ('sieve.py','bookwork.py','folio.py','reader.py','compareplates.py'))))
 s=s.replace('https://www.unicode.org/iso10646/edition7/charts/blocks/U18D00.pdf','https://www.unicode.org/Public/18.0.0/charts/PDF/U18D00.pdf')
 # 图片不随字表 JSON 解码。首次打开图册时再载入当前图。
 gallery=''.join('<script type="text/plain" id="plate'+str(i+1)+'">'+base64.b64encode((base/'zzz'/f'{i:05}.jpg').read_bytes()).decode('ascii')+'</script>' for i in range(46))
 return s.replace('</body>',gallery+'</body>')
