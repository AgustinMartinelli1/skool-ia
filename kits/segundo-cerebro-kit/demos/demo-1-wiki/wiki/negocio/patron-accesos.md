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
