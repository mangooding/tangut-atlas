const {chromium}=require('playwright');
const path=require('path'),{pathToFileURL}=require('url');
(async()=>{
const b=await chromium.launch({headless:true});
try{
const p=await b.newPage({viewport:{width:1260,height:1200}});await p.goto(pathToFileURL(path.join(__dirname,'proof.html')).href);
for(const [id,ns] of Object.entries({lamp:[[28,255],[40,1510],[41,490],[28,485],[27,1020]],glob:[[25,287],[27,1040],[18,484],[17,1266],[19,1030]],check:[[16,499],[20,1250],[11,1020],[10,250],[23,475]]})){
 await p.setContent('<meta charset=utf-8><style>body{display:grid;grid-template-columns:repeat(5,1fr);margin:0}figure{margin:0;position:relative;height:1200px;overflow:hidden;border:1px solid grey}img{width:2150px;position:absolute;top:-361px}b{position:absolute;background:white;padding:1px}</style>'+ns.map(([n,x])=>'<figure><img src="zzz/'+String(n-1).padStart(5,'0')+'.jpg" style="left:-'+x+'px"><b>'+n+'</b></figure>').join(''));
 await p.screenshot({path:path.join(__dirname,'output/playwright/'+id+'.png')})
}
}finally{await b.close()}})()