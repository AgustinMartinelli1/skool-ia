"""Paso 2b: revisa el guion antes de producir. Si algo falla, el pipeline se frena y no se publica nada.

Uso: python validar.py salida/<fecha>
"""
import json, sys, unicodedata
from pathlib import Path

def norm(x):
    return "".join(c for c in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(c) != "Mn")

def validar(carpeta):
    carpeta = Path(carpeta)
    g = json.loads((carpeta / "guion.json").read_text(encoding="utf-8"))
    noticias = json.loads((carpeta / "noticias.json").read_text(encoding="utf-8"))
    medios = {norm(it["medio"]) for cat in noticias["categorias"].values() for it in cat} | {"jolpica f1", "openf1"}
    errores = []
    if len(g.get("titulo_video", "")) > 100: errores.append("titulo_video supera 100 caracteres")
    if len(g.get("notas", [])) != 3: errores.append("tiene que haber exactamente 3 notas")
    if sorted(n.get("numero") for n in g.get("notas", [])) != [1, 2, 3]: errores.append("los números deben ser 3, 2 y 1")
    total = len(g["intro"]["texto"].split()) + len(g["cierre"]["texto"].split())
    for n in g.get("notas", []):
        tag = f"nota {n.get('numero')}"
        for campo in ("categoria", "color", "titular", "texto", "fuentes", "tarjetas"):
            if not n.get(campo): errores.append(f"{tag}: falta '{campo}'")
        if len(n.get("titular", "")) > 48: errores.append(f"{tag}: titular de más de 48 caracteres")
        if any(ch.isdigit() for ch in n.get("texto", "")): errores.append(f"{tag}: el texto hablado tiene cifras: escribilas en palabras")
        for f in n.get("fuentes", []):
            if not any(norm(f) in m or m in norm(f) for m in medios):
                errores.append(f"{tag}: la fuente '{f}' no aparece en noticias.json")
        for t in n.get("tarjetas", []):
            if t.get("tipo") not in ("dato", "cifra", "tabla", "bandera"): errores.append(f"{tag}: tarjeta de tipo desconocido {t.get('tipo')}")
        total += len(n.get("texto", "").split())
    if not 70 <= total <= 150: errores.append(f"el guion tiene {total} palabras (ideal 90-130, unos 40-55 segundos)")
    return errores

if __name__ == "__main__":
    errs = validar(sys.argv[1])
    if errs:
        print("El guion NO pasó la revisión:"); [print("  -", e) for e in errs]; sys.exit(1)
    print("Guion OK")
