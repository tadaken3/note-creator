// 使い方: node build.js <@fontsource を入れた node_modules のパス>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const nm=path.resolve(process.argv[2]);
const N=[
 ['1.22','旬で選ぶ買い物メモ<br>リリース','#8fd694','shun.jpg',150,150,1,22,188,0],
 ['2.4','Zen Timer 2.0<br>全面刷新','#86dfe3','zen.jpg',250,131,2,4,180,0],
 ['2.9','Your Time 1.3<br>未来年表を追加','#aee35f','mirai.jpg',250,131,2,9,500,0],
 ['2.21','appc リリース<br>（CLI・OSS）','#ffd166','cli',250,131,2,21,500,0],
 ['6月','Your Timeと買い物メモが<br>Siri対応','#ffa97a','siri.jpg',210,145,6,15.5,0,0],
 ['6月〜','サウナに<br>本格的にハマる','#ff8f8f','count',250,131,6,1,1000,0],
 ['12.15','Your Time 2.0<br>UI刷新','#ffb8e0','yt2.jpg',205,148,12,15,1440,0],
 ['12.22','LINEスタンプ<br>「サウナーの毎日」','#a5c8ff','stamps.jpg',235,140,12,22,1385,0],
 ['12.23','THE SAUNA リリース<br>初日 有料ストラテジー7位','#9b9bff','sauna.jpg',290,145,12,23,1722,1],
 ['12.26','THE SAUNA 1.1<br>ステッカー集め','#e6bcff','stickers.jpg',250,131,12,26,1740,1],
 ['9月','仕事で<br>ラスベガスへ','#cfd6e8','vegas.jpg',210,137,9,17,1190,0]];
// サ活の件数は sauna-entry-book の parts/data/sauna-ikitai-2026-12-07-verified.csv（63件、最新は12/5）
const Y=620;
const pic=(k,w,h)=>k=='cli'?`<div class="pic cli" style="width:${w}px;height:${h}px"><i>$</i> appc<span></span><small>App Store Connect の<br>データを取る CLI</small></div>`
 :k=='count'?`<div class="pic cnt" style="width:${w}px;height:${h}px"><small>サ活（12/5時点）</small><b>63<em>件</em></b></div>`
 :`<img class="pic" src="${k}" style="width:${w}px;height:${h}px">`;
const X0=90,M=145,DIM=[31,28,31,30,31,30,31,31,30,31,30,31];
const px=(m,d)=>X0+M*(m-1+(d-1)/DIM[m-1]);
const E=24; // 月の帯の半分の高さ
let svg='';
const items=N.map(([d,t,c,k,w,h,m,day,cx,lv],i)=>{const top=i%2==0,sauna=k=='count';
 const x=sauna?cx:px(m,day),card=cx||x,s=top?-1:1,e=Y+s*E,bend=Y+s*(lv?92:72),end=Y+s*112;
 if(sauna){const a=px(6,1),b=X0+M*12;svg+=`<rect x="${a}" y="${e+10}" width="${b-a}" height="16" rx="8" fill="${c}"/><path d="M${x} ${e+18}V${end}" stroke="${c}" stroke-width="4"/>`}
 else svg+=`<path d="M${x} ${e}V${bend}H${card}V${end}" fill="none" stroke="${c}" stroke-width="4" stroke-linejoin="round"/><circle cx="${x}" cy="${e}" r="9" fill="${c}" stroke="#f4f9ff" stroke-width="3"/>`;
 return `<div class="col" style="left:${card-180}px;${top?`bottom:${1080-Y+110}px`:`top:${Y+110}px`}">
 ${top?`<p>${t}</p>${pic(k,w,h)}<span class="d" style="background:${c}">${d}</span>`:`<span class="d" style="background:${c}">${d}</span><p>${t}</p>${pic(k,w,h)}`}</div>`}).join('');
const months=DIM.map((_,i)=>`<div class="m" style="left:${X0+M*i}px">${i+1}月</div>`).join('');
const css=['500','700'].map(w=>`<link rel="stylesheet" href="file://${nm}/@fontsource/noto-sans-jp/${w}.css"><link rel="stylesheet" href="file://${nm}/@fontsource/montserrat/${w}.css">`).join('');
const html=`<!doctype html><html lang="ja"><meta charset="utf-8">${css}<style>
*{box-sizing:border-box;margin:0}body{width:1920px;height:1080px;background:#f4f9ff;position:relative;overflow:hidden;font-family:Montserrat,"Noto Sans JP";font-weight:700;color:#0b0b0f}
h1{position:absolute;top:44px;width:100%;text-align:center;font-size:58px}h2{position:absolute;top:128px;width:100%;text-align:center;font-size:28px;font-weight:500}
svg{position:absolute;inset:0}.axis{position:absolute;left:${X0}px;width:${M*12}px;top:${Y-E}px;height:${E*2}px;background:#dfe5f3;border-radius:10px}
.m{position:absolute;top:${Y-E}px;width:${M}px;height:${E*2}px;line-height:${E*2}px;text-align:center;font-size:22px;color:#5c6784}.m+.m{border-left:2px solid #f4f9ff}
.col{position:absolute;width:360px;display:flex;flex-direction:column;align-items:center;gap:16px}
.d{font-size:28px;line-height:1;padding:9px 13px 10px;border-radius:10px}p{font-size:24px;line-height:1.35;text-align:center;white-space:nowrap}
.pic{object-fit:cover;border-radius:14px;box-shadow:0 2px 10px #1b2a4a26}
.cli{background:#1b1f2a;color:#fff;padding:20px 22px;font-size:28px}.cli i{color:#7ee787;font-style:normal}.cli span{display:inline-block;width:13px;height:26px;background:#fff;margin-left:8px;vertical-align:-4px}.cli small{display:block;font-size:17px;font-weight:500;line-height:1.4;color:#c7cddb;margin-top:6px}
.cnt{background:#fff;text-align:center;padding-top:14px}.cnt small{font-size:19px;display:block}.cnt b{font-size:64px;line-height:1.1;color:#e2574c}.cnt em{font-size:28px;font-style:normal}
</style><h1>2026年 Ken.T まとめ</h1><h2>- Solo Developer History -</h2><div class="axis"></div>${months}<svg width="1920" height="1080">${svg}</svg>${items}</html>`;
(async()=>{const f=path.join(__dirname,'timeline.html');fs.writeFileSync(f,html);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(__dirname,'../timeline.png')});await b.close();fs.unlinkSync(f)})();
