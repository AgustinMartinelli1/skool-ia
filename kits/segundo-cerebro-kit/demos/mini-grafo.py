#!/usr/bin/env python3
"""
mini-grafo.py — construye un grafo de conocimiento de una carpeta.
Sin dependencias, sin API, sin costo. Solo stdlib de Python 3.9+.

Existe por dos razones:
  1. Que la demo del grafo funcione SIEMPRE, aunque falle el wifi o no
     quieras instalar nada en clase.
  2. Enseñar qué hace un grafo por dentro. Son 300 líneas, no magia.

Lo que hace y las herramientas grandes también hacen:
  · extraer entidades del corpus
  · unir aliases (lee entidades.md si existe)
  · aristas por co-ocurrencia en el mismo documento
  · comunidades (label propagation)
  · god nodes por grado ponderado

Lo que hace y casi ninguna herramienta hace — y es lo que importa en clase:
  · HUECOS: pares que co-ocurren mucho en raw/ y NO están enlazados en wiki/
    Ese es exactamente el trabajo del grafo: decirte qué te falta curar.

Lo que NO hace (para eso están Graphify/Graft):
  · no lee PDFs ni imágenes · no parsea AST de código
  · no infiere relaciones semánticas con LLM (todas sus aristas son
    co-ocurrencia observada: 0% inventado, 100% verificable)

Uso:
  python3 mini-grafo.py ./raw                    # grafo del material crudo
  python3 mini-grafo.py ./raw --wiki ./wiki      # + detecta huecos vs el wiki
  python3 mini-grafo.py . --out grafo-out
"""
import os, re, sys, json, html, argparse, collections, unicodedata

# ── Normalización ──────────────────────────────────────────────────────────
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]+", " ", s).strip()

STOP = set(norm(" ".join("""
el la los las un una unos unas de del al a en y o pero si no que se su sus por
para con sin sobre entre hasta desde cuando como más menos muy ya está están
esto esta este esa ese eso lo le les mi tu nos son fue ser hay hace todo todos
carlos reunión reuniones hora duración proyecto proyectos día días mes meses
semana semanas nota notas fuente tipo date source raw daily md yes ok
oye ok perfecto exacto excelente entiendo claro bueno bien va vale ándale ay
seguro ahorita después antes luego sale sí no cuántos cuánto cómo qué quién
dónde porque pues eso ese esa este esta entonces también tampoco además
transcripciones transcripcion archivos herramientas prompts prompt usuario
usuarios tocados usadas sesiones sesión resumen highlights pendientes
aprendizajes decisiones cross references log index wiki entidades
bash edit read write grep glob task tool tools
duda cosa cosas parte partes forma manera vez veces caso casos
tres dos una uno cuatro cinco seis habría podría debería tendría sería
""".split())).split())

def singular(s):
    """Plural ingenuo: 'webhooks' y 'webhook' son el mismo nodo."""
    n = norm(s)
    for suf in ("es", "s"):
        if len(n) > 5 and n.endswith(suf):
            return n[: -len(suf)]
    return n

# nombres de sección del harvest y encabezados: nunca son entidades
LINEA_RUIDO = re.compile(r"^\s*(#{1,6}\s|\*\*[^*]+:\*\*|-{3,}|\||date:|source:|type:|title:|tags:|status:|updated:)")

# ── 1. Entidades ───────────────────────────────────────────────────────────
def cargar_diccionario(vault):
    """Lee entidades.md y devuelve {alias_normalizado: nombre_canónico}."""
    alias2canon, canon2slug = {}, {}
    path = os.path.join(vault, "entidades.md")
    if not os.path.isfile(path):
        return alias2canon, canon2slug
    canon = None
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^-\s+\*\*(.+?)\*\*\s*\|\s*`([^`]+)`", line)
        if m:
            canon = m.group(1).strip()
            canon2slug[canon] = m.group(2).strip()
            alias2canon[norm(canon)] = canon
            continue
        a = re.match(r"^\s+-\s+aliases:\s*(.+)$", line)
        if a and canon:
            for al in a.group(1).split(","):
                al = al.strip().strip('"').strip()
                if len(al) > 2:
                    alias2canon[norm(al)] = canon
            canon = None
    return alias2canon, canon2slug


def texto_util(texto):
    """Quita frontmatter, encabezados y etiquetas del harvest: ahí no hay entidades."""
    cuerpo = re.sub(r"^---\n.*?\n---\n", "", texto, flags=re.S)
    return "\n".join(l for l in cuerpo.split("\n") if not LINEA_RUIDO.match(l))


def candidatos_del_texto(texto):
    """Términos propios: secuencias Capitalizadas, siglas y términos técnicos."""
    out = []
    # nombres propios y productos: 1-3 palabras capitalizadas, admite siglas (MX, SA)
    tok = r"(?:[A-ZÁÉÍÓÚÑ][\wáéíóúñ]{2,}|[A-Z]{2,4}\b)"
    for m in re.finditer(rf"\b({tok}(?:\s+{tok}){{0,2}})", texto):
        out.append(m.group(1))
    # términos técnicos en minúscula que valen como nodo
    for m in re.finditer(r"\b(n8n|postgres|webhook[s]?|cfdi|whatsapp|spei|idempoten\w+|"
                         r"conciliaci[oó]n|parser|retainer|cartera|anticipo[s]?|"
                         r"estado[s]? de cuenta|no-show|plantilla[s]?)\b", texto, re.I):
        out.append(m.group(1).lower())
    return out


def resolver_alias(cand, alias2canon):
    """Alias-first: el diccionario manda sobre la forma literal del texto."""
    n = norm(cand)
    if n in alias2canon:
        return alias2canon[n]
    # 'Kaan' debe caer en 'Hotel Kaan Ha': prefijo de un alias de 2+ palabras
    for alias, canon in alias2canon.items():
        if len(n) >= 4 and (n in alias.split() or alias.startswith(n + " ") or alias.endswith(" " + n)):
            return canon
    return None


def extraer(docs, alias2canon, min_docs=2):
    """Devuelve {doc: set(entidades)}."""
    crudo = {}
    for doc, texto in docs.items():
        vistos = set()
        util = texto_util(texto)

        # 1. aliases del diccionario, buscados como frase literal
        for alias, canon in alias2canon.items():
            if len(alias) >= 4 and alias in norm(util):
                vistos.add(canon)

        # 2. candidatos libres — entidades que el wiki todavía NO conoce
        for cand in candidatos_del_texto(util):
            n = norm(cand)
            if not n or n in STOP or len(n) < 4:
                continue
            if all(p in STOP for p in n.split()):
                continue
            canon = resolver_alias(cand, alias2canon) or cand.strip()
            vistos.add(canon)

        crudo[doc] = vistos

    # unifica singular/plural y variantes que normalizan igual
    mejor = {}
    for ents in crudo.values():
        for e in ents:
            k = singular(e)
            if k not in mejor or len(e) > len(mejor[k]):
                mejor[k] = e
    docs_por_ent = collections.Counter()
    for ents in crudo.values():
        for k in {singular(e) for e in ents}:
            docs_por_ent[k] += 1

    # una entidad que sale en casi todos los documentos no discrimina nada:
    # es ruido estructural del formato, no señal del corpus
    techo = max(min_docs + 1, int(len(docs) * 0.75))
    validos = {k for k, c in docs_por_ent.items() if min_docs <= c <= techo}
    return {doc: {mejor[singular(e)] for e in ents if singular(e) in validos}
            for doc, ents in crudo.items()}


# ── 2. Grafo ───────────────────────────────────────────────────────────────
def construir(por_doc):
    aristas = collections.Counter()
    docs_de = collections.defaultdict(set)
    for doc, ents in por_doc.items():
        ents = sorted(ents)
        for e in ents:
            docs_de[e].add(doc)
        for i in range(len(ents)):
            for j in range(i + 1, len(ents)):
                aristas[(ents[i], ents[j])] += 1
    nodos = sorted(docs_de)
    return nodos, aristas, docs_de


def comunidades(nodos, aristas, rondas=12):
    """Label propagation — determinista (desempata por etiqueta)."""
    ady = collections.defaultdict(list)
    for (a, b), p in aristas.items():
        ady[a].append((b, p)); ady[b].append((a, p))
    etiqueta = {n: i for i, n in enumerate(nodos)}
    for _ in range(rondas):
        cambio = False
        for n in nodos:
            if not ady[n]:
                continue
            puntos = collections.Counter()
            for vec, p in ady[n]:
                puntos[etiqueta[vec]] += p
            mejor = min(sorted(puntos.items(), key=lambda kv: (-kv[1], kv[0])))[0] \
                if puntos else etiqueta[n]
            mejor = sorted(puntos.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
            if mejor != etiqueta[n]:
                etiqueta[n] = mejor; cambio = True
        if not cambio:
            break
    # renumera compacto
    orden = {}
    for n in nodos:
        orden.setdefault(etiqueta[n], len(orden))
    return {n: orden[etiqueta[n]] for n in nodos}


# ── 3. Huecos: co-ocurre en raw pero no está enlazado en el wiki ───────────
def enlaces_del_wiki(wiki_dir, alias2canon):
    """Pares de entidades ya conectadas por un wikilink en alguna página."""
    pares = set()
    if not wiki_dir or not os.path.isdir(wiki_dir):
        return pares, {}
    paginas = {}
    for root, dirs, files in os.walk(wiki_dir):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for fn in files:
            if fn.endswith(".md"):
                p = os.path.join(root, fn)
                paginas[p] = open(p, encoding="utf-8", errors="ignore").read()

    slug2canon = {}
    for al, canon in alias2canon.items():
        slug2canon[al] = canon

    def canon_de(txt):
        return alias2canon.get(norm(txt))

    menciones = {}
    for p, body in paginas.items():
        base = os.path.basename(p)[:-3]
        propio = canon_de(base) or canon_de(re.sub(r"^#\s*", "", body.split("\n")[0]) if body else "")
        enlazados = set()
        for m in re.finditer(r"\[\[([^\]\|#]+)", body):
            t = m.group(1).strip().rstrip("\\")
            c = canon_de(os.path.basename(t))
            if c:
                enlazados.add(c)
        menciones[p] = (propio, enlazados)
        if propio:
            for e in enlazados:
                pares.add(tuple(sorted((propio, e))))
        # dos entidades enlazadas desde la misma página también cuentan
        el = sorted(enlazados)
        for i in range(len(el)):
            for j in range(i + 1, len(el)):
                pares.add((el[i], el[j]))
    return pares, menciones


# ── 4. Salidas ─────────────────────────────────────────────────────────────
def escribir_reporte(out, nodos, aristas, docs_de, com, huecos, corpus, n_docs, wiki_dir, conocidos):
    grado = collections.Counter()
    for (a, b), p in aristas.items():
        grado[a] += p; grado[b] += p

    gods = grado.most_common(10)
    por_com = collections.defaultdict(list)
    for n in nodos:
        por_com[com[n]].append(n)
    coms = sorted(por_com.items(), key=lambda kv: -len(kv[1]))[:6]

    L = []
    L.append("# GRAPH_REPORT — mini-grafo\n")
    L.append(f"> Corpus: `{corpus}` · {n_docs} documentos · "
             f"{len(nodos)} entidades · {len(aristas)} aristas\n")
    L.append("> **Todas las aristas son co-ocurrencia observada en el mismo documento.**")
    L.append("> Nada aquí fue inferido por un modelo: cada arista se puede verificar")
    L.append("> abriendo los documentos que la sostienen.\n")

    L.append("\n## God nodes — por dónde pasa todo\n")
    L.append("| Entidad | Grado | Documentos | ¿La conoce el wiki? |")
    L.append("|---|---:|---:|---|")
    for n, g in gods:
        marca = "sí" if n in conocidos else "🆕 **no — punto ciego**"
        L.append(f"| {n} | {g} | {len(docs_de[n])} | {marca} |")
    ciegos = [n for n, _ in gods if n not in conocidos]
    if ciegos:
        L.append(f"\n> **{len(ciegos)} de los 10 nodos centrales no existen en tu wiki:** "
                 f"{', '.join(ciegos)}.")
        L.append("> Un nodo por el que pasa todo y que el wiki no conoce es, literalmente,")
        L.append("> un punto ciego de tu segundo cerebro. Ahí está el valor del grafo.")

    L.append("\n## Comunidades\n")
    for i, (c, miembros) in enumerate(coms, 1):
        top = sorted(miembros, key=lambda m: -grado[m])[:8]
        L.append(f"**Comunidad {i}** ({len(miembros)} entidades) — {', '.join(top)}\n")

    if wiki_dir:
        L.append("\n## 🔎 Huecos — lo que el wiki no tiene\n")
        if huecos:
            L.append("Pares que aparecen juntos en el material crudo y **no están")
            L.append("conectados en el wiki curado**. Cada uno es una pregunta que")
            L.append("vale la pena responder y archivar.\n")
            L.append("Ordenados por valor, no por frecuencia: un par donde alguna entidad")
            L.append("es 🆕 (el wiki ni siquiera la conoce) vale más que uno frecuente y obvio.\n")
            L.append("| A | B | Juntos | Dónde verificarlo |")
            L.append("|---|---|---:|---|")
            for (a, b), p, docs, _s, nuevos in huecos[:12]:
                d = ", ".join(f"`{os.path.basename(os.path.dirname(x))}/{os.path.basename(x)}`"
                              for x in sorted(docs)[:3])
                ma = " 🆕" if a in nuevos else ""
                mb = " 🆕" if b in nuevos else ""
                L.append(f"| {a}{ma} | {b}{mb} | {p} | {d} |")
        else:
            L.append("_Sin huecos: todo lo que co-ocurre en el material crudo ya está")
            L.append("conectado en el wiki. **Ese es el resultado ideal — y significa")
            L.append("que no necesitas mantener un grafo.**_\n")

    L.append("\n## Preguntas que este grafo puede responder\n")
    for (a, b), p, docs, _s, nuevos in huecos[:5]:
        extra = f" **{nuevos[0]}** ni siquiera tiene página." if nuevos else ""
        L.append(f"- ¿Qué relación hay entre **{a}** y **{b}**? Aparecen juntos {p} veces "
                 f"y el wiki no los conecta.{extra}")
    if not huecos:
        for n, g in gods[:4]:
            L.append(f"- **{n}** es un nodo central ({g} de grado). ¿Tiene página propia en el wiki?")

    L.append("\n## Qué hacer con esto\n")
    L.append("No copies este reporte al wiki. Conviértelo en preguntas, respóndelas")
    L.append("contra las fuentes, y archiva **las respuestas** como páginas.")
    L.append("El reporte se tira y se regenera; las páginas se acumulan.\n")

    open(os.path.join(out, "GRAPH_REPORT.md"), "w", encoding="utf-8").write("\n".join(L))


HTML_TPL = """<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Grafo · __CORPUS__</title>
<style>
:root{--bg:#02200E;--panel:rgba(7,30,18,.82);--edge:rgba(43,255,106,.22);
--neon:#2BFF6A;--gold:#EEB53B;--ink:#EAF5EC;--muted:#8FB89B;}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:var(--bg);color:var(--ink);
font-family:ui-sans-serif,system-ui,sans-serif;overflow:hidden}
canvas{display:block;position:fixed;inset:0}
#hud{position:fixed;top:14px;left:14px;z-index:5;background:var(--panel);
border:1px solid var(--edge);border-radius:12px;padding:12px 14px;backdrop-filter:blur(4px);
max-width:320px}
#hud h1{font-size:15px;color:var(--neon);margin-bottom:4px}
#hud p{font-size:12px;color:var(--muted);line-height:1.5}
#q{width:100%;margin-top:9px;background:#04140b;border:1px solid var(--edge);
border-radius:8px;color:var(--ink);padding:7px 9px;font-size:13px;font-family:inherit}
#q:focus{outline:1px solid var(--neon)}
#info{position:fixed;bottom:14px;left:14px;z-index:5;background:var(--panel);
border:1px solid var(--edge);border-radius:12px;padding:12px 14px;max-width:380px;
font-size:12.5px;line-height:1.55;display:none}
#info b{color:var(--gold)}
#info .lst{color:var(--muted);margin-top:6px}
#legend{position:fixed;top:14px;right:14px;z-index:5;background:var(--panel);
border:1px solid var(--edge);border-radius:12px;padding:10px 12px;font-size:11.5px;color:var(--muted)}
#legend div{display:flex;align-items:center;gap:7px;margin:3px 0}
#legend i{width:10px;height:10px;border-radius:50%;display:inline-block}
</style></head><body>
<canvas id="c"></canvas>
<div id="hud">
  <h1>__CORPUS__</h1>
  <p>__NODOS__ entidades · __ARISTAS__ aristas · __DOCS__ documentos<br>
  Arrastra para mover · rueda para zoom · clic en un nodo</p>
  <input id="q" placeholder="buscar entidad…">
</div>
<div id="legend"></div>
<div id="info"></div>
<script>
const DATA = __DATA__;
const c=document.getElementById('c'),x=c.getContext('2d');
const info=document.getElementById('info'),q=document.getElementById('q');
let W,H,cam={x:0,y:0,z:1},drag=null,sel=null,filtro='';
const PAL=['#2BFF6A','#EEB53B','#5AC8FA','#FF7A59','#C77DFF','#7CE38B','#FFD166'];
function fit(){W=c.width=innerWidth*devicePixelRatio;H=c.height=innerHeight*devicePixelRatio;
c.style.width=innerWidth+'px';c.style.height=innerHeight+'px';}
fit();addEventListener('resize',fit);

const N=DATA.nodes,E=DATA.edges;
const R=Math.min(innerWidth,innerHeight)*0.34;
N.forEach((n,i)=>{const a=i/N.length*Math.PI*2;
  n.x=Math.cos(a)*R*(0.5+0.5*Math.random());n.y=Math.sin(a)*R*(0.5+0.5*Math.random());
  n.vx=0;n.vy=0;n.r=4+Math.sqrt(n.g)*1.7;});
const idx={};N.forEach((n,i)=>idx[n.id]=i);

function paso(){
  for(let i=0;i<N.length;i++){const a=N[i];
    for(let j=i+1;j<N.length;j++){const b=N[j];
      let dx=b.x-a.x,dy=b.y-a.y,d2=dx*dx+dy*dy||0.01;
      if(d2<90000){const f=900/d2;const d=Math.sqrt(d2);
        a.vx-=dx/d*f;a.vy-=dy/d*f;b.vx+=dx/d*f;b.vy+=dy/d*f;}}}
  E.forEach(e=>{const a=N[idx[e.s]],b=N[idx[e.t]];
    const dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy)||0.01;
    const f=(d-110)*0.0016*Math.min(e.w,5);
    a.vx+=dx/d*f;a.vy+=dy/d*f;b.vx-=dx/d*f;b.vy-=dy/d*f;});
  N.forEach(n=>{n.vx-=n.x*0.0016;n.vy-=n.y*0.0016;
    n.x+=n.vx*=0.86;n.y+=n.vy*=0.86;});
}
function match(n){return filtro && n.label.toLowerCase().includes(filtro);}
function vecinos(id){const s=new Set();E.forEach(e=>{if(e.s===id)s.add(e.t);if(e.t===id)s.add(e.s);});return s;}
function dibuja(){
  x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);
  x.translate(W/2+cam.x*devicePixelRatio,H/2+cam.y*devicePixelRatio);
  x.scale(cam.z*devicePixelRatio,cam.z*devicePixelRatio);
  const vec=sel?vecinos(sel):null;
  E.forEach(e=>{const a=N[idx[e.s]],b=N[idx[e.t]];
    const act=!sel||e.s===sel||e.t===sel;
    x.strokeStyle=act?(sel?'rgba(238,181,59,.55)':'rgba(43,255,106,.13)'):'rgba(120,150,130,.05)';
    x.lineWidth=act?Math.min(e.w,4)*0.7:0.4;
    x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.stroke();});
  N.forEach(n=>{
    const act=!sel||n.id===sel||(vec&&vec.has(n.id));
    const hit=match(n);
    x.globalAlpha=act?1:0.18;
    x.fillStyle=hit?'#fff':PAL[n.c%PAL.length];
    x.beginPath();x.arc(n.x,n.y,n.r*(hit?1.6:1),0,7);x.fill();
    if(n.r>7||hit||n.id===sel||filtro&&hit){
      x.fillStyle=n.id===sel?'#fff':'rgba(234,245,236,.86)';
      x.font=(n.id===sel?'bold ':'')+Math.max(10,n.r*1.3)+'px ui-sans-serif';
      x.fillText(n.label,n.x+n.r+4,n.y+3);}
    x.globalAlpha=1;});
}
(function loop(){paso();dibuja();requestAnimationFrame(loop);})();

function aMundo(ev){return{x:(ev.clientX-innerWidth/2-cam.x)/cam.z,y:(ev.clientY-innerHeight/2-cam.y)/cam.z};}
c.addEventListener('mousedown',e=>{const p=aMundo(e);
  const n=N.find(n=>Math.hypot(n.x-p.x,n.y-p.y)<n.r+6);
  if(n){sel=sel===n.id?null:n.id;muestra(n);}else{sel=null;info.style.display='none';drag={x:e.clientX-cam.x,y:e.clientY-cam.y};}});
addEventListener('mousemove',e=>{if(drag){cam.x=e.clientX-drag.x;cam.y=e.clientY-drag.y;}});
addEventListener('mouseup',()=>drag=null);
c.addEventListener('wheel',e=>{e.preventDefault();cam.z=Math.min(3,Math.max(0.25,cam.z*(e.deltaY>0?0.92:1.08)));},{passive:false});
q.addEventListener('input',()=>{filtro=q.value.trim().toLowerCase();});
function muestra(n){
  const vs=[...vecinos(n.id)].map(i=>N[idx[i]].label).slice(0,14);
  info.style.display='block';
  info.innerHTML='<b>'+n.label+'</b> · grado '+n.g+' · '+n.docs+' documentos'+
    '<div class="lst">Conecta con: '+vs.join(' · ')+'</div>';
}
const cs=[...new Set(N.map(n=>n.c))].slice(0,7);
document.getElementById('legend').innerHTML=cs.map(ci=>{
  const top=N.filter(n=>n.c===ci).sort((a,b)=>b.g-a.g)[0];
  return '<div><i style="background:'+PAL[ci%PAL.length]+'"></i>'+(top?top.label:'—')+'</div>';}).join('');
</script></body></html>"""


def escribir_html(out, nodos, aristas, docs_de, com, corpus, n_docs):
    grado = collections.Counter()
    for (a, b), p in aristas.items():
        grado[a] += p; grado[b] += p
    ids = {n: i for i, n in enumerate(nodos)}
    data = {
        "nodes": [{"id": ids[n], "label": n, "g": grado[n],
                   "docs": len(docs_de[n]), "c": com[n]} for n in nodos],
        "edges": [{"s": ids[a], "t": ids[b], "w": p} for (a, b), p in aristas.items()],
    }
    doc = (HTML_TPL
           .replace("__DATA__", json.dumps(data, ensure_ascii=False))
           .replace("__CORPUS__", html.escape(corpus))
           .replace("__NODOS__", str(len(nodos)))
           .replace("__ARISTAS__", str(len(aristas)))
           .replace("__DOCS__", str(n_docs)))
    open(os.path.join(out, "graph.html"), "w", encoding="utf-8").write(doc)


# ── main ───────────────────────────────────────────────────────────────────
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("corpus")
    ap.add_argument("--wiki", default=None, help="carpeta del wiki curado, para detectar huecos")
    ap.add_argument("--vault", default=None, help="raíz del vault (donde vive entidades.md)")
    ap.add_argument("--out", default="grafo-out")
    ap.add_argument("--min-docs", type=int, default=2)
    a = ap.parse_args()

    vault = a.vault or os.path.dirname(os.path.abspath(a.corpus.rstrip("/")))
    alias2canon, _ = cargar_diccionario(vault)

    docs = {}
    for root, dirs, files in os.walk(a.corpus):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for fn in files:
            if fn.endswith((".md", ".txt")):
                p = os.path.join(root, fn)
                docs[p] = open(p, encoding="utf-8", errors="ignore").read()

    if not docs:
        print(f"No hay .md ni .txt en {a.corpus}"); sys.exit(1)

    por_doc = extraer(docs, alias2canon, a.min_docs)
    nodos, aristas, docs_de = construir(por_doc)
    if not nodos:
        print("Corpus demasiado chico: ninguna entidad aparece en 2+ documentos.")
        print("Prueba con --min-docs 1"); sys.exit(1)
    com = comunidades(nodos, aristas)

    pares_wiki, _ = enlaces_del_wiki(a.wiki, alias2canon)
    conocidos = set(alias2canon.values())   # entidades que el wiki YA conoce

    def solapan(x_, y_):
        px, py = set(norm(x_).split()), set(norm(y_).split())
        return bool(px & py)

    huecos = []
    if a.wiki:
        for (x_, y_), p in aristas.items():
            if tuple(sorted((x_, y_))) in pares_wiki or p < 2:
                continue
            nuevos = [e for e in (x_, y_) if e not in conocidos]
            # lo valioso no es el par más frecuente: es el que el wiki ni conoce
            score = p * (2.5 if nuevos else 1.0) * (0.25 if solapan(x_, y_) else 1.0)
            huecos.append(((x_, y_), p, docs_de[x_] & docs_de[y_], score, nuevos))
        huecos.sort(key=lambda t: (-t[3], t[0]))

    os.makedirs(a.out, exist_ok=True)
    escribir_reporte(a.out, nodos, aristas, docs_de, com, huecos,
                     a.corpus, len(docs), a.wiki, conocidos)
    escribir_html(a.out, nodos, aristas, docs_de, com, a.corpus, len(docs))

    print(f"\n  Corpus:    {a.corpus}  ({len(docs)} documentos)")
    print(f"  Entidades: {len(nodos)}")
    print(f"  Aristas:   {len(aristas)}  (100% co-ocurrencia observada, 0% inferido)")
    if a.wiki:
        print(f"  Huecos:    {len(huecos)}  ← pares en raw/ que el wiki NO conecta")
    print(f"\n  → {a.out}/GRAPH_REPORT.md")
    print(f"  → {a.out}/graph.html\n")


if __name__ == "__main__":
    main()
