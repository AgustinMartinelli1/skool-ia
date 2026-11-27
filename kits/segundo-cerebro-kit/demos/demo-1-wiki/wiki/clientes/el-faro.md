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
