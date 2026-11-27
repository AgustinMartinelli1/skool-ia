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
