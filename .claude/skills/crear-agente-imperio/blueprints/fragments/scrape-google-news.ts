/**
 * Fragment: buscar menciones de una marca / tema en Google News (vía su RSS).
 *
 * GRATIS — Google News expone un feed RSS por búsqueda, sin API key ni Apify.
 *
 * ╔══════════════════════════════════════════════════════════════════════════╗
 * ║  ⚠️  ADVERTENCIA DE PRODUCCIÓN — LEE ESTO ANTES DE DEPENDER DE ESTA FUENTE ║
 * ╠══════════════════════════════════════════════════════════════════════════╣
 * ║  Google News RSS funciona PERFECTO en LOCAL (`wrangler dev`, tu Mac),      ║
 * ║  pero BLOQUEA (503) las IPs de datacenter de Cloudflare. Cuando despliegas ║
 * ║  el cron al edge, esta fuente DEJA DE RESPONDER — devuelve 503 y ya.        ║
 * ║                                                                            ║
 * ║  En PRODUCCIÓN usa como fuente principal:                                  ║
 * ║    1) NewsAPI (con API key) → `scrape-newsapi.ts`  ← CONFIABLE desde edge  ║
 * ║    2) GDELT (sin key, lento) → `scrape-gdelt.ts`   ← respaldo gratuito     ║
 * ║                                                                            ║
 * ║  Deja Google News como fuente para LOCAL / desarrollo, o como último       ║
 * ║  intento. Por eso le agregamos AbortSignal.timeout: si da 503/se cuelga,   ║
 * ║  abortamos rápido y pasamos a la siguiente fuente sin colgar al agente.    ║
 * ╚══════════════════════════════════════════════════════════════════════════╝
 *
 * Funciona en Cloudflare Workers (fetch nativo).
 *
 * Reusa el parser de `scrape-rss.ts`, así que ese fragment debe estar presente.
 */
import { fetchRssFeed, type RssItem } from "./scrape-rss";

/** Timeout de Google News. Si tarda más (o da 503 en prod), pasamos a otra fuente. */
const GOOGLE_NEWS_TIMEOUT_MS = 12_000;

/**
 * Construye la URL de búsqueda de Google News para una query.
 *
 * @param query    términos a buscar. Ej: '"Imperio Digital" OR "Imperio Agéntico"'
 * @param lang     idioma (default "es-419" = español LATAM)
 * @param country  país (default "MX")
 */
export function googleNewsRssUrl(opts: {
  query: string;
  lang?: string;
  country?: string;
}): string {
  const { query, lang = "es-419", country = "MX" } = opts;
  const q = encodeURIComponent(query);
  // ceid combina país:idioma — formato que Google News espera
  const ceid = `${country}:${lang.split("-")[0]}`;
  return `https://news.google.com/rss/search?q=${q}&hl=${lang}&gl=${country}&ceid=${encodeURIComponent(
    ceid,
  )}`;
}

/**
 * Busca menciones recientes de una marca / tema en Google News.
 *
 * @example
 *   const items = await searchBrandMentions({
 *     query: '"El Faro Café" OR "Cafe El Faro Cancun"',
 *     hoursBack: 24,
 *   });
 */
export async function searchBrandMentions(opts: {
  query: string;
  hoursBack?: number;
  maxItems?: number;
  lang?: string;
  country?: string;
}): Promise<RssItem[]> {
  const { query, hoursBack = 24, maxItems = 50, lang, country } = opts;
  const url = googleNewsRssUrl({ query, lang, country });
  // timeoutMs: si Google News se cuelga o da 503 (típico en el edge),
  // abortamos y el orquestador puede pasar a NewsAPI / GDELT.
  return fetchRssFeed({ url, hoursBack, maxItems, timeoutMs: GOOGLE_NEWS_TIMEOUT_MS });
}
