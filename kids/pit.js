const {chromium}=require('playwright');const fs=require('fs');
const font='data:font/ttf;base64,'+fs.readFileSync('/home/claude/va/kids/Anton.ttf').toString('base64');
// Pıtırcık karakteri: yuvarlak, turuncu-pembe, tepesinde filiz, büyük gözler
const char=(s)=>`<div style="position:relative;width:${300*s}px;height:${320*s}px">
<div style="position:absolute;left:${135*s}px;top:0;width:${12*s}px;height:${55*s}px;background:#27ae60;border-radius:${6*s}px"></div>
<div style="position:absolute;left:${80*s}px;top:${5*s}px;width:${60*s}px;height:${34*s}px;background:#2ecc71;border-radius:50% 0;transform:rotate(-15deg)"></div>
<div style="position:absolute;left:${142*s}px;top:${5*s}px;width:${60*s}px;height:${34*s}px;background:#2ecc71;border-radius:0 50%;transform:rotate(15deg)"></div>
<div style="position:absolute;left:0;top:${45*s}px;width:${300*s}px;height:${275*s}px;border-radius:50% 50% 46% 46%;background:radial-gradient(circle at 35% 28%,#fff8,#ff8a5c 45%,#ff6b6b);box-shadow:inset ${-14*s}px ${-20*s}px 0 #0001">
<div style="position:absolute;left:${62*s}px;top:${95*s}px;width:${58*s}px;height:${70*s}px;border-radius:50%;background:#fff"><div style="margin:${18*s}px 0 0 ${18*s}px;width:${32*s}px;height:${40*s}px;border-radius:50%;background:#222;box-shadow:inset ${-6*s}px ${-6*s}px 0 #444"></div></div>
<div style="position:absolute;left:${180*s}px;top:${95*s}px;width:${58*s}px;height:${70*s}px;border-radius:50%;background:#fff"><div style="margin:${18*s}px 0 0 ${10*s}px;width:${32*s}px;height:${40*s}px;border-radius:50%;background:#222;box-shadow:inset ${-6*s}px ${-6*s}px 0 #444"></div></div>
<div style="position:absolute;left:${110*s}px;top:${178*s}px;width:${80*s}px;height:${42*s}px;background:#c0392b;border-radius:0 0 ${50*s}px ${50*s}px"><div style="margin:${18*s}px auto 0;width:${40*s}px;height:${20*s}px;background:#ff9aa2;border-radius:${20*s}px ${20*s}px 0 0"></div></div>
<div style="position:absolute;left:${28*s}px;top:${168*s}px;width:${46*s}px;height:${26*s}px;border-radius:50%;background:#ffb3b3"></div>
<div style="position:absolute;left:${226*s}px;top:${168*s}px;width:${46*s}px;height:${26*s}px;border-radius:50%;background:#ffb3b3"></div></div></div>`;
const word=(px,stroke)=>`<span style="font:${px}px/1 A;color:#fff;-webkit-text-stroke:${stroke}px #ff5a5f;paint-order:stroke fill;text-shadow:0 ${stroke}px 0 #c0392b55">${'PITIRCIK'.split('').map((c,i)=>`<span style="display:inline-block;transform:translateY(${i%2?-8:8}px) rotate(${i%2?4:-4}deg);color:${['#ffd200','#4fc3f7','#81c784','#ffb74d','#ba68c8','#ffd200','#4fc3f7','#81c784'][i]}">${c}</span>`).join('')}</span>`;
const dots=(n,w,h)=>Array.from({length:n},(_,i)=>{const x=(i*397)%w,y=(i*211)%h,r=20+(i*37)%60,c=['#ffd20088','#4fc3f788','#81c78488','#ffb74d88','#ba68c888','#ff8a8088'][i%6];return `<div style="position:absolute;left:${x}px;top:${y}px;width:${r}px;height:${r}px;border-radius:50%;background:${c}"></div>`}).join('');
const pages={
pitircik_profil:{w:800,h:800,h_:`<div style="width:800px;height:800px;border-radius:0;background:radial-gradient(circle at 50% 40%,#fff8e1,#ffe0b2 60%,#ffccbc);position:relative;overflow:hidden">${dots(14,800,800)}
<div style="position:absolute;left:250px;top:70px">${char(1)}</div>
<div style="position:absolute;width:100%;top:470px;text-align:center">${word(165,14)}</div></div>`},
pitircik_kapak:{w:2560,h:1440,h_:`<div style="width:2560px;height:1440px;background:linear-gradient(135deg,#ffe082,#ffab91 45%,#81d4fa);position:relative;overflow:hidden">${dots(40,2560,1440)}
<div style="position:absolute;left:507px;top:508px;width:1546px;height:423px;display:flex;align-items:center;justify-content:center;gap:50px">
<div style="width:300px;height:320px">${char(1)}</div>
<div style="text-align:center">${word(230,16)}<div style="font:66px/1.1 A;color:#5d4037;margin-top:16px">Renkler · Sayılar · Hayvanlar · Şarkılar 🎈</div></div></div></div>`}};
(async()=>{const b=await chromium.launch();for(const [n,{w,h,h_}] of Object.entries(pages)){const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(`<html><head><style>@font-face{font-family:A;src:url(${font})}body{margin:0}</style></head><body>${h_}</body></html>`);await p.evaluate('document.fonts.ready');await p.waitForTimeout(300);await p.screenshot({path:n+'.png'});await p.close()}await b.close()})();
