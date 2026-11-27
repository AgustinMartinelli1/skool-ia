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
