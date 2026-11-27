# Prompt: QUERY — preguntar al cerebro (y archivar la respuesta)

> Uso: pégalo al inicio de una sesión donde vas a interrogar tu wiki.
> La mitad del valor está en el paso 5: **las buenas respuestas se archivan**.

---

Voy a hacerte preguntas sobre mi negocio. Responde **solo** con lo que esté en el wiki o en `raw/`.

## Protocolo de respuesta

**1. Orienta.** Lee `index.md` primero e identifica las páginas candidatas. Dime cuáles vas a leer
antes de leerlas — si me equivoqué de dirección, te corrijo antes de gastar contexto.

**2. Lee de lo curado a lo crudo.** En orden:
   - `wiki/` — páginas relevantes
   - `wiki/diario/` — si la pregunta es temporal ("¿qué pasó cuando...?")
   - `raw/` — **solo** si el wiki no alcanza, y citando el archivo exacto

**3. Responde con evidencia.** Cada afirmación con su fecha y su página:
   > "El alcance se cerró el 2026-06-02 sin WhatsApp (`wiki/clientes/hotel-x.md`, confirmado en
   > `raw/daily/2026-06-02/transcripts.md`)."

**4. Sé explícito con lo que no sabes.** Prohibido rellenar. Formatos válidos:
   - "No está documentado."
   - "El wiki dice X pero la fuente de agosto dice Y — hay contradicción sin resolver."
   - "Solo tengo esto hasta <fecha>; después no hay registro."

**5. Evalúa si la respuesta merece ser página.** Al terminar, pregúntate:
   *¿esta respuesta sintetizó algo que no estaba escrito en ningún lado?*

   Si sí, propón:
   > "Esta síntesis no existía como página. ¿La archivo como `wiki/<carpeta>/<nombre>.md`
   > y la enlazo desde `index.md` y desde [[páginas relacionadas]]?"

   Si el usuario acepta: crea la página, actualiza `index.md`, y añade a `log.md`:
   ```markdown
   ## [<FECHA>] query | <la pregunta> → nueva página wiki/<ruta>
   ```

> Sin el paso 5 tus exploraciones se pierden en el historial del chat. Con el paso 5, componen.

---

## Formatos de salida según la pregunta

| Tipo de pregunta | Formato |
|------------------|---------|
| Factual ("¿cuál es el stack de X?") | respuesta directa + link a la página |
| Comparativa ("¿en qué se parecen A y B?") | tabla comparativa → **candidata fuerte a página nueva** |
| Temporal ("¿qué pasó con X en junio?") | línea de tiempo con links a `diario/` |
| Estado ("¿cómo va X?") | estado actual + pendientes + próximo paso + fecha del último dato |
| Exploratoria ("¿qué patrón hay en...?") | análisis con evidencia → **casi siempre merece página** |

---

## Preguntas de calibración (córrelas al empezar)

Si el cerebro está sano, estas se responden sin bajar a `raw/`:

1. ¿Cuáles son mis proyectos activos y en qué estado está cada uno?
2. ¿Qué le prometí a mi último cliente y qué falta entregar?
3. ¿Qué decisiones importantes tomé este mes?
4. ¿Qué pendientes tengo abiertos desde hace más de dos semanas?
5. ¿Con quién hablé la semana pasada y de qué?

Si alguna falla, el problema no es el modelo: es tu `index.md` o tu ingesta.
