# Walkthrough 99 — Errores comunes y soluciones

> Cuando el alumno se atora en cualquier fase, buscar aquí el error.

---

## El loop honesto: cómo se arregla CUALQUIER error de producción

Antes de buscar errores específicos abajo, este es el método universal del enfoque de La Forja. Enséñaselo al alumno y aplícalo tú siempre:

```
Cuando algo falla (en local o en producción), NO adivines. Haz esto:

1. CONSIGUE EL ERROR CRUDO — completo, tal cual, sin resumir ni recortar.
   El error largo y feo es justo lo que sirve.

   ¿Dónde ver el error real?
   • En local: en la terminal donde corre `npx wrangler dev` (ahí salen
     los logs en vivo).
   • En producción: deja corriendo en una terminal:

         npx wrangler tail

     Eso te muestra TODO lo que tu agente hace en vivo. Dispara el agente
     otra vez y mira qué error aparece.
   • Si es algo del navegador (un dashboard, una página): abre DevTools
     (clic derecho → "Inspeccionar" → pestaña "Console") y copia lo que
     salga en rojo.

2. PÉGALE ESE ERROR A CLAUDE CODE, tal cual, sin filtrar.

3. Claude lee la causa raíz y te dice exactamente qué línea cambiar.
```

El 90% de "programar" es leer el error real y pasarlo sin filtrar. No es magia, es disciplina.

---

## Errores de instalación

### `command not found: node` (Mac/Linux) o `'node' is not recognized` (Windows)

**Causa**: Node no está en el PATH del sistema.

**Fix Mac**:
```bash
# Reinicia Terminal y prueba otra vez
# Si sigue, agrega manualmente al PATH:
echo 'export PATH="/usr/local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

**Fix Windows**:
1. Cierra TODAS las ventanas de PowerShell / CMD / Git Bash
2. Reinicia tu compu
3. Si después de reiniciar sigue, reinstala Node con instalador oficial dejando "Add to PATH" marcado

---

### `npx wrangler login` no abre el navegador

**Fix**:
```
Copia la URL que aparece en tu terminal (empieza con
https://dash.cloudflare.com/oauth...) y pégala manualmente en tu
navegador. Autoriza ahí.
```

---

### Error "EACCES: permission denied" al instalar npm packages

**Causa**: el alumno está intentando instalar packages globalmente sin permisos.

**Fix Mac/Linux**:
```bash
# NO uses sudo. En vez de eso, instala en el folder del proyecto:
cd ~/Desktop/mi-agente
npm install [paquete]
```

**Fix Windows**: ejecuta PowerShell "como administrador" (right-click → Run as Administrator) y vuelve a intentar.

---

## Errores de Cloudflare / Wrangler

### `Unable to detect Cloudflare account` o `not logged in`

**Fix**:
```bash
npx wrangler logout
npx wrangler login
# autoriza en el browser
npx wrangler whoami
```

---

### `Workers not enabled on this account`

**Fix**:
1. Ve a https://dash.cloudflare.com
2. Tap "Workers & Pages" en el menú izquierdo
3. Cloudflare te va a pedir un "subdomain" tuyo (ej. tu-nombre.workers.dev)
4. Confírmalo
5. Vuelve a la terminal y reintenta `npx wrangler deploy`

---

### `[ERROR] A request to the Cloudflare API failed. You need to register a workers.dev subdomain` (código 10063) al hacer `wrangler deploy`

**Qué significa**: tu cuenta de Cloudflare todavía NO tiene creado tu subdominio `*.workers.dev` (ej. `tu-nombre.workers.dev`). Ese subdominio es la dirección pública donde vive tu Worker. Wrangler no lo puede crear solo desde la terminal: Cloudflare lo genera la PRIMERA vez que abres el dashboard de Workers. Sin él, el deploy se cae con el error 10063 aunque tu código esté perfecto. (Este salió en el ensayo con una cuenta recién creada.)

**Cómo se arregla**:
1. Abre **una sola vez** https://dash.cloudflare.com
2. Tap "Workers & Pages" en el menú izquierdo
3. Cloudflare te pedirá elegir tu subdominio (ej. `tu-nombre.workers.dev`). Escríbelo y confírmalo — es gratis y solo se hace una vez por cuenta.
4. Regresa a la terminal y reintenta:

```bash
npx wrangler deploy
```

Ahora sí publica y te devuelve la URL `https://tu-agente.tu-nombre.workers.dev`.

> Es el mismo trámite que el error "Workers not enabled" de arriba: si ya lo hiciste, el 10063 no vuelve a salir.

---

### Error `Adding a payment method is required to use Workers`

**Causa**: Cloudflare a veces pide tarjeta para activar Workers, aunque uses el plan gratis.

**Fix**:
1. Agrega una tarjeta en https://dash.cloudflare.com → Billing
2. Cloudflare NO te va a cobrar nada si quedas dentro del free tier (100K req/día)
3. Hay un límite mensual de gasto que puedes poner para seguridad

---

### `Durable Object class not found` al hacer wrangler deploy

**Causa**: el `wrangler.jsonc` no tiene la migración del DO.

**Fix**: verificar que `wrangler.jsonc` tenga:

```jsonc
{
  "durable_objects": {
    "bindings": [{ "name": "MiAgente", "class_name": "MiAgente" }]
  },
  "migrations": [
    { "tag": "v1", "new_sqlite_classes": ["MiAgente"] }
  ]
}
```

---

## Errores de IA (OpenRouter — default del método)

### `402: Payment Required` o `Insufficient credits`

**Causa**: el saldo de OpenRouter llegó a $0 o pasaste el límite de la llave.

**Fix**:
1. Ve a https://openrouter.ai/credits
2. Tap "Add Credits"
3. Carga $5-10 más
4. Espera 1 minuto y vuelve a intentar

(Si pusiste un límite de gasto a la llave en https://openrouter.ai/keys, revísalo también.)

---

### `401: No auth credentials found` / `Incorrect API key`

**Causa**: la API key copiada está mal, tiene un espacio extra, o expiró.

**Fix**: crear una nueva en https://openrouter.ai/keys y actualizar en `.dev.vars` + en Cloudflare secrets (`npx wrangler secret put OPENROUTER_API_KEY`). Verifica que empiece con `sk-or-v1-` y que no tenga espacios al pegarla.

---

### `model_not_found` / `not a valid model ID`

**Causa**: el `LLM_MODEL` está mal escrito. En OpenRouter el id lleva prefijo de proveedor.

**Fix**: usa el formato `proveedor/modelo`. Ejemplos válidos:
- `openai/gpt-4o-mini`
- `anthropic/claude-haiku-4.5`
- `google/gemini-flash-1.5`

La lista completa está en https://openrouter.ai/models. Cambia el valor en `wrangler.jsonc` (`"LLM_MODEL": "..."`), guarda, y vuelve a `npx wrangler deploy`.

---

### Nota si usas OpenAI directo (alternativa)

Si el alumno escogió OpenAI directo en vez de OpenRouter:
- El error `429: Quota exceeded` → carga saldo en https://platform.openai.com/account/billing.
- El error `401: Incorrect API key` → nueva key en https://platform.openai.com/api-keys; el secret se llama `OPENAI_API_KEY`.
- El `model_not_found` → el id va SIN prefijo (`gpt-4o-mini`, no `openai/gpt-4o-mini`), y si la cuenta es muy nueva usa `gpt-3.5-turbo` hasta que OpenAI la verifique.

---

## Errores del pipeline del agente

### El agente no devuelve nada / `noResults`

**Posibles causas**:
- El scraping de Apify no encontró nada (no hay tweets en el rango de fechas)
- El query está mal formado
- Pasaste un cap de API

**Fix**: revisar los logs de `wrangler dev` (terminal donde corre) o `wrangler tail` (si está deployado). Ahí sale el error real.

---

### El agente corre pero no manda notificación

**Posibles causas**:
- `PUSHOVER_USER_KEY` o `PUSHOVER_APP_TOKEN` mal seteados
- Pushover está caído (raro pero pasa)

**Fix manual de Pushover**:
```bash
curl -s "https://api.pushover.net/1/messages.json" \
  --data-urlencode "token=$PUSHOVER_APP_TOKEN" \
  --data-urlencode "user=$PUSHOVER_USER_KEY" \
  --data-urlencode "title=Test" \
  --data-urlencode "message=Test"
```

Si responde `{"status":1,...}` → configuración OK, el problema está en el código del agente.

---

### Test local funciona, pero en producción falla

**Posibles causas**:
- Olvidaste subir un secret a Cloudflare con `npx wrangler secret put`
- El secret subido tiene typo o espacio extra

**Fix**: verifica todos los secrets:
```bash
npx wrangler secret list
```

Debe aparecer el listado completo. Si falta alguno, súbelo.

Y para ver el error EXACTO de producción, aplica el loop honesto: deja `npx wrangler tail` corriendo, dispara el agente, y copia el error crudo que aparezca.

---

### `HTTP 503` al traer noticias / scraping SOLO en producción (en local sí jalaba)

Este es el clásico **"en mi compu sí jala"**. En `wrangler dev` el agente trae noticias perfecto; deployas, corre el cron, y en `wrangler tail` ves algo como `Google News → HTTP 503`.

**Qué significa**: Google News (y varias fuentes de scraping) responden bien desde tu casa porque tu IP es residencial, pero **bloquean las IPs de datacenter de Cloudflare** con un `503`. Tu código no está mal — la fuente te está cerrando la puerta por venir del edge. Por eso pasa en prod y no en local: es la MISMA request desde una IP distinta.

**Cómo se arregla**: no dependas de una sola fuente que bloquea datacenter. Usa fuentes que funcionen desde el edge y déjalas como respaldo. En el ensayo lo resolvimos con dos:

- **NewsAPI (con API key)** — la más confiable en prod. Como te autenticas con la key, la fuente no te bloquea por IP. Free tier: 100 requests/día ([newsapi.org](https://newsapi.org)). Guarda la key como secret: `npx wrangler secret put NEWSAPI_KEY`.
- **GDELT** — API abierta de noticias pensada para servidores, sin key. Es más lenta pero SÍ responde desde el edge de Cloudflare, así que sirve de respaldo automático.

El patrón validado (ver `blueprints/fragments/scrape-google-news.ts` y `sources.ts` del vigilante) prueba las fuentes EN ORDEN y usa la primera que traiga resultados:

```
NewsAPI (si configuraste la key)  →  Google News (gana en local)  →  GDELT (gana en prod)
```

Así en local gana Google News (rápida) y en prod, cuando Google da `503`, el agente cae solo a GDELT o NewsAPI y el cron sigue funcionando. Cada fuente lleva su propio `timeout` para no colgar al agente si una no responde.

> Regla general: **una fuente sola que scrapea sin API key es frágil en producción.** Si puedes, mete una fuente con key (te autentica) o una API abierta pensada para servidores como respaldo.

---

### `HTTP 429` de GDELT (rate limit)

**Qué significa**: GDELT limita las peticiones por IP, y las IPs de datacenter de Cloudflare son **compartidas** entre muchas cuentas. Si por casualidad otra request salió de la misma IP justo antes de la tuya, GDELT contesta `429 Too Many Requests`. Para un cron que corre **1 vez al día casi nunca pasa** — pero cuando pasa, no queremos que el agente se caiga.

**Cómo se arregla**: el fragment validado ya lo maneja solo — ante un `429` (o `503`) **reintenta una vez con una espera corta** antes de rendirse:

```ts
// GDELT rate-limitea (429) las IPs compartidas de datacenter. Como el cron
// corre 1 vez al día casi nunca pasa, pero por si acaso reintentamos una vez.
let resp: Response | null = null;
for (let intento = 0; intento < 2; intento++) {
  resp = await fetch(url, {
    headers: { "User-Agent": UA },
    signal: AbortSignal.timeout(GDELT_TIMEOUT_MS),
  });
  if (resp.ok) break;
  if ((resp.status === 429 || resp.status === 503) && intento === 0) {
    await new Promise((r) => setTimeout(r, 4000)); // espera 4s y reintenta
    continue;
  }
  throw new Error(`HTTP ${resp.status}`);
}
if (!resp || !resp.ok) throw new Error("GDELT no respondió");
```

Si aun con el reintento sigue el `429`, la lógica de fuentes pasa a la siguiente (NewsAPI o Google News) en vez de tronar. No necesitas hacer nada más; solo confirma que el fragment tenga el reintento y no una sola llamada `fetch`.

---

## Errores de Notion (si el agente guarda en Notion)

### `object_not_found` al crear página

**Causa**: la integration de Notion no está compartida con la database donde quieres guardar.

**Fix**:
1. Abre la página/database en Notion
2. Tap "..." (top right) → "Connections" → "+ Add connections"
3. Busca el nombre de tu integration → Add
4. Reintenta

---

### `validation_error: property X does not exist`

**Causa**: el nombre del campo en el código no coincide con el de tu Notion DB.

**Fix**: revisa el schema de tu DB con:

```bash
curl -s "https://api.notion.com/v1/databases/[tu-db-id]" \
  -H "Authorization: Bearer [tu-notion-token]" \
  -H "Notion-Version: 2022-06-28" \
  | jq '.properties | keys'
```

Compara nombres exactos. Capitalización y espacios importan.

---

## Errores de Supabase (si el agente guarda en Supabase)

### `401: Invalid API key` o `JWT expired`

**Causa**: estás usando la llave equivocada. El agente escribe del lado servidor, así que necesita la **`service_role key`**, no la `anon`.

**Fix**: copia la `service_role` desde tu proyecto Supabase → Settings → API. Súbela como secret `SUPABASE_SERVICE_KEY`. ⚠️ Esta llave salta RLS — nunca la pongas en el código ni en `vars` públicas, solo en secrets.

---

### `404` o `relation "X" does not exist`

**Causa**: el nombre de la tabla en el código no existe en tu Supabase (o está en otro schema).

**Fix**: confirma que la tabla exista en el schema `public` y que el nombre coincida exacto (Postgres es case-sensitive con comillas). Para self-hosted, confirma que `SUPABASE_URL` apunte a tu dominio correcto (sin `/` final de más).

---

## Errores de Slack (si el agente avisa por Slack)

### El webhook responde `no_service` / `invalid_payload`

**Causa**: la URL del Incoming Webhook está mal copiada, o el JSON enviado no es válido.

**Fix**: re-crea el webhook en https://api.slack.com/messaging/webhooks, copia la URL completa (empieza con `https://hooks.slack.com/services/...`) y guárdala como secret `SLACK_WEBHOOK_URL`. Prueba manual:

```bash
curl -X POST -H 'Content-type: application/json' \
  --data '{"text":"Test desde mi agente"}' \
  "$SLACK_WEBHOOK_URL"
```

Si responde `ok` → el webhook está bien, el problema está en el código.

---

## Errores generales / cuando no sabes qué pasa

Decirle al alumno:

```
Tranquilo, esto se puede ver complicado pero TODO error tiene fix. Para
ayudarte mejor, necesito 3 cosas:

1. Screenshot del error completo (incluyendo lo que sale ANTES del error,
   no solo el último mensaje rojo)
2. Qué paso estabas haciendo cuando salió
3. Tu sistema operativo y versión

Pásamelo y vemos qué hacemos.

Y si tienes acceso al error real, dámelo crudo (terminal de `wrangler dev`,
`wrangler tail` en producción, o la consola del navegador). Con el error
exacto lo resolvemos en minutos.

Si nada funciona en este chat, en la comunidad Imperio Agéntico (skool.com/imperio)
(Imperio Agéntico) te ayudamos con tu error en vivo. Ahí seguramente
encontramos solución.
```
