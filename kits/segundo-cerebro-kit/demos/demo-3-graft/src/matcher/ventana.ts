import type { FacturaAbierta, MovimientoBancario } from "../types";
import { VENTANA_DIAS, TOLERANCIA_MONTO } from "../config";

const DIA = 86_400_000;

/** Facturas candidatas para un movimiento: monto y fecha compatibles. */
export function candidatas(
  mov: MovimientoBancario,
  abiertas: FacturaAbierta[],
): FacturaAbierta[] {
  return abiertas.filter((f) => {
    const dias = Math.abs(mov.fecha.getTime() - f.emitidaEl.getTime()) / DIA;
    if (dias > VENTANA_DIAS) return false;
    return Math.abs(f.saldo - mov.monto) <= TOLERANCIA_MONTO
        || mov.monto < f.saldo;   // pagos parciales: 60% de los casos difíciles
  });
}

export function cercaniaFecha(mov: MovimientoBancario, f: FacturaAbierta): number {
  const dias = Math.abs(mov.fecha.getTime() - f.emitidaEl.getTime()) / DIA;
  return Math.max(0, 1 - dias / VENTANA_DIAS);
}
