# -*- coding: utf-8 -*-
import json, base64, subprocess, io
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
PROJ = Path(r"C:\Users\marti\Desktop\saas skool git\skool-ia\proyectos\shorts-top3")
PRUEBA = PROJ / "salida" / "prueba"
FFMPEG = r"C:\ytdlp\ffmpeg.exe"
FPS = 30
START, COUNT = 0, 180           # 6 s

# ---- slice the 3x3 sheet into 9 aligned cells -------------------------
sheet = Image.open(HERE / "hoja2.png").convert("RGB")
Wt, Ht = sheet.size
CW = Wt // 3            # 906
CH = Ht // 3            # 512
cells = []
for r in range(3):
    for c in range(3):
        x0 = round(c * Wt / 3); y0 = r * CH
        cells.append(sheet.crop((x0, y0, x0 + CW, y0 + CH)))
# index: 0 A-closed |1 B |2 C |3 D-wide |4 E-O |5 F-oo |6 G-FV |7 H-L |8 blink(eyes shut)

BASE = cells[0]                 # mouth closed = static scene

# ---- align every cell to the base so the face is anchored -------------
# (phase correlation on the stable face/background; only mouth/eyes differ)
def gray(img):
    g = np.asarray(img.convert("L"), dtype=np.float64)
    g -= g.mean()
    # Hann window to kill edge wrap artefacts
    wy = np.hanning(g.shape[0])[:, None]; wx = np.hanning(g.shape[1])[None, :]
    return g * wy * wx

def shift_of(base_g, cell_g):
    f0 = np.fft.fft2(base_g); f1 = np.fft.fft2(cell_g)
    R = f0 * np.conj(f1); R /= (np.abs(R) + 1e-8)
    r = np.fft.fftshift(np.fft.ifft2(R).real)
    cy, cx = np.array(r.shape) // 2
    py, px = np.unravel_index(np.argmax(r), r.shape)
    return (px - cx), (py - cy)      # (tx,ty): cell = base shifted by t

base_g = gray(BASE)
aligned = []
shifts = []
for i, cell in enumerate(cells):
    tx, ty = shift_of(base_g, gray(cell))
    # ignore absurd peaks (keep within a sane window)
    if abs(tx) > 60: tx = 0
    if abs(ty) > 60: ty = 0
    shifts.append((tx, ty))
    aligned.append(ImageChops.offset(cell, -tx, -ty))   # bring features onto base
print("shifts:", shifts)
cells = aligned

def feather(cx, cy, rx, ry, blur):
    m = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(m).ellipse((cx-rx, cy-ry, cx+rx, cy+ry), fill=255)
    return m.filter(ImageFilter.GaussianBlur(blur))

# mouth + eye regions (fractions tuned to the sheet)
mcx, mcy, mrx, mry = int(CW*0.50), int(CH*0.45), int(CW*0.20), int(CH*0.17)
ecx, ecy, erx, ery = int(CW*0.50), int(CH*0.30), int(CW*0.22), int(CH*0.11)
mouth_mask = feather(mcx, mcy, mrx, mry, 20)
eye_mask   = feather(ecx, ecy, erx, ery, 16)

def layer(src_cell, mask):
    lay = Image.new("RGBA", (CW, CH), (0,0,0,0))
    rgba = src_cell.convert("RGBA"); rgba.putalpha(mask)
    lay.paste(rgba, (0,0), rgba)
    return lay

def b64(img):
    b = io.BytesIO(); img.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

mouth_layers = [b64(layer(cells[i], mouth_mask)) for i in range(8)]
blink_layer  = b64(layer(cells[8], eye_mask))
base_uri     = b64(BASE)

# ---- Rhubarb cues -> per-frame mouth index ----------------------------
cues = json.load(open(HERE / "visemas.json"))["mouthCues"]
SHAPE = {"A":0,"B":1,"C":2,"D":3,"E":4,"F":5,"G":6,"H":7,"X":0}
def idx_at(t):
    for c in cues:
        if c["start"] <= t < c["end"]:
            return SHAPE.get(c["value"], 0)
    return 0
frames_idx = [idx_at((START+f)/FPS) for f in range(COUNT)]

# ---- HTML -------------------------------------------------------------
html = """<!doctype html><html><head><meta charset=utf-8><style>
*{margin:0;box-sizing:border-box}
body{width:906px;height:512px;overflow:hidden;background:#000;font-family:Inter,Arial,sans-serif}
#st{position:relative;width:906px;height:512px}
#st img{position:absolute;left:0;top:0;width:906px;height:512px}
#blink{opacity:0}
#live{position:absolute;left:28px;top:24px;display:flex;align-items:center;gap:8px;z-index:9;
  background:#e8242f;padding:7px 13px;border-radius:7px;color:#fff;font-weight:800;font-size:18px;letter-spacing:.5px}
#live i{width:10px;height:10px;border-radius:50%;background:#fff;display:inline-block}
#lower{position:absolute;left:0;right:0;bottom:0;z-index:8;padding:16px 28px 18px;
  background:linear-gradient(to top,rgba(5,7,16,.96),rgba(5,7,16,.0))}
#band{display:flex;align-items:center;gap:14px}
#tag{background:#ffd400;color:#111;font-weight:800;font-size:22px;padding:6px 12px;border-radius:7px}
#tit{color:#fff;font-weight:800;font-size:30px}
#sub{color:#aeb6d2;font-weight:600;font-size:18px;margin-top:4px}
</style></head><body><div id=st>
  <img id=base src="%BASE%">
  <img id=mouth src="">
  <img id=blink src="%BLINK%">
  <div id=live><i></i>EN VIVO</div>
  <div id=lower><div id=band><span id=tag>T3</span><span id=tit>NOTICIAS</span></div>
    <div id=sub>El Top 3 del d&iacute;a &middot; mundo</div></div>
</div>
<script>
const ML=%MOUTH%, FI=%FIDX%;
const mouth=document.getElementById('mouth'), blink=document.getElementById('blink');
window.setFrame=function(f){
  mouth.src = ML[FI[f]||0];
  const ph = f % 82;                 // parpadeo ~cada 2.7s
  blink.style.opacity = (ph<3)?1:0;
};
window.setFrame(0);
</script></body></html>"""
html = (html.replace("%BASE%", base_uri).replace("%BLINK%", blink_layer)
            .replace("%MOUTH%", json.dumps(mouth_layers)).replace("%FIDX%", json.dumps(frames_idx)))
(HERE / "talk2.html").write_text(html, encoding="utf-8")

# ---- render -----------------------------------------------------------
fd = HERE / "frames2"; fd.mkdir(exist_ok=True)
for p in fd.glob("*.png"): p.unlink()
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":906,"height":512}, device_scale_factor=2)
    pg.goto((HERE/"talk2.html").resolve().as_uri()); pg.wait_for_timeout(500)
    for i in range(COUNT):
        pg.evaluate(f"window.setFrame({i})")
        pg.screenshot(path=str(fd/f"f{i:04d}.png"))
    b.close()
print("frames", COUNT)

out = HERE / "relator2.mp4"
dur = COUNT/FPS
r = subprocess.run([FFMPEG,"-y","-framerate",str(FPS),"-i",str(fd/"f%04d.png"),
    "-i",str(PRUEBA/"voz.wav"),"-t",f"{dur:.3f}","-c:v","libx264","-pix_fmt","yuv420p",
    "-c:a","aac","-shortest",str(out)], capture_output=True, text=True)
print("ffmpeg", r.returncode)
if r.returncode: print(r.stderr[-1200:])
print("OUT", out)
