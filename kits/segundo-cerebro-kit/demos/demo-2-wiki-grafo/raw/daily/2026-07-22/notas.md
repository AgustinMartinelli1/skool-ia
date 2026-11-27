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
