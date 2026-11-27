<div align="center">

<img src="assets/banner.svg" alt="segundo cerebro — tu IA no tiene mala memoria, no tiene memoria" width="100%">

<br><br>

[![test](https://github.com/Carlos-Dominguez-faber/segundo-cerebro-kit/actions/workflows/test.yml/badge.svg)](https://github.com/Carlos-Dominguez-faber/segundo-cerebro-kit/actions/workflows/test.yml)
[![python](https://img.shields.io/badge/python-%E2%89%A53.9-2BFF6A?labelColor=071B0E)](https://python.org)
[![dependencias](https://img.shields.io/badge/dependencias-0-2BFF6A?labelColor=071B0E)](scripts/)
[![demos](https://img.shields.io/badge/demos_listos-3-EEB53B?labelColor=071B0E)](#-los-tres-proyectos-fantasma)
[![license](https://img.shields.io/badge/licencia-MIT-EEB53B?labelColor=071B0E)](LICENSE)
[![Imperio Agéntico](https://img.shields.io/badge/Imperio_Ag%C3%A9ntico-La_Forja-EEB53B?labelColor=071B0E)](https://skool.com/imperio)

**[Si vienes de la clase](#si-vienes-de-la-clase-empieza-aquí) · [Quickstart](#-quickstart) · [Las 3 capas](#-las-tres-capas) · [Los 3 demos](#-los-tres-proyectos-fantasma) · [Wiki o grafo](#-wiki-o-grafo-la-regla-de-decisión) · [Medir](#-medir-antes-de-construir) · [Limitaciones](#-limitaciones-honestas)**

</div>

---

Tu IA no falla por falta de capacidad. Falla porque **todos los días le vuelves a
explicar quién eres.**

Eso no es un problema de modelo, es de arquitectura. RAG es un buscador con amnesia:
encuentra el pedazo parecido y lo olvida. Este kit implementa la alternativa —
el patrón **LLM Wiki** de Karpathy: un wiki de markdown que **el agente escribe y
mantiene**, donde el conocimiento se compila una vez y se queda.

> [!NOTE]
> **Cero dependencias. Cero API keys. Cero servidor.** Un requisito: Python 3.9+.
> Todo son scripts de shell y de Python, y archivos de texto que tu agente lee.
> Los tres demos corren sin instalar nada.

---

## Si vienes de la clase, empieza aquí

Tres puertas según qué te interese. Ninguna requiere instalar nada para empezar.

| | Empieza en | Para qué sirve |
|---|---|---|
| **"quiero verlo funcionando ya"** | **[Los 3 demos →](#-los-tres-proyectos-fantasma)** | Un estudio ficticio con clientes, juntas y cuatro meses de historia. Abres Claude Code ahí y preguntas. Sin instalar nada. |
| **"quiero montarlo con mis cosas"** | **[Quickstart →](#-quickstart)** | Dos comandos y tu vault existe. Lo demás es meter fuentes reales. |
| **"¿necesito un grafo o no?"** | **[La regla de decisión →](#-wiki-o-grafo-la-regla-de-decisión)** | Cinco preguntas. La respuesta correcta suele ser "todavía no". |

---

## El antes / después

Misma pregunta, mismo modelo, mismo día. Lo único que cambia es si hay un cerebro debajo.

<table>
<tr>
<th width="50%">🔴 Carpeta vacía · "¿qué le prometí a El Faro?"</th>
<th width="50%">🟢 Con el wiki · la misma pregunta</th>
</tr>
<tr>
<td valign="top">

```
· ls -R              (0 resultados)
· grep -r "El Faro"  (0 resultados)

▲ No tengo información sobre
  "El Faro". ¿Podrías darme
  más contexto sobre este
  cliente?

3 tool calls
```

**Exploró a ciegas y te devolvió
la pregunta.** Y mañana otra vez.

</td>
<td valign="top">

```
· leyendo index.md…
· leyendo wiki/clientes/el-faro.md…

▲ Distribuidora El Faro — julio 2026
  Conciliación  $58,000  en curso
  Cartera       $18,000  en curso

  BLOQUEADO: accesos al portal
  pedidos 2026-08-01 · 16 días

  Mismo patrón que tus otros 2 clientes.

2 archivos leídos
```

**Montos, fechas, bloqueo y el patrón
que lo conecta.** Con la fuente citada.

</td>
</tr>
</table>

La diferencia no es el prompt. Es que alguien —el agente— hizo el bookkeeping.

---

## 🧠 Las tres capas

<img src="assets/capas.svg" alt="Las tres capas: raw inmutable, wiki que escribe el LLM, y CLAUDE.md como contrato" width="100%">

El contrato es inviolable y está codificado hasta en los permisos:

```json
"deny": ["Write(/opt/brain/vault/raw/**)"]
```

Así la inmutabilidad de las fuentes no depende de la buena voluntad del modelo.

---

## 🚀 Quickstart

### Paso 1 · Traer el kit

```bash
git clone https://github.com/Carlos-Dominguez-faber/segundo-cerebro-kit.git
cd segundo-cerebro-kit
bash scripts/brain-init.sh ~/mi-cerebro
```

Crea la estructura, los prompts, el `.gitignore` y el repo git. Es idempotente:
puedes correrlo sobre un vault existente sin romper nada.

### Paso 2 · Personalizar el contrato

Abre `~/mi-cerebro/CLAUDE.md` y edita las secciones marcadas `[PERSONALIZA]`.

> [!IMPORTANT]
> Este es el paso que la gente se salta y el que decide si el sistema funciona.
> Sin contexto de negocio en el contrato, el agente escribe un wiki genérico.

### Paso 3 · Meter cinco fuentes reales

No de prueba. Un artículo que sí leíste, una transcripción de verdad, tus notas de
la semana. El sistema solo demuestra su valor con material propio.

```bash
cd ~/mi-cerebro
bash scripts/brain-harvest.sh     # recolecta sesiones, juntas, markdowns nuevos
```

### Paso 4 · La primera ingesta

```bash
claude
> Procesa raw/daily/<hoy>/ según prompts/ingest.md
```

Una sola fuente toca entre 5 y 15 páginas: crea el diario del día, actualiza
proyectos y personas, resuelve entidades contra el diccionario, cruza fuentes entre
sí y marca las contradicciones sin resolverlas.

### Paso 5 · Instalar las skills (opcional)

```bash
cp -r skills/* ~/.claude/skills/
```

`segundo-cerebro` (ingest · query · lint · doctor) y `graph-scout` (construir y
cosechar el grafo, y decidir si vale la pena mantenerlo).

---

## 👻 Los tres proyectos fantasma

Un estudio de automatización ficticio, **Nodo Sur**, en Mérida: tres clientes, tres
proyectos, cuatro meses de historia. Todo inventado — **por eso se puede abrir en
pantalla sin exponer a ningún cliente real.**

```bash
cd demos
python3 seed.py           # regenera los vaults de las demos 1 y 2
python3 seed-codigo.py    # regenera el repo de código de la demo 3
```

### 1 · `demo-1-wiki` — el agente que ya sabe

24 páginas curadas. Abre Claude Code ahí y pregunta:

```
¿Qué le prometí a El Faro y qué falta entregar?
¿Qué patrón se repite entre mis tres clientes y cuánto me está costando?
¿El alcance de Sonrisa Maya incluye los pagos?
```

La tercera es la interesante: responde que hay una **contradicción sin resolver**
—en junio el cliente los pidió, en agosto dijo que no— con las dos fechas y las dos
fuentes. No eligió una versión y la escribió como verdad.

> Un wiki que resuelve solo las contradicciones es un wiki que te miente con confianza.

### 2 · `demo-2-wiki-grafo` — el grafo encuentra lo que el wiki no sabe

El mismo wiki, más **15 fuentes crudas** que nunca pasaron por la ingesta.

```bash
cd demos/demo-2-wiki-grafo
python3 ../mini-grafo.py ./raw --wiki ./wiki --out grafo-out
cat grafo-out/GRAPH_REPORT.md
```

```
── God nodes ─────────────────────────────
  Distribuidora El Faro   17   sí
  Hotel Kaan Ha           13   sí
  estados de cuenta        9   🆕 punto ciego
  webhooks                 8   🆕 punto ciego
  Pagalo MX                7   🆕 punto ciego
  Café Xtabentún           7   🆕 punto ciego

▲ 6 de los 10 nodos centrales NO existen en tu wiki
```

Y entonces **lo verificas a mano**, que es lo que separa un hallazgo de un adorno:

```bash
grep -rl "Pagalo" raw/
```

| Fuente | Cliente | Qué dice |
|---|---|---|
| `2026-07-09/transcripts.md` | clínica dental | "le llegó dos veces el mensaje… por Pagalo" |
| `2026-08-05/notas.md` | distribuidora | "su pasarela manda el webhook repetido" |
| `2026-08-14/transcripts.md` | hotel | "nos manda el mismo aviso dos o tres veces" |

Tres clientes, tres industrias, el mismo problema — dicho de pasada al final de tres
llamadas distintas, y nunca conectado por nadie.

### 3 · `demo-3-graft` — cuando el corpus es código

El motor de conciliación que el wiki de las otras dos demos describe. 20 archivos de
TypeScript con imports reales.

```bash
cd demos/demo-3-graft
python3 ../mini-grafo-codigo.py ./src
```

```
── Blast radius: tocar esto afecta a… ──
  types.ts                 ← 15 archivos
  normalizadores/comun.ts  ← 4 archivos
  config.ts                ← 3 archivos
```

Con código, la mitad estructural del grafo es **gratis y determinista**: hay AST.
Con tus notas de reunión, no. Por eso [Graft](https://github.com/NanoNets/Graft) puede
hacer su primera pasada sin API key y sin red.

---

## 🕸️ `mini-grafo.py` — un grafo en 300 líneas

Existe por dos razones: que las demos funcionen **siempre** —sin instalar nada, sin
gastar un token, sin wifi— y **enseñar qué hace un grafo por dentro**. No es magia.

<img src="assets/flujo.svg" alt="El pipeline: raw alimenta al grafo, el grafo devuelve preguntas, la ingesta las convierte en páginas del wiki" width="100%">

**Lo que hace, igual que las herramientas grandes:** extrae entidades · une aliases
leyendo tu `entidades.md` · aristas por co-ocurrencia · comunidades por label
propagation · nodos centrales por grado ponderado.

**Lo que hace y casi ninguna hace** — y es lo que importa:

> **HUECOS** — pares que co-ocurren en `raw/` y **no están conectados en tu wiki**,
> ordenados **por valor y no por frecuencia**: un par donde alguna entidad es 🆕
> (el wiki ni la conoce) vale más que uno frecuente y obvio.

**Lo que NO hace**, y para eso están las herramientas de verdad: no lee PDFs ni
imágenes, no parsea AST, no infiere relaciones semánticas con un LLM. Todas sus
aristas son co-ocurrencia observada: **0% inventado, 100% verificable abriendo los
archivos que cita.**

---

## 🧭 Wiki o grafo: la regla de decisión

| Si tu caso es… | Usa | Por qué |
|---|---|---|
| Una **entidad que evoluciona**: persona, proyecto, cliente, decisión | **wiki markdown** | necesitas matiz y cronología, no adyacencia |
| Preguntas **"qué conecta A con B"** sobre material que no leíste | **grafo** ([Graphify](https://github.com/Graphify-Labs/graphify)) | el wiki solo sabe lo que ya curaste |
| El corpus es **código** | **[Graft](https://github.com/NanoNets/Graft)** | el AST da la estructura gratis |
| Tienes **menos de ~100 fuentes** | **solo `index.md`** | el grafo cuesta más de lo que da |
| Tu wiki pasa de **~300 páginas** | **+ [qmd](https://github.com/tobi/qmd)** | BM25 + vector local. No es grafo: es buscador |

Orden de escalamiento — **no te saltes pasos**:

```
index.md  →  index.md + rg  →  + qmd  →  + grafo
```

> [!TIP]
> La mayoría de la gente que monta un grafo lo que necesitaba era **un mejor índice**.

**Cómo se complementan:** el wiki es preciso pero solo sabe lo que ya curaste; el
grafo es impreciso pero ve todo lo que nunca leíste. Cada uno cubre exactamente el
punto ciego del otro. El grafo es un **scout desechable** —va al `.gitignore` y se
regenera en un segundo—; el wiki es **el activo**, y no se regenera con nada.

---

## 📏 Medir antes de construir

```bash
bash scripts/bench-tokens.sh
```

Corre tus 10 preguntas —5 de un salto, 5 multi-hop— en tres condiciones y compara
tokens, llamadas a herramientas y costo. **La corrección la juzgas tú**, leyendo las
respuestas que deja en `eval/runs/`.

| Condición | Setup |
|---|---|
| **A** | agente sin wiki |
| **B** | agente + `CLAUDE.md` + `index.md` |
| **C** | B + el reporte del grafo |

| Observas | Significa | Haz |
|---|---|---|
| B ≫ A | el wiki funciona | ya ganaste |
| B ≈ A | el agente no sabe usar tu wiki | arregla el schema, **no** montes grafo |
| C ≈ B en multi-hop | el grafo no aporta en tu corpus | **no lo montes** |
| C > B en multi-hop | encuentra puentes reales | mantenlo semanal |
| A acierta las difíciles | está alucinando | verifica a mano — es lo más grave |

> [!IMPORTANT]
> **El resultado "no necesitas grafo" es un resultado válido y valioso.**
> Medir para no construir es la mejor decisión de ingeniería de la semana.

Y para la higiene del wiki:

```bash
bash scripts/wiki-lint.sh          # huérfanas, links rotos, páginas rancias, densidad
bash scripts/wiki-lint.sh --json   # lo mismo, para tu propio tooling
```

| Métrica | Sano | Alerta |
|---|---|---|
| Páginas huérfanas | <10% | >20% |
| Wikilinks rotos | 0 | >5 |
| Activas sin tocar >90 días | <20% | >40% |
| Wikilinks por página | >4 | <2 |

---

## 📂 Qué hay en el repo

| | |
|---|---|
| `CLAUDE.md` | **el contrato** — la pieza más importante del kit |
| `prompts/` | `ingest` · `query` · `lint` · `graph-harvest` |
| `scripts/` | 9 scripts + el self-test: cosecha, ingesta, entidades, lint, grafo, benchmark, doctor, backup |
| `skills/` | `segundo-cerebro` y `graph-scout` para Claude Code |
| `eval/` | las 10 preguntas y el protocolo de medición |
| `vps/` | units de systemd + el gateway de Hermes atado a loopback |
| `demos/` | los tres proyectos fantasma y los dos mini-grafos |
| `docs/` | [investigación](docs/investigacion.md) · [VPS](docs/vps.md) · [grafos](docs/grafos.md) · [kit](docs/KIT.md) |

### El ciclo semanal

| Cuándo | Comando |
|---|---|
| Diario | `bash scripts/brain-harvest.sh` → `claude` → `prompts/ingest.md` |
| Semanal | `bash scripts/wiki-lint.sh` + `prompts/lint.md` |
| Semanal | `bash scripts/generate-entidades.sh` |
| Mensual | `bash scripts/bench-tokens.sh` |
| Solo si hace falta | `bash scripts/graph-sync.sh` |

### En un VPS

Regla: **lo interactivo es local, lo periódico es remoto.** El VPS existe para que las
cosas pasen mientras duermes: ingesta nocturna, lint semanal, backups.

```bash
cp vps/systemd/*.{service,timer} ~/.config/systemd/user/
systemctl --user enable --now brain-ingest.timer
```

> [!WARNING]
> Vas a ver tutoriales con `--dangerously-skip-permissions`. En un VPS con tu git, tus
> llaves y tu vault, ese flag es cómo se pierde un negocio. Usa un usuario **sin sudo**,
> `--permission-mode acceptEdits` y una allowlist. El detalle está en [`docs/vps.md`](docs/vps.md).

---

## ⚖️ Limitaciones honestas

**El kit no piensa por ti.** Curar fuentes y hacer buenas preguntas sigue siendo tuyo.
Lo que el agente absorbe es el bookkeeping: resúmenes, referencias cruzadas, consistencia.

**El wiki se pudre si no lo lintean.** En mi wiki personal —362 páginas curadas, 11.7
wikilinks por página— hay 17% de huérfanas y 93 links rotos. Los descubrí corriendo
`wiki-lint.sh` de este repo. Por eso el lint es una de las tres operaciones y no un extra.

**`mini-grafo.py` es pedagógico, no un reemplazo.** Solo lee texto plano, su extracción
de entidades es heurística y su detección de comunidades es un label propagation simple.
Para trabajo real sobre corpus grandes con PDFs e imágenes, usa
[Graphify](https://github.com/Graphify-Labs/graphify); para código,
[Graft](https://github.com/NanoNets/Graft).

**Los números de terceros son suyos, no míos.** Graphify publica 71.5× menos tokens por
consulta, y son honestos sobre la letra chica: es **contra leer los archivos crudos**, y
con 6 archivos la reducción es ~1×. Contra un `index.md` bien mantenido la ventaja es
mucho menor. Graft publica −46% tool calls y +12 puntos en SWE-bench Verified. No he
replicado ninguno de los dos: por eso el kit trae `bench-tokens.sh`, para que midas en
**tu** corpus.

**La transcripción local necesita Apple Silicon.** `brain-harvest.sh` usa `mlx_whisper`,
que es de Mac. En otra plataforma, cambia `WHISPER_BIN` por `whisper.cpp` o quita ese paso.

**El kit asume un solo escritor en `wiki/`.** Si pones varios agentes a curar en paralelo
vas a tener tres versiones de la verdad. Todos escriben en `raw/`; solo la ingesta
escribe en `wiki/`.

---

## 📜 Créditos y licencia

El patrón viene del gist **[llm-wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)**
de Andrej Karpathy (4 de abril de 2026). Este repo es una instanciación opinada de esa
idea, con tres correcciones que la práctica obligó: el **diccionario de entidades**
(sin él, duplicados en tres meses), la **ingesta multi-fuente automatizada**, y el
**diario** como backbone temporal.

Herramientas de terceros que el kit recomienda pero **no incluye ni copia**:

- **[Graphify](https://github.com/Graphify-Labs/graphify)** — Graphify Labs · Apache-2.0
- **[Graft](https://github.com/NanoNets/Graft)** — NanoNets · MIT
- **[qmd](https://github.com/tobi/qmd)** — Tobias Lütke · MIT

Lecturas de fondo: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
y [Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills), de Anthropic.
El razonamiento completo —benchmarks, alternativas descartadas y por qué el wiki es la
capa primaria— está en [`docs/investigacion.md`](docs/investigacion.md).

Código de este repo: **MIT**. Úsalo, véndelo, modifícalo.

---

## 👑 Comunidad

Este kit salió de una clase de **Imperio Agéntico**, la comunidad de educación técnica
en IA y automatización donde enseño **La Forja**: la metodología de desarrollo
multi-agente con Claude Code de la que este repo es un pedazo.

Si algo aquí te falla, te sobra o te falta, ábreme un issue. El repo mejora con los
casos reales de quien lo usa.

<div align="center">
<br>

### Tú curas fuentes y haces buenas preguntas. El agente hace el resto. 👑

<sub><code>git clone https://github.com/Carlos-Dominguez-faber/segundo-cerebro-kit.git &amp;&amp; cd segundo-cerebro-kit &amp;&amp; bash scripts/brain-init.sh ~/mi-cerebro</code></sub>

<sub>¿Solo quieres verlo? <code>cd demos/demo-1-wiki &amp;&amp; claude</code>. Eso es todo.</sub>

</div>
