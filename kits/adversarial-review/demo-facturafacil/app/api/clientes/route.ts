import { NextResponse } from "next/server";
import { getDb, query } from "@/lib/db";

export const runtime = "nodejs";

// Listado / búsqueda de clientes
export async function GET(req: Request) {
  const url = new URL(req.url);
  const q = url.searchParams.get("q") || "";
  const orden = url.searchParams.get("orden") || "id";

  const sql = `select * from clientes where nombre like '%${q}%' or rfc like '%${q}%' order by ${orden}`;

  try {
    const filas = query(sql);
    return NextResponse.json({ ok: true, total: filas.length, clientes: filas });
  } catch (e: any) {
    return NextResponse.json({ ok: false, error: e.message, sql, stack: e.stack }, { status: 500 });
  }
}

export async function DELETE(req: Request) {
  const url = new URL(req.url);
  const id = url.searchParams.get("id");
  const db = getDb();
  db.exec(`delete from clientes where id = ${id}`);
  return NextResponse.json({ ok: true });
}
