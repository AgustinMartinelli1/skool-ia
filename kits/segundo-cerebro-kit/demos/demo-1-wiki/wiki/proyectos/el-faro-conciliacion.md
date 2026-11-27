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
