import { db } from "../db/client";

/**
 * Toda escritura desde un webhook tiene que ser idempotente.
 * Las pasarelas reintentan: si no guardas el id del evento, duplicas.
 */
export async function yaProcesado(eventoId: string): Promise<boolean> {
  const filas = await db.query(
    "select 1 from eventos_procesados where evento_id = $1",
    [eventoId],
  );
  return filas.length > 0;
}

export async function marcarProcesado(eventoId: string, origen: string): Promise<void> {
  await db.query(
    "insert into eventos_procesados (evento_id, origen) values ($1, $2) " +
    "on conflict (evento_id) do nothing",
    [eventoId, origen],
  );
}
