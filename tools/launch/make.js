// iPhone が起動の瞬間に出す絵（launch/*.png）を、今の起動画面から作り直す。
// 使い方: node tools/launch/make.js [切り取る大きさ 例 390x844@3]   （Playwright が必要）
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const R=path.join(__dirname,'../..'),html=fs.readFileSync(R+'/index.html','utf8');
const early=html.slice(html.indexOf('<style>'),html.indexOf('</style>')+8),boot=/<div id="boot">.*\n/.exec(html)[0];
const all=[...html.matchAll(/launch\/((\d+)x(\d+)@(\d)\.png)/g)].filter(m=>!process.argv[2]||m[1].startsWith(process.argv[2]));
(async()=>{const b=await chromium.launch();for(const[,n,w,h,d]of all){
  const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+d});
  await p.setContent('<!DOCTYPE html><html lang="ja"><meta charset="utf-8">'+early+'<body style="font-family:sans-serif;line-height:1.6">'+boot);
  // 下の文字は端末の書体で出るので、絵には入れない
  await p.addStyleTag({content:'#boot{animation:none!important} #boot .go span{visibility:hidden}'});
  await p.evaluate(()=>document.fonts.load('46px KnUncial').then(()=>document.fonts.ready));
  await p.screenshot({path:R+'/launch/'+n});await p.close();console.log(n);}
await b.close();})();
