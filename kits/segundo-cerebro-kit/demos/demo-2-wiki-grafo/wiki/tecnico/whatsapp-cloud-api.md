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
