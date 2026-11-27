import type { MovimientoBancario } from "../types";
import { db } from "./client";

export async function registrarDeposito(mov: MovimientoBancario): Promise<void> {
  await db.query(
    "insert into depositos (id, fecha, monto, ordenante, referencia, banco) " +
    "values ($1,$2,$3,$4,$5,$6) on conflict (id) do nothing",
    [mov.id, mov.fecha, mov.monto, mov.ordenante, mov.referencia, mov.banco],
  );
}

export async function depositosSinConciliar(clienteId: string): Promise<MovimientoBancario[]> {
  const filas = await db.query(
    "select * from depositos where cliente_id = $1 and conciliado = false",
    [clienteId],
  );
  return filas as unknown as MovimientoBancario[];
}
