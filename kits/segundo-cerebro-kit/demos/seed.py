#!/usr/bin/env python3
"""
seed.py — genera el universo fantasma "Nodo Sur" para las demos de la clase.

Nodo Sur es un estudio de automatización ficticio en Mérida. Nada aquí es real:
ni los clientes, ni las personas, ni los montos. Sirve para demostrar en vivo
sin exponer datos de clientes reales.

Genera:
  demo-1-wiki/        vault curado (patrón Karpathy) — el agente ya sabe
  demo-2-wiki-grafo/  el mismo vault + raw/ grande con conexiones NO curadas

Uso:
  python3 seed.py            # genera ambos demos
  python3 seed.py --clean    # borra y regenera
"""
import os, shutil, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
D1 = os.path.join(HERE, "demo-1-wiki")
D2 = os.path.join(HERE, "demo-2-wiki-grafo")

def w(root, path, body):
    full = os.path.join(root, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(textwrap.dedent(body).lstrip("\n"))

# ═══════════════════════════════════════════════════════════════════════════
#  EL CONTRATO
# ═══════════════════════════════════════════════════════════════════════════

CLAUDE_MD = """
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
"""

# ═══════════════════════════════════════════════════════════════════════════
#  WIKI CURADO
# ═══════════════════════════════════════════════════════════════════════════

WIKI = {}

WIKI["wiki/clientes/kaan-ha.md"] = """
---
title: Hotel Kaan Ha
type: cliente
status: activo
updated: 2026-08-14
tags: [cliente, cfdi, conciliacion]
---

# Hotel Kaan Ha

Hotel boutique en Tulum, 42 habitaciones. Cliente desde marzo 2026.
Contacto principal: [[personas/renata-quintal]] (gerencia de operaciones).

## Qué le vendimos

| Entregable | Monto | Estado |
|---|---|---|
| Automatización de reservas → CRM | $38,000 MXN | ✅ entregado 2026-05-20 |
| Facturación CFDI automática | $52,000 MXN | ✅ entregado 2026-07-02 |
| Conciliación de pagos | $44,000 MXN | 🟡 en curso |
| Retainer mensual | $12,000 MXN/mes | activo desde junio |

## Estado actual

La conciliación está al 70%. El parser de estados de cuenta ya corre
(ver [[tecnico/parser-estados-cuenta]]), falta el reporte semanal para
contabilidad.

## Pendientes

- 🔴 Renata debe mandar 3 meses de estados de cuenta del banco — pedidos el
  2026-07-28, siguen sin llegar. Es el mismo patrón de [[negocio/patron-accesos]].
- 🟡 Definir qué pasa con los pagos en efectivo de recepción.

## Decisiones

- **2026-06-11** — El parser se calibra contra 3 meses de histórico, no contra
  una muestra. Aprendido a la mala en la primera versión.
- **2026-07-02** — Los CFDI se timbran al check-out, no al check-in. Renata lo
  pidió explícito porque los cambios de habitación rompían la factura.

## Log

- **2026-08-14** — Junta con Renata: aprobó el diseño del reporte semanal.
- **2026-07-28** — Se pidieron los estados de cuenta. Sin respuesta.
- **2026-07-02** — CFDI en producción.
"""

WIKI["wiki/clientes/sonrisa-maya.md"] = """
---
title: Clínica Dental Sonrisa Maya
type: cliente
status: activo
updated: 2026-08-12
tags: [cliente, whatsapp]
---

# Clínica Dental Sonrisa Maya

Clínica dental en Mérida, 3 consultorios. Cliente desde mayo 2026.
Contacto: [[personas/aldo-pech]] (dueño y odontólogo).

## Qué le vendimos

| Entregable | Monto | Estado |
|---|---|---|
| Bot de WhatsApp para citas | $34,000 MXN | ✅ entregado 2026-07-15 |
| Recordatorios automáticos 24h antes | incluido | ✅ |
| Retainer | $6,500 MXN/mes | activo |

## Estado actual

El bot atiende ~120 conversaciones por semana. La tasa de no-show bajó de
28% a 11% desde que corren los recordatorios.

## Alcance

⚠️ **Contradicción detectada 2026-08-12**
Antes (2026-06-03, según `raw/daily/2026-06-03/transcripts.md`): el alcance
incluía cobro de anticipos por WhatsApp.
Ahora (2026-08-12, según `raw/daily/2026-08-12/transcripts.md`): Aldo dice que
los pagos quedan fuera "por ahora".
Sin resolver — hay que confirmar si el anticipo se cotiza aparte.

## Pendientes

- 🟡 Confirmar si los pagos entran o no al alcance.
- 🟢 Aldo quiere ver si se puede recordar limpiezas cada 6 meses.

## Log

- **2026-08-12** — Junta: pagos fuera del alcance (contradice junio).
- **2026-07-15** — Bot en producción.
"""

WIKI["wiki/clientes/el-faro.md"] = """
---
title: Distribuidora El Faro
type: cliente
status: activo
updated: 2026-08-13
tags: [cliente, conciliacion]
---

# Distribuidora El Faro

Distribuidora de abarrotes en Campeche. ~180 clientes con crédito.
Cliente desde julio 2026. Contacto: [[personas/ivonne-basto]] (administración).

## Qué le vendimos

| Entregable | Monto | Estado |
|---|---|---|
| Conciliación de pagos automática | $58,000 MXN | 🟡 en curso |
| Reporte de cartera vencida | $18,000 MXN | 🟡 en curso |

## Por qué este proyecto fue rápido de cotizar

El problema de El Faro es **el mismo** que el de [[clientes/kaan-ha]]: el
proveedor de pagos deposita montos sin referencia y hay que reconstruir a qué
factura corresponde cada depósito. Reusamos [[tecnico/parser-estados-cuenta]]
casi completo — por eso salió en 3 semanas y no en 8.

Ver [[negocio/patron-conciliacion]].

## Pendientes

- 🔴 Faltan los accesos al portal bancario. Pedidos el 2026-08-01.
  Otra vez [[negocio/patron-accesos]].
- 🟡 Ivonne quiere que el reporte llegue por correo los lunes 8am.

## Log

- **2026-08-13** — Ivonne confirmó el formato del reporte.
- **2026-08-01** — Se pidieron accesos. Sin respuesta.
"""

WIKI["wiki/personas/renata-quintal.md"] = """
---
title: Renata Quintal
type: persona
status: activo
updated: 2026-08-14
tags: [cliente]
---

# Renata Quintal

Gerente de operaciones de [[clientes/kaan-ha]]. Es quien decide y quien firma.

## Cómo trabajar con ella

- Responde rápido por WhatsApp, lento por correo.
- Pide todo por escrito antes de aprobar.
- **Tarda con los accesos.** Es la constante de los tres proyectos con ella.

## Log de interacciones

- **2026-08-14** — Junta de 40 min. Aprobó el reporte semanal de conciliación.
  Mencionó que su proveedor de pagos "Pagalo MX" les manda webhooks duplicados.
- **2026-07-28** — Se le pidieron 3 meses de estados de cuenta. Sin respuesta.
- **2026-07-02** — Aprobó el timbrado al check-out.
- **2026-06-11** — Junta de arranque de conciliación.
"""

# duplicado sembrado a propósito para la demo de lint
WIKI["wiki/personas/renata.md"] = """
---
title: Renata
type: persona
status: activo
updated: 2026-06-18
tags: [cliente]
---

# Renata

Contacto del hotel de Tulum. Ve juntas y aprobaciones.

## Notas

- **2026-06-18** — Pidió que las facturas salieran con el RFC del corporativo,
  no el del hotel. Pendiente de confirmar con contabilidad.
"""

WIKI["wiki/personas/aldo-pech.md"] = """
---
title: Aldo Pech
type: persona
status: activo
updated: 2026-08-12
tags: [cliente]
---

# Aldo Pech

Dueño de [[clientes/sonrisa-maya]]. Odontólogo, decide él solo.

## Cómo trabajar con él

- Prefiere audios de WhatsApp a texto largo.
- Cambia de opinión sobre el alcance — hay que fechar todo.

## Log de interacciones

- **2026-08-12** — Dijo que los pagos quedan fuera del alcance. Contradice
  lo que pidió en junio. Ver [[clientes/sonrisa-maya]].
- **2026-07-15** — Entrega del bot. Contento con los recordatorios.
- **2026-06-03** — Junta de arranque: pidió cobro de anticipos por WhatsApp.
"""

WIKI["wiki/personas/ivonne-basto.md"] = """
---
title: Ivonne Basto
type: persona
status: activo
updated: 2026-08-13
tags: [cliente]
---

# Ivonne Basto

Administración de [[clientes/el-faro]]. Muy ordenada, manda todo en Excel.

## Log de interacciones

- **2026-08-13** — Confirmó formato del reporte de cartera. Comentó que su
  pasarela de pagos, "Pagalo MX", a veces duplica los avisos de depósito.
- **2026-08-01** — Se pidieron accesos al portal bancario. Sin respuesta.
- **2026-07-21** — Junta de arranque.
"""

WIKI["wiki/personas/mauro-cetina.md"] = """
---
title: Mauro Cetina
type: persona
status: activo
updated: 2026-08-10
tags: [equipo]
---

# Mauro Cetina

Dev freelance. Trabaja con Nodo Sur ~20 h/semana. Fuerte en n8n y Postgres.

## Proyectos en común

- [[proyectos/el-faro-conciliacion]] — lleva el parser
- [[proyectos/kaan-ha-reservas]] — mantenimiento

## Log

- **2026-08-10** — Entregó el motor de conciliación v2.
- **2026-07-05** — Se subió al proyecto de El Faro.
"""

WIKI["wiki/proyectos/kaan-ha-reservas.md"] = """
---
title: Kaan Ha — Reservas y CFDI
type: proyecto
status: activo
updated: 2026-08-14
tags: [cliente, cfdi, n8n]
---

# Kaan Ha — Reservas y CFDI

Automatización de reservas, facturación y conciliación para [[clientes/kaan-ha]].

## Stack

n8n self-hosted · Postgres · API del PMS del hotel · PAC para timbrado CFDI

## Estado

- ✅ Reservas → CRM (mayo)
- ✅ CFDI automático al check-out (julio)
- 🟡 Conciliación de pagos — 70%

## Próximos pasos

1. Reporte semanal para contabilidad
2. Definir manejo de pagos en efectivo
3. Conseguir los estados de cuenta (bloqueado con Renata)

## Decisiones

- **2026-07-02** — Timbrado al check-out. Los cambios de habitación rompían
  la factura si se timbraba al entrar.
- **2026-06-11** — El parser se calibra con 3 meses de histórico.
"""

WIKI["wiki/proyectos/sonrisa-maya-whatsapp.md"] = """
---
title: Sonrisa Maya — Bot de WhatsApp
type: proyecto
status: activo
updated: 2026-08-12
tags: [cliente, whatsapp, n8n]
---

# Sonrisa Maya — Bot de WhatsApp

Bot de citas y recordatorios para [[clientes/sonrisa-maya]].

## Stack

WhatsApp Cloud API · n8n · Google Calendar · Postgres

Ver [[tecnico/whatsapp-cloud-api]] para las trampas de la plantilla de mensajes.

## Estado

✅ En producción desde 2026-07-15. ~120 conversaciones/semana.
No-show bajó de 28% a 11%.

## Próximos pasos

1. Resolver si los pagos entran al alcance (contradicción abierta)
2. Recordatorio de limpieza semestral (idea de Aldo)
"""

WIKI["wiki/proyectos/el-faro-conciliacion.md"] = """
---
title: El Faro — Conciliación
type: proyecto
status: activo
updated: 2026-08-13
tags: [cliente, conciliacion, n8n]
---

# El Faro — Conciliación

Conciliación automática de pagos y cartera vencida para [[clientes/el-faro]].
Lleva el desarrollo [[personas/mauro-cetina]].

## Stack

n8n · Postgres como fuente de verdad · [[tecnico/parser-estados-cuenta]]

## Estado

🟡 En curso. El parser ya reconoce el 82% de los depósitos sin referencia.

## Bloqueadores

- 🔴 Accesos al portal bancario (pedidos 2026-08-01)

## Nota de reuso

Este proyecto reusa el parser de [[proyectos/kaan-ha-reservas]] casi entero.
Ver [[negocio/patron-conciliacion]] — es el mismo problema en dos industrias
distintas.
"""

WIKI["wiki/negocio/patron-conciliacion.md"] = """
---
title: Patrón — el depósito sin referencia
type: negocio
status: activo
updated: 2026-08-13
tags: [patron, conciliacion]
---

# Patrón — el depósito sin referencia

## El problema

En dos clientes de industrias distintas apareció el mismo problema:
el banco (o la pasarela) deposita un monto **sin referencia de factura**.
Alguien en administración reconstruye a mano a qué corresponde cada depósito.

- [[clientes/kaan-ha]] — hotelería, ~200 depósitos/mes
- [[clientes/el-faro]] — distribución, ~600 depósitos/mes

## La solución reutilizable

[[tecnico/parser-estados-cuenta]] — hace matching por monto + ventana de fecha
+ nombre del ordenante, y deja en revisión manual lo que no supera el umbral.

## Por qué importa comercialmente

Es el mismo motor vendido dos veces. La segunda venta salió en 3 semanas en vez
de 8, con el mismo precio de lista. **Es el activo más rentable del estudio.**

## Dónde buscar el tercero

Cualquier negocio con cobranza a crédito y depósitos sin referencia:
distribuidoras, colegios, inmobiliarias, clínicas con convenios.
"""

WIKI["wiki/negocio/patron-accesos.md"] = """
---
title: Patrón — el cliente que no manda los accesos
type: negocio
status: activo
updated: 2026-08-13
tags: [patron, bloqueado]
---

# Patrón — el cliente que no manda los accesos

## El hecho

Los tres clientes activos se bloquearon en el mismo punto: **entregar accesos
o históricos**.

| Cliente | Qué se pidió | Cuándo | Estado |
|---|---|---|---|
| [[clientes/kaan-ha]] | 3 meses de estados de cuenta | 2026-07-28 | sin respuesta |
| [[clientes/el-faro]] | accesos al portal bancario | 2026-08-01 | sin respuesta |
| [[clientes/sonrisa-maya]] | número de WhatsApp verificado | 2026-06-20 | tardó 3 semanas |

## Lo que cuesta

Promedio de 18 días de retraso por proyecto. En dos casos empujó la fecha de
cobro del 50% restante al mes siguiente.

## La contramedida (decidida 2026-08-13)

Los accesos se piden **en la propuesta**, no al arrancar, y el arranque se
agenda hasta que llegan. Se agrega una línea al contrato: el calendario corre
desde la entrega de accesos.
"""

WIKI["wiki/negocio/precios.md"] = """
---
title: Precios y paquetes
type: negocio
status: activo
updated: 2026-08-01
tags: [precio]
---

# Precios y paquetes

| Servicio | Precio de lista | Notas |
|---|---|---|
| Bot de WhatsApp (citas) | $34,000 MXN | 3-4 semanas |
| Facturación CFDI | $52,000 MXN | requiere PAC del cliente |
| Conciliación de pagos | $44,000 – $58,000 MXN | según volumen |
| Retainer | $6,500 – $12,000 MXN/mes | según horas |

## Reglas

- 50% al arrancar, 50% contra entrega.
- El calendario corre desde que llegan los accesos ([[negocio/patron-accesos]]).
- Nunca cotizar conciliación sin ver 3 meses de histórico.
"""

WIKI["wiki/tecnico/parser-estados-cuenta.md"] = """
---
title: Parser de estados de cuenta
type: tecnico
status: activo
updated: 2026-08-10
tags: [conciliacion, patron]
---

# Parser de estados de cuenta

Motor que asigna depósitos sin referencia a facturas abiertas.
Usado en [[clientes/kaan-ha]] y [[clientes/el-faro]].

## Cómo funciona

1. **Normaliza** el estado de cuenta (PDF o CSV) a filas homogéneas
2. **Candidatos**: facturas abiertas con monto dentro de ±$0.50 y fecha dentro
   de una ventana de 5 días
3. **Score**: monto exacto (0.6) + similitud del nombre del ordenante (0.3) +
   cercanía de fecha (0.1)
4. **Umbral**: ≥0.85 concilia automático; entre 0.6 y 0.85 va a revisión;
   <0.6 se ignora

## Aprendizajes

- ⚠️ **Calibrar con 3 meses de histórico, no con una muestra.** La v1 de Kaan Ha
  se calibró con 20 filas y falló con los pagos parciales.
- Los pagos parciales son el 60% de los casos difíciles.
- El nombre del ordenante llega en MAYÚSCULAS y sin acentos: normalizar antes
  de comparar.

## Reuso

El motor es agnóstico al giro. Lo único que cambia por cliente es el
normalizador de entrada. Ver [[negocio/patron-conciliacion]].
"""

WIKI["wiki/tecnico/whatsapp-cloud-api.md"] = """
---
title: WhatsApp Cloud API — trampas
type: tecnico
status: activo
updated: 2026-07-15
tags: [whatsapp]
---

# WhatsApp Cloud API — trampas

## Lo que siempre muerde

1. **Ventana de 24 h.** Fuera de ella solo mandas plantillas aprobadas.
   Los recordatorios de 24 h antes se diseñaron como plantilla por esto.
2. **Aprobación de plantillas** tarda de 1 h a 2 días. Mandarlas a revisión
   el primer día del proyecto.
3. **El número debe estar verificado** por el cliente — es la parte que más
   tarda ([[negocio/patron-accesos]]).
4. Los webhooks se reintentan: **toda escritura tiene que ser idempotente**.

## Usado en

- [[proyectos/sonrisa-maya-whatsapp]]
"""

WIKI["wiki/tecnico/stack.md"] = """
---
title: Stack de Nodo Sur
type: tecnico
status: activo
updated: 2026-08-01
tags: [n8n]
---

# Stack de Nodo Sur

| Capa | Herramienta |
|---|---|
| Orquestación | n8n self-hosted (Docker, VPS) |
| Base de datos | Postgres — siempre fuente de verdad |
| Mensajería | WhatsApp Cloud API |
| Facturación | PAC del cliente, nunca el nuestro |
| Reportes | Metabase |

## Reglas

- Postgres manda. Google Sheets solo como **destino** de render, nunca como
  fuente de verdad.
- Toda escritura desde webhook es idempotente.
- La infra va a nombre del cliente, no del estudio.
"""

# ═══════════════════════════════════════════════════════════════════════════
#  DIARIO
# ═══════════════════════════════════════════════════════════════════════════

DIARIO = {
"2026-08-10": ("Motor de conciliación v2", """
## Highlights
- [[personas/mauro-cetina]] entregó el motor de conciliación v2: sube de 71% a
  82% de match automático en [[clientes/el-faro]].
- Se confirmó que el mismo motor sirve para [[clientes/kaan-ha]] sin cambios
  en el core.

## Proyectos trabajados
- [[proyectos/el-faro-conciliacion]] — v2 del parser, pruebas con 600 filas.

## Aprendizajes y decisiones
- Los pagos parciales son el 60% de los casos difíciles. Se agregó regla de
  suma de depósitos contra una misma factura.

## Pendientes generados hoy
- Documentar el umbral de 0.85 en [[tecnico/parser-estados-cuenta]].
"""),
"2026-08-12": ("Junta Sonrisa Maya — alcance de pagos", """
## Highlights
- 🔴 [[personas/aldo-pech]] dijo que los pagos quedan **fuera** del alcance.
  En junio los había pedido. Contradicción registrada en [[clientes/sonrisa-maya]].

## Reuniones
- **Sonrisa Maya** (Aldo Pech, 25 min): repaso de métricas del bot. No-show en
  11%. Pidió idea de recordatorio de limpieza semestral.

## Aprendizajes y decisiones
- Fechar por escrito todo cambio de alcance con este cliente.
"""),
"2026-08-13": ("El patrón de los accesos", """
## Highlights
- Se documentó [[negocio/patron-accesos]]: los tres clientes se bloquearon en
  el mismo punto. Promedio 18 días de retraso.
- Decisión: los accesos se piden en la propuesta y el calendario corre desde
  que llegan.

## Reuniones
- **El Faro** ([[personas/ivonne-basto]], 30 min): confirmó el formato del
  reporte de cartera, lunes 8am por correo.

## Cross-references
- [[negocio/patron-conciliacion]] · [[clientes/el-faro]] · [[clientes/kaan-ha]]
"""),
"2026-08-14": ("Junta Kaan Ha — reporte semanal aprobado", """
## Highlights
- [[personas/renata-quintal]] aprobó el diseño del reporte semanal de
  conciliación para contabilidad.
- 🔴 Los estados de cuenta siguen sin llegar (pedidos hace 17 días).

## Reuniones
- **Kaan Ha** (Renata Quintal, 40 min): aprobación del reporte. Comentó de pasada
  que su proveedor de pagos les manda avisos duplicados.

## Pendientes generados hoy
- Insistir por los estados de cuenta. Si no llegan el lunes, escalar.
"""),
}

# ═══════════════════════════════════════════════════════════════════════════
#  INDEX / LOG / ENTIDADES
# ═══════════════════════════════════════════════════════════════════════════

INDEX = """
---
title: Índice — Nodo Sur
type: indice
updated: 2026-08-14
---

# Índice del cerebro — Nodo Sur

> Mapa del wiki. El agente lo lee ANTES de cualquier tarea.

**Estado al 2026-08-14:** 3 clientes activos · 2 proyectos en curso ·
2 bloqueados por accesos · 1 contradicción de alcance sin resolver.

## Clientes

| Cliente | Estado | Pendiente crítico |
|---|---|---|
| [[clientes/kaan-ha]] | activo · conciliación 70% | estados de cuenta (17 días) |
| [[clientes/sonrisa-maya]] | activo · bot en producción | alcance de pagos sin resolver |
| [[clientes/el-faro]] | activo · conciliación en curso | accesos al portal bancario |

## Proyectos

- [[proyectos/kaan-ha-reservas]] — reservas, CFDI y conciliación
- [[proyectos/sonrisa-maya-whatsapp]] — bot de citas, en producción
- [[proyectos/el-faro-conciliacion]] — parser al 82% de match

## Personas

- [[personas/renata-quintal]] — Kaan Ha, decide y firma
- [[personas/aldo-pech]] — Sonrisa Maya, dueño
- [[personas/ivonne-basto]] — El Faro, administración
- [[personas/mauro-cetina]] — dev del equipo

## Negocio

- [[negocio/patron-conciliacion]] — el mismo motor vendido dos veces
- [[negocio/patron-accesos]] — el bloqueo que se repite en los 3 clientes
- [[negocio/precios]] — precios de lista y reglas

## Técnico

- [[tecnico/parser-estados-cuenta]] — el activo reutilizable del estudio
- [[tecnico/whatsapp-cloud-api]] — trampas de la API
- [[tecnico/stack]] — stack y reglas

## Diario reciente

- [[diario/2026-08-14]] — junta Kaan Ha, reporte aprobado
- [[diario/2026-08-13]] — se documentó el patrón de accesos
- [[diario/2026-08-12]] — contradicción de alcance en Sonrisa Maya
- [[diario/2026-08-10]] — motor de conciliación v2
"""

LOG = """
# Log — Nodo Sur

> Append-only. Lo más reciente abajo.
> `grep "^## \\[" log.md | tail -5`

## [2026-08-10] ingest | Motor de conciliación v2
- Páginas actualizadas: tecnico/parser-estados-cuenta, proyectos/el-faro-conciliacion
- Aprendizaje: los pagos parciales son el 60% de los casos difíciles

## [2026-08-12] ingest | Junta Sonrisa Maya — contradicción de alcance
- Páginas actualizadas: clientes/sonrisa-maya, personas/aldo-pech
- ⚠️ Contradicción registrada: pagos dentro (junio) vs fuera (agosto)

## [2026-08-13] ingest | Junta El Faro + patrón de accesos
- Páginas nuevas: negocio/patron-accesos
- Conexión encontrada: los 3 clientes se bloquean en el mismo punto

## [2026-08-14] ingest | Junta Kaan Ha
- Páginas actualizadas: clientes/kaan-ha, personas/renata-quintal, diario/2026-08-14
- Pendiente escalado: estados de cuenta, 17 días sin respuesta
"""

ENTIDADES = """
---
type: indice-entidades
updated: 2026-08-14
---

# Índice de Entidades

> El agente lo lee ANTES de procesar cualquier fuente. Busca por aliases
> antes de crear una página nueva.

---

## Personas

- **Renata Quintal** | `personas/renata-quintal` | cliente | Kaan Ha, operaciones
  - aliases: "Renata", "Rena", "Rena Q", "Renata Q", "Zoom con Renata", "la gerente del hotel"

- **Aldo Pech** | `personas/aldo-pech` | cliente | Sonrisa Maya, dueño
  - aliases: "Aldo", "Dr. Pech", "el dentista", "Doctor Aldo"

- **Ivonne Basto** | `personas/ivonne-basto` | cliente | El Faro, administración
  - aliases: "Ivonne", "Ivon", "Ivonne B", "la de administración del Faro"

- **Mauro Cetina** | `personas/mauro-cetina` | equipo | dev freelance
  - aliases: "Mauro", "Cetina", "el dev"

---

## Clientes y empresas

- **Hotel Kaan Ha** | `clientes/kaan-ha` | activo
  - aliases: "Kaan Ha", "Kaanha", "el hotel", "el hotel de Tulum", "KH"

- **Clínica Dental Sonrisa Maya** | `clientes/sonrisa-maya` | activo
  - aliases: "Sonrisa Maya", "la clínica", "el dental", "Sonrisa"

- **Distribuidora El Faro** | `clientes/el-faro` | activo
  - aliases: "El Faro", "Faro", "la distribuidora", "Distribuidora"

---

## Proyectos

- **Kaan Ha — Reservas y CFDI** | `proyectos/kaan-ha-reservas` | activo
  - aliases: "reservas Kaan Ha", "CFDI del hotel", "proyecto del hotel"

- **Sonrisa Maya — Bot de WhatsApp** | `proyectos/sonrisa-maya-whatsapp` | activo
  - aliases: "el bot", "bot de citas", "WhatsApp del dental"

- **El Faro — Conciliación** | `proyectos/el-faro-conciliacion` | activo
  - aliases: "conciliación del Faro", "el parser del Faro"
"""

# ═══════════════════════════════════════════════════════════════════════════
#  FUENTES CRUDAS (raw/) — las de demo-1 ya están curadas en el wiki
# ═══════════════════════════════════════════════════════════════════════════

RAW_CURADO = {
"raw/daily/2026-08-14/transcripts.md": """
---
date: 2026-08-14
source: transcripts
type: daily-raw
---

# Transcripciones — 2026-08-14

## Reunión: Kaan Ha — revisión de conciliación
**Hora:** 10:30 · **Duración:** 40 min

CARLOS: Renata, te comparto pantalla. Este es el reporte semanal como quedó.

RENATA: A ver... sí, así lo necesita contabilidad. ¿Y esta columna de "en
revisión" qué es?

CARLOS: Son los depósitos que el sistema no pudo asignar con confianza. En vez
de adivinar, los deja ahí para que alguien los vea. Son como el 18%.

RENATA: Ok, me late. Apruébalo así.

CARLOS: Perfecto. Lo que sigo necesitando son los tres meses de estados de
cuenta. Te los pedí el 28 de julio.

RENATA: Ay, sí, perdón. Es que el del banco no me los suelta sin que firme el
director. Déjame ver esta semana.

CARLOS: Sin eso no puedo calibrar bien. Con la muestra chiquita ya nos pasó que
falló con los pagos parciales.

RENATA: Sí, sí. Lo veo. Oye, y otra cosa, no sé si tenga que ver: la pasarela
que usamos, Pagalo MX, a veces nos manda el mismo aviso de depósito dos o tres
veces. ¿Eso les afecta?

CARLOS: Puede ser. Anótalo, lo reviso.

RENATA: Va.
"""
}

# ═══════════════════════════════════════════════════════════════════════════
#  FUENTES SOLO PARA DEMO-2 — contienen conexiones NO curadas en el wiki
# ═══════════════════════════════════════════════════════════════════════════

RAW_SIN_CURAR = {

# ── El hilo oculto: Pagalo MX duplica webhooks en TRES clientes ────────────
"raw/daily/2026-07-09/transcripts.md": """
---
date: 2026-07-09
source: transcripts
type: daily-raw
---

# Transcripciones — 2026-07-09

## Reunión: Sonrisa Maya — soporte
**Hora:** 17:00 · **Duración:** 18 min

ALDO: Oye, una cosa rara. Ayer una paciente pagó su limpieza y le llegó dos
veces el mensaje de confirmación. Y en el reporte aparece como si hubiera
pagado dos veces, pero solo cobró una.

CARLOS: ¿Por dónde cobraron?

ALDO: Por Pagalo. La liga de pago que nos dieron.

CARLOS: Pagalo MX. Ok. ¿Pasa seguido?

ALDO: Como tres o cuatro veces al mes. Mi asistente los borra a mano.

CARLOS: Anotado, lo reviso.
""",

"raw/daily/2026-08-05/notas.md": """
---
date: 2026-08-05
source: notas
type: daily-raw
---

# Notas del día — 2026-08-05

Llamada rápida con Ivonne (El Faro) por otro tema, pero salió esto:

- Su pasarela manda el webhook de depósito repetido. Ella lo notó porque el
  Excel le sumaba doble en la cartera. Lo arregla borrando filas.
- Usan **Pagalo MX** desde enero.
- Dice que el soporte de Pagalo les dijo "es normal, reintentamos".

No lo metí a ningún lado todavía. Anotarlo.
""",

"raw/daily/2026-08-06/claude-code.md": """
---
date: 2026-08-06
source: claude-code
type: daily-raw
---

# Sesiones de Claude Code — 2026-08-06

## Proyecto: motor conciliacion

**Prompts del usuario:**
- revisa por qué el reporte de El Faro suma doble en algunos depósitos
- el webhook de la pasarela llega repetido, necesito idempotencia por id de evento
- agrega una tabla de eventos procesados con unique constraint

**Herramientas usadas:**
- Edit (12)
- Bash (7)
- Read (5)

**Archivos tocados:**
- src/webhooks/pagalo.ts
- src/db/migrations/0007_eventos_procesados.sql
- src/conciliacion/matcher.ts
""",

# ── Un prospecto que nadie conectó con el patrón ───────────────────────────
"raw/daily/2026-07-30/transcripts.md": """
---
date: 2026-07-30
source: transcripts
type: daily-raw
---

# Transcripciones — 2026-07-30

## Reunión: Café Xtabentún — primera llamada (prospecto)
**Hora:** 12:00 · **Duración:** 35 min

PROSPECTO (LORENA MAY): Somos seis sucursales. El problema más grande que
tengo es que los proveedores nos depositan y no sé de qué factura es. Mi
contadora se tarda dos días al mes cuadrando eso.

CARLOS: ¿Cuántos movimientos al mes?

LORENA: Unos 300, 350.

CARLOS: ¿Y el banco les manda referencia?

LORENA: A veces sí, a veces no. Los que no, son como la mitad.

CARLOS: Entiendo perfecto el problema.

LORENA: También quiero ver lo del inventario, pero eso es después.

CARLOS: Te mando propuesta la próxima semana.
""",

# ── Riesgo mencionado una sola vez y nunca documentado ─────────────────────
"raw/daily/2026-06-24/transcripts.md": """
---
date: 2026-06-24
source: transcripts
type: daily-raw
---

# Transcripciones — 2026-06-24

## Reunión: Kaan Ha — operación
**Hora:** 09:00 · **Duración:** 22 min

RENATA: Una duda. Los datos de tarjeta de los huéspedes, los que dejan en
garantía, ¿los guarda el sistema que nos hiciste?

CARLOS: No, nosotros nunca tocamos tarjetas. Eso lo maneja el PMS y la pasarela.

RENATA: Ah bueno. Porque recepción los apunta en una libreta cuando el sistema
se cae. Y luego los capturan.

CARLOS: Eso sí es un problema, pero es de ustedes, no del sistema. Habría que
verlo.

RENATA: Sí, algún día.
""",

"raw/daily/2026-06-03/transcripts.md": """
---
date: 2026-06-03
source: transcripts
type: daily-raw
---

# Transcripciones — 2026-06-03

## Reunión: Sonrisa Maya — arranque
**Hora:** 16:00 · **Duración:** 45 min

ALDO: Lo que quiero es que la gente agende sola por WhatsApp y que no se me
caiga la agenda.

CARLOS: Eso lo resolvemos. ¿Y cobros?

ALDO: Sí, también quiero que puedan dejar el anticipo por WhatsApp. Eso me
ahorraría muchísimo no-show.

CARLOS: Ok, lo contemplo en el alcance. El anticipo por liga de pago.

ALDO: Exacto. Y que llegue recordatorio un día antes.
""",

"raw/daily/2026-08-12/transcripts.md": """
---
date: 2026-08-12
source: transcripts
type: daily-raw
---

# Transcripciones — 2026-08-12

## Reunión: Sonrisa Maya — métricas
**Hora:** 11:00 · **Duración:** 25 min

CARLOS: El no-show bajó de 28% a 11% desde los recordatorios.

ALDO: Excelente. Oye, lo de los pagos mejor déjalo, por ahora no.

CARLOS: ¿Seguro? En junio era parte del alcance.

ALDO: Sí, pero ahorita no quiero mover eso. Después lo vemos.

CARLOS: Ok, lo dejo fuera y lo anoto.
""",

# ── Notas técnicas dispersas que el grafo conecta ──────────────────────────
"raw/daily/2026-07-18/notas.md": """
---
date: 2026-07-18
source: notas
type: daily-raw
---

# Notas del día — 2026-07-18

Idea que se me ocurrió manejando: el parser de estados de cuenta podría
venderse como producto aparte, no como proyecto. Tres clientes ya lo pidieron
sin que yo lo ofreciera:

- Kaan Ha (hotel)
- El Faro (distribuidora)
- Café Xtabentún (prospecto, cafeterías)

Los tres tienen el mismo dolor y los tres son de industrias distintas. Eso
significa que el dolor no es del giro, es del **modelo de cobranza**.

Si lo empaqueto: $58k de implementación + $4k/mes. Con 10 clientes son
$40k/mes recurrentes.

Pendiente: validar con alguien de sistemas de un colegio.
""",

"raw/daily/2026-07-22/notas.md": """
---
date: 2026-07-22
source: notas
type: daily-raw
---

# Notas del día — 2026-07-22

Mauro preguntó por qué siempre terminamos escribiendo el mismo normalizador.

Respuesta: porque cada banco exporta distinto. Pero la parte de matching es
idéntica. Habría que separar en dos paquetes:

1. `normalizadores/` — uno por banco (Banorte, BBVA, Santander)
2. `matcher/` — el core, agnóstico

Con eso, un cliente nuevo son 2 días, no 3 semanas.
""",

"raw/daily/2026-08-01/notas.md": """
---
date: 2026-08-01
source: notas
type: daily-raw
---

# Notas del día — 2026-08-01

Pedí accesos al portal bancario de El Faro. Ivonne dice que tiene que
autorizarlo el dueño y que anda de viaje.

Van tres de tres. Kaan Ha con los estados de cuenta, Sonrisa Maya con el
número verificado, El Faro con el portal. Siempre lo mismo.

Debería meterlo al contrato.
""",

"raw/daily/2026-07-15/claude-code.md": """
---
date: 2026-07-15
source: claude-code
type: daily-raw
---

# Sesiones de Claude Code — 2026-07-15

## Proyecto: sonrisa maya bot

**Prompts del usuario:**
- despliega el bot de citas a producción
- verifica que la plantilla de recordatorio esté aprobada por Meta
- los webhooks se están reintentando, hazlo idempotente por message id

**Herramientas usadas:**
- Bash (14)
- Edit (9)

**Archivos tocados:**
- src/whatsapp/webhook.ts
- src/agenda/recordatorios.ts
""",

"raw/daily/2026-07-21/transcripts.md": """
---
date: 2026-07-21
source: transcripts
type: daily-raw
---

# Transcripciones — 2026-07-21

## Reunión: El Faro — arranque
**Hora:** 10:00 · **Duración:** 50 min

IVONNE: Tenemos como 180 clientes con crédito. Cada mes es un caos cuadrar
quién pagó qué.

CARLOS: ¿Cómo lo hacen hoy?

IVONNE: Excel. Bajo el estado de cuenta, y voy comparando contra las facturas
abiertas. Me tardo dos días.

CARLOS: Esto es exactamente lo mismo que resolvimos en un hotel de Tulum. El
motor ya existe, solo hay que ajustar la entrada.

IVONNE: ¿Entonces sale más rápido?

CARLOS: Sí. Tres semanas en vez de dos meses.

IVONNE: Perfecto. ¿Y el reporte de cartera vencida?

CARLOS: Va incluido.
""",

"raw/daily/2026-06-11/transcripts.md": """
---
date: 2026-06-11
source: transcripts
type: daily-raw
---

# Transcripciones — 2026-06-11

## Reunión: Kaan Ha — arranque de conciliación
**Hora:** 09:30 · **Duración:** 38 min

RENATA: El problema es que el banco nos deposita y no dice de qué reserva es.

CARLOS: ¿Cuántos depósitos al mes?

RENATA: Como 200.

CARLOS: Ok. Necesito tres meses de estados de cuenta para calibrar.

RENATA: Te mando lo del mes pasado.

CARLOS: Con uno no alcanza. Si calibro con una muestra chica, el parser
aprende mal. Necesito tres.

RENATA: Va, lo pido.
""",

"raw/daily/2026-08-08/notas.md": """
---
date: 2026-08-08
source: notas
type: daily-raw
---

# Notas del día — 2026-08-08

Revisando los tres proyectos de conciliación, me di cuenta de algo:

En Kaan Ha, El Faro y (según la llamada) Café Xtabentún, el porcentaje de
depósitos sin referencia ronda el 50%. No es casualidad. Es cómo funciona
la banca mexicana con transferencias SPEI de particulares.

Eso significa que el mercado es enorme y nadie lo está atacando de frente.
""",
}


# ═══════════════════════════════════════════════════════════════════════════
#  BUILD
# ═══════════════════════════════════════════════════════════════════════════

def build(root, incluir_sin_curar):
    w(root, "CLAUDE.md", CLAUDE_MD)
    w(root, "index.md", INDEX)
    w(root, "log.md", LOG)
    w(root, "entidades.md", ENTIDADES)

    for path, body in WIKI.items():
        w(root, path, body)

    for fecha, (titulo, cuerpo) in DIARIO.items():
        w(root, f"wiki/diario/{fecha}.md", f"""
---
title: {fecha} — {titulo}
type: diario
status: activo
updated: {fecha}
tags: [diario]
---

# {fecha} — {titulo}
{cuerpo}""")

    for path, body in RAW_CURADO.items():
        w(root, path, body)

    if incluir_sin_curar:
        for path, body in RAW_SIN_CURAR.items():
            w(root, path, body)

    w(root, ".gitignore", """
        graphify-out/
        graft/
        .graft/
        .DS_Store
        """)

    n_wiki = sum(1 for p in WIKI) + len(DIARIO) + 3
    n_raw = len(RAW_CURADO) + (len(RAW_SIN_CURAR) if incluir_sin_curar else 0)
    return n_wiki, n_raw


def main():
    if "--clean" in sys.argv:
        # borra lo generado pero NUNCA el guion de la demo, que se escribe a mano
        for d in (D1, D2):
            for sub in ("wiki", "raw", "grafo-out", "graphify-out"):
                shutil.rmtree(os.path.join(d, sub), ignore_errors=True)
            for f in ("CLAUDE.md", "index.md", "log.md", "entidades.md", ".gitignore"):
                try:
                    os.remove(os.path.join(d, f))
                except OSError:
                    pass

    a = build(D1, incluir_sin_curar=False)
    b = build(D2, incluir_sin_curar=True)

    print("Universo fantasma 'Nodo Sur' generado.\n")
    print(f"  demo-1-wiki/        {a[0]:>3} páginas curadas · {a[1]:>2} fuentes crudas")
    print(f"  demo-2-wiki-grafo/  {b[0]:>3} páginas curadas · {b[1]:>2} fuentes crudas")
    print()
    print("  Sembrado a propósito para las demos:")
    print("    · personas/renata.md duplica a personas/renata-quintal.md  → lint")
    print("    · contradicción de alcance en clientes/sonrisa-maya.md     → lint")
    print("    · 'Pagalo MX' duplica webhooks en 3 clientes, en raw/,")
    print("      NUNCA curado en el wiki                                  → grafo")
    print("    · Café Xtabentún (prospecto) tiene el mismo patrón que")
    print("      Kaan Ha y El Faro, solo visible en raw/                  → grafo")
    print()

if __name__ == "__main__":
    main()
