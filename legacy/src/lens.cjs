const {chromium}=require('playwright');
const path=require('path'),{pathToFileURL}=require('url');
(async()=>{
const b=await chromium.launch({headless:true});
try{
const p=await b.newPage({viewport:{width:1260,height:1370}});await p.goto(pathToFileURL(path.join(__dirname,'proof.html')).href);
for(const [id,ns] of Object.entries({lens:[[28,1042],[41,751],[40,1512],[11,744],[23,722]]})){
 await p.setContent('<meta charset=utf-8><style>@font-face{font-family:tt;src:url(font.ttf)}body{display:grid;grid-template-columns:repeat(5,1fr);margin:0}figure{margin:0;position:relative;height:1190px;overflow:hidden;border:1px solid grey}img{width:2150px;position:absolute;top:-361px}b{position:absolute;background:white;padding:1px}</style>'+ns.map(([n,x])=>'<figure><img src="zzz/'+String(n-1).padStart(5,'0')+'.jpg" style="left:-'+x+'px"><b>'+n+'</b></figure>').join('')+'<div style="font:60px tt;grid-column:1/6">𗉒𗉃𗸤　 𗏍𘙙𗉜　 𗫪𘒛𘓀𘓔　 𘉒𘀹𗵆 𗼉<br>𘟞𗯺𗫪 　 𗙘𘖱𗙙　 𗙪𗜁𘓈𗌦　 𗆶𗉄𗙙𘞀</div>');await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:path.join(__dirname,'output/playwright/'+id+'.png')})
}
}finally{await b.close()}})()