# -*- coding: utf-8 -*-
import sys, json, base64, subprocess, io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
PROJ = Path(r"C:\Users\marti\Desktop\saas skool git\skool-ia\proyectos\shorts-top3")
PRUEBA = PROJ / "salida" / "prueba"

FPS = 30
START = 0
COUNT = 165          # ~5.5 s
FFMPEG = r"C:\ytdlp\ffmpeg.exe"

# 1) Slice the 3x3 sheet into 9 centered square sprites ------------------
sheet = Image.open(HERE / "hoja.png").convert("RGB")
W, H = sheet.size
cw, ch = W / 3, H / 3
side = int(ch)                      # 512
sprites = []
for r in range(3):
    for c in range(3):
        x0 = int(round(c * cw)); y0 = int(round(r * ch))
        cx = x0 + cw / 2
        left = int(round(cx - side / 2))
        cell = sheet.crop((left, y0, left + side, y0 + side))
        buf = io.BytesIO(); cell.save(buf, "PNG")
        sprites.append("data:image/png;base64," + base64.b64encode(buf.getvalue()).decode())

# cell index map (row-major 0..8):
# 0 closed-neutral | 1 open-mid | 2 open
# 3 wide-ah        | 4 smile    | 5 oo
# 6 blink(eyes shut)| 7 open-wide | 8 slight-open

# 2) boca envelope slice -------------------------------------------------
T = json.load(open(PRUEBA / "tiempos.json", encoding="utf-8"))
boca = T["boca"][START:START + COUNT]

# 3) Build HTML ----------------------------------------------------------
html = """<!doctype html><html><head><meta charset=utf-8><style>
*{margin:0;box-sizing:border-box}
body{width:760px;height:820px;background:#0b0d18;overflow:hidden;font-family:Inter,Arial,sans-serif}
#wrap{position:relative;width:760px;height:820px}
#ring{position:absolute;left:140px;top:70px;width:480px;height:480px;border-radius:50%;
  overflow:hidden;border:7px solid #ffd400;box-shadow:0 18px 50px rgba(0,0,0,.55);background:#0e1430}
#face{position:absolute;left:50%;top:52%;width:150%;transform:translate(-50%,-50%)}
.chip{position:absolute;left:50%;transform:translateX(-50%);font-weight:800}
#marca{top:584px;color:#fff;font-size:40px;letter-spacing:1px}
#marca b{color:#ffd400}
#sub{top:644px;color:#aeb6d2;font-size:22px;font-weight:600}
#live{position:absolute;left:150px;top:92px;display:flex;align-items:center;gap:8px;z-index:3;
  background:#ff3b3b;padding:6px 12px;border-radius:8px;color:#fff;font-weight:800;font-size:16px}
#live i{width:9px;height:9px;border-radius:50%;background:#fff;display:inline-block}
</style></head><body><div id=wrap>
  <div id=ring><img id=face src=""></div>
  <div id=live><i></i>EN VIVO</div>
  <div class=chip id=marca>T3 <b>NOTICIAS</b></div>
  <div class=chip id=sub>El Top 3 del d&iacute;a</div>
</div>
<script>
const SPR = %SPRITES%;
const BOCA = %BOCA%;
const face = document.getElementById('face');
const ring = document.getElementById('ring');
function mouthCell(a){
  if(a < 0.08) return 0;      // cerrada
  if(a < 0.33) return 8;      // apenas abierta
  if(a < 0.66) return 1;      // media
  return 3;                   // bien abierta
}
window.setFrame = function(f){
  const a = BOCA[f] || 0;
  let cell = mouthCell(a);
  // parpadeo: ~cada 2.6 s, 3 frames
  const ph = f % 78;
  if(ph < 3) cell = 6;
  face.src = SPR[cell];
  // leve balanceo + micro-empuje al hablar
  const sway = Math.sin(f/11)*1.4;
  const push = a*6;
  ring.style.transform = 'translateY('+(sway - push*0.15)+'px) rotate('+(sway*0.15)+'deg)';
};
window.setFrame(0);
</script></body></html>"""
html = html.replace("%SPRITES%", json.dumps(sprites)).replace("%BOCA%", json.dumps(boca))
(HERE / "talk.html").write_text(html, encoding="utf-8")

# 4) Render frames -------------------------------------------------------
frames_dir = HERE / "frames_talk"
frames_dir.mkdir(exist_ok=True)
for p in frames_dir.glob("*.png"): p.unlink()

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 760, "height": 820}, device_scale_factor=1)
    pg.goto((HERE / "talk.html").resolve().as_uri())
    pg.wait_for_timeout(600)
    for i in range(COUNT):
        pg.evaluate(f"window.setFrame({i})")
        pg.screenshot(path=str(frames_dir / f"f{i:04d}.png"))
    b.close()
print("frames:", COUNT)

# 5) Assemble with audio -------------------------------------------------
out = HERE / "relator_habla.mp4"
dur = COUNT / FPS
cmd = [FFMPEG, "-y",
       "-framerate", str(FPS), "-i", str(frames_dir / "f%04d.png"),
       "-i", str(PRUEBA / "voz.wav"),
       "-t", f"{dur:.3f}",
       "-c:v", "libx264", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-shortest", str(out)]
r = subprocess.run(cmd, capture_output=True, text=True)
print("ffmpeg rc", r.returncode)
if r.returncode: print(r.stderr[-1500:])
print("OUT", out)
