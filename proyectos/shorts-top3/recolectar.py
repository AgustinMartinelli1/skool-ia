"""Paso 1: junta las noticias del día de fuentes públicas (RSS + datos de F1).

Uso: python recolectar.py [--fecha AAAA-MM-DD]
Salida: salida/<fecha>/noticias.json
"""
import argparse, datetime as dt, json, re, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

AQUI = Path(__file__).resolve().parent
UA = {"User-Agent": "Mozilla/5.0 (shorts-top3)"}

def gnews(q=None, topic=None):
    base = "https://news.google.com/rss"
    if q:
        url = f"{base}/search?q={urllib.parse.quote(q)}+when:1d&hl=es-419&gl=AR&ceid=AR:es-419"
    elif topic:
        url = f"{base}/headlines/section/topic/{topic}?hl=es-419&gl=AR&ceid=AR:es-419"
    else:
        url = f"{base}?hl=es-419&gl=AR&ceid=AR:es-419"
    return url

FUENTES = {
    "geopolitica": [gnews(topic="WORLD"), "https://feeds.bbci.co.uk/mundo/rss.xml"],
    "formula1": [gnews(q="Fórmula 1")],
    "economia": [gnews(topic="BUSINESS")],
    "tecnologia": [gnews(topic="TECHNOLOGY")],
}

def leer_rss(url, maximo=12):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        raiz = ET.fromstring(r.read())
    items = []
    for it in raiz.iter("item"):
        titulo = (it.findtext("title") or "").strip()
        fuente = it.find("source")
        medio = fuente.text.strip() if fuente is not None and fuente.text else ""
        if " - " in titulo:
            cabeza, cola = titulo.rsplit(" - ", 1)
            if not medio or cola.strip() == medio or len(cola) < 40:
                titulo, medio = cabeza, (medio or cola.strip())
        resumen = re.sub(r"<[^>]+>", " ", it.findtext("description") or "")
        items.append({
            "titulo": titulo.strip(),
            "medio": medio or urllib.parse.urlparse(url).netloc,
            "link": (it.findtext("link") or "").strip(),
            "fecha": (it.findtext("pubDate") or "").strip(),
            "resumen": re.sub(r"\s+", " ", resumen).strip()[:400],
        })
        if len(items) >= maximo:
            break
    return items

def f1_contexto():
    try:
        req = urllib.request.Request("https://api.jolpi.ca/ergast/f1/current/driverStandings.json", headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.load(r)
        lista = d["MRData"]["StandingsTable"]["StandingsLists"][0]
        top = [{"pos": s["position"], "piloto": f'{s["Driver"]["givenName"]} {s["Driver"]["familyName"]}',
                "equipo": s["Constructors"][0]["name"], "puntos": s["points"]} for s in lista["DriverStandings"][:5]]
        return {"temporada": lista["season"], "ronda": lista["round"], "campeonato_pilotos": top}
    except Exception as e:
        return {"error": str(e)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fecha", default=dt.date.today().isoformat())
    a = ap.parse_args()
    salida = AQUI / "salida" / a.fecha
    salida.mkdir(parents=True, exist_ok=True)
    datos = {"fecha": a.fecha, "categorias": {}, "f1": f1_contexto()}
    for cat, urls in FUENTES.items():
        vistos, items = set(), []
        for u in urls:
            try:
                for it in leer_rss(u):
                    clave = it["titulo"].lower()[:60]
                    if clave not in vistos:
                        vistos.add(clave); items.append(it)
            except Exception as e:
                print(f"  ! {cat}: {e}")
        datos["categorias"][cat] = items
        print(f"{cat}: {len(items)} noticias")
    (salida / "noticias.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Guardado en {salida / 'noticias.json'}")

if __name__ == "__main__":
    main()
