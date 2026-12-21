const {chromium}=require('playwright');
const path=require('path'), {pathToFileURL}=require('url'),fs=require('fs'),assert=require('assert');
(async()=>{
const b=await chromium.launch({headless:true});
try{
 const p=await b.newPage({viewport:{width:1280,height:850}}),errors=[];
 p.setDefaultTimeout(4200);
 const shot=async(id,n)=>p.locator('#'+id).screenshot({path:path.join(__dirname,'output/playwright','atlas-'+n+'.png')});
 p.on('pageerror',e=>{errors.push(String(e));console.error(String(e))});
 await p.goto(pathToFileURL(path.resolve(__dirname,'../西夏文造字谱.html')).href);
 await p.evaluate(async()=>{await document.fonts.ready});
 console.log(await p.evaluate(()=>[list.length,edges.length,DB.swap.length,document.fonts.status,document.body.scrollWidth]));
 await shot('demo5','d5');
 await p.click('#control5>summary');await p.click('#pairs5 details:nth-child(2) summary');assert.equal(await p.locator('#pairs5 p').count(),90);assert.equal(await p.locator('#pairs5 p:visible').count(),5);
 await p.click('#holes5>summary');await p.click('#holes5 [data-grid="40.6.3"]');assert((await p.textContent('#desc4')).includes('□'));
 await p.click('#cases5 [data-demo="𘜋"]');await shot('demo5','pan5');await shot('roots5','root5');
 assert(await p.evaluate(()=>zz5.every(x=>show5(x).length>100)&&Object.keys(V5.raw).length===2914));
 await p.click('#alltext5>summary');await p.waitForSelector('#continuous5 details');assert.equal(await p.locator('#continuous5 .strip5').count(),844);await p.click('#alltext5>summary');
 await p.click('[data-grid="5.1.0"]:visible');await p.evaluate(()=>$('paper4').decode());assert((await p.textContent('#desc4')).includes('𗼇𘂜'));await shot('reader4','start5');
 await p.click('[data-grid="33.1.2"]:visible');assert((await p.textContent('#desc4')).includes('𗅲𘆖𗅂'));await p.evaluate(()=>$('paper4').decode());await shot('reader4','compare5');
 await p.evaluate(()=>grid4('18.6.2'));
 await p.evaluate(()=>$('paper4').decode());await shot('cutcase4','main4');await p.click('#oldcase4 summary');await shot('six4','six4');await shot('reader4','reader4');
 await p.locator('#glyphs4 button').nth(1).click();await p.waitForSelector('#echo4 button');await shot('echo4','echo');await p.locator('#echo4 button').first().click();
 for(const z of [...'𗟵𘎿𗬡𗹁𘊮𗜚']){await p.click('#switchfan4 [data-fan="'+z+'"]');assert.equal(await p.locator('#fanbox4 .chip').count(),3);assert(await p.locator('#fanbox4 .red4').count()>=2)}
 await p.click('#switchfan4 [data-fan="𗟵"]');await shot('fanbox4','fan');
 await p.click('[data-c4="1"]');await p.click('[data-grid="41.4.3"]:visible');await p.evaluate(()=>$('paper4').decode());await shot('reader4','conflict4');
 await p.fill('#q4','橘');assert((await p.locator('#list4 button').count())>=2);
 await p.click('#next4');await p.click('#prev4');await p.click('#clear4');await p.selectOption('#p4','5');await p.evaluate(()=>$('paper4').decode());await shot('reader4','pre4');
 await p.click('[data-grid="12.4.1"]:visible');await p.evaluate(()=>$('paper4').decode());await shot('reader4','five4');
 assert(await p.evaluate(()=>Object.keys(F4.rec).every(x=>fourShow(x).includes(F4.rec[x].g))));
 await p.click('#counts4 button');assert.equal(await p.evaluate(()=>focus),'𗪣');await p.click('#clear');
 await shot('bonecard','bone');await p.click('#whole>summary');await shot('tzzsure','nine');await p.click('#whole>summary');await shot('texample','sound');
 await p.click('#whole>summary');await p.waitForFunction(()=>$('tphoto').naturalWidth===2150);
 await p.click('#tnext');assert.equal(await p.inputValue('#tpick'),'12');
 await p.selectOption('#tpick','46');await p.evaluate(()=>$('tphoto').decode());
 await p.click('#whole>summary');await p.click('#tclasses button');assert.equal(await p.evaluate(()=>filtered.length),35);
 await p.click('#clear');await p.fill('#q','U+18D10');await p.click('#results .tile');assert((await p.locator('#record').textContent()).includes('俄藏乙本'));
 await p.click('#record [data-plate]');assert.equal(await p.inputValue('#tpick'),'11');
 await p.click('#whole>summary');await p.click('#clear');await p.fill('#q','𗌦');await p.click('#results .tile');
 await p.click('#record .tresult details summary');await p.locator('#record [data-hit]').first().click();assert(await p.locator('#tmark').isVisible());
 await p.click('#whole>summary');await p.click('#clear');
 for(const [k,n]of Object.entries({rev0:35,rev1:44,rev2:39,rev3:48,rev4:57,rev5:510,tzz:18,tzheng:9,tseq:40,tsem:14,tplus:23,tcc:134,tnocc:20,tempty:24})){
  await p.selectOption('#scope',k);assert.equal(await p.evaluate(()=>filtered.length),n,k)
 }
 await p.click('#clear');
 console.log('733', await p.evaluate(()=>Object.keys(TT.rec).filter(x=>!thirdShow(x).includes(lvnames[tv(x).l])).length));
 await shot('ebases','five');await shot('epick','iron');await shot('eclasses','levels');
 for(let i=0;i<5;i++){
   await p.locator('#ebases button').nth(i).click();
   assert(await p.locator('#epick h3').textContent());
 }
 await p.locator('#ebases button').nth(0).click();await shot('epick','tree');
 await p.locator('#eclasses button').nth(0).click();assert.equal(await p.evaluate(()=>filtered.length),135);
 await p.click('#clear');await p.fill('#q','L3435');await p.click('#results .tile');
 assert.equal(await p.evaluate(()=>focus),'𘴂');assert((await p.locator('#record').textContent()).includes('1.10.253'));await shot('record','god');
 await p.fill('#q','U+187FF');await p.click('#results .tile');assert((await p.locator('#record').textContent()).includes('N5217-08'));
 await p.fill('#q','𘢋𘠁');assert.equal(await p.evaluate(()=>filtered.length),113);
 await p.click('#clear');await p.locator('#palm > summary').click();assert.equal(await p.locator('#pearllist .pentry').count(),20);
 await p.locator('#palm > summary').click();
 await p.click('#start .switch');assert(!await p.locator('#start.ink').count());await p.click('#start .switch');
 for(const [i,n] of [5,11,27,3,28].entries()){
   await p.locator('#rtabs button').nth(i).click();assert.equal(await p.locator('#roster .tile').count(),n);
 }
 await p.fill('#q','L0351');await p.click('#results .tile');assert.equal(await p.evaluate(()=>graph(focus).dn.length),4);
 await p.fill('#q','舌');await p.click('#results .tile');assert.equal(await p.evaluate(()=>focus),'𗢯');await p.click('#undo');assert.equal(await p.evaluate(()=>focus),'𘔥');
 await p.fill('#q','𗋔');await p.click('#results .tile');assert.equal(await p.evaluate(()=>graph(focus).up.length),2);
 await p.fill('#q','U+18D20');await p.click('#results .tile');assert(await p.locator('#record .noglyph').count());await p.click('#clear');
 await p.fill('#q','L0355');await p.click('#results .tile');assert((await p.locator('#record').textContent()).includes('《天盛律令·节亲门》line-13'));await p.click('#clear');
 await p.locator('#kinship summary').click();await p.click('#kinbtn');assert.equal(await p.evaluate(()=>filtered.length),36);await p.click('#clear');
 for(const [key,n] of Object.entries({all5:409,cut5:24,eq5:21,rel5:58,palm5:23,ex5:276,no5:90,none5:23,miss5:385,f47:6,f46:409,xprop:33,xmiss:16,top:5,all3:11,loose:27,start:628,isolated:2581,sup:33,bad:180,add:2774,swap:1043,eb:5,kin:36,recur:10,s0:135,s1:281,s2:664,s3:768,s4:733,reach:127,zz:33,st:217,gold:373,maxims:539,u18:8,all:6177})){
  await p.selectOption('#scope',key);assert.equal(await p.evaluate(()=>filtered.length),n);
 }
 for(const [key,n] of Object.entries({rank:27,edges:3021,nodes:6177,isol:2581,forms:162,pair:1201,palm:20,third:733,four:510,txt4:844,lex4:6177,rev5:409,raw5:2914,links5:37,check5:90})){
  const dl=p.waitForEvent('download');await p.evaluate(k=>document.querySelector('[data-save="'+k+'"]').click(),key);
  let file=await (await dl).path(),rows=fs.readFileSync(file,'utf8').split('\r\n');
  const cols=rows.map(r=>r.split('","').length);console.log(key,rows.length,Math.min(...cols),Math.max(...cols));
  assert.equal(n+1,rows.length);assert.equal(Math.min(...cols),Math.max(...cols));
 }
 for(const w of [1280,960,768,390,320]){
   await p.setViewportSize({width:w,height:850});
   if(w===390){await shot('bonecard','bonephone');await shot('six4','sixphone');await shot('reader4','readphone');await shot('cutcase4','mainphone');await shot('base4','basephone');await shot('demo5','d5phone')}
   const width3=await p.evaluate(()=>{const ds=[...document.querySelectorAll('#third > details')];ds.forEach(d=>d.open=true);let n=document.body.scrollWidth-innerWidth;ds.forEach(d=>d.open=false);return n});
   assert(width3<2,'续考溢出 '+w+' '+width3);
   for(let i=0;i<6;i++){
     await p.locator('#ctabs button').nth(i).click();
     const over=await p.evaluate(()=>[document.body.scrollWidth-innerWidth,...[...document.querySelectorAll('#hero,.one .art,.edge,.item,.chips')].filter(el=>el.scrollWidth>el.clientWidth+2).map(el=>el.className+' '+(el.scrollWidth-el.clientWidth))]);
     if(over[0]>1||over.length>1)console.log(w,i,over);
     if(w===1280&&[0,1,2,3].includes(i)||w===390&&i===5) await shot('casebox','c'+i);
     if(i<=3){await p.click('#casebox .switch');assert(!await p.locator('#casebox.ink').count())}
   }
   if(w===390){await shot('epick','mob2');await shot('ebases','mob5');}
   console.log('expanded',w,await p.evaluate(()=>{let dd=[...document.querySelectorAll('#updates > details')];dd.forEach(el=>el.open=true);const sw=document.body.scrollWidth-innerWidth;dd.forEach(el=>el.open=false);return sw}));
 }
 assert.equal(errors.length,0);console.log('qa ok');
}finally{await b.close()}
})().catch(e=>{console.error(e.stack.slice(0,600));process.exitCode=1});
