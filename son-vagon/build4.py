"""Son Vagon #3 — sessiz POV (ekran yazısı + sentetik ses). Çalıştır: python3 build2.py"""
import json, subprocess, os
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
os.environ["EP"] = "4"
FPS = 30
# (ad, sahne, süre, büyük yazı, alt yazı, rozet, kırmızı, top, zoom)
S = [
 ("f01","peron_yolcu",2.6,"TRENDEN<br>İNDİN.","Peron buz gibi.","SON DURAK",True,None,"in"),
 ("f02","peron_yolcu",4.3,"SENİN<br>YÜZÜN.","Yolcu döndü… ve senin yüzünle gülümsedi.","SON DURAK",False,1150,"in"),
 ("f03","durak",2.4,"BİNME.","“Bir saat sonra bu trene binme.”","SON DURAK",True,None,"in"),
 ("f04","vagon_kirmizi",2.5,"SON<br>VAGON.","“Orada biri seni bekliyor.”","SON DURAK",True,None,"in"),
 ("f05","ekran",2.6,"23:59","Saatine baktı.","SON METRO",True,300,"in"),
 ("f06","kabin_kirmizi",1.3,"KARANLIK.","Işıklar söndü.","",True,None,"out"),
 ("f07","durak",3.5,"PERON<br>BOMBOŞ.","Elinde onun telsizi var.","SON DURAK",False,None,"in"),
 ("f08","telsiz_kirmizi",2.4,"“NEREDE-<br>SİN?”","Telsiz cızırdadı.","SON DURAK",True,None,"in"),
 ("f09","secim3",2.9,"A: CEVAP<br>VER","Telsize konuş.","SEN SEÇ",True,360,"left"),
 ("f10","secim3",1.9,"B: RAYLARA<br>AT","Telsizden kurtul.","SEN SEÇ",True,360,"right"),
 ("f11","secim3",3.12,"A MI, B Mİ?<br><span style='font-size:72px'>YORUMLARA YAZ</span>","En çok oy alan seçim 5. bölümde.","SEN SEÇ",True,360,"out"),
]
TOTAL = round(sum(x[2] for x in S), 2)
jobs = [dict(name=n, scene=sc, big=b, sub=sb, badge=bd, red=r, top=tp) for n, sc, d, b, sb, bd, r, tp, z in S]
json.dump(jobs, open("shots4.json", "w"))
subprocess.run(["python3", "render.py", "shots4.json", "shots4"], check=True)

clips = []
for n, sc, dur, b, sb, bd, r, tp, z in S:
    fr = round(dur * FPS)
    if z == "in": zx, zy, zz = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)", f"1+0.08*on/{fr}"
    elif z == "out": zx, zy, zz = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)", f"1.08-0.08*on/{fr}"
    elif z == "left": zx, zy, zz = "iw*0.30-(iw/zoom/2)", "ih*0.5-(ih/zoom/2)", f"1.0+0.06*on/{fr}"
    else: zx, zy, zz = "iw*0.70-(iw/zoom/2)", "ih*0.5-(ih/zoom/2)", f"1.0+0.06*on/{fr}"
    vf = f"scale=2160:3840,zoompan=z='{zz}':x='max(0,min(iw-iw/zoom,{zx}))':y='max(0,min(ih-ih/zoom,{zy}))':d={fr}:s=1080x1920:fps={FPS}"
    if r: vf += ",eq=brightness='0.06*sin(2*PI*t*1.6)'"
    if n == "f01": vf += ",fade=t=in:st=0:d=0.15:color=white"
    vf += ",format=yuv420p"
    out = f"clip4_{n}.mp4"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-loop", "1", "-i", f"shots4/{n}.png", "-vf", vf,
                    "-frames:v", str(fr), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", out], check=True)
    clips.append(out)
open("list4.txt", "w").write("".join(f"file '{c}'\n" for c in clips))
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list4.txt", "-c", "copy", "video4_raw.mp4"], check=True)

# zaman çizelgesi
t = 0; T = {}
for x in S: T[x[0]] = (t, t + x[2]); t += x[2]
tel0, tel1 = T["f08"][0], T["f08"][1]
k0, k1 = T["f02"]
al0 = T["f09"][0]
# sentetik ses: drone + kabin açılış vurgusu + telsiz paraziti + vuruşlar + alarm (telifsiz)
music = (f"aevalsrc='(0.07*sin(2*PI*220*t)+0.05*sin(2*PI*261.6*t)+0.05*sin(2*PI*329.6*t)+0.03*sin(2*PI*440*t))*(0.6+0.4*sin(2*PI*0.25*t))+0.12*sin(2*PI*110*t)"
         f"+if(lt(t,0.9),0.35*sin(2*PI*(90-60*t)*t)*exp(-3*t),0)"
         f"+if(between(t,{k0},{k1}),0.6*sin(2*PI*180*t)*exp(-18*mod(t-{k0},0.88))*lt(mod(t-{k0},0.88),0.5),0)"
         f"+if(between(t,{al0},{TOTAL-1}),0.08*sin(2*PI*880*t)*lt(mod(t,0.8),0.18),0)':s=44100:d={TOTAL}")
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i", music,
                "-f", "lavfi", "-i", f"anoisesrc=c=brown:a=0.35:d={TOTAL}",
                "-f", "lavfi", "-i", f"anoisesrc=c=white:a=0.25:d={TOTAL}",
                "-filter_complex",
                f"[1]lowpass=f=180,volume=0.6[n];"
                f"[2]bandpass=f=1800:width_type=h:w=1400,volume='if(between(t,{tel0},{tel1}),0.5*(0.6+0.4*sin(2*PI*7*t)),0)':eval=frame[st];"
                f"[0][n][st]amix=inputs=3:normalize=0,afade=t=in:d=0.2,afade=t=out:st={TOTAL-1.5}:d=1.5,volume=0.45[a]",
                "-map", "[a]", "-ac", "2", "-c:a", "aac", "-b:a", "160k", "music4.m4a"], check=True)
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", "video4_raw.mp4", "-i", "music4.m4a",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p",
                "-c:a", "copy", "-shortest", "-movflags", "+faststart", "son_vagon_4_fon.mp4"], check=True)
print("ok", TOTAL)
