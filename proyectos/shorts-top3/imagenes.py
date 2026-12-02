"""Paso 3: baja imágenes con licencia libre de Wikimedia Commons para cada nota.

Solo acepta CC0, dominio público, CC BY y CC BY-SA, y guarda el crédito de cada una.
Uso: python imagenes.py salida/<fecha>
"""
import json, sys, urllib.parse, urllib.request
from pathlib import Path

try:  # Windows: la consola por defecto es cp1252 y no puede imprimir ✓ → ni emojis
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "shorts-top3/1.0 (personal news shorts; educational)"}
LICENCIAS_OK = ("cc0", "public domain", "pd", "cc by", "cc-by")

def api(**params):
    params.update(format="json")
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def buscar(consulta, cuantas=2):
    d = api(action="query", generator="search", gsrsearch=f"{consulta} filetype:bitmap",
            gsrnamespace=6, gsrlimit=10, prop="imageinfo",
            iiprop="url|extmetadata|size", iiurlwidth=1000)
    paginas = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    res = []
    for p in paginas:
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "")
        if not lic.lower().startswith(LICENCIAS_OK) or ii.get("width", 0) < 500:
            continue
        autor = urllib.parse.unquote(meta.get("Artist", {}).get("value", ""))
        autor = __import__("re").sub(r"<[^>]+>", "", autor).strip()[:60] or "Wikimedia Commons"
        res.append({"url": ii.get("thumburl") or ii["url"], "licencia": lic, "autor": autor,
                    "pagina": ii.get("descriptionurl", "")})
        if len(res) >= cuantas:
            break
    return res

def main(carpeta):
    carpeta = Path(carpeta)
    guion = json.loads((carpeta / "guion.json").read_text(encoding="utf-8"))
    destino = carpeta / "img"; destino.mkdir(exist_ok=True)
    creditos = []
    for nota in guion["notas"]:
        nota["fotos"] = []
        for consulta in nota.get("imagenes", []):
            try:
                encontradas = buscar(consulta, 1)
            except Exception as e:
                print(f"  ! {consulta}: {e}"); continue
            for im in encontradas:
                nombre = f"n{nota['numero']}_{len(nota['fotos'])}.jpg"
                req = urllib.request.Request(im["url"], headers=UA)
                (destino / nombre).write_bytes(urllib.request.urlopen(req, timeout=60).read())
                nota["fotos"].append({"archivo": f"img/{nombre}", **im})
                creditos.append(f"{consulta}: {im['autor']} ({im['licencia']}) {im['pagina']}")
                print(f"  ✓ {consulta} → {nombre} [{im['licencia']}] {im['autor']}")
        if not nota["fotos"]:
            print(f"  – sin fotos para la nota {nota['numero']}: se usa fondo gráfico")
    (carpeta / "guion.json").write_text(json.dumps(guion, ensure_ascii=False, indent=1), encoding="utf-8")
    (carpeta / "creditos.txt").write_text("\n".join(creditos), encoding="utf-8")

if __name__ == "__main__":
    main(sys.argv[1])
