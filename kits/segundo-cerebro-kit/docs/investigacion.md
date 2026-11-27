# Investigación — Segundo cerebro (LLM Wiki) vs Graph Engineering

> Documento base de la clase. Fecha de corte: 2026-08-17.
> Todo dato con fuente al final. Los números de estrellas y benchmarks son de hoy —
> vuelve a verificarlos antes de repetirlos en vivo.

---

## 1. El patrón Karpathy — qué dijo exactamente

Gist original: `gist.github.com/karpathy/442a6bf555914893e9891c11519de94f` — publicado **2026-04-04**, archivo `llm-wiki.md`. No es una implementación, es un *idea file* diseñado para copiar-pegar dentro de tu agente.

### La tesis en una línea

> "Obsidian es el IDE; el LLM es el programador; el wiki es el codebase."

El contraste que plantea es contra RAG: en RAG el LLM **redescubre** el conocimiento en cada consulta y nada se acumula. En el LLM Wiki el LLM **compila** el conocimiento una vez y lo **mantiene actualizado**. La frase clave del gist:

> "The wiki is a persistent, compounding artifact."

### Las 3 capas

| Capa | Quién escribe | Quién lee | Mutabilidad |
|------|---------------|-----------|-------------|
| **Raw sources** | tú (curas) | el LLM | **inmutable** — el LLM nunca la edita |
| **El wiki** | el LLM | tú | el LLM la posee entera |
| **El schema** (`CLAUDE.md`) | tú + el LLM en co-evolución | el LLM en cada sesión | viva |

La capa 3 es la que la gente se salta y es la que hace la diferencia: *"it's what makes the LLM a disciplined wiki maintainer rather than a generic chatbot."*

### Las 3 operaciones

1. **Ingest** — sueltas una fuente, el LLM la lee, la discute contigo, escribe una página de resumen, actualiza el índice, actualiza las páginas de entidades y conceptos afectadas, y añade una entrada al log. *Una sola fuente puede tocar 10-15 páginas.*
2. **Query** — preguntas contra el wiki. **El insight importante: una buena respuesta se archiva como página nueva.** Tus exploraciones componen igual que las fuentes.
3. **Lint** — health-check periódico: contradicciones entre páginas, claims obsoletos, páginas huérfanas sin links entrantes, conceptos mencionados sin página propia, cross-references faltantes, huecos de datos.

### Los 2 archivos especiales

- **`index.md`** — orientado a contenido. Catálogo de todo con link + una línea + metadata. *"This works surprisingly well at moderate scale (~100 sources, ~hundreds of pages) and avoids the need for embedding-based RAG infrastructure."*
- **`log.md`** — cronológico, append-only. Tip del gist: prefijo consistente (`## [2026-04-02] ingest | Título`) para que `grep "^## \[" log.md | tail -5` sea tu API.

### Herramienta opcional que él menciona

**qmd** (`tobi/qmd`, 28.9k ⭐, MIT, TypeScript, activo) — motor de búsqueda local sobre markdown, híbrido BM25 + vector + re-ranking LLM, on-device, con CLI y servidor MCP. Karpathy es explícito: **es opcional**, el `index.md` basta para wikis realistas.

### Por qué funciona (su argumento, no el mío)

> "The tedious part of maintaining a knowledge base is not the reading or the thinking — it's the bookkeeping. Humans abandon wikis because the maintenance burden grows faster than the value. LLMs don't get bored."

Referencia histórica que cita: el **Memex de Vannevar Bush (1945)**. La pieza que Bush no resolvió fue *quién hace el mantenimiento*. El LLM la resuelve.

---

## 2. Dónde está tu sistema actual respecto al patrón

Tu wiki (`~/Developer/obsidian/wiki/`) al 2026-08-17:

| Métrica | Valor |
|---------|-------|
| Notas markdown | **665** |
| Peso total | 9.1 MB |
| Wikilinks totales | **4,231** |
| Destinos únicos enlazados | 1,065 |
| Entidades en el diccionario | 182 |
| Entradas de diario | 106 días |
| Páginas de personas | ~100 |
| Páginas de proyectos | 38 |

**Cobertura del patrón Karpathy:**

| Pieza del gist | Tu implementación | Estado |
|----------------|-------------------|--------|
| Raw sources inmutables | `raw/daily/<fecha>/` + `raw/notas-previas/` | ✅ |
| Wiki generado por LLM | `wiki/` (proyectos, personas, clientes, negocio, técnico) | ✅ |
| Schema | `wiki/CLAUDE.md` + `~/.claude/CLAUDE.md` global | ✅ **doble capa, mejor que el gist** |
| `index.md` | 124 KB, mapa completo | ✅ |
| `log.md` | 460 KB, cronológico inverso | ⚠️ el gist pide append-only con prefijo parseable |
| Ingest | `daily-harvest.sh` + `prompts/daily-digest.md` + skill `daily-harvest` | ✅ **automatizado, el gist lo hace manual** |
| Query | manual, sesión por sesión | ⚠️ falta el "archiva la respuesta como página" |
| Lint | — | ❌ **el hueco grande** |
| Buscador (qmd) | — | ❌ opcional, ya estás en el rango donde ayuda |

**Tres cosas que tú tienes y el gist no** (y que son el contenido diferencial de la clase):

1. **`entidades.md` — diccionario de aliases.** El gist asume que el LLM unifica entidades por similitud. En la práctica no lo hace: "Ana O" en Zoom y "Ana Osandón" en Little Bird terminan como dos páginas. Tu regla de conexión de entidades en el `CLAUDE.md` global es una corrección real al patrón.
2. **Ingesta multi-fuente automatizada.** Karpathy ingiere artículos que él clipea. Tú ingieres sesiones de Claude Code (jsonl), transcripciones de Zoom (mlx_whisper local), Little Bird, OpenClaw y markdowns nuevos de `~/Developer`, con registro de hash para no re-indexar. Eso es un nivel arriba.
3. **`diario/` como backbone temporal.** El gist tiene `log.md` (qué hizo el LLM). Tú tienes además una entrada narrativa por día (qué pasó en tu negocio). Responde preguntas que el log no responde: *"¿qué quedó pendiente cuando hablamos con Z?"*.

**Los tres huecos honestos** (esto también se enseña):

1. No hay **lint** — con 665 notas ya hay contradicciones y huérfanas que nadie ha revisado.
2. `log.md` de 460 KB es un archivo que ningún agente lee entero: hay que rotarlo por año/trimestre.
3. No hay **medición**: nadie sabe cuántos tokens cuesta responder una pregunta con el wiki vs sin él. Eso lo arreglamos en clase con el eval set.

---

## 3. Graph engineering — qué es realmente

"Graph engineering" en el contexto de agentes = **construir explícitamente el grafo de entidades y relaciones de tu corpus, y consultarlo por travesía en vez de por similitud vectorial.**

Tres familias, no confundirlas:

| Familia | Ejemplos | Qué modela | Dónde vive |
|---------|----------|------------|------------|
| **GraphRAG documental** | Microsoft GraphRAG, LazyGraphRAG, LightRAG, nano-graphrag | entidades y relaciones extraídas de documentos | índice offline + query engine |
| **Memoria temporal de agente** | Zep/Graphiti, Cognee, Mem0 (híbrido) | hechos con validez temporal (`válido desde`/`hasta`) | servicio + Neo4j/FalkorDB |
| **Grafo de artefactos** | Graft, Graphify, Compass | símbolos, archivos, conceptos de tu repo/carpeta | archivos locales regenerables |

Para un segundo cerebro personal solo la tercera familia tiene sentido en costo/beneficio. Las otras dos son infraestructura de producto, no de PKM.

### El costo real de un grafo

Todo grafo se paga en **ingesta**: cada documento pasa por una o más pasadas de extracción con LLM. Ese es el número que la gente ignora.

- Microsoft GraphRAG clásico: **10-40x** el costo de indexado de un RAG vectorial ($50-200 por corpus mediano).
- **LazyGraphRAG** (finales 2024) tiró el costo de indexado al **0.1%** del GraphRAG completo, igualando calidad en queries locales, y **700x** menos costo en queries globales. Esta es la razón por la que en 2026 el grafo dejó de ser prohibitivo.
- Consulta: vectorial = 1 embedding + 1 lookup ANN. Grafo = extracción de entidades + travesía multi-hop + resumen de comunidad + síntesis. Más caro por consulta, mejor respuesta en preguntas relacionales.

### Cuándo el grafo gana, con datos

- **Multi-hop.** En un subconjunto de HotPotQA, recall estructurado (Cognee, Graphiti) 0.85 de corrección vs 0.54 de recall por chunks (Mem0). *Advertencia: las configuraciones no estaban emparejadas — cítalo como señal, no como prueba.*
- **Razonamiento temporal.** LongMemEval con GPT-4o: Zep/Graphiti **63.8%** vs Mem0 **49.0%**. 15 puntos por modelar el tiempo como dimensión de primera clase.
- **Práctica emergente 2026: Adaptive RAG.** Un clasificador enruta cada pregunta: factual de 1-2 hops → vectorial (más rápido y barato, igual de acertado); multi-hop relacional → grafo. Y antes de montar grafo, agotar **retrieval híbrido** (BM25 + denso), que consistentemente gana 15-30% en recall sobre cualquiera de los dos solo.

**Traducción a la clase:** el equivalente personal de "retrieval híbrido antes que grafo" es **"index.md bien mantenido antes que grafo"**. La mayoría de la gente no necesita el grafo; necesita un índice honesto.

---

## 4. Los dos repos que pusiste sobre la mesa

### Graft — NanoNets/Graft

| | |
|---|---|
| Estrellas | 3,165 (17 ago 2026) |
| Licencia | MIT · TypeScript · npm `@nanonets/graft` |
| Creado | 2026-07-03 · último push hoy |
| Qué es | **capa de contexto persistente para agentes de código** |

**Arquitectura — dos pasadas:**
1. **Estructural**: tree-sitter parsea símbolos, funciones, clases y aristas de llamada. Determinista, sin API key, sin red.
2. **Semántica**: un LLM resume archivos y los agrupa en nodos curados (subsistemas, conceptos), cacheados por hash de contenido.

**Dos artefactos:**
- `graft/*.md` — nodos legibles por humano con resumen, extractos de código ("crux") y **links tipados `[[wikilink]]`**
- `graft/.graph/wiring.json` — grafo de código a nivel símbolo con resolución de llamadas con scope

**Sin base de datos.** El grafo vive como markdown + JSON, es un caché local regenerable (va al `.gitignore`, como `node_modules`). 21 lenguajes en 3 niveles de fidelidad, con LSP opcional para precisión de compilador.

```bash
npm install -g @nanonets/graft
graft init                 # detecta agentes instalados y cablea .claude/, .cursor/
graft build                # solo estructural, sin API key
graft build --deep         # + resúmenes LLM
graft viz --port 5000      # el visor de 3 pestañas: Context / Code / Outline
```

**Benchmark que publican** (162 corridas, Claude Sonnet 5): −46% tool calls, −42% tokens, −60% latencia, corrección 54% → 66% en SWE-bench Verified (+12 pts).

**El detalle que importa para nuestra clase:** Graft genera **un LLM-wiki de tu codebase, con wikilinks, automáticamente**. Es literalmente el patrón Karpathy aplicado a código y con la extracción estructural gratis porque el código tiene AST. Ese paralelismo es el mejor puente pedagógico entre los dos temas de la clase.

### Graphify — safishamsi → **Graphify-Labs/graphify**

⚠️ **El repo se movió de org.** `safishamsi/graphify` redirige (301) a `Graphify-Labs/graphify`. Actualiza el link antes de la clase.

| | |
|---|---|
| Estrellas | 107,412 (17 ago 2026) — número atípico, trátalo como señal de hype, no de calidad |
| Licencia | Apache-2.0 · Python · PyPI `graphifyy` v0.9.45 |
| Creado | 2026-04-03 · último push 2026-08-16 |
| Qué es | **skill de Claude Code que convierte cualquier carpeta en grafo de conocimiento** |

Se posiciona *explícitamente* sobre el patrón Karpathy — cita textual de su README:

> "Andrej Karpathy keeps a `/raw` folder where he drops papers, tweets, screenshots, and notes. graphify is the answer to that problem."

**Stack:** NetworkX + Leiden (graspologic) para detección de comunidades + tree-sitter para código + Claude (incluida visión, para screenshots/diagramas/pizarrones) + vis.js para el HTML. **Sin Neo4j, sin servidor, todo local.** Neo4j y FalkorDB son extras opcionales.

**Salida:**
```
graphify-out/
├── graph.html        grafo interactivo (click, búsqueda, filtro por comunidad)
├── obsidian/         se abre como vault de Obsidian  ← la pieza que nos importa
├── wiki/             artículos tipo Wikipedia navegables por agente (--wiki)
├── GRAPH_REPORT.md   god nodes, conexiones sorprendentes, preguntas sugeridas
├── graph.json        grafo persistente, consultable semanas después
└── cache/            caché SHA256, re-corridas solo procesan lo cambiado
```

**Lo más honesto del proyecto:** cada arista se etiqueta `EXTRACTED`, `INFERRED` o `AMBIGUOUS`. Siempre sabes qué encontró vs qué adivinó. Eso es exactamente lo que le falta a la mayoría de herramientas de grafo.

**Su benchmark:** 71.5x menos tokens por consulta vs leer los archivos crudos, en un corpus mixto de 52 archivos (repos de Karpathy + 5 papers + 4 imágenes). Y son honestos sobre la letra chica — con 6 archivos la reducción es ~1x porque el corpus cabe en la ventana de contexto:

> "Token reduction scales with corpus size. 6 files fits in a context window anyway, so graph value there is structural clarity, not compression."

**La letra chica que TÚ debes decir en clase:** ese 71.5x es contra *leer todo el corpus crudo*, que es la línea base tonta. Contra un `index.md` bien mantenido la ventaja es mucho menor. El grafo no compite con tu wiki; compite con tu carpeta `raw/` sin procesar.

---

## 5. Qué están haciendo los tops

**Anthropic — la respuesta es un filesystem, no una base de grafos.**
La herramienta de memoria (`memory_20250818`) trata la memoria como **archivos locales que Claude lee y escribe**. La justificación de diseño es reveladora: eligieron filesystem sobre key-value porque el modelo ya está entrenado exhaustivamente en operaciones de archivo (`view`/`create`/`str_replace`) — no hace falta enseñarle nada. Combinada con context editing: **84% de ahorro de tokens y +39% de desempeño** en tareas de búsqueda web. Y en Agent Skills el principio rector es **progressive disclosure**: el agente no carga la skill entera, carga el nombre, y el cuerpo solo cuando lo necesita.
→ **Esto es el argumento más fuerte de toda la clase.** El laboratorio que entrena el modelo llegó a la misma conclusión que Karpathy: markdown en disco, jerárquico, cargado bajo demanda.

**Gartner** puso Semantic Layers y GraphRAG en los Top Trends de Data & Analytics 2026. El grafo es el segmento de más rápido crecimiento en investigación de IA.

**Glean** — valuación de $7.2B tras duplicar ARR a $200M en 9 meses. Su núcleo es un **knowledge graph consciente de permisos**. La lección: en empresa, el grafo no es para razonar mejor, es para saber *quién puede ver qué*.

**Palantir** — apuesta de ontología primero, desde 2012, mientras la industria BI perfeccionaba capas semánticas. Foundry/AIP es, en forma gobernada, la misma arquitectura que los demás ensamblan con componentes sueltos.

**Microsoft** — LazyGraphRAG como la corrección de costo a su propio GraphRAG.

**Zep / Cognee / Mem0 / Letta** — la carrera de memoria de agente. Zep gana en temporalidad, Cognee en multi-hop, Mem0 en adopción y facilidad.

**La convergencia:** dos ecosistemas — el stack abierto (Obsidian + grafos de propiedades + vectores + retrieval híbrido) y la plataforma vertical integrada (Palantir). Para un emprendedor solo o un equipo chico, el primero es el único viable.

---

## 6. Decisión: qué recomiendo y por qué

### La recomendación

**Wiki markdown (patrón Karpathy) como capa primaria y única fuente de verdad. Graphify como capa de descubrimiento sobre `raw/`, opcional, regenerable y desechable. Graft solo en repos de código. qmd cuando el wiki pase de ~300 páginas.**

### Por qué el wiki es la capa primaria y no el grafo

1. **El grafo es derivado; el wiki es el activo.** Un grafo se regenera en minutos desde las fuentes. Un wiki curado, con tus decisiones, tus clientes y tu criterio, no se regenera con nada. Lo que no se puede regenerar es lo que se respalda, se versiona y se protege.
2. **Un nodo no es una página.** El grafo tiene "Ana Osandón" como nodo con 14 aristas. El wiki tiene `personas/ana-osandon.md` con qué le prometiste, cuándo, y qué quedó pendiente. El agente necesita lo segundo para trabajar.
3. **El costo por consulta cotidiana es menor.** 9 de cada 10 preguntas de tu día son de 1 hop ("¿en qué quedamos con movinsa?"). `index.md` → 1 archivo → respuesta. El grafo cobra extracción + travesía + síntesis para llegar al mismo lugar.
4. **Anthropic diseñó su memoria así.** Ver §5.
5. **Portabilidad.** Markdown plano + git. Sin servidor, sin DB, sin vendor. Si mañana cambias de modelo o de agente, tu wiki sigue funcionando. Un `graph.json` de una herramienta en v0.9.45 no da esa garantía.

### Por qué el grafo sí entra — y exactamente dónde

El grafo entra donde el wiki es estructuralmente ciego: **el material que aún no has leído.**

Tu `raw/` tiene 106 días de transcripciones, sesiones y markdowns. Nadie los ha leído todos. El wiki solo contiene lo que el harvest alcanzó a curar. El grafo sobre `raw/` responde la pregunta que el wiki no puede: **"¿qué conexiones hay en mi material que yo nunca noté?"**

Es un **scout**, no un archivo. Su output no se consulta a diario: se convierte en preguntas, y las respuestas a esas preguntas se archivan como páginas del wiki. El grafo se tira y se regenera; el wiki se acumula.

### El pipeline completo

```
   FUENTES                CAPA GRAFO (desechable)        CAPA WIKI (activo)
   ────────               ───────────────────────        ──────────────────
   Zoom ──┐
   CC   ──┤                 graphify ./raw
   LB   ──┼──► raw/  ──►    ├─ GRAPH_REPORT.md   ──►  preguntas ──► ingest ──► wiki/
   MDs  ──┤    (inmutable)  ├─ conexiones sorpresa                            ├─ proyectos/
   Web  ──┘                 └─ god nodes                                      ├─ personas/
                                    │                                         ├─ diario/
                                    │  regenerable, .gitignore                └─ index.md
                                    ▼                                              │
                            graph.html (lo miras tú)                               │
                                                                                   ▼
                                                                       CLAUDE.md ──► agentes
                                                                                  (Claude Code,
                                                                                   Hermes, OpenClaw)
```

### La regla de decisión — 3 preguntas

| Pregunta | Respuesta | Herramienta |
|----------|-----------|-------------|
| ¿La unidad de conocimiento es una **entidad que evoluciona** (persona, proyecto, cliente, decisión)? | sí | **wiki markdown** |
| ¿La pregunta es **"qué conecta A con B"** sobre corpus que no leíste? | sí | **grafo (Graphify)** |
| ¿El corpus es **código**? | sí | **Graft** |
| ¿Tienes **menos de ~100 fuentes**? | sí | **solo `index.md`** — el grafo cuesta más de lo que da |
| ¿Tu wiki pasa de **~300 páginas** y el índice ya no alcanza? | sí | **+ qmd** (BM25 + vector local) |

### Cuál es "mejor" — la respuesta honesta

Ninguno. Compiten en ejes distintos y la métrica correcta es **tokens por respuesta correcta**:

| | Wiki markdown | Grafo |
|---|---|---|
| Precisión en 1 hop | **alta** | media (el nodo no tiene matiz) |
| Precisión multi-hop | media (depende de los wikilinks) | **alta** |
| Costo de ingesta | alto (LLM cura y escribe) | alto (LLM extrae) |
| Costo por consulta | **bajo** (1-3 archivos) | medio-alto (travesía + síntesis) |
| Descubrimiento de lo desconocido | **nulo** — solo sabe lo que curaste | **alto** — encuentra clusters que no viste |
| Se regenera | ❌ irreemplazable | ✅ en minutos |
| Portabilidad | **total** (md + git) | atada a la herramienta |
| Legible por humano | ✅ | el HTML sí, el JSON no |

**Se complementan porque uno cubre exactamente el punto ciego del otro:** el wiki es preciso pero solo sabe lo que ya curaste; el grafo es impreciso pero ve todo lo que nunca leíste.

### Lo que NO recomiendo, y por qué

| Alternativa | Por qué no (para este caso) |
|-------------|------------------------------|
| Neo4j / FalkorDB propio | servidor + esquema + mantenimiento. Todo el beneficio, con 10x la fricción, para un corpus de una persona. |
| Zep / Graphiti | excelente memoria temporal, pero es infraestructura de producto. Para un PKM personal es un martillo para un clavo. |
| Mem0 | memoria de personalización drop-in. No te deja un artefacto que puedas leer, versionar y llevarte. |
| Microsoft GraphRAG completo | costo de indexado 10-40x. LazyGraphRAG lo arregló, pero sigue siendo pipeline de empresa. |
| Notion / Roam / Logseq | no es markdown plano operable por agentes sin API, o el grano "bloque" no encaja con "página por entidad". |
| Solo grafo, sin wiki | pierdes matiz, promesas, decisiones y fechas. Un grafo no te dice qué le prometiste a un cliente. |
| Solo vectores sobre el vault | responde "qué se parece a esto", nunca "qué se sabe de esto". Sin acumulación. |

---

## 7. Cómo se valida que funciona (esto va en vivo)

No se valida con un screenshot bonito del grafo. Se valida con un **eval set** y dos números.

**Protocolo (está en `kit/eval/`):**

1. Escribe 10 preguntas reales de tu negocio: **5 de 1 hop** (factual: "¿cuál es el stack de movinsa?") y **5 multi-hop** ("¿qué clientes comparten el mismo problema que resolvimos en X?").
2. Corre cada una en 3 condiciones:
   - **A** — agente sin wiki (solo `~/Developer` crudo)
   - **B** — agente con `CLAUDE.md` + `index.md` (wiki)
   - **C** — agente con wiki + `GRAPH_REPORT.md` del grafo
3. Registra por pregunta: **tokens de entrada**, **número de tool calls**, **correcta sí/no** (lo juzgas tú, tú eres la fuente de verdad).

**Qué esperar honestamente:**

| | 1 hop | multi-hop |
|---|---|---|
| A (sin nada) | caro, a veces correcto | casi siempre falla o alucina |
| B (wiki) | **el ganador** — 1-3 archivos, correcto | correcto si los wikilinks existen |
| C (wiki + grafo) | igual que B, con overhead | **el ganador** — encuentra el puente que el wiki no tenía |

Si en tu corpus B ≈ C en multi-hop, **la conclusión correcta es no montar el grafo**. Enseñar eso da más credibilidad que vender la herramienta.

**Señales de salud del wiki** (script `wiki-lint.sh`): % de páginas huérfanas (sin links entrantes), links rotos, páginas sin actualizar en >90 días, entidades sin página, contradicciones detectadas por el LLM.

---

## Fuentes

- [Karpathy — llm-wiki (gist original, 2026-04-04)](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [NanoNets/Graft](https://github.com/NanoNets/Graft) · [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) · [tobi/qmd](https://github.com/tobi/qmd)
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Anthropic — Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- [Claude Memory Tool — guía práctica](https://apito.ai/en/blog/dev-guides/claude-memory-tool-guide/) · [Exploring Anthropic's Memory Tool — L. Monigatti](https://www.leoniemonigatti.com/blog/claude-memory-tool.html)
- [Cognee — Knowledge graph memory benchmarks (vs Mem0, Graphiti, LightRAG)](https://www.cognee.ai/blog/deep-dives/knowledge-graph-memory-benchmarks)
- [Mem0 vs Zep (Graphiti) — Vectorize](https://vectorize.io/articles/mem0-vs-zep)
- [RAG vs GraphRAG: A 2026 Decision Framework](https://cruxdigits.nl/blog/rag-vs-graphrag-2026/) · [GraphRAG vs Vector RAG — Casys](https://casys.ai/blog/graphrag-vs-vectorrag)
- [Ontologies, Context Graphs and Semantic Layers: What AI Actually Needs in 2026](https://contextandchaos.substack.com/p/ontologies-context-graphs-and-semantic)
- [Glean duplica ARR a $200M — Futurum](https://futurumgroup.com/insights/glean-doubles-arr-to-200m-can-its-knowledge-graph-beat-copilot/)
- [smixs/agent-second-brain](https://github.com/smixs/agent-second-brain) · [eugeniughelbur/obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain) · [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian)
- [Hermes Agent — Docker / gateway docs](https://hermes-agent.nousresearch.com/docs/user-guide/docker)
