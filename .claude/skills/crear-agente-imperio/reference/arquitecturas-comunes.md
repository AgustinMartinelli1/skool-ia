# Arquitecturas comunes de agentes

> 7 patrones que cubren el 80% de los casos de uso. Cuando el alumno describe su idea, mapearla a uno de estos y proponerlo.
>
> **Nota sobre la IA:** donde los diagramas dicen "GPT-4o-mini", léelo como "el LLM vía OpenRouter" — el modelo es intercambiable con una sola variable (`LLM_MODEL`). `openai/gpt-4o-mini`, `anthropic/claude-haiku-4.5` o `google/gemini-flash-1.5` funcionan igual de bien para estos casos y cuestan centavos.
>
> Recuerda también los **2 tipos de disparador**: **cron** (agendado, se prende solo a una hora) y **webhook** (evento, reacciona cuando pasa algo). Cada patrón usa uno u otro.

---

## ⚠️ Elegir la fuente de datos: el límite del edge de Cloudflare

> **Léelo ANTES de proponer cualquier patrón que dependa de una fuente gratis (RSS, Google News, GDELT).** Es el aprendizaje más caro de un ensayo real y te ahorra que el alumno publique un agente que "funcionaba en la compu" y muere en producción.

**El problema en una frase**: en **local** casi cualquier scraping funciona; en **producción** el mismo código falla, porque no corre desde tu casa — corre desde el edge de Cloudflare.

**Por qué pasa**:

- Cuando pruebas con `npx wrangler dev`, el `fetch` sale **desde tu propia IP residencial**. Google, GDELT y compañía te ven como una persona normal y te contestan bien. Todo parece perfecto.
- Cuando publicas (`wrangler deploy`), el agente corre en el **edge de Cloudflare**: cientos de miles de Workers comparten un puñado de **IPs de datacenter**. Muchas fuentes gratis bloquean o estrangulan ese tráfico porque no distinguen tu agente del de todos los demás.

**Lo que vimos fallar en el ensayo (en prod, no en local)**:

| Fuente gratis | Qué pasa desde el edge de Cloudflare |
|---|---|
| **Google News RSS** | Devuelve **503 Service Unavailable** — bloquea la IP de datacenter |
| **GDELT** (API de noticias global) | **429 Too Many Requests** o timeout — rate-limit agresivo por IP compartida |

> No es un bug en tu código ni en el fragment: es que **una IP compartida sin autenticar es ciudadano de segunda** para esas fuentes. Puede funcionar un día y romperse al siguiente, sin que tú cambiaras nada.

**La regla de oro**:

> Para un **cron/agente en producción confiable**, usa una fuente con **API KEY**.
> La llave te **autentica** (la fuente sabe quién eres, no te confunde con el tráfico anónimo del datacenter) y por eso **no te bloquea por IP**.

Opciones con API key, ordenadas de más fácil/gratis a más robusta:

- **NewsAPI** — plan free de **100 requests/día**, suficiente para un cron diario. La más simple para empezar en prod.
- **Bing News API** (Azure) — más cuota, requiere cuenta de Azure.
- **Apify** — actores de scraping mantenidos; ya lo usan otros patrones (Twitter, LinkedIn). Es de pago pero muy robusto.

**Fuentes gratis (RSS / Google News / GDELT)** → perfectas para **probar en local** con `wrangler dev` y para enseñar el concepto sin gastar. **NO** las dejes como fuente única de un agente que va a producción.

**Fragments que trae el skill para esto**:

- `scrape-google-news.ts` — Google News RSS, **gratis, solo para pruebas locales**.
- `scrape-newsapi.ts` — NewsAPI con API key, la **fuente recomendada para producción**.
- `scrape-gdelt.ts` — GDELT como respaldo/alternativa (mismo cuidado que Google News: gratis pero frágil en el edge).

Los tres devuelven la misma forma de datos (`RssItem[]`: `title`, `link`, `description`, `pubDate`, `guid`), así que **el resto del agente no cambia** — puedes intercambiar la fuente sin tocar la clasificación, la memoria ni las notificaciones.

**Regla práctica al diseñar con el alumno**:

1. Prototipa y prueba con la fuente gratis en `wrangler dev` (rápido, sin cuentas).
2. Antes de `wrangler deploy`, si el agente **depende** de esa fuente, cámbiala por una con API key (empieza por NewsAPI free).
3. Recuérdale: "en tu compu jala, pero en internet te bloquean — por eso pedimos la llave".

---

## Patrón 1 — Trend Watcher (vigilante de tendencias)

**Cuando**: el alumno quiere saber qué está pasando en su nicho/industria sin tener que estar pegado a redes.

**Ejemplos de cómo se ven**:
- *"Cada mañana, qué se está moviendo en IA"*
- *"Qué tendencias hay esta semana en mi industria"*
- *"Qué temas están agarrando velocidad en Twitter"*

**Stack**:

```
┌────────────────────────────────────────┐
│  Cron diario (8am)                     │
│    ↓                                   │
│  Scrape Twitter (Apify)                │
│    ↓                                   │
│  GPT-4o-mini clusterea por tema        │
│    ↓                                   │
│  Genera N ideas accionables            │
│    ↓                                   │
│  Notion DB (1 página por día)          │
│    ↓                                   │
│  Pushover a iPhone                     │
└────────────────────────────────────────┘
```

**Fragments usados**: `scrape-twitter`, `llm-summarize`, `save-notion`, `notify-pushover`

**Costo estimado**: ~$5/mes (Apify) + ~$2/mes (OpenAI)

---

## Patrón 2 — Daily News Brief (resumen diario de noticias)

**Cuando**: el alumno quiere un resumen de noticias específicas sin leer 20 fuentes.

**Ejemplos**:
- *"Resumen de las noticias importantes de IA de hoy"*
- *"Qué pasó en cripto ayer"*
- *"Novedades de marketing digital esta semana"*

**Stack**:

```
┌────────────────────────────────────────┐
│  Cron diario (8am)                     │
│    ↓                                   │
│  Fetch RSS feeds (Anthropic, OpenAI,   │
│  TechCrunch, The Verge, etc — gratis)  │
│    ↓                                   │
│  GPT-4o-mini sintetiza top 5           │
│    ↓                                   │
│  Email + Notion (opcional)             │
│    ↓                                   │
│  Pushover                              │
└────────────────────────────────────────┘
```

**Fragments usados**: `scrape-rss` (gratis), `llm-summarize`, `save-notion`, `notify-pushover`

**Costo estimado**: ~$2/mes (solo OpenAI). RSS es gratis.

---

## Patrón 3 — Site Monitor (vigilante de sitio web)

**Cuando**: el alumno quiere saber si su sitio/SaaS/landing está vivo (o si un sitio externo cambió algo importante).

**Ejemplos**:
- *"Avísame si mi sitio se cae"*
- *"Avísame si cambia el precio de un producto en Amazon"*
- *"Avísame cuando aparezca el cupo de un curso que quiero"*

**Stack**:

```
┌────────────────────────────────────────┐
│  Cron cada hora                        │
│    ↓                                   │
│  fetch(URL) → checa status + content   │
│    ↓                                   │
│  Compara contra estado anterior        │
│  (guardado en Durable Object state)    │
│    ↓                                   │
│  Si hay cambio → Pushover urgente      │
│  Si no → no hace nada                  │
└────────────────────────────────────────┘
```

**Fragments usados**: `scrape-website`, `notify-pushover` (priority=2 para emergency)

**Costo estimado**: $0 — no usa LLM ni Apify.

---

## Patrón 4 — Lead Hunter (buscador de oportunidades)

**Cuando**: el alumno quiere encontrar clientes potenciales automáticamente.

**Ejemplos**:
- *"Encuéntrame founders en LinkedIn que estén contratando freelancers"*
- *"Empresas en LATAM que mencionaron 'necesito un agente IA'"*
- *"Anuncios de Meta Ads de mi competencia"*

**Stack**:

```
┌────────────────────────────────────────┐
│  Cron diario (10am)                    │
│    ↓                                   │
│  Apify (LinkedIn / X / Google Maps)    │
│  con keywords específicos              │
│    ↓                                   │
│  GPT-4o-mini califica cada lead (1-10) │
│    ↓                                   │
│  Filtra > 7/10                         │
│    ↓                                   │
│  Notion DB de CRM                      │
│    ↓                                   │
│  Pushover con top 3                    │
└────────────────────────────────────────┘
```

**Fragments usados**: `scrape-twitter`/`scrape-linkedin`, `llm-summarize` (con prompt de calificación), `save-notion`, `notify-pushover`

**Costo estimado**: ~$5-15/mes según volumen.

---

## Patrón 5 — Content Idea Generator (generador de ideas de contenido)

**Cuando**: el alumno hace contenido y necesita ideas frescas todos los días.

**Ejemplos**:
- *"Ideas de video para mi canal de YouTube de [nicho]"*
- *"Threads de Twitter para mi cuenta"*
- *"Hooks para posts de LinkedIn"*

**Stack**:

```
┌────────────────────────────────────────┐
│  Cron diario (8am)                     │
│    ↓                                   │
│  Scrape de cuentas referentes          │
│  del nicho del alumno                  │
│    ↓                                   │
│  GPT-4o-mini detecta tendencias        │
│  + genera ideas en TU estilo           │
│  (few-shot con scripts pasados)        │
│    ↓                                   │
│  Notion DB Ideas                       │
│    ↓                                   │
│  Pushover                              │
└────────────────────────────────────────┘
```

**Fragments usados**: `scrape-twitter`, `llm-summarize` (con system prompt customizado de voz), `save-notion`, `notify-pushover`

**Costo estimado**: ~$5/mes.

**Nota**: este es un patrón clásico de "agente de contenido" — funciona muy bien para creadores que publican a diario.

---

## Patrón 6 — Inbox Triage (clasificador de email)

**Cuando**: el alumno recibe muchos emails y quiere saber cuáles son importantes sin abrir todos.

**Ejemplos**:
- *"Clasifica mis emails entrantes: urgente / lead / newsletter / spam"*
- *"Avísame solo si un email es de un cliente real"*

**Stack**:

```
┌────────────────────────────────────────┐
│  Gmail webhook (push notification)     │
│  → Cloudflare Worker                   │
│    ↓                                   │
│  Lee el email entrante                 │
│    ↓                                   │
│  GPT-4o-mini lo clasifica              │
│    ↓                                   │
│  Si "urgente" o "lead" → Pushover      │
│  Si "spam" → archiva                   │
│  Si "newsletter" → DB Notion           │
└────────────────────────────────────────┘
```

**Fragments usados**: `llm-summarize` (con prompt de clasificación), `notify-pushover`

**Costo estimado**: ~$3-8/mes según volumen de emails.

**Complejidad**: ⚠️ MÁS COMPLEJO — requiere setup de Gmail webhook (Google Cloud Console). Solo recomendar a alumnos que ya tengan experiencia.

---

## Patrón 7 — Vigilante de menciones de marca (brand monitor)

**Cuando**: el alumno tiene un negocio/marca y quiere enterarse cuando alguien la menciona — sobre todo si es algo negativo — sin tener que andar buscando a mano todos los días. Es el patrón estrella para emprendedores LATAM.

**Ejemplos**:
- *"Avísame si alguien habla de mi cafetería en las noticias o blogs"*
- *"Quiero saber cuando mencionen mi marca, y especialmente si es una queja"*
- *"Monitorea mi nombre y el de mi competencia"*

**Stack**:

```
┌──────────────────────────────────────────────────┐
│  ENTRADA — Cron diario (8am)                      │
│    ↓                                              │
│  Fuente de noticias — busca:                      │
│    "Mi Marca" OR "Mi Producto"                    │
│                                                   │
│  • PROD:  NewsAPI (API key, free 100/día)         │
│           → no te bloquea por IP del edge         │
│  • LOCAL: Google News RSS (gratis, solo pruebas)  │
│    ↓                                              │
│  PROCESAMIENTO — el agente piensa:                │
│  1. Filtra lo que YA vio antes                    │
│     (memoria en Durable Object — sin duplicados)  │
│    ↓                                              │
│  2. LLM (OpenRouter) clasifica cada mención:      │
│     • categoría (queja / elogio / duda / noticia) │
│     • sentimiento (positivo / neutro / negativo)  │
│     • relevancia (0-10)                           │
│    ↓                                              │
│  3. Filtra: deja pasar solo lo relevante (>=6)    │
│     O lo negativo (urgente atender)               │
│    ↓                                              │
│  SALIDA:                                          │
│  • Guarda histórico en Supabase (o Notion)        │
│  • Alerta SOLO lo relevante/negativo:             │
│      Pushover (push) o Slack al equipo            │
│  • Lo neutro/irrelevante NO te molesta            │
└──────────────────────────────────────────────────┘
```

**Fragments usados**: `scrape-newsapi` (**producción**, API key) o `scrape-google-news` (**solo pruebas locales**, gratis), `llm-classify` (categoría + sentimiento + relevancia), `save-supabase` o `save-notion`, `notify-pushover` o `notify-slack`.

> ⚠️ **Fuente de datos** (ver la sección "Elegir la fuente de datos" arriba): prueba con Google News RSS en `wrangler dev`, pero para el cron en producción cambia a **NewsAPI** (API key). Desde el edge de Cloudflare, Google News devuelve 503 por IP de datacenter compartida. Los dos fragments devuelven `RssItem[]`, así que solo cambias la línea de la fuente — el resto del agente queda igual.

**Memoria (Durable Object)**: guarda los `guid`/links de las menciones ya vistas para no avisarte dos veces de lo mismo. Supabase guarda el histórico de largo plazo (consultable, para dashboards).

**Costo estimado**: ~$1-3/mes — NewsAPI tiene plan free (100 requests/día, suficiente para un cron diario); solo pagas las llamadas baratas de clasificación al LLM.

**Por qué es buen primer agente "de negocio"**: enseña los 3 conceptos clave (memoria, clasificación, filtro de relevancia), da un resultado tangible que cualquier dueño de negocio entiende ("me avisa solo cuando vale la pena"), y de paso enseña la lección de oro de producción: **la fuente gratis jala en tu compu pero te bloquea en internet — por eso en prod usas una con API key**.

---

## ¿Cómo escoger patrón?

Mapear preguntas → patrones:

| Lo que dice el alumno | Patrón recomendado |
|---|---|
| "Quiero saber qué pasa en [nicho]" | 1 (Trend Watcher) |
| "Resumen de noticias de [tema]" | 2 (Daily News Brief) |
| "Avísame si X cambia / se cae" | 3 (Site Monitor) |
| "Buscame clientes / leads" | 4 (Lead Hunter) |
| "Ideas para mi contenido" | 5 (Content Idea Generator) |
| "Clasifica mis emails" | 6 (Inbox Triage) ⚠️ avanzado |
| "Avísame si hablan de mi marca / negocio" | 7 (Vigilante de menciones de marca) |

**Si el caso no calza con ninguno**, hacer entrevista de Fase 1 más larga y diseñar custom.

---

## Costos relativos

```
Más barato $:    Site Monitor (Patrón 3) — solo fetch HTTP, sin LLM
Barato:          Daily News Brief (Patrón 2) — RSS gratis, solo LLM
                 Vigilante de marca (Patrón 7) — NewsAPI free en prod, solo LLM
Medio:           Trend Watcher / Content Idea (Patrones 1, 5) — Apify + LLM
Más caro $$$:    Lead Hunter (Patrón 4) — scraping intensivo en LinkedIn
```

(El LLM va vía OpenRouter, modelo barato a elección — `LLM_MODEL`.)

Todos siguen estando en rangos accesibles para personal use ($2-15/mes).
