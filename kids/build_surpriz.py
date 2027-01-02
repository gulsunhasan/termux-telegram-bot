"""Pıtırcık ile Sürpriz Balonlar — 15 dk, yatay 1280x720, müzik + efekt, yazı az.
Sahne türleri: balon (patlar, hayvan çıkar), kutu (açılır, sürpriz çıkar), dans (Pıtırcık), baloncuk.
Her sahne ayrı render edilir (2 işçi), sonra birleştirilir. Kullanım: python3 build_surpriz.py"""
import subprocess, os, base64, json, sys, wave, random, numpy as np
from multiprocessing import Pool
W,H,FPS,SEG=1280,720,24,20.0
# Kullanım: python3 build_surpriz.py [N] [--dikey] [--seed S] [--out ad.mp4] [--tur balon,kutu,dans]
ARGS=sys.argv[1:]
def arg(k,d=None):
    return ARGS[ARGS.index(k)+1] if k in ARGS else d
DIKEY="--dikey" in ARGS
if DIKEY: W,H,SEG=720,1280,10.0
SEED=int(arg("--seed",7)); OUT=arg("--out","pitircik_surpriz_balonlar.mp4"); TUR=arg("--tur")
random.seed(SEED)
ANIM=list("🐶🐱🐰🦁🐵🐼🐸🐧🐘🦒🐢🐙🦄🐝🦋🐠🐤🐮🐷🐻🦊🐨🐯🦓🐳🦀🐞🐌🦔🐹")
GIFT=list("🍎🍌🍓🍉🍇🧁🍭🚗🚂🚀⚽🪁🎈🧸🎨🥁🍩🍒🚁⛵")
if "--tasit" in ARGS:  # Toy Cars: hayvan/hediye yerine taşıtlar
    ANIM=["🚗","🚌","🚓","🚒","🚜","🚂","✈️","🚁","🚀","⛵","🚑","🚕","🏎️","🚲","🛵","🚙"]; GIFT=ANIM[:]
COL=["#ef3b36","#ffcc00","#2f80ed","#27ae60","#ff8a00","#8e44ad","#ff6fa9","#00bcd4"]
FONT="data:font/ttf;base64,"+base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","sen-sec","fonts","Anton.ttf"),"rb").read()).decode()
def pit(s=1):
    return f"""<div class="pit" style="position:relative;width:{300*s}px;height:{320*s}px">
<div style="position:absolute;left:{135*s}px;top:0;width:{12*s}px;height:{55*s}px;background:#27ae60;border-radius:{6*s}px"></div>
<div style="position:absolute;left:{80*s}px;top:{5*s}px;width:{60*s}px;height:{34*s}px;background:#2ecc71;border-radius:50% 0;transform:rotate(-15deg)"></div>
<div style="position:absolute;left:{142*s}px;top:{5*s}px;width:{60*s}px;height:{34*s}px;background:#2ecc71;border-radius:0 50%;transform:rotate(15deg)"></div>
<div style="position:absolute;left:0;top:{45*s}px;width:{300*s}px;height:{275*s}px;border-radius:50% 50% 46% 46%;background:radial-gradient(circle at 35% 28%,#ffc9a3,#ff8a5c 45%,#ff6b6b)">
<div class="eye" style="position:absolute;left:{62*s}px;top:{95*s}px;width:{58*s}px;height:{70*s}px;border-radius:50%;background:#fff"><div style="margin:{18*s}px 0 0 {18*s}px;width:{32*s}px;height:{40*s}px;border-radius:50%;background:#222"></div></div>
<div class="eye" style="position:absolute;left:{180*s}px;top:{95*s}px;width:{58*s}px;height:{70*s}px;border-radius:50%;background:#fff"><div style="margin:{18*s}px 0 0 {10*s}px;width:{32*s}px;height:{40*s}px;border-radius:50%;background:#222"></div></div>
<div style="position:absolute;left:{110*s}px;top:{178*s}px;width:{80*s}px;height:{42*s}px;background:#c0392b;border-radius:0 0 {50*s}px {50*s}px"></div>
<div style="position:absolute;left:{28*s}px;top:{168*s}px;width:{46*s}px;height:{26*s}px;border-radius:50%;background:#ffb3b3"></div>
<div style="position:absolute;left:{226*s}px;top:{168*s}px;width:{46*s}px;height:{26*s}px;border-radius:50%;background:#ffb3b3"></div></div></div>"""
def confetti(t0,n=40):
    return "".join(f'<i style="position:absolute;left:{W/2}px;top:{H/2}px;width:{random.randint(10,22)}px;height:{random.randint(10,22)}px;background:{random.choice(COL)};border-radius:{random.choice(["50%","3px"])};--x:{random.randint(-620,620)}px;--y:{random.randint(-400,380)}px;animation:conf 1.8s cubic-bezier(.1,.7,.3,1) {t0}s both"></i>' for _ in range(n))
def scenery(sky1,sky2,hill1,hill2,night=False):
    """Zengin arka plan: gökyüzü, güneş, kayan bulutlar, iki kat tepe, ağaçlar, çiçekler."""
    r=random.Random(len(sky1)+len(hill1))
    sun='' if night else f'<div style="position:absolute;right:{W*.08}px;top:{H*.07}px;width:{H*.17}px;height:{H*.17}px;border-radius:50%;background:radial-gradient(circle,#fff7b0,#ffd54f);box-shadow:0 0 60px 20px #ffe08299;animation:tw 4s ease-in-out infinite"></div>'
    cl=''.join(f'<div style="position:absolute;top:{H*r.uniform(.05,.3)}px;left:0;width:{(w:=r.randint(160,280))}px;height:{w*.38}px;border-radius:999px;background:#fff;opacity:.92;box-shadow:{w*.25}px {-w*.12}px 0 {-w*.05}px #fff,{-w*.2}px {-w*.06}px 0 {-w*.09}px #fff;animation:cloudx {r.randint(30,55)}s linear {-r.uniform(0,40):.1f}s infinite"></div>' for _ in range(4))
    trees=''.join(f'<div style="position:absolute;left:{x}px;bottom:{H*.2}px"><div style="width:{(t:=r.randint(60,100))}px;height:{t}px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#8bdc6b,#3fa34d);"></div><div style="margin:-6px auto 0;width:14px;height:{t*.45}px;background:#8d5a3b;border-radius:4px"></div></div>' for x in [r.randint(10,int(W*.15)),r.randint(int(W*.8),W-90)])
    fl=''.join(f'<div style="position:absolute;left:{r.randint(0,W-30)}px;bottom:{r.randint(8,int(H*.12))}px;font-size:{r.randint(26,40)}px;animation:sway {r.uniform(2,4):.1f}s ease-in-out infinite">{r.choice("🌼🌸🌷🍄")}</div>' for _ in range(9))
    return f'background:linear-gradient({sky1},{sky2})">{sun}{cl}<div style="position:absolute;left:-10%;right:-10%;bottom:0;height:{H*.32}px;background:{hill1};border-radius:50% 50% 0 0/100% 100% 0 0"></div>{trees}<div style="position:absolute;left:-20%;right:-20%;bottom:-{H*.04}px;height:{H*.2}px;background:{hill2};border-radius:50% 50% 0 0/100% 100% 0 0"></div>{fl}'
def bg(c1,c2): return f"background:radial-gradient(circle at 50% 55%,{c1},{c2})"
def scene_balon(items):  # 4 balon, her 5 sn: şişer, sallanır, patlar, hayvan zıplar
    h=""
    for k,e in enumerate(items[:int(SEG//5)]):
        t=k*5; c=random.choice(COL)
        h+=f"""<div style="position:absolute;left:{W/2-150}px;top:{H/2-250}px;width:300px;height:370px;border-radius:50% 50% 47% 47%;background:radial-gradient(circle at 35% 30%,#fffa,{c} 42%);transform-origin:50% 100%;animation:inflate 1.6s cubic-bezier(.3,1.5,.5,1) {t}s both, wob .5s ease-in-out {t+1.6}s 3, burst .25s ease-in {t+3.0}s forwards"><b style="position:absolute;width:100%;text-align:center;top:110px;font:150px A;color:#fff8">?</b></div>
<div style="position:absolute;left:{W/2-160}px;top:{H/2-190}px;font-size:300px;line-height:1;animation:popin .6s cubic-bezier(.3,1.7,.5,1) {t+3.1}s both, bounce .5s ease-in-out {t+3.7}s 2, out .3s ease-in {t+4.75}s forwards">{e}</div>{confetti(t+3.05)}"""
    return scenery("#7fd3ff","#d8f3ff","#7ccf6a","#5cb85c")+h
def scene_kutu(items):
    h=""
    for k,e in enumerate(items[:int(SEG//5)]):
        t=k*5; c=random.choice(COL); c2=random.choice([x for x in COL if x!=c])
        h+=f"""<div style="position:absolute;left:{W/2-170}px;top:{H/2-60}px;width:340px;height:260px;animation:popin .5s cubic-bezier(.3,1.6,.5,1) {t}s both, shake .12s linear {t+.9}s 14, out .3s {t+4.7}s forwards">
<div style="position:absolute;inset:0;background:{c};border-radius:16px"></div><div style="position:absolute;left:145px;top:0;width:50px;height:100%;background:{c2}"></div>
<div style="position:absolute;left:-20px;top:-70px;width:380px;height:80px;background:{c};border-radius:14px;animation:lid .5s cubic-bezier(.3,1.6,.5,1) {t+2.6}s both"><div style="position:absolute;left:165px;width:50px;height:100%;background:{c2}"></div></div></div>
<div style="position:absolute;left:{W/2-140}px;top:{H/2-210}px;font-size:260px;line-height:1;animation:jump .8s cubic-bezier(.3,1.7,.5,1) {t+2.8}s both, bounce .5s ease-in-out {t+3.6}s 2, out .3s {t+4.7}s forwards">{e}</div>{confetti(t+2.8,30)}"""
    return scenery("#ffb6d9","#ffe8f3","#9be08a","#6cc36a")+h
CNAME={"#ef3b36":"RED","#ffcc00":"YELLOW","#2f80ed":"BLUE","#27ae60":"GREEN","#ff8a00":"ORANGE","#8e44ad":"PURPLE","#ff6fa9":"PINK","#00bcd4":"CYAN"}
def scene_yumurta(items):
    h=""
    for k,e in enumerate(items[:int(SEG//5)]):
        t=k*5; c=random.choice(COL); nm=CNAME[c]
        half=lambda side,rot: f'<div style="position:absolute;left:0;top:0;width:260px;height:340px;clip-path:{"polygon(0 0,100% 0,100% 45%,80% 55%,60% 45%,40% 55%,20% 45%,0 55%)" if side=="ust" else "polygon(0 55%,20% 45%,40% 55%,60% 45%,80% 55%,100% 45%,100% 100%,0 100%)"};border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:radial-gradient(circle at 35% 28%,#fffc,{c} 45%);animation:{"eggtop" if side=="ust" else "eggbot"} .6s cubic-bezier(.3,1.4,.5,1) {t+2.6}s both, out .4s {t+4.6}s forwards"><div style="position:absolute;inset:0;background:repeating-radial-gradient(circle at 50% 70%,#fff3 0 12px,#fff0 12px 30px)"></div></div>'
        h+=f"""<div style="position:absolute;left:{W/2-130}px;top:{H/2-200}px;width:260px;height:340px;animation:popin .5s cubic-bezier(.3,1.6,.5,1) {t}s both, shake .1s linear {t+1.2}s 12">{half("alt",0)}{half("ust",0)}</div>
<div style="position:absolute;left:{W/2-140}px;top:{H/2-230}px;font-size:250px;line-height:1;animation:jump .7s cubic-bezier(.3,1.7,.5,1) {t+2.7}s both, bounce .5s ease-in-out {t+3.4}s 2, out .3s {t+4.7}s forwards">{e}</div>
<div style="position:absolute;width:100%;top:{H/2+150}px;text-align:center;font:110px A;color:{c};-webkit-text-stroke:8px #fff;paint-order:stroke fill;animation:popin .4s cubic-bezier(.3,1.6,.5,1) {t+3.0}s both, out .3s {t+4.7}s forwards">{nm}</div>{confetti(t+2.65,30)}"""
    return scenery("#a0e4ff","#fff4d6","#b5e48c","#76c893")+h
def scene_dans(_):
    lights="".join(f'<div style="position:absolute;left:{x}px;top:-100px;width:200px;height:900px;background:linear-gradient({c}66,transparent);transform-origin:50% 0;animation:sweep {1.6+i*.3}s ease-in-out {i*.2}s infinite alternate"></div>' for i,(x,c) in enumerate(zip(range(80,1280,240),COL)))
    notes="".join(f'<div style="position:absolute;left:{random.randint(60,1180)}px;top:{H}px;font-size:{random.randint(50,90)}px;animation:rise {random.uniform(4,7):.1f}s linear {random.uniform(0,18):.1f}s both">{random.choice("🎵🎶⭐💖")}</div>' for _ in range(22))
    return 'background:linear-gradient(#2b1055,#7597de)">'+lights+notes+f'<div style="position:absolute;left:{W/2-150}px;top:{H-450}px;animation:dance .45s ease-in-out infinite alternate, sidestep 3.6s ease-in-out infinite">{pit(1)}</div><div class="ground" style="background:#4a2c82;height:90px"></div>'
def scene_baloncuk(_):
    b="".join(f'<div style="position:absolute;left:{random.randint(20,1200)}px;top:{H+40}px;width:{(r:=random.randint(50,150))}px;height:{r}px;border-radius:50%;background:radial-gradient(circle at 30% 30%,#fff,#fff0 35%),radial-gradient(circle,#fff0 60%,{random.choice(COL)}aa);animation:rise {random.uniform(5,9):.1f}s linear {random.uniform(0,15):.1f}s both"></div>' for _ in range(55))
    return bg("#e0fff4","#9be7ff")+'">'+b+f'<div style="position:absolute;left:60px;bottom:30px;animation:dance .6s ease-in-out infinite alternate">{pit(.7)}</div>'
CSS=f"""@font-face{{font-family:A;src:url({FONT})}}*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden}}
#s{{position:absolute;inset:0;overflow:hidden}}.ground{{position:absolute;left:0;right:0;bottom:0;height:110px;background:#ffb74d;border-radius:50% 50% 0 0/30px 30px 0 0}}
@keyframes inflate{{from{{transform:scale(0)}}to{{transform:scale(1)}}}}@keyframes wob{{0%,100%{{rotate:-6deg;scale:1}}50%{{rotate:6deg;scale:1.06}}}}
@keyframes burst{{to{{transform:scale(1.5);opacity:0}}}}@keyframes popin{{from{{transform:scale(0) rotate(-20deg);opacity:0}}to{{transform:scale(1);opacity:1}}}}
@keyframes bounce{{0%,100%{{translate:0 0}}50%{{translate:0 -60px}}}}@keyframes out{{to{{opacity:0;transform:scale(.5)}}}}
@keyframes conf{{0%{{transform:translate(0,0) rotate(0);opacity:0}}3%{{opacity:1}}100%{{transform:translate(var(--x),var(--y)) rotate(720deg);opacity:0}}}}
@keyframes shake{{0%,100%{{rotate:0}}25%{{rotate:-5deg}}75%{{rotate:5deg}}}}@keyframes lid{{to{{transform:translate(160px,-160px) rotate(35deg)}}}}
@keyframes jump{{from{{transform:translateY(250px) scale(.2);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes eggtop{{to{{transform:translate(-40px,-170px) rotate(-30deg)}}}}@keyframes eggbot{{to{{transform:translateY(40px)}}}}@keyframes cloudx{{from{{transform:translateX(-320px)}}to{{transform:translateX({W+40}px)}}}}@keyframes tw{{0%,100%{{opacity:.85;transform:scale(.97)}}50%{{opacity:1;transform:scale(1.05)}}}}@keyframes sway{{0%,100%{{rotate:-8deg}}50%{{rotate:8deg}}}}@keyframes sweep{{from{{rotate:-25deg}}to{{rotate:25deg}}}}@keyframes rise{{from{{transform:translateY(0)}}to{{transform:translateY(-{H+260}px)}}}}
@keyframes dance{{from{{transform:translateY(0) scale(1.05,.95)}}to{{transform:translateY(-50px) scale(.95,1.05)}}}}@keyframes sidestep{{0%,100%{{translate:-{min(220,W/2-170)}px 0}}50%{{translate:{min(220,W/2-170)}px 0}}}}"""
def build_plan():
    a=ANIM[:]; g=GIFT[:]; random.shuffle(a); random.shuffle(g); plan=[]
    order=TUR.split(",") if TUR else ["balon","kutu","balon","dans","kutu","balon","baloncuk"]
    for i in range(int(ARGS[0]) if ARGS and ARGS[0].isdigit() else 45):
        t=order[i%len(order)]
        if t in("balon","yumurta"):
            if len(a)<4: a=ANIM[:]; random.shuffle(a)
            it=[a.pop() for _ in range(4)]
        elif t=="kutu":
            if len(g)<4: g=GIFT[:]; random.shuffle(g)
            it=[g.pop() for _ in range(4)]
        else: it=[]
        plan.append((i,t,it))
    return plan
def render(job):
    i,t,it=job; out=f"seg/{'d' if DIKEY else ''}{SEED}_{i:02d}.mp4"
    if os.path.exists(out): return out
    random.seed(100+i)
    body={"balon":scene_balon,"kutu":scene_kutu,"dans":scene_dans,"baloncuk":scene_baloncuk,"yumurta":scene_yumurta}[t](it)
    html=f'<html><head><style>{CSS}</style></head><body><div id="s" style="{body}</div></body></html>'
    from playwright.sync_api import sync_playwright
    d=f"fr{i}"; os.makedirs(d,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":W,"height":H}); pg.set_content(html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
        for k in range(int(SEG*FPS)):
            pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={k*1000/FPS}}})")
            pg.screenshot(path=f"{d}/{k:04d}.jpg",type="jpeg",quality=85)
        b.close()
    subprocess.run(["ffmpeg","-loglevel","error","-y","-framerate",str(FPS),"-i",f"{d}/%04d.jpg","-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p",out],check=True)
    subprocess.run(["rm","-rf",d]); print("seg",i,t,flush=True); return out
MELODI=arg("--melodi")  # örn twinkle,mary,oldmac — verilirse sahne başına sırayla telifsiz melodi
def music(plan):
    sr=44100; T=SEG*len(plan); a=np.zeros(int(T*sr)+sr)
    def tone(st,dur,f,amp,dec=6,harm=.3):
        i=int(st*sr); n=min(int(dur*sr),len(a)-i)
        if n<=0: return
        tt=np.arange(n)/sr; a[i:i+n]+=amp*(np.sin(2*np.pi*f*tt)+harm*np.sin(2*np.pi*2*f*tt))*np.exp(-dec*tt)
    def pop(st):
        i=int(st*sr); n=int(.15*sr); tt=np.arange(n)/sr
        a[i:i+n]+=.5*np.random.uniform(-1,1,n)*np.exp(-40*tt); tone(st+.02,.3,1200,.2,12)
    def boing(st):
        i=int(st*sr); n=int(.5*sr); tt=np.arange(n)/sr
        a[i:i+n]+=.25*np.sin(2*np.pi*(180+120*np.sin(2*np.pi*6*tt))*tt)*np.exp(-5*tt)
    def tada(st):
        for k,f in enumerate([523.25,659.25,783.99,1046.5]): tone(st+k*.08,.6,f,.15,5)
    tunes=[[0,4,7,4,9,7,4,2,0,4,7,12,9,7,4,7],[7,9,7,4,0,2,4,7,9,12,9,7,4,2,0,2],[0,0,7,7,9,9,7,-1,5,5,4,4,2,2,0,-1],[12,11,9,7,9,7,4,2,4,7,9,7,4,2,0,0]]
    chords=[0,5,7,0,9,5,7,0]
    for si,(i,t,it) in enumerate(plan):
        s0=si*SEG
        if MELODI:
            import melodiler; melodiler.render(a,sr,MELODI.split(',')[si%len(MELODI.split(','))],s0,s0+SEG,bpm=104,key=[0,2,-3,5][si//7%4])
        if t=="yumurta":
            for q in range(int(SEG//5)): boing(s0+q*5+1.2); pop(s0+q*5+2.6); tada(s0+q*5+2.9)
        if MELODI: continue
        bpm={"dans":128,"baloncuk":96}.get(t,112); beat=60/bpm/2; mel=tunes[si%4]; key=[0,2,-3,5][si//7%4]
        k=0; s=s0
        while s<s0+SEG-.3:
            m=mel[k%16]
            if m>=0: tone(s,beat*1.8,523.25*2**((m+key)/12),.13 if t!="dans" else .11)
            if k%4==0: tone(s,beat*3.6,130.81*2**((chords[(k//4)%8]+key)/12),.22,3,.1)
            if t=="dans" and k%2==0: 
                i2=int(s*sr); n=int(.08*sr); a[i2:i2+n]+=.18*np.random.uniform(-1,1,n)*np.exp(-60*np.arange(n)/sr)
            s+=beat; k+=1
        if t=="balon":
            for q in range(int(SEG//5)): boing(s0+q*5+1.7); pop(s0+q*5+3.0); tada(s0+q*5+3.15)
        if t=="kutu":
            for q in range(int(SEG//5)): boing(s0+q*5+.95); pop(s0+q*5+2.6); tada(s0+q*5+2.85)
    a=a[:int(T*sr)]; a=a/np.max(np.abs(a))*.75; a*=np.clip((T-np.arange(len(a))/sr)/2,0,1)
    with wave.open("m.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
if __name__=="__main__":
    plan=build_plan(); os.makedirs("seg",exist_ok=True)
    n=int(ARGS[0]) if ARGS and ARGS[0].isdigit() else len(plan); plan=plan[:n]
    json.dump(plan,open("plan.json","w"),ensure_ascii=False)
    with Pool(2) as p: segs=p.map(render,plan)
    open("list.txt","w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.run(["ffmpeg","-loglevel","error","-y","-f","concat","-safe","0","-i","list.txt","-c","copy","raw.mp4"],check=True)
    music(plan)
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i","raw.mp4","-i","m.wav","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT],check=True)
    print("ok",SEG*len(plan))
