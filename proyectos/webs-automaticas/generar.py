"""Genera la landing de muestra de un negocio a partir de negocios/<slug>.json.

Toma el CSS y el sistema de movimiento de plantilla/referencia.html (la vara de calidad del skill
landing-negocio) y le cambia paleta, tipografía, variantes, textos y fotos.

Uso: python generar.py <slug> [<slug> ...]      → sitios/<slug>/index.html
     python generar.py --todos
"""
import html, json, re, shutil, sys, urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
REF = (AQUI / "plantilla" / "referencia.html").read_text(encoding="utf-8")
WOW = AQUI.parent.parent / ".claude" / "skills" / "higgsfield-website-skill" / "assets" / "wow"
ESTUDIO = json.loads((AQUI / "estudio.json").read_text(encoding="utf-8"))

FUENTES = {
    "bricolage": ('"Bricolage Grotesque"', "bricolage.woff2", "200 800"),
    "fraunces": ('"Fraunces"', "fraunces.woff2", "100 900"),
    "unbounded": ('"Unbounded"', "unbounded.woff2", "200 900"),
}

TXT = {
    "es": {"nav": ["Servicios", "Opiniones", "Ubicación"], "razones": "Por qué nos eligen", "visita": "Así es tu primera visita",
           "donde": "Dónde estamos", "ver_mapa": "Ver el mapa aquí", "abrir_mapa": "Abrir en Google Maps", "nombre": "Tu nombre",
           "nombre_ph": "¿Cómo te llamas?", "llamar": "Llamar al", "cta_wa": "Escríbenos por WhatsApp", "cta": "Haz tu pedido",
           "aviso": "Vista previa privada · propuesta de diseño para {n}, preparada por {e}. Usamos su logo y sus fotos solo para mostrársela: no es el sitio oficial ni se comercializa.",
           "pie": "Vista previa de diseño preparada por {e} · no es el sitio oficial.", "foto": "Foto ilustrativa"},
    "es-AR": {"nav": ["Servicios", "Opiniones", "Ubicación"], "razones": "Por qué nos eligen", "visita": "Así es tu primera visita",
              "donde": "Dónde estamos", "ver_mapa": "Ver el mapa acá", "abrir_mapa": "Abrir en Google Maps", "nombre": "Tu nombre",
              "nombre_ph": "¿Cómo te llamás?", "llamar": "Llamar al", "cta_wa": "Escribinos por WhatsApp", "cta": "Pedí tu turno",
              "aviso": "Vista previa privada · propuesta de diseño para {n}, preparada por {e}. Usamos su logo y sus fotos solo para mostrársela: no es el sitio oficial ni se comercializa.",
              "pie": "Vista previa de diseño preparada por {e} · no es el sitio oficial.", "foto": "Foto ilustrativa"},
    "en": {"nav": ["Services", "Reviews", "Location"], "razones": "Why people choose us", "visita": "How it works",
           "donde": "Find us", "ver_mapa": "Show the map here", "abrir_mapa": "Open in Google Maps", "nombre": "Your name",
           "nombre_ph": "What's your name?", "llamar": "Call", "cta_wa": "Message us on WhatsApp", "cta": "Book now",
           "aviso": "Private preview · design proposal for {n}, prepared by {e}. Your logo and photos are used only to show it to you: not the official website and not for sale.",
           "pie": "Design preview prepared by {e} · not the official website.", "foto": "Illustrative photo"},
}

ICONOS = {  # íconos de línea 24x24, trazo 1.8
    "diente": '<path pathLength="1" d="M7 3c-2 0-3 2-3 4 0 3 1 5 1.5 8S6 21 8 21s2-4 4-4 2 4 4 4 2-3 2.5-6S20 10 20 7c0-2-1-4-3-4-2 0-3 1-5 1S9 3 7 3z"/>',
    "implante": '<path pathLength="1" d="M8 3h8l-1 6H9z"/><path pathLength="1" d="M10 9v3h4V9M10.5 12l.5 9h2l.5-9"/><path pathLength="1" d="M9 15h6M9.5 18h5"/>',
    "brackets": '<rect pathLength="1" x="3" y="8" width="5" height="8" rx="1.5"/><rect pathLength="1" x="9.5" y="8" width="5" height="8" rx="1.5"/><rect pathLength="1" x="16" y="8" width="5" height="8" rx="1.5"/><path pathLength="1" d="M2 12h20"/>',
    "estrella": '<path pathLength="1" d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.3 6-5.4-3.1-5.4 3.1 1.3-6L3.4 9.3l6-.7z"/>',
    "nene": '<circle pathLength="1" cx="12" cy="7" r="3.5"/><path pathLength="1" d="M5 21c0-4 3-7 7-7s7 3 7 7"/><path pathLength="1" d="M10.5 7.2h.01M13.5 7.2h.01"/>',
    "escudo": '<path pathLength="1" d="M12 3l7 3v5c0 5-3 8.5-7 10-4-1.5-7-5-7-10V6z"/><path pathLength="1" d="M12 9v6M9 12h6"/>',
    "encia": '<path pathLength="1" d="M3 10c3-3 6-4 9-4s6 1 9 4"/><path pathLength="1" d="M6 9v5c0 2 1 3 2 3s2-1 2-3V8M14 8v6c0 2 1 3 2 3s2-1 2-3V9"/>',
    "mandibula": '<path pathLength="1" d="M4 9c0-3 3-6 8-6s8 3 8 6v3c0 5-4 9-8 9s-8-4-8-9z"/><path pathLength="1" d="M8 14c1 1.5 2.5 2 4 2s3-.5 4-2"/>',
    "tarjeta": '<rect pathLength="1" x="3" y="5" width="18" height="14" rx="2.5"/><path pathLength="1" d="M3 10h18M7 15h4"/>',
    "rayos": '<rect pathLength="1" x="3" y="4" width="18" height="14" rx="2"/><path pathLength="1" d="M7 14c1-3 3-5 5-5s4 2 5 5M8 21h8"/>',
    "urgencia": '<circle pathLength="1" cx="12" cy="12" r="9"/><path pathLength="1" d="M12 7v5l3 2"/>',
    "pan": '<path pathLength="1" d="M4 14c0-5 3.5-8 8-8s8 3 8 8v3a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/><path pathLength="1" d="M9 9l1.5 3M13 8l1.5 3.5"/>',
    "pastel": '<path pathLength="1" d="M3 16l9-10 9 10z"/><path pathLength="1" d="M3 16c3 2 15 2 18 0M8 12h8"/>',
    "croqueta": '<rect pathLength="1" x="3" y="9" width="18" height="7" rx="3.5"/><path pathLength="1" d="M7 11.5h.01M11 13h.01M15 11.5h.01"/>',
    "bandeja": '<ellipse pathLength="1" cx="12" cy="16" rx="9" ry="3"/><path pathLength="1" d="M6 15c0-3 2.5-6 6-6s6 3 6 6M12 6v3"/>',
    "fuego": '<path pathLength="1" d="M12 21c-4 0-6-2.5-6-6 0-4 4-6 4-10 3 2 4 4 4 6 1-1 1.5-2 1.5-3 2.5 2 3.5 4.5 3.5 7 0 3.5-3 6-7 6z"/>',
    "sandwich": '<path pathLength="1" d="M3 11c2-4 5-6 9-6s7 2 9 6z"/><path pathLength="1" d="M3 14h18M4 17h16c0 1.5-1 2-2 2H6c-1 0-2-.5-2-2z"/>',
    "plato": '<circle pathLength="1" cx="12" cy="12" r="8"/><circle pathLength="1" cx="12" cy="12" r="4.5"/>',
    "torta": '<path pathLength="1" d="M4 12h16v8H4zM4 16c2 1 4 1 6 0s4-1 6 0 3 1 4 0"/><path pathLength="1" d="M12 12V8M12 5v.5"/>',
    "freno": '<circle pathLength="1" cx="12" cy="12" r="8.5"/><circle pathLength="1" cx="12" cy="12" r="3"/><path pathLength="1" d="M12 3.5v3M20.5 12h-3M12 20.5v-3M3.5 12h3"/>',
    "aire": '<path pathLength="1" d="M3 8h11a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h8"/>',
    "motor": '<path pathLength="1" d="M5 9h3l1-2h5l1 2h2v3h2v-2h2v7h-2v-2h-2v3h-3l-2 2H8v-2H5z"/>',
    "engranaje": '<circle pathLength="1" cx="12" cy="12" r="3"/><path pathLength="1" d="M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "aceite": '<path pathLength="1" d="M4 10h9l3-2 4 1-5 4v6H4z"/><path pathLength="1" d="M20 13c0 1.5-1 2.5-1 3.5a1 1 0 0 0 2 0c0-1-1-2-1-3.5z"/>',
    "bateria": '<rect pathLength="1" x="3" y="7" width="18" height="12" rx="2"/><path pathLength="1" d="M7 7V5M17 7V5M7 13h3M15.5 11.5v3M14 13h3"/>',
}

def mezclar(a, b, t):
    a, b = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))

def paleta(p):
    m, ac, f = p["marca"], p["acento"], p["fondo"]
    return {"crema": f, "papel": mezclar(f, "#ffffff", .7), "linea": mezclar(f, m, .16), "salvia": mezclar(f, m, .10),
            "salvia-2": mezclar(f, m, .2), "verde": m, "verde-hondo": mezclar(m, "#000000", .28), "mostaza": ac,
            "tinta": mezclar(m, "#000000", .62), "tinta-2": mezclar(m, "#555555", .55)}

e = lambda s: html.escape(str(s), quote=True)

def svg_icono(k):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{ICONOS.get(k, ICONOS["estrella"])}</svg>')

ARTE = {  # ilustración grande por giro, cuando no hay foto con licencia
    "dentista": ICONOS["diente"] + '<path d="M17.5 3.5l.6 1.4 1.4.6-1.4.6-.6 1.4-.6-1.4-1.4-.6 1.4-.6z" stroke-width=".9"/>',
    "panaderia": ICONOS["pastel"] + '<path d="M6 19.5c2 1 10 1 12 0" stroke-width="1.2"/>',
    "pan": ICONOS["pan"],
    "cafe": '<path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 10h1.5a2.5 2.5 0 0 1 0 5H16M8 3c0 1 1 1.5 1 2.5S8 7 8 7M12 3c0 1 1 1.5 1 2.5S12 7 12 7"/>',
    "taller": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.4 2.4-2.6-.6-.6-2.6z"/>',
}

def arte(n, vertical):
    p = paleta(n["paleta"])
    icono = ARTE.get(n.get("arte", n["giro"]), ICONOS["estrella"])
    vb = "0 0 400 520" if vertical else "0 0 400 500"
    return (f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice" style="width:100%;height:100%;display:block;background:{p["salvia"]}" role="img" aria-label="{e(n["nombre"])}">'
            f'<circle cx="300" cy="120" r="150" fill="{p["mostaza"]}" opacity=".9"/>'
            f'<rect x="-40" y="330" width="300" height="300" rx="60" fill="{p["salvia-2"]}" transform="rotate(-12 110 480)"/>'
            f'<g transform="translate(60 90) scale(12)" fill="none" stroke="{p["verde"]}" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round">{icono}</g>'
            f'<text x="34" y="488" font-family="ui-sans-serif,system-ui" font-size="22" font-weight="700" fill="{p["verde"]}">{e(n["nombre"])}</text></svg>')

def mosaico(n):
    """Ilustración para la sección de servicios: los íconos de SUS servicios en grilla, distinta de la portada."""
    p = paleta(n["paleta"])
    celdas = []
    for i, (ico, _, _) in enumerate(n["servicios"][:6]):
        x, y = 40 + (i % 2) * 170, 60 + (i // 2) * 290
        fondo = p["mostaza"] if i in (1, 4) else p["papel"]
        celdas.append(f'<rect x="{x}" y="{y}" width="150" height="250" rx="28" fill="{fondo}"/>'
                      f'<g transform="translate({x + 27} {y + 77}) scale(4)" fill="none" stroke="{p["verde"]}" stroke-width="1.6" '
                      f'stroke-linecap="round" stroke-linejoin="round">{ICONOS.get(ico, ICONOS["estrella"])}</g>')
    return (f'<svg viewBox="0 0 400 940" preserveAspectRatio="xMidYMid slice" style="width:100%;height:100%;display:block;'
            f'background:{p["salvia"]}" role="img" aria-label="{e(n["servicios_titulo"])}">{"".join(celdas)}</svg>')

def css_de(n):
    css = re.search(r"<style>(.*?)</style>", REF, re.S).group(1)
    fam, archivo, pesos = FUENTES[n.get("fuente", "bricolage")]
    css = re.sub(r"@font-face\{[^}]*\}", f'@font-face{{font-family:{fam};font-style:normal;font-weight:{pesos};font-display:swap;src:url(fonts/{archivo}) format("woff2")}}', css, count=1)
    pal = paleta(n["paleta"])
    raiz = "".join(f"--{k}:{v};" for k, v in pal.items())
    css = re.sub(r":root\{.*?\n\}", ":root{" + raiz + f'--disp:{fam},ui-sans-serif,system-ui,sans-serif;'
                 '--sans:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;--ease:cubic-bezier(.16,1,.3,1);\n}', css, count=1, flags=re.S)
    for viejo, t in (("#eef3ef", .06), ("#d9e4dc", .25), ("#d5e2d8", .3), ("#cfdcd3", .34)):
        css = css.replace(viejo, mezclar(pal["papel"], pal["verde"], t) if t > .1 else mezclar("#ffffff", pal["verde"], t))
    flota = "#1f7a46" if n["contacto"]["modo"] == "whatsapp" else pal["verde"]
    css = css.replace("background:#1f7a46", f"background:{flota}")
    css += ("\n.google .nota b{font-size:34px}.google .cuantas{max-width:16ch}"
            ".chips-extra{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px;list-style:none}"
            ".chips-extra li{padding:8px 16px;border-radius:999px;background:var(--papel);border:1px solid var(--linea);font-size:15px}"
            ".citas cite{font-style:normal}.resumen{color:var(--tinta-2)}"
            ".flota{bottom:calc(84px + env(safe-area-inset-bottom,0px))}.barra .btn,.marca b{white-space:nowrap}"
            ".frase-sec{padding:clamp(56px,9vw,120px) 20px}.frase{font-family:var(--disp);font-weight:600;font-size:clamp(28px,4.4vw,58px);line-height:1.08;letter-spacing:-.02em;max-width:22ch;color:var(--verde);text-wrap:balance}"
            ".frase .w{display:inline-block;margin-right:.24em}"
            ".escena-zoom{background:var(--crema)}"
            "[data-wow=zoom] .wow-stage>img{clip-path:inset(calc((1 - var(--p,1))*12%) calc((1 - var(--p,1))*9%) round calc((1 - var(--p,1))*28px))!important}"
            ".credito-escena{position:absolute;right:12px;bottom:12px;z-index:2;font-size:12px;padding:4px 10px;border-radius:99px;background:rgba(0,0,0,.55);color:#fff}"
            ".flota{transition:transform .35s var(--ease),opacity .35s}.flota.oculta{transform:translateY(120px);opacity:0;pointer-events:none}"
            ".visita-steps [data-wow=steps]{margin-top:28px}.visita-steps .wow-media{border-radius:28px;overflow:hidden}"
            ".visita-steps [data-step]{padding:0 4px}.visita-steps [data-step] .n{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--verde);color:#fff;font-weight:800;margin-bottom:12px}"
            ".visita-steps [data-step] h3{font-family:var(--disp);font-size:clamp(24px,2.6vw,34px);line-height:1.1;margin-bottom:8px}"
            ".foto [data-wow=curtain] img{height:100%;object-fit:cover}"
            "[data-wow=curtain]{clip-path:inset(0 0 38% 0)}[data-wow=curtain].is-in{clip-path:inset(0)}"
            ".sellos{display:flex;gap:14px;align-items:center;margin-top:18px}.sellos img{height:72px;width:auto}"
            ".marca .logo{height:46px;width:auto;max-width:190px;object-fit:contain;display:block}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}"
            ".menu-movil{display:none;position:relative}.menu-movil summary{list-style:none;cursor:pointer;font-weight:700;padding:10px 14px;border:1px solid var(--linea);border-radius:999px;min-height:44px;display:flex;align-items:center}"
            ".menu-movil summary::-webkit-details-marker{display:none}.menu-movil div{position:absolute;right:0;top:calc(100% + 8px);background:var(--papel);border:1px solid var(--linea);border-radius:18px;padding:8px;display:grid;min-width:220px;box-shadow:0 18px 40px -18px rgba(0,0,0,.35);z-index:20}"
            ".menu-movil div a{padding:12px 14px;border-radius:12px;color:var(--tinta);text-decoration:none;font-weight:600}@media(max-width:900px){.menu-movil{display:block}}"
            ".cifras{padding:clamp(40px,6vw,72px) 20px;background:var(--verde);color:#fff}.cifras ul{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:24px}"
            ".cifras b{display:block;font-family:var(--disp);font-size:clamp(40px,5vw,68px);line-height:1;color:var(--acento);font-variant-numeric:tabular-nums}.cifras span{display:block;margin-top:8px;opacity:.88;max-width:20ch}"
            "@media(max-width:700px){.cifras ul{grid-template-columns:1fr 1fr;gap:28px 16px}}"
            ".caras-s{display:flex;margin:8px 0 6px}.caras-s img{width:40px;height:40px;border-radius:50%;object-fit:cover;object-position:50% 30%;border:2px solid #fff;margin-left:-9px}.caras-s img:first-child{margin-left:0}"
            ".servicios .lista a{display:contents;color:inherit;text-decoration:none}.servicios .lista li:has(a):hover b{color:var(--verde);text-decoration:underline}"
            "main>.coberturas,main>.galeria,main>.equipo{padding-top:clamp(56px,8vw,104px);padding-bottom:clamp(24px,3vw,40px)}"
            ".citas{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:32px}"
            ".mapa iframe{position:absolute;inset:0;width:100%;height:100%;border:0}.mapa{position:relative;overflow:hidden}"
            ".cascada.espera>*{opacity:0;transform:translateY(14px);transition:opacity .5s var(--ease),transform .5s var(--ease)}.cascada.va>*{opacity:1;transform:none}"
            ".pie{background:var(--verde);color:#fff;padding:56px 20px 28px}.pie .wrap{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:28px;align-items:start}"
            ".pie b{display:block;margin-bottom:10px;font-family:var(--disp);font-size:18px}.pie a{color:#fff;display:block;padding:4px 0;min-height:32px}.pie address{font-style:normal;opacity:.9;margin-bottom:8px}"
            ".pie ul{list-style:none;opacity:.9}.pie .aviso-pie{display:block;margin-top:36px;padding-top:18px;border-top:1px solid rgba(255,255,255,.2);font-size:13px;opacity:.75}"
            "@media(min-width:1201px){.escena .google.con-caras{top:auto!important;bottom:-36px!important;left:-48px!important;right:auto!important;max-width:300px}}"
            "[data-opiniones] .citas svg{position:static!important;display:block;margin:0 0 12px!important;transform:none!important}"
            "[data-opiniones] .citas{display:grid;grid-template-columns:1.5fr 1fr;gap:56px;align-items:end}[data-opiniones] .citas li{border:0!important;margin:0!important;padding:0!important}"
            "[data-opiniones] .citas li+li{border-left:1px solid var(--linea)!important;padding-left:40px!important}@media(max-width:800px){[data-opiniones] .citas{grid-template-columns:1fr;gap:32px}[data-opiniones] .citas li+li{border-left:0!important;padding-left:0!important;border-top:1px solid var(--linea)!important;padding-top:24px!important}}"
            "html,body{overflow-x:clip}nav[hidden]{display:none!important}@media(max-width:560px){.barra .wrap>.btn{display:none}.barra .wrap{gap:10px}}"
            ".google,.agenda form,.menu-movil div,.barra.scrolled{box-shadow:none!important}.google{border:1px solid var(--linea)}"
            ".banda{padding:0}.banda figure{margin:0;position:relative;height:clamp(260px,52vw,620px);overflow:hidden}.banda img{width:100%;height:100%;object-fit:cover;display:block}"
            ".historia .wrap{display:grid;grid-template-columns:auto 1fr;gap:clamp(20px,4vw,56px);align-items:center}.anio{font-family:var(--disp);font-weight:700;font-size:clamp(64px,10vw,140px);line-height:.9;color:var(--verde);letter-spacing:-.04em}"
            ".htexto{font-size:clamp(19px,1.8vw,23px);line-height:1.5;max-width:58ch}.hfirma{margin-top:10px;color:var(--tinta-2);font-weight:600}"
            ".coberturas{background:var(--papel);border-top:1px solid var(--linea)}.cab-cob{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:16px}"
            ".lista-cob{list-style:none;columns:4 190px;column-gap:28px;margin:22px 0 14px}.lista-cob li{break-inside:avoid;padding:7px 0;border-bottom:1px solid var(--linea);font-size:15px}.lista-cob li.no{display:none}"
            ".filtro{display:grid;gap:4px;font-size:14px;color:var(--tinta-2)}.filtro input{font:16px var(--sans);padding:10px 14px;border-radius:12px;border:1px solid var(--linea);min-width:220px;background:#fff;color:var(--tinta)}"
            ".grilla-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px;margin-top:22px}.grilla-g figure{margin:0;border-radius:20px;overflow:hidden;position:relative}"
            ".grilla-g img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}.grilla-g figcaption{position:absolute;left:12px;bottom:12px;background:rgba(0,0,0,.55);color:#fff;font-size:13px;padding:4px 10px;border-radius:99px}"
            ".mosaico-eq{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));gap:10px;margin-top:22px}.mosaico-eq img{width:100%;height:auto;aspect-ratio:1;object-fit:cover;object-position:50% 30%;border-radius:50%;background:var(--salvia)}"
            ".mas-eq{display:inline-block;margin-top:22px;font-weight:700;color:var(--verde);min-height:44px;padding-top:10px}@media(max-width:600px){.mosaico-eq{grid-template-columns:repeat(5,1fr);gap:6px}}"
            ".lista-eq{list-style:none;columns:3 240px;column-gap:28px;margin-top:20px}.lista-eq li{break-inside:avoid;padding:6px 0;border-bottom:1px solid var(--linea);font-size:15px}"
            ".ya-paciente{margin-top:18px;font-size:15px}.ya-paciente a{color:inherit;font-weight:700}"
            "@media(max-width:600px){.historia .wrap{grid-template-columns:1fr}.lista-cob{columns:2;column-gap:16px}.lista-cob li{font-size:14px}.lista-eq{columns:1}}"
            "@media(max-width:900px){.sellos{order:99;justify-content:center;margin-top:20px}}"
            "@media(max-width:1200px){.escena{padding:0!important}.escena .google{position:relative!important;left:auto!important;right:auto!important;top:auto!important;bottom:auto!important;margin:14px auto 0 0;width:max-content;max-width:calc(100% - 32px);z-index:2}}"
            "@media(max-width:700px){.visita-steps [data-wow=steps] .wow-media{top:64px;height:42vh}.visita-steps [data-step]{min-height:42vh}.frase{max-width:none}.escena-zoom{--len:150vh!important}}")
    if n.get("fuente") == "unbounded":
        css += "@media(max-width:600px){.portada h1{font-size:clamp(28px,8vw,40px)}.marca b{font-size:15px}.barra .btn{font-size:14px}}"
    return css

def sprite():
    return re.search(r'<svg width="0" height="0".*?</svg>', REF, re.S).group(0)

def pie(n, t):
    """Pie completo: datos, horario, páginas y redes (regla 12 de CAMINO-AL-10)."""
    c = n["contacto"]
    paginas = "".join(f'<a href="{e(h)}">{e(tx)}</a>' for tx, h in n.get("menu", []))
    redes = "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(r)}</a>' for r, u in n.get("redes", []))
    horario = "".join(f"<li>{e(a)}: {e(b)}</li>" for a, b in n["horario"])
    mail = f'<a href="mailto:{e(c["mail"])}">{e(c["mail"])}</a>' if c.get("mail") else ""
    return (f'<footer class="pie"><div class="wrap"><div><b>{e(n["nombre"])}</b><address>{"<br>".join(e(x) for x in n["direccion"])}</address>'
            f'<a href="tel:{e(c["tel"])}">{e(c["tel_ver"])}</a>{mail}</div><div><b>Horario</b><ul>{horario}</ul></div>'
            + (f'<nav aria-label="Páginas"><b>Páginas</b>{paginas}</nav>' if paginas else "")
            + (f'<div class="redes"><b>Seguinos</b>{redes}</div>' if redes else "")
            + f'</div><p class="aviso-pie wrap">{e(t["pie"].format(e=ESTUDIO["nombre"]))}</p></footer>')

def generar(slug):
    n = json.loads((AQUI / "negocios" / f"{slug}.json").read_text(encoding="utf-8"))
    t = TXT[n["idioma"]]
    c = n["contacto"]
    lang = "en" if n["idioma"] == "en" else "es"
    dest = AQUI / "sitios" / slug
    (dest / "fonts").mkdir(parents=True, exist_ok=True)
    fam, archivo, _ = FUENTES[n.get("fuente", "bricolage")]
    shutil.copy(AQUI / "plantilla" / "fonts" / archivo, dest / "fonts" / archivo)
    fotos = json.loads((dest / "fotos.json").read_text(encoding="utf-8")) if (dest / "fotos.json").exists() else []
    portada = next((f for f in fotos if f["rol"] == "portada"), None)
    contenido = next((f for f in fotos if f["rol"] == "contenido"), None)
    ambiente = next((f for f in fotos if f["rol"] == "ambiente"), None)
    firma = n.get("firma", "zoom")
    (dest / "css").mkdir(exist_ok=True); (dest / "js").mkdir(exist_ok=True)
    shutil.copy(WOW / "wow.css", dest / "css" / "wow.css"); shutil.copy(WOW / "wow.js", dest / "js" / "wow.js")
    v = n["variantes"]
    tel_btn = f'<a class="btn linea" href="tel:{e(c["tel"])}">{t["llamar"]} {e(c["tel_ver"])}</a>'
    wa_ico = '<svg aria-hidden="true"><use href="#wa"/></svg>'
    mapa_url = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(n["mapa_q"])
    marca_svg = (f'<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="10" fill="{n["paleta"]["marca"]}"/>'
                 f'<text x="16" y="21.5" text-anchor="middle" font-family={fam.replace(chr(34), chr(39))} font-weight="800" font-size="15" fill="{n["paleta"]["acento"]}">{e(n["corto"][0].upper())}</text></svg>')

    marca_html = (f'<img class="logo" src="{e(n["logo"])}" alt="{e(n["nombre"])}" height="{n.get("logo_alto", 46)}" style="height:{n.get("logo_alto", 46)}px"><span class="sr">{e(n["nombre"])}</span>' if n.get("logo")
                  else f'{marca_svg}<span><b>{e(n["corto"])}</b><small>{e(n["sub"])}</small></span>')
    menu_html = ""
    if n.get("menu"):
        lk = "".join(f'<a href="{e(h)}">{e(tx)}</a>' for tx, h in n["menu"])
        menu_html = f'<nav aria-label="Secciones">{lk}</nav><details class="menu-movil"><summary>Menú</summary><div>{lk}</div></details>'
    def img(f, clase_w, alto, prio):
        if not f:
            return arte(n, alto > 950) if prio else mosaico(n)
        atr = 'fetchpriority="high"' if prio else 'loading="lazy"'
        return f'<img src="{e(f["archivo"])}" width="{clase_w}" height="{alto}" alt="{e(f["alt"])}" {atr} decoding="async">'

    aviso_ia = "Illustrative image generated with AI" if n["idioma"] == "en" else "Imagen ilustrativa generada con IA"
    propia = "Photo from their current website" if n["idioma"] == "en" else "Foto de su sitio actual"
    cred = lambda f: ((aviso_ia if f.get("licencia") == "Higgsfield" else propia if f.get("licencia") == "propia" else f'{t["foto"]} · {e(f["autor"])} ({e(f["licencia"])})') if f else "")
    partes = []
    partes.append(f'<div class="aviso">{e(t["aviso"].format(n=n["nombre"], e=ESTUDIO["nombre"]))}</div>')
    partes.append(f'''<header class="barra"><div class="wrap">
  <a class="marca" href="#">{marca_html}</a>{menu_html}
  {'' if n.get("menu") else ''}<nav aria-label="Secciones"{' hidden' if n.get("menu") else ''}><a href="#servicios">{t["nav"][0]}</a>{'<a href="#coberturas">Obras sociales</a>' if n.get("coberturas") else ''}{'<a href="#opiniones">' + t["nav"][1] + '</a>' if n["opiniones"] else ''}<a href="#ubicacion">{t["nav"][2]}</a></nav>
  <a class="btn verde" href="#cita">{wa_ico if c["modo"] == "whatsapp" else ""}{e(n.get("cta", t["cta"]))}</a>
</div></header>''')
    datos = "".join(f"<li>{e(x)}</li>" for x in n["etiquetas"])
    sellos = "".join(f'<img src="{e(x["archivo"])}" alt="{e(x["alt"])}" height="72" loading="lazy">' for x in n.get("sellos", []))
    sellos = f'<div class="sellos">{sellos}</div>' if sellos else ""
    partes.append(f'''<main><section class="portada"><div class="wrap">
  <div class="texto">
    <h1><span class="l"><span>{e(n["titular"][0])}</span></span><span class="l fina"><span>{e(n["titular"][1])}</span></span></h1>
    <p class="bajada">{e(n["bajada"])}</p>
    <div class="acciones"><a class="btn verde" href="#cita">{wa_ico if c["modo"] == "whatsapp" else ""}{e(t["cta_wa"] if c["modo"] == "whatsapp" else n["form"]["titulo"])}</a>{tel_btn}</div>
    <ul class="datos">{datos}</ul>{sellos}
  </div>
  <div class="escena">
    <div class="arco">{img(portada, 560, 900, True)}{'<span class="credito">' + cred(portada) + '</span>' if portada else ''}</div>
    <div class="google{' con-caras' if n["sello"].get("caras") else ''}"><span class="fuente">{e(n["sello"].get("fuente", n["nombre"]))}</span>{('<span class="caras-s">' + "".join(f'<img src="{e(x)}" alt="" width="40" height="40">' for x in n["sello"]["caras"]) + '</span>') if n["sello"].get("caras") else ''}<span class="nota"><b>{e(n["sello"]["grande"])}</b></span><span class="cuantas">{e(n["sello"]["chico"])}</span></div>
  </div>
</div></section>''')
    razones = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in n["razones"])
    partes.append(f'<section class="razones"><div class="wrap"><h2>{t["razones"]}</h2><ol>{razones}</ol></div></section>')
    if n.get("cifras"):
        cf = "".join(f'<li><b data-cuenta="{e(a)}">{e(a)}</b><span>{e(b)}</span></li>' for a, b in n["cifras"])
        partes.append(f'<section class="cifras"><div class="wrap"><ul>{cf}</ul></div></section>')
    if n.get("frase"):
        partes.append(f'<section class="frase-sec"><div class="wrap"><p class="frase" data-wow="words">{e(n["frase"])}</p></div></section>')
    if firma == "banda" and ambiente:
        partes.append(f'<section class="banda"><figure data-wow="curtain"><img src="{e(ambiente["archivo"])}" alt="{e(ambiente["alt"])}" loading="lazy" decoding="async">'
                      f'<span class="credito-escena">{cred(ambiente)}</span></figure></section>')
    if n.get("historia"):
        h = n["historia"]
        partes.append(f'<section class="historia"><div class="wrap"><p class="anio">{e(h["anio"])}</p><div><p class="htexto">{e(h["texto"])}</p>'
                      + (f'<p class="hfirma">{e(h["firma"])}</p>' if h.get("firma") else "") + '</div></div></section>')
    if firma == "zoom" and ambiente:
        partes.append(f'<section class="wow-pin escena-zoom" data-wow="zoom" style="--len:190vh" aria-label="{e(ambiente["alt"])}"><div class="wow-stage">'
                      f'<img src="{e(ambiente["archivo"])}" alt="{e(ambiente["alt"])}" loading="lazy" decoding="async">'
                      f'<span class="credito-escena">{cred(ambiente)}</span></div></section>')
    sl = n.get("servicios_link")
    servs = "".join((f'<li><a href="{e(sl)}">{svg_icono(i)}<b>{e(a)}</b><span>{e(b)}</span></a></li>' if sl else f"<li>{svg_icono(i)}<b>{e(a)}</b><span>{e(b)}</span></li>") for i, a, b in n["servicios"])
    extra = f'<a class="mas-eq" href="{e(sl)}">Ver cada especialidad y quién la atiende →</a>' if sl else ""
    if n.get("chips_extra"):
        extra += f'<p class="sub" style="margin-top:28px"><b>{e(n["chips_extra"]["titulo"])}</b></p><ul class="chips-extra">' + "".join(f"<li>{e(x)}</li>" for x in n["chips_extra"]["items"]) + "</ul>"
    partes.append(f'''<section class="servicios" id="servicios"><div class="wrap">
  <figure class="foto"><div data-wow="curtain" style="height:100%">{img(contenido, 800, 1000, False).replace(' loading="lazy"', '')}</div>{'<figcaption>' + cred(contenido) + '</figcaption>' if contenido else ''}</figure>
  <div><h2>{e(n["servicios_titulo"])}</h2><p class="sub">{e(n["servicios_sub"])}</p><ul class="lista">{servs}</ul>{extra}</div>
</div></section>''')
    if n.get("coberturas"):
        cb = n["coberturas"]
        items = "".join(f"<li>{e(x)}</li>" for x in cb["items"])
        busca = ('<label class="filtro"><span>Buscá la tuya</span><input type="search" id="buscar-cobertura" placeholder="Ej.: IAPOS" autocomplete="off"></label>'
                 if len(cb["items"]) > 12 else "")
        partes.append(f'<section class="coberturas" id="coberturas"><div class="wrap"><div class="cab-cob"><h2>{e(cb["titulo"])}</h2>{busca}</div>'
                      f'<ul class="lista-cob" id="lista-cob">{items}</ul><p class="sub">{e(cb.get("nota", ""))}</p></div></section>')
    if n.get("galeria"):
        gl = n["galeria"]
        fotos_g = "".join(f'<figure data-wow="curtain"><img src="{e(a)}" alt="{e(b)}" loading="lazy" decoding="async"><figcaption>{e(b)}</figcaption></figure>' for a, b in gl["items"])
        partes.append(f'<section class="galeria"><div class="wrap"><h2>{e(gl["titulo"])}</h2><div class="grilla-g cascada">{fotos_g}</div><p class="sub">{e(gl.get("fuente", ""))}</p></div></section>')
    if n.get("equipo"):
        eq = n["equipo"]
        if eq.get("fotos"):
            caras = "".join(f'<li><img src="{e(f)}" alt="{e(nm)}, {e(es)}" title="{e(nm)} · {e(es)}" loading="lazy" width="120" height="120"></li>' for f, nm, es in eq["fotos"])
            partes.append(f'<section class="equipo"><div class="wrap"><h2>{e(eq["titulo"])}</h2><ul class="mosaico-eq cascada">{caras}</ul>'
                          f'<a class="mas-eq" href="{e(eq.get("link", "#"))}">Conocé a cada profesional, su especialidad y matrícula →</a></div></section>')
        else:
            partes.append(f'<section class="equipo"><div class="wrap"><h2>{e(eq["titulo"])}</h2><ul class="lista-eq">' + "".join(f"<li>{e(x)}</li>" for x in eq["items"]) + '</ul></div></section>')
    pasos = "".join(f'<li><span class="n" aria-hidden="true">{i}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(n["pasos"], 1))
    fotos_pasos = [f for f in (contenido, ambiente, portada) if f]
    if firma == "steps" and len(fotos_pasos) == 3:
        medias = "".join(f'<img src="{e(f["archivo"])}" alt="{e(f["alt"])}" loading="lazy" decoding="async">' for f in fotos_pasos)
        medias += f'<span class="credito-escena is-on">{aviso_ia if any(f.get("licencia") == "Higgsfield" for f in fotos_pasos) else propia}</span>'
        arts = "".join(f'<article data-step><span class="n" aria-hidden="true">{i}</span><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i, (a, b) in enumerate(n["pasos"], 1))
        partes.append(f'<section class="visita visita-steps"><div class="wrap"><h2>{e(n.get("visita_titulo", t["visita"]))}</h2><div data-wow="steps"><div class="wow-media">{medias}</div><div>{arts}</div></div></div></section>')
    else:
        partes.append(f'<section class="visita"><div class="wrap"><h2>{e(n.get("visita_titulo", t["visita"]))}</h2><ol class="pasos">{pasos}</ol></div></section>')
    if n["opiniones"]:
        citas = "".join(f'<li><svg aria-hidden="true"><use href="#comillas"/></svg><blockquote>{e(q)}</blockquote><cite>{e(a)}</cite></li>' for q, a in n["opiniones"][:3])
        partes.append(f'''<section class="opiniones" id="opiniones"><div class="wrap"><h2>{e(n["opiniones_titulo"])}</h2>
  <p class="resumen">{e(n["opiniones_fuente"])}</p><ul class="citas">{citas}</ul></div></section>''')
    fs = []
    for i, (leyenda, campo, opciones) in enumerate(n["form"]["preguntas"]):
        chips = "".join(f'<input type="radio" name="{campo}" id="{campo}{j}" value="{e(o.lower() if n["idioma"] != "en" else o.lower())}"{" checked" if j == 0 else ""}><label for="{campo}{j}">{e(o)}</label>' for j, o in enumerate(opciones))
        fs.append(f'<fieldset><legend>{e(leyenda)}</legend><div class="chips">{chips}</div></fieldset>')
    te = n.get("turnos_existentes")
    extra_agenda = f'<p class="ya-paciente">{e(te["texto"])} <a href="{e(te["link"])}" target="_blank" rel="noopener">{e(te["boton"])} ↗</a></p>' if te else ""
    horario_corto = n.get("horario_corto") or " · ".join(f"{a} {b}" for a, b in n["horario"][:2])
    partes.append(f'''<section class="agenda" id="cita"><div class="wrap">
  <div><h2>{e(n["form"]["titulo"])}</h2><p class="sub">{e(n["form"]["sub"])}</p>
    <ul class="contacto"><li>{e(horario_corto)}</li><li><a href="tel:{e(c["tel"])}">{e(c["tel_ver"])}</a></li></ul>{extra_agenda}</div>
  <form id="form-cita">{"".join(fs)}
    <label class="campo"><span>{t["nombre"]}</span><input name="nombre" autocomplete="given-name" placeholder="{e(t["nombre_ph"])}"></label>
    <button type="submit">{wa_ico if c["modo"] == "whatsapp" else ""}{e(n["form"]["boton"])}</button>
  </form>
</div></section>''')
    horario = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in n["horario"])
    direccion = "<br>".join(e(x) for x in n["direccion"])
    partes.append(f'''<section class="lugar" id="ubicacion"><div class="wrap">
  <div><h2>{t["donde"]}</h2><address>{direccion}</address><ul class="horario">{horario}</ul>
    <p><a href="tel:{e(c["tel"])}">{e(c["tel_ver"])}</a></p></div>
  <div class="mapa" id="mapa">
    <div class="marca-mapa"><svg class="pin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 22s7-6.3 7-12a7 7 0 1 0-14 0c0 5.7 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>
      <div class="botones"><button type="button" id="ver-mapa">{t["ver_mapa"]}</button><a href="{e(mapa_url)}" target="_blank" rel="noopener">{t["abrir_mapa"]}</a></div></div>
  </div>
</div></section></main>''')
    partes.append(pie(n, t))
    if c["modo"] == "whatsapp":
        partes.append(f'<a class="flota" href="https://wa.me/{c["wa"]}" aria-label="{e(t["cta_wa"])}">{wa_ico}</a>')
    else:
        partes.append(f'<a class="flota" href="tel:{e(c["tel"])}" aria-label="{e(t["llamar"])} {e(c["tel_ver"])}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true" style="width:26px;height:26px"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></a>')

    plantilla = json.dumps(n["form"]["plantilla"], ensure_ascii=False)
    destino_js = (f"'https://wa.me/{c['wa']}?text=' + encodeURIComponent(txt)" if c["modo"] == "whatsapp"
                  else f"'mailto:{c['mail']}?subject=' + encodeURIComponent({json.dumps(n['form']['titulo'], ensure_ascii=False)}) + '&body=' + encodeURIComponent(txt)")
    script = f'''<script>
document.getElementById('form-cita').addEventListener('submit', function (ev) {{
  ev.preventDefault();
  var d = new FormData(this), txt = {plantilla};
  d.forEach(function (val, k) {{ txt = txt.replace('{{' + k + '}}', (val || '').trim()); }});
  txt = txt.replace(/\\s*(soy|I'm)\\s*\\./, '').replace('{{nombre}}', '');
  location.href = {destino_js};
}});
if ('IntersectionObserver' in window) {{
  var ob = new IntersectionObserver(function (es) {{ es.forEach(function (x) {{ if (x.isIntersecting) {{ x.target.classList.add('is-in'); ob.unobserve(x.target); }} }}); }}, {{ rootMargin: '0px 0px 20% 0px' }});
  document.querySelectorAll('[data-wow=curtain]').forEach(function (el) {{ ob.observe(el); }});
}} else document.querySelectorAll('[data-wow=curtain]').forEach(function (el) {{ el.classList.add('is-in'); }});
var bc = document.getElementById('buscar-cobertura');
if (bc) bc.addEventListener('input', function () {{
  var q = this.value.trim().toLowerCase();
  document.querySelectorAll('#lista-cob li').forEach(function (li) {{ li.classList.toggle('no', q && li.textContent.toLowerCase().indexOf(q) < 0); }});
}});
var flota = document.querySelector('.flota'), portada = document.querySelector('.portada');
if (flota && portada && 'IntersectionObserver' in window) {{
  flota.classList.add('oculta');
  new IntersectionObserver(function (es) {{ flota.classList.toggle('oculta', es[0].isIntersecting); }}, {{ threshold: 0.35 }}).observe(portada);
}}
function verMapa() {{
  if (document.querySelector('#mapa iframe')) return;
  var f = document.createElement('iframe');
  f.src = 'https://www.google.com/maps?q={urllib.parse.quote(n["mapa_q"])}&output=embed';
  f.title = {json.dumps(n["nombre"], ensure_ascii=False)};
  f.loading = 'lazy';
  document.getElementById('mapa').appendChild(f);
  document.querySelector('.marca-mapa').hidden = true;
}}
document.getElementById('ver-mapa').addEventListener('click', verMapa);
if ('IntersectionObserver' in window) new IntersectionObserver(function (es, o) {{ if (es[0].isIntersecting) {{ verMapa(); o.disconnect(); }} }}, {{ rootMargin: '400px' }}).observe(document.getElementById('mapa'));
document.querySelectorAll('[data-cuenta]').forEach(function (el) {{
  var fin = parseInt(el.dataset.cuenta, 10), desde = fin > 1000 ? fin - 40 : 0;
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  el.textContent = desde;
  new IntersectionObserver(function (es, o) {{ if (!es[0].isIntersecting) return; o.disconnect(); var t0 = performance.now();
    (function paso(t) {{ var k = Math.min(1, (t - t0) / 1100); el.textContent = Math.round(desde + (fin - desde) * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(paso); }})(t0); }}, {{ threshold: .6 }}).observe(el);
}});
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) document.querySelectorAll('.cascada').forEach(function (g) {{
  g.classList.add('espera'); [].forEach.call(g.children, function (c, i) {{ c.style.transitionDelay = Math.min(i, 12) * 45 + 'ms'; }});
  new IntersectionObserver(function (es, o) {{ if (es[0].isIntersecting) {{ g.classList.add('va'); o.disconnect(); }} }}, {{ rootMargin: '0px 0px -10% 0px' }}).observe(g);
}});
</script>'''
    precarga = f'<link rel="preload" as="image" fetchpriority="high" href="{e(portada["archivo"])}">' if portada else ""
    doc = f'''<!DOCTYPE html>
<html lang="{lang}" data-portada="{v["portada"]}" data-razones="{v["razones"]}" data-opiniones="{v["opiniones"]}" data-servicios="{v["servicios"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(n["nombre"])} · {e(n["titular"][1].rstrip("."))}</title>
<meta name="description" content="{e(n["desc"])}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{n["paleta"]["fondo"]}">
<link rel="icon" href="data:image/svg+xml,{urllib.parse.quote(marca_svg)}">
<link rel="preload" href="fonts/{archivo}" as="font" type="font/woff2" crossorigin>
{precarga}
<link rel="stylesheet" href="css/wow.css">
<style>{css_de(n)}</style>
</head>
<body>
{sprite()}
{chr(10).join(partes)}
{script}
<script src="js/wow.js" defer></script>
</body>
</html>'''
    (dest / "index.html").write_text(doc, encoding="utf-8")
    (dest / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
    print(f"  ✓ {slug} → sitios/{slug}/index.html")

if __name__ == "__main__":
    slugs = [p.stem for p in (AQUI / "negocios").glob("*.json")] if sys.argv[1:] == ["--todos"] else sys.argv[1:]
    for s in slugs:
        generar(s)
