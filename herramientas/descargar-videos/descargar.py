#!/usr/bin/env python3
"""
Descarga los videos de un curso de Skool para verlos offline.

Uso:
  python descargar.py login
      Abre un navegador para que inicies sesión en Skool (una sola vez por compu).

  python descargar.py <url> [<url> ...]
      <url> puede ser una lección (https://www.skool.com/<grupo>/classroom/<curso>?md=<id>)
      o un curso entero (https://www.skool.com/<grupo>/classroom/<curso>).

Opciones:
  --salida CARPETA     Dónde guardar (por defecto: ../../videos)
  --solo-listar        Muestra qué encontraría, sin descargar
  --ver-navegador      Muestra el navegador mientras trabaja (útil para depurar)

Los videos se guardan en <salida>/<curso>/NN - <título>.mp4 y no se vuelven a
descargar si ya existen. Solo funciona con contenido al que tu cuenta tiene acceso.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

AQUI = Path(__file__).resolve().parent
PERFIL = AQUI / ".perfil-navegador"          # sesión de Skool guardada (no se sube a git)
SALIDA_DEFECTO = AQUI.parent.parent / "videos"

# Requests de red que delatan un video
PATRONES_VIDEO = [
    re.compile(r"https://stream\.mux\.com/[^\"'\s]+\.m3u8[^\"'\s]*"),      # videos nativos de Skool
    re.compile(r"https://[^\"'\s]*\.m3u8[^\"'\s]*"),
    re.compile(r"https://(?:www\.)?loom\.com/(?:share|embed)/[0-9a-f]{32}"),
    re.compile(r"https://(?:player\.)?vimeo\.com/(?:video/)?\d+[^\"'\s]*"),
    re.compile(r"https://(?:www\.)?(?:youtube\.com/(?:embed/|watch\?v=)|youtu\.be/)[\w-]{11}"),
    re.compile(r"https://fast\.wistia\.(?:net|com)/embed/(?:iframe|medias)/\w+"),
]


def limpiar_nombre(texto: str) -> str:
    texto = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", texto).strip().rstrip(".")
    return re.sub(r"\s+", " ", texto)[:120] or "sin-titulo"


def con_md(url: str, md: str) -> str:
    p = urlparse(url)
    q = parse_qs(p.query)
    q["md"] = [md]
    return urlunparse(p._replace(query=urlencode(q, doseq=True)))


def leer_next_data(page) -> dict:
    try:
        txt = page.eval_on_selector("#__NEXT_DATA__", "el => el.textContent")
        return json.loads(txt)
    except Exception:
        return {}


def lecciones_del_curso(data: dict) -> list[dict]:
    """Recorre el JSON de la página y arma la lista ordenada de lecciones."""
    lecciones, vistos = [], set()

    def visitar(nodo):
        if isinstance(nodo, dict):
            meta = nodo.get("metadata")
            if isinstance(meta, dict) and nodo.get("id") and meta.get("title"):
                tipo = (nodo.get("unitType") or nodo.get("unit_type") or "").lower()
                if tipo in ("", "module", "lesson", "page") and nodo["id"] not in vistos:
                    vistos.add(nodo["id"])
                    lecciones.append({
                        "id": nodo["id"],
                        "titulo": meta["title"],
                        "link": meta.get("videoLink") or meta.get("video_link") or "",
                        "nativo": bool(meta.get("videoId") or meta.get("video_id")),
                    })
            for v in nodo.values():
                visitar(v)
        elif isinstance(nodo, list):
            for v in nodo:
                visitar(v)

    props = data.get("props", {}).get("pageProps", {})
    visitar(props.get("course") or props)
    return lecciones


def nombre_curso(url: str, data: dict) -> str:
    props = data.get("props", {}).get("pageProps", {})
    curso = props.get("course") or {}
    meta = (curso.get("course") or curso).get("metadata", {}) if isinstance(curso, dict) else {}
    if meta.get("title"):
        return limpiar_nombre(meta["title"])
    partes = urlparse(url).path.strip("/").split("/")
    return limpiar_nombre(partes[-1] if partes else "curso")


def buscar_video_en_pagina(page, url: str, espera_ms: int = 8000) -> str:
    """Abre la lección, intenta darle play y captura la URL del video."""
    encontrados: list[str] = []

    def al_pedir(req):
        for pat in PATRONES_VIDEO:
            if pat.match(req.url):
                encontrados.append(req.url)
                return

    page.on("request", al_pedir)
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2500)
        # Darle play para que cargue el stream (videos nativos)
        for sel in ["button[aria-label*='lay' i]", "mux-player", "video", "[class*='Video'] button"]:
            try:
                page.locator(sel).first.click(timeout=1500)
                break
            except Exception:
                pass
        page.wait_for_timeout(espera_ms)
        # Iframes embebidos (Loom, Vimeo, YouTube, Wistia)
        for f in page.frames:
            for pat in PATRONES_VIDEO[2:]:
                if pat.match(f.url):
                    encontrados.append(f.url)
        html = page.content()
        for pat in PATRONES_VIDEO:
            encontrados += pat.findall(html)
    finally:
        page.remove_listener("request", al_pedir)

    if not encontrados:
        return ""
    # Preferimos el m3u8 de Mux (máxima calidad), después el resto
    mux = [u for u in encontrados if "stream.mux.com" in u and "rendition" not in u]
    return (mux or encontrados)[0]


def descargar(video_url: str, destino: Path, referer: str) -> bool:
    destino.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable, "-m", "yt_dlp",
        "--no-progress", "--newline",
        "-f", "bv*+ba/b",
        "--merge-output-format", "mp4",
        "--add-header", f"Referer:{referer}",
        "--add-header", "Origin:https://www.skool.com",
        "--retries", "10", "--fragment-retries", "10",
        "-o", str(destino.with_suffix(".%(ext)s")),
        video_url,
    ]
    return subprocess.run(cmd).returncode == 0


def abrir_navegador(p, headless: bool):
    """Usa el Chrome o Edge instalado (reproducen los videos); si no hay, el Chromium de Playwright."""
    args = ["--autoplay-policy=no-user-gesture-required"]
    for canal in ("chrome", "msedge", None):
        try:
            return p.chromium.launch_persistent_context(
                str(PERFIL), channel=canal, headless=headless, args=args,
                ignore_default_args=["--enable-automation"],
            )
        except Exception as e:
            ultimo = e
    raise ultimo


def cmd_login():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        ctx = abrir_navegador(p, headless=False)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://www.skool.com/login")
        print("Iniciá sesión en la ventana del navegador.")
        print("No hace falta que los videos se reproduzcan acá: solo entrá a tu comunidad.")
        print("Después volvé a esta ventana y apretá Enter.")
        input()
        ctx.close()
    print("Sesión guardada.")


def cmd_descargar(urls, salida: Path, solo_listar: bool, ver: bool):
    from playwright.sync_api import sync_playwright
    if not PERFIL.exists():
        sys.exit("Primero corré:  python descargar.py login")
    fallidos = []
    with sync_playwright() as p:
        ctx = abrir_navegador(p, headless=not ver)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()

        for url in urls:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(2000)
            if "/login" in page.url:
                sys.exit("La sesión expiró. Corré de nuevo:  python descargar.py login")
            data = leer_next_data(page)
            curso = nombre_curso(url, data)
            md = parse_qs(urlparse(url).query).get("md", [None])[0]
            lecciones = lecciones_del_curso(data)
            if md:
                lecciones = [l for l in lecciones if l["id"] == md] or [{"id": md, "titulo": page.title(), "link": "", "nativo": True}]
                numerar = False
            else:
                numerar = True
            print(f"\n== {curso}: {len(lecciones)} lección(es)")

            for i, lec in enumerate(lecciones, 1):
                nombre = limpiar_nombre(lec["titulo"])
                if numerar:
                    nombre = f"{i:02d} - {nombre}"
                destino = salida / curso / nombre
                if any(destino.parent.glob(glob_escape(destino.name) + ".*")):
                    print(f"  ✓ ya existe: {nombre}")
                    continue
                url_leccion = con_md(url, lec["id"])
                video = lec["link"] or buscar_video_en_pagina(page, url_leccion)
                if not video:
                    print(f"  – sin video: {nombre}")
                    continue
                print(f"  ↓ {nombre}\n    {video[:100]}")
                if solo_listar:
                    continue
                if not descargar(video, destino, url_leccion):
                    fallidos.append((nombre, url_leccion))
        ctx.close()

    if fallidos:
        print("\nNo se pudieron descargar:")
        for n, u in fallidos:
            print(f"  - {n}: {u}")
        sys.exit(1)
    print("\nListo.")


def glob_escape(s: str) -> str:
    return re.sub(r"([\[\]*?])", r"[\1]", s)


def main():
    ap = argparse.ArgumentParser(description="Descargar videos de Skool para ver offline")
    ap.add_argument("urls", nargs="+", help="'login' o una o más URLs de Skool")
    ap.add_argument("--salida", type=Path, default=SALIDA_DEFECTO)
    ap.add_argument("--solo-listar", action="store_true")
    ap.add_argument("--ver-navegador", action="store_true")
    a = ap.parse_args()

    if a.urls == ["login"]:
        return cmd_login()
    if not shutil.which("ffmpeg"):
        print("Aviso: no encontré ffmpeg; algunos videos no se van a poder unir en .mp4.")
    cmd_descargar(a.urls, a.salida.resolve(), a.solo_listar, a.ver_navegador)


if __name__ == "__main__":
    main()
