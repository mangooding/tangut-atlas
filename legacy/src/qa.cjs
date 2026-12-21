const {pathToFileURL}=require('url'),path=require('path'),assert=require('node:assert/strict');
global.check=async(pg,root,out)=>{
const shot=async(name,loc=pg)=>loc.screenshot({path:path.join(out,name+'.png')});
await pg.setViewportSize({width:1280,height:836});
await pg.goto(pathToFileURL(path.join(root,'西夏文的造字历程.html')).href);
await pg.evaluate(()=>document.fonts.ready);
const errs=await pg.evaluate(()=>[...document.querySelectorAll('a[href^="#"],use')].filter(a=>!document.getElementById(a.getAttribute('href').slice(1))).map(a=>a.getAttribute('href')));
assert.deepEqual(errs,[]);
assert.equal(await pg.locator('[id^="g"]>path').count()>30,true);
assert.equal(await pg.locator('#bodyrows tr').count(),95);
assert.equal(await pg.locator('#twelve .sample').count(),12);
const bad=await pg.evaluate(()=>Array.from(document.querySelectorAll('.tg use')).filter(n=>n.getBBox().width<200).map(n=>n.getAttribute('href')));
assert.deepEqual(bad,[]);
await shot('lead');
for(let id of ['sevens','dawn','twelve']){
 const btns=pg.locator('[data-toggle="'+id+'"] button');
 await btns.nth(1).click();assert.equal(await pg.locator('#'+id).evaluate(n=>n.classList.contains('pigment')),false);
 await btns.first().click();assert.equal(await pg.locator('#'+id).evaluate(n=>n.classList.contains('pigment')),true);
}
for(let selector of ['#method .board','#method .board:nth-of-type(2)','#family .outer','#family figure:has(#dawn)','#family figure:has(#twelve)','#family figure:has(.multi)','#family figure:has([aria-label="𗣛"])','.lab']){
 let index=['#method .board','#method .board:nth-of-type(2)','#family .outer','#family figure:has(#dawn)','#family figure:has(#twelve)','#family figure:has(.multi)','#family figure:has([aria-label="𗣛"])','.lab'].indexOf(selector);
 await shot('b'+index,pg.locator(selector).first())
}
for(let [i,pct] of ['31.2%','40.9%','30.4%','22.8%','35.0%'].entries()){
 await pg.locator('#tests button').nth(i).click();assert.equal(await pg.locator('#pct1').innerText(),pct)
}
await pg.locator('#tests button').first().click();
await pg.locator('#calc summary').click();
await pg.locator('#sort').selectOption('low');
assert.deepEqual(await pg.evaluate(()=>{const a=[...document.querySelectorAll('#bodyrows tr')].map(n=>[...n.cells].map(x=>Number(x.textContent)));const sums=[1,2,3,4,5].map(i=>a.reduce((s,t)=>s+t[i],0));return [...sums,Number((100*a.reduce((s,t)=>s+t[2]*t[5]/t[4],0)/sums[1]).toFixed(2)),a.filter(t=>t[3]*t[4]>t[2]*t[5]).length,a.filter(t=>t[3]*t[4]<t[2]*t[5]).length]}),[2569,3223,1006,51753,5398,10.39,86,7]);
await pg.locator('#code summary').click();
for(let width of [1280,768,390,320]){
 await pg.setViewportSize({width,height:850});
 const overflow=await pg.evaluate(()=>document.documentElement.scrollWidth-window.innerWidth);
 console.log(width,'overflow',overflow);assert.equal(overflow,0);
 if(width===390){await pg.evaluate(()=>window.scrollTo(0,0));await shot('mobile');await shot('moblab',pg.locator('.lab'));await shot('mob7',pg.locator('#method .board').last())}
}
console.log('Verified links, rendered glyphs, controls, row counts and weighted totals.');
}
