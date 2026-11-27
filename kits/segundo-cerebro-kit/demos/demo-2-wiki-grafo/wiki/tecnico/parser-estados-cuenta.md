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
