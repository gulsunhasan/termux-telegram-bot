"""SEN SEÇ — "AMA'SI VAR" formatı: 1 senaryo, 4 numaralı seçenek, her birinin komik/korkutucu bir AMA'sı.
Türkiye'de milyonluk Shorts'ların (tek senaryo + 1-2-3-4 + 'numaranı yaz') yapısından ilham; kopya değil.
Kullanım: python3 build_secim4.py config.json
config: {"out":"x.mp4","tema":"gunluk"|"gerilim","hook":"ÖMÜR BOYU<br>BEDAVA EV","hook_alt":"ama her birinin bir AMA'sı var",
         "soru":"Hangisinde yaşardın?","secenekler":[["🏰","ŞATO","kocaman, bahçeli","AMA her gece 03:00'te zil çalıyor"],...4],
         "bilgi":"(ops.) son kartta küçük ilginç bilgi"}
Akış: kanca 2.4 sn → her seçenek 6.4 sn (2.4 sn tanıtım + 4 sn AMA damgası) → 4 sn özet ızgara (döngüye uygun)."""
import os, sys, json, subprocess, base64
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
cfg = json.load(open(sys.argv[1])); W, H, FPS = 1080, 1920, 30
T = {"gunluk": dict(bg="linear-gradient(180deg,#fff6d8,#ffe08a)", ink="#1b1b1b", card="#ffffff", acc="#ff3b30", num="#1b1b1b", numt="#ffd400", sub="#555"),
     "gerilim": dict(bg="radial-gradient(circle at 50% 40%,#22121a,#050305 75%)", ink="#ffffff", card="#17161c", acc="#ff2a2a", num="#ff2a2a", numt="#000", sub="#bbb")}[cfg.get("tema", "gunluk")]
def _b(n): return "data:font/ttf;base64," + base64.b64encode(open(f"fonts/{n}", "rb").read()).decode()
CSS = f"""@font-face{{font-family:Anton;src:url({_b('Anton.ttf')});}}@font-face{{font-family:Oswald;font-weight:200 700;src:url({_b('Oswald.ttf')});}}
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:{T['bg']};color:{T['ink']};font-family:Oswald}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.hook{{top:330px;font:400 150px/1.0 Anton;padding:0 50px;text-shadow:0 6px 0 rgba(0,0,0,.18)}}
.halt{{top:760px;font:600 58px/1.25 Oswald;color:{T['acc']};padding:0 80px}}
.erow{{top:1010px;font-size:170px;letter-spacing:20px}}
.nums{{top:1290px;font:400 72px Anton;letter-spacing:12px}}
.tip{{top:1460px;font:500 46px Oswald;color:{T['sub']}}}
.badge{{position:absolute;top:150px;left:50%;transform:translateX(-50%);background:{T['num']};color:{T['numt']};font:400 64px Anton;padding:10px 46px;border-radius:60px;letter-spacing:3px;white-space:nowrap}}
.emo{{top:270px;font-size:480px;line-height:1.0}}
.ttl{{top:880px;font:400 140px/1.0 Anton;padding:0 50px}}
.sub{{top:1060px;font:500 56px Oswald;color:{T['sub']};padding:0 70px}}
.ama{{position:absolute;left:70px;right:70px;top:1250px;background:{T['acc']};color:#fff;border-radius:34px;padding:34px 40px;text-align:center;
     transform:rotate(-2.5deg);box-shadow:0 18px 40px rgba(0,0,0,.35);border:6px solid #fff}}
.ama b{{display:block;font:400 92px Anton;letter-spacing:4px}} .ama span{{display:block;font:600 60px/1.2 Oswald;margin-top:8px}}
.prog{{position:absolute;top:1790px;left:50%;transform:translateX(-50%);font:400 46px Anton;color:{T['sub']};letter-spacing:6px}}
.grid{{position:absolute;top:340px;left:50px;right:50px;display:grid;grid-template-columns:1fr 1fr;gap:34px}}
.g{{background:{T['card']};border-radius:34px;height:500px;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 12px 30px rgba(0,0,0,.25);position:relative}}
.g .n{{position:absolute;top:18px;left:22px;width:96px;height:96px;border-radius:50%;background:{T['num']};color:{T['numt']};font:400 66px/96px Anton;text-align:center}}
.g .e{{font-size:170px;line-height:1.0;height:190px}} .g .t{{font:400 64px/1.0 Anton;margin-top:30px;padding:0 20px;text-align:center}}
.q{{top:120px;font:400 96px/1.05 Anton;padding:0 40px}}
.yaz{{top:1440px;font:400 84px Anton;color:{T['acc']}}}
.bilgi{{top:1580px;font:500 40px/1.3 Oswald;color:{T['sub']};padding:0 90px}}"""
S = cfg["secenekler"]; N = len(S); assert N in (3, 4)
H_ = lambda body: f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"
hook = H_(f"<div class='c hook'>{cfg['hook']}</div><div class='c halt'>{cfg.get('hook_alt','ama her birinin bir AMA&#39;sı var 😏')}</div>"
          f"<div class='c erow'>{''.join(s[0] for s in S)}</div><div class='c nums'>{' · '.join(str(i+1) for i in range(N))}</div>"
          f"<div class='c tip'>Sonuna kadar izle, sonra numaranı seç</div>")
def opt(i, ama):
    e, t, sub, a = S[i]
    a_txt = a[3:].strip() if a.upper().startswith("AMA") else a
    return H_(f"<div class='badge'>{i+1} · {t.replace('<br>',' ')}</div><div class='c emo'>{e}</div><div class='c ttl'>{t}</div><div class='c sub'>{sub}</div>"
              + (f"<div class='ama'><b>AMA…</b><span>{a_txt}</span></div>" if ama else "")
              + f"<div class='prog'>{i+1} / {N}</div>")
grid = H_(f"<div class='c q'>{cfg.get('soru','Hangisini seçerdin?')}</div><div class='grid'>"
          + "".join(f"<div class='g'><div class='n'>{i+1}</div><div class='e'>{s[0]}</div><div class='t'>{s[1]}</div></div>" for i, s in enumerate(S))
          + f"</div><div class='c yaz'>NUMARANI YAZ 👇</div>" + (f"<div class='c bilgi'>{cfg['bilgi']}</div>" if cfg.get("bilgi") else "")
          + (f"<div class='c bilgi' style='top:1715px;font-weight:700;color:{T['acc']}'>{cfg['devami']}</div>" if cfg.get("devami") else ""))
TMP = "tmp_" + os.path.splitext(os.path.basename(cfg["out"]))[0]; os.makedirs(TMP, exist_ok=True)
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": W, "height": H})
    def shot(h, path): pg.set_content(h); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(150); pg.screenshot(path=path)
    shot(hook, f"{TMP}/h.png"); shot(grid, f"{TMP}/g.png")
    for i in range(N): shot(opt(i, False), f"{TMP}/o{i}a.png"); shot(opt(i, True), f"{TMP}/o{i}b.png")
    br.close()
HK, IN, AM, GR = 2.4, 2.4, 4.0, 4.0
SU = cfg.get("sure")  # sesli sürüm: {"hk":s,"in":[..N],"am":[..N],"gr":s} — ses süresine göre (sure_hesapla.py)
INs = SU["in"] if SU else [IN]*N; AMs = SU["am"] if SU else [AM]*N
if SU: HK, GR = SU["hk"], SU["gr"]
clips = []
def clip(img, d, name, zoom=0.04):
    fr = round(d * FPS); out = f"{TMP}/{name}.mp4"
    vf = f"scale={W*2}:{H*2},zoompan=z='1+{zoom}*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s={W}x{H}:fps={FPS},format=yuv420p"
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-loop","1","-i",img,"-vf",vf,"-frames:v",str(fr),"-r",str(FPS),"-c:v","libx264","-preset","veryfast","-crf","18",out], check=True)
    clips.append(out)
clip(f"{TMP}/h.png", HK, "ch", 0.06)
for i in range(N): clip(f"{TMP}/o{i}a.png", INs[i], f"c{i}a"); clip(f"{TMP}/o{i}b.png", AMs[i], f"c{i}b", 0.03)
clip(f"{TMP}/g.png", GR, "cg", 0.02)
open(f"{TMP}/list.txt", "w").write("".join(f"file '{os.path.basename(c)}'\n" for c in clips))
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",f"{TMP}/list.txt","-c","copy",f"{TMP}/raw.mp4"], check=True)
TOTAL = HK + sum(INs) + sum(AMs) + GR
opts = [HK + sum(INs[:i]) + sum(AMs[:i]) for i in range(N)]
pop = "+".join(f"if(between(t,{s},{s+0.5}),(0.3*sin(2*PI*660*t)+0.2*sin(2*PI*990*t))*exp(-8*(t-{s})),0)" for s in opts + [TOTAL-GR])
stamp = "+".join(f"if(between(t,{s+IN},{s+IN+0.7}),0.45*sin(2*PI*(140-60*(t-{s+IN}))*t)*exp(-6*(t-{s+IN}))+0.12*sin(2*PI*233*t)*exp(-5*(t-{s+IN})),0)" for s, IN in zip(opts, INs))
if cfg.get("tema") == "gerilim":
    base = "0.28*sin(2*PI*50*t)*(exp(-14*mod(t,0.85))+0.8*exp(-14*mod(t-0.22,0.85))*gt(mod(t,0.85),0.22))+0.06*sin(2*PI*110*t)*(0.6+0.4*sin(2*PI*0.15*t))"
else:
    base = "(0.045*sin(2*PI*293.7*t)+0.035*sin(2*PI*370*t)+0.035*sin(2*PI*440*t))*(0.7+0.3*sin(2*PI*0.25*t))+0.2*sin(2*PI*62*t)*exp(-10*mod(t,0.42))+0.05*sin(2*PI*1760*t)*exp(-40*mod(t+0.21,0.42))"
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-i",f"aevalsrc='{base}+{pop}+{stamp}':s=44100:d={TOTAL}",
                "-af",f"afade=t=out:st={TOTAL-0.8}:d=0.8,volume={cfg.get('muzik',0.9)}","-ac","2","-c:a","aac","-b:a","160k",f"{TMP}/m.m4a"], check=True)
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i",f"{TMP}/raw.mp4","-i",f"{TMP}/m.m4a","-c:v","libx264","-preset","veryfast","-crf","23",
                "-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","copy","-shortest","-movflags","+faststart",
                os.path.join("out", cfg["out"])], check=True)
subprocess.run(["rm", "-rf", TMP]); print("ok", cfg["out"], TOTAL)
