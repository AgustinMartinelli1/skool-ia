import { conciliar } from "../matcher/matcher";
import { detectar } from "../normalizadores";
import { resumenSemanal } from "../reportes/semanal";
import type { FacturaAbierta } from "../types";

/** Hotel de 42 habitaciones. ~200 depósitos al mes. Banco: Banorte. */
export async function procesarKaanHa(archivo: string, contenido: string, abiertas: FacturaAbierta[]) {
  const norm = detectar(archivo);
  if (!norm) throw new Error(`sin normalizador para ${archivo}`);

  const movimientos = norm.parse(contenido);
  const conciliaciones = conciliar(movimientos, abiertas);
  return { conciliaciones, resumen: resumenSemanal(conciliaciones) };
}
