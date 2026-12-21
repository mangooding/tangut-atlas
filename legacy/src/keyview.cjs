const {chromium}=require('playwright');
const path=require('path'),{pathToFileURL}=require('url');
(async()=>{
const b=await chromium.launch({headless:true});
try{
const p=await b.newPage({viewport:{width:1080,height:754}});await p.goto(pathToFileURL(path.join(__dirname,'proof.html')).href);
for (let i=5;i<=44;i++){
await p.setContent('<style>body{margin:0}img{width:1440px;position:absolute;left:-152px;top:-282px}</style><img src="zzz/'+String(i-1).padStart(5,'0')+'.jpg">')
await p.screenshot({path:path.join(__dirname,'output/playwright/page'+i+'.png')})}
}finally{await b.close()}})()