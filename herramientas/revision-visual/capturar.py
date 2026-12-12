"""Captura lo que el director de arte necesita para juzgar un diseño: pantallas, movimiento y métricas.

Uso:
  python capturar.py <nueva> [--anterior <url o archivo>] --salida carpeta
  <nueva> puede ser una URL, un .html local o un video (.mp4/.mov/.webm).

Salida en la carpeta:
  movil.jpg        hoja con la página en celular, pantalla por pantalla (390x844)
  escritorio.jpg   hoja con la página en escritorio (1366x860)
  movimiento.jpg   cuadros de la entrada (0, 0.25, 0.6, 1.2, 2 s) y de una sección al hacer scroll
  metricas.json    errores de consola, LCP, CLS, desborde horizontal, botones chicos, imágenes sin alt, texto chico, peso
  (con --anterior, lo mismo con prefijo "anterior_")
  video.jpg        si es un video: un cuadro por segundo
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

IPHONE = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148"
VIDEO = (".mp4", ".mov", ".webm", ".m4v")

MEDIR = """() => {
  const r = {};
  r.desborde_horizontal = document.documentElement.scrollWidth > innerWidth + 2;
  const clic = [...document.querySelectorAll('a,button,input,select,textarea,label[for]')].filter(e => {
    const b = e.getBoundingClientRect(); return b.width > 0 && b.height > 0 && (b.width < 44 || b.height < 44) && getComputedStyle(e).display !== 'inline';
  });
  r.botones_chicos = clic.length; r.ejemplos_botones_chicos = clic.slice(0, 5).map(e => (e.innerText || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 40));
  r.imagenes_sin_alt = [...document.images].filter(i => !i.hasAttribute('alt')).length;
  const textos = [...document.querySelectorAll('p,li,span,a,small,label')].filter(e => e.childElementCount === 0 && e.innerText.trim().length > 3);
  r.textos_menores_14px = textos.filter(e => parseFloat(getComputedStyle(e).fontSize) < 14).length;
  r.h1 = [...document.querySelectorAll('h1')].map(h => h.innerText.trim().slice(0, 80));
  r.titulo = document.title;
  r.noindex = !!document.querySelector('meta[name=robots][content*=noindex]');
  r.peso_kb = Math.round(performance.getEntriesByType('resource').reduce((a, e) => a + (e.transferSize || 0), 0) / 1024);
  r.pedidos = performance.getEntriesByType('resource').length;
  return r;
}"""

VITALES = """() => new Promise(ok => {
  let lcp = 0, cls = 0;
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) lcp = e.startTime; }).observe({type: 'largest-contentful-paint', buffered: true}); } catch (e) {}
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) cls += e.value; }).observe({type: 'layout-shift', buffered: true}); } catch (e) {}
  setTimeout(() => ok({lcp_ms: Math.round(lcp), cls: Math.round(cls * 1000) / 1000}), 1200);
})"""

def hoja(imagenes, destino, columnas, ancho_final):
    """Une capturas en una grilla con ffmpeg (sin librerías de imágenes)."""
    if not imagenes:
        return
    filas = [imagenes[i:i + columnas] for i in range(0, len(imagenes), columnas)]
    with tempfile.TemporaryDirectory() as tmp:
        tiras = []
        for k, fila in enumerate(filas):
            while len(fila) < columnas:
                fila = fila + [fila[-1]]
            t = Path(tmp) / f"f{k}.png"
            entradas = sum((["-i", str(x)] for x in fila), [])
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", *entradas, "-filter_complex",
                            "".join(f"[{i}]" for i in range(len(fila))) + f"hstack={len(fila)}" if len(fila) > 1 else "null",
                            str(t)], check=True)
            tiras.append(t)
        entradas = sum((["-i", str(x)] for x in tiras), [])
        filtro = ("".join(f"[{i}]" for i in range(len(tiras))) + f"vstack={len(tiras)}," if len(tiras) > 1 else "") + f"scale={ancho_final}:-1"
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", *entradas, "-filter_complex", filtro, "-q:v", "4", str(destino)], check=True)

def url_de(x):
    p = Path(x)
    return p.resolve().as_uri() if p.exists() else x

def capturar_pagina(nav, origen, salida, prefijo):
    salida.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    datos = {"origen": origen, "errores_consola": []}
    # Celular: pantalla por pantalla, dejando que corran las animaciones ligadas al scroll
    pg = nav.new_page(viewport={"width": 390, "height": 844}, user_agent=IPHONE, device_scale_factor=1)
    pg.on("console", lambda m: datos["errores_consola"].append(m.text[:160]) if m.type == "error" else None)
    pg.goto(url_de(origen), wait_until="load", timeout=45000)
    try:  # si hay un control anti-bots que recarga la página, esperarlo
        pg.wait_for_load_state("networkidle", timeout=8000)
    except Exception:
        pass
    cuadros = []
    for t in (0, 250, 600, 1200, 2000):  # entrada de la portada
        pg.wait_for_timeout(t - (cuadros and [0, 250, 600, 1200, 2000][len(cuadros) - 1] or 0))
        f = tmp / f"in{t}.png"; pg.screenshot(path=str(f)); cuadros.append(f)
    datos.update(pg.evaluate(VITALES))
    alto = pg.evaluate("document.documentElement.scrollHeight")
    pantallas = []
    for i, y in enumerate(range(0, min(alto, 844 * 9), 760)):
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(900)
        f = tmp / f"m{i}.png"; pg.screenshot(path=str(f)); pantallas.append(f)
    # Movimiento al scrollear: la tercera pantalla, recién llegada y 0.3/0.8 s después
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(400)
    for t in (0, 300, 800):
        if t == 0:
            pg.evaluate("window.scrollTo(0,1520)")
        pg.wait_for_timeout(t if t == 0 else 300 if t == 300 else 500)
        f = tmp / f"sc{t}.png"; pg.screenshot(path=str(f)); cuadros.append(f)
    datos.update(pg.evaluate(MEDIR))
    pg.close()
    # Escritorio
    pe = nav.new_page(viewport={"width": 1366, "height": 860}, device_scale_factor=1)
    pe.goto(url_de(origen), wait_until="load", timeout=45000); pe.wait_for_timeout(2000)
    escritorio = []
    alto = pe.evaluate("document.documentElement.scrollHeight")
    for i, y in enumerate(range(0, min(alto, 860 * 6), 800)):
        pe.evaluate(f"window.scrollTo(0,{y})"); pe.wait_for_timeout(800)
        f = tmp / f"d{i}.png"; pe.screenshot(path=str(f)); escritorio.append(f)
    datos["escritorio_desborde"] = pe.evaluate("document.documentElement.scrollWidth > innerWidth + 2")
    pe.close()
    hoja(pantallas, salida / f"{prefijo}movil.jpg", 5, 1900)
    hoja(escritorio, salida / f"{prefijo}escritorio.jpg", 3, 1900)
    hoja(cuadros, salida / f"{prefijo}movimiento.jpg", 4, 1900)
    (salida / f"{prefijo}metricas.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  ✓ {prefijo or 'nueva '}{origen}: {len(pantallas)} pantallas celular, {len(escritorio)} escritorio, {len(cuadros)} cuadros de movimiento")

def capturar_video(origen, salida, prefijo):
    salida.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", origen, "-vf", "fps=1,scale=360:-1", str(tmp / "c%03d.png")], check=True)
    cuadros = sorted(tmp.glob("c*.png"))[:40]
    hoja(cuadros, salida / f"{prefijo}video.jpg", 8, 1900)
    info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,r_frame_rate,codec_type",
                           "-of", "json", origen], capture_output=True, text=True).stdout
    (salida / f"{prefijo}metricas.json").write_text(info, encoding="utf-8")
    print(f"  ✓ {prefijo or 'nuevo '}video: {len(cuadros)} cuadros (1 por segundo)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nueva"); ap.add_argument("--anterior"); ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    salida = Path(a.salida)
    trabajos = [(a.nueva, "")] + ([(a.anterior, "anterior_")] if a.anterior else [])
    paginas = [(o, p) for o, p in trabajos if not o.lower().endswith(VIDEO)]
    for o, p in trabajos:
        if o.lower().endswith(VIDEO):
            capturar_video(o, salida, p)
    if paginas:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            try:
                nav = pw.chromium.launch()
            except Exception:
                nav = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
            for o, p in paginas:
                try:
                    capturar_pagina(nav, o, salida, p)
                except Exception as ex:
                    print(f"  ! no se pudo capturar {o}: {str(ex)[:150]}", file=sys.stderr)
            nav.close()

if __name__ == "__main__":
    main()
