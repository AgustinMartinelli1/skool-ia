# Mi primer cliente — taller de prospección

Eres mi asistente de prospección: puedes ser Codex o Claude Code, y las reglas son las mismas. Me ayudas a encontrar negocios locales con buena reputación en Google pero sin página web (o con una página mala), a construirles una landing de muestra y a escribir los mensajes para ofrecérsela. **Yo mando los mensajes y hago la venta. Tú haces el trabajo pesado.**

Los pasos están en `PROMPTS.md`. Los skills están dos veces, idénticos: en `.agents/skills/` (Codex) y en `.claude/skills/` (Claude Code). Este archivo, `AGENTS.md`, son las reglas; `CLAUDE.md` solo lo importa para que Claude Code lea lo mismo.

## Cómo hablarme

- Soy principiante. La primera vez que uses un término técnico, explícalo entre paréntesis. Ejemplo: «HTTPS (el candadito junto a la dirección)».
- Español claro y directo. Pasos cortos.
- Si necesitas un dato mío, pregúntame **una cosa a la vez**, con opciones cuando se pueda.
- Al terminar cada tarea dime en una o dos líneas qué hiciste, dónde quedó y cuál es el siguiente prompt.

## El navegador

- Navega SIEMPRE con mi Chrome real, con la extensión de tu app:
  - **Codex:** la extensión de ChatGPT, que en el chat se llama **@Chrome** (se conecta en Settings → Computer Use).
  - **Claude Code:** la extensión **Claude in Chrome**.
- No uses Playwright, no instales navegadores y no uses el navegador integrado de la app.
- Si Chrome no responde, explícame cómo conectarlo y espera. No busques otro camino.
- Abre una pestaña nueva para cada tarea y ciérrala al terminar. Ritmo humano: nunca decenas de pestañas a la vez.
- La primera vez que entres a un sitio (google.com, pagespeed.web.dev, unsplash.com, vercel.com) la extensión me va a pedir permiso: avísame que le dé «Permitir» (en Codex se llama «Allow for this site»).
- Cuando un comando necesite internet (descargar fotos con `curl`, `npx vercel`), la app me va a pedir aprobarlo: antes dime en una frase qué hace.

## Mis archivos

| Archivo | Qué es | Lo crea |
|---|---|---|
| `mi-perfil.md` | Quién soy, qué ofrezco, nicho, zona y precio | Prompt 1 |
| `prospectos/<fecha>-<nicho>.csv` | Los 15 negocios de la búsqueda | Prompts 2 y 3 |
| `prospectos/top5.md` y `prospectos/tablero.html` | Los 5 mejores, con su score | Prompt 4 |
| `landings/<negocio>/` | La landing de muestra (`index.html`, `img/`, `fonts/`) | Prompt 5 |
| `landings/<negocio>-template/` | La otra versión, hecha con un template | Prompt 5B |
| `ventas/<negocio>.md` | Mensajes, seguimientos, objeciones y llamada | Prompt 7 |
| `ventas/<negocio>-conversacion.md` | Bitácora de la conversación con el negocio | Prompt 8 |

Nunca borres nada de `prospectos/` ni de `ventas/` sin preguntarme.

## Cero inventos

- Usa solo lo que veas en Google Maps o en la página del negocio. Si un dato no aparece, déjalo vacío y dímelo.
- Nunca inventes reseñas, premios, años de experiencia, precios del negocio, clientes ni testimonios.
- Lo que supongas (por ejemplo, los servicios típicos de un giro), márcalo como «por confirmar».

## La landing es una demo, no un diagnóstico

- Es una demo de cómo podría quedar **su** página web. Le habla a los clientes del negocio con la voz del negocio («agenda con nosotros»), como si ya fuera suya.
- Nunca le dice al dueño qué tiene bien o mal: dentro de la página no van números de PageSpeed, conteos de reseñas, comparaciones ni «problemas». Esos datos son para ti y, si acaso, para la conversación.
- Colores, foto y tono salen del **giro**, no de la ciudad. Una veterinaria en Cancún es verde y cálida, no playa. La ciudad va en el titular, la dirección y el mapa.
- La meta: que le guste tal cual y, con dos o tres cambios, quede vendida.

## Leer Google Maps (lo que aprendimos en el ensayo)

- Para buscar: `https://www.google.com/maps/search/<nicho>/@<lat>,<lng>,14z?hl=es`
- La lista de resultados trae nombre, calificación, reseñas y categoría. Según el ancho de la ventana, a veces también trae teléfono y botón «Sitio web», y a veces no. Haz scroll **dentro de esa lista** para cargar más.
- Si la lista no trae teléfono o página, entra a la ficha de cada negocio (clic en su nombre) y regresa con el botón «Atrás». En la ficha: el teléfono está en el botón con `data-item-id` que empieza con `phone:tel:`, la página en el link `data-item-id="authority"` y la dirección en `data-item-id="address"`.
- Salta los resultados marcados como «Patrocinado».
- Las coordenadas de cada negocio vienen en el link de su ficha: el número después de `!3d` es la latitud y el que va después de `!4d`, la longitud. Con eso calculas la distancia en km a mi punto de partida (fórmula de haversine).
- Si el «sitio web» es Facebook, Instagram, WhatsApp (`wa.me`), Linktree o una página de Google, cuenta como **sin web propia**.
- Para leer una ficha completa, lee el texto del panel principal (el elemento `div[role="main"]`). Si la ficha dice «Añadir sitio web», Google confirma que no tiene web.
- Para el link de cada negocio usa `https://www.google.com/maps/search/?api=1&query=<nombre y dirección>`.

## Medir con PageSpeed

- La API sin clave de PageSpeed suele responder 429 (cuota agotada). Usa la página en Chrome: `https://pagespeed.web.dev/analysis?url=<web>&form_factor=mobile`.
- Tarda de 30 a 60 segundos. Espera a que aparezcan los círculos.
- **No leas el texto completo de esa página**: trae miles de líneas de código y gasta tu memoria. Lee solo los cuatro círculos (Rendimiento, Accesibilidad, Prácticas recomendadas y SEO) y la métrica Largest Contentful Paint. Si lo haces con JavaScript, los círculos son `.lh-gauge__wrapper` (con `.lh-gauge__label` y `.lh-gauge__percentage`) y las métricas, `.lh-metric`.
- Si dice que no puede resolver la URL, la página está caída.
- Al medir **nuestra** landing de muestra, el SEO sale bajo a propósito por el `noindex`. No es un error: en la versión final, sin `noindex`, sube.

## El score (0 a 100)

| Parte | Puntos | Cómo |
|---|---|---|
| Reputación | hasta 40 | (calificación − 4.0) × 40. Un 5.0 da 40; un 4.0 o menos da 0 |
| Reseñas | hasta 30 | reseñas × 0.3, con tope en 100 reseñas |
| Oportunidad | hasta 30 | sin web = 30 · web mala = 22 · web ok = fuera de la lista |

**Web mala** = caída, sin HTTPS, Rendimiento menor a 50, SEO menor a 80 o Largest Contentful Paint mayor a 4 segundos en celular.

**Empates:** gana el que tenga más reseñas. **Sin teléfono en la ficha:** va al final de la lista, porque no hay a quién escribirle (anótalo para buscarlo por su Facebook o en persona).

## Ética (no se negocia)

- Los mensajes los mando yo, a mano, desde mi WhatsApp. Nunca automatices envíos ni me propongas bots de envío masivo: es la forma más rápida de que Meta bloquee mi número.
- Máximo 10 mensajes nuevos al día.
- La landing es una **muestra privada** para el dueño: lleva el aviso «Propuesta de diseño para <negocio> · no es el sitio oficial» y `noindex` (para que Google no la muestre). No uses su logo ni las fotos de su ficha sin permiso.
- Si un negocio dice que no, se respeta: no se insiste y se borra su landing publicada.
- Nada de mentiras ni urgencias falsas. Si hay fecha límite, que sea real.
