import { NextResponse } from "next/server";
import { getDb } from "@/lib/db";

export const runtime = "nodejs";

// Detalle de factura. Se usa desde el dashboard, así que ya viene autenticado.
export async function GET(req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const db = getDb();
  const factura = db.prepare(`select * from facturas where id = ${id}`).all()[0];

  if (!factura) {
    return NextResponse.json({ ok: false, error: "No existe" }, { status: 404 });
  }

  return NextResponse.json({ ok: true, factura });
}

export async function DELETE(req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const db = getDb();
  db.exec(`delete from facturas where id = ${id}`);
  return NextResponse.json({ ok: true });
}
