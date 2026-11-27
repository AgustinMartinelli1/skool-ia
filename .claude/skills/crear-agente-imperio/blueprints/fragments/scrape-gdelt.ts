/**
 * Fragment: buscar menciones de una marca / tema en GDELT DOC 2.0 API.
 *
 * FUENTE DE RESPALDO EN PRODUCCIÓN — SIN API KEY.
 *
 * LECCIÓN DEL ENSAYO — cuándo usar GDELT:
 *   Google News RSS BLOQUEA (503) las IPs de datacenter de Cloudflare, así que
 *   en producción no sirve. NewsAPI (con key) es la fuente confiable, pero si
 *   NO tienes key, GDELT es el respaldo gratuito: es una API abierta de noticias
 *   pensada para SERVIDORES, y SÍ responde desde el edge de Cloudflare.
 *   El precio: es LENTA y rate-limitea (429) las IPs compartidas de datacenter.
 *   Por eso le damos un timeout mayor y un reintento en 429/503.
 *
 * Docs: https://blog.gdeltproject.org/gdelt-doc-2-0-api-debuts/
 *
 * Funciona en Cloudflare Workers (fetch nativo + AbortSignal.timeout).
 *
 * Reusa el tipo `RssItem` de `scrape-rss.ts` para que TODOS los scrape-*
 * devuelvan la misma forma de item — no rompas ese import.
 */
import { type RssItem } from "./scrape-rss";

/** GDELT es lento; le damos bastante más margen que a las demás fuentes. */
const GDELT_TIMEOUT_MS = 28_000;
/** Espera entre el intento fallido (429/503) y el reintento. */
const GDELT_RETRY_DELAY_MS = 4_000;

/**
 * Busca menciones recientes de una marca / tema en GDELT.
 *
 * @param query      términos a buscar. Soporta '"Marca A" OR "Marca B"'.
 * @param hoursBack  ventana de recencia en horas (default 24). GDELT trabaja en
 *                   días, así que redondeamos hacia arriba.
 * @param maxItems   tope de artículos a traer (default 50).
 *
 * @example
 *   const items = await fetchGdelt({
 *     query: '"El Faro Café" OR "Cafe El Faro Cancun"',
 *     hoursBack: 24,
 *   });
 */
export async function fetchGdelt(opts: {
  query: string;
  hoursBack?: number;
  maxItems?: number;
}): Promise<RssItem[]> {
  const { query, hoursBack = 24, maxItems = 50 } = opts;

  // GDELT usa "timespan" en días (ej. "2d"); convertimos las horas.
  const dias = Math.max(1, Math.ceil(hoursBack / 24));
  const url =
    `https://api.gdeltproject.org/api/v2/doc/doc?query=${encodeURIComponent(query)}` +
    `&mode=ArtList&format=json&sort=DateDesc&maxrecords=${maxItems}&timespan=${dias}d`;

  // GDELT rate-limitea (429) las IPs compartidas de datacenter. Como el cron
  // corre ~1 vez al día casi nunca pasa, pero por si acaso reintentamos UNA vez.
  let resp: Response | null = null;
  for (let intento = 0; intento < 2; intento++) {
    resp = await fetch(url, {
      headers: { "User-Agent": "Mozilla/5.0 (Agent Brand Watcher)" },
      signal: AbortSignal.timeout(GDELT_TIMEOUT_MS),
    });
    if (resp.ok) break;
    // Solo reintentamos en el PRIMER intento y solo si fue rate-limit / temporal.
    if ((resp.status === 429 || resp.status === 503) && intento === 0) {
      await new Promise((r) => setTimeout(r, GDELT_RETRY_DELAY_MS));
      continue;
    }
    throw new Error(`GDELT fetch failed: HTTP ${resp.status}`);
  }
  if (!resp || !resp.ok) throw new Error("GDELT no respondió");

  // GDELT a veces responde texto vacío (o no-JSON) cuando no hay resultados:
  // parseo defensivo para no reventar el agente.
  const text = await resp.text();
  if (!text.trim()) return [];
  let data: unknown;
  try {
    data = JSON.parse(text);
  } catch {
    return []; // respuesta no-JSON (p.ej. aviso de "no results")
  }

  const articles =
    typeof data === "object" && data !== null && Array.isArray((data as { articles?: unknown }).articles)
      ? (data as { articles: unknown[] }).articles
      : [];

  const out: RssItem[] = [];
  for (const raw of articles) {
    if (typeof raw !== "object" || raw === null) continue;
    const a = raw as Record<string, unknown>;
    const link = typeof a.url === "string" ? a.url : "";
    if (!link) continue; // sin URL no podemos deduplicar ni linkear la mención
    out.push({
      title: typeof a.title === "string" ? a.title : "",
      link,
      // GDELT no manda resumen; dejamos el dominio como pista de la fuente.
      description: typeof a.domain === "string" ? `Fuente: ${a.domain}` : "",
      pubDate: gdeltDate(typeof a.seendate === "string" ? a.seendate : ""),
      // GDELT no da guid; usamos la URL como identificador único (dedupe).
      guid: link,
    });
  }
  return out;
}

/** Convierte la fecha GDELT "20260701T120000Z" a ISO parseable por Date.parse. */
function gdeltDate(s: string): string {
  const m = s.match(/^(\d{4})(\d{2})(\d{2})T(\d{2})(\d{2})(\d{2})Z$/);
  if (!m) return "";
  return `${m[1]}-${m[2]}-${m[3]}T${m[4]}:${m[5]}:${m[6]}Z`;
}
