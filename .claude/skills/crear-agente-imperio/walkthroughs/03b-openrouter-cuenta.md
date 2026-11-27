# Walkthrough 03b — Crear cuenta OpenRouter + llave de acceso (DEFAULT del método)

> OpenRouter es el "cerebro" del agente, y el motor de IA por default del método Imperio. Es un **enchufe universal**: con una sola cuenta y una sola llave puedes usar GPT, Claude, Gemini, Llama, lo que sea — y cambiar de modelo es cambiar UNA palabra.

---

## ¿Por qué OpenRouter (y no OpenAI directo)?

Decirle al alumno:

```
Tu agente va a necesitar "pensar". No con su propia cabeza (los programas
no piensan), sino pidiéndole a una IA que lo haga por él.

En vez de casarte con una sola empresa de IA, vamos a usar OpenRouter.
Piénsalo como un "control universal": una sola cuenta que te conecta a
TODAS las IAs (la de ChatGPT, la de Claude, la de Google, etc).

¿Por qué te conviene?
1. Cambiar de modelo es cambiar UNA palabra en la configuración. Si un
   modelo sube de precio o no te gusta su calidad, cambias a otro en
   2 segundos. Cero reescribir código.
2. Eliges el más barato según la tarea. Para resumir o clasificar, hay
   modelos que cuestan centavos.
3. Una sola llave para todo. No abres 3 cuentas distintas.

Vas a cargar $5 USD una vez. Eso da para miles y miles de "pensamientos"
del agente. Para un agente personal que corre 1-3 veces al día, te dura
muchísimo.
```

---

## El mito de "la IA es carísima" (aclara esto si pregunta)

```
Mucha gente cree que los agentes de IA son carísimos. La verdad:

- Lo CARO son los "Managed Agents" — cuando le pagas a una empresa para
  que ELLOS corran toda la maquinaria del agente en su nube. Eso sí cuesta.
- Nosotros NO hacemos eso. Tu agente corre en TU Cloudflare (gratis), y
  desde ahí solo le hace una llamadita a la IA. Esa llamada cuesta centavos.

Ojo con el matiz: cuando oyes "Anthropic es caro", se refiere a los
Managed Agents, NO a usar Claude por API. El modelo Claude Haiku, por
ejemplo, es baratísimo por API. Por eso desde OpenRouter puedes usarlo
sin problema.
```

---

## Paso 1 — Crear cuenta OpenRouter (3 min)

```
1. Abre tu navegador
2. Ve a https://openrouter.ai
3. Tap "Sign in" (arriba a la derecha)
4. Regístrate con Google, GitHub o tu email (lo más fácil: Google)
5. Confirma si te piden verificar email
6. Ya estás dentro del dashboard

¿Ya entraste? Dime cuando estés.
```

---

## Paso 2 — Cargar saldo ($5 USD, una vez)

```
Para que tu agente pueda "pensar", OpenRouter necesita un poco de saldo.

1. En el dashboard, tap tu avatar/nombre arriba a la derecha
2. Tap "Credits" (o ve directo a https://openrouter.ai/credits)
3. Tap "Add Credits"
4. Pon $5 USD (es el mínimo cómodo)
5. Paga con tarjeta. OpenRouter también acepta otras opciones.

Te debe aparecer tu saldo cargado en pocos segundos.

¿Ya cargaste? Dime cuando aparezca tu saldo.
```

**Si la tarjeta es rechazada:**

```
A veces las tarjetas de Latinoamérica dan lata con pagos en USD. Prueba:
1. Otra tarjeta (débito de otro banco)
2. Una tarjeta virtual (Nu, Mercado Pago, etc) — suelen funcionar mejor
3. Si tienes PayPal, OpenRouter lo acepta en algunos casos

Si nada jala, mándame screenshot del error y vemos opciones.
```

---

## Paso 3 — Crear tu llave de acceso (API key)

```
Ahora vamos a generar tu "llave de acceso". Es como una contraseña que
tu agente va a usar para hablarle a la IA a través de OpenRouter.

1. En el dashboard, tap tu avatar → "Keys"
   (o ve a https://openrouter.ai/keys)
2. Tap "Create Key"
3. Ponle un nombre: "agente-cloudflare-[tu-nombre]"
4. (Opcional) puedes ponerle un límite de gasto a esta llave — buena idea
   como paracaídas. Ej: $10.
5. Tap "Create"
6. Te muestra una llave que empieza con "sk-or-v1-..."
7. ⚠️ MUY IMPORTANTE: cópiala COMPLETA inmediatamente. OpenRouter te la
   muestra solo una vez — si la pierdes, creas otra y ya.

Cuando tengas la llave copiada, pégamela en el chat.
```

**Cuando el alumno pegue la llave:**

1. **NO la imprimas en ningún output después**. Guardadla solo en `.dev.vars` como `OPENROUTER_API_KEY`.
2. Responder: *"Perfecto, ya la tengo guardada de forma segura. Pasamos al siguiente servicio."*

---

## Paso 4 — Escoger modelo (es 1 variable, no te claves)

```
Tu agente va a usar un modelo de IA. Por default vamos a poner uno barato
y suficiente. Lo bonito es que cambiarlo después es UNA palabra.

En tu configuración (wrangler.jsonc) va a quedar así:

   "LLM_MODEL": "openai/gpt-4o-mini"

Opciones que te recomiendo (todas baratas):
   openai/gpt-4o-mini          → default seguro, suficiente para casi todo
   anthropic/claude-haiku-4.5  → muy bueno en español, barato
   google/gemini-flash-1.5     → el más barato, rapidísimo

Si después un resumen no te convence, cambias esa palabra y listo. No
tienes que reescribir nada.
```

---

## Verificación final

```
¡Listo! Ya tienes:

✅ Cuenta OpenRouter activa
✅ $5 USD cargados
✅ Llave de acceso creada (yo ya la guardé)
✅ Modelo por default escogido (gpt-4o-mini, cambiable con 1 palabra)

Esto es el "cerebro" de tu agente. Pasamos al siguiente componente.
```

---

## Detalle técnico (para ti como Claude, no para el alumno)

En el código, OpenRouter se usa con el MISMO SDK de OpenAI, solo cambiando el `baseURL`:

```typescript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: env.OPENROUTER_API_KEY,
  baseURL: "https://openrouter.ai/api/v1",
});

const resp = await client.chat.completions.create({
  model: env.LLM_MODEL,            // ej. "openai/gpt-4o-mini"
  messages: [/* ... */],
});
```

Los fragments `llm-summarize.ts` y `llm-classify.ts` ya vienen así configurados (baseURL de OpenRouter por default). El alumno no toca nada de esto.

---

## Reglas del walkthrough

1. **NUNCA imprimas la API key** después de que el alumno te la pase. Quedó en `.dev.vars` como `OPENROUTER_API_KEY`.
2. **Insiste en que cargue saldo mínimo $5**. Sin saldo, OpenRouter rechaza las llamadas.
3. **Sugiere el límite de gasto por llave**. Es un "paracaídas" gratis.
4. **Si el alumno pregunta qué modelo usar**, decir: *"Por default `openai/gpt-4o-mini`, que es barato y suficiente. Si después quieres que piense distinto, cambias una palabra a `anthropic/claude-haiku-4.5` o `google/gemini-flash-1.5`."*
5. **Si el alumno YA tiene cuenta OpenAI con saldo** y no quiere abrir otra, ofrecer la alternativa: walkthrough `03-openai-cuenta.md`. El código cambia mínimamente.
