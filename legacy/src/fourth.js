const F4=DB.four, G4=F4.grid, U4='https://www.unicode.org/notes/tn42/tn42-2.pdf#page=', P4='https://unicode.org/wg2/docs/n4522.pdf#page=', C4='https://www.ccamc.co/tangut.php?n4694=';
const levels4=['取件分析','书证或拟构','疑字与冲突','逐图试读','重点对照','较弱对照','仍未连线','反切合形'], fkey=v=>[v.n,v.c,v.i].join('.'),fpos=v=>'图 '+v.n+' · '+(v.i?'第 '+v.c+' 栏第 '+v.i+' 格':v.src+(v.src==='西夏文序'?'第 '+v.c+' 栏':'')),fj=(k,t)=>'<button class="tjump" data-grid="'+k+'">'+t+'</button>';
function fourFilters(x){const a=F4.rec[x];return a?{['f4'+a.t]:true,fmiss:!!a.v,fphon:a.p.length,fsem:a.b.some(k=>k[3]),fall:true}:{xprop:F4.cross[x][2]==='编码文献注记',xmiss:F4.cross[x][2]==='待核'}}
function source4(x){
 const [doc,p,src,old]=F4.xref[x]||[];
 if(!doc)return ['','','',''];
 const url=doc==='4522'?P4:doc==='UTN42'?U4:(doc==='5286'?'https://www.unicode.org/L2/L2024/24236-n5286-two-tangut-ideographs.pdf':tlink[doc])+'#page=';
 return [src,(doc==='UTN42'?'UTN 42':'N'+doc)+' · 页 '+p,url+p,old]
}
function lexRows4(){return [['字','Unicode','来源号或字典号','原谱或本次中文简释','本次中文检索注','中文检索注来源','集成索引对照','集成原页','补查文献','补查链接','旧表字位'],...list.map(r=>{let x=r[0],[q,t,w]=F4.cross[x],[s,b,u,c]=source4(x);return [x,code(x),s||r[3]||v(x)?.[0],r[4],q,w,t,C4+encodeURIComponent(x),b,u,c]})]}
const fanNotes4={
 '𗟵':'“俸禄”取左，“我”取右，目标的两件都能找回。再点“介”，看同一个下字换上字后留下什么。两例目标同属综合韵 17、上声，介音却未必一致。',
 '𘎿':'这次上字换成了 L5157，下字仍是“我”。《文海》和《合编》两条反切共同指向“我”的右件。暂把它列为这一组的韵调线索。不能把“我”的词义解释成两个译音字的共同本义。',
 '𗬡':'两个切字都取右边。首行可以合形，次行 𗫉、𗑃 不能。图 40 注“貧”的字也试读为这个字，认字仍须独立核校。即使撤去这条书影试读，首行反切的形体关系仍成立。',
 '𘊮':'《文海》1.86.141 又以目标字作 𗂋 的反切下字，方向正好倒过来。两字都以同一件结尾，可能同属一组。这是不能从箭头直接推年代的好例子。',
 '𗹁':'上字取末件，下字的首末两处都是同一形，无法判定取自哪一端。目标的韵书表调类为 2，而下字为 1，和谱内两字拟音末尾同为 1 的情形有出入，保留争议。',
 '𗜚':'上字取木形，下字去掉顶件后保留下部。目标和上字都释作树名，声母大类却不同。这里可能只是同类字共用木形，也可能是换顶构字。只留形体对照。'
};
function fanView4(x){
 const [ref,u,v,left,right]=F4.fan.cut[x],zs=[u,v,x],parts=[left,right,left+right];
 for (let el of $('switchfan4').children)el.setAttribute('aria-pressed',el.dataset.fan===x);
 $('fanbox4').innerHTML='<div class="derive4">'+zs.map((z,i)=>'<div><small>'+['反切上字','反切下字','所注的字'][i]+'</small><div>'+chip(z,ids(z)[5]||'')+'</div><div class="partseq4">'+[...ids(z)[1]].filter(k=>k.codePointAt(0)>65535).map(k=>'<button data-part="'+k+'" class="'+(parts[i].includes(k)?(left.includes(k)?'teal4':'red4'):'')+'">'+k+'</button>').join('')+'</div></div>').join('')+'</div><p><b>'+ref+'</b>　'+fanNotes4[x]+'</p><small>青为上字可供部分，朱为下字可供部分。部件顺次平列。字卡内可核对结构与音类。</small> '+(x==='𗬡'?fj('40.3.1','核对“貧”'):x==='𗟵'||x==='𘎿'?tpart('𘣈'):'')
}
function fourShow(x){
 const a=F4.rec[x],[q,t,w]=F4.cross[x];
 if(!a){
  const [src,b,u,c]=source4(x),cp=x.codePointAt(0);
  const notes={0x18d1d:'韩小忙据《文海》68B73、76B21 释“小”。两处都与 𘂎 连用，指子女等小辈。和形近的 𗜴 分列。',0x18d1e:'《五音切韵》丁本 73b。韩小忙拟 𘚈、𗊏 二字反切，构形亦可取自两字。',0x18d16:'此字与 U+18D1E 均见于第 70 韵相关材料。二字右部有别，反切分析须分开。',0x18d0f:'《掌中珠》俄藏甲本 7A。',0x18d10:'《掌中珠》俄藏乙本 7B。',0x18d11:'《掌中珠》俄藏甲本 33B。',0x187fb:'取 𘔚、𘁂 两字反切，见陀罗尼旁注。',0x187fc:'取 𗡱、𘁂 两字反切。',0x187fa:'取 𗑓、𗜜 两字反切。',0x187f0:'按次序取 𘄍 左、𗱽 上与左、𘃜 左。'};
  return '<div class="trnote"><b>中文对读</b>　'+(q||'待释')+'　<small>'+w+' · '+t+'　'+outlink(C4+encodeURIComponent(x),'集成单字页')+'</small>'+(src?'<p>'+src+'　'+outlink(u,b)+(c?'　草案字位 '+c+'，仅核来源。':'')+'</p>':'')+(notes[cp]?'<p>'+notes[cp]+'</p>':'')+'</div>';
 }
 let o='<div class="tresult fourcard"><div class="kicker">510 字续校　／　'+levels4[a.t]+'</div><h3>'+a.g+'</h3><p class="small">'+a.src+'　·　'+outlink(C4+encodeURIComponent(x),'集成单字页')+'　'+tv(x).status+'　'+(a.v?'回查原书编号':'中文索引与辞典归纳')+'</p>';
 if(t!==tv(x).status)o+='<p class="small">'+t+'，只核对索引字段。</p>';
 if(a.u){const [p,t,m,xs]=a.u;o+='<p><b>'+t+'</b>　'+m+' '+outlink(U4+p,'UTN 42 · 页 '+p)+'</p>'+trow(xs)}
 if(a.v)o+='<p>编号对照　'+outlink(P4+a.v[0],'N4522 第 '+a.v[0]+' 页')+'，草案字位 '+a.v[1]+'。'+(x==='𘚡'?'早期分作两形，L0523 另指向 L4565。':x==='𘜦'?'两个条号并列，只补第一条。':x==='𗸧'?'依 L1415 英释补。':'只核到出处，暂缓补义。')+'</p>';
 if(F4.extra[x]){const [z,k,h,url]=F4.extra[x];o+='<p>'+h+'　'+outlink(url,z+' · '+k)+'</p>'+trow([...h].filter(y=>dict.has(y)).join(''))}
 if(a.r){let d=G4[a.r[0]];o+='<p>'+fj(fkey(d),fpos(d)+'　'+d.g)+'　'+d.note+'</p>'}
 if(F4.fan.cut[x]){
   const [pos,u,v,l,r]=F4.fan.cut[x];
   o+='<div class="trnote"><b>'+pos+'　反切合形候选</b><div class="pair4">'+chip(u)+tpart(l)+' ＋ '+chip(v)+tpart(r)+'</div><p>'+fanNotes4[x]+'</p><button class="tjump" data-fan="'+x+'" data-openfan="1">查看取件图</button></div>'
 }
 if(F4.fan.audit[x])o+='<details><summary>逐行反切对照</summary>'+F4.fan.audit[x].map(([ref,u,v,n,m,g,h])=>'<p>'+ref+'　'+(ref===F4.fan.cut[x]?.[0]?'两段吻合':'未能按次序拼全')+'</p>'+trow(u+v)+(n?'<small>同类替换可拼 '+m+' / '+n+'，按同栏实际用字频次加权 '+h+' / '+g+'。</small>':'')).join('')+'</details>';
 for(const [z,k,t] of a.s)o+='<p>跨位置的'+t+'义对照　'+chip(z)+'　'+tpart(k)+'</p>';
 for(const [k,n,b,m,h]of a.b)o+='<div class="trnote">'+tpart(k)+'　其余字中含此件 '+n+' 字。'+(b?'<p>两版分组及三套拟音均合</p>'+trow(b):'')+(m?'<p>中、英释义线索相合</p>'+trow(m):'')+(!b&&h?'<p>只有三套拟音相合，弱对照</p>'+trow(h):'')+'</div>';
 for(const [i,k,s,ys,n,m,tot]of a.p)o+='<div class="trnote">'+tpart(k)+'　'+(i?'末件与音节后段':'首件与音节前段')+' '+s+'。同位置 '+[...ys].length+' / '+n+'，全体 '+m+' / '+tot+'。'+trow(ys)+'</div>';
 if(a.t===6)o+='<p>未找到能支持取件方向的资料。'+(a.sound.length?'':'完整三套拟音有缺，无法据此排除同音。')+'保留为未连线字，不作为初造字的证据。</p>';
 if([4,5].includes(a.t))o+='<p class="small">同件只表示可以互比，不能据此确定谁先谁后。</p>';
 return o+'<a href="#fourth">回到 510 字续校</a></div>'
}
function fourRows(){
 return [['字','Unicode','李范文号','字形描述','现行来源号','复核分组','集成索引','本谱短释或校记','集成链接','资料页','草案旧字位','研究依据','相关字','掌中珠位置','试读或争议','同件比较（件／基数／两版同音／双语同义／三拟音）','义场','拟音','新同音','旧同音','音节局部对照（端／件／音段／例字／同件总量／同音段总量／样本量／筛选值）','反切记录（书位／上／下／等权组合数／命中／加权总数／加权命中）','反切合形（书位／上／下／取上／取下）','反切合形评语'],...Object.entries(F4.rec).map(([x,a])=>[x,code(x),ids(x)[3],ids(x)[1],a.src,levels4[a.t],tv(x).status,a.g,C4+encodeURIComponent(x),a.u?U4+a.u[0]:a.v?P4+a.v[0]:'',a.v?.[1],[a.u?.[2],F4.extra[x]?.[2]].filter(Boolean).join(' / '),a.u?.[3],a.r?fpos(G4[a.r[0]])+' '+G4[a.r[0]].g:'',a.r?.[1],a.b.map(v=>v.join('／')).join(' | '),a.s.map(v=>v.join(' ')).join(' | '),a.sound.join(' / '),a.key,a.ty?.join('·'),a.p.map(([i,...t])=>[i?'末':'首',...t].join('／')) .join(' | '),F4.fan.audit[x]?.map(row=>row.join('／')).join(' | '),F4.fan.cut[x]?.slice(0,5).join('／'),fanNotes4[x]])]
}
function textRows(){return [['图','栏序','格序','位置','汉字注夏音初录','西夏词字试读','汉文初录','西夏字注汉音试读','版本或试录来源','异读比较','校语','机器候选词字·未校','机器候选注音·未校','原图xywh','书影'],...G4.map(v=>[v.n,v.c,v.i,fpos(v),v.h,v.w,v.g,v.s,v.src||'贻安堂本汉文初录',v.alt,v.note,v.m,v.a,v.box.join(' '),purl(v.n)])]}
function case4(i){
 const tab=[
 ['“草”的左件，移到“蒲”的右端','𗺕𗻍𗋬𘓌','两个蒲字读 bu¹、pho¹，共享的部分也出现在牧草中。对照字里，含此件的 150 字中有 28 字释义涉及草木蔬菜，全体为 61 / 5,417。','𘤃','从草到放牧','𗻋𗺡𗻑','三个放牧义字读音各异，都以同一件起首。以“草”为表意参照，能串起植物和牲畜饲养两组词。蒲是借词，仍可用本地的义符。'],
 ['前半相同，末半变化','𘍨𘍩𘍪𘍮','喜、献、许、胁的对应读音依次为 xji1、xjã1、xju1、xjar1。共同的 xj 含介音。以“契”记音的另一字也有这一首件，却读 khiwe1。','𘦬','两组在一个字里相交','𘍬𗋜𗓮𗠕𘈴','第一字读 xja2，左件与前组相同，右件与后四字相同。后四字都以 ja2 收尾，分别记接或节、咩或绵、碟、业。首件与末件可能各供音节的一段。', '𘤘'],
 ['把“士”的末件换掉','𗧁𗪣','“士”与“骄矜”前两件相同。后一字换入的不是完整的“空虚”，只取上方和下部中央。','𘨴','从“空虚”省取两处','𗲠𗪣','West 与 Zaytsev 将这一路归到 C 组。今形中两个位置合写为一件。若只查连续两件相同，就会错过“空虚”的贡献。'],
 ['从环绕、流水到圆圈','𗨨𗋽𗋪𗌦','第 65 页列出环绕与水合成圆圈。圆圈又和水等字共同参与解释湖泊。若把这组都视为水族，便解释不了后面的围与堡。','𘥃','“围”如何进入“堡”','𗼻𗋪𗽧𗞷','土地和圆圈合释围，堡再取围只是原作者的猜测。第 66 页还显示《同音》甲、乙本对第 565 件的写法有分歧，不能把每种笔形都当成新造字。'],
 ['用西夏字替汉语注音','𗬡','图 40 的“以貧為醜”，左侧小字第二位试录为 L3364。其拟音 bjĩ1，集成索引另列“頻”译音。即使认字成立，仍只说明它在此记音。','𘫓','取件表音需要更多依据','𘄎𘃻𘝰','《同音》甲 28B35 有可核对的取件分析。取“清”右边和 L0494 左边配成 L5622。这才允许把两个来源字列为供音字候选。','𘤳']
 ][i];
 $('case4').innerHTML='<div class="ttext">'+[0,4].map((j,l)=>'<div><h4>'+tab[j]+'</h4>'+trow(tab[j+1])+'<p>'+tab[j+2]+'</p>'+(tab[j+3]?tpart(tab[j+3]):'')+'</div>').join('')+'</div><p class="small">'+(i===1?'交叉例见洛桑语料《孝经》line-333。两种分段都可能把介音算进去，不能机械拼接。':i===2||i===3?outlink(U4+65,'UTN 42 · 页 65'):i===4?fj('40.3.1','打开“以貧為醜”')+'　'+tanchor('5314',5):'“草”另见《月月乐诗》转录第 10 行。')+'</p>';
 [...$('tabs4').children].forEach((b,k)=>b.setAttribute('aria-pressed',k===i))
}
let index4=G4.findIndex(d=>fkey(d)==='18.6.2'),subset4=[];
function crop4(){
 const d=G4[index4],[x,y,w,h]=d.box,box=$('pic4'),z=Math.min(box.clientWidth/(w+8),460/(h+8),2.2);
 box.style.height=Math.ceil(z*(h+8))+'px';
 const pic=$('paper4');pic.style.width=2150*z+'px';pic.style.left=(box.clientWidth/2-(x+w/2)*z)+'px';pic.style.top=(4-y)*z+'px';
 pic.style.clipPath='inset('+((y-4)*z)+'px '+((2150-x-w-4)*z)+'px '+((1856-y-h-4)*z)+'px '+((x-4)*z)+'px)'
}
const shapeSlots4=new Map(),shapeDoc4=new Map(G4.map(d=>[fkey(d),d]));
F4.shapes.forEach((r,j)=>{const k=r.slice(0,3).join('.');if(!shapeSlots4.has(k))shapeSlots4.set(k,[]);shapeSlots4.get(k).push(j)});
function thumb4(j){
 let [n,c,i,f,x,y,w,h]=F4.shapes[j],pad=4,z=Math.min(58/(w+pad),60/(h+pad));
 return '<canvas width="124" height="128" data-mini="'+[n,c,i,x,y,w,h].join('.')+'" aria-label="图 '+n+' 第 '+c+' 栏 '+i+' 格"></canvas>'
}
async function paint4(box){
 const sheets=new Map();
 for(const el of box.querySelectorAll('canvas[data-mini]')){
  const [n,c,i,x,y,w,h]=el.dataset.mini.split('.').map(Number);
  if(!sheets.has(n)){const im=new Image;im.src='data:image/jpeg;base64,'+$('plate'+n).textContent;sheets.set(n,im)}
  const im=sheets.get(n);await im.decode();if(!el.isConnected)return;
  const ctx=el.getContext('2d'),z=Math.min(124/(w+4),128/(h+4));ctx.drawImage(im,x-2,y-2,w+4,h+4,(124-z*(w+4))/2,(128-z*(h+4))/2,z*(w+4),z*(h+4))
 }
}
function scan4(d){
 const v=shapeSlots4.get(fkey(d))||[],box=$('glyphs4');
 $('echo4').innerHTML='';box.innerHTML=v.length?'<div class="trnote"><b>原字比对</b>　<small>各行依版面从上到下排列。点原字找形近例。</small></div><div class="ttext">'+['m','a'].map(f=>'<div><small>'+(f==='m'?'西夏词栏':'西夏字注汉音栏')+'</small><div class="strips4">'+v.filter(j=>F4.shapes[j][3]===f).map(j=>'<button data-find4="'+j+'">'+thumb4(j)+'</button>').join('')+'</div></div>').join('')+'</div>':'';
 if(v.length)paint4(box)
}
function echo4(j){
 const rel=F4.shapes[j][8],el=$('echo4');
 for(const b of $('glyphs4').querySelectorAll('button'))b.setAttribute('aria-pressed',+b.dataset.find4===j);
 el.innerHTML='<p class="small">'+(rel.length?'形近位置 · 只比笔画，不据此认定同字。点击跳转原格。':'未找到达到本次比形阈值的字位。')+'</p><div class="strips4">'+rel.map(([k,sim])=>{let r=F4.shapes[k],key=r.slice(0,3).join('.'),d=shapeDoc4.get(key);return '<button data-grid="'+key+'">'+thumb4(k)+'<b>'+(d.g||d.h||'原栏')+'</b><small>'+key+' · '+(r[3]==='m'?'词':'注')+'</small></button>'}).join('')+'</div>';paint4(el)
}
function display4(){
 const d=G4[index4],idx=subset4.indexOf(index4),dl=$('list4');
 $('p4').value=d.n;
 scan4(d);
 $('number4').textContent=(idx+1)+' / '+subset4.length+' 格';
 $('prev4').disabled=idx<=0;$('next4').disabled=idx===subset4.length-1;
 for(let el of dl.children)el.setAttribute('aria-pressed',+el.dataset.at===index4);
 const hit=dl.children[idx];if(hit)dl.scrollTop=hit.offsetTop-dl.clientHeight/2+hit.clientHeight/2;
 let pic=$('paper4');if(pic.dataset.n!==String(d.n)){pic.dataset.n=d.n;pic.src='data:image/jpeg;base64,'+$('plate'+d.n).textContent}
 pic.alt=fpos(d)+'书影';pic.hidden=false;crop4();
 const one=s=>[...s].map(x=>dict.has(x)?'<button class="tile4" data-x="'+x+'" title="'+head(x)+' '+gl(x)+'">'+x+'</button>':esc(x)).join('');
 const pair=(label,v)=>'<div><small>'+label+'</small><p>'+(v||'—')+'</p></div>';
 $('desc4').innerHTML='<b>'+fpos(d)+'</b>　'+tbutton(d.n,'整图')+(d.i?'<div class="fourcols">'+pair('汉字注夏音',esc(d.h))+pair('西夏词字',one(d.w))+pair('汉文',esc(d.g))+pair('西夏字注汉音',one(d.s))+'</div>':'<p>'+(d.g||'西夏文序存原栏，待逐字校读。')+'</p>')+
 '<p class="small">'+(d.src?.startsWith('c')?'前人拟录 · '+d.src:d.src||'汉文初录')+'　'+(d.note||'')+'</p>'+(d.alt?'<p>异读备查　'+one(d.alt)+'</p>':'')+
 (d.m||d.a?'<details><summary>机器候选 · 未校，勿作引文</summary><p class="small">词字或序文</p><div class="auto4">'+(d.m||'—')+'</div>'+(d.a?'<p class="small">注汉音</p><div class="auto4">'+d.a+'</div>':'')+'</details>':'')
}
function grid4(k){
 if(k){index4=G4.findIndex(d=>fkey(d)===k);$('q4').value='';$('p4').value=G4[index4].n}
 const q=$('q4').value.trim(),n=+$('p4').value;
 subset4=G4.map((d,j)=>j).filter(j=>{const d=G4[j];return q?[d.g,d.h,d.w,d.s,d.alt||'',tcodes(d.w+d.s)].some(t=>t.includes(q)):d.n===n});
 $('list4').innerHTML=subset4.map(j=>{let d=G4[j];return '<button data-at="'+j+'"><small>'+(q?d.n+' · ':'')+(d.i?d.c+'-'+d.i:'序 '+(d.g?'汉':d.c))+'</small> '+esc(d.i?(d.g||d.h||'空栏'):d.src)+'</button>'}).join('');
 if(!subset4.length){$('glyphs4').innerHTML=$('echo4').innerHTML='';$('paper4').hidden=true;$('pic4').style.height='0';$('number4').textContent='没有匹配项';$('desc4').textContent='试用繁体字或缩短检索词，未校机器候选不参加检索。';$('next4').disabled=$('prev4').disabled=true;return}
 if(!k||!subset4.includes(index4))index4=subset4[0];display4()
}
function startFourth(){
 $('switchfan4').innerHTML=Object.keys(fanNotes4).map(x=>'<button data-fan="'+x+'">'+ids(x)[3]+' · '+F4.rec[x].g.split('音·').pop()+'</button>').join('');
 fanView4('𗟵');
 $('fhalf4').innerHTML=trow('𗓮𗫉𘁂𗾥𗓁');
 $('ftest4').textContent='426 组中 419 组的两个切字均有唯一行且音类资料可用。分别用新版《同音》中声母大类相同的字替换上字，用综合韵和调均相同的字替换下字，排除目标字。穷举各自的组合，逐组把命中比例相加，等权抽取平均能拼出 '+F4.fan.avg+' 组。改按全库同一反切栏实际用字频次加权，平均为 '+F4.fan.wt+' 组。实见 '+F4.fan.observed+' 组。两种假设都让上下字独立选择，忽略字书编排与常用搭配。这个对照只衡量巧合的基线，不能换算成造字先后的概率。';
 document.addEventListener('click',e=>{let b=e.target.closest('[data-fan]');if(b){fanView4(b.dataset.fan);if(b.dataset.openfan)$('fan4').scrollIntoView()}});
 const vals=Object.values(F4.rec),sel={fall:'全部 510 字',fmiss:'26 字来源核对',fphon:'分段对音',fsem:'同件近义',xprop:'编码文献注记 · 33',xmiss:'另 16 字来源核对'};
 $('base4').innerHTML='<h4>五组表意候选</h4><p class="small">点整字查书证，点部件查含该形的字。右栏给出同一义类的命中数，便于判断部件能提示多少字义。</p>'+F4.groups.filter(([z])=>'𗥛𗝠𗋽𗿼𗺕'.includes(z)).map(([z,k,g,h,n,b,m])=>'<div class="seedrow4">'+chip(z)+tpart(k)+'<div><b>'+g+'　'+h+' / '+n+'</b><br><small>全组 '+b+' / '+m.toLocaleString('en-US')+'</small></div></div>').join('')+'<p>“骨”的两个连续部件在 15 个对照字中出现，8 个涉及骨髓。余下 7 字提醒我们，遇到这个组合还须再看词义和位置。骨字见于 1094 年凉州碑的转录第 40 行。这个日期只能说明当时已经用到这个字。</p><p class="small">将另外 5,417 个有释义索引的对照字逐一检索，部件按拆分后的连续次序匹配，忽略位置。树、草、鸟还可对读《月月乐诗》第 11、10、9 行。五组是依已知语义挑选的例子，不能按命中率排列造字年代。</p>';
 $('syll4').innerHTML='<div><h4>换反切上字，保留下字</h4>'+trow('𘔚𘁂'+String.fromCodePoint(0x187fb))+'<p>陀罗尼的旁注以 njij¹ 和 ꞏja² 切出 nja²。把前字换为 𗡱 sjij¹，后字仍用 𘁂，所得读音改为 sja²。可先把 𘁂 标为提供韵母和声调的候选。</p>'+trow('𗡱𘁂'+String.fromCodePoint(0x187fc))+tanchor('5217',16)+'　'+tanchor('5217',17)+'</div><div><h4>把三个音写字压进一个字</h4>'+trow('𘄍𗱽𘃜𘟰')+'<p>梵语 vajra 的合写字 𘟰，取 𘄍 的左边、𗱽 的上部与左边、𘃜 的左边。四件正好能按次序拼回原字。</p>'+tpart('𘤳')+' '+tpart('𘢸')+' '+tpart('𘠶')+' '+tpart('𘤮')+'<p>'+outlink(U4+17,'UTN 42 · 页 17')+'</p></div>';
 levels4.forEach((t,i)=>sel['f4'+i]=t);
 $('opts4').innerHTML=Object.entries(sel).map(([k,t])=>'<option value="'+k+'">'+t+'</option>').join('');
 $('counts4').innerHTML=[0,7,1,2,3,4,5,6].map(i=>'<button data-tlist="f4'+i+'"><b>'+vals.filter(a=>a.t===i).length+'</b>'+levels4[i]+'</button>').join('');
 $('missing4').innerHTML=trow('𗸧𘚡𘜦')+'<p>以下四字有编号交叉或字形冲突。字卡列出另一套编号，但不直接借用该字的释义。</p>'+trow('𗬽𗋧𗫘𗰶');
 $('test4').innerHTML=F4.null.map(([n,o,m,l,h,k],i)=>'<p class="small">'+(i?'末件':'首件')+'　实测 '+o+' 字，打乱均值 '+m+' 字，中间 95% 为 '+l+' 至 '+h+' 字。</p>').join('')+'<p>首件落在随机区间上沿。末件虽超出区间，其中四字集中在同一写法，不能视作四次独立发现。</p>';
 $('six4').innerHTML='<div class="ttext"><div><h4>把“六”右边的部件移到左边</h4><div class="pair4">'+chip('𘊚','09B56')+'<span>↔</span>'+chip('𘍼','09B52')+tpart('𘦮')+'</div><p>两个“六”读音相同。再看悟、疮、黎明和火，意思各异，读音却没变。这个部件可能提示整音节。</p>'+trow('𘍵𘍹𘍺𘍽')+'</div><div><h4>同加木形，读音仍保留</h4>'+['𘍼𗞭','𘎃𗟋'].map(s=>'<div class="pair4">'+chip([...s][0])+'<span>＋</span>'+tpart('𘡩')+'<span>→</span>'+chip([...s][1])+'</div>').join('')+'<p>“鸟”上加木形可得“梁”，“六”加同一形可得“细”。两组都能逐件还原。“梁”有木义可解释，“细”为什么加木形仍待考。</p></div></div><p class="small">按旧版《同音》位置对读 09B51 至 09B56。箭头只示字形操作。对照组共 32 字含此件，其中 8 字满足严格同音条件，其他字可能异音或缺资料。</p>';
 $('six4').innerHTML+='<div class="trnote"><b>同件异音的反例</b>'+trow('𗛑𗜹𗩥')+'<p>喜乐、进入、译音三字依次读 lhowr2、ljị1、bo1。即便木形也相同，改变其余部分后仍可能改读。</p></div>';
 $('cutcase4').innerHTML='<div class="derive4">'+[['𗧁','士 · 保留前两件','𘢌𘢡𘢓',[0,1]],['𗲠','空虚 · 取上与下中','𘢸𘢌𘠮𘢌',[0,2]],['𗪣','骄矜 · 省合后的今形','𘢌𘢡𘨴',[0,1,2]]].map(([x,h,ks,hit],i)=>'<div><small>0'+(i+1)+'　'+h+'</small><div>'+glyph(x,'',head(x),false)+'</div><div class="partseq4">'+[...ks].map((k,j)=>'<button data-part="'+k+'" class="'+(hit.includes(j)?i===1||i===2&&j===2?'red4':'teal4':'')+'">'+k+'</button>').join('')+'</div></div>').join('')+'</div><p class="small">按现代拆分的顺序平列，灰色为未取用部分。朱色两处合看，在“骄矜”中只编成一件。这个例子能说明省取方式，无法单独给“士”和“空虚”断代。　'+outlink(U4+65,'核查第 65 页 C 组')+'</p>';
 case4(2);
 $('p4').innerHTML=[...new Set(G4.map(d=>d.n))].map(n=>'<option value="'+n+'">图 '+n+'</option>').join('');
 $('pic4').innerHTML='<img id="paper4" alt="">';document.addEventListener('DOMContentLoaded',()=>grid4('18.6.2'),{once:true});
 $('p4').onchange=()=>{$('q4').value='';grid4()};$('q4').oninput=()=>grid4();
 $('clear4').onclick=()=>{$('q4').value='';grid4()};
 for(let [key,s]of [['prev4',-1],['next4',1]])$(key).onclick=()=>{index4=subset4[subset4.indexOf(index4)+s];display4()};
 document.addEventListener('click',e=>{let b=e.target.closest('button');if(!b)return;let d=b.dataset;if(d.c4!=null)case4(+d.c4);if(d.at!=null){index4=+d.at;display4()}if(d.grid){grid4(d.grid);$('reader4').scrollIntoView()}});
 window.addEventListener('resize',()=>{if(!$('paper4').hidden)crop4()})
 $('glyphs4').addEventListener('click',e=>{let b=e.target.closest('[data-find4]');if(b)echo4(+b.dataset.find4)});
}
