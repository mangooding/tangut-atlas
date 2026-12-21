const EV=DB.add, v=x=>EV.v[x],enew=x=>EV.added.includes(x);
const rolls=(rows,n)=>rows.slice(0,n).join('')+(rows.length>n?'<details><summary>查看其余 '+(rows.length-n)+' 条</summary>'+rows.slice(n).join('')+'</details>':'');
const stageNames=['字书直接涉及','优先比对','宽松线索','仅有用例','尚待补证'],how=['内删一件','省去一块','换一件','换一块','局部相同','左右倒置'],checks=['新《同音》同类','旧《同音》同类','《文海》共反切','《合编》同切','三家拟音各自相同','集成索引有近义线索','英译简义相合'];
const why=n=>checks.filter((z,i)=>n&(1<<i)).join(' · ');
const groups=new Map(list.map(r=>[r[0],{refs:[],near:[],palm:[]}]));
const eg=x=>groups.get(x);
EV.forms.forEach((f,i)=>{for(let a of new Set([f[0],...f[2].map(q=>q[0])]))eg(a).refs.push(i)});
EV.pairs.forEach((p,i)=>{for(let a of p.slice(0,2))eg(a).near.push(i)});
EV.palm.forEach((p,i)=>{for(let a of p[3])eg(a).palm.push(i)});
const outlink=(url,t)=>'<a href="'+esc(url)+'" target="_blank" rel="noopener">'+t+' ↗</a>';
const corpus=(n)=>outlink(EV.urls[n],EV.names[n]), palmurl=n=>outlink('https://kokusho.nijl.ac.jp/biblio/100354804/'+n,'第 '+n+' 图');
const fm=x=>'<button class="ef" data-x="'+x+'">'+tx(x)+'<span>'+gl(x)+'</span></button>';
const selectrow=(s,id)=>$(id).innerHTML=[...s].map(x=>chip(x,head(x))).join('');
const family=[
['𗝠','树顶如何变成木名的标记','𗛭𗜇','两条卷首说解都取“树”上部。核对三个字的 IDS，上端同为 <i class="t">𘡩</i>，下面分别另配。可推想一个已能指示植物的部件被反复利用。也可能先设计植物标记，再给“树”和各种木名分配字形。'],
['𗿳','保留“时”的左边，写“午”和“何时”','𗾓𗾮','两条都指向“时”左部。现代拆分中，三个字连开头两件都相同，末件各异。字书所说的“左”究竟取到哪里，仍需原版定界。三个字连成了局部的一组，无法仅由词义确定先后。'],
['𘟪','从铁器的材料到针与钻','𘖬𘖺','两条说解取“铁”的外围。三个字顶部都有 <i class="t">𘨝</i>，下部又都能看到 <i class="t">𘡃</i>。现代拆分没有单独的外围节点，不能把“围”直接等同于顶部。《掌中珠》第 17 图“锡铁”给“铁”另添了一个双语词例。'],
['𘜶','钱文里的“大”，在字书中被取用五次','𗿻𘆃','字书解释“凤凰”“猿”等字时都取这个“大”的右部。“大安宝钱”的第一字也用此形，早于 1094 年凉州碑。现代 IDS 写作右部 <i class="t">𘫽</i>，与“凤凰”第二件的编码不同，保留原说并标明差异。'],
['𗿒','两种“大”把左右恰好倒过来','𘜶𗿒','两字读音有别，分别作 <i class="t">⿰𘪡𘫽</i> 和 <i class="t">⿰𘫽𘪡</i>。一个“大”取右，一个“大”取左，结果都能得到 <i class="t">𘫽</i>。这是取部位时必须保留来源字的好例子。']
];
function newpick(i){
 tab('ebases',i);
 const [x,t,ys,p]=family[i],data=v(x),g=eg(x);
 const r=[10,7,11].map(k=>corpus(k)+'　'+data[3][k][1]+'，'+data[3][k][0]+' 次').join('<br>');
 const take=[...ys].map(y=>glyph(y,'',head(y),false)).join('<span class="arrow">·</span>');
 const art=i===4?take:glyph(x,'',head(x),false)+'<span class="arrow">⇢</span>'+take;
 $('epick').innerHTML='<div class="minihead"><h3>'+t+'</h3><button class="outline" data-x="'+x+'">查本字 ↗</button></div><div class="one"><div class="art">'+art+'</div><div><p>'+p+'</p></div></div><div class="eafter"><div class="small">'+r+'</div><div><div class="small">取用本字的条目 · 点击查说解</div><div class="chips">'+[...data[5]].map(y=>chip(y,head(y))).join('')+'</div></div></div>';
}
const stageLine=x=>v(x)[2]<0?'':stageNames[v(x)[2]];
const stagePath=x=>['据字书可通旧图','加优先比对可通旧图','须用宽松线索才能通旧图'][v(x)[6]]||'尚无通往旧图的路径';
function viewForm(i){
 const [x,k,b,src]=EV.forms[i];
 return '<div class="exrow"><div class="small">《文海》 '+k+' · '+(src?'四字式转写':'魏安专题表')+(x==='𘴂'?' · 据 L3435 分码':'')+(x==='𗿦'?' · 两个“右？”为二选一':'')+'</div><div class="chips">'+chip(x,head(x),true)+'<span class="small">取用</span>'+b.map(([z,d])=>chip(z,d)).join('')+'</div></div>';
}
const formatted=i=>{let [n,loc,gloss,xx]=EV.palm[i];return '<div class="pentry"><span>'+palmurl(n)+'　'+loc+'</span><b>'+gloss+'</b><span>'+[...xx].map(fm).join('')+'</span></div>'};
function annex(x){
 let a=v(x),g=eg(x),ps=a[2],ok=ps>=0;
 let z='<div class="annex"><div class="small">Unicode 18.0　'+a[0]+'　检字号 '+a[1]+(a[7]?'　数值 '+a[7]:'')+(a[8]?'<br>韵书索引的《文海》字位 '+a[8]:'')+'</div>';
 if(ok)z+='<p class="teal"><b>原孤立字　'+stageNames[ps]+'</b>　'+stagePath(x)+'</p>';
 if(g.refs.length)z+='<h4>字书构形说解</h4>'+rolls(g.refs.map(viewForm),4);
 let near=g.near.map(i=>EV.pairs[i]).sort((a,b)=>a[4]-b[4]||a[2]-b[2]);
 if(near.length)z+='<h4>本轮音义对照 · '+near.length+' 对</h4>'+rolls(near.map(([a,b,t,f,k])=>{let y=x===a?b:a;return '<div class="exrow"><div class="chips">'+chip(y,head(y))+'<span class="t sid">'+ids(y)[1]+'</span></div><div class="small">'+stageNames[k]+'　'+how[t]+'　'+why(f)+'</div></div>'}),4);
 let order=[10,7,11,9,6,8,12,0,1,2,3,4,5,13,14].filter(n=>a[3][n]);
 if(order.length||g.palm.length)z+='<h4>文献中的字形</h4>'+g.palm.map(formatted).join('')+rolls(order.map(n=>'<div class="att">'+corpus(n)+'<span>'+esc(a[3][n][1])+'　'+a[3][n][0]+' 次</span></div>'),5)+'<div class="small">列各组首个转录位置和总字次。分段编号与原书行号可能不同，汇编间可能重收。</div>';
 else if(ok)z+='<p class="small">本次 15 组转录与《掌中珠》抽样没有检出相同码位。</p>';
 const subs=EV.books[x],sections={'tiansheng-kinship':'《天盛律令·节亲门》',legal:'法律文本选录',sunzi:'《孙子》',zhenguan:'《贞观政要》',leilin:'《类林》'};
 if(subs)z+='<details><summary>洛桑语料分书定位 · '+Object.keys(subs).length+' 项</summary>'+Object.entries(subs).map(([k,[n,p]])=>'<div class="att"><span>'+(sections[k]||esc(k))+'</span><span>'+esc(p)+'　'+n+' 次</span></div>').join('')+'</details>';
 z+='<p class="small">'+(a[4]?'古今文字集成有转存检索项':'转存中文索引缺项')+'　'+outlink('https://ccamc.co/tangut.php?n4694='+encodeURIComponent(x),'试查原条')+'　<a href="#updates">回到补证</a></p></div>';return z
}
function openList(key){
 $('q').value='';pick.value=key;search();if(filtered.length)show(filtered[0][0],true,false);$('find').scrollIntoView()
}
function startExtra(){
 $('ebases').innerHTML=family.map(([x],i)=>'<button aria-pressed="false" data-pick="'+i+'">'+tx(x)+'<b>'+gl(x)+'</b><small>'+head(x)+' · '+[...v(x)[5]].length+' 条</small></button>').join('');
 $('eclasses').innerHTML=stageNames.map((n,i)=>'<button data-stage="'+i+'"><strong>'+EV.cnt[i]+'</strong><b>'+n+'</b><small>'+['字头或取件来源','严格删换兼有音或义','留作复核','文献检出','本轮未命中'][i]+'</small></button>').join('');
 newpick(2);
 $('early5').innerHTML=fm('𘛣');
 selectrow('𗄊𗄭𗅁𗌽𗗚𗰱𗾈𘛣','earlyrow');
 selectrow('𗼘𘇻𗪂𘟄','kinrow');
 $('kinbtn').onclick=()=>openList('kin');
 for(let [k,s]of Object.entries({allcase:'𗄊𗩾',incase:'𘛣𗞔',winecase:'𗊃𗊖',waistcase:'𘗴𗾆'}))$(k).innerHTML=line(s,[],[...s].map(x=>head(x)),false,'↔');
 $('eerr').innerHTML=[
 ['𘴂𗼍','神与近亲','旧转录两条都显示 U+17F0D。核对李范文号和韵书字位，10.253 的 L3435 对应 U+18D02“神”，30.141 的 L3436 仍为 U+17F0D“近亲”。前条取“帝”左和“鸟”左，实际正可合成“神”。此处补回旧谱未连线的一字。'],
 ['𘴇𘓱𗿦','燕与天','28.121 条取右部，魏安保留两解。L1106“燕”现为 U+18D07，L1107“天”保留 U+184F1。现代拆分更支持“燕”的右部，但两解都保留，待校原图。'],
 ['𗿉𘔳𗊌','烟雾与烟气','09.223 取“烟气”右部，53.242 又回取“烟雾”左部。两处都是 U+1890A。另有“汗”也引用“烟气”。互释很清楚，先后关系仍未确定。'],
 ['𗿻𗿼𘜶𘎃','凤凰','10.222 所引依次为“鸟”左、“大”右、另一“鸟”右。现代 IDS 前两件均作 U+1890A，“大”右件却是 U+18AFD。这里是古今拆分有差异，无法逐件照抄编码再拼回去。'],
 ['𗶠𘝑𗢨','两种“坐”','龚煌城已讨论 S3749。此字为 L2396，顶部两件与“人”一致，下部是 U+188D7。集成检索项还提示另一个“坐”L3770，结构全异。汉字早期异体、宋夏字样的直接对应仍待验，不能据今楷断言借形。'],
 ['𗶠𗐛𗽹𘒞','用“坐”复查原谱的三条旧关系','集成中文检索“坐”还命中 L2994。原谱已由结构找到“众多、市场、聚集”，依次是上添、左添、上添。三字都容得下聚众之义，拟音与“坐”各异。可以怀疑两个人形并列是它们共用的图形材料。不能断定一定先有“坐”再造其余三字。']
 ].map(([s,t,p])=>'<div class="exrow"><h4>'+t+'</h4><div class="chips">'+[...s].map(x=>chip(x,head(x))).join('')+'</div><p>'+p+'</p></div>').join('');
 $('slinks').innerHTML=EV.names.map((s,i)=>corpus(i)).join('　');
 $('pearllist').innerHTML=EV.palm.map((_,i)=>formatted(i)).join('');
 document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;let d=b.dataset;if(d.pick!=null)newpick(+d.pick);if(d.stage!=null)openList('s'+d.stage)});
}
function plusrows(k){
 if(k==='forms')return [['被解释字','转录字位','所引字及部分','转录来源'],...EV.forms.map(([x,p,b,c])=>[x,p,b.map(v=>v.join('·')).join(' '),c?'卷首转写':'魏安专题'])];
 if(k==='pair')return [['甲','乙','甲码位','乙码位','甲拆分','乙拆分','结构','证据','比对等级'],...EV.pairs.map(([a,b,t,f,k])=>[a,b,code(a),code(b),ids(a)[1],ids(b)[1],how[t],why(f),stageNames[k]])];
 if(k==='palm')return [['国书图序','位置','汉栏简写','西夏文试录','原图入口'],...EV.palm.map(a=>[...a,'https://kokusho.nijl.ac.jp/biblio/100354804/'+a[0]])];
 if(k==='isol')return [['字','Unicode','夏汉','IDS','分组','通往旧图','Unicode来源','检字号','集成检索项','本人作为字头','取用本字的字头','优先比对','宽松线索','掌中珠图序','韵书文海位置',...EV.names.map(n=>n+'首次位置及字次')],...list.filter(r=>v(r[0])[2]>=0).map(r=>{let x=r[0],a=v(x),g=eg(x);
 const neighbors=k=>g.near.map(i=>EV.pairs[i]).filter(e=>e[4]===k).map(e=>e[0]===x?e[1]:e[0]).join('');
 return [x,code(x),r[3],r[1],stageLine(x),stagePath(x),a[0],a[1],a[4],g.refs.filter(i=>EV.forms[i][0]===x).map(i=>EV.forms[i][1]).join(' '),a[5],neighbors(1),neighbors(2),g.palm.map(i=>EV.palm[i][0]).join(' '),a[8],...EV.names.map((_,n)=>a[3][n]?a[3][n][1]+' × '+a[3][n][0]:'')]})]
}
