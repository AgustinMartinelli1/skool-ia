#!/usr/bin/env python3
"""
seed-codigo.py — genera demo-3-graft/: el repo de código fantasma de Nodo Sur.

Es el motor de conciliación que el wiki de las demos 1 y 2 describe en
tecnico/parser-estados-cuenta.md. Mismo universo, otra capa: aquí el corpus
es CÓDIGO, y por eso la herramienta correcta es Graft y no un wiki.

El repo está diseñado para que las demos se vean:
  · matcher/score.ts es el corazón — lo importan 5 archivos (blast radius)
  · normalizadores/ son intercambiables por banco (patrón visible en el grafo)
  · webhooks/pagalo.ts es el arreglo de idempotencia que sale en las
    transcripciones de la demo 2 — el hilo cruza de las notas al código

Uso: python3 seed-codigo.py
"""
import os, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "demo-3-graft")

def w(path, body):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(textwrap.dedent(body).lstrip("\n"))

# ── tipos y config ─────────────────────────────────────────────────────────
w("src/types.ts", """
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
""")

w("src/config.ts", """
/**
 * Umbrales del motor. Calibrados con 3 meses de histórico por cliente.
 * NUNCA calibrar con una muestra chica: la v1 de Kaan Ha falló con los
 * pagos parciales por eso mismo.
 */
export const UMBRAL_AUTOMATICO = 0.85;
export const UMBRAL_REVISION = 0.60;

/** Ventana de días entre emisión de factura y depósito. */
export const VENTANA_DIAS = 5;

/** Tolerancia de monto en pesos. */
export const TOLERANCIA_MONTO = 0.5;

/** Pesos del score. Suman 1.0. */
export const PESOS = {
  monto: 0.6,
  nombre: 0.3,
  fecha: 0.1,
} as const;
""")

# ── normalizadores ─────────────────────────────────────────────────────────
w("src/normalizadores/comun.ts", """
import type { MovimientoBancario } from "../types";

/**
 * El nombre del ordenante llega en MAYÚSCULAS y sin acentos según el banco.
 * Normalizar antes de comparar o el score de nombre nunca pasa el umbral.
 */
export function normalizarNombre(raw: string): string {
  return raw
    .normalize("NFD")
    .replace(/[\\u0300-\\u036f]/g, "")
    .toUpperCase()
    .replace(/\\b(SA DE CV|S\\.A\\. DE C\\.V\\.|SAPI|SC|AC)\\b/g, "")
    .replace(/[^A-Z0-9 ]/g, " ")
    .replace(/\\s+/g, " ")
    .trim();
}

export function parseMonto(raw: string): number {
  return Number(raw.replace(/[$,\\s]/g, ""));
}

export function ordenarPorFecha(movs: MovimientoBancario[]): MovimientoBancario[] {
  return [...movs].sort((a, b) => a.fecha.getTime() - b.fecha.getTime());
}
""")

w("src/normalizadores/banorte.ts", """
import type { MovimientoBancario, Normalizador } from "../types";
import { normalizarNombre, parseMonto } from "./comun";

/** Banorte exporta CSV con encabezado de 4 líneas y fecha DD/MM/YYYY. */
export const banorte: Normalizador = {
  banco: "banorte",

  soporta(nombreArchivo: string): boolean {
    return /banorte/i.test(nombreArchivo) && nombreArchivo.endsWith(".csv");
  },

  parse(contenido: string): MovimientoBancario[] {
    const filas = contenido.split("\\n").slice(4).filter(Boolean);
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
  const m = desc.match(/\\bREF[: ]?([A-Z0-9-]{4,})/i);
  return m ? m[1] : null;
}
""")

w("src/normalizadores/bbva.ts", """
import type { MovimientoBancario, Normalizador } from "../types";
import { normalizarNombre, parseMonto } from "./comun";

/** BBVA exporta CSV con fecha ISO y el ordenante en una columna aparte. */
export const bbva: Normalizador = {
  banco: "bbva",

  soporta(nombreArchivo: string): boolean {
    return /bbva|bancomer/i.test(nombreArchivo);
  },

  parse(contenido: string): MovimientoBancario[] {
    const filas = contenido.split("\\n").slice(1).filter(Boolean);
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
""")

w("src/normalizadores/santander.ts", """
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
    const bloques = contenido.split(/\\n(?=\\d{2}-[A-Z]{3}-\\d{4})/);
    return bloques.filter(Boolean).map((bloque, i) => {
      const fecha = bloque.slice(0, 11);
      const monto = bloque.match(/\\$\\s?([\\d,]+\\.\\d{2})/)?.[1] ?? "0";
      const ordenante = bloque.match(/DE:\\s*(.+)/)?.[1] ?? "";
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
""")

w("src/normalizadores/index.ts", """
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
""")

# ── matcher ────────────────────────────────────────────────────────────────
w("src/matcher/similitud.ts", """
/** Distancia de Levenshtein normalizada a [0,1]. */
export function similitudTexto(a: string, b: string): number {
  if (!a || !b) return 0;
  if (a === b) return 1;
  const m = a.length, n = b.length;
  const dp: number[] = Array.from({ length: n + 1 }, (_, j) => j);
  for (let i = 1; i <= m; i++) {
    let prev = dp[0];
    dp[0] = i;
    for (let j = 1; j <= n; j++) {
      const tmp = dp[j];
      dp[j] = Math.min(
        dp[j] + 1,
        dp[j - 1] + 1,
        prev + (a[i - 1] === b[j - 1] ? 0 : 1),
      );
      prev = tmp;
    }
  }
  return 1 - dp[n] / Math.max(m, n);
}
""")

w("src/matcher/ventana.ts", """
import type { FacturaAbierta, MovimientoBancario } from "../types";
import { VENTANA_DIAS, TOLERANCIA_MONTO } from "../config";

const DIA = 86_400_000;

/** Facturas candidatas para un movimiento: monto y fecha compatibles. */
export function candidatas(
  mov: MovimientoBancario,
  abiertas: FacturaAbierta[],
): FacturaAbierta[] {
  return abiertas.filter((f) => {
    const dias = Math.abs(mov.fecha.getTime() - f.emitidaEl.getTime()) / DIA;
    if (dias > VENTANA_DIAS) return false;
    return Math.abs(f.saldo - mov.monto) <= TOLERANCIA_MONTO
        || mov.monto < f.saldo;   // pagos parciales: 60% de los casos difíciles
  });
}

export function cercaniaFecha(mov: MovimientoBancario, f: FacturaAbierta): number {
  const dias = Math.abs(mov.fecha.getTime() - f.emitidaEl.getTime()) / DIA;
  return Math.max(0, 1 - dias / VENTANA_DIAS);
}
""")

w("src/matcher/score.ts", """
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
""")

w("src/matcher/matcher.ts", """
import type { Conciliacion, FacturaAbierta, MovimientoBancario } from "../types";
import { UMBRAL_AUTOMATICO, UMBRAL_REVISION } from "../config";
import { candidatas } from "./ventana";
import { explicar, score } from "./score";

/** Asigna cada movimiento a la mejor factura abierta, o lo manda a revisión. */
export function conciliar(
  movimientos: MovimientoBancario[],
  abiertas: FacturaAbierta[],
): Conciliacion[] {
  return movimientos.map((mov) => {
    if (mov.referencia) {
      const directa = abiertas.find((f) => f.folio === mov.referencia);
      if (directa) {
        return {
          movimientoId: mov.id,
          folio: directa.folio,
          score: 1,
          estado: "automatica",
          motivo: "referencia explícita en el estado de cuenta",
        };
      }
    }

    const posibles = candidatas(mov, abiertas)
      .map((f) => ({ f, s: score(mov, f) }))
      .sort((a, b) => b.s - a.s);

    const mejor = posibles[0];
    if (!mejor || mejor.s < UMBRAL_REVISION) {
      return {
        movimientoId: mov.id, folio: null, score: mejor?.s ?? 0,
        estado: "sin_match", motivo: "ninguna factura supera el umbral mínimo",
      };
    }

    return {
      movimientoId: mov.id,
      folio: mejor.f.folio,
      score: mejor.s,
      estado: mejor.s >= UMBRAL_AUTOMATICO ? "automatica" : "revision",
      motivo: explicar(mov, mejor.f),
    };
  });
}
""")

# ── webhooks ───────────────────────────────────────────────────────────────
w("src/webhooks/idempotencia.ts", """
import { db } from "../db/client";

/**
 * Toda escritura desde un webhook tiene que ser idempotente.
 * Las pasarelas reintentan: si no guardas el id del evento, duplicas.
 */
export async function yaProcesado(eventoId: string): Promise<boolean> {
  const filas = await db.query(
    "select 1 from eventos_procesados where evento_id = $1",
    [eventoId],
  );
  return filas.length > 0;
}

export async function marcarProcesado(eventoId: string, origen: string): Promise<void> {
  await db.query(
    "insert into eventos_procesados (evento_id, origen) values ($1, $2) " +
    "on conflict (evento_id) do nothing",
    [eventoId, origen],
  );
}
""")

w("src/webhooks/pagalo.ts", """
import type { MovimientoBancario } from "../types";
import { normalizarNombre } from "../normalizadores/comun";
import { marcarProcesado, yaProcesado } from "./idempotencia";
import { registrarDeposito } from "../db/depositos";

/**
 * Pagalo MX reintenta los webhooks de depósito: llegan de 2 a 4 veces
 * el mismo evento. Sin el guard de idempotencia, la cartera suma doble.
 * Detectado en tres clientes distintos antes de arreglarlo aquí.
 */
export async function manejarDeposito(payload: PagaloDeposito): Promise<"ok" | "duplicado"> {
  if (await yaProcesado(payload.event_id)) return "duplicado";

  const mov: MovimientoBancario = {
    id: payload.event_id,
    fecha: new Date(payload.paid_at),
    monto: payload.amount_cents / 100,
    ordenante: normalizarNombre(payload.payer_name ?? ""),
    referencia: payload.reference ?? null,
    banco: "bbva",
  };

  await registrarDeposito(mov);
  await marcarProcesado(payload.event_id, "pagalo");
  return "ok";
}

export interface PagaloDeposito {
  event_id: string;
  paid_at: string;
  amount_cents: number;
  payer_name?: string;
  reference?: string;
}
""")

# ── db ─────────────────────────────────────────────────────────────────────
w("src/db/client.ts", """
/** Cliente de Postgres. Postgres es SIEMPRE la fuente de verdad. */
export interface Db {
  query(sql: string, params?: unknown[]): Promise<Record<string, unknown>[]>;
}

export const db: Db = {
  async query(sql, params = []) {
    void sql; void params;
    throw new Error("conectar el pool real en producción");
  },
};
""")

w("src/db/depositos.ts", """
import type { MovimientoBancario } from "../types";
import { db } from "./client";

export async function registrarDeposito(mov: MovimientoBancario): Promise<void> {
  await db.query(
    "insert into depositos (id, fecha, monto, ordenante, referencia, banco) " +
    "values ($1,$2,$3,$4,$5,$6) on conflict (id) do nothing",
    [mov.id, mov.fecha, mov.monto, mov.ordenante, mov.referencia, mov.banco],
  );
}

export async function depositosSinConciliar(clienteId: string): Promise<MovimientoBancario[]> {
  const filas = await db.query(
    "select * from depositos where cliente_id = $1 and conciliado = false",
    [clienteId],
  );
  return filas as unknown as MovimientoBancario[];
}
""")

w("src/db/migrations/0007_eventos_procesados.sql", """
-- Guard de idempotencia para webhooks de pasarela.
-- Motivo: Pagalo MX reintenta y duplicaba depósitos en la cartera.
create table if not exists eventos_procesados (
  evento_id   text primary key,
  origen      text not null,
  procesado_en timestamptz not null default now()
);

create index if not exists idx_eventos_origen on eventos_procesados (origen);
""")

# ── reportes ───────────────────────────────────────────────────────────────
w("src/reportes/cartera.ts", """
import type { Conciliacion, FacturaAbierta } from "../types";

export interface LineaCartera {
  folio: string;
  cliente: string;
  saldo: number;
  diasVencido: number;
}

/** Reporte de cartera vencida. El Faro lo quiere los lunes 8am. */
export function carteraVencida(
  abiertas: FacturaAbierta[],
  conciliaciones: Conciliacion[],
  hoy = new Date(),
): LineaCartera[] {
  const pagadas = new Set(
    conciliaciones.filter((c) => c.estado === "automatica").map((c) => c.folio),
  );
  return abiertas
    .filter((f) => !pagadas.has(f.folio) && f.vencimiento < hoy)
    .map((f) => ({
      folio: f.folio,
      cliente: f.clienteNombre,
      saldo: f.saldo,
      diasVencido: Math.floor((hoy.getTime() - f.vencimiento.getTime()) / 86_400_000),
    }))
    .sort((a, b) => b.diasVencido - a.diasVencido);
}
""")

w("src/reportes/semanal.ts", """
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
""")

# ── clientes ───────────────────────────────────────────────────────────────
w("src/clientes/kaan-ha.ts", """
import { conciliar } from "../matcher/matcher";
import { detectar } from "../normalizadores";
import { resumenSemanal } from "../reportes/semanal";
import type { FacturaAbierta } from "../types";

/** Hotel de 42 habitaciones. ~200 depósitos al mes. Banco: Banorte. */
export async function procesarKaanHa(archivo: string, contenido: string, abiertas: FacturaAbierta[]) {
  const norm = detectar(archivo);
  if (!norm) throw new Error(`sin normalizador para ${archivo}`);

  const movimientos = norm.parse(contenido);
  const conciliaciones = conciliar(movimientos, abiertas);
  return { conciliaciones, resumen: resumenSemanal(conciliaciones) };
}
""")

w("src/clientes/el-faro.ts", """
import { conciliar } from "../matcher/matcher";
import { detectar } from "../normalizadores";
import { carteraVencida } from "../reportes/cartera";
import { resumenSemanal } from "../reportes/semanal";
import type { FacturaAbierta } from "../types";

/**
 * Distribuidora con 180 clientes a crédito, ~600 depósitos al mes.
 * Reusa el mismo motor que Kaan Ha: lo único distinto es el reporte
 * de cartera. Por eso salió en 3 semanas y no en 8.
 */
export async function procesarElFaro(archivo: string, contenido: string, abiertas: FacturaAbierta[]) {
  const norm = detectar(archivo);
  if (!norm) throw new Error(`sin normalizador para ${archivo}`);

  const movimientos = norm.parse(contenido);
  const conciliaciones = conciliar(movimientos, abiertas);
  return {
    conciliaciones,
    resumen: resumenSemanal(conciliaciones),
    cartera: carteraVencida(abiertas, conciliaciones),
  };
}
""")

w("src/index.ts", """
export { conciliar } from "./matcher/matcher";
export { score, explicar } from "./matcher/score";
export { detectar, NORMALIZADORES } from "./normalizadores";
export { manejarDeposito } from "./webhooks/pagalo";
export { carteraVencida } from "./reportes/cartera";
export { resumenSemanal } from "./reportes/semanal";
export { procesarKaanHa } from "./clientes/kaan-ha";
export { procesarElFaro } from "./clientes/el-faro";
export * from "./types";
""")

w("package.json", """
{
  "name": "motor-conciliacion",
  "version": "2.0.0",
  "description": "Motor de conciliación de depósitos sin referencia — Nodo Sur (repo fantasma para clase)",
  "type": "module",
  "main": "src/index.ts",
  "scripts": {
    "typecheck": "tsc --noEmit"
  },
  "devDependencies": {
    "typescript": "^5.6.0"
  }
}
""")

w("tsconfig.json", """
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "noEmit": true,
    "skipLibCheck": true
  },
  "include": ["src"]
}
""")

w(".gitignore", """
node_modules/
graft/
.graft/
grafo-out/
graphify-out/
""")

n = sum(len(files) for _, _, files in os.walk(ROOT))
print(f"demo-3-graft/ generado — {n} archivos")
print("  matcher/score.ts es el de mayor blast radius (lo importan 5 archivos)")
print("  webhooks/pagalo.ts conecta con las transcripciones de la demo 2")
