import type { Conciliacion } from "../types";

export interface ResumenSemanal {
  total: number;
  automaticas: number;
  revision: number;
  sinMatch: number;
  tasaAutomatica: number;
}

/** Lo que ve contabilidad. Kaan Ha lo aprobó el 2026-08-14. */
export function resumenSemanal(cs: Conciliacion[]): ResumenSemanal {
  const automaticas = cs.filter((c) => c.estado === "automatica").length;
  const revision = cs.filter((c) => c.estado === "revision").length;
  const sinMatch = cs.filter((c) => c.estado === "sin_match").length;
  return {
    total: cs.length,
    automaticas,
    revision,
    sinMatch,
    tasaAutomatica: cs.length ? automaticas / cs.length : 0,
  };
}
