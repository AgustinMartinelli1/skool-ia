"""Paso 4: genera la voz con los tiempos de cada palabra.

Dos motores (elegís con --motor):
  edge        Microsoft Edge TTS, gratis, voz es-AR (por defecto).
  elevenlabs  ElevenLabs, de pago pero muy expresiva. Trae los tiempos por palabra
              desde su endpoint "con timestamps". La key sale de ELEVENLABS_API_KEY
              o de elevenlabs_key.txt (gitignoreado); la voz, de --voz-id o ELEVENLABS_VOZ_ID.

Uso:
  python voz.py salida/<fecha>
  python voz.py salida/<fecha> --motor elevenlabs --voz-id <id>
  python voz.py --motor elevenlabs --listar-voces     (muestra tus voces y sus ids)
Salida: voz.wav, tiempos.json (segmentos + palabras + envolvente para la boca del reportero)
"""
import argparse, asyncio, base64, json, os, subprocess, sys
from pathlib import Path

import numpy as np

try:  # Windows: la consola por defecto es cp1252 y no puede imprimir → ni emojis
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

AQUI = Path(__file__).resolve().parent
FPS = 30
PAUSA = 0.35  # segundos de silencio entre bloques


# ---------- Motor Edge (gratis) ----------
async def _edge(texto, voz, archivo, velocidad):
    import edge_tts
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


def sintetizar_edge(texto, voz, mp3, velocidad):
    pal = asyncio.run(_edge(texto, voz, mp3, velocidad))
    # Recupera la puntuación del guion (el TTS de Edge la omite) para cortar bien los subtítulos
    fichas, j = texto.split(), 0
    limpio = lambda x: "".join(c for c in x.lower() if c.isalnum())
    for p in pal:
        while j < len(fichas) and limpio(fichas[j]) and not limpio(fichas[j]).startswith(limpio(p["w"])[:3]):
            j += 1
        if j < len(fichas) and limpio(fichas[j]) == limpio(p["w"]):
            p["w"] = fichas[j].strip("¿¡"); j += 1
    return pal


# ---------- Motor ElevenLabs (de pago, expresivo) ----------
def leer_key_eleven():
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if key:
        return key
    f = AQUI / "elevenlabs_key.txt"
    return f.read_text(encoding="utf-8").strip() if f.exists() else None


def cliente_eleven():
    key = leer_key_eleven()
    if not key:
        sys.exit("Falta ELEVENLABS_API_KEY (o elevenlabs_key.txt). Ver README.")
    try:
        from elevenlabs import ElevenLabs
    except ImportError:
        sys.exit("Falta el paquete elevenlabs. Instalá: python -m pip install -r requirements.txt")
    return ElevenLabs(api_key=key)


def listar_voces(cli):
    print("Tus voces (usá el voice_id con --voz-id o en ELEVENLABS_VOZ_ID):")
    for v in cli.voices.get_all().voices:
        etiquetas = getattr(v, "labels", None) or {}
        extra = " · ".join(str(x) for x in (etiquetas.get("accent"), etiquetas.get("language"), etiquetas.get("gender")) if x)
        print(f"  {v.voice_id}  {v.name}  [{extra}]")


def sintetizar_eleven(cli, texto, voz_id, modelo, mp3):
    r = cli.text_to_speech.convert_with_timestamps(
        voice_id=voz_id, text=texto, model_id=modelo, output_format="mp3_44100_128")
    mp3.write_bytes(base64.b64decode(r.audio_base_64))
    al = r.alignment
    palabras, cur, ini, fin = [], "", None, 0.0
    for ch, st, du in zip(al.chars, al.char_start_times_ms, al.char_durations_ms):
        if ch is None or ch.strip() == "":   # espacio o salto: cierra la palabra
            if cur:
                palabras.append({"t": ini / 1000.0, "d": max(0.0, fin - ini) / 1000.0, "w": cur})
                cur, ini = "", None
            continue
        if ini is None:
            ini = st
        cur += ch
        fin = st + du
    if cur:
        palabras.append({"t": ini / 1000.0, "d": max(0.0, fin - ini) / 1000.0, "w": cur})
    return palabras


# ---------- Común ----------
def duracion(archivo):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(archivo)], capture_output=True, text=True).stdout
    return float(out.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta", nargs="?")
    ap.add_argument("--motor", default="edge", choices=["edge", "elevenlabs"])
    ap.add_argument("--voz", default="es-AR-TomasNeural", help="voz de Edge")
    ap.add_argument("--velocidad", default="+18%", help="velocidad de Edge (no aplica a ElevenLabs)")
    ap.add_argument("--voz-id", dest="voz_id", help="voice_id de ElevenLabs")
    ap.add_argument("--modelo-eleven", dest="modelo_eleven",
                    default=os.environ.get("ELEVENLABS_MODELO", "eleven_multilingual_v2"))
    ap.add_argument("--listar-voces", action="store_true")
    a = ap.parse_args()

    cli = voz_id = None
    if a.motor == "elevenlabs":
        cli = cliente_eleven()
        if a.listar_voces:
            listar_voces(cli); return
        voz_id = a.voz_id or os.environ.get("ELEVENLABS_VOZ_ID")
        if not voz_id:
            sys.exit("Falta --voz-id (o ELEVENLABS_VOZ_ID). Corré: python voz.py --motor elevenlabs --listar-voces")
    if not a.carpeta:
        sys.exit("Falta la carpeta. Uso: python voz.py salida/<fecha> [--motor elevenlabs --voz-id <id>]")

    carpeta = Path(a.carpeta)
    guion = json.loads((carpeta / "guion.json").read_text(encoding="utf-8"))
    bloques = [("intro", guion["intro"]["texto"])]
    bloques += [(f"nota{n['numero']}", n["texto"]) for n in guion["notas"]]
    bloques += [("cierre", guion["cierre"]["texto"])]

    tmp = carpeta / "tmp_voz"; tmp.mkdir(exist_ok=True)
    segmentos, palabras, t0, lista = [], [], 0.4, []
    silencio = tmp / "silencio.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    "anullsrc=r=24000:cl=mono", "-t", str(PAUSA), str(silencio)], check=True)
    inicio = tmp / "inicio.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    "anullsrc=r=24000:cl=mono", "-t", "0.4", str(inicio)], check=True)
    lista.append(inicio)
    for nombre, texto in bloques:
        mp3 = tmp / f"{nombre}.mp3"
        if a.motor == "elevenlabs":
            pal = sintetizar_eleven(cli, texto, voz_id, a.modelo_eleven, mp3)
        else:
            pal = sintetizar_edge(texto, a.voz, mp3, a.velocidad)
        wav = tmp / f"{nombre}.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-ar", "24000", "-ac", "1", str(wav)], check=True)
        d = duracion(wav)
        segmentos.append({"id": nombre, "inicio": round(t0, 3), "fin": round(t0 + d, 3)})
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
    print(f"Voz lista ({a.motor}): {total:.1f}s → {voz}")


if __name__ == "__main__":
    main()
