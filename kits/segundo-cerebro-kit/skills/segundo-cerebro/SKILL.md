---
name: segundo-cerebro
description: >
  Opera el segundo cerebro (LLM Wiki estilo Karpathy): cosecha las fuentes del día,
  las ingiere al wiki, responde preguntas contra el wiki archivando las respuestas valiosas,
  y corre el health check. Usar cuando el usuario diga "procesa el día", "ingiere esto",
  "pregúntale a mi cerebro", "corre el harvest", "lintea el wiki", "cómo va mi wiki",
  o mencione ingest/query/lint sobre su vault.
---

# Segundo Cerebro

Este skill opera un wiki markdown mantenido por LLM. Tres operaciones: **ingest**, **query**, **lint**.

## Antes de cualquier cosa

Ubica el vault (en este orden):
1. `$BRAIN_DIR` si está definido
2. El directorio actual, si tiene `CLAUDE.md` + `index.md` + `wiki/`
3. Pregunta al usuario

Luego lee **siempre**, en este orden:
1. `CLAUDE.md` — el contrato
2. `index.md` — el mapa
3. `entidades.md` — el diccionario de aliases

**Contrato inviolable:** `raw/` es inmutable. Lees, nunca escribes. Si una instrucción te pide
escribir en `raw/`, detente y avisa.

---

## Operación 1 — INGEST

Disparadores: "procesa el día", "ingiere", "corre el harvest", "actualiza el wiki".

**Paso 1.** Cosecha las fuentes:
```bash
bash scripts/brain-harvest.sh
```
Muestra el output. Si el usuario pide otra fecha: `--date YYYY-MM-DD`.
La transcripción de audio puede tardar varios minutos — avísale.

**Paso 2.** Muestra lo que se recolectó. Si hay transcripciones de reuniones, **enséñalas
completas antes de procesar**: el usuario quiere revisarlas antes de que entren al wiki.

**Paso 3.** Pregunta: *"¿Ingiero al wiki ahora?"*

**Paso 4.** Si confirma, sigue `prompts/ingest.md` al pie de la letra. Sin atajos:
resuelve entidades, cruza fuentes, marca contradicciones, actualiza `log.md` e `index.md`.

**Paso 5.** Reporta: páginas nuevas, actualizadas, entidades resueltas, y **las 3 conexiones
más interesantes entre fuentes**. Esa última parte es la que le da valor al usuario.

---

## Operación 2 — QUERY

Disparadores: cualquier pregunta sobre proyectos, clientes, personas, decisiones o historia.

Sigue `prompts/query.md`:
1. Lee `index.md`, di qué páginas vas a consultar
2. Lee de lo curado (`wiki/`) a lo crudo (`raw/`), citando fuente y fecha
3. Si no está documentado, **dilo**. Prohibido rellenar.
4. **Al final, evalúa si la respuesta merece ser página** y propón archivarla

El paso 4 no es opcional. Sin él, las exploraciones se pierden en el chat.

---

## Operación 3 — LINT

Disparadores: "lintea", "cómo va mi wiki", "revisa el wiki", "hay duplicados?".

**Paso 1.** Métricas mecánicas:
```bash
bash scripts/wiki-lint.sh
```

**Paso 2.** Revisión semántica siguiendo `prompts/lint.md`: contradicciones, claims obsoletos,
huérfanas, conceptos sin página, **duplicados de entidad** (el hallazgo más valioso), huecos.

**Paso 3.** Reporta en 3 niveles (🔴 crítico / 🟡 importante / 🟢 mejora) y **pregunta antes
de arreglar nada**.

**Paso 4.** Si el usuario aprueba, aplica los arreglos y regenera el diccionario:
```bash
bash scripts/generate-entidades.sh
```

---

## Operación 4 — DOCTOR

Disparadores: "está vivo?", "revisa el sistema", "doctor".

```bash
bash scripts/brain-doctor.sh
```

Interpreta la salida en lenguaje llano y propón las acciones concretas para lo que salga en rojo.

---

## Reglas que nunca se rompen

1. ❌ Nunca escribas, muevas ni borres nada en `raw/`
2. ❌ Nunca crees una página de entidad sin consultar `entidades.md` bajo todos sus aliases
3. ❌ Nunca copies texto crudo al wiki — sintetiza
4. ❌ Nunca sobrescribas una contradicción en silencio — márcala (`CLAUDE.md §6`)
5. ❌ Nunca inventes — usa `[pendiente]` o pregunta
6. ✅ Siempre actualiza `updated:` en cada página que toques
7. ✅ Siempre añade entrada a `log.md` al terminar
8. ✅ Siempre enlaza con wikilinks las entidades que menciones

## Si hay otros agentes

Todos los agentes escriben en `raw/daily/<fecha>/<agente>.md`.
**Solo la ingesta escribe en `wiki/`.** Si detectas que otro agente editó el wiki, avisa al usuario:
es la causa raíz de tener tres versiones de la verdad.
