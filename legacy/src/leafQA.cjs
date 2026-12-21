const {chromium}=require('playwright');
const path=require('path'),{pathToFileURL}=require('url');
(async()=>{
const b=await chromium.launch({headless:true});
try{
const p=await b.newPage({viewport:{width:1150,height:1140}});await p.goto(pathToFileURL(path.join(__dirname,'proof.html')).href);
for(let from=3;from<=44;from+=6){
 await p.setContent('<meta charset=utf-8><style>body{display:grid;grid-template-columns:1fr 1fr;margin:0}figure{margin:0;position:relative;height:380px;overflow:hidden}img{width:718px;position:absolute;top:-138px;left:-78px}b{position:absolute;background:white;padding:3px}</style>'+Array.from({length:6},(_,j)=>'<figure><img src="zzz/'+String(from+j-1).padStart(5,'0')+'.jpg"><b>'+(from+j)+'</b></figure>').join(''));
 await p.screenshot({path:path.join(__dirname,'output/playwright/survey'+from+'.png')})
}
}finally{await b.close()}})()
