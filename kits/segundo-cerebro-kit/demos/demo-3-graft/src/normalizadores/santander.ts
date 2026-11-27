import type { MovimientoBancario, Normalizador } from "../types";
import { normalizarNombre, parseMonto } from "./comun";

/**
 * Santander solo exporta PDF. El texto llega ya extraído por el pipeline.
 * Es el normalizador más frágil: si cambian el layout, se rompe.
 */
export const santander: Normalizador = {
  banco: "santander",

  soporta(nombreArchivo: string): boolean {
    return /santander/i.test(nombreArchivo);
  },

  parse(contenido: string): MovimientoBancario[] {
    const bloques = contenido.split(/\n(?=\d{2}-[A-Z]{3}-\d{4})/);
    return bloques.filter(Boolean).map((bloque, i) => {
      const fecha = bloque.slice(0, 11);
      const monto = bloque.match(/\$\s?([\d,]+\.\d{2})/)?.[1] ?? "0";
      const ordenante = bloque.match(/DE:\s*(.+)/)?.[1] ?? "";
      return {
        id: `santander-${i}`,
        fecha: parseFechaCorta(fecha),
        monto: parseMonto(monto),
        ordenante: normalizarNombre(ordenante),
        referencia: null,
        banco: "santander",
      };
    });
  },
};

const MESES = ["ENE","FEB","MAR","ABR","MAY","JUN","JUL","AGO","SEP","OCT","NOV","DIC"];

function parseFechaCorta(s: string): Date {
  const [d, mes, y] = s.split("-");
  return new Date(Number(y), MESES.indexOf(mes), Number(d));
}
