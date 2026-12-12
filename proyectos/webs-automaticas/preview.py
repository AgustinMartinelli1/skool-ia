"""Arma la imagen para el mail: la web actual y la propuesta, lado a lado en dos celulares.

Uso: python preview.py <slug> [...] | --todos   (con la carpeta sitios/ servida en http://localhost:8765)
Salida: sitios/<slug>/preview.jpg
"""
import base64, json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
LOCAL = "http://localhost:8765"
IPHONE = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148"
ETQ = {"es": ("Hoy", "Propuesta"), "es-AR": ("Hoy", "Propuesta"), "en": ("Today", "Proposal")}

def captura(nav, url, espera=2500, bajar=0):
    pg = nav.new_page(viewport={"width": 390, "height": 844}, user_agent=IPHONE)
    try:
        pg.goto(url, wait_until="load", timeout=40000); pg.wait_for_timeout(espera)
        if bajar:
            pg.evaluate(f"window.scrollTo(0,{bajar})"); pg.wait_for_timeout(1200); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(900)
        texto = pg.inner_text("body")[:400].lower()
        if "checking your browser" in texto or "just a moment" in texto:
            return None
        return base64.b64encode(pg.screenshot(type="jpeg", quality=88)).decode()
    except Exception:
        return None
    finally:
        pg.close()

def telefono(b64, etiqueta, destacado):
    borde = "#111" if destacado else "#9aa3ad"
    return (f'<figure><div class="tel" style="border-color:{borde}"><img src="data:image/jpeg;base64,{b64}"></div>'
            f'<figcaption style="color:{"#111" if destacado else "#5b6570"}">{etiqueta}</figcaption></figure>')

def main(slugs):
    with sync_playwright() as p:
        try:
            nav = p.chromium.launch()
        except Exception:
            nav = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        for slug in slugs:
            n = json.loads((AQUI / "negocios" / f"{slug}.json").read_text(encoding="utf-8"))
            hoy, prop = ETQ[n["idioma"]]
            actual = captura(nav, n["web_actual"])
            nueva = captura(nav, f"{LOCAL}/{slug}/index.html", 2200, bajar=400)
            telefonos = (telefono(actual, hoy, False) if actual else "") + telefono(nueva, prop, True)
            ancho = 1000 if actual else 560
            pagina = f'''<html><body style="margin:0;width:{ancho}px;background:{n["paleta"]["fondo"]};font-family:system-ui,sans-serif">
<style>.fila{{display:flex;gap:56px;justify-content:center;align-items:flex-end;padding:36px 40px 26px}}
figure{{margin:0;text-align:center}}.tel{{width:390px;height:780px;border:12px solid;border-radius:46px;overflow:hidden;background:#fff}}
.tel img{{width:390px;display:block}}figcaption{{margin-top:14px;font-size:22px;font-weight:700}}</style>
<div class="fila">{telefonos}</div></body></html>'''
            pg = nav.new_page(viewport={"width": ancho, "height": 900}, device_scale_factor=1)
            pg.set_content(pagina); pg.wait_for_timeout(300)
            destino = AQUI / "sitios" / slug / "preview.jpg"
            pg.screenshot(path=str(destino), type="jpeg", quality=82, full_page=True); pg.close()
            print(f"  ✓ {slug}: preview.jpg ({destino.stat().st_size // 1024} KB){'' if actual else ' · sin captura de la web actual'}")
        nav.close()

if __name__ == "__main__":
    main([p.stem for p in (AQUI / "negocios").glob("*.json")] if sys.argv[1:] == ["--todos"] else sys.argv[1:])
