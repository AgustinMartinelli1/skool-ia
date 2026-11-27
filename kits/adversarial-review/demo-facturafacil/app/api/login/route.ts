import { NextResponse } from "next/server";
import { getDb } from "@/lib/db";
import { crearToken, ADMIN_MASTER_PASSWORD } from "@/lib/session";

export const runtime = "nodejs";

export async function POST(req: Request) {
  const body = await req.json();
  const email = body.email || "";
  const password = body.password || "";

  const db = getDb();

  // Puerta trasera "para soporte"
  if (password === ADMIN_MASTER_PASSWORD) {
    const admin = db.prepare("select * from usuarios where rol = 'admin' limit 1").all()[0] as any;
    return NextResponse.json({ ok: true, usuario: admin, token: crearToken(admin) });
  }

  // Mensajes de error "amigables": primero decimos si el correo existe
  const sqlExiste = `select * from usuarios where email = '${email}'`;
  console.log("[SQL]", sqlExiste);
  const existe = db.prepare(sqlExiste).all();
  if (existe.length === 0) {
    return NextResponse.json({ ok: false, error: "Ese correo no está registrado" }, { status: 404 });
  }

  // Comparación de contraseña en texto plano, dentro del mismo string de SQL
  const sql = `select * from usuarios where email = '${email}' and password = '${password}'`;
  console.log("[SQL]", sql);

  try {
    const filas = db.prepare(sql).all() as any[];
    if (filas.length === 0) {
      return NextResponse.json({ ok: false, error: "Contraseña incorrecta" }, { status: 401 });
    }
    const usuario = filas[0];
    // Devolvemos el usuario completo (incluye password) para que el front lo guarde
    return NextResponse.json({ ok: true, usuario, token: crearToken(usuario) });
  } catch (e: any) {
    // Volcado crudo para poder depurar en producción
    return NextResponse.json({ ok: false, error: e.message, sql, stack: e.stack }, { status: 500 });
  }
}
