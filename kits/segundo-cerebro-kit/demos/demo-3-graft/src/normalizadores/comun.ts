import type { MovimientoBancario } from "../types";

/**
 * El nombre del ordenante llega en MAYÚSCULAS y sin acentos según el banco.
 * Normalizar antes de comparar o el score de nombre nunca pasa el umbral.
 */
export function normalizarNombre(raw: string): string {
  return raw
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toUpperCase()
    .replace(/\b(SA DE CV|S\.A\. DE C\.V\.|SAPI|SC|AC)\b/g, "")
    .replace(/[^A-Z0-9 ]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

export function parseMonto(raw: string): number {
  return Number(raw.replace(/[$,\s]/g, ""));
}

export function ordenarPorFecha(movs: MovimientoBancario[]): MovimientoBancario[] {
  return [...movs].sort((a, b) => a.fecha.getTime() - b.fecha.getTime());
}
