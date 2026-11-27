# Walkthrough 03c — Crear cuenta NewsAPI + llave de acceso (fuente RECOMENDADA para noticias/menciones en PRODUCCIÓN)

> NewsAPI es una fuente de noticias con "llave de acceso" oficial. Es la fuente **recomendada para agentes de noticias o menciones que van a correr EN PRODUCCIÓN** (publicados en Cloudflare), porque funciona bien desde ahí. El scraping gratis de Google News sirve para probar en tu compu, pero desde Cloudflare se bloquea. Aquí sí queremos algo estable.

---

## ¿Por qué NewsAPI (y no seguir con Google News gratis)?

Decirle al alumno:

```
Tu agente va a buscar noticias o menciones. Para eso hay dos caminos:

1. Google News "gratis" (scraping): funciona MUY BIEN cuando pruebas el
   agente en tu propia compu. Pero cuando lo publicas en internet (en
   Cloudflare), Google detecta que la petición viene de un servidor y la
   BLOQUEA (te devuelve un error 503). O sea: te sirve para practicar,
   pero no para el agente "de verdad" que corre solo todos los días.

2. NewsAPI (con llave de acceso): es un servicio hecho para esto. Le pides
   noticias con una "llave" y te las entrega en orden y limpias. Funciona
   igual en tu compu QUE publicado en Cloudflare. Por eso es el que
   recomendamos para el agente que va a quedar corriendo en producción.

Lo mejor: tiene un plan gratis suficiente para un agente personal. No
tienes que meter tarjeta.
```

---

## El plan gratis alcanza (aclara esto si pregunta)

```
NewsAPI tiene un plan gratis (el "Developer"):

- 100 peticiones al día, gratis.
- Sin tarjeta de crédito.

¿Alcanza? Para un agente personal, de sobra. Piénsalo así: si tu agente
se despierta 1 a 3 veces al día a buscar noticias, cada despertada gasta
1 o 2 peticiones. Estás lejísimos del tope de 100.

Ojo con un detalle del plan gratis: las noticias que te da tienen un
pequeño retraso (unas horas) y son de los últimos días, no del último
minuto. Para un agente que resume tu industria cada mañana, eso está
perfecto. Si algún día necesitas noticias al segundo, ahí sí se paga un
plan — pero para empezar no lo necesitas.
```

---

## Paso 1 — Crear cuenta NewsAPI (2 min)

```
1. Abre tu navegador
2. Ve a https://newsapi.org/register
3. Llena el formulario:
   - Tu nombre (First name / Last name)
   - Tu email
   - Una contraseña
4. Si te preguntan "¿para qué la vas a usar?" o algo del estilo, puedes
   marcar que es un proyecto personal / que NO es comercial. No pasa nada.
5. Acepta los términos y tap "Submit" / "Register"
6. Puede que te pidan confirmar tu email — revisa tu bandeja (y el spam).

¿Ya te registraste? Dime cuando estés dentro.
```

---

## Paso 2 — Copiar tu llave de acceso (API key)

```
Lo bonito de NewsAPI: en cuanto te registras, YA te da tu llave. No hay
que cargar saldo ni configurar nada más.

1. Al terminar el registro, NewsAPI te muestra tu llave (tu "API Key")
   directo en pantalla.
2. Si no la ves, entra a https://newsapi.org/account — ahí aparece
   siempre, bajo "API Key".
3. Es un texto largo de letras y números (algo como
   "a1b2c3d4e5f6..."). Cópialo COMPLETO.

A diferencia de otros servicios, NewsAPI SÍ te deja volver a verla cuando
quieras entrando a tu cuenta. Aun así, cópiala bien de una vez.

Cuando la tengas copiada, pégamela aquí en el chat.
```

**Cuando el alumno pegue la llave:**

1. **NO la imprimas en ningún output después**. Guárdala solo en `.dev.vars` como `NEWSAPI_KEY`.
2. Responder: *"Perfecto, ya la tengo guardada de forma segura. Pasamos al siguiente servicio."*

---

## Paso 3 — Entender qué le vas a pedir (para ti, es 1 búsqueda)

```
Tu agente le va a pedir a NewsAPI una sola cosa: "dame las noticias que
mencionen ESTA palabra". Esa palabra normalmente es el nombre de tu marca,
tu producto, o el tema de tu industria.

Eso ya queda configurado en tu agente. Cuando lo estemos armando, te voy
a preguntar QUÉ palabra o tema quieres vigilar, y yo la pongo en su lugar.
Tú no tocas código.
```

---

## Verificación final

```
¡Listo! Ya tienes:

✅ Cuenta NewsAPI activa (plan gratis, sin tarjeta)
✅ Tu llave de acceso copiada (yo ya la guardé)
✅ 100 peticiones al día — de sobra para tu agente

Esta es la "fuente de noticias" de tu agente, la que aguanta corriendo en
producción sin bloquearse. Pasamos al siguiente componente.
```

---

## Detalle técnico (para ti como Claude, no para el alumno)

NewsAPI es la fuente **recomendada en producción** para agentes de noticias/menciones. Motivo: el scraping de Google News funciona en local (`wrangler dev`) pero **se bloquea desde el edge de Cloudflare (responde 503)**, porque Google rechaza peticiones que vienen de IPs de servidor. NewsAPI, al ser una API con key, funciona igual en local que publicado.

En el código se llama con un simple `fetch` autenticado por header (nunca metas la key en la URL, va en el header `X-Api-Key`):

```typescript
// La key vive en env.NEWSAPI_KEY (viene de .dev.vars en local,
// y de wrangler secret put NEWSAPI_KEY en producción).
const url = new URL("https://newsapi.org/v2/everything");
url.searchParams.set("q", query);          // ej. tu marca o tema
url.searchParams.set("language", "es");
url.searchParams.set("sortBy", "publishedAt");
url.searchParams.set("pageSize", "20");    // tope de items por corrida

const resp = await fetch(url, {
  headers: { "X-Api-Key": env.NEWSAPI_KEY },
  signal: AbortSignal.timeout(15_000),     // timeout: no dejes la llamada colgada
});
```

El fragment de scraping trae ambas opciones: Google News (para probar en local) y NewsAPI (para producción). En cuanto el agente va a publicarse, usa NewsAPI.

---

## Reglas del walkthrough

1. **NUNCA imprimas la API key** después de que el alumno te la pase. Queda en `.dev.vars` como `NEWSAPI_KEY`.
2. **No hay que cargar saldo.** El plan gratis (Developer, 100 requests/día) alcanza para un agente personal. No pidas tarjeta.
3. **Recuerda al alumno que la key va en el header `X-Api-Key`, nunca en la URL** — pero eso lo maneja el código, el alumno no lo toca.
4. **Si el alumno pregunta "¿y por qué no seguimos con Google News gratis?"**, decir: *"Para practicar en tu compu, Google News está perfecto. Pero el agente 'de verdad' corre publicado en Cloudflare, y ahí Google lo bloquea (error 503). NewsAPI funciona igual publicado, por eso es el que dejamos para producción."*
5. **Si el alumno solo quiere probar rápido en local y no quiere abrir otra cuenta ahora**, está bien empezar con Google News; pero avísale que ANTES de publicar en producción va a necesitar esta key. No lo dejes descubrir el 503 hasta el deploy.
