# Graph engineering en la práctica — instalar, usar, validar

> Complemento técnico del bloque 6 de la clase. Aquí van los comandos, el output real,
> cómo integrarlo al wiki y cómo medir si valió la pena.

---

## 1. Las tres capas de grafo y cuál te toca

| Capa | Herramienta | Sobre qué | ¿La necesitas? |
|------|-------------|-----------|----------------|
| Grafo de **código** | **Graft** | tus repos | sí, si tu agente trabaja en repos grandes |
| Grafo de **material crudo** | **Graphify** | `raw/`: transcripciones, PDFs, screenshots, notas | sí, si tienes >100 fuentes sin leer |
| Grafo de **memoria temporal** | Zep/Graphiti, Cognee | hechos con validez temporal | **no** para un PKM personal — es infraestructura de producto |

---

## 2. Graphify — el grafo sobre tu `raw/`

### Instalación

```bash
# Requisitos: Claude Code + Python 3.10+
pip install graphifyy && graphify install

# macOS con entorno gestionado (el error "externally-managed-environment"):
pipx install graphifyy && graphify install
```

> El paquete de PyPI se llama `graphifyy` mientras reclaman el nombre `graphify`. El CLI y el comando de la skill siguen siendo `graphify`.
> El repo se movió de `safishamsi/graphify` a **`Graphify-Labs/graphify`** (Apache-2.0). El link viejo redirige.

Verifica que la skill quedó registrada:

```bash
ls ~/.claude/skills/graphify/SKILL.md
```

Instalación manual si el instalador falla:

```bash
mkdir -p ~/.claude/skills/graphify
curl -fsSL https://raw.githubusercontent.com/Graphify-Labs/graphify/v1/skills/graphify/skill.md \
  > ~/.claude/skills/graphify/SKILL.md
```

### Primer grafo

```bash
cd ~/Developer/obsidian/wiki
```

En Claude Code:

```
/graphify ./raw/daily
```

Qué hace por dentro: tree-sitter para código, Claude para docs/PDFs, **Claude vision** para imágenes (screenshots, diagramas, fotos de pizarrón, incluso en otros idiomas), NetworkX + Leiden para detectar comunidades, vis.js para el HTML. **Sin Neo4j, sin servidor, todo local.**

### Salida

```
graphify-out/
├── graph.html        grafo interactivo (click, búsqueda, filtro por comunidad)
├── obsidian/         se abre como vault de Obsidian
├── wiki/             artículos tipo Wikipedia navegables por agente (con --wiki)
├── GRAPH_REPORT.md   god nodes, conexiones sorprendentes, preguntas sugeridas
├── graph.json        grafo persistente, consultable semanas después
└── cache/            caché SHA256 — las re-corridas solo procesan lo cambiado
```

**Léelos en este orden: `GRAPH_REPORT.md` → `graph.html` → `obsidian/`.** El reporte es la señal; el HTML es la foto bonita.

### Comandos que de verdad vas a usar

```
/graphify ./raw --update                 # incremental, solo lo que cambió  ← el de todos los días
/graphify ./raw --mode deep              # más aristas INFERRED (más caro, más ruido)
/graphify query "¿qué conecta a movinsa con el problema de facturación?"
/graphify path "riveramont" "n8n"        # camino más corto entre dos nodos
/graphify explain "GoHighLevel"          # qué es este nodo y con qué se conecta
/graphify add https://arxiv.org/abs/...  # descarga la fuente, la guarda y actualiza el grafo
/graphify ./raw --wiki                   # artículos markdown navegables por agente
/graphify ./raw --mcp                    # servidor MCP stdio (el agente lo usa como herramienta nativa)
/graphify ./raw --graphml                # export a Gephi / yEd
/graphify ./raw --neo4j                  # genera cypher.txt si quieres subirlo a Neo4j
graphify hook install                    # rebuild automático en cada commit
```

### Automatizarlo en el VPS

```bash
# /opt/brain/bin/graph-sync.sh
#!/usr/bin/env bash
set -euo pipefail
cd /opt/brain/vault
graphify ./raw --update >> /opt/brain/logs/graph-$(date +%F).log 2>&1
cp graphify-out/GRAPH_REPORT.md wiki/tecnico/graph-report.md   # ← el único artefacto que entra al wiki
```

Timer semanal, sábado 04:00. **`graphify-out/` va al `.gitignore`; solo el `GRAPH_REPORT.md` se versiona**, porque es lo que el agente y tú van a leer.

### El detalle honesto: EXTRACTED / INFERRED / AMBIGUOUS

Cada arista viene etiquetada con su procedencia.

```bash
python3 - <<'PY'
import json, collections
g = json.load(open('graphify-out/graph.json'))
edges = g.get('edges') or g.get('links') or []
print(collections.Counter(e.get('type') or e.get('provenance') for e in edges))
PY
```

> Si el 70% de tus aristas son `INFERRED`, no tienes un grafo de tu conocimiento:
> tienes las asociaciones de un LLM sobre tu conocimiento. Útil para explorar, **nunca** para citar.
> Baja el `--mode deep` y vuelve a correr.

---

## 3. Graft — el grafo sobre tu código

```bash
npm install -g @nanonets/graft
cd ~/Developer/software/products/forge-cloud

graft init            # detecta agentes y cablea .claude/, .cursor/, etc.
graft build           # pasada estructural (tree-sitter) — sin API key, sin red
graft build --deep    # + resúmenes y agrupación semántica con LLM
graft viz             # visor local: pestañas Context / Code / Outline
```

Genera:
- `graft/*.md` — nodos legibles con resumen, extracto de código ("crux") y **links tipados `[[wikilink]]`**
- `graft/.graph/wiring.json` — grafo a nivel símbolo con resolución de llamadas con scope

Es un caché local regenerable: **va al `.gitignore`**, como `node_modules`.

Proveedores: `GRAFT_PROVIDER`, `GRAFT_API_KEY`, `GRAFT_MODEL`, `GRAFT_BASE_URL` — Anthropic, OpenAI y compatibles, OpenRouter, Fireworks, Groq, LiteLLM, modelos locales.

**Su benchmark propio** (162 corridas, Claude Sonnet 5): −46% tool calls, −42% tokens, −60% latencia, corrección 54% → 66% en SWE-bench Verified.

**Por qué importa para esta clase:** el output de Graft es markdown con wikilinks. **Es un LLM Wiki de tu codebase, generado solo.** Mismo patrón que Karpathy, pero como el código tiene AST, la mitad estructural sale gratis y determinista.

**Graft ≠ Graphify:**

| | Graft | Graphify |
|---|---|---|
| Dominio | código | cualquier carpeta (docs, PDFs, imágenes, código) |
| Extracción | tree-sitter + LSP + LLM | tree-sitter + Claude + Claude vision |
| Output primario | nodos markdown con wikilinks | `GRAPH_REPORT.md` + `graph.json` + HTML |
| Integración | statusline, sync por turno, avisos de blast-radius en Claude Code | skill `/graphify` + MCP |
| Úsalo para | que tu agente entienda el repo | descubrir estructura en material que no leíste |

---

## 4. Del grafo al wiki — el flujo que cierra el círculo

El grafo no se consulta a diario. Se **cosecha** una vez por semana.

```bash
# 1. Reconstruye
graphify ./raw --update

# 2. Cosecha (en Claude Code)
```

```
Lee graphify-out/GRAPH_REPORT.md.

Para cada "conexión sorprendente" y cada "pregunta sugerida":
1. Búscala en wiki/ — ¿ya está documentada?
2. Si NO está y es relevante para mi negocio, investiga en raw/ qué la sustenta
   y escribe/actualiza la página del wiki correspondiente.
3. Si está pero el grafo la contradice, márcalo en la página como
   "⚠️ contradicción detectada <fecha>" con las dos versiones y su fuente.
4. Ignora las que sean ruido — dime cuáles descartaste y por qué.

No copies el reporte al wiki. El reporte es desechable; las páginas son el activo.
Al terminar, añade una entrada a log.md con formato:
## [YYYY-MM-DD] graph-harvest | N conexiones revisadas, M páginas tocadas
```

Ese prompt está en `kit/prompts/graph-harvest.md`.

> **El grafo es un scout, no un archivo.** Su output se convierte en preguntas; las respuestas se archivan en el wiki. El grafo se tira y se regenera; el wiki se acumula.

---

## 5. Validación y rendimiento — cómo sabes si sirvió

### 5.1 Eval set (10 preguntas, 3 condiciones)

Escribe 10 preguntas **reales de tu negocio**: 5 de 1 hop, 5 multi-hop. Corre cada una en:

| Condición | Setup |
|-----------|-------|
| **A** — baseline | agente en una carpeta sin wiki |
| **B** — wiki | agente con `CLAUDE.md` + `index.md` |
| **C** — wiki + grafo | B + `GRAPH_REPORT.md` en contexto |

Registra por pregunta: **tokens de entrada**, **tool calls**, **correcta (sí/no)** — el juez eres tú.

```bash
bash kit/scripts/bench-tokens.sh          # corre las 30 combinaciones y arma la tabla
```

### 5.2 Cómo leer los resultados

| Resultado observado | Qué significa | Qué hacer |
|---------------------|---------------|-----------|
| B ≫ A en todo | el wiki funciona | listo, ya ganaste |
| B ≈ A | tu `CLAUDE.md` o tu `index.md` no dirigen bien al agente | arregla el schema **antes** de pensar en grafos |
| C ≈ B en multi-hop | el grafo no aporta en tu corpus | **no montes el grafo** — ahórrate el trabajo |
| C > B en multi-hop | el grafo encuentra puentes que el wiki no tiene | mantenlo semanal |
| C < B en 1 hop | overhead esperado | no metas el reporte en el contexto por defecto |

> El resultado más valioso de este ejercicio puede ser **"no necesitas grafo"**. Eso también es un entregable.

### 5.3 Salud del wiki

```bash
bash kit/scripts/wiki-lint.sh
```

| Métrica | Umbral sano | Si se pasa |
|---------|-------------|------------|
| Páginas huérfanas (sin links entrantes) | <10% | correr lint con el LLM para reconectarlas |
| Wikilinks rotos | 0 | arreglar o crear la página faltante |
| Páginas sin tocar >90 días | <20% | archivar o marcar `status: archivado` |
| Entidades sin página | 0 | crear página o quitar del diccionario |
| Ratio wikilinks/página | >4 | si es menor, tu wiki es una carpeta, no un grafo |

*Tu wiki hoy: 4,231 wikilinks / 665 notas = **6.4 links por nota**. Eso es un grafo sano.*

### 5.4 Costo real de la ingesta

Mide una semana antes de opinar:

```bash
grep -c "" logs/ingest-*.log                    # tamaño de los logs
ls -la ~/.claude/projects/*/                    # jsonl por sesión
```

Números de referencia públicos, para calibrar expectativas:
- GraphRAG clásico: **10-40x** el costo de indexado de un RAG vectorial. LazyGraphRAG lo bajó al **0.1%**.
- Graphify: **71.5x** menos tokens por consulta vs leer 52 archivos crudos — pero **~1x** con 6 archivos.
- Anthropic (memory tool + context editing): **84%** menos tokens y **+39%** de desempeño en tareas de búsqueda.

**La comparación honesta que debes hacer tú:** no es "grafo vs leer todo crudo". Es **"grafo vs mi `index.md` bien mantenido"**. Esa es la línea base real, y es mucho más dura de vencer.

---

## 6. Cuándo NO montar grafo

- Menos de ~100 fuentes → `index.md` sobra.
- Tu material ya está curado (todo pasó por ingesta) → el grafo te va a mostrar lo que ya sabes.
- No tienes lint corriendo → arregla primero la higiene del wiki; un grafo sobre un wiki podrido amplifica el ruido.
- Buscas "qué se parece a esto" y no "qué conecta con esto" → eso es búsqueda, usa `qmd` o `rg`.
- Quieres impresionar en una demo → el HTML es bonito y no aporta nada a tu operación diaria. Sé honesto contigo.

---

## 7. Cuando el wiki crece: qmd

A partir de ~300 páginas, `index.md` deja de caber cómodo en contexto.

```bash
# tobi/qmd — 28.9k ⭐, MIT, local, híbrido BM25 + vector + re-rank LLM
qmd index ~/Developer/obsidian/wiki/wiki
qmd search "facturación cliente hotelero"
```

Tiene CLI (el agente hace shell-out) y **servidor MCP** (herramienta nativa). Karpathy lo menciona en el gist y es explícito en que **es opcional**.

Orden correcto de escalamiento:

```
index.md  →  index.md + rg/grep  →  + qmd  →  + grafo
   ~100         ~300 páginas         ~1000      cuando multi-hop falle
```

No te saltes pasos. La mayoría de la gente que monta un grafo lo que necesitaba era un mejor `index.md`.
