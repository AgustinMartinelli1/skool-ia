"""Paso 4: genera la voz (Microsoft Edge TTS, gratis) con los tiempos de cada palabra.

Uso: python voz.py salida/<fecha> [--voz es-AR-TomasNeural]
Salida: voz.wav, tiempos.json (segmentos + palabras + envolvente para la boca del reportero)
"""
import argparse, asyncio, json, os, subprocess, sys
from pathlib import Path

import edge_tts
import numpy as np

try:  # Windows: la consola por defecto es cp1252 y no puede imprimir → ni emojis
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

FPS = 30
PAUSA = 0.35  # segundos de silencio entre bloques

async def sintetizar(texto, voz, archivo, velocidad):
    com = edge_tts.Communicate(texto, voz, rate=velocidad, boundary="WordBoundary",
                               proxy=os.environ.get("HTTPS_PROXY") or None)
    palabras = []
    with open(archivo, "wb") as f:
        async for chunk in com.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                palabras.append({"t": chunk["offset"] / 1e7, "d": chunk["duration"] / 1e7, "w": chunk["text"]})
    return palabras

def duracion(archivo):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(archivo)], capture_output=True, text=True).stdout
    return float(out.strip())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--voz", default="es-AR-TomasNeural")
    ap.add_argument("--velocidad", default="+8%")
    a = ap.parse_args()
    carpeta = Path(a.carpeta)
    guion = json.loads((carpeta / "guion.json").read_text(encoding="utf-8"))
    bloques = [("intro", guion["intro"]["texto"])]
    bloques += [(f"nota{n['numero']}", n["texto"]) for n in guion["notas"]]
    bloques += [("cierre", guion["cierre"]["texto"])]

    tmp = carpeta / "tmp_voz"; tmp.mkdir(exist_ok=True)
    segmentos, palabras, t0, lista = [], [], 0.4, []
    silencio = tmp / "silencio.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    f"anullsrc=r=24000:cl=mono", "-t", str(PAUSA), str(silencio)], check=True)
    inicio = tmp / "inicio.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    f"anullsrc=r=24000:cl=mono", "-t", "0.4", str(inicio)], check=True)
    lista.append(inicio)
    for nombre, texto in bloques:
        mp3 = tmp / f"{nombre}.mp3"
        pal = asyncio.run(sintetizar(texto, a.voz, mp3, a.velocidad))
        wav = tmp / f"{nombre}.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-ar", "24000", "-ac", "1", str(wav)], check=True)
        d = duracion(wav)
        segmentos.append({"id": nombre, "inicio": round(t0, 3), "fin": round(t0 + d, 3)})
        # Recupera la puntuación del guion (el TTS la omite) para cortar bien los subtítulos
        fichas, j = texto.split(), 0
        for p in pal:
            limpio = lambda x: "".join(c for c in x.lower() if c.isalnum())
            while j < len(fichas) and limpio(fichas[j]) and not limpio(fichas[j]).startswith(limpio(p["w"])[:3]):
                j += 1
            if j < len(fichas) and limpio(fichas[j]) == limpio(p["w"]):
                p["w"] = fichas[j].strip("¿¡"); j += 1
        palabras += [{"t": round(t0 + p["t"], 3), "d": round(p["d"], 3), "w": p["w"], "seg": nombre} for p in pal]
        lista += [wav, silencio]
        t0 += d + PAUSA
        print(f"  {nombre}: {d:.1f}s, {len(pal)} palabras")

    concat = tmp / "lista.txt"
    concat.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in lista))
    voz = carpeta / "voz.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat),
                    "-ar", "24000", "-ac", "1", str(voz)], check=True)

    # Envolvente de volumen por cuadro: mueve la boca del reportero
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(voz), "-f", "s16le", "-ac", "1", "-ar", "24000", "-"],
                         capture_output=True, check=True).stdout
    s = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768
    paso = 24000 // FPS
    rms = np.array([np.sqrt(np.mean(s[i:i + paso] ** 2)) for i in range(0, len(s), paso)])
    env = np.clip(rms / (np.percentile(rms, 95) + 1e-6), 0, 1)

    total = duracion(voz) + 0.8
    json.dump({"fps": FPS, "duracion": round(total, 2), "segmentos": segmentos, "palabras": palabras,
               "boca": [round(float(x), 2) for x in env]},
              open(carpeta / "tiempos.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(f"Voz lista: {total:.1f}s → {voz}")

if __name__ == "__main__":
    main()
