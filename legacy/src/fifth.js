const V5=DB.five,K5=V5.rec,zz5=Object.keys(K5),ord5='hwgs',get5=k=>G4.find(v=>fkey(v)===k),ident5=x=>V5.zh[x]||({'空释':'合编本明标暂无解释','无索引':'暂无中文字段或未收'}[F4.cross[x][1]]||'未核');
const focus5={
'𗅿':'释文中“不、清”二字相邻。“不”保留第一件，“清”保留右件。否定关系与构形顺序相合。在本组里，这条比只凭近义配字更有说服力。',
'𘆾':'释文开头就是“马、齿”。分别取两字左件，先后拼合。可以说明所指与马齿有关，牲畜年龄的引申还要另看辞例。',
'𗮃':'“箭”和“鸣”之间隔了一个字。前者取左，后者取右，可解释响箭。在《掌中珠》研究本中还须区分它给汉字注音的用法。',
'𗝧':'取“破”上部和左部，舍去末件。再从另一破裂义字取最右一件补入。前三形里的木形也能表义，右件究竟标义还是区别字形，仍待证。',
'𗕝':'取“自己”的前两件和“缩”的末两件。这一解还能区别单说“缩”和“自己缩起来”。释文中另有重复字，不可据此证明历史先后。',
'𗲅':'两个来源字共有中间一件，分界可放在它前面或后面。可以复原三件次序，暂时不能决定中间件由谁提供。',
'𗖯':'上字取左。下字分成三件，取顶和右下，跳过左下。反切下字拟音 xa¹，目标拟音 ˑia²，调类并不吻合。可复原字形，暂不把它当作无疑的表音规则。',
'𘜊':'上字的全形窄化，右部取下字首件或末件，两端相同。反切下字的 jar¹ 与目标一致。这个字将整字压缩和选取局部放在了同一个结构里。',
'𘜋':'首行以“失”切声母，右部取下字中间。“潘”的第二行反切改用“唱”作上字，不能同样复形。两个切法对字形的解释力不同。',
'𗬪':'释文相邻二字有“外、美”之意。首字保留两件，第二字取左件。与光亮、平光的关系应从整条释义理解。',
'𗙉':'释文将气息与逼迫连用，可以解释噎塞。第二个字取连续两件，不能直接把其中某一件释为噎。',
'𗘏':'“送”和“遣”都在释文中。两段拼合后构件没有多余，但两个同义字也可能是后出的解释。',
'𗅽':'“暗”与两个迟钝义字均能拼合。后者同有一个部件，单凭这一件区分不了来源。',
'𗠶':'“孔”和“穿刺”能提供全部部件，但在释文中的出现顺序相反。这是一条允许换序才成立的候选。',
'𘍄':'两个咒诅义字分别供一件。释文中另有重复词，不据此认定这两个字先造。',
'𘏃':'满与溢相近，两件都可以在释文中定位。仍要区别取件和同义联想。',
'𗅬':'否定词与堕胎义字相隔较远。“不”还可能只是解释胎未足月的一般否定，故存疑。',
'𗀛':'首字有多个义项，末字与目标都可释为敞开。不能仅靠这条拼法决定具体义项。',
'𗔜':'释文与快、速相关，但两个供件字的常见单字义难以直解。列入反例检查。',
'𗴬':'同件有两种来源选择，其中一个字的常见义为死，语义牵强。只保留字形记录。',
'𗹊':'“穷尽”和“贫穷”不能混同。本条有八种拼法，组合数多恰好说明无法依此择定一对来源。',
'𗻽':'释文里同时提到野兽与数目。数词可能只在数手足，未必是造字材料。',
'𘓝':'两种组合都能拼合，其中记、传与碑的词义彼此交叠，仍不能决定是哪一个供件。',
'𘞾':'释文语境包含妇人和灵巧。两个候选同有可取部分，不能推断其中一个必为母字。',
'𗫝':'《德行集》#10 在“圣”和“寿”之间用此字。上下文可能关涉尊贵，也可能与前字构成称谓。未找到第二个可排除歧义的句子，仍不立单字义。',
'𘚡':'《文海宝韵》文海刻①64B62a 谈蚤虱之子，支持“蚤”。《华严经》卷四十的电子录文在业行果报一段也出现同形，须另核原字。',
'𘜦':'《文海宝韵》文海刻①93A61a 的速与急相释，支持快义。另一个词条号不因此自动补义。',
'𗊰':'图 28 的瓶盞符合瓶义。图 10 奎宿也用这个字，可能涉及星名专用、借音或误录。两处必须分开。',
'𗻒':'本谱短释作淮，《掌中珠》却见于建筑词一组。先核字形和旁注，不据一格另立新义。',
'𘍀':'臈月、老鼠、老鴟都出现在给汉字标音的一侧，不能据此把玩闹改释为月份或动物。',
'𘓑':'“頑羊”和“頭羊”有分歧，本格左注又短于汉词，不直接证明这个字表示某种羊。'
};
const category5={all5:'全部 409 字',cut5:'有完整拼法',eq5:'释文取件',rel5:'换件与音义',palm5:'掌中珠三类资料',ex5:'有定位用例',no5:'暂缺材料',none5:'仍缺单字义',miss5:'尚无完整拼法'};
function filter5(x){const z=K5[x];return z?{all5:true,cut5:z.links.length,eq5:z.proof.length,rel5:z.rel.length,palm5:z.book.length||z.att.length,ex5:z.examples.length,no5:z.gr[0]==='缺可核用例',none5:F4.rec[x].g==='未见可靠释义',miss5:!z.links.length}:{}}
const ink5=t=>[...t].map(x=>dict.has(x)?'<button class="tile4" title="'+esc(gl(x))+'" data-x="'+x+'">'+x+'</button>':esc(x)).join('');
const t5=t=>'<span class="t5">'+esc(t)+'</span>',bt5=(k,v)=>'<button class="tjump" data-demo="'+k+'">'+esc(v)+'</button>';
const src5=z=>z[0]+' 页 '+z[1]+' '+z[2]+' '+({tangut_phonetic:'注汉音',tangut_word:'词字',heading:'标题'}[z[3]]||'研究索引')+' '+z[5];
function graph5(x,row){
 const [u,v,a,b,ref]=row;
 return '<div class="scheme5">'+[u,v,x].map((y,i)=>{
  let keep=i===0?a:b,parts=[...ids(y)[1]].filter(c=>c.codePointAt(0)>=0x18800),special=i===0&&u==='𘜉';
  return '<div><small>'+['第一来源','第二来源','待查字'][i]+'</small><div>'+chip(y,ids(y)[5])+'</div><div class="partseq4">'+(special?[a]:parts).map((k,j)=>'<button data-part="'+k+'" class="'+(i===2?(j<[...a].length?'teal4':'red4'):keep.includes(k)?(i?'red4':'teal4'):'')+'">'+k+'</button>').join('')+'</div></div>'}).join('')+'</div><p class="small">'+esc(ref)+'　·　'+esc(ids(x)[3])+'　·　'+t5(ids(x)[1].replaceAll('⿰','左右 ').replaceAll('⿱','上下 ').replaceAll('⿲','左中右 ').replaceAll('⿳','上中下 '))+'</p>'
}
function demo5(x){
 const z=K5[x];
 for(let b of $('cases5').children)b.setAttribute('aria-pressed',b.dataset.demo===x);
 $('demo5').innerHTML=graph5(x,z.links[0])+(z.proof.length?'<p class="line5">释文　'+ink5(x+'𗫂'+z.proof[0][1])+'</p>':'')+'<p>'+focus5[x]+'</p>'+(z.links.length>1?'<p>共 '+z.links.length+' 种分配，以上仅示第一种。</p>':'')+'<button class="tjump" data-x="'+x+'">查看这条字卡及所有证据</button>';
}
function show5(x){
 const a=K5[x],t=V5.terms[x]||[],alt=V5.retired.includes(x),edges=V5.edges[x]||[];
 let o='<div class="trnote"><b>合编词典中文栏</b>　'+t5(ident5(x))+'<p class="small">'+(V5.zh[x]?(V5.mixed.includes(x)?'集成与中文维基词典来源并列，义项未逐条归属。':'合编条目列有古今文字集成来源。'):'缺项见下方原谱注记。')+'</p></div>';
 if(a){
   o+='<div class="panel tpanel card5"><div class="kicker">409 字复核　／　'+a.gr.join(' · ')+'</div>';
   if(focus5[x])o+='<p>'+focus5[x]+'</p>';
   if(a.links.length)o+=graph5(x,a.links[0])+(a.links.length>1?'<details><summary>另 '+(a.links.length-1)+' 种拼法</summary>'+a.links.slice(1).map(v=>graph5(x,v)).join('')+'</details>':'');
   if(a.head.length)o+=a.head.map(([pos,s])=>'<p class="line5">'+esc(pos)+'　'+ink5(x+'𗫂'+s)+'</p>').join('');
   if(a.rel.length)o+='<details open><summary>换件与音义对照 · '+a.rel.length+'</summary>'+a.rel.map(([y,op,k,n,f,m])=>'<p>'+chip(y)+'　'+({换:'同序换一件',含:'整段包含',留:'保留片段'}[op])+'　'+tpart(k)+'　'+m+' '+esc(f)+'　<small>含该段 '+n+' 字</small></p>').join('')+'</details>';
   if(a.book.length)o+='<details open><summary>俄藏或排印本定位</summary>'+a.book.map(v=>'<p>'+src5(v)+'　'+t5(v[4])+'</p>').join('')+'</details>';
   if(a.examples.length)o+='<details><summary>合编词典例句 · '+a.examples.length+' 条</summary>'+a.examples.map(([b,l,s,k])=>'<p>'+esc(b+' '+l)+'　'+t5(s)+'　<small>'+k.slice(0,8)+'</small></p>').join('')+'</details>';
   else if(a.num)o+='<p>词典报有 '+a.num+' 次命中，公开例句未返回可核正文。暂不作实证。</p>';
   if(!a.links.length)o+='<p class="small">未得到完整的双来源构形。'+(!a.examples.length&&!a.book.length&&!a.att.length?'现有定位材料也不足。':'出现于句中只说明使用，不能给造字定年。')+'</p>';
   o+='</div>';
 }
 if(t.length)o+='<details class="trnote" '+(t.length<7?'open':'')+'><summary>《掌中珠》校读稿 · '+t.length+' 处栏位</summary>'+t.map(([j,k])=>{let g=G4[j];return '<p>'+fj(fkey(g),fpos(g))+'　'+(g.i?k==='s'?'注汉音':'词字':'序文')+'〔'+g.kinds[k]+'〕 '+esc(g.g)+' '+t5(g[k])+'</p>'}).join('')+'</details>';
 if(alt)o+='<p class="trnote">下方旧稿的《掌中珠》试读已被新录文替代，不计入本次字例。</p>';
 if(edges.length)o+='<details><summary>在本批可能供件的 '+new Set(edges.map(z=>z[0])).size+' 字</summary>'+trow([...new Set(edges.map(z=>z[0]))].join(''))+'</details>';
 return o;
}
const titles5=['汉字注夏音','西夏词字','汉文','西夏字注汉音'],notes5=g=>[...ord5].map(x=>g.kinds[x]||'—').join(' / ');
function describe5(d,one){
 const columns=(group)=>'<div class="fourcols">'+[...ord5].map((k,i)=>'<div><small>'+titles5[i]+(group?'':'　〔'+d.kinds[k]+'〕')+'</small><p>'+one((group?group[i]:d[k])||'—')+'</p></div>').join('')+'</div>';
 let out='<b>'+fpos(d)+'</b>　'+tbutton(d.n,'整图')+(d.i?columns():'<p class="line5">'+one(d.g||d.w)+'</p>')+'<p class="small">'+esc(d.src)+'　'+esc(d.note)+'</p>';
 if(d.wit.length)out+='<details><summary>俄藏刻本对照 · '+d.wit.length+'</summary>'+d.wit.map(([p,l,k,...z])=>'<p class="small">俄藏第十册 '+p+' 页 '+l+'　c'+k+'</p>'+columns(z)).join('')+'</details>';
 if(d.pins.length)out+='<details><summary>分栏原录及编号</summary>'+d.pins.map(k=>{let [l,r,t]=V5.raw[k];return '<p><small>'+l+' '+k+'</small>　'+one(t)+'</p>'}).join('')+'</details>';
 if(d.i&&[...ord5].some((x,i)=>d.prior[i]!==d[x]))out+='<details><summary>原谱初录与异读</summary>'+columns(d.prior)+'<p>'+esc(d.oldnote||'')+'</p>'+one(d.alt||'')+'</details>';
 $('desc4').innerHTML=out;
}
function full5(){
 const el=$('continuous5');if(el.children.length)return;
 let html='';
 for(let n=5;n<=41;n++){
  html+='<details><summary>图 '+n+'　'+esc(G4.filter(d=>d.n===n).map(d=>d.g||d.src).filter(Boolean)[0].slice(0,12))+'</summary>';
  for(let d of G4.filter(g=>g.n===n)){
    html+='<div class="strip5">'+fj(fkey(d),d.i?d.c+'·'+d.i:d.c?d.c+'栏':'序')+(d.i?[...ord5].map(k=>'<span>'+t5(d[k]||'—')+'<small> '+d.kinds[k]+'</small></span>').join(''):'<div class="pre5">'+t5(d.w||d.g)+'</div>')+'</div>';
  }
  html+='</details>';
 }
 el.innerHTML=html;
}
function text5(){return [['图','栏','格','定位',...titles5,'四栏来源（录、初、校、俄、试、拟、空、题）','校语','贻安堂原栏号','俄藏对读（页／叶／首栏／四类录文）','原格四栏','旧稿校语','书影','原图坐标'],...G4.map(g=>[g.n,g.c,g.i,fpos(g),g.h,g.w,g.g,g.s,notes5(g),g.note,g.pins.join(' '),g.wit.map(z=>z.join('／')).join(' | '),g.prior.join('／'),g.oldnote,purl(g.n),g.box.join(' ')])]}
function raw5(){return [['原栏号','书影图号','叶号','栏别','原录','本谱位置','左','上','宽','高','图像匹配系数（非释读率）','书影'],...Object.entries(V5.raw).map(([k,[l,r,s,...q]])=>{let n=+k.slice(1,5)+1;return[k,n,l,r,s,V5.at[k].join(' '),...q,purl(n)]})]}
function lex5(){let r=lexRows4();r[0].push('TDO合编中文字段','合编来源','掌中珠新录位置','本次补记');r.slice(1).forEach(v=>{let x=v[0];v.push(ident5(x),V5.zh[x]?(V5.mixed.includes(x)?'列集成与中文维基词典，逐义未分':'列集成来源'):'中文缺项',(V5.terms[x]||[]).map(([i,f])=>fkey(G4[i])+f).join(' '),focus5[x]||'')});return r}
function links5(){return [['目标','Unicode','简释','来源一','第一段','来源二','第二段','出处或规则','目标结构','多解数','校语'],...zz5.flatMap(x=>K5[x].links.map(([u,v,l,r,t])=>[x,code(x),F4.rec[x].g,u,l,v,r,t,ids(x)[1],K5[x].links.length,focus5[x]]))]}
function rows5(){
 const ls=a=>a.map(z=>z.join('／')).join(' | ');
 return [['字','Unicode','现行来源号','形体','上轮简释','合编中文栏','主分组','全部证据','反切行','取件方案（上、下、所取两段、出处）','校语','释文定位','换件音义对照','掌中珠贻安堂位置','俄藏与排印本','TDO报数','实际例句定位及片段','原页'],...zz5.map(x=>{let z=K5[x];return[x,code(x),F4.rec[x].src,ids(x)[1],F4.rec[x].g,ident5(x),z.gr[0],z.gr.join(' / '),ls((F4.fan.audit[x]||[]).map(v=>v.slice(0,3))),ls(z.links),focus5[x]||'',ls(z.head),ls(z.rel),ls(z.att),ls(z.book),z.num,ls(z.examples),C4+encodeURIComponent(x)]})]
}
function start5(){
 $('pairs5').innerHTML=['同序','另解','未拼出'].map(tag=>{
  const rows=V5.ctrl.filter(v=>v[4]===tag);
  return '<details><summary>'+tag+' · '+rows.length+' 字</summary>'+rows.map(([x,pos,t,c,,where])=>'<p>'+chip(x)+'　原录 '+esc(pos)+'　'+ink5(t)+'<br><small>'+esc(where)+'　回推</small>　'+(c?ink5(c):'未匹配')+'</p>').join('')+'</details>'
 }).join('');
 const sel=document.createElement('optgroup');sel.label='409 字本轮复核';
 for(let [k,t] of Object.entries(category5)){
  const n=zz5.filter(x=>filter5(x)[k]).length;
  sel.append(new Option(t+'　'+n,k));
  $('filter5').insertAdjacentHTML('beforeend','<button data-tlist="'+k+'">'+t+(k==='all5'?'':'　<b>'+n+'</b>')+'</button>');
 }
 $('scope').append(sel);
 $('cases5').innerHTML=['𗅿浊','𘆾马齿','𘜊抛','𘜋潘','𗖯亚','𗝧裂','𗕝自缩','𗮃响箭','𗲅捆绑','𗹊反例 · 穷'].map(z=>bt5([...z][0],z.slice(2))).join('');
 $('ide5').innerHTML=trow('𗅋𘄎𗅿𘆝𘘄𘆾')+'<p>“不”取 '+tpart('𘠐')+'，“清”取 '+tpart('𘪴')+'。“马”取 '+tpart('𘥇')+'，“齿”取 '+tpart('𘨰')+'。</p>';
 $('ph5').innerHTML='<div class="pair4">'+chip('𘜉')+' → '+tpart('𘪎')+'</div>'+['𘜊𘋮','𘜋𗶕','𘜌𗦡'].map(z=>{let [u,v]=[...z];return '<div class="pair4">'+chip(v,ids(v)[5])+' → '+tpart([...ids(u)[1]].pop())+' → '+chip(u,ids(u)[5])+'</div>'}).join('')+'<p class="small">同件均读 phj-。另一个“拍”字也含此件。U+18D0C 的同音分组与近形字并不相合，详见 '+tanchor('5217',26)+'。</p>';
 $('caution5').innerHTML=trow('𗫝𘚡𘜦𗊰𗬡')+'<p>点看“德行集”的孤例、蚤与快的释例及两处新旧录文不一致的字。图 40“貧”的注音由旧试读 𗬡 改录 𗙚。两字都可以译音“頻”，只靠字义无法取舍。</p>';
 $('alltext5').addEventListener('toggle',full5);
 document.addEventListener('click',e=>{const b=e.target.closest('[data-demo]');if(b)demo5(b.dataset.demo)});
 demo5('𗅿');
}
