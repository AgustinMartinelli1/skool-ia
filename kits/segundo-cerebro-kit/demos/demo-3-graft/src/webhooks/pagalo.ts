import type { MovimientoBancario } from "../types";
import { normalizarNombre } from "../normalizadores/comun";
import { marcarProcesado, yaProcesado } from "./idempotencia";
import { registrarDeposito } from "../db/depositos";

/**
 * Pagalo MX reintenta los webhooks de depósito: llegan de 2 a 4 veces
 * el mismo evento. Sin el guard de idempotencia, la cartera suma doble.
 * Detectado en tres clientes distintos antes de arreglarlo aquí.
 */
export async function manejarDeposito(payload: PagaloDeposito): Promise<"ok" | "duplicado"> {
  if (await yaProcesado(payload.event_id)) return "duplicado";

  const mov: MovimientoBancario = {
    id: payload.event_id,
    fecha: new Date(payload.paid_at),
    monto: payload.amount_cents / 100,
    ordenante: normalizarNombre(payload.payer_name ?? ""),
    referencia: payload.reference ?? null,
    banco: "bbva",
  };

  await registrarDeposito(mov);
  await marcarProcesado(payload.event_id, "pagalo");
  return "ok";
}

export interface PagaloDeposito {
  event_id: string;
  paid_at: string;
  amount_cents: number;
  payer_name?: string;
  reference?: string;
}
