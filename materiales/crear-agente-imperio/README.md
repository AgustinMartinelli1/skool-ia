# Skill "crear-agente-imperio" (Carlos Domínguez, Imperio Agéntico · La Forja)

Fuente: https://github.com/Carlos-Dominguez-faber/crear-agente-imperio (commit 2cfb41c, licencia MIT).
Copia usable en `.claude/skills/crear-agente-imperio/` (SKILL.md + blueprints + walkthroughs + reference).

**Qué hace:** le contás qué querés automatizar y Claude arma un agente que corre solo en **Cloudflare Workers**
(~5 USD/mes), con el "cerebro" en un modelo barato vía **OpenRouter** y avisos por Pushover o Slack.
Método de 3 fases: ENTRADA (scrapers: RSS, Google News, NewsAPI, GDELT, Twitter/Apify, sitio web) →
PROCESAMIENTO (LLM: clasificar, resumir) → SALIDA (Notion, Supabase, Pushover, Slack).

**Ejemplos:** vigilar menciones de una marca, resumen diario de una industria, clasificar leads,
alertas si un sitio se cae o cambia un precio, ideas de contenido diarias.

**Cuentas:** Cloudflare (Workers paid ~5 USD/mes), OpenRouter (pago por uso), opcionales NewsAPI, Apify, Notion, Pushover.

**Usarlo:** abrir Claude Code en esta carpeta (o instalarlo global con
`irm https://raw.githubusercontent.com/Carlos-Dominguez-faber/crear-agente-imperio/main/install.ps1 | iex`)
y escribir `/crear-agente` o "quiero un agente que...". Primera vez ~45 min; los siguientes ~15.
