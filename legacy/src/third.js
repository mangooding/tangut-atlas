const TT=DB.third, tv=x=>TT.rec[x], lvnames=['取件有据','补出书证','待核材料','重点对照','较弱对照','暂无线索'];
const tlink={'5031':'https://www.unicode.org/wg2/docs/n5031TangutUnification.pdf','5217':'https://www.unicode.org/wg2/docs/n5217r2-Tangut-components-ideographs.pdf','5303':'https://www.unicode.org/L2/L2025/25144-additional-tangut.pdf','5314':'https://www.unicode.org/L2/L2025/25165-wg2-n5314.pdf'};
const purl=n=>'https://kokusho.nijl.ac.jp/biblio/100354804/'+n;
const rtype={D:'书证',R:'取件分析',I:'待核索引',V:'翻刻本试读'};
const tcodes=x=>[...x].map(code).join(' '),tcomp=x=>'<span class="tcomp">'+x+'</span>',trow=s=>'<div class="chips">'+[...s].map(x=>chip(x,head(x))).join('')+'</div>';
function tplateIndex(x){return (TT.plates[x]||[]).map(([n,k])=>[k,n])}
const tedge=x=>TT.edges.filter(([a,z])=>a===x||z===x);
const tanchor=(f,p)=>tlink[f]?outlink(tlink[f]+'#page='+p,'N'+f+(f==='5217'?'R':'')+' · 页 '+p):f==='cc'?'集成索引':'贻安堂本';
const tbutton=(n,text='看书影')=>'<button class="tjump" data-plate="'+n+'">'+text+'</button>';
const tpart=(k)=>'<button class="tjump" data-part="'+k+'">'+tcomp(k)+' '+tcodes(k)+'</button>';
const troles={tzheng:'掌中珠有书证 · 9 字',tzz:'掌中珠线索',tsem:'形义对照',tcc:'记音标签',tplus:'至少两个同音对照',tseq:'同序保留两件',tnocc:'索引缺项',tempty:'仅有空释'};
function thirdFilters(x){
 const a=tv(x);return a?{['rev'+a.l]:true,tzz:a.refs.some(r=>r[6]||r[3].includes('ZZZ')),tzheng:a.refs.some(r=>r[0]==='D'&&r[3].includes('掌中珠')),tsem:a.sem.length,tcc:a.tag.includes('记音'),tplus:a.hi,tseq:a.seq.length,tnocc:a.status==='无索引',tempty:a.status==='空释'}:{}
}
function tsearch(x){const a=tv(x);return a?[a.status,...a.tag,...a.refs.map(r=>r[3]),...a.sem.map(i=>TT.fields[i][0])].join(' '):''}
const tscope=(key,label)=>'<button data-tlist="'+key+'">'+label+'</button>';
function pairline([a,z,p,w]){
 const dif=![...ids(a)[1]].some(q=>q.codePointAt(0)>=0x18800&&ids(z)[1].includes(q));
 return '<div class="tpair">'+chip(a)+'<span class="tarrow">'+(w?'⇢':'→')+'</span>'+chip(z)+'<small>'+(w?'前人推测':'附表取件')+'　'+tanchor('5031',p)+(dif?'　今拆分无共同末级件':'')+'</small></div>'
}
const tproof=(x,label,parts,txt)=>'<div class="tproof"><div>'+glyph(x,'','',false)+'</div><div><b>'+label+'</b><p>'+txt+'</p>'+(parts?trow(parts):'')+'</div></div>';
function thirdShow(x){
 const a=tv(x),es=tedge(x),reverse=Object.keys(TT.rec).filter(y=>tv(y).refs.some(r=>r[0]==='R'&&r[5].includes(x)));
 if(!a&&!es.length&&!reverse.length&&!TT.plates[x])return '';
 let s='<div class="tresult"><div class="kicker">733 字续考　／　'+(a?lvnames[a.l]:'相关取件')+'</div>';
 if(a){
 s+='<p class="small">集成中文索引 · '+a.status+'　'+a.tag.join(' · ')+'　<a href="#third">回续考</a></p>';
 for(const [q,f,p,n,m,ys,img] of a.refs){
 s+='<div class="trnote"><b>'+rtype[q]+'　'+n+'</b><p>'+m+'</p>'+(ys?trow(ys):'')+'<small>'+tanchor(f,p)+'</small> '+(img?tbutton(img,'对读图 '+img):'')+'</div>'
 }
 for(const i of a.sem){
 const [g,y,k,h,n,_,__,l,xx]=TT.fields[i];
 s+='<div class="trnote"><b>'+g+'义与构件相合</b>　'+tpart(k)+'<p>另查同一组的取件来源与余字。其余字中有 '+h+' / '+n+' 命中，本轮有 '+[...xx].length+' / '+l+' 命中。不能据此定母字。</p>'+trow(y+xx.replace(x,''))+'</div>'
 }
 for(const [i,k,ys,n] of a.ph)s+='<div class="trnote"><b>同音对照 · 同'+(i?'末':'首')+'件</b> '+tpart(k)+'<p>新本 '+a.sg[0]+'，旧本 '+a.sg[1].join('·')+'。三套拟音依次为 '+a.sg[2].join(' / ')+'。同端有这个部件、音系资料完整的 '+n+' 个对照字中有 '+[...ys].length+' 个同音。</p>'+trow(ys)+'</div>';
 for(const [y,k,f,n] of a.seq)s+='<div class="trnote"><b>两件同序</b>　'+tcomp(k)+'　'+tcodes(k)+'<p>按此顺序出现的有 '+n+' 个字，允许中间另有构件。'+why(f)+'</p>'+trow(y)+'</div>';
 if(a.l===5)s+='<p>本轮没有足以建立关系的线索。'+(a.sg?'音系资料齐全，未找到满足同端条件的同音字。':'新旧分组或三套拟音缺项，无法做严格的同音对照。')+'不能据此判为首造字。</p>';
 const pts=TT.imgs.map((r,i)=>r[0]===x?i:-1).filter(i=>i>=0);
 if(pts.length)s+='<details><summary>图像近似位置 '+pts.length+' 处 · 未计作书证</summary><p class="small">按图形相似度排列。词、注栏为机器预分，可能错位。图上框选处供肉眼核对。</p><div class="tabs">'+pts.map(i=>'<button data-hit="'+i+'">'+TT.imgs[i][1]+' 图 / '+TT.imgs[i][2]+' 栏 · '+TT.imgs[i][3]+'</button>').join('')+'</div></details>';
 }
 if(!a&&TT.plates[x])s+='<p class="small">附表图栏自动定位，待查原图。'+tplateIndex(x).map(([k,n])=>(k==='掌'?'《掌中珠》':'《杂字》')+tanchor('5031',n)).join('　')+'</p>';
 if(reverse.length)s+='<p>下列字的取件分析涉及本字，点击查看来源或比较形。</p>'+trow(reverse);
 if(es.length)s+='<p class="small">取件来源 → 所释字。仅表示释字方向。虚箭头保留论文推测。</p>'+es.map(pairline).join('');
 return s+'</div>'
}
function thirdRows(){
 return [['字','Unicode','李范文号','IDS','上轮','本轮分组','Unicode来源','集成索引','用途或词性提示','证据位置与释读','附表取件方向','义场','严格对音的资料','首末件同音对照','同序保留两件','提案或书影','未采信的图像候选（图/栏/角色/x/y/宽/高）'],...Object.entries(TT.rec).map(([x,a])=>[
 x,code(x),ids(x)[3],ids(x)[1],'733',lvnames[a.l],v(x)[0],a.status,a.tag.join(' '),a.refs.map(([q,f,p,n,m,ys])=>[rtype[q],tlink[f]?'N'+f+' p.'+p:f,n,m,ys].join(' ')).join(' / '),
 tedge(x).map(([b,z,p,w])=>b+(w?'⇢':'→')+z+' N5031 p.'+p+(w?' 推测':'')).join(' / '),a.sem.map(i=>TT.fields[i][0]).join(' '),
 a.sg?[a.sg[0],a.sg[1].join('·'),...a.sg[2]].join(' '):'有缺项',
 a.ph.map(([i,k,y,n])=>(i?'末':'首')+k+' '+y+' / '+n).join(' | '),
 a.seq.map(([y,k,f,n])=>[y,k,why(f),n].join(' ')).join(' / '),
 [...new Set([...a.refs.flatMap(([q,f,p,n,m,y,img])=>[...(tlink[f]?[tlink[f]+'#page='+p]:[]),...(img?[purl(img)]:[])]),...tedge(x).map(e=>tlink['5031']+'#page='+e[2])])].join(' '),
 TT.imgs.filter(m=>m[0]===x).map(m=>m.slice(1).join('/')).join(' | ')])]
}
function tcase(i){
 const o=[
 ['表意字与省形','从“孔雀”取一部分来写“鸡”','N5031 第 52 页把孔雀列为鸡的取件来源。两字顶件和末件也相同，依现代字形只能确认共同部分。单按首件寻找鸟形，就会把这两个字一起漏掉。','𗀪𗀝','“墨”与“有”','上部不同，下方都保留两件。研究附表把“有”列作“墨”的取件来源。拟音接近，仍有差别，不能一律当作严格同音。','𗲉𗜁','5031',52],
 ['表音字与反切','先拿出声母，再补韵和调','《同音》甲本 28B35 解释 L5622。取“清”的右件作左半，取 L0494 的左件作右半。后一件在 L1235 中也用在右边。原文的两个反切和现代部件次序可以分别核查。','𘄎𘃻𘝰','同一个韵件再用一次','在甲本 19B34，取“红”左部和 L0494 左部合成 L1235。英藏残字 U+18D20 的右部也按这一组推补。后者只剩部分字形，不能反过来充当第三份独立证明。','𘔚𘃻𘔗𘴠','5314',5],
 ['换件与同音','两套声母来源，写同一个音节','《五音切韵》第 23 图的甲、乙本写 L6044。按李范文的分析，第一字供左边，第二字去末件供其余部分。','𗫬𗓍𗨑','戊本换左件','据韩小忙，戊本改取 L1733 左件，仍保留 L4826 的同一部分，合音仍作 tśia̱²。新字另编 U+18D1F。两个写本不能排成连续的年代。','𗶃𗓍𘴟','5303',3],
 ['对音与借词','为什么词头和注音必须分栏','图 11 的“歲星”和图 10 的“歲殺”中，最左小栏都有与 L3751 相近的字。字典又将该字标为汉语借词。图 23 “脚根”也能核对“根”的音写。以上均保留为翻刻本试读。','𗼉𗙙','“竭”和“蛇”在注音栏','俄藏甲本 7A、乙本 7B 的“麽竭”“騰蛇”各留下一例。下列两组依次为注音字及拟比字。后者顶件替换，不能看到树形顶件便解成植物。','𘴏𘀹𘴐𗵆','5217',29],
 ['循环与异读','石与石料互为来源','附表第 84 页的两条取件关系互相指回。今天的部件编码也不能直接拼合两字。把它们当作同组材料可以解释字书，强指定其中一个先造则没有依据。','𗱸𘞉','一个字有两种读法','L0406 和 L0407 共用 U+17E08。《文海》Ⅰ 09.243 分别列出两组切字，挤压义和音写义读音接近。仅按编码或一个拟音会漏掉一组。','𗸈𗆕𘇄𘝲𘌛','5031',29]
 ][i];
 $('texample').innerHTML='<div class="ttext">'+[1,4].map(j=>'<div><h4>'+o[j]+'</h4>'+trow(o[j+2])+'<p>'+o[j+1]+'</p></div>').join('')+'</div><p class="small">'+tanchor(o[7],o[8])+(i===3?'　'+tanchor('5217',30)+'　'+tbutton(11):i===4?'　'+tanchor('5031',84):i===0?'　'+tanchor('5031',75):'')+'</p>';
 [...$('thtabs').children].forEach((b,k)=>b.setAttribute('aria-pressed',i===k))
}
function folioName(n){return n<4||n>44?'封面与护页':n===4?'书名':n<7?'序':n===7?'目录':n===8?'目录及正文':n===30?'正文与图式':n<=41?'正文':n===42?'跋与勘误':'勘误及补遗'}
function plate(n,j=-1){
 n=+n;if(n<1||n>46)return;
 $('tpick').value=n;$('tprev').disabled=n===1;$('tnext').disabled=n===46;
 const box=$('tview'),r=TT.imgs[j],pic=$('tphoto');
 if(pic.dataset.n!==String(n)){pic.src='data:image/jpeg;base64,'+$('plate'+n).textContent;pic.dataset.n=n}
 $('tsheet').style.aspectRatio=n===1?'2150/3041':'2150/1856';$('tmark').hidden=!r;
 if(r){const [x,nn,b,role,l,t,w,h]=r;$('tmark').style.cssText='left:'+l/21.5+'%;top:'+t/18.56+'%;width:'+w/21.5+'%;height:'+h/18.56+'%'}
 $('tcaption').innerHTML=outlink(purl(n),'国书图 '+n)+'　'+(TT.counts[n]?TT.counts[n]+' 个候选区域':'本图未作词栏分割')+(r?'　待核 '+tx(r[0])+'　自右第 '+r[2]+' 栏 · '+r[3]:'');
 const here=Object.entries(TT.rec).filter(([x,a])=>a.refs.some(q=>q[6]===n)).map(e=>e[0]).join('');
 $('tspots').innerHTML=(here?'<p class="small">这幅图可对照的余字，含未定的平行词位</p>'+trow(here):'')+ (EV.palm.some(b=>b[0]===n)?'<p class="small">上轮试读　'+EV.palm.filter(b=>b[0]===n).map(b=>b[2]).join('　')+'</p>':'');
 box.scrollTop=box.scrollLeft=0;
 if(r)requestAnimationFrame(()=>{box.scrollTo(Math.max(0,r[4]/2150*pic.clientWidth-box.clientWidth/2),Math.max(0,r[5]/1856*pic.clientHeight-box.clientHeight/2))})
}
function startThird(){
 const labels=['表意与省形','表音与反切','换件同音','掌中珠对音','反例'];
 $('thtabs').innerHTML=labels.map((t,i)=>'<button data-tcase="'+i+'">'+t+'</button>').join('');tcase(1);
 $('bonecard').innerHTML='<div class="bonebase">'+glyph('𗥛','',head('𗥛'),false)+'<div><b>取右部两件</b><p>'+tpart('𘫽𘠢')+'</p><p class="small">《文海》相关字头　'+[...'𘚷𗼝𗧜'].map(x=>chip(x)).join(' ')+'</p></div></div>'+
 tproof('𗟂','字书分析 · 有据','', 'N5031 页 61 将“骨”列为这个字的取件来源。即使顶上也有树字的顶件，决定这一组联系的仍是右部。')+
 tproof('𗁻','前人推测 · 方括号','𘗛', '同一页把它与“骨”相连，原表加了方括号。另一个骨髓义字也保留了这两件。')+
 tproof('𗾰','本轮推演 · 待证','𗧜', '集成索引指向髓义。对读李范文收录的另一个“髓”，二者末两件相同，左部不同。没有找到直接说它取自“骨”的字书条文。')+'<p class="small">'+tanchor('5031',61)+'　'+tscope('tsem','查看形义对照字')+'</p>';
 $('tfamilies').innerHTML=TT.fields.map(([g,z,k,h,n,b,c,l,xx,ls])=>'<div class="trnote"><b>'+g+'</b>　'+chip(z)+'　'+tpart(k)+'<p>其余字同件 '+h+' / '+n+'，全体对照 '+b+' / '+c+'。本轮同件 '+[...xx].length+' / '+l+'。</p>'+trow(xx)+'<details><summary>字书取用本字的记录 · '+ls.length+' 项</summary><div class="chips">'+ls.map(([x,p])=>chip(x,'取'+p)).join('')+'</div></details></div>').join('');
 $('ttones').innerHTML=[['𘛣𗞔𗶯','音写、香与车驾','三套拟音在各自体系内均合，音写字和香都见碑。未能排出谁先谁后。'],['𗗚𗜋𗒔','海、海棠与姓氏','后两个字各在“海”上面加一个不同的构件，三套拟音分别相同。'],['𗄊𗩾𘑽','全、极与旋转','后两个字换用不同的左侧附加件。前两个字均见碑。'],['𘙘𘘹𘘺𘙌𘙖','候选声符 568','高歌、姓氏、宠爱、助词和瓮首件相同，读音相同。碑中助词恰由该件重叠，值得检验。不能认定助词必先造。'],['𗘔𗘗𗘚𗘛','候选声符 088','发誓、彩虹、青绿、染色同音。后三者也有颜色联系，须排除取义或同源的解释。']].map(([s,t,p])=>'<div class="trnote"><b>'+t+'</b>'+trow(s)+'<p>'+p+'</p></div>').join('');
 let opts={};
 $('tclasses').innerHTML=lvnames.map((l,i)=>{const n=Object.values(TT.rec).filter(a=>a.l===i).length;opts['rev'+i]=l+' · '+n;return '<button data-tlist="rev'+i+'"><strong>'+n+'</strong><b>'+l+'</b><small>'+['有来源或供件','字位或用例','含翻刻本试读','形义或多项相合','证据较少','暂不连线'][i]+'</small></button>'}).join('');
 $('newoptions').innerHTML=Object.entries({...opts,...troles}).map(([k,t])=>'<option value="'+k+'">'+t+'</option>').join('');
 $('tzzsure').innerHTML=trow('𗀪𗗹𗜁𗯈𗾑𗿚𘅒𘴏𘴐');
 $('tchains').innerHTML=TT.edges.map(pairline).join('');
 $('tpick').innerHTML=Array.from({length:46},(_,i)=>'<option value="'+(i+1)+'">'+(i+1)+' / 46　'+folioName(i+1)+'</option>').join('');
 $('ttest').innerHTML=TT.controls.map(([x,n,b,r,k])=>'<div class="att">'+chip(x)+'<span>图 '+n+'，第 '+b+' 栏第 '+r+' 格　'+(k===9999?'未切中':'第 '+k+' 名')+'</span></div>').join('');
 $('whole').ontoggle=()=>{if($('whole').open&&!$('tphoto').dataset.n)plate(11)};
 $('tprev').onclick=()=>plate(+$('tpick').value-1);$('tnext').onclick=()=>plate(+$('tpick').value+1);
 $('tpick').onchange=e=>plate(e.target.value);
 $('tzoom').onclick=()=>{const z=$('tview').classList.toggle('real');$('tzoom').setAttribute('aria-pressed',z);$('tzoom').textContent=z?'适合宽度':'原尺寸';if(!$('tmark').hidden)$('tmark').scrollIntoView({block:'center',inline:'center'})};
 document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;let d=b.dataset;
 if(d.tlist)openList(d.tlist);if(d.tcase!=null)tcase(+d.tcase);
 if(d.plate||d.hit!=null){$('whole').open=true;plate(d.plate||TT.imgs[+d.hit][1],d.hit==null?-1:+d.hit);$('folioNav').scrollIntoView()}
 })
}
