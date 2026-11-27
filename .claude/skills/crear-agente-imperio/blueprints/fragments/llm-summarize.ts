/**
 * Fragment: pedirle a un LLM (vía OpenRouter por default) que resuma o
 * procese una lista de items.
 *
 * Usado típicamente después de scraping para destilar muchos items
 * en pocos puntos accionables.
 *
 * MOTOR DE IA — OpenRouter (default del método Imperio):
 *   - baseURL: https://openrouter.ai/api/v1
 *   - SDK: el mismo `openai` (OpenRouter es 100% compatible con la API de OpenAI)
 *   - Modelo: se controla con la variable LLM_MODEL en wrangler.jsonc
 *
 *   Cambiar de modelo = cambiar UNA palabra. Opciones recomendadas:
 *     "openai/gpt-4o-mini"          → barato, default seguro
 *     "anthropic/claude-haiku-4.5"  → excelente en español, barato
 *     "google/gemini-flash-1.5"     → el más barato, rapidísimo
 *
 *   Nota de costos: lo caro son los "Managed Agents" (corren en la infra del
 *   proveedor). Esto NO es eso — aquí solo hacemos una llamada por API que
 *   cuesta centavos. La API de Claude Haiku es baratísima.
 *
 * ALTERNATIVA — OpenAI directo:
 *   Si el alumno prefiere usar su cuenta de OpenAI, omitir `baseURL` y pasar
 *   su OPENAI_API_KEY. El resto del código es idéntico.
 */
import OpenAI from "openai";

/** baseURL por default del método: OpenRouter. */
export const OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1";

export type LLMSummaryInput = {
  items: Array<{ text: string; [key: string]: any }>;
  /** Instrucción específica de qué hacer con los items */
  instruction: string;
  /** Cuántos puntos sintetizar (default 3) */
  maxOutputs?: number;
  /** Llave de OpenRouter (o de OpenAI si usas el modo alternativo) */
  apiKey: string;
  /** Modelo a usar. Default OpenRouter: "openai/gpt-4o-mini" */
  model?: string;
  /**
   * baseURL del proveedor. Default OpenRouter.
   * Para OpenAI directo, pasar `undefined` (el SDK usa el default de OpenAI).
   */
  baseURL?: string;
};

export type LLMSummaryOutput = {
  summaries: string[];
  raw: string;
};

const DEFAULT_SYSTEM = `Eres un asistente que sintetiza información para audiencias hispanohablantes (LATAM).
Tu output es siempre en español neutro, claro, sin tecnicismos innecesarios.
Devuelves JSON estructurado.`;

export async function summarizeWithLLM(opts: LLMSummaryInput): Promise<LLMSummaryOutput> {
  const {
    items,
    instruction,
    maxOutputs = 3,
    apiKey,
    model = "openai/gpt-4o-mini",
    baseURL = OPENROUTER_BASE_URL,
  } = opts;

  const client = new OpenAI({
    apiKey,
    baseURL,
    // Cortamos si el modelo tarda demasiado: sin timeout un LLM lento cuelga el
    // Worker y revienta su límite de CPU. Si falla, el pipeline lo maneja y
    // reintenta en la próxima corrida sin perder items.
    timeout: 45_000,
    maxRetries: 1,
  });

  const compact = items.map((t, i) => `${i + 1}. ${t.text.slice(0, 280)}`).join("\n");

  const userMsg = `${instruction}

Items disponibles:
${compact}

Devuelve un JSON con esta forma exacta:
{
  "summaries": ["punto 1", "punto 2", ...]
}

Máximo ${maxOutputs} puntos. Sé conciso, accionable.`;

  const resp = await client.chat.completions.create({
    model,
    response_format: { type: "json_object" },
    // Acotamos el output: son pocos puntos, no necesitamos más. Un tope de
    // tokens evita respuestas gigantes que se tardan y truncan.
    max_tokens: 1000,
    messages: [
      { role: "system", content: DEFAULT_SYSTEM },
      { role: "user", content: userMsg },
    ],
  });

  const content = resp.choices[0]?.message?.content ?? "{}";

  let parsed: { summaries?: string[] };
  try {
    parsed = JSON.parse(content);
  } catch {
    return { summaries: [], raw: content };
  }

  return {
    summaries: parsed.summaries ?? [],
    raw: content,
  };
}
