/**
 * Base para cualquier agente de Cloudflare Agents.
 *
 * Este archivo es plantilla — el skill genera versiones customizadas
 * para cada alumno con su lógica específica de pipeline.
 *
 * Lo que ya está armado:
 *  - Clase Agent extendida (Durable Object stateful)
 *  - Estado persistente con coberturas previas
 *  - Endpoint /run para trigger manual
 *  - Endpoint /state para inspeccionar estado
 *  - Scheduled handler para cron diario
 *  - Pipeline stub que el skill llena según las respuestas del alumno
 */
import { Agent, getAgentByName } from "agents";

// ====================================================================
// `Env` describe TODO lo que el agente necesita del entorno:
// el binding del Durable Object, las vars públicas y los secrets.
//
// IMPORTANTE (SDK agents@0.17): NO declares un `type Env = { ... }` suelto.
// Cloudflare genera automáticamente (con `wrangler types`) el tipo
// `Cloudflare.Env` a partir de wrangler.jsonc: ya incluye el binding del
// Durable Object (MiAgente) y las vars no-secretas (LLM_MODEL, etc.). Si
// vuelves a declarar esas mismas cosas a mano, chocas con los tipos
// generados (da errores de tipo). Por eso NO se redeclaran aquí.
//
// Lo que SÍ declaramos son los SECRETS, porque no aparecen en
// wrangler.jsonc (se suben con `wrangler secret put` o van en .dev.vars).
// Los "fusionamos" dentro de `Cloudflare.Env` con `declare global`, y así
// quedan visibles en todo el proyecto vía el tipo global `Env`.
// ====================================================================
declare global {
  namespace Cloudflare {
    interface Env {
      // Llaves secretas (se suben con `wrangler secret put`):
      // Llave de OpenRouter (default del método). Si usas OpenAI directo,
      // el skill la renombra a OPENAI_API_KEY y omite el baseURL en los fragments.
      OPENROUTER_API_KEY: string;
      // <SKILL_INSERT_SECRETS> — el skill agrega aquí: APIFY_TOKEN, NOTION_TOKEN,
      //   SUPABASE_URL, SUPABASE_SERVICE_KEY, PUSHOVER_*, SLACK_WEBHOOK_URL, etc.
    }
  }
}

// `Env` (el tipo que usamos en el código) = todo lo generado por Cloudflare
// (DO binding MiAgente + vars como LLM_MODEL) MÁS los secrets que acabamos de
// declarar arriba. Corre `wrangler types` para (re)generar el tipo global.
export type Env = Cloudflare.Env;

// ====================================================================
// Estado que el agente recuerda entre ejecuciones.
// Persiste en el SQLite del Durable Object.
// ====================================================================
type AgentState = {
  lastRunAt: string | null;
  totalRunsCompleted: number;
  recentRuns: Array<{
    runAt: string;
    durationMs: number;
    ok: boolean;
    error?: string;
    // <SKILL_INSERT_STATE_FIELDS> — el skill agrega aquí más métricas
  }>;
  /**
   * IDs de items YA procesados/vistos — para NO repetir trabajo ni avisos.
   * El skill lo renombra según el agente (ej. notifiedGuids, coveredTopics).
   * Tope de historial: MAX_SEEN_HISTORY.
   */
  seenIds: string[];
  // <SKILL_INSERT_HISTORY> — ej. lastMentions/lastItems para inspeccionar en /state
};

const INITIAL_STATE: AgentState = {
  lastRunAt: null,
  totalRunsCompleted: 0,
  recentRuns: [],
  seenIds: [],
};

// Cuántos IDs de historial guardamos para el dedup (tope).
const MAX_SEEN_HISTORY = 200;

// Cuántos items NUEVOS procesamos por corrida (tope). Acota el tiempo de
// respuesta y el costo del LLM; lo que sobre se atiende en la próxima corrida
// (el cron es diario). Si tu agente clasifica/genera con IA, respeta este tope.
const MAX_TO_CLASSIFY = 12;

// ====================================================================
// La clase principal del agente.
// El nombre `MiAgente` se reemplaza por el nombre que el alumno escoja.
// ====================================================================
export class MiAgente extends Agent<Env, AgentState> {
  initialState = INITIAL_STATE;

  // Endpoint HTTP (curl puede llamarlo)
  async onRequest(req: Request): Promise<Response> {
    const url = new URL(req.url);

    // Trigger manual del pipeline
    if (url.pathname === "/run" && req.method === "POST") {
      const result = await this.runPipeline();
      return Response.json(result);
    }

    // Ver el estado actual del agente
    if (url.pathname === "/state") {
      return Response.json(this.state);
    }

    // Health check
    return new Response("ok — agente vivo 🤖", { status: 200 });
  }

  /**
   * El pipeline principal del agente.
   * Aquí es donde el skill insertará la lógica específica del alumno.
   */
  async runPipeline(): Promise<{
    ok: boolean;
    durationMs: number;
    error?: string;
    // <SKILL_INSERT_RESULT_FIELDS>
  }> {
    const t0 = Date.now();
    const runRecord: AgentState["recentRuns"][number] = {
      runAt: new Date().toISOString(),
      durationMs: 0,
      ok: false,
    };

    // IDs de los items nuevos que se ATENDIERON en esta corrida. Se marcan como
    // "vistos" AL FINAL, y solo si el run terminó bien (ver más abajo).
    let fresh: string[] = [];

    try {
      // ====================================================
      // PASO 1: Conseguir información
      // <SKILL_INSERT_STEP_1> — scrape de Twitter / RSS / web / etc
      // ====================================================

      // ====================================================
      // PASO 2 (dedup): quitar lo que YA vimos y acotar el lote.
      // El skill llena la obtención de `items` con IDs estables en el PASO 1.
      // <SKILL_INSERT_DEDUP> — algo como:
      //   const seen = new Set(this.state.seenIds);
      //   const nuevos = items.filter((it) => !seen.has(it.id));
      //   const toProcess = nuevos.slice(0, MAX_TO_CLASSIFY); // acota costo/tiempo
      //   fresh = toProcess.map((it) => it.id);
      // Los que sobren del tope NO se marcan como vistos: caen en la próxima corrida.
      // ====================================================

      // ====================================================
      // PASO 3: Procesar con IA
      // <SKILL_INSERT_STEP_2> — call a OpenAI para resumir/clasificar/generar
      //   (idealmente SOLO sobre `toProcess`, para respetar MAX_TO_CLASSIFY)
      // ====================================================

      // ====================================================
      // PASO 4: Guardar resultado
      // <SKILL_INSERT_STEP_3> — save a Notion / Sheets / etc
      // ====================================================

      // ====================================================
      // PASO 5: Notificar
      // <SKILL_INSERT_STEP_4> — push notification al alumno
      // ====================================================

      runRecord.ok = true;
    } catch (err) {
      runRecord.error = err instanceof Error ? err.message : String(err);
      runRecord.ok = false;
    } finally {
      runRecord.durationMs = Date.now() - t0;
    }

    // Actualizar estado (persistente en el SQLite del DO).
    // BUENA PRÁCTICA (no perder datos ante fallo): solo marcamos los items nuevos
    // como "vistos" si el run terminó BIEN. Si algo falló (la IA no respondió, la
    // red se cayó, etc.), NO los marcamos: así se reintentan en la próxima corrida
    // y no perdemos trabajo por un error temporal.
    const newlySeen = runRecord.ok ? fresh : [];
    const mergedSeen = [...newlySeen, ...this.state.seenIds].slice(0, MAX_SEEN_HISTORY);
    this.setState({
      ...this.state,
      lastRunAt: runRecord.runAt,
      totalRunsCompleted: this.state.totalRunsCompleted + (runRecord.ok ? 1 : 0),
      recentRuns: [runRecord, ...this.state.recentRuns].slice(0, 30),
      seenIds: mergedSeen,
    });

    return {
      ok: runRecord.ok,
      durationMs: runRecord.durationMs,
      ...(runRecord.error && { error: runRecord.error }),
    };
  }
}

// ====================================================================
// El "worker" raíz que Cloudflare ejecuta.
// Solo enruta peticiones al Durable Object del agente.
// ====================================================================
export default {
  // Llamadas HTTP normales (curl, browser, etc)
  async fetch(req: Request, env: Env): Promise<Response> {
    const agent = await getAgentByName(env.MiAgente, "default");
    return agent.fetch(req);
  },

  // Cron diario — definido en wrangler.jsonc en `triggers.crons`
  async scheduled(_event: ScheduledEvent, env: Env, ctx: ExecutionContext): Promise<void> {
    const agent = await getAgentByName(env.MiAgente, "default");
    const internalReq = new Request("https://agent.internal/run", { method: "POST" });
    ctx.waitUntil(agent.fetch(internalReq).then((r) => r.text()));
  },
};
