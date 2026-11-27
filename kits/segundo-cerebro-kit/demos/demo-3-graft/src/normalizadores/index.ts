import type { BancoId, Normalizador } from "../types";
import { banorte } from "./banorte";
import { bbva } from "./bbva";
import { santander } from "./santander";

export const NORMALIZADORES: Normalizador[] = [banorte, bbva, santander];

/**
 * Lo único que cambia por cliente es esta capa. El matcher es agnóstico.
 * Un cliente nuevo son 2 días si su banco ya está aquí.
 */
export function detectar(nombreArchivo: string): Normalizador | null {
  return NORMALIZADORES.find((n) => n.soporta(nombreArchivo)) ?? null;
}

export function porBanco(banco: BancoId): Normalizador | undefined {
  return NORMALIZADORES.find((n) => n.banco === banco);
}
