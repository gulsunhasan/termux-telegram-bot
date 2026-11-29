"""Telefon ipucu Shorts (sessiz, kredisiz). python3 build_ipucu.py config.json
config: {"out","hook":[big,sub],"tips":[[baslik,adimlar],...],"outro":[big,sub],"not":"küçük not"}"""
import os, sys, json, subprocess, base64
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
cfg=json.load(open(sys.argv[1])); W,H,FPS=1080,1920,30; TMP="tmp_"+os.path.splitext(cfg["out"])[0]; os.makedirs(TMP,exist_ok=True)
def _b(n): return "data:font/ttf;base64,"+base64.b64encode(open(f"fonts/{n}","rb").read()).decode()
CSS=f"""@font-face{{font-family:Anton;src:url({_b('Anton.ttf')});}}@font-face{{font-family:Oswald;font-weight:200 700;src:url({_b('Oswald.ttf')});}}
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(circle at 50% 30%,#13233f,#05070d 70%);color:#fff;font-family:Oswald}}
.brand{{position:absolute;top:70px;width:100%;text-align:center;font:600 38px Oswald;letter-spacing:6px;color:#7fd1ff}}
.phone{{position:absolute;left:190px;top:250px;width:700px;height:1250px;border-radius:80px;border:14px solid #2a3550;background:linear-gradient(180deg,#0f1a2e,#0a1120);box-shadow:0 30px 90px rgba(0,0,0,.7)}}
.num{{position:absolute;top:300px;left:0;width:100%;text-align:center;font:400 220px Anton;color:#00d084;text-shadow:0 10px 0 #000}}
.ttl{{position:absolute;top:560px;left:230px;right:230px;text-align:center;font:400 96px/1.05 Anton;text-shadow:0 6px 0 #000}}
.steps{{position:absolute;top:880px;left:240px;right:240px;font:500 50px/1.35 Oswald;background:rgba(255,255,255,.08);border-left:10px solid #ffd400;padding:30px 34px;border-radius:24px}}
.big{{position:absolute;top:520px;left:60px;right:60px;text-align:center;font:400 170px/1.0 Anton;text-shadow:0 10px 0 #000}}
.sub{{position:absolute;top:1080px;left:80px;right:80px;text-align:center;font:600 64px/1.3 Oswald;color:#ffd400}}
.not{{position:absolute;bottom:120px;width:100%;text-align:center;font:400 34px Oswald;color:#9ab}}"""
def html(body): return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='brand'>SEN SEÇ TV · TELEFON İPUCU</div>{body}<div class='not'>{cfg.get('not','')}</div></body></html>"
seq=[]  # (html, dur)
seq.append((html(f"<div class='big'>{cfg['hook'][0]}</div><div class='sub'>{cfg['hook'][1]}</div>"),2.6))
for i,(t,s) in enumerate(cfg["tips"]):
    base=f"<div class='phone'></div><div class='num'>{i+1}</div><div class='ttl'>{t}</div>"
    seq.append((html(base),1.6)); seq.append((html(base+f"<div class='steps'>{s}</div>"),4.0))
seq.append((html(f"<div class='big' style='font-size:140px'>{cfg['outro'][0]}</div><div class='sub'>{cfg['outro'][1]}</div>"),3.4))
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":W,"height":H})
    for k,(h,_) in enumerate(seq): pg.set_content(h); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(150); pg.screenshot(path=f"{TMP}/s{k}.png")
    br.close()
clips=[]
for k,(_,d) in enumerate(seq):
    fr=round(d*FPS); o=f"{TMP}/c{k}.mp4"
    vf=f"scale={W*2}:{H*2},zoompan=z='1+0.035*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s={W}x{H}:fps={FPS},format=yuv420p"
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-loop","1","-i",f"{TMP}/s{k}.png","-vf",vf,"-frames:v",str(fr),"-c:v","libx264","-preset","veryfast","-crf","18",o],check=True); clips.append(o)
open(f"{TMP}/l.txt","w").write("".join(f"file '{os.path.basename(c)}'\n" for c in clips))
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",f"{TMP}/l.txt","-c","copy",f"{TMP}/raw.mp4"],check=True)
T=sum(d for _,d in seq); st=[]; t=0
for _,d in seq: st.append(t); t+=d
ding="+".join(f"if(between(t,{s},{s+0.5}),(0.28*sin(2*PI*988*t)+0.15*sin(2*PI*1480*t))*exp(-8*(t-{s})),0)" for s in st)
base="(0.05*sin(2*PI*220*t)+0.04*sin(2*PI*277.2*t)+0.04*sin(2*PI*329.6*t))*(0.7+0.3*sin(2*PI*0.25*t))+0.2*sin(2*PI*55*t)*exp(-9*mod(t,0.5))"
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-i",f"aevalsrc='{base}+{ding}':s=44100:d={T}","-af",f"afade=t=out:st={T-0.8}:d=0.8","-ac","2","-c:a","aac","-b:a","160k",f"{TMP}/m.m4a"],check=True)
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i",f"{TMP}/raw.mp4","-i",f"{TMP}/m.m4a","-c:v","libx264","-preset","veryfast","-crf","23","-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","copy","-shortest","-movflags","+faststart",cfg["out"]],check=True)
subprocess.run(["rm","-rf",TMP]); print("ok",cfg["out"],T)
