const {chromium}=require('playwright');
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const root=path.resolve(__dirname,'..'),out=path.join(__dirname,'output/playwright');
fs.mkdirSync(out,{recursive:true});
(async()=>{const br=await chromium.launch({headless:true});try{
const pg=await br.newPage({viewport:{width:1000,height:675}});
pg.on('pageerror',e=>{console.error(e);process.exitCode=1});
if(!process.argv[2]){
let glyphs='𗘋𗘎𗘍𗋯𘡗𘢌𗢨𗸦𗣕𗶠𘍵𗫈𘍺𘦮𘦁𘍹𘎃𘍼𘍽𘊚𘙮𗵒𘂲𘤩𘥔𗹭𗣛𗄳𗅋𗉖𗎆𗎈𗎄𗎇𗎋𗄙𗄐𗮯𘠱𗧓𘄴𗳡𗺝𘘪𗳩𗳝𘣀𘦳𗒹𘉋';
fs.writeFileSync(path.join(__dirname,'proof.html'),'<meta charset="UTF-8"><style>@font-face{font-family:T;src:url(font.ttf)} body{margin:0;display:grid;grid-template-columns:repeat(10,1fr)}span{font:100px/1.2 T; position:relative;}span:after{content:"";inset:0;position:absolute;background:linear-gradient(90deg,#b645361f 50%,#20725f12 50%);border:1px solid #cdcdcd}</style>'+Array.from(glyphs,x=>'<span>'+x+'</span>').join(''));
await pg.goto(pathToFileURL(path.join(__dirname,'proof.html')).href);
await pg.evaluate(()=>document.fonts.ready);
await pg.screenshot({path:path.join(out,'sheet.png')});
}else{require('./qa.cjs');await global.check(pg,root,out)}
}finally{await br.close()}})().catch(e=>{console.error(e);process.exitCode=1})
