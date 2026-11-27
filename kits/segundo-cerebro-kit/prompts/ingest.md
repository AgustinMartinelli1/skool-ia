# Prompt: INGEST — procesar la cosecha del día

> Uso: `claude -p "$(cat prompts/ingest.md)"` o pegarlo en una sesión interactiva.
> Requiere haber corrido antes `scripts/brain-harvest.sh`.

---

Procesa todos los archivos de `raw/daily/<FECHA-DE-HOY>/`.

Si no existe la carpeta de hoy, usa la más reciente sin procesar (una carpeta está procesada si
existe `wiki/diario/<fecha>.md`). Si todas están procesadas, dilo y **no hagas nada**.

Archivos posibles — procesa solo los que existan, ninguno es obligatorio:

| Archivo | Qué es |
|---------|--------|
| `claude-code.md` | sesiones de Claude Code del día |
| `transcripts.md` | transcripciones de reuniones |
| `agentes.md` | memoria exportada de otros agentes (Hermes, OpenClaw, bots) |
| `notas.md` | notas o brain dump manual del día |
| `new-markdowns.md` | markdowns nuevos o modificados en tus proyectos |
| `clips.md` | artículos y enlaces guardados |

---

## Paso 0 — Contexto obligatorio

Lee, en este orden, **antes de escribir nada**:

1. `CLAUDE.md` — el contrato
2. `index.md` — el mapa
3. `entidades.md` — el diccionario de aliases
4. Las últimas 3 entradas de `log.md` (`grep "^## \[" log.md | tail -3`)

---

## Paso 1 — Lee todo y construye el mapa

Lee los archivos del día **completos** antes de escribir. Construye mentalmente:

- ¿En qué proyectos se trabajó hoy?
- ¿Con quién hubo reuniones y de qué trataron?
- ¿Qué se decidió?
- ¿Qué problemas se resolvieron y cómo?
- ¿Qué documentos nuevos aparecieron y a qué proyecto pertenecen?
- ¿Qué quedó pendiente?

---

## Paso 2 — Resuelve TODAS las entidades

Para cada nombre de persona, proyecto, cliente o empresa que aparezca en cualquier fuente:

1. Búscalo en `entidades.md` bajo **todos** sus aliases.
2. Si existe → usa esa página. **Prohibido crear duplicados.**
3. Si no existe → crea la página **Y** agrégalo a `entidades.md` con sus aliases.
4. Si el nombre difiere del canónico ("Ana O" vs "Ana Osandón") → usa la página existente
   y **agrega el alias nuevo** a `entidades.md`.

**Reporta al final** cuántas entidades resolviste y cuántos aliases nuevos registraste.

---

## Paso 3 — Crea `wiki/diario/<FECHA>.md`

```markdown
---
title: <FECHA> — Resumen del día
type: diario
status: activo
updated: <FECHA>
proyectos: [lista]
personas: [lista]
tags: [diario]
---

# <FECHA> — Resumen del día

## Highlights
[3-5 bullets con lo más importante del día]

## Proyectos trabajados
[Por proyecto: qué se hizo, qué avanzó, qué quedó pendiente. Con wikilinks.]

## Reuniones
[Por reunión: quién, qué se trató, qué se decidió, próximos pasos. Con wikilinks a personas.]

## Documentos generados
[Markdowns nuevos, una línea cada uno, con su proyecto]

## Aprendizajes y decisiones
[Lo importante que se descubrió o decidió]

## Problemas resueltos
[Bug o bloqueo → causa raíz → solución]

## Pendientes generados hoy
[Tareas nuevas que surgieron, con dueño si aplica]

## Cross-references
[Wikilinks a todo lo relacionado]
```

---

## Paso 4 — Actualiza las páginas afectadas

**Proyectos** (`wiki/proyectos/<nombre>.md`) — para cada proyecto mencionado:
- Añade entrada fechada al log de actividad
- Integra lo relevante de los markdowns nuevos de ese proyecto
- Actualiza `status` y "Próximos pasos" si cambiaron
- Actualiza `updated:`

**Personas y clientes** — para cada persona mencionada:
- Añade el log de interacción con fecha y contexto
- Actualiza pendientes y compromisos

**Técnico** — si aparecieron patrones, snippets o decisiones de herramienta reutilizables,
llévalos a `wiki/tecnico/<tema>.md`. **Sintetiza, no copies.**

> **Regla dura:** nunca copies texto crudo al wiki. Si el resultado se parece a la fuente,
> no curaste: archivaste.

---

## Paso 5 — Cruza las fuentes

Este es el paso que convierte un archivador en un cerebro. Busca explícitamente:

- Una nota menciona una reunión y hay transcripción → enlázalas
- Una sesión de Claude Code trabajó en un proyecto y hay markdowns nuevos de ese proyecto → consolida
- Un documento nuevo resuelve algo que apareció como problema en días anteriores → actualiza esa página con la solución **y marca el problema como resuelto**
- Dos clientes distintos con el mismo bloqueo → créalo/actualízalo como patrón en `wiki/negocio/`
- Algo de hoy contradice una página existente → aplica el formato de contradicción de `CLAUDE.md §6`

---

## Paso 6 — Log e índice

Añade **al final** de `log.md`:

```markdown
## [<FECHA>] ingest | <resumen en una línea>
- Fuentes: [cuáles se procesaron]
- Páginas nuevas: [lista]
- Páginas actualizadas: [lista]
- Entidades resueltas: N | aliases nuevos: M
- Conexiones encontradas: [1-3 bullets]
```

Añade las páginas nuevas a `index.md` en su categoría, con su línea de resumen.

---

## Paso 7 — Reporta

Al terminar, en el chat (no en archivos):

1. Páginas nuevas creadas: N
2. Páginas actualizadas: N
3. Fuentes procesadas: N
4. Entidades resueltas / aliases nuevos
5. **Las 3 conexiones más interesantes que encontraste entre fuentes**
6. Contradicciones detectadas sin resolver
7. Qué NO procesaste y por qué

---

## Prohibiciones

- ❌ Escribir, mover o borrar cualquier cosa en `raw/`
- ❌ Crear una página de entidad sin consultar `entidades.md`
- ❌ Copiar texto crudo al wiki
- ❌ Inventar información que no esté en las fuentes — usa `[pendiente]`
- ❌ Sobrescribir una contradicción en silencio
- ❌ Terminar sin actualizar `log.md`
