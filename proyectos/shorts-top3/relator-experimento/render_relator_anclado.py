# -*- coding: utf-8 -*-
# Boca anclada: cara 100% fija + cada boca alineada por su CENTRO real (no por celda global)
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

sheet = Image.open(REL/"hoja-v2-escritorio.png").convert("RGB")
Wt, Ht = sheet.size; CW, CH = Wt//3, Ht//3
cells = [sheet.crop((round(c*Wt/3), r*CH, round(c*Wt/3)+CW, r*CH+CH)) for r in range(3) for c in range(3)]

# ---- 1) alineado global por correlacion de fase -----------------------
def gray(img):
    g = np.asarray(img.convert("L"), float); g -= g.mean()
    return g*np.hanning(g.shape[0])[:,None]*np.hanning(g.shape[1])[None,:]
def shift_of(a,b):
    R=np.fft.fft2(a)*np.conj(np.fft.fft2(b)); R/=np.abs(R)+1e-8
    r=np.fft.fftshift(np.fft.ifft2(R).real); cy,cx=np.array(r.shape)//2
    py,px=np.unravel_index(np.argmax(r), r.shape); return px-cx, py-cy
bg=gray(cells[0])
g_align=[]
for c in cells:
    tx,ty=shift_of(bg,gray(c))
    if abs(tx)>60: tx=0
    if abs(ty)>60: ty=0
    g_align.append(ImageChops.offset(c,-tx,-ty))
cells=g_align
BASE=cells[0]

# ---- 2) centro real de la boca en cada celda --------------------------
def mouth_center(cell):
    arr=np.asarray(cell.convert("RGB"),float)
    y0,y1=int(CH*0.36),int(CH*0.58); x0,x1=int(CW*0.38),int(CW*0.62)
    win=arr[y0:y1,x0:x1]
    R,G,B=win[...,0],win[...,1],win[...,2]
    red=np.clip(R-(G+B)/2,0,None)                 # labios/boca rojizos
    dark=np.clip(70-win.mean(axis=2),0,None)      # cavidad oscura
    score=red+dark*0.8
    score=np.clip(score-np.percentile(score,70),0,None)
    if score.sum()<1: return (CW*0.5, CH*0.46)
    ys,xs=np.mgrid[y0:y1,x0:x1]
    return (xs*score).sum()/score.sum(), (ys*score).sum()/score.sum()

bcx,bcy=mouth_center(BASE)
# re-anclar cada celda para que su boca caiga en (bcx,bcy)
mcells=[]
for c in cells:
    cx,cy=mouth_center(c)
    mcells.append(ImageChops.offset(c, int(round(bcx-cx)), int(round(bcy-cy))))

# ---- 3) capas (mascara centrada en la boca de la base) ----------------
def feather(cx,cy,rx,ry,bl):
    m=Image.new("L",(CW,CH),0); ImageDraw.Draw(m).ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255)
    return m.filter(ImageFilter.GaussianBlur(bl))
# parpadeo: la celda ya esta alineada globalmente; los ojos estan en el MISMO eje
# vertical que la boca (cara frontal simetrica), asi que el centro es (bcx, ~0.275*CH)
cell_blink=cells[8]
ecx,ecy=bcx, CH*0.275

mouth_mask=feather(int(bcx),int(bcy),int(CW*0.165),int(CH*0.145),22)
# mascara de ojos: DOS ovalos chicos, uno por ojo, DENTRO de cada lente,
# sin tocar el marco de los anteojos (si no, se duplica el marco al parpadear)
def two_eyes(cx,cy,dx,rx,ry,bl):
    m=Image.new("L",(CW,CH),0); d=ImageDraw.Draw(m)
    d.ellipse((cx-dx-rx,cy-ry,cx-dx+rx,cy+ry),fill=255)
    d.ellipse((cx+dx-rx,cy-ry,cx+dx+rx,cy+ry),fill=255)
    return m.filter(ImageFilter.GaussianBlur(bl))
eye_mask=two_eyes(int(ecx),int(ecy)+4,int(CW*0.072),int(CW*0.050),int(CH*0.045),9)
def layer(cell,mask):
    lay=Image.new("RGBA",(CW,CH),(0,0,0,0)); rgba=cell.convert("RGBA"); rgba.putalpha(mask)
    lay.paste(rgba,(0,0),rgba); return lay
def b64(img):
    bb=io.BytesIO(); img.save(bb,"PNG"); return "data:image/png;base64,"+base64.b64encode(bb.getvalue()).decode()
mouth_layers=[b64(layer(mcells[i],mouth_mask)) for i in range(8)]   # boca anclada por centro
blink_layer=b64(layer(cell_blink,eye_mask))                         # ojos anclados
base_uri=b64(BASE)

# ---- visemas -> cur/prev/blend (fundido corto K=2) --------------------
cues=json.load(open(REL/"visemas.json"))["mouthCues"]
SH={"A":0,"B":1,"C":2,"D":3,"E":4,"F":5,"G":6,"H":7,"X":0}
def idx_at(t):
    for c in cues:
        if c["start"]<=t<c["end"]: return SH.get(c["value"],0)
    return 0
raw=[idx_at((START+f)/FPS) for f in range(COUNT)]
K=2; cur=[];prev=[];blend=[];last=raw[0];since=99
for f in range(COUNT):
    if f>0 and raw[f]!=raw[f-1]: last=raw[f-1]; since=0
    else: since+=1
    cur.append(raw[f]); prev.append(last); blend.append(min(1.0,(since+1)/K))

html="""<!doctype html><html><head><meta charset=utf-8><style>
*{margin:0;box-sizing:border-box}
body{width:906px;height:512px;overflow:hidden;background:#000;font-family:Inter,Arial,sans-serif}
#scene{position:relative;width:906px;height:512px;overflow:hidden}
#st img{position:absolute;left:0;top:0;width:906px;height:512px}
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
    <img id=base src="%BASE%"><img id=mprev src=""><img id=mcur src=""><img id=blink src="%BLINK%">
  </div>
  <div id=live><i></i>EN VIVO</div>
  <div id=lower><div id=band><span id=tag>T3</span><span id=tit>NOTICIAS</span></div>
    <div id=sub>El Top 3 del d&iacute;a &middot; mundo</div></div>
</div>
<script>
const ML=%ML%, CUR=%CUR%, PREV=%PREV%, BL=%BL%;
const mprev=document.getElementById('mprev'),mcur=document.getElementById('mcur'),blink=document.getElementById('blink');
window.setFrame=function(f){
  mprev.src=ML[PREV[f]]; mcur.src=ML[CUR[f]]; mcur.style.opacity=BL[f];
  blink.style.opacity=0;          // parpadeo desactivado (ver README)
};
window.setFrame(0);
</script></body></html>"""
html=(html.replace("%BASE%",base_uri).replace("%BLINK%",blink_layer)
      .replace("%ML%",json.dumps(mouth_layers)).replace("%CUR%",json.dumps(cur))
      .replace("%PREV%",json.dumps(prev)).replace("%BL%",json.dumps([round(x,3) for x in blend])))
(HERE/"talk4.html").write_text(html,encoding="utf-8")

print("mouth:", round(bcx,1), round(bcy,1), "| eyes:", round(ecx,1), round(ecy,1))

fd=HERE/"frames5"; fd.mkdir(exist_ok=True)
for p in fd.glob("*.png"): p.unlink()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":906,"height":512},device_scale_factor=2)
    pg.goto((HERE/"talk4.html").resolve().as_uri()); pg.wait_for_timeout(500)
    for i in range(COUNT):
        pg.evaluate(f"window.setFrame({i})"); pg.screenshot(path=str(fd/f"f{i:04d}.png"))
    b.close()
print("frames",COUNT)
out=HERE/"relator_anclado2.mp4"; dur=COUNT/FPS
r=subprocess.run([FFMPEG,"-y","-framerate",str(FPS),"-i",str(fd/"f%04d.png"),"-i",str(VOZ),
  "-t",f"{dur:.3f}","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest",str(out)],
  capture_output=True,text=True)
print("ffmpeg",r.returncode,"OUT",out)
if r.returncode: print(r.stderr[-800:])
