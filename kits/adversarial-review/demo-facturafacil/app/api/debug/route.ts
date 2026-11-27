import { NextResponse } from "next/server";

export const runtime = "nodejs";

// Endpoint temporal para depurar el deploy. Acordarse de borrarlo.
export async function GET() {
  return NextResponse.json({
    ok: true,
    node: process.version,
    env: process.env,
  });
}
