// 使い方: node eyecatch-review.js <@fontsource を入れた node_modules のパス> <a|b|c> <出力先.png>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),nm=path.resolve(process.argv[2]),kind=process.argv[3],out=path.resolve(process.argv[4]);
const x='../../../../x/2026-year-review/src/';
const css=`<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="file://${nm}/@fontsource/noto-sans-jp/900.css"><style>*{margin:0;box-sizing:border-box}body{width:1280px;height:670px;position:relative;overflow:hidden;font-family:"Noto Sans JP";font-weight:900;background:#ffd23f;color:#111a36}
.t{position:absolute;white-space:nowrap;letter-spacing:-.03em;line-height:1.1}.p{position:absolute;background-size:cover;background-position:center;border:8px solid #fff;box-shadow:0 8px 20px #0004}</style>`;
const p=(f,l,t,w,h,r,pos='center')=>`<div class="p" style="background-image:url(${f});left:${l}px;top:${t}px;width:${w}px;height:${h}px;transform:rotate(${r}deg);background-position:${pos}"></div>`;
const a=css+`
<div class="t" style="left:48px;top:62px;font-size:190px;color:#e23b2e">2026</div>
<div class="t" style="left:52px;top:276px;font-size:116px">ふりかえり</div>
<div class="t" style="left:54px;top:440px;font-size:46px;letter-spacing:0;line-height:1.4">サウナに65回通って<br>ゲームができた1年</div>
<div class="t" style="left:54px;top:602px;font-size:30px;letter-spacing:0">Ken.T ｜ THE SAUNA開発者</div>
${p(x+'zen.jpg',690,40,300,190,-4)}${p(x+'ikitai.jpg',972,30,270,235,4)}${p(x+'book.jpg',1010,262,205,290,5)}${p('game.png',650,268,400,340,-3,'52% 60%')}`;
const months=[...Array(12)].map((_,i)=>`<div style="flex:1;text-align:center;border-left:${i?3:0}px solid #ffd23f;background:${i>4?'#e23b2e':'#111a36'};color:#fff;font-size:34px;line-height:64px">${i+1}</div>`).join('');
const b=css+`
<div class="t" style="left:48px;top:34px;font-size:128px"><span style="color:#e23b2e">2026</span>年ふりかえり</div>
<div class="t" style="left:54px;top:592px;font-size:32px;letter-spacing:0">Ken.T ｜ THE SAUNA開発者</div>
<div style="position:absolute;left:48px;right:48px;top:496px;display:flex;border-radius:12px;overflow:hidden">${months}</div>
${p(x+'shun.jpg',48,214,270,250,0)}${p(x+'ikitai.jpg',342,214,270,250,0)}${p(x+'book.jpg',636,214,180,250,0)}${p('game.png',840,214,392,250,0,'52% 60%')}`;
const n=(l,num,unit,lab)=>`<div class="t" style="left:${l}px;top:396px;font-size:32px;letter-spacing:0">${lab}</div><div class="t" style="left:${l}px;top:428px;font-size:132px;color:#e23b2e">${num}<span style="font-size:60px;color:#111a36">${unit}</span></div>`;
const c=css+`
<div class="t" style="left:48px;top:36px;font-size:180px;color:#e23b2e">2026</div>
<div class="t" style="left:52px;top:236px;font-size:116px">ふりかえり</div>
${n(54,'5','本','リリース')}${n(290,'42','本','note')}${n(526,'7','位','初日ランキング')}
<div class="t" style="left:54px;top:572px;font-size:20px;letter-spacing:0">新作・大型リニューアル</div>
<div class="t" style="left:54px;top:614px;font-size:30px;letter-spacing:0">Ken.T ｜ THE SAUNA開発者</div>
${p(x+'shun.jpg',650,22,180,180,-4)}${p(x+'zen.jpg',838,16,210,150,2)}${p(x+'yt2.jpg',1034,24,226,172,4)}${p(x+'ikitai.jpg',742,178,254,222,3)}${p(x+'book.jpg',1010,196,232,330,4)}${p('game.png',768,404,336,240,-3,'52% 60%')}
<div class="t" style="left:1104px;top:520px;font-size:38px;letter-spacing:0;background:#e23b2e;color:#fff;padding:8px 14px;border:5px solid #fff;border-radius:10px;transform:rotate(4deg)">執筆中</div>`;
(async()=>{const f=path.join(__dirname,'e.html');fs.writeFileSync(f,({a,b,c})[kind]);const br=await chromium.launch(),g=await br.newPage({viewport:{width:1280,height:670}});await g.goto('file://'+f);await g.evaluate(()=>document.fonts.ready);await g.screenshot({path:out});await br.close();fs.unlinkSync(f)})()
