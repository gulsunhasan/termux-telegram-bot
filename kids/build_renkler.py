"""Çocuk kanalı deneme: Renkleri Öğreniyorum. Yatay 1920x1080. Kare kare CSS animasyonu (Playwright), müzik numpy ile."""
import subprocess, os, base64, math, wave, numpy as np
from playwright.sync_api import sync_playwright
W,H,FPS=1920,1080,24
R=[("KIRMIZI","#ef3b36","🍎","ELMA"),("SARI","#ffcc00","🍌","MUZ"),("MAVİ","#2f80ed","🐳","BALİNA"),
   ("YEŞİL","#27ae60","🐸","KURBAĞA"),("TURUNCU","#ff8a00","🍊","PORTAKAL"),("MOR","#8e44ad","🍇","ÜZÜM")]
INTRO,SEG,OUT=4.0,8.5,6.0; T=INTRO+SEG*len(R)+OUT
f=lambda n:"data:font/ttf;base64,"+base64.b64encode(open(n,"rb").read()).decode()
segs="".join(f"""<section style="animation:show {SEG}s linear {INTRO+i*SEG}s both;background:radial-gradient(circle at 50% 60%,#fff,{c}33)">
<div class="bal" style="--c:{c};animation:up 2.2s cubic-bezier(.2,.8,.3,1.2) {INTRO+i*SEG}s both, sway 3s ease-in-out {INTRO+i*SEG+2.2}s infinite"><i></i></div>
<h1 style="color:{c};animation:pop .6s cubic-bezier(.3,1.6,.5,1) {INTRO+i*SEG+1.2}s both">{n}</h1>
<div class="obj" style="animation:pop .7s cubic-bezier(.3,1.6,.5,1) {INTRO+i*SEG+3.6}s both, bob 1.4s ease-in-out {INTRO+i*SEG+4.3}s infinite">{e}</div>
<h2 style="animation:pop .6s cubic-bezier(.3,1.6,.5,1) {INTRO+i*SEG+4.4}s both"><b style="color:{c}">{n}</b> {o}</h2>
<div class="dots">{''.join(f'<span style="background:{R[j][1]};opacity:{1 if j<=i else .2}"></span>' for j in range(len(R)))}</div></section>""" for i,(n,c,e,o) in enumerate(R))
html=f"""<html><head><style>@font-face{{font-family:A;src:url({f('Anton.ttf')})}}
*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;font-family:A;background:#fff8e7}}
section{{position:absolute;inset:0;opacity:0}}
@keyframes show{{0%{{opacity:0}}3%{{opacity:1}}95%{{opacity:1}}100%{{opacity:0}}}}
@keyframes up{{from{{transform:translateY(900px) scale(.6)}}to{{transform:translateY(0) scale(1)}}}}
@keyframes sway{{0%,100%{{rotate:-4deg}}50%{{rotate:4deg}}}}
@keyframes pop{{from{{transform:scale(0);opacity:0}}to{{transform:scale(1);opacity:1}}}}
@keyframes bob{{0%,100%{{translate:0 0}}50%{{translate:0 -25px}}}}
@keyframes spin{{to{{rotate:360deg}}}}
.bal{{position:absolute;left:180px;top:170px;width:330px;height:400px;border-radius:50% 50% 48% 48%;background:radial-gradient(circle at 35% 30%,#fff9,var(--c) 40%);box-shadow:inset -20px -30px 0 #0002;transform-origin:50% 120%}}
.bal i{{position:absolute;left:163px;top:395px;width:4px;height:300px;background:#8888}}
h1{{position:absolute;right:120px;top:180px;font-size:230px;-webkit-text-stroke:10px #fff;paint-order:stroke fill;text-shadow:0 10px 0 #0002;width:1100px;text-align:center}}
.obj{{position:absolute;right:500px;top:470px;font-size:300px}}
h2{{position:absolute;right:120px;bottom:70px;width:1100px;text-align:center;font-size:110px;color:#333;-webkit-text-stroke:6px #fff;paint-order:stroke fill}}
.dots{{position:absolute;left:0;right:0;top:40px;display:flex;justify-content:center;gap:22px}}.dots span{{width:44px;height:44px;border-radius:50%}}
.intro{{animation:show {INTRO}s linear 0s both;background:linear-gradient(135deg,#ffe082,#ffab91,#81d4fa)}}
.intro h1{{position:static;width:auto;margin-top:300px;font-size:200px;color:#ff5a5f;text-align:center}}
.outro{{animation:show {OUT}s linear {T-OUT}s both;background:linear-gradient(135deg,#81d4fa,#c5e1a5,#ffe082)}}
.row{{display:flex;justify-content:center;gap:40px;margin-top:120px}}.row div{{width:200px;height:240px;border-radius:50%;animation:bob 1.2s ease-in-out infinite}}
</style></head><body>
<section class="intro"><h1 style="animation:pop .8s cubic-bezier(.3,1.6,.5,1) .2s both">RENKLERİ<br>ÖĞRENİYORUM 🎈</h1></section>
{segs}
<section class="outro"><div class="row">{''.join(f'<div style="background:radial-gradient(circle at 35% 30%,#fff9,{c} 40%);animation-delay:{k*.15}s"></div>' for k,(n,c,e,o) in enumerate(R))}</div>
<h2 style="position:static;width:auto;margin-top:110px;font-size:120px">SENİN EN SEVDİĞİN RENK HANGİSİ? 🌈</h2></section>
</body></html>"""
os.makedirs("fr",exist_ok=True); N=int(T*FPS)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":W,"height":H}); pg.set_content(html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    for k in range(N):
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k*1000/FPS}}})")
        pg.screenshot(path=f"fr/{k:05d}.jpg",type="jpeg",quality=88)
    b.close()
# müzik: neşeli ksilofon + bas, renk geçişlerinde "pop"
sr=44100; t=np.arange(int(T*sr))/sr; a=np.zeros_like(t)
mel=[0,4,7,4,9,7,4,2, 0,4,7,12,9,7,4,7]; bpm=112; beat=60/bpm/2
def note(st,dur,freq,amp):
    i=int(st*sr); n=int(dur*sr); n=min(n,len(a)-i)
    if n<=0: return
    tt=np.arange(n)/sr; a[i:i+n]+=amp*(np.sin(2*np.pi*freq*tt)+.3*np.sin(2*np.pi*3*freq*tt))*np.exp(-6*tt)
k=0; s=0.0
while s<T-1:
    note(s,beat*1.8,523.25*2**(mel[k%16]/12),.18)
    if k%4==0: note(s,beat*3.5,130.81*2**([0,5,7,0][(k//16)%4]/12),.25)
    s+=beat; k+=1
for st in [INTRO+i*SEG+1.2 for i in range(len(R))]+[INTRO+i*SEG+3.6 for i in range(len(R))]:
    note(st,.4,880,.25); note(st+.08,.4,1320,.15)
fade=np.clip((T-t)/1.5,0,1); a=a*fade; a=a/np.max(np.abs(a))*.7
wave_=(a*32767).astype(np.int16)
with wave.open("m.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(wave_.tobytes())
subprocess.run(["ffmpeg","-loglevel","error","-y","-framerate",str(FPS),"-i","fr/%05d.jpg","-i","m.wav","-c:v","libx264","-preset","veryfast","-crf","22","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","renkler_deneme.mp4"],check=True)
subprocess.run(["rm","-rf","fr","m.wav"]); print("ok",T)
