"""Pıtırcık Ninni — 1 saat uyku videosu. 60 sn kesintisiz döngü görüntü + 1 saat müzik kutusu (Brahms, Twinkle, Mary — telifsiz).
Kullanım: python3 build_ninni.py [dakika=60] [--out ad.mp4] [--renk gece|mor|deniz]"""
import subprocess, os, sys, base64, random, wave, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import melodiler
from build_surpriz import pit, FONT
ARGS=sys.argv[1:]; arg=lambda k,d=None: ARGS[ARGS.index(k)+1] if k in ARGS else d
DK=int(ARGS[0]) if ARGS and ARGS[0].isdigit() else 60; OUT=arg("--out","pitircik_ninni_1saat.mp4")
TEMA={"gece":("#0b1d3a","#2a3f7a"),"mor":("#1d0b3a","#5a3f8a"),"deniz":("#062a3a","#1f6a7a")}[arg("--renk","gece")]
W,H,FPS,L=1280,720,24,60.0; random.seed(int(arg("--seed",5)))
stars="".join(f'<div style="position:absolute;left:{random.randint(0,W)}px;top:{random.randint(0,H-260)}px;width:{(r:=random.choice([4,6,8,10]))}px;height:{r}px;border-radius:50%;background:#fff;box-shadow:0 0 {r*2}px #fffc;animation:tw {random.choice([3,4,5,6,10])}s ease-in-out {-random.uniform(0,6):.1f}s infinite"></div>' for _ in range(90))
bigstars="".join(f'<div style="position:absolute;left:{x}px;top:{y}px;font-size:{s}px;animation:tw {d}s ease-in-out {-d/3:.1f}s infinite">⭐</div>' for x,y,s,d in [(150,90,46,6),(420,170,32,5),(980,120,40,10),(760,60,28,4),(1150,230,34,6)])
clouds="".join(f'<div style="position:absolute;top:{y}px;left:0;width:{w}px;height:{w*.35}px;border-radius:999px;background:#ffffff{op};filter:blur(2px);animation:cloud {L/k}s linear {-L/k*o:.1f}s infinite"></div>' for y,w,op,k,o in [(120,300,"22",1,.1),(260,420,"18",2,.6),(60,220,"1a",3,.4)])
html=f"""<html><head><style>@font-face{{font-family:A;src:url({FONT})}}*{{margin:0}}body{{width:{W}px;height:{H}px;overflow:hidden;background:linear-gradient({TEMA[0]},{TEMA[1]})}}
@keyframes tw{{0%,100%{{opacity:.3;transform:scale(.8)}}50%{{opacity:1;transform:scale(1.1)}}}}
@keyframes cloud{{from{{transform:translateX(-450px)}}to{{transform:translateX({W+50}px)}}}}
@keyframes breathe{{0%,100%{{transform:scale(1,1)}}50%{{transform:scale(1.03,.97)}}}}
@keyframes z{{0%{{transform:translate(0,0);opacity:0}}20%{{opacity:1}}100%{{transform:translate(70px,-160px);opacity:0}}}}
@keyframes moon{{0%,100%{{box-shadow:0 0 60px 20px #fff6c855}}50%{{box-shadow:0 0 90px 35px #fff6c877}}}}
.pit .eye div{{display:none}}.pit .eye{{height:8px!important;top:130px!important;background:#5a2a1a!important;border-radius:8px!important}}</style></head><body>
{stars}{bigstars}<div style="position:absolute;right:140px;top:70px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#fffbe0,#ffe9a0);animation:moon 6s ease-in-out infinite"></div>{clouds}
<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:#10233f;border-radius:50% 50% 0 0/60px 60px 0 0"></div>
<div style="position:absolute;left:{W/2-160}px;bottom:60px;width:320px;height:90px;border-radius:40px;background:#e8d5ff"></div>
<div style="position:absolute;left:{W/2-120}px;bottom:100px;transform-origin:50% 100%;animation:breathe 4s ease-in-out infinite">{pit(.8)}</div>
{''.join(f'<div style="position:absolute;left:{W/2+90}px;bottom:330px;font:{40+i*12}px A;color:#cfe3ff;animation:z 4s linear {-i*1.33:.2f}s infinite">Z</div>' for i in range(3))}
</body></html>"""
os.makedirs("frn",exist_ok=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":W,"height":H}); pg.set_content(html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
    for k in range(int(L*FPS)):
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k*1000/FPS}}})")
        pg.screenshot(path=f"frn/{k:04d}.jpg",type="jpeg",quality=88)
    b.close()
subprocess.run(["ffmpeg","-loglevel","error","-y","-framerate",str(FPS),"-i","frn/%04d.jpg","-c:v","libx264","-preset","veryfast","-crf","28","-g","240","-pix_fmt","yuv420p","loop.mp4"],check=True)
subprocess.run(["rm","-rf","frn"])
sr=22050; T=DK*60; a=np.zeros(int(T*sr))
seq=["brahms","twinkle","brahms","mary"]; parca=90.0; s=0; i=0
while s<T:
    melodiler.render(a,sr,seq[i%4],s,min(T,s+parca),bpm=66,key=[0,-2,0,-5][i%4],amp=.12,kutu=True); s+=parca; i+=1
t=np.arange(len(a))/sr; a+=.03*np.sin(2*np.pi*65.4*t)*(0.6+.4*np.sin(2*np.pi*t/8))  # yumuşak alt ses
a=a/np.max(np.abs(a))*.6; a*=np.clip(t/3,0,1)*np.clip((T-t)/5,0,1)
with wave.open("n.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
# döngüyü YENİDEN KODLA (kopyalayarak birleştirme YouTube işlemesinde hata verdi)
subprocess.run(["ffmpeg","-loglevel","error","-y","-stream_loop",str(int(DK*60/L)-1),"-i","loop.mp4","-i","n.wav","-map","0:v","-map","1:a","-c:v","libx264","-preset","veryfast","-crf","30","-g","240","-r",str(FPS),"-pix_fmt","yuv420p","-c:a","aac","-b:a","96k","-ar","44100","-ac","2","-t",str(T),"-movflags","+faststart",OUT],check=True)
subprocess.run(["rm","-f","loop.mp4","n.wav"]); print("ok",OUT,os.path.getsize(OUT)//1e6,"MB")
