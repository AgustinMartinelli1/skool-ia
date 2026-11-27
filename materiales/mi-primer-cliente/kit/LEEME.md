# Kit «Mi primer cliente»

De Google Maps a tu primer mensaje de venta, con tu agente haciendo el trabajo pesado.
Clase de Imperio Agéntico · noviembre 2026.

**Sirve igual con Codex o con Claude Code.** El kit, los prompts y los skills son los mismos: elige el que ya tengas.

## Lo que hace este kit

1. Te entrevista para saber qué nicho, en qué zona y a cuántos kilómetros quieres buscar.
2. Abre Google Maps en **tu Chrome** y junta 15 negocios de ese nicho.
3. Revisa sus páginas con **PageSpeed** (la herramienta gratuita de Google que califica las páginas del 0 al 100).
4. Te da el **Top 5**: buenas reseñas y sin página, o con una página mala.
5. Construye la **demo de su página** para el primero.
6. Escribe el **mensaje de WhatsApp**, los seguimientos y las respuestas a cada objeción.
7. Te acompaña en la conversación hasta **cobrar el anticipo**.

## Lo que necesitas (antes de la clase)

Uno de los dos caminos:

| | Codex | Claude Code |
|---|---|---|
| Plan | Un plan de ChatGPT que incluya Codex | Un plan de Claude Pro o Max |
| App | La app de escritorio de ChatGPT (Mac o Windows), con Codex | La app de escritorio de Claude (Mac o Windows), con la pestaña **Code** |
| Chrome | La **extensión de ChatGPT**: en la app, Settings → Computer Use → Chrome → Install. Cuando termine, ahí mismo debe decir **Manage** | La extensión **Claude in Chrome**, con tu sesión de Claude iniciada, y en la app el navegador preferido en **Chrome** |

Y en los dos:
- [ ] Google Chrome.
- [ ] Node.js instalado (en la Terminal, `node -v` responde con un número). Tu agente lo usa para publicar en Vercel.
- [ ] Una cuenta gratis de **Vercel**, para tener un link público de la muestra y compartirlo con el negocio. Si no tienes, tu agente te abre el registro en el Prompt 6 (con Google o GitHub).

## Cómo arrancar (5 minutos)

1. Descomprime el zip con doble clic. Te queda una carpeta llamada `mi-primer-cliente`.
2. Muévela a un lugar fácil de encontrar (Documentos, por ejemplo).
3. Ábrela en tu agente:
   - **Codex:** app de ChatGPT → Codex → **Projects** → agrega la carpeta. Abajo del cuadro de texto, elige el modo **Ask for approval** (si la carpeta abre en solo lectura, cámbialo ahí).
   - **Claude Code:** app de Claude → pestaña **Code** → elige la carpeta.
4. Abre `PROMPTS.md` y pega el **Prompt 0**. Luego sigue en orden.

> ¿No quieres descargar nada a mano? Crea una carpeta vacía llamada `mi-primer-cliente`, ábrela en tu agente y pega el Prompt 0: el agente descarga el kit solo.

## Lo que trae

| Archivo | Para qué |
|---|---|
| `AGENTS.md` | Las reglas del taller. Tu agente las lee solo cada vez que abres la carpeta |
| `CLAUDE.md` | Solo le dice a Claude Code que lea `AGENTS.md` |
| `PROMPTS.md` | Los prompts para copiar y pegar, en orden: los mismos para los dos |
| `GUIA-CIERRE.md` | Cómo hablar con el negocio, cuánto cobrar y cómo cobrar |
| `.agents/skills/` y `.claude/skills/` | Los tres skills, iguales en las dos carpetas: Codex lee la primera y Claude Code la segunda |
| `landing-negocio/` | La receta para construir la demo de su página (Prompt 5), con una página de referencia, las referencias por giro y cómo adaptar un template (Prompt 5B) |
| `script-venta/` | La receta para los mensajes de venta (Prompt 7) |
| `cerrar-venta/` | El coach para contestar cada mensaje y cerrar (Prompt 8) |

> Las carpetas `.agents` y `.claude` empiezan con punto, así que tu computadora las esconde. Están ahí. Para verlas en Mac: `Cmd + Shift + .` en Finder.

## Mientras trabaja

- Tu agente te va a pedir permiso para editar archivos o correr comandos que usan internet (bajar fotos, publicar en Vercel). Lee qué quiere hacer y apruébalo: en Claude Code con **Permitir**; en Codex, con la aprobación que sale en el chat.
- La extensión de Chrome te va a pedir permiso la primera vez que entre a google.com, pagespeed.web.dev o unsplash.com: en Claude Code, **Permitir**; en Codex, **Allow for this site**.
- No toques la pestaña de Chrome en la que está trabajando tu agente. Puedes mirar.

## Las tres reglas

1. **Los mensajes los mandas tú, a mano, desde tu WhatsApp.** Máximo 10 negocios nuevos al día. Nada de bots.
2. **La landing es una muestra privada.** Lleva aviso de «no es el sitio oficial» y no aparece en Google.
3. **Un «no» se respeta.** No se insiste y se borra su muestra publicada.
