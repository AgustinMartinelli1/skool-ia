"""Paso 5: convierte la plantilla HTML en un video MP4 vertical (1080x1920, 30 fps) con la voz.

Uso:
  python render.py salida/<fecha>                 → salida/<fecha>/short.mp4
  python render.py salida/<fecha> --muestras 2,10,25   → capturas PNG para revisar el diseño
Opcional: --musica archivo.mp3 (de la Biblioteca de audio de YouTube) se mezcla bajita.
"""
import argparse, json, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

try:  # Windows: la consola por defecto es cp1252 y no puede imprimir → ni emojis
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

AQUI = Path(__file__).resolve().parent
CHROMIUM_NUBE = "/opt/pw-browsers/chromium"  # solo en la nube de Claude; en tu PC usa el de Playwright

def abrir(p):
    try:
        return p.chromium.launch()
    except Exception:
        return p.chromium.launch(executable_path=CHROMIUM_NUBE)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--muestras", help="segundos separados por coma para sacar capturas")
    ap.add_argument("--musica")
    a = ap.parse_args()
    carpeta = Path(a.carpeta).resolve()
    guion = json.loads((carpeta / "guion.json").read_text(encoding="utf-8"))
    tiempos = json.loads((carpeta / "tiempos.json").read_text(encoding="utf-8"))
    fps, total = tiempos["fps"], tiempos["duracion"]

    with sync_playwright() as p:
        nav = abrir(p)
        pag = nav.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        pag.goto((AQUI / "plantilla" / "index.html").as_uri())
        pag.evaluate("document.fonts.ready.then(() => true)")
        pag.evaluate("d => window.cargar(d)", {"guion": guion, "tiempos": tiempos, "base": carpeta.as_uri()})
        pag.wait_for_timeout(300)

        if a.muestras:
            for s in [float(x) for x in a.muestras.split(",")]:
                pag.evaluate(f"window.render({s})")
                pag.wait_for_timeout(60)
                destino = carpeta / f"muestra_{s:05.1f}.png"
                pag.screenshot(path=str(destino))
                print(f"  captura {s}s → {destino.name}")
            nav.close(); return

        sin_audio = carpeta / "tmp_video.mp4"
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps),
                               "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                               "-pix_fmt", "yuv420p", str(sin_audio)], stdin=subprocess.PIPE)
        cuadros = int(total * fps)
        inicio = time.time()
        for i in range(cuadros):
            pag.evaluate(f"window.render({i / fps})")
            ff.stdin.write(pag.screenshot(type="jpeg", quality=92))
            if i % 150 == 0:
                print(f"  cuadro {i}/{cuadros} ({time.time() - inicio:.0f}s)", flush=True)
        ff.stdin.close(); ff.wait()
        nav.close()

    final = carpeta / "short.mp4"
    voz = carpeta / "voz.wav"
    if a.musica:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(sin_audio), "-i", str(voz), "-stream_loop", "-1", "-i", a.musica,
               "-filter_complex", "[2:a]volume=0.12[m];[1:a][m]amix=inputs=2:duration=first[a]",
               "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(final)]
    else:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(sin_audio), "-i", str(voz),
               "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(final)]
    subprocess.run(cmd, check=True)
    sin_audio.unlink(missing_ok=True)
    print(f"Video listo: {final} ({total:.1f}s, {time.time() - inicio:.0f}s de render)")

if __name__ == "__main__":
    main()
