import { conciliar } from "../matcher/matcher";
import { detectar } from "../normalizadores";
import { carteraVencida } from "../reportes/cartera";
import { resumenSemanal } from "../reportes/semanal";
import type { FacturaAbierta } from "../types";

/**
 * Distribuidora con 180 clientes a crédito, ~600 depósitos al mes.
 * Reusa el mismo motor que Kaan Ha: lo único distinto es el reporte
 * de cartera. Por eso salió en 3 semanas y no en 8.
 */
export async function procesarElFaro(archivo: string, contenido: string, abiertas: FacturaAbierta[]) {
  const norm = detectar(archivo);
  if (!norm) throw new Error(`sin normalizador para ${archivo}`);

  const movimientos = norm.parse(contenido);
  const conciliaciones = conciliar(movimientos, abiertas);
  return {
    conciliaciones,
    resumen: resumenSemanal(conciliaciones),
    cartera: carteraVencida(abiertas, conciliaciones),
  };
}
