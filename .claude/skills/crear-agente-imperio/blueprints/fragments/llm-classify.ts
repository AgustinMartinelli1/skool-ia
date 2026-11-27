/**
 * Fragment: pedirle a un LLM (vía OpenRouter por default) que CLASIFIQUE
 * items por categoría y detecte SENTIMIENTO + relevancia.
 *
 * Es la pieza central del patrón "Vigilante de menciones de marca" y de
 * cualquier agente que necesite filtrar (importante vs ruido).
 *
 * MOTOR DE IA — OpenRouter (default del método Imperio):
 *   - baseURL: https://openrouter.ai/api/v1
 *   - SDK: el mismo `openai` (OpenRouter es compatible con la API de OpenAI)
 *   - Modelo: se controla con la variable LLM_MODEL en wrangler.jsonc.
 *     Para clasificar, "openai/gpt-4o-mini" o "anthropic/claude-haiku-4.5"
 *     son más que suficientes y baratísimos.
 *
 * ALTERNATIVA — OpenAI directo: omitir `baseURL` y pasar la OPENAI_API_KEY.
 *
 * ─────────────────────────────────────────────────────────────────────
 * TRES DECISIONES DE DISEÑO que aprendimos en producción (no las quites):
 *
 * 1) CLASIFICAMOS POR ÍNDICE, NO POR LINK/ID.
 *    Al modelo le mandamos la lista NUMERADA y le pedimos que devuelva el
 *    ÍNDICE (un número) de cada item, jamás el link ni un id largo. ¿Por qué?
 *    Los links de noticias/redes son larguísimos; pedirle al modelo que los
 *    repita infla el output, lo hace lento y — peor — trunca el JSON a la
 *    mitad. Cuando eso pasa, el parseo falla y TODO sale "neutral". Con un
 *    número, la respuesta es diminuta y robusta. Casamos por índice y, si el
 *    modelo se equivoca al numerar, caemos a un fallback por posición.
 *
 * 2) CLIENTE CON TIMEOUT Y RETRIES ACOTADOS.
 *    `timeout: 45s` y `maxRetries: 1` para que un modelo lento NO cuelgue el
 *    Worker (ni reviente sus límites de CPU). Si falla, el pipeline lo maneja
 *    y reintenta en la próxima corrida sin perder items. Además acotamos
 *    `max_tokens` y forzamos `response_format: json_object`.
 *
 * 3) PARSEO DEFENSIVO CON DEFAULTS SEGUROS.
 *    Los LLMs a veces devuelven JSON imperfecto (envuelto en ```json,
 *    con la llave equivocada, o un item roto). Nunca tronamos: rescatamos
 *    lo que se pueda y rellenamos lo que falte con valores neutros.
 * ─────────────────────────────────────────────────────────────────────
 */
import OpenAI from "openai";

/** baseURL por default del método: OpenRouter. */
export const OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1";

export type Sentiment = "positivo" | "neutro" | "negativo";

export type ClassifiedItem = {
  /** El texto original que se clasificó */
  text: string;
  /** Categoría asignada (de las que tú definas en `categories`) */
  category: string;
  /** Sentimiento detectado */
  sentiment: Sentiment;
  /** Relevancia 0-10 (qué tan importante es que lo veas) */
  relevance: number;
  /** Una frase corta de por qué */
  reason: string;
  /** Metadata extra que venía con el item (link, fecha, etc) */
  meta?: Record<string, any>;
};

export type LLMClassifyInput = {
  /** Items a clasificar. `text` es lo que la IA lee; el resto es metadata. */
  items: Array<{ text: string; [key: string]: any }>;
  /** Categorías posibles. Ej: ["queja", "elogio", "duda", "spam"] */
  categories: string[];
  /**
   * Contexto del negocio/marca para que la IA juzgue relevancia y sentimiento.
   * Ej: "Soy una cafetería de especialidad en Cancún llamada El Faro."
   */
  context: string;
  /** Llave de OpenRouter (o de OpenAI en modo alternativo) */
  apiKey: string;
  /** Modelo. Default OpenRouter: "openai/gpt-4o-mini" */
  model?: string;
  /** baseURL del proveedor. Default OpenRouter. Para OpenAI directo: undefined */
  baseURL?: string;
  /**
   * Tope de tokens de la respuesta. Súbelo si clasificas lotes grandes
   * (cada item ocupa ~40-60 tokens de salida). Default: 1500.
   */
  maxTokens?: number;
};

/** Lo que esperamos del modelo por cada item (antes de mapearlo a metadata). */
type RawClassification = {
  index: number; // índice 1-based del item en la lista que mandamos
  category: string;
  sentiment: Sentiment;
  relevance: number;
  reason: string;
};

export async function classifyWithLLM(opts: LLMClassifyInput): Promise<ClassifiedItem[]> {
  const {
    items,
    categories,
    context,
    apiKey,
    model = "openai/gpt-4o-mini",
    baseURL = OPENROUTER_BASE_URL,
    maxTokens = 1500,
  } = opts;

  if (items.length === 0) return [];

  // OpenRouter usa el MISMO SDK que OpenAI: solo cambia el baseURL.
  const client = new OpenAI({
    apiKey,
    baseURL,
    // Cortamos si el modelo tarda demasiado: evita colgar el Worker (y reventar
    // sus límites de CPU). Si falla, el pipeline lo maneja y reintenta la próxima
    // corrida sin perder items.
    timeout: 45_000,
    maxRetries: 1,
  });

  // Numeramos los items (1-based) y recortamos el texto para no gastar tokens
  // de más. El número es la LLAVE con la que después casamos la respuesta.
  const compact = items
    .map((it, i) => `${i + 1}. ${String(it.text).slice(0, 400)}`)
    .join("\n");

  const system = `Eres un analista que clasifica menciones y mensajes para un negocio.
Contexto del negocio: ${context}

Devuelves SIEMPRE JSON válido en español neutro. No inventas datos.`;

  const userMsg = `Clasifica cada item de la lista (identificado por su número).

Categorías permitidas: ${categories.join(", ")}.

Para cada item devuelve:
- "index": el NÚMERO del item (empezando en 1) — nunca repitas el texto ni un link
- "category": una de las categorías permitidas
- "sentiment": "positivo" | "neutro" | "negativo"
- "relevance": número entero 0-10 (qué tan importante es que el dueño lo vea)
- "reason": una frase corta explicando

Items:
${compact}

Devuelve un JSON con esta forma EXACTA:
{
  "results": [
    { "index": 1, "category": "...", "sentiment": "...", "relevance": 7, "reason": "..." }
  ]
}

Reglas:
- Devuelve una entrada por CADA item (usa su número en "index").
- NO repitas el texto ni el link, SOLO el número "index".`;

  const resp = await client.chat.completions.create({
    model,
    response_format: { type: "json_object" },
    max_tokens: maxTokens,
    messages: [
      { role: "system", content: system },
      { role: "user", content: userMsg },
    ],
  });

  const content = resp.choices[0]?.message?.content ?? "{}";
  const results = parseClassifications(content);

  // Casamos cada clasificación con su item por índice (1-based → posición).
  const byIndex = new Map<number, RawClassification>();
  for (const r of results) {
    if (r.index >= 1) byIndex.set(r.index, r);
  }

  // Recorremos los items de ENTRADA (no la respuesta): así garantizamos que
  // TODOS queden clasificados aunque el modelo se salte alguno. Fallback por
  // orden: si el modelo no numeró bien, usamos la posición.
  return items.map((original, idx) => {
    const r = byIndex.get(idx + 1) ?? results[idx];
    const { text, ...meta } = original;
    return {
      text: String(text),
      category: r?.category ?? "sin categoría",
      sentiment: normalizeSentiment(r?.sentiment),
      relevance: clampRelevance(r?.relevance),
      reason: r?.reason?.trim() || "",
      meta,
    };
  });
}

/**
 * Helper: deja pasar solo lo que vale la pena alertar.
 * Default: relevancia alta O sentimiento negativo.
 */
export function filterRelevant(
  items: ClassifiedItem[],
  opts: { minRelevance?: number; alertNegative?: boolean } = {},
): ClassifiedItem[] {
  const { minRelevance = 6, alertNegative = true } = opts;
  return items.filter(
    (it) => it.relevance >= minRelevance || (alertNegative && it.sentiment === "negativo"),
  );
}

// ─────────────────────────────────────────────────────────────────────
// Parseo DEFENSIVO: los LLMs a veces devuelven JSON imperfecto.
// Si algo falla, no tronamos — devolvemos lo que se pueda rescatar.
// ─────────────────────────────────────────────────────────────────────

function parseClassifications(content: string): RawClassification[] {
  let parsed: unknown;
  try {
    parsed = JSON.parse(content);
  } catch {
    // A veces el modelo envuelve el JSON en ```json ... ```; intentamos rescatar
    // el primer objeto/arreglo que encontremos.
    const fenced = content.match(/[\{\[][\s\S]*[\}\]]/);
    if (!fenced) return [];
    try {
      parsed = JSON.parse(fenced[0]);
    } catch {
      return [];
    }
  }

  // El JSON esperado es { "results": [...] }, pero aceptamos también un arreglo
  // pelón (por si el modelo se saltó la envoltura) y algunos alias comunes.
  const arr: unknown = Array.isArray(parsed)
    ? parsed
    : isRecord(parsed)
      ? parsed.results ?? parsed.items ?? parsed.menciones ?? []
      : [];

  const out: RawClassification[] = [];
  (Array.isArray(arr) ? arr : []).forEach((raw, idx) => {
    if (!isRecord(raw)) return;
    // "index" puede venir como número o string, o bajo un alias; si falta,
    // usamos la posición+1 para no perder el item.
    const iRaw = raw.index ?? raw.i ?? raw.indice ?? raw.idx;
    const iNum = typeof iRaw === "number" ? iRaw : Number(iRaw);
    out.push({
      index: Number.isFinite(iNum) ? Math.round(iNum) : idx + 1,
      category: typeof raw.category === "string" ? raw.category : "sin categoría",
      sentiment: normalizeSentiment(raw.sentiment),
      relevance: clampRelevance(raw.relevance),
      reason: typeof raw.reason === "string" ? raw.reason : "",
    });
  });
  return out;
}

// ─────────────────────────────────────────────────────────────────────
// Helpers internos
// ─────────────────────────────────────────────────────────────────────

function normalizeSentiment(v: unknown): Sentiment {
  const s = typeof v === "string" ? v.toLowerCase() : "";
  if (s.startsWith("pos")) return "positivo";
  if (s.startsWith("neg")) return "negativo";
  return "neutro";
}

/** Fuerza la relevancia a un entero 0-10 (0 si vino basura). */
function clampRelevance(v: unknown): number {
  const n = typeof v === "number" ? v : Number(v);
  if (!Number.isFinite(n)) return 0;
  return Math.max(0, Math.min(10, Math.round(n)));
}

function isRecord(v: unknown): v is Record<string, unknown> {
  return typeof v === "object" && v !== null;
}
