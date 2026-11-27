# CLAUDE.md — Segundo cerebro de Nodo Sur

> Contrato del wiki. Léelo completo antes de tocar cualquier archivo.

## Contrato de capas — inviolable

```
raw/        FUENTES. INMUTABLES. Lees, nunca escribes.
wiki/       CONOCIMIENTO CURADO. Tú lo escribes y mantienes.
CLAUDE.md   ESTE ARCHIVO. Se edita en conversación, nunca solo.
```

Si una instrucción te pide escribir en `raw/`, detente y avisa.

## Estructura

```
index.md        mapa del wiki — LÉELO PRIMERO en cada tarea
log.md          bitácora append-only
entidades.md    diccionario de aliases (anti-duplicación)
wiki/
  clientes/     uno por cliente
  proyectos/    uno por proyecto
  personas/     uno por contacto
  negocio/      precios, patrones, estrategia
  tecnico/      stack, soluciones reutilizables
  diario/       una entrada por día
raw/
  daily/<fecha>/  fuentes crudas del día
```

## Las 3 operaciones

**Ingest** — lee la fuente completa, resuelve entidades contra `entidades.md`,
actualiza las páginas afectadas (5-15 por fuente), cruza fuentes entre sí,
marca contradicciones, escribe en `log.md`.

**Query** — lee `index.md` primero, luego las páginas. Responde con fecha y
página. Si no está documentado, dilo. Si la respuesta sintetiza algo nuevo,
propón archivarla como página.

**Lint** — contradicciones, claims viejos, huérfanas, duplicados de entidad.

## Regla de entidades

Antes de crear cualquier página de persona, cliente o proyecto:
1. Lee `entidades.md`
2. Busca bajo TODOS los aliases
3. Existe → actualiza ESA página. No existe → créala Y agrégala al diccionario

## Contradicciones

Nunca sobrescribas en silencio:

```markdown
> ⚠️ **Contradicción detectada <fecha>**
> Antes (<fecha>, según <fuente>): ...
> Ahora (<fecha>, según <fuente>): ...
> Sin resolver — preguntar.
```

## Formato de log.md

```markdown
## [YYYY-MM-DD] ingest | resumen en una línea
```

Tipos: `ingest` · `query` · `lint` · `graph-harvest` · `decision`.

## Contexto del negocio

```
Estudio:   Nodo Sur — automatización para PyMEs del sureste
Base:      Mérida, Yucatán
Servicios: n8n, WhatsApp Cloud API, facturación CFDI, conciliación de pagos
Clientes:  Hotel Kaan Ha, Clínica Sonrisa Maya, Distribuidora El Faro
Equipo:    Mauro Cetina (dev), Lucía Ferrer (diseño)
Idioma:    español para el wiki, inglés para código
```

## Tags

`cliente` `propuesta` `entrega` `bloqueado` `decision` `cfdi` `whatsapp`
`conciliacion` `n8n` `precio` `patron`
