/**
 * Fragment: guardar filas en una tabla de Supabase (Postgres).
 *
 * OPCIÓN del stack de Imperio — alternativa a Notion cuando el alumno quiere
 * una base de datos REAL (consultable, escalable, dashboards, RLS, etc).
 * Funciona igual con Supabase cloud o Supabase self-hosted.
 *
 * Usa la REST API (PostgREST) con fetch directo — único approach que
 * funciona limpio en Cloudflare Workers (sin el SDK de Node).
 *
 * Setup (1 vez):
 *   - SUPABASE_URL          → ej. https://xxxx.supabase.co  (o tu dominio self-hosted)
 *   - SUPABASE_SERVICE_KEY  → la "service_role key" (NO la anon, porque el
 *                             agente escribe del lado servidor sin usuario logueado)
 *
 *   ⚠️ La service_role key salta RLS. Guárdala SIEMPRE como secret de Cloudflare,
 *   nunca en el código ni en `vars` públicas.
 */

export type SupabaseInsertResult<T = Record<string, any>> = {
  ok: boolean;
  rows?: T[];
  error?: string;
};

/**
 * Inserta uno o varios registros en una tabla de Supabase.
 *
 * @example
 *   await insertIntoSupabase({
 *     supabaseUrl: env.SUPABASE_URL,
 *     serviceKey: env.SUPABASE_SERVICE_KEY,
 *     table: "menciones",
 *     rows: [{ texto: "...", sentimiento: "negativo", relevancia: 8 }],
 *   });
 */
export async function insertIntoSupabase<T = Record<string, any>>(opts: {
  supabaseUrl: string;
  serviceKey: string;
  table: string;
  rows: Record<string, any> | Array<Record<string, any>>;
  /** Si true, devuelve las filas insertadas (Prefer: return=representation) */
  returnRows?: boolean;
}): Promise<SupabaseInsertResult<T>> {
  const { supabaseUrl, serviceKey, table, rows, returnRows = true } = opts;

  if (!supabaseUrl || !serviceKey) {
    return { ok: false, error: "Config de Supabase incompleta (URL o service key)" };
  }

  const base = supabaseUrl.replace(/\/+$/, "");
  const endpoint = `${base}/rest/v1/${encodeURIComponent(table)}`;
  const body = Array.isArray(rows) ? rows : [rows];

  try {
    const resp = await fetch(endpoint, {
      method: "POST",
      headers: {
        apikey: serviceKey,
        Authorization: `Bearer ${serviceKey}`,
        "Content-Type": "application/json",
        Prefer: returnRows ? "return=representation" : "return=minimal",
      },
      body: JSON.stringify(body),
    });

    if (!resp.ok) {
      const errText = await resp.text();
      return { ok: false, error: `Supabase ${resp.status}: ${errText.slice(0, 300)}` };
    }

    const data = returnRows ? ((await resp.json()) as T[]) : undefined;
    return { ok: true, rows: data };
  } catch (err) {
    return { ok: false, error: err instanceof Error ? err.message : String(err) };
  }
}

/**
 * Helper: revisa si un identificador (ej. URL de una mención, o un id externo)
 * ya existe en la tabla — para no guardar duplicados.
 *
 * Útil junto con el Durable Object: el DO recuerda lo de hoy, Supabase es el
 * archivo histórico de largo plazo.
 */
export async function existsInSupabase(opts: {
  supabaseUrl: string;
  serviceKey: string;
  table: string;
  column: string;
  value: string;
}): Promise<boolean> {
  const { supabaseUrl, serviceKey, table, column, value } = opts;
  const base = supabaseUrl.replace(/\/+$/, "");
  const endpoint =
    `${base}/rest/v1/${encodeURIComponent(table)}` +
    `?${encodeURIComponent(column)}=eq.${encodeURIComponent(value)}&select=${encodeURIComponent(column)}&limit=1`;

  const resp = await fetch(endpoint, {
    headers: {
      apikey: serviceKey,
      Authorization: `Bearer ${serviceKey}`,
    },
  });

  if (!resp.ok) return false;
  const data = (await resp.json()) as unknown[];
  return Array.isArray(data) && data.length > 0;
}
