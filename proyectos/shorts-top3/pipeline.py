"""Corre todo lo que va después del guion: validar → imágenes → voz → video → subir.

Uso: python pipeline.py salida/<fecha> [--subir] [--privado] [--musica archivo.mp3]
"""
import argparse, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent

def paso(nombre, *args):
    print(f"\n=== {nombre}")
    r = subprocess.run([sys.executable, str(AQUI / args[0]), *args[1:]])
    if r.returncode != 0:
        sys.exit(f"Falló el paso '{nombre}'. No se publicó nada.")


def paso_opcional(nombre, *args):
    """Como paso(), pero advisorio: si falla, avisa y sigue (no frena el pipeline)."""
    print(f"\n=== {nombre}")
    r = subprocess.run([sys.executable, str(AQUI / args[0]), *args[1:]])
    if r.returncode != 0:
        print(f"  (aviso: '{nombre}' terminó con error; el pipeline sigue igual)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta")
    ap.add_argument("--subir", action="store_true")
    ap.add_argument("--privado", action="store_true")
    ap.add_argument("--musica")
    ap.add_argument("--motor", default="edge", choices=["edge", "elevenlabs"], help="motor de voz")
    a = ap.parse_args()
    paso("Revisar guion", "validar.py", a.carpeta)
    paso_opcional("Segundo revisor (Gemini)", "revisar.py", a.carpeta)
    paso("Imágenes", "imagenes.py", a.carpeta)
    paso("Voz", "voz.py", a.carpeta, *(["--motor", a.motor] if a.motor != "edge" else []))
    paso("Video", "render.py", a.carpeta, *(["--musica", a.musica] if a.musica else []))
    if a.subir:
        paso("Subir a YouTube", "subir.py", a.carpeta, *(["--privado"] if a.privado else []))
    print("\nListo.")

if __name__ == "__main__":
    main()
