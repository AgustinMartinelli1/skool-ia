import type { MovimientoBancario, Normalizador } from "../types";
import { normalizarNombre, parseMonto } from "./comun";

/** Banorte exporta CSV con encabezado de 4 líneas y fecha DD/MM/YYYY. */
export const banorte: Normalizador = {
  banco: "banorte",

  soporta(nombreArchivo: string): boolean {
    return /banorte/i.test(nombreArchivo) && nombreArchivo.endsWith(".csv");
  },

  parse(contenido: string): MovimientoBancario[] {
    const filas = contenido.split("\n").slice(4).filter(Boolean);
    return filas.map((fila, i) => {
      const [fecha, descripcion, abono] = fila.split(",");
      const [d, m, y] = fecha.split("/").map(Number);
      return {
        id: `banorte-${y}${m}${d}-${i}`,
        fecha: new Date(y, m - 1, d),
        monto: parseMonto(abono),
        ordenante: normalizarNombre(descripcion),
        referencia: extraerReferencia(descripcion),
        banco: "banorte",
      };
    });
  },
};

function extraerReferencia(desc: string): string | null {
  const m = desc.match(/\bREF[: ]?([A-Z0-9-]{4,})/i);
  return m ? m[1] : null;
}
