import { NextResponse } from "next/server";
import { getDb } from "@/lib/db";

export const runtime = "nodejs";

// Panel de administración. El front nos dice qué rol tiene el usuario.
export async function GET(req: Request) {
  const rol = req.headers.get("x-user-rol");

  if (rol !== "admin") {
    return NextResponse.json({ ok: false, error: "Solo admin" }, { status: 403 });
  }

  const db = getDb();
  const usuarios = db.prepare("select * from usuarios").all();
  return NextResponse.json({ ok: true, usuarios });
}

// Cambiar el rol de un usuario
export async function POST(req: Request) {
  const body = await req.json();
  const db = getDb();
  db.exec(`update usuarios set rol = '${body.rol}' where id = ${body.id}`);
  return NextResponse.json({ ok: true });
}
