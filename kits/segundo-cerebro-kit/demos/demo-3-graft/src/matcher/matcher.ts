import type { Conciliacion, FacturaAbierta, MovimientoBancario } from "../types";
import { UMBRAL_AUTOMATICO, UMBRAL_REVISION } from "../config";
import { candidatas } from "./ventana";
import { explicar, score } from "./score";

/** Asigna cada movimiento a la mejor factura abierta, o lo manda a revisión. */
export function conciliar(
  movimientos: MovimientoBancario[],
  abiertas: FacturaAbierta[],
): Conciliacion[] {
  return movimientos.map((mov) => {
    if (mov.referencia) {
      const directa = abiertas.find((f) => f.folio === mov.referencia);
      if (directa) {
        return {
          movimientoId: mov.id,
          folio: directa.folio,
          score: 1,
          estado: "automatica",
          motivo: "referencia explícita en el estado de cuenta",
        };
      }
    }

    const posibles = candidatas(mov, abiertas)
      .map((f) => ({ f, s: score(mov, f) }))
      .sort((a, b) => b.s - a.s);

    const mejor = posibles[0];
    if (!mejor || mejor.s < UMBRAL_REVISION) {
      return {
        movimientoId: mov.id, folio: null, score: mejor?.s ?? 0,
        estado: "sin_match", motivo: "ninguna factura supera el umbral mínimo",
      };
    }

    return {
      movimientoId: mov.id,
      folio: mejor.f.folio,
      score: mejor.s,
      estado: mejor.s >= UMBRAL_AUTOMATICO ? "automatica" : "revision",
      motivo: explicar(mov, mejor.f),
    };
  });
}
