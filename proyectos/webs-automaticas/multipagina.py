"""Páginas internas de un sitio (además del inicio que arma generar.py), con el mismo diseño.

Uso: python multipagina.py <slug>      → sitios/<slug>/<pagina>.html para cada entrada de "paginas" en el JSON
Tipos de sección: cabecera, texto, especialidades, equipo, galeria, coberturas, articulos, cta.
Todo el contenido sale del JSON del negocio (tomado de su sitio actual): nada inventado.
"""
import json, re, sys
from pathlib import Path

import generar as G

AQUI = Path(__file__).resolve().parent
e = G.e

def resumir(texto, maximo=330):
    """Las primeras oraciones del texto del propio negocio, hasta ~maximo caracteres."""
    oraciones = re.split(r"(?<=[.!?])\s+", texto.strip())
    salida = ""
    for o in oraciones:
        if len(salida) + len(o) > maximo and salida:
            break
        salida += (" " if salida else "") + o
    return salida

def cabecera(n, menu, actual):
    c = n["contacto"]
    links = "".join(f'<a href="{e(h)}"{" aria-current=page" if h == actual else ""}>{e(t)}</a>' for t, h in menu)
    logo = (f'<img class="logo" src="img/logo.png" alt="{e(n["nombre"])}" style="height:{n.get("logo_alto", 46)}px">'
            if n.get("logo") else f'<b>{e(n["corto"])}</b>')
    return f'''<div class="aviso">{e(G.TXT[n["idioma"]]["aviso"].format(n=n["nombre"], e=G.ESTUDIO["nombre"]))}</div>
<header class="barra"><div class="wrap">
  <a class="marca" href="index.html">{logo}</a>
  <nav aria-label="Secciones">{links}</nav>
  <details class="menu-movil"><summary>Menú</summary><div>{links}</div></details>
  <a class="btn verde" href="index.html#cita">{e(n.get("cta", G.TXT[n["idioma"]]["cta"]))}</a>
</div></header>'''

def seccion(tipo, d, n):
    if tipo == "cabecera":
        return (f'<section class="pcab"><div class="wrap"><h1>{e(d["titulo"])}</h1>'
                f'<p class="bajada">{e(d["bajada"])}</p></div></section>')
    if tipo == "texto":
        ps = "".join(f"<p>{e(p)}</p>" for p in d["parrafos"])
        return f'<section class="ptexto"><div class="wrap"><h2>{e(d["titulo"])}</h2><div class="cols">{ps}</div></div></section>'
    if tipo == "especialidades":
        fotos = {q["nombre"]: q["foto"] for pg in n["paginas"] for t, dd in pg["secciones"] if t == "equipo" for q in dd.get("profesionales", [])}
        def quienes(x):
            if not x.get("equipo"):
                return ""
            caras = "".join(f'<img src="{e(fotos[q])}" alt="" width="44" height="44" loading="lazy">' for q in x["equipo"][:5] if fotos.get(q))
            nombres = ", ".join(x["equipo"])
            return f'<div class="quienes"><span class="caras">{caras}</span><span><small>Te atiende{"n" if len(x["equipo"]) > 1 else ""}</small>{e(nombres)}</span></div>'
        items = "".join(
            f'<article class="esp" id="{e(x["id"])}">{G.svg_icono(x["icono"])}<div><h3>{e(x["nombre"])}</h3><p class="resumen-esp">{e(resumir(x["texto"], 200))}</p>'
            + (f'<details class="mas-texto"><summary>Leer más sobre {e(x["nombre"].lower())}</summary><p>{e(x["texto"][len(resumir(x["texto"], 200)):].strip())}</p></details>' if len(x["texto"]) > len(resumir(x["texto"], 200)) + 40 else "")
            + f'{quienes(x)}'
            f'<a class="mas" href="index.html#cita">Pedí turno para {e(x["nombre"].lower())} →</a></div></article>' for x in d["items"])
        indice = "".join(f'<a href="#{e(x["id"])}">{e(x["nombre"])}</a>' for x in d["items"])
        return f'<section class="pesp"><div class="wrap"><nav class="indice" aria-label="Especialidades">{indice}</nav><div class="lista-esp">{items}</div></div></section>'
    if tipo == "equipo":
        pros = d.get("profesionales")
        if pros:
            dirs = [q for q in pros if any(q["nombre"] in x for x in d.get("directores", []))]
            resto = [q for q in pros if q not in dirs]
            def tarjeta(q, grande=False):
                return (f'<li class="pro{" dir" if grande else ""}" data-esp="{e(q["esp"])}"><img src="{e(q["foto"])}" alt="{e(q["nombre"])}" loading="lazy" width="400" height="500">'
                        f'<div><b>{e(q["nombre"])}</b><span>{e(q["esp"])}</span><small>Mat. {e(q["mat"])}</small></div></li>')
            esps = sorted({q["esp"] for q in resto})
            filtros = '<button type="button" aria-pressed="true" data-f="">Todos</button>' + "".join(f'<button type="button" aria-pressed="false" data-f="{e(x)}">{e(x)}</button>' for x in esps)
            return (f'<section class="equipo"><div class="wrap">'
                    + (f'<h2>Dirección</h2><ul class="dirs-f">{"".join(tarjeta(q, True) for q in dirs)}</ul>' if dirs else "")
                    + f'<h2 class="h-eq">{e(d["titulo"])}</h2><div class="filtros" role="group" aria-label="Filtrar por especialidad">{filtros}</div>'
                    + f'<ul class="pros cascada">{"".join(tarjeta(q) for q in resto)}</ul><p class="sub">Fotos de su sitio actual.</p></div></section>'
                    + """<script>document.querySelectorAll('.filtros button').forEach(function(b){b.onclick=function(){var f=b.dataset.f;document.querySelectorAll('.filtros button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});document.querySelectorAll('.pros .pro').forEach(function(li){li.hidden=f&&li.dataset.esp!==f})}})</script>""")
        dirs = "".join(f'<li><b>{e(x)}</b></li>' for x in d.get("directores", []))
        lista = "".join(f"<li>{e(x)}</li>" for x in d["items"])
        return (f'<section class="equipo"><div class="wrap"><h2>{e(d["titulo"])}</h2>'
                + (f'<p class="sub">Dirección</p><ul class="dirs">{dirs}</ul>' if dirs else "")
                + f'<ul class="lista-eq">{lista}</ul></div></section>')
    if tipo == "galeria":
        figs = "".join(f'<figure><img src="{e(a)}" alt="{e(b)}" loading="lazy"><figcaption>{e(b)}</figcaption></figure>' for a, b in d["items"])
        return f'<section class="galeria"><div class="wrap"><h2>{e(d["titulo"])}</h2><div class="grilla-g cascada">{figs}</div><p class="sub">{e(d.get("fuente", ""))}</p></div></section>'
    if tipo == "coberturas":
        items = "".join(f"<li>{e(x)}</li>" for x in d["items"])
        logos = "".join(f'<img src="{e(x)}" alt="" loading="lazy" width="208" height="99">' for x in d.get("logos", []))
        logos = f'<div class="logos-cob" aria-hidden="true">{logos}</div>' if logos else ""
        if logos:
            items_sr = "".join(f"<li>{e(x)}</li>" for x in d["items"])
            return (f'<section class="coberturas"><div class="wrap"><h2>{e(d["titulo"])}</h2>{logos}'
                    f'<p class="sub">Todas: {e(", ".join(d["items"]))}. {e(d.get("nota", ""))}</p></div></section>')
        return f'<section class="coberturas"><div class="wrap"><h2>{e(d["titulo"])}</h2>{logos}<ul class="lista-cob">{items}</ul><p class="sub">{e(d.get("nota", ""))}</p></div></section>'
    if tipo == "articulos":
        arts = "".join(f'<details class="art{" con-foto" if a.get("foto") else ""}"><summary>' + (f'<img src="{e(a["foto"])}" alt="" loading="lazy" width="450" height="400">' if a.get("foto") else "") + f'<h3>{e(a["titulo"])}</h3><p>{e(resumir(a["texto"], 220))}</p><span class="leer">Leer completo</span></summary>'
                       f'<div class="cuerpo-art">' + "".join(f"<p>{e(p)}</p>" for p in re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ¿¡])", a["texto"]) if p) + '</div></details>'
                       for a in d["items"])
        return f'<section class="particulos"><div class="wrap">{arts}</div></section>'
    if tipo == "directores":
        tj = "".join(f'<figure><img src="{e(f)}" alt="{e(nm)}" loading="lazy" width="500" height="400"><figcaption><b>{e(nm)}</b><span>{e(rol)}</span></figcaption></figure>' for f, nm, rol in d["items"])
        return f'<section class="pdirs"><div class="wrap"><h2>{e(d["titulo"])}</h2><p class="sub">{e(d.get("texto", ""))}</p><div class="dirs-g">{tj}</div></div></section>'
    if tipo == "cta":
        return (f'<section class="pcta"><div class="wrap"><h2>{e(d["titulo"])}</h2><p>{e(d["texto"])}</p>'
                f'<a class="btn verde" href="index.html#cita">{e(d["boton"])}</a></div></section>')
    raise ValueError(tipo)

CSS_EXTRA = (
    ".barra nav a[aria-current=page]{text-decoration:underline;text-underline-offset:6px}"
    ".menu-movil{display:none;position:relative}.menu-movil summary{list-style:none;cursor:pointer;font-weight:700;padding:10px 14px;border:1px solid var(--linea);border-radius:999px;min-height:44px;display:flex;align-items:center}"
    ".menu-movil summary::-webkit-details-marker{display:none}.menu-movil div{position:absolute;right:0;top:calc(100% + 8px);background:var(--papel);border:1px solid var(--linea);border-radius:18px;padding:8px;display:grid;min-width:220px;box-shadow:0 18px 40px -18px rgba(0,0,0,.35);z-index:20}"
    ".menu-movil div a{padding:12px 14px;border-radius:12px;color:var(--tinta);text-decoration:none;font-weight:600}.menu-movil div a:hover{background:var(--salvia)}"
    "@media(max-width:900px){.menu-movil{display:block}}"
    ".pcab{padding:clamp(48px,8vw,104px) 20px clamp(24px,4vw,48px)}.pcab h1{font-family:var(--disp);font-size:clamp(38px,5.4vw,66px);line-height:1;letter-spacing:-.03em;max-width:18ch;color:var(--tinta)}"
    ".pcab .bajada{margin-top:18px;max-width:60ch;font-size:clamp(17px,1.5vw,20px);color:var(--tinta-2)}"
    ".ptexto .cols{columns:2 320px;column-gap:40px;margin-top:20px}.ptexto p{margin-bottom:14px;break-inside:avoid}"
    ".pesp .wrap{display:grid;grid-template-columns:240px 1fr;gap:clamp(24px,4vw,64px);align-items:start}"
    ".indice{position:sticky;top:96px;display:grid;gap:2px;border-left:2px solid var(--linea);padding-left:14px}.indice a{color:var(--tinta-2);text-decoration:none;padding:6px 0;font-size:15px}.indice a:hover{color:var(--verde)}"
    ".esp{display:grid;grid-template-columns:44px 1fr;gap:18px;padding:28px 0;border-top:1px solid var(--linea);scroll-margin-top:100px}"
    ".esp svg{width:40px;height:40px;color:var(--verde)}.esp h3{font-family:var(--disp);font-size:clamp(22px,2.2vw,28px);margin-bottom:8px}.esp p{max-width:68ch;color:var(--tinta-2)}"
    ".esp .mas{display:inline-block;margin-top:12px;font-weight:700;color:var(--verde);text-decoration:none;min-height:44px;padding-top:10px}"
    "@media(max-width:900px){.pesp .wrap{grid-template-columns:1fr}.indice{position:static;border-left:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.indice a{border:1px solid var(--linea);border-radius:999px;padding:8px 12px;background:var(--papel)}}"
    ".dirs{list-style:none;display:flex;flex-wrap:wrap;gap:10px;margin:8px 0 24px}.dirs li{background:var(--verde);color:#fff;border-radius:999px;padding:8px 16px}"
    ".art{border-top:1px solid var(--linea);padding:22px 0}.art summary{list-style:none;cursor:pointer}.art summary::-webkit-details-marker{display:none}"
    ".art h3{font-family:var(--disp);font-size:clamp(21px,2vw,26px);margin-bottom:6px}.art summary p{color:var(--tinta-2);max-width:70ch}"
    ".art .leer{display:inline-block;margin-top:10px;font-weight:700;color:var(--verde)}.art[open] .leer{display:none}.cuerpo-art{max-width:70ch;margin-top:14px}.cuerpo-art p{margin-bottom:12px}"
    ".pcta{background:var(--verde);color:#fff;text-align:center}.pcta h2{font-family:var(--disp);font-size:clamp(28px,3.6vw,44px)}.pcta p{margin:10px auto 22px;max-width:52ch;opacity:.92}"
    ".pcta .btn{background:#fff;color:var(--verde)}"
    ".quienes{display:flex;align-items:center;gap:12px;margin-top:16px;font-size:15px}.quienes small{display:block;color:var(--tinta-2);font-size:13px}"
    ".caras{display:flex;flex:none}.caras img{width:44px;height:44px;border-radius:50%;object-fit:cover;object-position:50% 35%;border:2px solid var(--papel);margin-left:-10px}.caras img:first-child{margin-left:0}"
    ".dirs-f{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin:18px 0 56px;max-width:760px}"
    ".pro img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:50% 20%;border-radius:6px;background:var(--salvia)}"
    ".pro div{padding:12px 2px 0}.pro b{display:block;font-family:var(--disp);font-size:19px}.pro span{display:block;color:var(--verde);font-weight:600;font-size:15px}.pro small{color:var(--tinta-2)}"
    ".pro.dir b{font-size:24px}.pro.dir img{border-radius:2px 40px 2px 2px}"
    ".pros{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:28px 18px;margin-top:22px}.pro[hidden]{display:none}"
    ".filtros{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.filtros button{font:inherit;font-size:14px;border:1px solid var(--linea);background:var(--papel);color:var(--tinta);border-radius:999px;padding:9px 14px;min-height:44px;cursor:pointer}"
    ".filtros button[aria-pressed=true]{background:var(--verde);border-color:var(--verde);color:#fff}"
    "@media(max-width:600px){.esp{grid-template-columns:1fr;gap:10px}}@media(max-width:560px){.pros{grid-template-columns:1fr 1fr;gap:20px 12px}.pro b{font-size:16px}.pro span{font-size:13px}}"
    ".logos-cob{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 26px}.logos-cob img{height:46px;width:auto;border:1px solid var(--linea);border-radius:4px;background:#fff;mix-blend-mode:multiply}"
    ".art.con-foto summary{display:grid;grid-template-columns:180px 1fr;column-gap:24px;align-items:start}.art.con-foto summary img{grid-row:span 3;width:180px;height:150px;object-fit:cover;border-radius:4px}"
    ".art.con-foto .cuerpo-art{margin-left:204px}@media(max-width:600px){.art.con-foto summary{grid-template-columns:1fr}.art.con-foto summary img{width:100%;height:190px;margin-bottom:12px}.art.con-foto .cuerpo-art{margin-left:0}}"
    "main>section:not(.pcab){padding-top:clamp(48px,7vw,88px);padding-bottom:clamp(48px,7vw,88px)}.pcta{padding:clamp(56px,8vw,96px) 20px!important}"
    "@media(max-width:600px){.filtros{flex-wrap:nowrap;overflow-x:auto;margin-right:-20px;padding-right:20px;scrollbar-width:none}.filtros button{white-space:nowrap;flex:none}}"
    ".mas-texto{margin-top:8px}.mas-texto summary{cursor:pointer;font-weight:700;color:var(--verde);min-height:44px;display:flex;align-items:center}.mas-texto p{margin-top:6px;max-width:68ch;color:var(--tinta-2)}"
    ".dirs-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px;max-width:820px;margin-top:22px}.dirs-g img{width:100%;height:auto;aspect-ratio:5/4;object-fit:cover;object-position:50% 25%;border-radius:2px 48px 2px 2px}"
    ".dirs-g figcaption{padding-top:12px}.dirs-g b{display:block;font-family:var(--disp);font-size:24px}.dirs-g span{color:var(--verde);font-weight:600}"
    ".logos-cob img{height:58px}"
    "section{padding-left:max(20px,env(safe-area-inset-left));padding-right:max(20px,env(safe-area-inset-right))}"
)

def pagina(n, menu, p):
    cuerpo = "".join(seccion(t, d, n) for t, d in p["secciones"])
    c = n["contacto"]
    return f'''<!DOCTYPE html>
<html lang="{"en" if n["idioma"] == "en" else "es"}" data-portada="{n["variantes"]["portada"]}" data-razones="{n["variantes"]["razones"]}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p["titulo"])} · {e(n["nombre"])}</title>
<meta name="description" content="{e(p["descripcion"])}"><meta name="robots" content="noindex, nofollow">
<link rel="preload" href="fonts/{G.FUENTES[n.get("fuente","bricolage")][1]}" as="font" type="font/woff2" crossorigin>
<style>{G.css_de(n)}{CSS_EXTRA}</style></head>
<body>{G.sprite()}
{cabecera(n, menu, p["archivo"])}
<main>{cuerpo}</main>
{G.pie(n, G.TXT[n["idioma"]])}
<script>if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches)document.querySelectorAll('.cascada').forEach(function(g){{g.classList.add('espera');[].forEach.call(g.children,function(c,i){{c.style.transitionDelay=Math.min(i,12)*45+'ms'}});new IntersectionObserver(function(es,o){{if(es[0].isIntersecting){{g.classList.add('va');o.disconnect()}}}},{{rootMargin:'0px 0px -10% 0px'}}).observe(g)}});</script>
</body></html>'''

def main(slug):
    n = json.loads((AQUI / "negocios" / f"{slug}.json").read_text(encoding="utf-8"))
    menu = n["menu"]
    for p in n.get("paginas", []):
        (AQUI / "sitios" / slug / p["archivo"]).write_text(pagina(n, menu, p), encoding="utf-8")
        print(f"  ✓ {slug}/{p['archivo']}")

if __name__ == "__main__":
    for s in sys.argv[1:]:
        main(s)
