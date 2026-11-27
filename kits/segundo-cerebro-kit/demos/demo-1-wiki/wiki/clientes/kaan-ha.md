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
