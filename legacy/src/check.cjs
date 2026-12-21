const {chromium}=require('playwright');
const path=require('path'),{pathToFileURL}=require('url');
(async()=>{
const b=await chromium.launch({headless:true});
try{
const p=await b.newPage({viewport:{width:1230,height:864}});await p.goto(pathToFileURL(path.join(__dirname,'proof.html')).href);
let entries=require('./check.json')
for(let idx=0;idx<entries.length;idx+=12){
 await p.setContent('<meta charset=utf-8><style>@font-face{font-family:tt;src:url(font.ttf)}body{display:grid;grid-template-columns:repeat(3,1fr);margin:0}figure{margin:0;position:relative;height:216px;overflow:hidden;border:1px solid #ddd;box-sizing:border-box}img{position:absolute;width:2150px}b{position:absolute;right:0;background:white;font:17px Arial;width:138px}strong{font:60px tt;display:block}</style>'+entries.slice(idx,idx+12).map(([z,n,c,a,x,y,w,h,i])=>'<figure><img src="zzz/'+String(n-1).padStart(5,'0')+'.jpg" style="left:'+((a=='词'?137:21)-x)+'px;top:'+(107-y-h/2)+'px"><b>'+i+' / '+n+' '+c+a+'<strong>'+z+'</strong></b></figure>').join(''));
 await p.evaluate(()=>document.fonts.ready)
 await p.screenshot({path:path.join(__dirname,'output/playwright/wcheck'+idx+'.png')})
}
}finally{await b.close()}})()