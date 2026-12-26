// 使い方: node build.js <@fontsource を入れた node_modules のパス>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const nm=path.resolve(process.argv[2]);
const N=[
 ['1.22','旬で選ぶ買い物メモ<br>リリース','#8fd694','shun.jpg',150,150],
 ['2.4','Zen Timer 2.0<br>全面刷新','#86dfe3','zen.jpg',250,131],
 ['2.9','Your Time 1.3<br>未来年表を追加','#aee35f','mirai.jpg',250,131],
 ['2.21','appc リリース<br>（CLI・OSS）','#ffd166','cli',250,131],
 ['6月','Your Timeと買い物メモが<br>Siri対応','#ffa97a','siri.jpg',210,145],
 ['6月〜','忙しくて<br>サウナに通う','#ff8f8f','count',250,131],
 ['12.15','Your Time 2.0<br>UI刷新','#ffb8e0','yt2.jpg',130,150],
 ['12.22','LINEスタンプ<br>「サウナーの毎日」','#a5c8ff','stamps.jpg',235,140],
 ['12.23','THE SAUNA リリース<br>初日 有料ストラテジー7位','#9b9bff','sauna.jpg',290,145],
 ['12.26','THE SAUNA 1.1<br>ステッカー集め','#e6bcff','stickers.jpg',250,131]];
const Y=620;
const pic=(k,w,h)=>k=='cli'?`<div class="pic cli" style="width:${w}px;height:${h}px"><i>$</i> appc<span></span><small>App Store Connect の<br>データを取る CLI</small></div>`
 :k=='count'?`<div class="pic cnt" style="width:${w}px;height:${h}px"><small>サ活（5〜11月）</small><b>62<em>件</em></b></div>`
 :`<img class="pic" src="${k}" style="width:${w}px;height:${h}px">`;
const items=N.map(([d,t,c,k,w,h],i)=>{const x=150+i*180,top=i%2==0;
 return `<div class="ring" style="left:${x-29}px;top:${Y-29}px;border-color:${c}"><div style="background:${c}"></div></div>
 <div class="stem" style="left:${x-2}px;top:${top?Y-82:Y+29}px;background:${c}"></div>
 <div class="col ${top?'t':'b'}" style="left:${x-180}px;${top?`bottom:${1080-Y+80}px`:`top:${Y+80}px`}">
 ${top?`<p>${t}</p>${pic(k,w,h)}<span class="d" style="background:${c}">${d}</span>`:`<span class="d" style="background:${c}">${d}</span><p>${t}</p>${pic(k,w,h)}`}</div>`}).join('');
const css=['500','700'].map(w=>`<link rel="stylesheet" href="file://${nm}/@fontsource/noto-sans-jp/${w}.css"><link rel="stylesheet" href="file://${nm}/@fontsource/montserrat/${w}.css">`).join('');
const html=`<!doctype html><html lang="ja"><meta charset="utf-8">${css}<style>
*{box-sizing:border-box;margin:0}body{width:1920px;height:1080px;background:#f4f9ff;position:relative;overflow:hidden;font-family:Montserrat,"Noto Sans JP";font-weight:700;color:#0b0b0f}
h1{position:absolute;top:44px;width:100%;text-align:center;font-size:58px}h2{position:absolute;top:128px;width:100%;text-align:center;font-size:28px;font-weight:500}
.line{position:absolute;left:50px;right:62px;top:${Y-3}px;border-top:6px dashed #cdd4ea}.dot{position:absolute;left:38px;top:${Y-12}px;width:24px;height:24px;border-radius:50%;background:#cdd4ea}
.arr{position:absolute;right:54px;top:${Y-10}px;width:20px;height:20px;border:solid #cdd4ea;border-width:6px 6px 0 0;transform:rotate(45deg)}
.ring{position:absolute;width:58px;height:58px;border:6px solid;border-radius:50%;background:#f4f9ff;display:grid;place-items:center}.ring div{width:29px;height:29px;border-radius:50%}
.stem{position:absolute;width:4px;height:53px}.col{position:absolute;width:360px;display:flex;flex-direction:column;align-items:center;gap:16px}
.d{font-size:28px;line-height:1;padding:9px 13px 10px;border-radius:10px}p{font-size:24px;line-height:1.35;text-align:center;white-space:nowrap}
.pic{object-fit:cover;border-radius:14px;box-shadow:0 2px 10px #1b2a4a26}
.cli{background:#1b1f2a;color:#fff;padding:20px 22px;font-size:28px}.cli i{color:#7ee787;font-style:normal}.cli span{display:inline-block;width:13px;height:26px;background:#fff;margin-left:8px;vertical-align:-4px}.cli small{display:block;font-size:17px;font-weight:500;line-height:1.4;color:#c7cddb;margin-top:6px}
.cnt{background:#fff;text-align:center;padding-top:14px}.cnt small{font-size:19px;display:block}.cnt b{font-size:64px;line-height:1.1;color:#e2574c}.cnt em{font-size:28px;font-style:normal}
</style><h1>2026年 Ken.T まとめ</h1><h2>- Solo Developer History -</h2><div class="line"></div><div class="dot"></div><div class="arr"></div>${items}</html>`;
(async()=>{const f=path.join(__dirname,'timeline.html');fs.writeFileSync(f,html);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(__dirname,'../timeline.png')});await b.close();fs.unlinkSync(f)})();
