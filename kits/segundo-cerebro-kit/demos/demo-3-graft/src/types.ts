export interface MovimientoBancario {
  id: string;
  fecha: Date;
  monto: number;
  ordenante: string;
  referencia: string | null;
  banco: BancoId;
}

export interface FacturaAbierta {
  folio: string;
  clienteId: string;
  clienteNombre: string;
  monto: number;
  saldo: number;
  emitidaEl: Date;
  vencimiento: Date;
}

export interface Conciliacion {
  movimientoId: string;
  folio: string | null;
  score: number;
  estado: EstadoConciliacion;
  motivo: string;
}

export type EstadoConciliacion = "automatica" | "revision" | "sin_match";
export type BancoId = "banorte" | "bbva" | "santander";

export interface Normalizador {
  banco: BancoId;
  soporta(nombreArchivo: string): boolean;
  parse(contenido: string): MovimientoBancario[];
}
