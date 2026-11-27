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
