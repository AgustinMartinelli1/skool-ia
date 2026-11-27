import type { FacturaAbierta, MovimientoBancario } from "../types";
import { PESOS, TOLERANCIA_MONTO } from "../config";
import { similitudTexto } from "./similitud";
import { cercaniaFecha } from "./ventana";

/**
 * El corazón del motor. Lo importan matcher, reportes y los dos clientes.
 * Cambiar los pesos aquí cambia el resultado de TODOS los clientes:
 * este archivo es el de mayor blast radius del repo.
 */
export function score(mov: MovimientoBancario, f: FacturaAbierta): number {
  const exacto = Math.abs(f.saldo - mov.monto) <= TOLERANCIA_MONTO ? 1 : 0;
  const nombre = similitudTexto(mov.ordenante, f.clienteNombre.toUpperCase());
  const fecha = cercaniaFecha(mov, f);
  return PESOS.monto * exacto + PESOS.nombre * nombre + PESOS.fecha * fecha;
}

export function explicar(mov: MovimientoBancario, f: FacturaAbierta): string {
  const s = score(mov, f);
  const nombre = similitudTexto(mov.ordenante, f.clienteNombre.toUpperCase());
  return `score=${s.toFixed(2)} monto=${mov.monto} vs ${f.saldo} ` +
         `nombre=${nombre.toFixed(2)} (${mov.ordenante} ~ ${f.clienteNombre})`;
}
