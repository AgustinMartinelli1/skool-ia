/**
 * Umbrales del motor. Calibrados con 3 meses de histórico por cliente.
 * NUNCA calibrar con una muestra chica: la v1 de Kaan Ha falló con los
 * pagos parciales por eso mismo.
 */
export const UMBRAL_AUTOMATICO = 0.85;
export const UMBRAL_REVISION = 0.60;

/** Ventana de días entre emisión de factura y depósito. */
export const VENTANA_DIAS = 5;

/** Tolerancia de monto en pesos. */
export const TOLERANCIA_MONTO = 0.5;

/** Pesos del score. Suman 1.0. */
export const PESOS = {
  monto: 0.6,
  nombre: 0.3,
  fecha: 0.1,
} as const;
