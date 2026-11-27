/**
 * Fragment: buscar menciones de una marca / tema en NewsAPI (newsapi.org).
 *
 * ESTA ES LA FUENTE CONFIABLE EN PRODUCCIÓN (desde el edge de Cloudflare).
 *
 * LECCIÓN DEL ENSAYO — por qué NewsAPI y no solo Google News:
 *   Google News RSS funciona de maravilla en LOCAL (`wrangler dev`), pero
 *   BLOQUEA (503) las IPs de datacenter de Cloudflare. Al desplegar el cron,
 *   Google News deja de responder. NewsAPI, en cambio, te AUTENTICAS con una
 *   API key, así que no te bloquean por IP como a un scraper: responde igual
 *   desde tu Mac que desde el edge. Por eso, si tienes key, es la fuente que
 *   intentas PRIMERO en el patrón "Vigilante de menciones de marca".
 *
 * Requiere API key GRATIS de https://newsapi.org (free tier: 100 req/día).
 * NUNCA hardcodees la key: pásala por env / secret de Cloudflare.
 *
 * Funciona en Cloudflare Workers (fetch nativo + AbortSignal.timeout).
 *
 * Reusa el tipo `RssItem` de `scrape-rss.ts` para que TODOS los scrape-*
 * devuelvan la misma forma de item — no rompas ese import.
 */
import { type RssItem } from "./scrape-rss";

/** Timeout por defecto. Si NewsAPI tarda más, mejor abortar y probar respaldo. */
const NEWSAPI_TIMEOUT_MS = 12_000;

/**
 * Busca menciones recientes de una marca / tema en NewsAPI.
 *
 * @param query      términos a buscar. Soporta '"Marca A" OR "Marca B"'.
 * @param apiKey     tu API key de newsapi.org (léela de env, nunca la hardcodees).
 * @param maxItems   tope de artículos a traer (NewsAPI limita a 100 por página).
 * @param language   idioma ISO-639 (default "es" = español).
 *
 * @example
 *   const items = await fetchNewsApi({
 *     query: '"El Faro Café" OR "Cafe El Faro Cancun"',
 *     apiKey: env.NEWSAPI_KEY,
 *   });
 */
export async function fetchNewsApi(opts: {
  query: string;
  apiKey: string;
  maxItems?: number;
  language?: string;
}): Promise<RssItem[]> {
  const { query, apiKey, maxItems = 50, language = "es" } = opts;

  const url =
    `https://newsapi.org/v2/everything?q=${encodeURIComponent(query)}` +
    `&language=${language}&sortBy=publishedAt&pageSize=${Math.min(maxItems, 100)}`;

  const resp = await fetch(url, {
    // La key va en header (X-Api-Key), NO en la URL — así no se filtra en logs.
    headers: { "X-Api-Key": apiKey, "User-Agent": "Mozilla/5.0 (Agent Brand Watcher)" },
    signal: AbortSignal.timeout(NEWSAPI_TIMEOUT_MS),
  });
  if (!resp.ok) throw new Error(`NewsAPI fetch failed: HTTP ${resp.status}`);

  // Parseo defensivo: NewsAPI devuelve { status, totalResults, articles: [...] }.
  const data: unknown = await resp.json();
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
      // Recortamos la descripción para no inflar el prompt del LLM.
      description: (typeof a.description === "string" ? a.description : "").slice(0, 240),
      pubDate: typeof a.publishedAt === "string" ? a.publishedAt : "",
      // NewsAPI no da guid; usamos la URL como identificador único (dedupe).
      guid: link,
    });
  }
  return out;
}
