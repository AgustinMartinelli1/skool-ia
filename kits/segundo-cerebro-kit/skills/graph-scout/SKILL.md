---
name: graph-scout
description: >
  Construye y cosecha el grafo de conocimiento sobre el material crudo del segundo cerebro
  (Graphify sobre raw/), y decide con datos si vale la pena mantenerlo. Usar cuando el usuario
  diga "construye el grafo", "corre graphify", "qué conexiones hay en mi material",
  "cosecha el grafo", "¿necesito un grafo?", o pregunte por relaciones entre entidades
  que el wiki no documenta.
---

# Graph Scout

El grafo es un **scout**, no un archivo. Su trabajo es decir **qué vale la pena curar** —
no reemplazar el wiki.

```
raw/ ──► graphify ──► GRAPH_REPORT.md ──► preguntas ──► ingest ──► wiki/
         (desechable, se regenera)                      (el activo, se acumula)
```

---

## Paso 0 — ¿De verdad necesita un grafo?

**Antes de construir nada**, verifica:

```bash
find raw -type f | wc -l
```

| Situación | Qué hacer |
|-----------|-----------|
| < 100 fuentes | **Dilo:** a esta escala el grafo da claridad estructural, no ahorro. Su `index.md` probablemente ya responde. Sugiere correr `bench-tokens.sh` primero. |
| Sin `wiki-lint.sh` corrido nunca | **Dilo:** un grafo sobre un wiki podrido amplifica el ruido. Lint primero. |
| Pregunta de tipo "qué se parece a esto" | No es trabajo de grafo. Usa `rg`/`qmd`. |
| > 100 fuentes + preguntas multi-hop que fallan | ✅ adelante |

No construyas el grafo solo porque lo pidieron. Di el trade-off, luego obedece si insisten.

---

## Paso 1 — Construir

```bash
bash scripts/graph-sync.sh          # incremental (--update)
bash scripts/graph-sync.sh --full   # reprocesa todo
```

Si falta la herramienta:
```bash
pip install graphifyy && graphify install     # pipx en macOS con entorno gestionado
```

El script ya reporta la **procedencia de las aristas**. Si más de la mitad son
`INFERRED`/`AMBIGUOUS`, díselo al usuario sin adornos: eso no es un grafo de su conocimiento,
son asociaciones del LLM sobre su conocimiento. Útil para explorar, nunca para citar.

---

## Paso 2 — Leer, en este orden

1. **`graphify-out/GRAPH_REPORT.md`** ← la señal: god nodes, conexiones sorprendentes, preguntas sugeridas
2. **`graphify-out/graph.html`** ← la foto (ábrela solo si el usuario quiere verla)
3. **`graphify-out/obsidian/`** ← se abre como vault, útil para comparar contra el wiki curado

**Nunca** empieces por el HTML. Es bonito y no aporta a la operación.

---

## Paso 3 — Cosechar hacia el wiki

Sigue `prompts/graph-harvest.md`:

- **God nodes sin página en el wiki** → son puntos ciegos. El hallazgo principal.
- **Conexiones sorprendentes** → verifica cada una en `raw/` antes de escribir nada.
  Clasifica: ✅ real y no documentada · 📄 ya documentada (crea el wikilink faltante) · ❌ ruido.
- **Preguntas sugeridas** → responde las relevantes y archívalas como páginas.
- **Contradicciones grafo vs wiki** → marca, no sobrescribas.

**Nunca copies el reporte al wiki.** El reporte es desechable; las páginas son el activo.

---

## Paso 4 — El veredicto honesto

Al terminar la cosecha, responde explícitamente:

> ¿El grafo aportó algo que el wiki no tenía?

Si la respuesta es "casi nada", **dilo**. Es información valiosa: significa que el material
crudo ya estaba bien curado y que mantener el grafo es trabajo sin retorno.

Recomienda una de tres:
- **Mantener semanal** — encontró conexiones reales
- **Correr trimestral** — encontró poco pero algo
- **Apagarlo** — solo confirmó lo que el wiki ya sabía

---

## Paso 5 — Medir (cuando el usuario dude)

```bash
bash scripts/bench-tokens.sh
```

Compara wiki solo (B) vs wiki + grafo (C). Si C ≈ B en multi-hop, la recomendación correcta
es apagar el grafo.

---

## Contexto para responder dudas

- **Graphify** (`Graphify-Labs/graphify`, Apache-2.0): NetworkX + Leiden + tree-sitter + Claude
  (con visión) + vis.js. Local, sin Neo4j, sin servidor. Aristas etiquetadas por procedencia.
- **Graft** (`NanoNets/Graft`, MIT, npm): grafo de **código**. Si el usuario pregunta por su repo
  y no por sus notas, esa es la herramienta: `graft init && graft build && graft viz`.
- **qmd** (`tobi/qmd`, MIT): búsqueda híbrida local BM25 + vector sobre markdown. Para cuando el
  wiki pasa de ~300 páginas y `index.md` ya no cabe cómodo. **No es un grafo** — es búsqueda.

Orden correcto de escalamiento — no te saltes pasos:
```
index.md → index.md + rg → + qmd → + grafo
```

## Higiene

`graphify-out/`, `graft/` y `.graft/` van al `.gitignore`. Son caché regenerable.
Lo único que se versiona es `wiki/tecnico/graph-report.md`.
