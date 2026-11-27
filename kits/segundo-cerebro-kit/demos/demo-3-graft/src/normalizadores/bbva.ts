import type { MovimientoBancario, Normalizador } from "../types";
import { normalizarNombre, parseMonto } from "./comun";

/** BBVA exporta CSV con fecha ISO y el ordenante en una columna aparte. */
export const bbva: Normalizador = {
  banco: "bbva",

  soporta(nombreArchivo: string): boolean {
    return /bbva|bancomer/i.test(nombreArchivo);
  },

  parse(contenido: string): MovimientoBancario[] {
    const filas = contenido.split("\n").slice(1).filter(Boolean);
    return filas.map((fila, i) => {
      const [fecha, ordenante, abono, concepto] = fila.split(",");
      return {
        id: `bbva-${fecha}-${i}`,
        fecha: new Date(fecha),
        monto: parseMonto(abono),
        ordenante: normalizarNombre(ordenante),
        referencia: concepto?.trim() || null,
        banco: "bbva",
      };
    });
  },
};
