"""Baja fotos de bancos gratuitos para un negocio: portada, contenido y ambiente.

Orden de fuentes:
  1. Pexels (licencia libre, uso comercial, sin atribución obligatoria) si existe la variable PEXELS_API_KEY
     (clave gratis en https://www.pexels.com/api/).
  2. Openverse (Creative Commons de uso comercial y dominio público, con crédito).
  Si no encuentra nada bueno, quedan las imágenes generadas con Higgsfield (fotos.json existente).

Uso: python fotos.py <slug> [<slug> ...]   → sitios/<slug>/img/*.jpg + fotos.json (con crédito)
"""
import json, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
UA = {"User-Agent": "ancla-studio-demos/1.0"}
API = "https://api.openverse.org/v1/images/"

def buscar(q, n=12):
    url = API + "?" + urllib.parse.urlencode({"q": q, "license_type": "commercial,modification", "page_size": n,
                                               "mature": "false", "size": "large"})
    for intento in range(5):
        try:
            time.sleep(3)
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30)).get("results", [])
        except urllib.error.HTTPError as ex:
            if ex.code != 429:
                raise
            espera = 20 * (intento + 1)
            print(f"   … Openverse pide esperar, reintento en {espera}s"); time.sleep(espera)
    return []

def buscar_pexels(q, orientacion, n=10):
    clave = os.environ.get("PEXELS_API_KEY")
    if not clave:
        return []
    url = "https://api.pexels.com/v1/search?" + urllib.parse.urlencode({"query": q, "per_page": n, "orientation": orientacion})
    datos = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={**UA, "Authorization": clave}), timeout=30))
    return [{"id": f"px{f['id']}", "url": f["src"]["large2x"], "width": f["width"], "title": f.get("alt") or q,
             "creator": f["photographer"], "license": "pexels", "license_version": "", "foreign_landing_url": f["url"]}
            for f in datos.get("photos", [])]

def bajar(r, destino, ancho, alto):
    crudo = destino.with_suffix(".orig")
    crudo.write_bytes(urllib.request.urlopen(urllib.request.Request(r["url"], headers=UA), timeout=60).read())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(crudo), "-vf",
                    f"scale={ancho}:{alto}:force_original_aspect_ratio=increase,crop={ancho}:{alto}", "-q:v", "4", str(destino)], check=True)
    crudo.unlink()

def main(slug):
    n = json.loads((AQUI / "negocios" / f"{slug}.json").read_text(encoding="utf-8"))
    dest = AQUI / "sitios" / slug / "img"; dest.mkdir(parents=True, exist_ok=True)
    usadas, salida = set(), []
    previas = {f["rol"]: f for f in json.loads((AQUI / "sitios" / slug / "fotos.json").read_text(encoding="utf-8"))} if (AQUI / "sitios" / slug / "fotos.json").exists() else {}
    roles = (("portada", n["fotos"][0], (900, 1125), "portrait"), ("contenido", n["fotos"][-1], (800, 1000), "portrait"),
             ("ambiente", n.get("foto_ambiente", n["fotos"][0]), (1600, 900), "landscape"))
    for rol, q, (w, h), orient in roles:
        candidatos = []
        try:
            candidatos = buscar_pexels(q, orient)
        except Exception as ex:
            print(f"   ! Pexels: {ex}")
        if not candidatos:
            candidatos = buscar(q)
        for r in candidatos:
            if r["id"] in usadas or (r.get("width") or 0) < 700:
                continue
            try:
                archivo = dest / f"{rol}.jpg"
                bajar(r, archivo, w, h)
            except Exception as ex:
                print(f"   ! {q}: {ex}"); continue
            usadas.add(r["id"])
            lic = ("Pexels" if r["license"] == "pexels" else
                   f'CC {r["license"].upper()} {r.get("license_version") or ""}'.strip() if r["license"] not in ("cc0", "pdm") else r["license"].upper())
            salida.append({"rol": rol, "archivo": f"img/{rol}.jpg", "alt": r.get("title") or q, "autor": r.get("creator") or "Openverse",
                           "licencia": lic, "fuente": r.get("foreign_landing_url")})
            print(f"  ✓ {slug} {rol}: {r.get('title','')[:50]} · {r.get('creator')} ({lic})")
            break
        else:
            if rol in previas:
                salida.append(previas[rol]); print(f"  = {slug} {rol}: se queda la imagen de Higgsfield")
    (AQUI / "sitios" / slug / "fotos.json").write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__":
    for s in ([p.stem for p in (AQUI / "negocios").glob("*.json")] if sys.argv[1:] == ["--todos"] else sys.argv[1:]):
        main(s)
