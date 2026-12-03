# -*- coding: utf-8 -*-
# Camino 3: suavizar el relator -> fundir bocas (crossfade) + respiracion + parpadeo eased
import json, base64, subprocess, io, math
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
REL  = Path(r"C:\Users\marti\Desktop\saas skool git\skool-ia\proyectos\shorts-top3\relator-experimento")
VOZ  = Path(r"C:\Users\marti\Desktop\saas skool git\skool-ia\proyectos\shorts-top3\salida\prueba\voz.wav")
FFMPEG = r"C:\ytdlp\ffmpeg.exe"
FPS, START, COUNT = 30, 0, 180

# ---- slice sheet ------------------------------------------------------
sheet = Image.open(REL/"hoja-v2-escritorio.png").convert("RGB")
Wt, Ht = sheet.size; CW, CH = Wt//3, Ht//3
cells = [sheet.crop((round(c*Wt/3), r*CH, round(c*Wt/3)+CW, r*CH+CH)) for r in range(3) for c in range(3)]
BASE = cells[0]

# ---- align cells to base (phase correlation) --------------------------
def gray(img):
    g = np.asarray(img.convert("L"), float); g -= g.mean()
    return g*np.hanning(g.shape[0])[:,None]*np.hanning(g.shape[1])[None,:]
def shift_of(a,b):
    R=np.fft.fft2(a)*np.conj(np.fft.fft2(b)); R/=np.abs(R)+1e-8
    r=np.fft.fftshift(np.fft.ifft2(R).real); cy,cx=np.array(r.shape)//2
    py,px=np.unravel_index(np.argmax(r), r.shape); return px-cx, py-cy
bg=gray(BASE)
cells=[ImageChops.offset(c, *(lambda t:( -t[0], -t[1]))([ (0 if abs(v)>60 else v) for v in shift_of(bg,gray(c))])) for c in cells]

# ---- feathered layers -------------------------------------------------
def feather(cx,cy,rx,ry,bl):
    m=Image.new("L",(CW,CH),0); ImageDraw.Draw(m).ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255)
    return m.filter(ImageFilter.GaussianBlur(bl))
mouth_mask=feather(int(CW*.50),int(CH*.45),int(CW*.20),int(CH*.17),20)
eye_mask  =feather(int(CW*.50),int(CH*.30),int(CW*.22),int(CH*.11),16)
def layer(cell,mask):
    lay=Image.new("RGBA",(CW,CH),(0,0,0,0)); rgba=cell.convert("RGBA"); rgba.putalpha(mask)
    lay.paste(rgba,(0,0),rgba); return lay
def b64(img):
    b=io.BytesIO(); img.save(b,"PNG"); return "data:image/png;base64,"+base64.b64encode(b.getvalue()).decode()
mouth_layers=[b64(layer(cells[i],mouth_mask)) for i in range(8)]
blink_layer=b64(layer(cells[8],eye_mask)); base_uri=b64(BASE)

# ---- visemes -> per-frame cur/prev/blend ------------------------------
cues=json.load(open(REL/"visemas.json"))["mouthCues"]
SH={"A":0,"B":1,"C":2,"D":3,"E":4,"F":5,"G":6,"H":7,"X":0}
def idx_at(t):
    for c in cues:
        if c["start"]<=t<c["end"]: return SH.get(c["value"],0)
    return 0
raw=[idx_at((START+f)/FPS) for f in range(COUNT)]
K=3                                   # frames de fundido
cur,prev,blend=[],[],[]
last=raw[0]; since=99
for f in range(COUNT):
    v=raw[f]
    if f>0 and raw[f]!=raw[f-1]: last=raw[f-1]; since=0
    else: since+=1
    cur.append(v); prev.append(last); blend.append(min(1.0,(since+1)/K))

html="""<!doctype html><html><head><meta charset=utf-8><style>
*{margin:0;box-sizing:border-box}
body{width:906px;height:512px;overflow:hidden;background:#000;font-family:Inter,Arial,sans-serif}
#scene{position:relative;width:906px;height:512px;overflow:hidden}
#st{position:absolute;inset:0;transform-origin:50% 62%}
#st img{position:absolute;left:0;top:0;width:906px;height:512px}
#mprev,#mcur{will-change:opacity}
#blink{opacity:0}
#live{position:absolute;left:28px;top:24px;display:flex;align-items:center;gap:8px;z-index:9;
  background:#e8242f;padding:7px 13px;border-radius:7px;color:#fff;font-weight:800;font-size:18px;letter-spacing:.5px}
#live i{width:10px;height:10px;border-radius:50%;background:#fff;display:inline-block}
#lower{position:absolute;left:0;right:0;bottom:0;z-index:8;padding:16px 28px 18px;
  background:linear-gradient(to top,rgba(5,7,16,.96),rgba(5,7,16,0))}
#band{display:flex;align-items:center;gap:14px}
#tag{background:#ffd400;color:#111;font-weight:800;font-size:22px;padding:6px 12px;border-radius:7px}
#tit{color:#fff;font-weight:800;font-size:30px}
#sub{color:#aeb6d2;font-weight:600;font-size:18px;margin-top:4px}
</style></head><body><div id=scene>
  <div id=st>
    <img id=base src="%BASE%">
    <img id=mprev src=""><img id=mcur src="">
    <img id=blink src="%BLINK%">
  </div>
  <div id=live><i></i>EN VIVO</div>
  <div id=lower><div id=band><span id=tag>T3</span><span id=tit>NOTICIAS</span></div>
    <div id=sub>El Top 3 del d&iacute;a &middot; mundo</div></div>
</div>
<script>
const ML=%ML%, CUR=%CUR%, PREV=%PREV%, BL=%BL%;
const st=document.getElementById('st'),mprev=document.getElementById('mprev'),
      mcur=document.getElementById('mcur'),blink=document.getElementById('blink');
function easeBlink(f){            // parpadeo suave cada ~2.7s, dura 7 frames
  const W=7, ph=f%82;
  return ph<W ? Math.sin(Math.PI*ph/W) : 0;
}
window.setFrame=function(f){
  mprev.src=ML[PREV[f]]; mcur.src=ML[CUR[f]]; mcur.style.opacity=BL[f];
  blink.style.opacity=easeBlink(f);
  const br=1+0.006*Math.sin(2*Math.PI*f/120);      // respiracion (escala)
  const sway=0.8*Math.sin(2*Math.PI*f/190);         // balanceo lento
  const by=1.6*Math.sin(2*Math.PI*f/150);
  st.style.transform='translateY('+by+'px) scale('+br+') rotate('+sway*0.12+'deg)';
};
window.setFrame(0);
</script></body></html>"""
html=(html.replace("%BASE%",base_uri).replace("%BLINK%",blink_layer)
      .replace("%ML%",json.dumps(mouth_layers)).replace("%CUR%",json.dumps(cur))
      .replace("%PREV%",json.dumps(prev)).replace("%BL%",json.dumps([round(x,3) for x in blend])))
(HERE/"talk3.html").write_text(html,encoding="utf-8")

# ---- render -----------------------------------------------------------
fd=HERE/"frames3"; fd.mkdir(exist_ok=True)
for p in fd.glob("*.png"): p.unlink()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":906,"height":512},device_scale_factor=2)
    pg.goto((HERE/"talk3.html").resolve().as_uri()); pg.wait_for_timeout(500)
    for i in range(COUNT):
        pg.evaluate(f"window.setFrame({i})"); pg.screenshot(path=str(fd/f"f{i:04d}.png"))
    b.close()
print("frames",COUNT)
out=HERE/"relator_suave.mp4"; dur=COUNT/FPS
r=subprocess.run([FFMPEG,"-y","-framerate",str(FPS),"-i",str(fd/"f%04d.png"),"-i",str(VOZ),
  "-t",f"{dur:.3f}","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest",str(out)],
  capture_output=True,text=True)
print("ffmpeg",r.returncode); print("OUT",out)
if r.returncode: print(r.stderr[-800:])
