"""Web del estudio (Ancla Studio) → sitios/index.html. Los datos de contacto salen de estudio.json.

Uso: python estudio.py
Campos opcionales en estudio.json: whatsapp (solo números, con código de país), mail, instagram (usuario sin @).
Si falta alguno, ese botón no aparece. La página NO muestra demos de clientes: son privadas hasta que compren.
"""
import json, shutil, urllib.parse
from html import escape as e
from pathlib import Path

AQUI = Path(__file__).resolve().parent
S = AQUI / "sitios"
E = json.loads((AQUI / "estudio.json").read_text(encoding="utf-8"))

(S / "fonts").mkdir(exist_ok=True)
for f in ("fraunces.woff2", "bricolage.woff2"):
    origen = next(S.glob(f"*/fonts/{f}"))
    shutil.copy(origen, S / "fonts" / f)

wa, mail, ig = E.get("whatsapp"), E.get("mail"), E.get("instagram")
msg = urllib.parse.quote("Hola, vi la web de Ancla Studio y quiero una muestra para mi negocio.")
botones = []
if wa:
    botones.append(f'<a class="btn" href="https://wa.me/{e(wa)}?text={msg}">Pedí tu muestra por WhatsApp</a>')
if mail:
    botones.append(f'<a class="btn {"sec" if wa else ""}" href="mailto:{e(mail)}?subject={urllib.parse.quote("Quiero una muestra")}">Escribinos a {e(mail)}</a>')
if ig:
    botones.append(f'<a class="btn sec" href="https://instagram.com/{e(ig)}" target="_blank" rel="noopener">Instagram @{e(ig)}</a>')
if not botones:
    botones.append('<span class="pendiente">Contacto: falta cargar WhatsApp, mail o Instagram en estudio.json</span>')
contacto = "".join(botones)
cta = botones[0] if (wa or mail) else '<a class="btn" href="#contacto">Pedí tu muestra gratis</a>'

AR, US = E["precio"]["AR"], E["precio"]["US"]
pasos = [
    ("Miramos su web de hoy", "Recorremos todas las páginas, desde el celular, como lo haría un cliente suyo. Anotamos qué falta, qué no se encuentra y qué no anda."),
    ("Armamos la web nueva", "Con sus datos, su logo, sus fotos y su equipo. Todas las páginas, no solo la portada. Usted no tiene que mandarnos nada."),
    ("Se la mostramos", "Le llega un link privado para verla en su celular, al lado de cómo está hoy. Queda disponible 14 días."),
    ("Si le gusta, la publicamos", "En su mismo dominio, en 7 días. No pierde su mail ni lo que ya tiene en Google."),
]
incluye = [
    "Diseño pensado primero para el celular",
    "Todas las páginas de su web actual, rehechas",
    "Sus fotos, su logo y sus colores",
    "Botón de turno, pedido o contacto que arma el WhatsApp o el mail",
    "Mapa, horarios y datos iguales en todas las páginas",
    "Carga rápida y sin errores (lo medimos antes de entregar)",
]
preguntas = [
    ("¿Tengo que pagar algo para ver la muestra?", "No. La muestra la hacemos antes de hablar de plata. Si no le gusta, no paga nada."),
    ("¿Pierdo mi mail o mi dominio?", "No. La web nueva se publica en el mismo dominio que ya tiene y su mail sigue igual."),
    ("¿Tengo que mandar textos y fotos?", "No hace falta: usamos lo que ya está en su web. Si quiere cambiar algo, lo cambiamos."),
    ("¿Cómo se paga?", "La mitad cuando aprueba el diseño y la otra mitad cuando está publicada. Transferencia o Mercado Pago (Argentina); Wise, Payoneer o PayPal (exterior)."),
    ("¿Y después quién la mantiene?", "Puede quedarse con la web sin costo mensual, o sumar el mantenimiento: cambios de horarios, fotos y textos cuando los necesite."),
    ("¿Usan inteligencia artificial?", "Sí, para trabajar más rápido. Pero cada web se revisa a mano, página por página, y los datos se controlan uno por uno."),
]

pasos_html = "".join(f'<li><span class="n">0{i}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(pasos, 1))
incluye_html = "".join(f"<li>{e(x)}</li>" for x in incluye)
faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(r)}</p></details>" for q, r in preguntas)

html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ancla Studio · Webs nuevas para negocios</title>
<meta name="description" content="Le rehacemos la web a su negocio. Primero la ve terminada en su celular; si le gusta, la publicamos en 7 días.">
<meta name="theme-color" content="#0e1b26">
<link rel="icon" href="data:image/svg+xml,{urllib.parse.quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#0e1b26"/><path d="M16 7v18M11 11h10M8 18c1 4 4 7 8 7s7-3 8-7" stroke="#ff6a3d" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="16" cy="7" r="2" fill="#ff6a3d"/></svg>')}">
<link rel="preload" href="fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{{font-family:"Fraunces";src:url(fonts/fraunces.woff2) format("woff2");font-weight:100 900;font-display:swap}}
@font-face{{font-family:"Bricolage";src:url(fonts/bricolage.woff2) format("woff2");font-weight:200 800;font-display:swap}}
:root{{--tinta:#0e1b26;--papel:#f4efe6;--papel-2:#ebe4d8;--senal:#ff6a3d;--senal-osc:#c2410c;--gris:#5b6670;--linea:#d9d0c1;--ease:cubic-bezier(.2,.7,.2,1)}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth;overflow-x:clip}}
body{{background:var(--papel);color:var(--tinta);font:17px/1.6 "Bricolage",system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}.wrap{{max-width:1160px;margin:0 auto;padding:0 20px}}
h1,h2,h3{{font-family:"Fraunces",Georgia,serif;font-weight:650;letter-spacing:-.02em;line-height:1.05}}
.barra{{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--papel) 88%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--linea)}}
.barra .wrap{{display:flex;align-items:center;gap:24px;min-height:68px}}
.marca{{display:flex;align-items:center;gap:10px;font-family:"Fraunces",serif;font-weight:700;font-size:21px;text-decoration:none;margin-right:auto}}
.marca svg{{width:30px;height:30px}}
.barra nav{{display:flex;gap:22px;font-size:15px}}.barra nav a{{text-decoration:none;color:var(--gris)}}.barra nav a:hover{{color:var(--tinta)}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:999px;background:var(--tinta);color:var(--papel);text-decoration:none;font-weight:700;transition:transform .25s var(--ease),background .25s}}
.btn:hover{{background:#1c3245;transform:translateY(-2px)}}.btn.sec{{background:transparent;color:var(--tinta);border:1.5px solid var(--tinta)}}
.barra .btn{{min-height:42px;padding:0 18px;font-size:15px}}
@media(max-width:820px){{.barra nav{{display:none}}}}
@media(max-width:420px){{.barra .btn{{display:none}}}}

.portada{{padding:clamp(48px,8vw,110px) 0 clamp(56px,8vw,96px)}}
.portada .wrap{{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(32px,5vw,72px);align-items:center}}
.portada h1{{font-size:clamp(42px,6.4vw,84px)}}.portada h1 em{{font-style:italic;font-weight:400;color:var(--senal-osc)}}
.portada .bajada{{margin:24px 0 32px;font-size:clamp(18px,1.6vw,21px);max-width:34ch;color:#2d3a45}}
.acciones{{display:flex;flex-wrap:wrap;gap:12px}}
.garantia{{margin-top:22px;font-size:15px;color:var(--gris)}}.garantia b{{color:var(--tinta)}}
.telefonos{{position:relative;height:clamp(420px,46vw,560px)}}
.tel{{position:absolute;width:58%;aspect-ratio:9/18.5;border-radius:34px;border:9px solid var(--tinta);overflow:hidden;box-shadow:0 30px 60px -30px rgba(14,27,38,.55)}}
.tel.antes{{left:0;top:9%;background:#e4e4e4;transform:rotate(-5deg);filter:saturate(.3)}}
.tel.despues{{right:0;top:0;background:#fff;transform:rotate(3deg)}}
.tel .et{{position:absolute;top:-38px;font:700 13px/1 "Bricolage";letter-spacing:.08em;text-transform:uppercase}}
.etiqueta{{position:absolute;z-index:3;font:700 12px/1 "Bricolage";letter-spacing:.08em;text-transform:uppercase;background:var(--tinta);color:var(--papel);padding:8px 12px;border-radius:999px}}
.etiqueta.a{{left:4%;bottom:4%}}.etiqueta.d{{right:2%;top:-14px;background:var(--senal);color:var(--tinta)}}
.viejo{{padding:12px;display:grid;gap:7px}}.viejo i{{display:block;height:9px;background:#b9b9b9;border-radius:2px}}.viejo i.t{{height:22px;background:#9a9a9a}}.viejo i.c{{width:60%}}.viejo i.img{{height:70px;background:#c9c9c9}}.viejo i.ch{{height:6px;width:80%}}
.nuevo .foto{{height:42%;background:linear-gradient(160deg,#2f5d73,#0e1b26);position:relative}}.nuevo .foto::after{{content:"";position:absolute;left:14px;bottom:14px;width:48%;height:12px;border-radius:6px;background:var(--papel)}}
.nuevo .cuerpo{{padding:14px;display:grid;gap:9px}}.nuevo b{{display:block;height:20px;width:82%;background:var(--tinta);border-radius:4px}}.nuevo b.c{{width:56%}}
.nuevo span{{display:block;height:8px;background:#cfd6dc;border-radius:4px}}.nuevo .boton{{height:34px;width:70%;border-radius:999px;background:var(--senal);margin-top:6px}}
.nuevo .fila{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:4px}}.nuevo .fila span{{height:46px;border-radius:8px;background:var(--papel-2)}}
@media(max-width:860px){{.portada .wrap{{grid-template-columns:1fr}}.telefonos{{height:440px;max-width:420px;margin:12px auto 0;width:100%}}}}

section{{padding:clamp(64px,9vw,120px) 0}}
.oscura{{background:var(--tinta);color:var(--papel)}}
.cab{{display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:end;margin-bottom:clamp(36px,5vw,64px)}}
.cab h2{{font-size:clamp(34px,4.4vw,58px)}}.cab p{{color:var(--gris);max-width:44ch}}.oscura .cab p{{color:#b8c3cc}}
@media(max-width:760px){{.cab{{grid-template-columns:1fr}}}}
.problemas{{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid #2c3e4d}}
.problemas li{{padding:28px 28px 8px 0;border-right:1px solid #2c3e4d}}.problemas li+li{{padding-left:28px}}.problemas li:last-child{{border-right:0}}
.problemas b{{display:block;font-family:"Fraunces";font-size:clamp(22px,2.2vw,28px);font-weight:600;margin-bottom:8px;color:var(--papel)}}.problemas p{{color:#b8c3cc}}
@media(max-width:760px){{.problemas{{grid-template-columns:1fr}}.problemas li,.problemas li+li{{border-right:0;border-bottom:1px solid #2c3e4d;padding:22px 0}}}}

.pasos{{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:0;counter-reset:p}}
.pasos li{{padding:0 24px 0 0;position:relative}}.pasos .n{{display:block;font:italic 400 clamp(44px,5vw,64px)/1 "Fraunces";color:var(--senal-osc);margin-bottom:18px}}
.pasos li::before{{content:"";position:absolute;top:30px;left:72px;right:18px;height:1px;background:var(--linea)}}.pasos li:last-child::before{{display:none}}
.pasos h3{{font-size:23px;margin-bottom:10px}}.pasos p{{color:#3d4954;font-size:16px}}
@media(max-width:900px){{.pasos{{grid-template-columns:1fr 1fr;gap:40px 24px}}.pasos li::before{{display:none}}}}
@media(max-width:520px){{.pasos{{grid-template-columns:1fr}}}}

.incluye{{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(32px,6vw,96px);align-items:start}}
.incluye h2{{font-size:clamp(34px,4.4vw,58px)}}.incluye .nota{{margin-top:18px;color:var(--gris);max-width:36ch}}
.lista{{list-style:none;columns:2 240px;column-gap:32px}}.lista li{{break-inside:avoid;padding:14px 0 14px 30px;border-bottom:1px solid var(--linea);position:relative}}
.lista li::before{{content:"";position:absolute;left:0;top:22px;width:14px;height:8px;border-left:2px solid var(--senal-osc);border-bottom:2px solid var(--senal-osc);transform:rotate(-45deg)}}
@media(max-width:760px){{.incluye{{grid-template-columns:1fr}}}}

.precios{{background:var(--papel-2)}}
.planes{{display:grid;grid-template-columns:1fr 1.15fr 1fr;gap:0;align-items:stretch;border:1px solid var(--linea);background:var(--papel)}}
.plan{{padding:clamp(24px,3vw,40px);display:flex;flex-direction:column;gap:14px}}.plan+.plan{{border-left:1px solid var(--linea)}}
.plan h3{{font-size:24px}}.plan .monto{{font:600 clamp(36px,4vw,50px)/1 "Fraunces"}}.plan .monto small{{font:500 15px "Bricolage";color:var(--gris)}}
.plan p{{color:#3d4954;font-size:16px}}.plan ul{{list-style:none;font-size:15px;display:grid;gap:6px;margin-top:auto;padding-top:10px}}.plan ul li::before{{content:"— ";color:var(--senal-osc)}}
.plan.destacado{{background:var(--tinta);color:var(--papel);margin:-14px 0;position:relative}}.plan.destacado p,.plan.destacado .monto small{{color:#b8c3cc}}
.plan.destacado .sello{{position:absolute;top:-14px;left:clamp(24px,3vw,40px);background:var(--senal);color:var(--tinta);font:700 12px/1 "Bricolage";letter-spacing:.08em;text-transform:uppercase;padding:8px 12px;border-radius:999px}}
.aclara{{margin-top:22px;font-size:15px;color:var(--gris)}}
@media(max-width:860px){{.planes{{grid-template-columns:1fr}}.plan+.plan{{border-left:0;border-top:1px solid var(--linea)}}.plan.destacado{{margin:0}}}}

.faq{{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(32px,6vw,96px)}}.faq h2{{font-size:clamp(34px,4.4vw,58px)}}
details{{border-bottom:1px solid var(--linea)}}summary{{list-style:none;cursor:pointer;padding:20px 40px 20px 0;font:600 19px/1.35 "Fraunces";position:relative;min-height:44px}}
summary::-webkit-details-marker{{display:none}}summary::after{{content:"+";position:absolute;right:4px;top:14px;font:300 28px "Bricolage";color:var(--senal-osc);transition:transform .3s var(--ease)}}
details[open] summary::after{{transform:rotate(45deg)}}details p{{padding:0 0 22px;color:#3d4954;max-width:60ch}}
@media(max-width:760px){{.faq{{grid-template-columns:1fr}}}}

.contacto{{text-align:left}}.contacto h2{{font-size:clamp(40px,6vw,80px);max-width:14ch}}.contacto h2 em{{font-style:italic;font-weight:400;color:var(--senal)}}
.contacto p{{margin:22px 0 32px;max-width:46ch;color:#b8c3cc;font-size:19px}}.contacto .btn{{background:var(--senal);color:var(--tinta)}}.contacto .btn.sec{{background:transparent;color:var(--papel);border-color:var(--papel)}}
.pendiente{{display:inline-block;padding:14px 18px;border:1px dashed var(--senal);border-radius:12px;color:var(--senal)}}
footer{{background:var(--tinta);color:#8796a3;border-top:1px solid #2c3e4d;padding:28px 0;font-size:14px}}footer .wrap{{display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between}}

.rv{{opacity:0;transform:translateY(18px);transition:opacity .7s var(--ease),transform .7s var(--ease)}}.rv.in{{opacity:1;transform:none}}
.tel.despues{{animation:sube 1s .2s var(--ease) both}}.tel.antes{{animation:sube2 1s var(--ease) both}}
@keyframes sube{{from{{opacity:0;transform:translateY(40px) rotate(3deg)}}}}@keyframes sube2{{from{{opacity:0;transform:translateY(30px) rotate(-5deg)}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}.rv{{opacity:1;transform:none}}}}
:focus-visible{{outline:3px solid var(--senal);outline-offset:3px}}
</style>
</head>
<body>
<header class="barra"><div class="wrap">
  <a class="marca" href="#"><svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#0e1b26"/><path d="M16 7v18M11 11h10M8 18c1 4 4 7 8 7s7-3 8-7" stroke="#ff6a3d" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="16" cy="7" r="2" fill="#ff6a3d"/></svg>Ancla Studio</a>
  <nav aria-label="Secciones"><a href="#como">Cómo trabajamos</a><a href="#precios">Precios</a><a href="#preguntas">Preguntas</a></nav>
  <a class="btn" href="#contacto">Pedí tu muestra</a>
</div></header>
<main>
<section class="portada" style="padding-top:clamp(48px,8vw,110px)"><div class="wrap">
  <div>
    <h1>Le rehacemos la web a su negocio. <em>Primero la ve terminada.</em></h1>
    <p class="bajada">Armamos la web nueva con sus datos, su logo y sus fotos, y se la mostramos en su celular al lado de la que tiene hoy. Si le gusta, la publicamos en 7 días.</p>
    <div class="acciones">{cta}<a class="btn sec" href="#como">Cómo trabajamos</a></div>
    <p class="garantia"><b>Si no le gusta, no paga nada.</b> La muestra es gratis y privada.</p>
  </div>
  <div class="telefonos" aria-hidden="true">
    <span class="etiqueta a">Hoy</span><span class="etiqueta d">Con Ancla</span>
    <div class="tel antes"><div class="viejo"><i class="t"></i><i></i><i class="c"></i><i class="img"></i><i class="ch"></i><i class="ch"></i><i class="ch c"></i><i class="img"></i><i class="ch"></i><i class="ch"></i></div></div>
    <div class="tel despues nuevo"><div class="foto"></div><div class="cuerpo"><b></b><b class="c"></b><span></span><span style="width:80%"></span><i class="boton" style="display:block"></i><div class="fila"><span></span><span></span></div></div></div>
  </div>
</div></section>

<section class="oscura"><div class="wrap">
  <div class="cab rv"><h2>Lo que vemos en casi todas las webs de negocios</h2><p>Su cliente entra desde el celular, con apuro. Si no encuentra lo que busca en segundos, llama a otro.</p></div>
  <ul class="problemas rv">
    <li><b>Se ve mal en el celular</b><p>Letra chiquita, botones que no se pueden tocar, cosas que se salen de la pantalla.</p></li>
    <li><b>Lo importante está escondido</b><p>Horarios, precios, coberturas o el teléfono, a tres clics o en una foto.</p></li>
    <li><b>No hay cómo pedir</b><p>Ni turno, ni pedido, ni presupuesto: el cliente tiene que buscar el número y llamar.</p></li>
  </ul>
</div></section>

<section id="como"><div class="wrap">
  <div class="cab rv"><h2>Cómo trabajamos</h2><p>Usted no hace nada hasta que ve la web terminada. Recién ahí decide.</p></div>
  <ol class="pasos rv">{pasos_html}</ol>
</div></section>

<section style="padding-top:0"><div class="wrap incluye">
  <div class="rv"><h2>Qué incluye la web nueva</h2><p class="nota">Antes de mostrársela, la revisamos con una lista de 15 controles: datos, fotos, celular, velocidad y que se pueda pedir en dos toques.</p></div>
  <ul class="lista rv">{incluye_html}</ul>
</div></section>

<section class="precios" id="precios"><div class="wrap">
  <div class="cab rv"><h2>Precios claros</h2><p>Pago en dos partes: la mitad cuando aprueba el diseño y la otra mitad cuando está publicada.</p></div>
  <div class="planes rv">
    <div class="plan"><h3>Web nueva</h3><p class="monto">USD {AR} <small>pago único</small></p><p>La web que vio en la muestra, publicada en su dominio.</p><ul><li>Todas las páginas</li><li>2 rondas de cambios</li><li>Publicada en 7 días</li></ul></div>
    <div class="plan destacado"><span class="sello">El que más eligen</span><h3>Web + mantenimiento</h3><p class="monto">USD {AR} <small>+ USD 20 por mes</small></p><p>Nos ocupamos de que esté siempre al día. Usted nos escribe y lo cambiamos.</p><ul><li>Cambios de horarios, fotos y textos</li><li>Hosting y copias de seguridad</li><li>Primer mes sin cargo</li></ul></div>
    <div class="plan"><h3>Web + nueva imagen</h3><p class="monto">A medida</p><p>Si además quiere renovar su logo, colores y fotos, lo cotizamos aparte.</p><ul><li>Logo redibujado</li><li>Paleta y tipografías</li><li>Fotos del lugar y del equipo</li></ul></div>
  </div>
  <p class="aclara">Precios para negocios de Argentina. Para Estados Unidos y otros países, desde USD {US}.</p>
</div></section>

<section id="preguntas"><div class="wrap faq">
  <h2 class="rv">Preguntas que nos hacen</h2>
  <div class="rv">{faq_html}</div>
</div></section>

<section class="oscura contacto" id="contacto"><div class="wrap">
  <h2 class="rv">¿Quiere ver cómo quedaría <em>su</em> web?</h2>
  <p class="rv">Mándenos el nombre de su negocio o el link de su web. En pocos días le llega la muestra, sin costo y sin compromiso.</p>
  <div class="acciones rv">{contacto}</div>
</div></section>
</main>
<footer><div class="wrap"><span>Ancla Studio · Diseño web para negocios · Rosario, Argentina</span><span>{e(E.get("firma", ""))}</span></div></footer>
<script>
if('IntersectionObserver' in window){{var o=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('in');o.unobserve(x.target)}}}})}},{{rootMargin:'0px 0px -8% 0px'}});document.querySelectorAll('.rv').forEach(function(el){{o.observe(el)}})}}else document.querySelectorAll('.rv').forEach(function(el){{el.classList.add('in')}});
</script>
</body></html>'''
(S / "index.html").write_text(html, encoding="utf-8")
print("✓ sitios/index.html")
