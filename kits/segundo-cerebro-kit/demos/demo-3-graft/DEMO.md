# DEMO 3 — Graft: cuando el corpus es código

> **Bloque 6, segunda parte (min 62-70).** Este es el motor de conciliación
> que el wiki de las demos 1 y 2 describe en `tecnico/parser-estados-cuenta.md`.
> Mismo universo fantasma **Nodo Sur**, otra capa: aquí el corpus es **código**.
>
> **Qué demuestra:** que para código la herramienta correcta no es un wiki ni
> un grafo de prosa — es un grafo de símbolos, y la mitad sale **gratis y
> determinista** porque el código tiene AST.

---

## El repo

20 archivos TypeScript. Un motor real, no un "hola mundo":

```
src/
├── types.ts              ← lo importan 15 archivos
├── config.ts             ← umbrales del scoring
├── normalizadores/       ← uno por banco (Banorte, BBVA, Santander)
├── matcher/              ← el corazón: score, ventana, similitud
├── webhooks/pagalo.ts    ← el arreglo de idempotencia de la demo 2
├── reportes/             ← cartera vencida, resumen semanal
└── clientes/             ← Kaan Ha y El Faro usan el MISMO motor
```

> **El detalle que amarra toda la clase:** `webhooks/pagalo.ts` es el código
> que arregla el problema que **el grafo de la demo 2 descubrió en las
> transcripciones**. Notas → grafo → wiki → código. El hilo cruza las tres capas.

---

## Momento 1 — La pasada estructural, sin instalar nada (2 min)

```bash
cd demos/demo-3-graft
python3 ../mini-grafo-codigo.py ./src
```

Sale instantáneo:

```
── Blast radius: tocar esto afecta a… ──
  types.ts                    ← 15 archivo(s)
  normalizadores/comun.ts     ← 4 archivo(s)
  matcher/matcher.ts          ← 3 archivo(s)
  config.ts                   ← 3 archivo(s)
```

> **Qué decir:** "Esto es lo que hace la primera pasada de Graft, y es la parte
> barata: **determinista, sin API key, sin red, sin un solo token.**
> El código tiene AST — las dependencias no hay que adivinarlas, están escritas.
>
> Y miren lo que ya me dice: si toco `config.ts` estoy tocando el resultado
> de **todos** mis clientes. Eso es blast radius, y es la pregunta que un agente
> debería hacerse **antes** de editar."

---

## Momento 2 — Graft de verdad (4 min)

```bash
npm install -g @nanonets/graft
graft init          # detecta Claude Code y cablea .claude/
graft build         # estructural: sin API key
graft viz           # el visor
```

En el visor, tres pestañas:

| Pestaña | Qué muestra |
|---|---|
| **Context** | grafo de arquitectura, nodos por conectividad |
| **Code** | dependencias a nivel símbolo, no archivo |
| **Outline** | archivo → clase → método |

Busca `score` y muestra cómo se iluminan sus dependientes en ámbar y sus
dependencias en verde azulado.

Después:

```bash
cat graft/*.md | head -40
```

> **Qué decir — este es el puente de toda la clase:** "Miren qué escupe Graft.
> **Archivos markdown. Con `[[wikilinks]]`. Con resumen y extractos de código.**
>
> Es un LLM Wiki de mi codebase, generado solo. **Es exactamente el patrón de
> Karpathy** — raw sources son mis archivos .ts, el wiki lo escribe la máquina,
> y el schema lo pone `graft init` en mi `.claude/`.
>
> La diferencia es que aquí la mitad estructural **sale gratis**, porque el
> código tiene gramática. Mis notas de reunión no."

`graft build --deep` agrega la pasada semántica con LLM — ahí sí paga tokens.

---

## Momento 3 — El agente con y sin el grafo (3 min)

**Sin Graft**, en una sesión limpia:

```
¿Qué se rompe si cambio los pesos del score de conciliación?
```

Va a leer archivos hasta encontrarlo. Cuenta las llamadas a herramientas.

**Con Graft** (después de `graft init`), misma pregunta.

Debe contestar apoyado en el grafo: `config.ts` → `matcher/score.ts` →
`matcher/matcher.ts` → los dos clientes y los reportes.

> **Qué decir:** "El benchmark que publican: **−46% de tool calls, −42% de
> tokens, −60% de latencia** y +12 puntos de corrección en SWE-bench Verified.
> Con 20 archivos casi no se nota. Con 2,000 es la diferencia entre un agente
> que trabaja y uno que explora a ciegas y se le acaba el contexto."

---

## Momento 4 — Cuándo NO (1 min)

```bash
graft build   # sobre un repo de 6 archivos
```

> **Qué decir:** "Con un repo chico, esto no aporta: **cabe en el contexto**.
> Igual que el grafo de notas con 20 fuentes. La regla es la misma en las tres
> demos: **la herramienta se justifica cuando el corpus ya no cabe en la
> ventana de contexto.** Antes de eso, es tarea que se ve productiva y no lo es."

---

## La tabla que cierra las tres demos

| | Corpus | Herramienta | La extracción es |
|---|---|---|---|
| **Demo 1** | tu conocimiento curado | wiki markdown | tuya y del LLM, deliberada |
| **Demo 2** | notas, juntas, PDFs | Graphify / mini-grafo | co-ocurrencia + LLM |
| **Demo 3** | código | **Graft** | **AST — determinista y gratis** |

> **El remate:** "Tres corpus, tres herramientas. La pregunta nunca fue
> 'wiki o grafo'. Fue **qué tipo de material tengo enfrente.**"

---

## Si algo falla

- **`npm install -g` pide permisos:** usa `npx @nanonets/graft init`.
- **`graft build` pide API key:** no debería — el build estructural no la
  necesita. Solo `--deep`. Si la pide, verifica que no tengas `GRAFT_PROVIDER`
  exportada en tu shell.
- **Sin internet:** cae al `mini-grafo-codigo.py` del momento 1. Cubre el punto.

## Verificar el repo

```bash
npm install && npm run typecheck   # opcional: compila limpio
```
