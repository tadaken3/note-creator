// 使い方: node eyecatch.js <@fontsource を入れた node_modules のパス>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),nm=path.resolve(process.argv[2]);
const h=`<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="file://${nm}/@fontsource/noto-sans-jp/900.css"><style>*{margin:0;box-sizing:border-box}body{width:1280px;height:670px;position:relative;overflow:hidden;font-family:"Noto Sans JP";font-weight:900;background:#101a3a}
.g{position:absolute;right:0;top:0;width:640px;height:670px;background:url(game.png) 50% 62%/auto 128%}
.y{position:absolute;inset:0;background:#ffd23f;clip-path:polygon(0 0,820px 0,700px 100%,0 100%)}
.t{position:absolute;left:52px;color:#111a36;white-space:nowrap;letter-spacing:-.03em}</style><div class="g"></div><div class="y"></div>
<div class="t" style="top:40px;font-size:50px;letter-spacing:0">2026年の個人開発</div>
<div class="t" style="top:118px;font-size:112px;line-height:1.2">サウナに<br><span style="color:#e23b2e;font-size:150px">65回</span>通って</div>
<div class="t" style="top:436px;font-size:112px;line-height:1.2">ゲーム完成</div>
<div class="t" style="top:592px;font-size:30px;letter-spacing:0">Ken.T ｜ THE SAUNA開発者</div>`;
(async()=>{const f=path.join(__dirname,'e.html');fs.writeFileSync(f,h);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:670}});await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:path.join(__dirname,'../eyecatch.png')});await b.close();fs.unlinkSync(f)})()
