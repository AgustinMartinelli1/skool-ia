import type { Conciliacion, FacturaAbierta } from "../types";

export interface LineaCartera {
  folio: string;
  cliente: string;
  saldo: number;
  diasVencido: number;
}

/** Reporte de cartera vencida. El Faro lo quiere los lunes 8am. */
export function carteraVencida(
  abiertas: FacturaAbierta[],
  conciliaciones: Conciliacion[],
  hoy = new Date(),
): LineaCartera[] {
  const pagadas = new Set(
    conciliaciones.filter((c) => c.estado === "automatica").map((c) => c.folio),
  );
  return abiertas
    .filter((f) => !pagadas.has(f.folio) && f.vencimiento < hoy)
    .map((f) => ({
      folio: f.folio,
      cliente: f.clienteNombre,
      saldo: f.saldo,
      diasVencido: Math.floor((hoy.getTime() - f.vencimiento.getTime()) / 86_400_000),
    }))
    .sort((a, b) => b.diasVencido - a.diasVencido);
}
