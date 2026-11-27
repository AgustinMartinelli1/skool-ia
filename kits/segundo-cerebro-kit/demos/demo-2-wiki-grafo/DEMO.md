# DEMO 2 — El grafo encuentra lo que el wiki no sabe

> **Bloque 6 de la clase (min 54-70).** Mismo estudio fantasma **Nodo Sur**,
> mismo wiki curado que la demo 1 — pero con **15 fuentes crudas** en `raw/`
> que nunca pasaron por la ingesta.
>
> **Qué demuestra:** que el wiki solo sabe lo que ya curaste, y que el grafo
> ve el material que nadie leyó. Y que el hallazgo es **verificable**, no
> inventado por un modelo.

---

## Antes de arrancar

```bash
cd demos/demo-2-wiki-grafo
```

Nada que instalar. El grafo se construye con Python de la caja.

---

## Momento 1 — Enseña el punto ciego (2 min)

Abre Claude Code en esta carpeta y pregunta:

```
¿Qué sabes de Pagalo MX?
```

**Qué debe responder:** nada, o casi nada. `Pagalo MX` **no tiene página en el
wiki**. Aparece de pasada en una sola línea de `personas/renata-quintal.md`.

> **Qué decir:** "El wiki es preciso, pero solo sabe lo que ya curé.
> Guarden ese nombre: Pagalo MX. En dos minutos vamos a ver que estaba en
> **tres clientes distintos** y yo nunca lo escribí."

---

## Momento 2 — Construye el grafo en vivo (2 min)

```bash
python3 ../mini-grafo.py ./raw --wiki ./wiki --out grafo-out
```

Tarda menos de un segundo. Mientras corre, explica qué hace:

- extrae entidades del material crudo (usando `entidades.md` para unir aliases)
- une por **co-ocurrencia en el mismo documento**
- detecta comunidades
- y lo importante: **compara contra los wikilinks del wiki curado**

> **Qué decir:** "Son 300 líneas de Python sin dependencias. Lo escribí para
> que vieran que un grafo **no es magia**. Graphify hace esto mismo mucho
> mejor — con PDFs, imágenes y visión — pero por dentro la idea es esta."

---

## Momento 3 — El titular (3 min) ← EL MOMENTO DE LA CLASE

```bash
cat grafo-out/GRAPH_REPORT.md
```

Lee en voz alta la línea que importa:

> **"6 de los 10 nodos centrales no existen en tu wiki:
> estados de cuenta, webhooks, Excel, cartera, Pagalo MX, Café Xtabentún."**

> **Qué decir:** "Un nodo por el que pasa todo, y que mi segundo cerebro no
> conoce, es **literalmente un punto ciego**. Ahí está el valor del grafo:
> no me dice lo que ya sé — me dice **lo que me falta curar**."

---

## Momento 4 — Verifica el hallazgo (3 min)

**Esto es lo que separa una demo honesta de una demo de humo.**

```bash
grep -rl "Pagalo" raw/
```

Salen tres archivos, de tres clientes distintos:

| Archivo | Cliente | Qué dice |
|---|---|---|
| `raw/daily/2026-07-09/transcripts.md` | Sonrisa Maya | "le llegó dos veces el mensaje… por Pagalo" |
| `raw/daily/2026-08-05/notas.md` | El Faro | "su pasarela manda el webhook repetido" |
| `raw/daily/2026-08-14/transcripts.md` | Kaan Ha | "a veces nos manda el mismo aviso dos o tres veces" |

Ábrelos. Léelos en pantalla.

> **Qué decir:** "Tres clientes. Tres industrias. **El mismo problema.**
> Y ninguno de los tres lo dijo como problema — lo dijeron de pasada, al final
> de la llamada, como quien comenta el clima.
> Yo estuve en las tres llamadas y **no lo conecté.** El grafo sí.
>
> Y fíjense en esto, porque es lo más importante: **el grafo no me dijo
> la conclusión. Me dijo dónde mirar.** Cada arista viene con los documentos
> que la sostienen. Puedo abrirlos y verificar. Nada aquí lo inventó un modelo."

---

## Momento 5 — El hallazgo comercial (2 min)

En el mismo reporte, busca **Café Xtabentún**:

```
| Café Xtabentún 🆕 | Hotel Kaan Ha | 2 | 2026-07-18/notas.md, 2026-08-08/notas.md |
```

Abre `raw/daily/2026-07-18/notas.md`.

> **Qué decir:** "Un prospecto de cafeterías, un hotel y una distribuidora
> tienen el mismo dolor. Eso significa que **el dolor no es del giro, es del
> modelo de cobranza.** Eso no es una nota: es una tesis de producto,
> y estaba enterrada en una nota que escribí manejando."

---

## Momento 6 — Cosecha: del grafo al wiki (4 min)

Abre Claude Code y pega:

```
Lee grafo-out/GRAPH_REPORT.md.

Toma el hallazgo de "Pagalo MX":
1. Verifícalo en raw/ — ¿qué documentos lo sostienen?
2. Si es real, crea wiki/tecnico/pagalo-mx.md documentando el problema
   de webhooks duplicados, con los tres clientes afectados y la fuente de cada uno
3. Enlázalo desde las páginas de los tres clientes
4. Agrega Pagalo MX a entidades.md
5. Añade la entrada a log.md con formato: ## [2026-08-17] graph-harvest | ...

NO copies el reporte al wiki. El reporte es desechable; las páginas son el activo.
```

Cuando termine, muestra el `git status` o los archivos nuevos.

> **Qué decir:** "Miren lo que acaba de pasar. El grafo encontró el hueco,
> el agente lo verificó contra las fuentes, y ahora **es una página del wiki.**
>
> **El grafo es un scout, no un archivo.** Ya cumplió su trabajo. Puedo borrar
> `grafo-out/` completo y no pierdo nada — se regenera en un segundo.
> Lo que no se regenera es la página que acabamos de escribir."

```bash
rm -rf grafo-out   # opcional, para rematar el punto
```

---

## Momento 7 — Y si tienes Graphify instalado (opcional, 2 min)

```bash
pip install graphifyy && graphify install     # o pipx en macOS
```

En Claude Code: `/graphify ./raw --update`

Compara: Graphify lee PDFs e imágenes, usa visión, arma comunidades con Leiden
y te da un HTML mucho más bonito. Y **cobra tokens de LLM por hacerlo.**

> **Qué decir:** "Graphify es mejor herramienta, sin discusión. Pero fíjense
> que el hallazgo **es el mismo**, y lo saqué sin gastar un token.
> Antes de pagar por una herramienta, entiendan qué están comprando."

---

## El grafo visual (si quieres el momento bonito)

```bash
open grafo-out/graph.html
```

Arrastra, haz zoom, clic en **Pagalo MX** y muestra con qué se conecta.
Busca "Café" en el buscador.

⚠️ **No empieces por aquí.** El HTML es bonito y no aporta nada a la operación.
Empieza siempre por el reporte.

---

## Si algo falla

- **`python3` no existe:** usa `python`. En macOS viene de fábrica.
- **"Corpus demasiado chico":** estás en la carpeta equivocada. Debe ser
  `demo-2-wiki-grafo/`, no `demo-1-wiki/` (esa solo tiene una fuente, a propósito).
- **El reporte sale distinto:** normal si editaste `raw/`. El hallazgo de
  Pagalo MX se sostiene mientras existan los tres archivos.

## El contraste con la demo 1

| | Demo 1 (wiki) | Demo 2 (wiki + grafo) |
|---|---|---|
| Fuentes en `raw/` | 1 | 15 |
| ¿Sabe de Pagalo MX? | no | sí, y con evidencia |
| ¿Sirve para el día a día? | **sí** | igual que la 1 |
| ¿Sirve para descubrir? | no | **sí** |

> **El remate:** "El wiki es preciso pero solo sabe lo que curé.
> El grafo es impreciso pero ve todo lo que no leí.
> **Cada uno cubre el punto ciego del otro.** Por eso la respuesta no es
> 'cuál', es 'en qué capa va cada uno'."
