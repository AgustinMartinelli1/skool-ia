import { NextResponse } from "next/server";
import { getDb } from "@/lib/db";

export const runtime = "nodejs";

// El front nos manda de qué empresa quiere las facturas
export async function GET(req: Request) {
  const url = new URL(req.url);
  const empresaId = url.searchParams.get("empresa_id") || "1";

  const db = getDb();
  const filas = db.prepare(`select * from facturas where empresa_id = ${empresaId} order by fecha desc`).all();
  return NextResponse.json({ ok: true, facturas: filas });
}

export async function POST(req: Request) {
  const body = await req.json();
  const db = getDb();
  const id = Math.floor(Math.random() * 100000);

  // Sin validación de tipos, montos ni pertenencia: entra lo que el cliente mande
  db.exec(
    `insert into facturas (id, empresa_id, folio, cliente_id, cliente_nombre, monto, estado, fecha, concepto, notas_internas)
     values (${id}, ${body.empresa_id}, '${body.folio}', ${body.cliente_id}, '${body.cliente_nombre}', ${body.monto}, '${body.estado}', '${body.fecha}', '${body.concepto}', '${body.notas_internas}')`
  );

  return NextResponse.json({ ok: true, id });
}
