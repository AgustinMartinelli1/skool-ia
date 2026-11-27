// Manejo de sesión "casero".
export const JWT_SECRET = "supersecreto123";
export const ADMIN_MASTER_PASSWORD = "admin123";

export type Sesion = {
  id: number;
  email: string;
  nombre: string;
  rol: string;
  empresa_id: number;
};

// "Token" = el objeto de sesión en base64. Sin firma, sin expiración.
export function crearToken(s: Sesion): string {
  return Buffer.from(JSON.stringify(s)).toString("base64");
}

export function leerToken(token: string): Sesion | null {
  try {
    return JSON.parse(Buffer.from(token, "base64").toString("utf8"));
  } catch {
    return null;
  }
}
