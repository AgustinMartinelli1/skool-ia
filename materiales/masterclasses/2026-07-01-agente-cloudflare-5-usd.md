# Masterclass IA en Acción — El Agente de 5 USD que Reemplaza tu Flujo Entero: agentes en Cloudflare Workers construidos y mantenidos por Claude Code

> Recap de la sesión del miércoles 1 de julio de 2026. Sirve como resumen para repasar la clase y como contexto para tus agentes (Claude Code, Codex, Hermes, Grok Bot). Incluye metadata, resumen, método, prompts, preguntas del chat con sus respuestas, recursos, la transcripción completa y el chat limpio.

## 1. Metadata

- **Sesión:** IA en Acción · Masterclass de los miércoles (en esa época, Vibe Coding)
- **Tema:** crear agentes «que sí funcionen» con Claude Code como ingeniero, Cloudflare Workers como casa y OpenRouter como cerebro, desde US$5 al mes; agentes como servicio
- **Fecha:** miércoles 1 de julio de 2026, 12:56 (Chile continental)
- **Duración de la grabación:** 2 h 37 min
- **Experto:** Carlos Dominguez
- **Host / copiloto:** Joaco Malig (conectado desde Brasil, fuera de su estudio)
- **Participaron con micrófono:** Daniel Kalasic (miembro antiguo y programador), Yonsmer Hernandez, Aaron Torres, Juan Antonio Salazar Rodríguez, Angeline y Sebastian Ross
- **Apoyo en el chat:** Juan García, Aaron Torres, Alejandro Álvarez, Miguel Lopez, Leonardo Sarmiento, Daniel Kalasic, Rosa, Ángel Zinsel, Rodrigo Giudice y Eduardo
- **Material de la clase:** [presentación](https://presentacion-cloudfare.vercel.app/#1) y [skill `crear-agente-imperio`](https://github.com/Carlos-Dominguez-faber/crear-agente-imperio/tree/main) con plantillas de agentes por nicho
- **Asistencia:** 116 personas al minuto 16; en el chat se contó un pico de 143. Joaco la llamó sesión récord, también por duración: la sesión de Vibe Coding más larga hasta esa fecha.
- **Nota de tiempos:** todos los tiempos de este recap corresponden a la grabación publicada. Los del chat son aproximados y en esta sesión van unos 3 a 4 minutos adelantados respecto de la transcripción.
- **Nota de calidad:** la transcripción es automática de Zoom; en este recap se corrigieron los nombres técnicos más frecuentes (Claude Code, Cloudflare, Wrangler, OpenRouter, n8n, Hermes, OpenClaw, Forge, YCloud, etc.). Puede quedar algún error en nombres poco comunes. Los precios son los que se dijeron en esa fecha.

## 2. Resumen en un párrafo

Carlos presentó una forma nueva de construir agentes: en vez de armar flujos visuales en n8n o Make que hay que mantener a mano, le hablas a Claude Code, que te entrevista, escribe el código, lo prueba en local, lo despliega en Cloudflare Workers y después lo mantiene leyendo los logs. El cerebro es el LLM que elijas por OpenRouter y la casa cuesta US$5 al mes (o nada, para empezar). Antes de entrar en materia definió qué es un agente (cerebro, manos y bucle: «un chatbot responde, un agente decide qué hacer y lo hace») y comparó tres caminos: n8n o Make, los Managed Agents de Anthropic y Claude Code más Cloudflare. Mostró dos agentes reales: un vigilante de menciones que corre con cron y un triaje de leads por formulario, que levantó en local con Wrangler y desplegó en vivo con su secreto de OpenRouter. Regaló un skill con plantillas por nicho, que Sebastian Ross usó para tener su propio worker funcionando en unos 15 minutos durante la clase. La segunda mitad fueron preguntas: seguridad y rate limits (con el caso del chatbot de McDonald's), cómo cobrar agentes como servicio, riesgos de baneo en WhatsApp, qué es un arnés y Forge, la herramienta de Carlos, que llegó en vivo a su comprador número 100.

## 3. Bloques de la sesión (tiempos de la grabación)

| Tiempo | Bloque | Lo clave |
|---|---|---|
| 00:00–00:05 | Bienvenida | El tema ganó una votación entre ideas de Carlos. Pedido de usar en Zoom el mismo nombre que en Skool. Saludos desde México, Colombia, Argentina, Chile, España, Paraguay y Costa Rica. |
| 00:05–00:09 | Ajustes técnicos | Carlos prueba presentar con cámara virtual (verse él, la presentación y efectos en pantalla). Foto del público para redes. |
| 00:09–00:11 | De qué trata la clase | Agentes desplegados en Cloudflare Workers, LLM vía OpenRouter, desde US$5/mes. Claude Code como ingeniero. «Agents as a Service». |
| 00:11–00:16 | Qué es un agente | Cerebro (LLM), manos (tools) y un bucle que decide. Ejemplo: «quiero una cita el jueves» en una clínica dental. |
| 00:16–00:21 | El dolor de los flujos | Flujos de n8n, Make o Zapier que se rompen y que no sabes cómo entregar. La propuesta: Claude Code construye, despliega, prueba y mantiene. |
| 00:21–00:24 | Qué es Hermes | Arnés agéntico, fork de OpenClaw. Asistente personal 24/7 por Telegram, WhatsApp o Discord. Video de Benja en el chat. |
| 00:24–00:28 | Dos tipos de agente | Webhook (reactivo) y cron (proactivo). Vigilante de menciones y triaje de leads como servicio para varios clientes. |
| 00:28–00:31 | ¿Cuál te conviene? | Tabla: n8n/Make, Managed Agents de Anthropic, Claude Code + Cloudflare. |
| 00:31–00:41 | Preguntas I | Hermes no es para chatbots de WhatsApp. Sin límite de agentes. Seguridad corporativa. Cuándo usar n8n. Por qué Cloudflare. VPS preconfigurado de Hostinger. |
| 00:41–00:46 | Costos y arquitectura | Workers US$5/mes, centavos por corrida en OpenRouter, NewsAPI gratis. Las tres cajas: entrada, procesamiento y salida. Plantillas por nicho. |
| 00:46–00:50 | Preguntas II | Hardware (no aplica). Calificar leads por WhatsApp. Combinar n8n con workers. Mantenimiento de un VPS. |
| 00:50–00:57 | Flujo completo y demo del vigilante | El skill `crear-agente-imperio`. URL `*.workers.dev`, subdominio por agente, trigger de cron y crontab.guru. Agentes de Claude Code ≠ agentes de Cloudflare. |
| 00:57–01:04 | Triaje de leads en local | `cd` y `ls` explicados. Abrir la carpeta en VS Code o en la app de escritorio. `npx wrangler dev` en el puerto 8787. Problemas de calidad de imagen por GPU al tope. |
| 01:04–01:09 | Probar y preparar Cloudflare | El formulario clasifica un lead como tibio con urgencia 4/10 y respuesta sugerida. Whisper Flow para dictar. Cuenta gratuita, subdominio y `npx wrangler login`. |
| 01:09–01:16 | Seguridad | ¿Qué pasa si alguien hace travesuras con tu agente? Caso del chatbot de McDonald's, prompt injection, rate limits y prompt caching. Aporte de Daniel Kalasic. |
| 01:16–01:20 | Deploy en vivo | `npx wrangler deploy`, el worker aparece solo en el panel, `wrangler secret put` con la key de OpenRouter, modelo como variable, dominio propio. |
| 01:20–01:23 | Vercel Drop | Carlos publica la presentación HTML arrastrándola a Vercel Drop y comparte el repo del skill. |
| 01:23–01:29 | Cobrar y limitar | Hospeda el agente en tu cuenta y cobra una mensualidad por el valor del problema. Demo de la app «levanta muertos» con 3 usos anónimos y 20 registrados al día. Límites de gasto en la API. |
| 01:29–01:37 | Cómo hablar con tus agentes | Logs leídos por Claude Code vía CLI. Memoria propia, no tu wiki. Scraping de Google Maps: worker con cron frente a rutinas de Claude Code. Terminal o app. |
| 01:37–01:42 | Primer worker de la comunidad | Sebastian Ross lo tuvo listo en 10 a 15 minutos. Dónde está Workers en el dashboard. OpenRouter pide al menos US$5. Forge rumbo al comprador 100. |
| 01:42–01:51 | Preguntas III | Llevar a tu GitHub el SaaS de WhatsApp. AgenticOS y Motor Agéntico. ¿GitHub es obligatorio? Comandos de Forge y su backend. |
| 01:51–01:54 | Antigravity | Extensiones de Claude Code y Codex en el mismo IDE; plugin para que Claude Code le pida segunda opinión a Codex. |
| 01:54–01:58 | Yonsmer: instalar Forge | Joaco explica Forge como repositorio plantilla con un alias. Video de Carlos para proyectos existentes. |
| 01:58–02:05 | Aaron: baneos en WhatsApp | Separar el número de prospección en frío. YCloud como BSP oficial. El embudo de baneo: número, portafolio comercial, cuenta de Facebook. Plantillas y verificación. |
| 02:05–02:13 | Juan Antonio: dónde viven los agentes | Las capas de un agente. Forge es de Carlos, no de Imperio. Marketplace. OS Agéntico y Motor Agéntico. Qué es un arnés. |
| 02:13–02:16 | Comprador 100 | Rodrigo Giudice gana la suscripción de por vida a Forge Cloud. Qué traerá Forge Cloud. |
| 02:16–02:27 | Angeline y demo de Joaco | Web de su hermana con tres agentes en paralelo y la plataforma de demos de chatbots para tiendas (respuestas +140 %). |
| 02:27–02:31 | Sebastian: integrar con su proyecto | Abrir un proyecto nuevo de auditoría y pedirle a Claude que cruce el repo con lo que ya tienes. |
| 02:31–02:37 | Cierre | Agradecimientos al chat, Hola del día siguiente, próximo tema por definir. |

## 4. El método paso a paso (para replicarlo)

### 4.1 Qué es un agente

| Pieza | Qué es | Ejemplos |
|---|---|---|
| Cerebro | Un LLM que razona y decide | Claude, GPT, Gemini, DeepSeek, GLM 5.2 o un modelo local |
| Manos | Herramientas (tools) | Agenda, CRM, base de datos, scraping |
| Bucle | Decide, llama una herramienta, procesa la respuesta y vuelve a decidir hasta armar una respuesta estructurada | — |

La frase clave: **un chatbot responde; un agente decide qué hacer y lo hace.** Ejemplo: alguien escribe «quiero una cita el jueves» a una clínica dental; el agente entiende que es un posible cliente, llama a la herramienta de calendario, ve que hay hueco, agenda y confirma.

### 4.2 El problema que resuelve

Con n8n, Make o Zapier construyes un flujo, lo entregas y a la semana el cliente te dice que dejó de funcionar: entras al editor, buscas el nodo roto y lo reconectas. Además, un flujo que te funciona a ti es difícil de entregar o compartir. La propuesta de Carlos:

- **Claude Code es el ingeniero:** construye, despliega, prueba y mantiene. Si algo se rompe, lee los logs y lo repara. Vale igual con Codex, OpenCode o Cursor: cualquier arnés de agentic coding.
- **Cloudflare es la casa:** Cloudflare Workers, US$5 al mes en el plan de pago, aunque se puede empezar gratis. El plan de pago da más ejecuciones al mes y crons más frecuentes.
- **OpenRouter es el cerebro:** cambias de LLM sin tocar tus endpoints.

### 4.3 ¿Cuál te conviene?

| | n8n / Make | Managed Agents (Anthropic) | Claude Code + Cloudflare |
|---|---|---|---|
| Cómo se construye | Arrastrando nodos o módulos | Programando desde cero | Hablándole a Claude en lenguaje natural |
| Mantenimiento | Manual | Manual, hay que entender el código | Claude Code lo lee y lo arregla |
| Costo | VPS para n8n; Make desde el plan gratis o el de US$10 | El más alto: solo modelos de Anthropic | US$5/mes + el LLM barato que elijas |
| Brilla cuando | El equipo no es técnico y edita visual; hay conexiones nativas (Gmail es mucho más fácil en Make) | Ya vives en el ecosistema de Anthropic | Quieres costo bajo, control y escalar |

Carlos sigue usando los tres. n8n tiene a favor que es visual, fácil para empezar y tiene una comunidad enorme; su techo es el VPS que mantener, que escalar con muchos usuarios se complica y que el mantenimiento sigue siendo manual salvo que armes alertas por API.

### 4.4 Por qué Cloudflare

- **Serverless:** no administras el servidor; corre en una red global.
- **Barato:** US$5 al mes con cientos de miles de ejecuciones. Carlos tiene unas 10 aplicaciones, 3 softwares y 5 sitios con ese mismo plan.
- **Durable Objects:** memoria propia del agente entre corridas, sin montar una base de datos aparte (en n8n tendrías que conectar un Postgres).
- **CLI (Wrangler):** Claude Code trabaja por línea de comandos y no necesitas tocar el dashboard. Cloudflare ofrece su propio skill para agentic coding.
- **Secretos encriptados:** API keys de OpenRouter, Resend o cualquier servicio, como en Vercel.
- **Seguridad:** firewall, CDN y R2 alrededor de los Workers.

### 4.5 Dos tipos de agente

| Tipo | Cómo se activa | Ejemplo de la clase |
|---|---|---|
| Webhook (reactivo) | Reacciona a un evento: un formulario, un pago, un clic | **Triaje de leads:** clasifica cada lead en caliente, tibio o frío, con urgencia y respuesta sugerida |
| Cron (proactivo) | Se despierta solo cada cierto tiempo | **Vigilante de menciones:** cada día busca en redes y noticias palabras clave (por ejemplo, «Imperio Agéntico») y te manda un resumen con enlaces |

Los dos se pueden vender como servicio: te conectas al formulario de cualquier cliente y procesas sus leads en tu Cloudflare, en lugar de construirle un agente dentro de su infraestructura.

### 4.6 La arquitectura cabe en tres cajas

1. **Entrada:** crons, webhooks, formularios o un chat.
2. **Procesamiento:** el LLM piensa y el Durable Object recuerda. Esta caja es la que hace que sea un agente y no un script.
3. **Salida:** notifica, guarda o actualiza un dashboard.

«Si sabes dibujar tu agente en esas tres cajas, Claude lo construye.»

**Lo que no va aquí:** nada que necesite mucho cómputo, como editar video en 4K. Estos agentes son entrada, procesamiento de texto y salida; por eso no tienes que pensar en CPU, RAM ni disco como en un VPS. Para los agentes de voz, que se verán más adelante, se usará Modal, que cobra el cómputo por minuto.

### 4.7 Costos del vigilante de menciones

| Concepto | Costo |
|---|---|
| Cloudflare Workers (plan de pago) | US$5/mes |
| LLM por OpenRouter | Centavos: la transcripción registra entre 0.005 y 0.007 por corrida, con un modelo barato (posiblemente Haiku) porque solo detecta palabras clave |
| Fuente de datos | NewsAPI.org, con API key gratuita y 100 consultas al día |
| **Total para un agente diario** | **De US$5 a 7 al mes, aproximadamente** |

### 4.8 Las plantillas por nicho del skill

| Nicho | Agente |
|---|---|
| Agencias | Cotizador automático y triaje de leads de formulario |
| Creadores | Ideas de contenido diarias: un brief de tu nicho cada mañana |
| E-commerce | Monitoreo de precios y stock, alertas cuando un competidor baja precios (ejemplo: tiendas de print on demand) |
| Marcas | Vigilante de menciones y reputación |
| Soporte | Clasifica tickets o emails por urgencia y sugiere respuestas |
| Servicios | Inmobiliarias y similares: captura y califica leads 24/7 |

### 4.9 El flujo completo con Claude Code

1. Le dictas a Claude Code lo que quieres (Carlos y Joaco dictan todo; recomiendan Whisper Flow, que tiene un mes gratis).
2. Claude te entrevista para aterrizar la idea.
3. Genera el código.
4. Lo prueba en local.
5. Lo despliega en Cloudflare.
6. Lo mantiene: le pegas el error y lo arregla; le pides cambios y hace un redeploy.

Todo eso está empaquetado en el skill `crear-agente-imperio`: al ejecutarlo te hace una pequeña entrevista y trae blueprints, referencias y walkthroughs. Lo único que te pide hacer a ti es iniciar sesión en Cloudflare, confirmar y pegar tu API key.

### 4.10 Paso a paso del triaje de leads

```bash
# 1. Entrar a la carpeta del agente (o abrirla en VS Code: File > Open Folder)
cd ~/Developer/.../demo-triaje-leads
ls        # lista carpetas
ls -la    # lista carpetas y archivos

# 2. Levantar el servidor local de Cloudflare (como npm run dev en Next.js)
npx wrangler dev          # queda en http://localhost:8787 → /form
# Ctrl+C lo detiene; la flecha hacia arriba repite el último comando

# 3. Iniciar sesión en Cloudflare (una sola vez; abre el navegador para autorizar)
npx wrangler login

# 4. Publicar en Cloudflare
npx wrangler deploy

# 5. Subir el secreto (te pide pegar la key y no se muestra)
npx wrangler secret put <NOMBRE_DE_LA_KEY_DE_OPENROUTER>
```

- **Preparar la casa (una vez):** crea una cuenta gratuita en `dash.cloudflare.com` (Carlos la conectó con GitHub), entra a Compute → Workers & Pages y define tu subdominio de `workers.dev`. Ojo: si ya tienes workers funcionando y cambias el subdominio, se rompen donde los tengas conectados.
- **La URL:** `<agente>.<tu-subdominio>.workers.dev`. Cada agente tiene su propio subdominio; también puedes conectar un dominio propio.
- **En el panel** ves versiones, deployments, requests, observabilidad, el trigger de cron, los secretos (encriptados, ni tú los ves) y el modelo en uso como variable, que puedes cambiar siguiendo la nomenclatura de OpenRouter.
- **Crons:** [crontab.guru](https://crontab.guru/) te traduce la expresión, aunque Claude Code la escribe por ti.
- **El localhost solo existe en tu computador:** si alguien abre `http://localhost:8787/form` desde otra máquina, no le va a cargar.
- **La terminal en la app de escritorio de Claude:** se abre la carpeta desde Code → nueva sesión → Local → abrir carpeta, pero la terminal solo se habilita después de mandar un primer mensaje. Por esa limitación, Carlos prefiere VS Code, donde la terminal está en el botón de arriba a la derecha.

### 4.11 Seguridad: que no te usen el agente de Wikipedia

- **El caso McDonald's:** se viralizó una captura en la que alguien le pidió al chat de la marca un código en Python antes de hacer su pedido, y el chat lo escribió. Si un chat está mal configurado, el riesgo va más allá del LLM gratis: con prompt injection alguien podría sacar código fuente o llegar a una base de datos.
- **Delimita el contexto:** describe qué hace tu negocio y qué temas puede tratar el agente (Daniel Kalasic, Aaron Torres y Juan García en el chat).
- **Rate limits:** limita el número de intentos sin importar el contenido. Por ejemplo, tres ejecuciones al día para un usuario anónimo y más para uno autenticado o de pago, según la IP. Carlos mencionó Upstash como plataforma conocida.
- **Prompt caching:** reutiliza respuestas a preguntas repetidas (un menú, por ejemplo) para no pagar cada llamada.
- **Límite de gasto en la API:** casi todas las plataformas te dejan poner un tope (por ejemplo, US$10). Si alguien se salta el rate limit, lo peor que pasa es que se cae el servicio, no que te llegue una factura de US$1.000.
- **Ejemplo real:** la app de Carlos para reactivar conversaciones muertas («levanta muertos») permite 3 usos gratis al día sin cuenta y 20 con registro, porque cada uso le cuesta LLM.

### 4.12 Cómo vender un agente como servicio

- Hospédalo en **tu** cuenta de Cloudflare: estás vendiendo el servicio.
- Cobra una **mensualidad** según el problema que resuelves y cuánto le duele, no según lo complejo que sea ni lo que te cuesta mantenerlo. Si hoy dos personas tardan cuatro horas al día en calificar leads, cobra en relación con eso.
- Tú te encargas del mantenimiento: es como rentar tu agente.

### 4.13 Cómo saber qué está haciendo tu agente

- Joaco lo explicó como una fábrica: diseñas al trabajador en tu computador con Claude Code y lo mandas a la fábrica (Cloudflare) con una tarea específica.
- Los **logs** los lee Claude Code por la CLI, igual que lee una ejecución fallida de n8n por su MCP.
- En una etapa temprana puedes pedirle al agente que registre cada ejecución (quién lo usó, input, output y hora) en un dashboard, Airtable o Google Sheets para auditar, y quitarlo cuando ya funcione como quieres.
- **Memoria:** el agente recuerda su propio contexto, pero no lee tu wiki. Lo que sí puede alimentarse de tu wiki es el Claude Code que lo construye y lo mantiene.

### 4.14 Worker de Cloudflare frente a rutinas de Claude Code

Para algo como scrapear Google Maps cada día, los dos caminos sirven:

- **Claude Code:** lo hace cuando se lo pides, salvo que configures una rutina en la nube. Además, todo lo que corre dentro del ecosistema de Anthropic (Claude Code, Managed Agents, rutinas) usa tu plan o la API de Anthropic, que es cara.
- **Worker de Cloudflare:** lo construyes con toda la potencia de Claude Code, pero lo despliegas en otra casa. Queda corriendo con su cron (una vez al día) o con un webhook (cada vez que llega un correo), y usa OpenRouter, que baja mucho el costo.

## 5. Prompts de la clase

En esta sesión no se mostraron prompts textuales: Carlos trabajó con el skill `crear-agente-imperio`, que hace la entrevista por ti. Estos prompts salen de lo que dijo en la clase:

**Crear tu primer agente con el skill** *(prompt sugerido a partir de la clase)*

```text
Usa el skill crear-agente-imperio. Quiero un agente de [webhook | cron] para [negocio].
Entrada: [formulario | webhook de n8n | cron diario a las 8:00].
Procesamiento: [qué debe decidir el LLM], con un modelo barato de OpenRouter.
Salida: [correo | Google Sheets | mensaje en Telegram].
Pruébalo primero en local con wrangler dev, después despliégalo en Cloudflare y dime
qué secretos tengo que subir. Agrega rate limit por IP y limita el contexto a mi negocio.
```

**Cruzar el repo de la clase con tu proyecto** *(dictado por Carlos a Sebastian Ross, reconstruido)*

```text
Estoy en una comunidad y me pasaron este repositorio: [URL del repo].
Analízalo y crúzalo con el proyecto que tengo en [ruta de la carpeta].
Dime cómo encaja y cómo podemos usar esta misma infraestructura para sacarlo
de mi computadora y tenerlo en la nube. Tráete solo lo que necesites.
```

Carlos recomendó correrlo en un proyecto nuevo (por ejemplo, «auditoría-agentes»), no en la sesión que ya está saturada, para no contaminar lo que tienes.

## 6. Participaciones y demos de la comunidad

- **Daniel Kalasic (miembro antiguo, programador):** sumó a la parte de seguridad que el problema de fondo es no decirle al chatbot qué hace tu empresa: si lo dejas general, acepta cualquier cosa. Contexto específico más rate limit evitan casos como el de McDonald's.
- **Sebastian Ross, primer worker en vivo:** con el repo recién compartido, desplegó su agente durante la clase en unos 10 a 15 minutos. Su resumen en el chat: arregló un error 500 (la API key no cargaba en local) reiniciando el servidor, protegió la key con `.gitignore`, subió el secreto con `wrangler secret put`, registró su subdominio gratis de `workers.dev` y probó en la nube con HTTP 200.
- **Aaron Torres, agentes de prospección en WhatsApp:** tiene un agente que busca prospectos en Google Maps y otro que los contacta, y preguntó si separar ese número del principal. Carlos le dio la razón (ver 7 y pregunta 30).
- **Juan Antonio Salazar Rodríguez:** compró Forge durante la clase y preguntó dónde viven los agentes de WhatsApp y qué es un arnés (pregunta 31 y sección 7).
- **Angeline:** quiere hacer una web con una aplicación y preguntó cómo la ayuda Forge. Le respondió Joaco con su demo.
- **Demo de Joaco con Forge:**
  - Para la web de la agencia de marketing de su hermana, Forge lanzó tres agentes en paralelo que hicieron tres versiones en minutos; ella eligió y mezcló.
  - Una plataforma que genera, en unos 15 a 20 minutos, una demo de chatbot para cualquier tienda (por ejemplo, de Shopify): un agente scrapea el catálogo, arma la base de datos y crea una landing con la imagen de la web real de fondo, versión móvil, precio y botón para agendar. Sirve para prospectar en frío. En una clínica de fertilidad que atiende la agencia, el agente de WhatsApp aumentó las respuestas en alrededor de 140 % frente al mes anterior. Tiene un panel de superadministrador con las tiendas, sus conversaciones y su estado.
- **Rodrigo Giudice, comprador 100 de Forge:** ganó la suscripción de por vida a Forge Cloud (ver 10).

## 7. Ideas y criterios que dejó la sesión

- **«Agents as a Service»:** igual que el SaaS, se viene vender agentes como servicio; esta fue la primera clase con ese enfoque.
- **Todo es código:** viva donde viva, un agente es código. Por eso Claude Code lo puede construir, probar, desplegar y reparar.
- **Lo construyes con Anthropic y lo hospedas fuera:** usas la potencia de Claude Code para construir, pero el agente corre en Cloudflare con un LLM barato de OpenRouter.
- **Combina en vez de elegir:** un agente de n8n puede delegar por webhook a un worker de Cloudflare un proceso que tarda varios minutos, para no tener el flujo esperando.
- **Hermes no es un chatbot de WhatsApp:** es un asistente personal muy potente, que puede programarse a sí mismo; exponerlo a conversaciones con clientes puede ser peligroso. Para atención a clientes, un agente específico. Sí puedes pedirle a Hermes que te ayude a optimizar las respuestas de tu agente de WhatsApp.
- **VPS preconfigurado con OpenClaw:** no se recomienda, porque después es más difícil instalarle n8n. Mejor un VPS KVM 2 de Hostinger y ahí instalar n8n y tu agente (Hermes u OpenClaw).
- **El embudo de baneo de Meta:** primero banean el número, luego el portafolio comercial y al final la cuenta de Facebook; en ese punto cambiar de número ya no sirve. Para prospección en frío, que sube los reportes de spam, usa un número separado del de tus clientes. A Meta no le gusta la prospección en frío.
- **YCloud es oficial (un BSP autorizado por Meta)** y baja el riesgo frente a Evolution API, que Carlos sigue viendo válida solo para uso personal. YCloud funciona con WhatsApp Business (coexistencia) o con la API, no con WhatsApp normal.
- **Mensajes masivos a clientes existentes:** no te banean, pero tienen que ir con plantillas aprobadas. Si mandas una plantilla aprobada como «utilidad» con una oferta, te pueden poner un strike. Un portafolio comercial verificado (constancia fiscal y comprobante de domicilio) tiene un límite de mensajes mayor.
- **Un agente tiene capas:** canal de comunicación (WhatsApp), lógica y base de datos. Cada una puede vivir en un lugar distinto (Cloudflare, n8n, VPS, Vercel con Supabase) según costo y modelo de negocio. El dashboard de agentes de WhatsApp de la comunidad vive en Vercel con Supabase, no en Cloudflare.
- **Arnés dentro de arnés:** Claude Code es un arnés; los modelos de Claude son LLMs; Forge es un arnés que corre dentro de Claude Code. Hay una clase anterior de Vibe Coding que desarma estos términos.
- **Productos de miembros:** Forge es de Carlos, no de Imperio. La comunidad invita a ofrecer productos y servicios propios en el marketplace del foro de Skool, idealmente con un beneficio para los miembros.

## 8. Preguntas del chat y respuestas

### Hermes, OpenClaw y arneses

**1. ¿Qué es Hermes? ¿Usa créditos de un LLM?** *(Sebastian Ross)*
Un arnés agéntico, fork de OpenClaw (que antes se llamó Clawdbot y Moltbot). Se instala en un VPS o en una Mac mini y funciona como asistente personal desde Telegram, WhatsApp o Discord: revisa tus correos, tu calendario, prepara respuestas u orquesta a Claude Code. *(Carlos)* Joaco compartió el video de Benja sobre sus casos de uso. Sí usa créditos de un LLM *(Raul Pacheco)*, o tu suscripción de ChatGPT. *(Joaco)*

**2. ¿Cuándo Hermes y cuándo la app de Claude?** *(Gerardo Reyes)*
Hermes está encendido 24/7 y lo usas desde el teléfono por Telegram; Claude Code suele usarse desde el computador. Se pueden mezclar: que Hermes ejecute Claude Code. *(Joaco)*

**3. Para un asistente de WhatsApp que gestiona citas y presupuestos, ¿Hermes con skills o un agente específico?** *(José Rafael)*
Un agente específico. Hermes es demasiado para eso, no está hecho para hablar con terceros y exponerlo puede ser peligroso. *(Joaco, Carlos)*

**4. ¿Hermes puede monitorear lo de mis clientes?** *(Ricardo Kerber)*
Sí, conectándolo a un CRM. *(Joaco)*

**5. ¿Hermes tiene su propio arnés? ¿Le puedo configurar otro?** *(Sergio)*
Sí, le puedes instalar Claude Code dentro. *(Joaco)*

**6. ¿Por qué Cloudflare y no OpenClaw? ¿Cloudflare es otro sistema como n8n?** *(Rene Salas, Andrés Pintor)*
Son cosas distintas *(Juan García)*: OpenClaw es un arnés agéntico como Hermes, mucho más potente que un agente de Cloudflare. Cloudflare sí es una alternativa a n8n para alojar agentes. *(Joaco)*

### Cloudflare, costos y elección de plataforma

**7. ¿Cuántos agentes incluye la versión más económica de Cloudflare?** *(Ángel Zinsel)*
No hay límite de agentes; lo que cuenta es cuánto cómputo consumen. *(Carlos)*

**8. ¿Cuánto cuesta tener un agente corriendo 24/7?** *(Bryan G., Karla González)*
US$5 al mes de Cloudflare *(Pequeño Saltamontes, Joaco)*. El LLM depende del modelo *(Miguel Lopez)*; para el vigilante de menciones son centavos por corrida. *(Carlos)*

**9. Para proyectos corporativos muy exigentes en seguridad, ¿n8n, la API de Anthropic o Claude Code + Cloudflare?** *(David Escobar)*
Descartaría n8n. Cloudflare tiene una capa de firewall muy fuerte y casi todo internet está detrás de Cloudflare. Si el corporativo ya trabaja con Anthropic, conviene usar sus Managed Agents. *(Carlos)*

**10. ¿En qué casos conviene n8n?** *(Karla González, Eduardo Salazar)*
Cuando el equipo no es técnico, quiere editar visual o necesitas conexiones nativas fáciles. Es fácil de empezar y depurar, y tiene muchos recursos y skills en la comunidad. *(Carlos)*

**11. ¿Vale la pena el VPS de Hostinger preconfigurado con OpenClaw?** *(Aaron Torres)*
No se recomienda: el VPS queda ocupado con OpenClaw y después es más complejo instalar n8n. Mejor un KVM 2 y ahí instalar tu agente. *(Joaco)*

**12. ¿Cómo saber qué hardware necesita un agente?** *(Leyvi Cauich)*
En Cloudflare no aplica: se encarga de todo y pagas por ejecuciones. Solo evita agentes pesados, como edición de video en 4K. *(Carlos)*

**13. ¿Sí o sí debo pagar OpenRouter? ¿En qué plan de Cloudflare se despliega?** *(Sebastian Ross, Miguel Lopez)*
En OpenRouter tienes que cargar al menos US$5. Tiene modelos gratuitos, pero son menos potentes y más lentos. Hay un video de Benja en la comunidad sobre cómo crear la cuenta y sacar la key. *(Carlos)* Los US$5 al mes son de Cloudflare. *(Juan García)* Para Cloudflare: crea la cuenta, entra a `dash.cloudflare.com` y ve a Compute → Workers; el paso a paso está en la guía. *(Carlos)*

### Construir y operar los agentes

**14. ¿Cómo es el proceso para crear un agente y dónde lo encuentro después? ¿El agente de Claude Code vive en mi computador y el de Cloudflare en Cloudflare?** *(Alfredo Mota, Sergio)*
Correcto. Un agente de Claude Code es el que abres en tu computador; los agentes de esta clase viven en Cloudflare y se usan por webhooks, crons o formularios. No los vas a ver dentro de Claude. *(Carlos, Joaco)*

**15. ¿Hay un skill para crear agentes? ¿Dónde están las plantillas?** *(Alfredo Mota, david, Fernando)*
Sí: el repo `crear-agente-imperio`, que Carlos compartió en el chat. También queda en los recursos de la grabación. *(Carlos, Joaco)*

**16. ¿Cómo me comunico con mis agentes y veo qué hacen?** *(Alfredo Mota)*
Por los logs, que Claude Code lee por la CLI de Cloudflare. Al principio puedes hacer que registren cada ejecución en un Google Sheets o Airtable. *(Carlos, Joaco)*

**17. ¿Estos agentes tienen memoria? ¿Se alimentan de mi wiki?** *(Bryan G.)*
Tienen memoria de su propio contexto, no de tu wiki. El Claude Code que los construye sí puede usar tu wiki. *(Carlos)*

**18. ¿Para scrapear leads de Google Maps alojo un agente en Cloudflare o basta un loop en Claude Code?** *(Kevin Santa Cruz)*
Las dos sirven. El worker queda corriendo con cron o webhook y usa un LLM barato; Claude Code lo hace cuando se lo pides o con una rutina, pero con el costo de Anthropic. *(Carlos)* Define límites de búsqueda (palabras, zonas, cantidad y tiempo): Aaron dejó uno corriendo con Apify y se le acabó el saldo, así que le agregó un disparador manual configurable. *(Aaron Torres)*

**19. ¿Puedo crear un agente que haga mantenimiento a mi VPS?** *(Vicente Vallés)*
Sí, con las herramientas correctas. *(Carlos)*

**20. ¿Sirve para calificar por WhatsApp o Instagram leads de una mentoría high ticket? ¿Hay agentes para WhatsApp?** *(Sebastian Ross, David Escobar)*
Estos son para tareas específicas. Monta tu agente de WhatsApp aparte (con el curso del dashboard o con n8n) y que llame a este agente por webhook para calificar al lead; luego tu agente decide si le manda el enlace para agendar o lo deriva. *(Carlos)* WhatsApp o Telegram son canales que pueden llamar al agente. *(Juan García)*

**21. No me abre `http://localhost:8787/form`.** *(Sebastian Ross)*
Es un servidor local: solo existe en el computador de quien lo levantó. Tienes que hacer tú los pasos. *(Joaco)*

**22. ¿Qué es mejor: la terminal, VS Code o la app de escritorio? ¿Por qué ejecutar comandos en la terminal y no en el chat de Claude?** *(Marcos Ramírez, Alfredo Mota, Jesus, Gregorio Centurion, Cristobal Hernandez)*
Es lo mismo; depende de la comodidad. Juan García trabaja en Claude Desktop y Miguel Lopez se pasó a VS Code y no volvió. *(chat)* La terminal le pesa menos al computador que varias ventanas de VS Code, pero exige saber algunos comandos. *(Joaco)* Puedes pedirle a Claude que ejecute el comando, pero en la terminal te ahorras tokens *(Juan García)*; la terminal da más flexibilidad pero pide más conocimiento. *(Daniel Kalasic)* Antigravity es básicamente lo mismo que VS Code. *(Carlos, Joaco)*

**23. ¿Puedo usar Antigravity con Gemini y las extensiones de Codex y Claude Code para ampliar límites? ¿Y OpenRouter?** *(Oscar Zap)*
Sí, puedes trabajar con los dos arneses en paralelo sobre el mismo repositorio, pero no comparten contexto, así que cuida que no se pisen. Es buena práctica usar uno para revisar al otro, por ejemplo en ciberseguridad, rate limits o llaves expuestas en el frontend. *(Joaco)* Hay un plugin de Codex que corre dentro de la extensión de Claude Code para pedirle una segunda opinión; se vio en una sesión anterior. *(Carlos)*

### Seguridad

**24. ¿Qué pasa si alguien entra a hacer travesuras con el agente, por ejemplo uno que vende empanadas?** *(Gerardo Reyes)*
Limita el contexto al negocio y los temas que puede tratar *(Aaron Torres)*, filtra ciertas frases *(Juan García)* y limita el uso por cliente *(Juan García)*. Carlos confirmó todo y agregó prompt injection, rate limits por IP y prompt caching (ver 4.11). *(Carlos, Daniel Kalasic)*

**25. Un rate limit afecta la experiencia de alguien realmente interesado. ¿Y si cuento tres mensajes fuera de contexto y ahí aplico el límite?** *(Gerardo Reyes)*
Carlos mostró su app «levanta muertos», que hace justamente eso: 3 usos gratis al día sin cuenta y 20 con registro. Además, pon un límite de gasto en tu API key. *(Carlos)*

### Vender agentes

**26. Si vendo estos agentes, ¿le creo una cuenta de Cloudflare al cliente o los alojo en la mía?** *(Leyvi Cauich)*
En la tuya, si vendes el agente como servicio, y cobra una mensualidad según el valor del problema que resuelves. *(Carlos)*

### GitHub, SaaS de WhatsApp y otros recursos de la comunidad

**27. Instalé con un clic el SaaS de WhatsApp, no quedó en mi GitHub y en Vercel me lleva al repo de Carlos. ¿Cómo lo paso a mi GitHub sin empezar de cero?** *(Maximiliano Balladares)*
Pídele a Claude Code que cree un repositorio remoto en tu GitHub con el código que tienes en local. Luego, en Vercel, conecta el proyecto al nuevo repositorio y revisa los secretos; si son los mismos, no cambias nada. Con el repo conectado, cada push a main se despliega solo; sin él, cada cambio exige un redeploy manual. *(Carlos)*

**28. ¿GitHub es obligatorio?** *(Rocío Pollo Martín, Rosy Jimenez)*
No, pero es muy recomendable para versionar lo que construyes, y es gratis. Hay una clase de GitHub en la comunidad. *(Joaco, Carlos)* Necesitas una cuenta para guardar tus repos. *(Bryan G.)*

**29. ¿Has pensado en un AgenticOS para controlar visualmente Claude, Codex, OpenRouter, Hermes, MCP y APIs centralizados?** *(José Rafael)*
Lo pensó y empezó uno, pero no lo terminó; sería algo parecido a Paperclip. Lo más cercano es el Motor Agéntico de la comunidad, open source, que ya incluye OpenClaw, Claude Code y Hermes, y al que se le pueden sumar módulos. Usarlo con un Hermes en un VPS o en una Mac mini es posible, pero más técnico: hay que conectarse por SSH y sincronizar archivos. *(Carlos)*

### WhatsApp

**30. ¿Conviene separar el número del agente que capta leads en frío del número principal con clientes?** *(Aaron Torres, por micrófono)*
Sí, es un análisis muy acertado (ver 7: embudo de baneo, YCloud, plantillas y verificación del portafolio). Ojo con rotar números: si banean el portafolio o la cuenta de Facebook, cambiar de número ya no sirve. *(Carlos)*

**31. ¿Los agentes de WhatsApp viven en Cloudflare?** *(Juan Antonio Salazar Rodríguez)*
Viven donde quieras: el canal, la lógica y la base de datos son capas separadas. Carlos no ha montado agentes de WhatsApp en Cloudflare, pero tu agente de WhatsApp puede llamar a workers para procesos largos. *(Carlos)*

**32. ¿Qué uso en lugar de Evolution API? ¿Y para leer grupos de WhatsApp?** *(Carlos Andrés Pérez Olmos, Jose C)*
En la comunidad se recomienda YCloud *(Miguel Lopez)*. YCloud no lee grupos; Joaco confirmó que eso no es posible. *(Joaco)*

**33. ¿Alguien hizo un chatbot de WhatsApp conectado a Odoo?** *(José Ignacio Ronda L.)*
Maximiliano Balladares recomendó el SaaS de Carlos con YCloud. Joaco sugirió buscar en el OS Agéntico y dijo que le interesa explorar Odoo. *(chat, Joaco)*

### Forge

**34. ¿Qué es Forge? ¿Es pago único? ¿Sigue aceptando usuarios? ¿Sirve en dos cuentas de Claude?** *(Sebastian Ross, Jesus, Yani Acevedo, Sergio Cuitiño, Miguel Lopez)*
Un arnés de Carlos para crear aplicaciones con buenas prácticas y un stack recomendado; Carlos compartió un post con testimonios y un video de 5 minutos. Por ahora es un pago único y te lo quedas. Seguirá aceptando usuarios después de los 100 primeros y funciona en todas tus cuentas de Claude. *(Carlos)* Con descuento para la comunidad en lafragua.dev/imperio. *(Juan García)*

**35. ¿Cómo se instala Forge? ¿Sirve para un proyecto ya empezado?** *(Yonsmer Hernandez, por micrófono; Winston Márquez)*
Es un repositorio (carpetas con instrucciones, agentes y skills) que descargas como plantilla. Un alias en la terminal lo trae a la carpeta de cada proyecto nuevo y te hace preguntas para planear antes de construir. *(Joaco)* Para proyectos existentes, Carlos dejó un video en YouTube. Hoy Forge tiene dos comandos: `/auditar`, para revisar un proyecto al empezar, y otro que la transcripción registra como «/temple» (posiblemente `/templar`), para revisar escalabilidad, vulnerabilidades, seguridad y errores antes de salir a producción. *(Carlos)*

**36. ¿Forge usa Postgres además de Supabase?** *(Eduardo)*
Viene configurado con Supabase o InsForge como backend as a service; los dos son Postgres. Puedes usar lo que quieras, pero Forge te recomienda con qué stack quedarte. *(Carlos)*

**37. ¿Sirve Forge para mejorar un prototipo que ya venía avanzando?** *(Sebastian Ross)*
Sí. Joaco lo usó así: revisa el proyecto y propone mejoras. *(Joaco)*

### Otros temas

**38. ¿Cómo reviso contratos en PDF sin gastar tantos tokens?** *(Cristobal Hernandez)*
Convierte el PDF a Markdown con MarkItDown, de Microsoft, que configuras con tu agente. *(Aaron Torres)* Lo ideal es trabajar el texto en `.md`; pregúntale a Claude por las ventajas frente al PDF. *(Joaco)*

**39. ¿Qué alternativas hay a Whisper Flow para dictar?** *(chat)*
Handy, gratuita *(Ricardo Kerber)*, y otra que la transcripción del chat registra como «Vowen» *(carlosperez)*. En Mac puedes configurar el dictado con un botón *(Juan Antonio Salazar Rodríguez)*.

**40. ¿La clase queda grabada? ¿Dónde están la presentación y los recursos? ¿Cuántas sesiones incluye la membresía?** *(Felipe, Marco Rivas, Alex Pérez, Tadeo, jairobuenaventura)*
Sí: en el módulo de Vibe Coding del Classroom, con un post de recursos *(Joaco, Miguel Lopez)*. Carlos sube la presentación y los regalos en su post y al pie de la lección. La membresía incluye todas las sesiones. *(Joaco)*

### Preguntas que quedaron sin responder en vivo

- ¿Cómo hacer que estos agentes sean marca blanca? *(emilianolagunesr8961)*
- ¿Hermes se puede configurar como multi-tenant para varios clientes? *(Sergio)*
- ¿Cuántos agentes aguanta una Mac mini M4 de 16 GB? *(Juan Antonio Salazar Rodríguez)*
- ¿Conviene diagramar en n8n y luego pasarlo a código para escalar? *(Gerardo Reyes)*
- ¿Qué significa que en un VPS «con muchos usuarios» se complica: muchos agentes o muchos usuarios interactuando? *(Xavi Giménez)*
- Para marketing (tendencias, copy, videos, carruseles, publicación, media buying, reportes), ¿un agente o varios? *(José Carlos Hernandez)*
- Para renovar webs, reservas y redes de restaurantes y hoteles, ¿son dos proyectos en Claude? ¿Cómo trabajo imágenes? *(Sergio Cuitiño)*
- Si el agente queda conectado a OpenRouter con otro LLM, ¿eso lo configura el skill? *(Fernando López)*
- ¿Es más barato procesar PDFs con Cloudflare que con Claude? *(Vicente Vallés)*
- ¿Dónde encuentro el plugin de Codex para Claude Code? *(Isaac)*
- ¿Conviene Telegram para quienes ya son clientes? *(Gerardo Reyes; Aaron comentó que de cada 50 clientes solo 8 usan Telegram)*
- ¿Cuánto demora la verificación de Meta? *(Eduardo Hernandez)*
- ¿Forge tendrá actualizaciones gratis o habrá que comprar la nueva versión? ¿Sirve para agentes o solo para apps? *(Leonardo Sarmiento, Gregorio Centurion)*
- ¿Por qué el nivel de Skool no coincide con el del OS Agéntico? *(Fernando López; Joaco quedó en revisarlo con los Cordero)*

## 9. Recursos mencionados

- [Presentación de la clase](https://presentacion-cloudfare.vercel.app/#1) · [Skill `crear-agente-imperio`](https://github.com/Carlos-Dominguez-faber/crear-agente-imperio/tree/main)
- [Dashboard de Cloudflare](https://dash.cloudflare.com/) · [crontab.guru](https://crontab.guru/) para expresiones de cron
- [Upstash](https://upstash.com), para rate limits (compartido por Juan García)
- [App «levanta muertos» de Carlos](https://revive.carlosdominguez.com.mx), ejemplo de rate limit
- [MarkItDown](https://github.com/microsoft/markitdown), de PDF o DOC a Markdown (compartido por Aaron Torres)
- Forge: [página con descuento para la comunidad](https://www.lafragua.dev/imperio) · [post «qué es Forge»](https://www.skool.com/imperio/tienes-la-idea-la-ia-te-da-codigo-y-aun-asi-llevas-semanas-sin-avanzar) · [video: instalar Forge y usarlo en un proyecto existente](https://youtu.be/624nYCYFams)
- Clases de la comunidad: [video de Hermes](https://www.skool.com/imperio/classroom/918c2c3b?md=a5bf98d838c7440098999b9f7886fce4) · [clase de GitHub](https://www.skool.com/imperio/classroom/6e17d0fa?md=9d24b41d270847fb813718e26d5b9386) · [clase sobre arneses](https://www.skool.com/imperio/classroom/6e17d0fa?md=c972a21d05d04cbeb9b13bf5fb1f09de)
- Mencionados sin enlace: OpenRouter, Wrangler, Durable Objects, NewsAPI.org, Vercel Drop, Whisper Flow, Handy, Modal, Paperclip, Motor Agéntico, OS Agéntico, YCloud, Evolution API, Supabase, InsForge, Apify, Resend, el video de Benja sobre OpenRouter y el curso del dashboard de agentes de WhatsApp

## 10. Anuncios y compromisos

- **Recursos:** Carlos publica un post con la presentación y el skill, que también quedan al pie de la lección en el Classroom. El repo se compartió en el chat durante la clase.
- **Forge, 100 fundadores:** al llegar a 100 compradores, Forge evoluciona a **Forge Cloud** (opcional para quienes ya lo tienen): un panel con marketplace para que los miembros vendan módulos y desarrollos, la planeación y el «crisol» en la nube con los costos absorbidos por Carlos, y acceso a su segundo cerebro (código, clases, sesiones y prácticas indexadas), en distintos niveles. **Rodrigo Giudice fue el comprador 100** y ganó la suscripción más alta de por vida. Al cierre, Carlos contó 103 compradores.
- **Sorteo:** Carlos hará un en vivo en su Instagram con un sorteo y más premios.
- **Agentes de voz:** se verán en una clase próxima, con Modal (pago por cómputo por minuto).
- **Taller de OBS:** Joaco adelantó en el chat que se viene.
- **Hola del jueves 2 de julio:** sesión de bienvenida con Joaco, a la que también se suma Carlos.
- **Próxima semana:** tema por definir; Carlos podría tomar el segundo lugar de la votación. Probablemente vuelva Fable 5 (la transcripción registra «fable 5 sonetos», posiblemente Fable 5 y Sonnet 5).
- **Ideas de la comunidad:** un post o sesión de buenas prácticas para crear agentes *(Aaron Torres)*, un curso de Cloudflare *(Yani Acevedo)* y una clase de OpenRouter *(Rodrigo Giudice)*.

## Anexo A. Transcripción completa

[00:00:07] Joaco Malig: Y A, y no, no, no. y a en el no, no

[00:01:07] Joaco Malig: que no, y en en la en el No, ¿no? Y en cómo están familia. ¿cómo están amigos amigas? Espero que se encuentren demasiado bien con muchas ganas de una sesión que se viene buenísima, Una sesión que sí espera espera porque la vimos hace mucho tiempo. Hoy vamos a profundizar con todo. Ya saben, hay una votación. Carlos, nuestro querido Crack en Bytecoding, estuvo compartiendo varias ideas y hay una que es la ganadora. Por lo tanto, vamos a ir con eso. No sé si la leyeron a ver, cuénteme en el chat quienes están aquí conectados mientras yo paso a nuestro buen amigo Carlos, amigo mío, ¿cómo te encuentras el día de hoy, cómo estás.

[00:02:04] Carlos Dominguez: Cómo estamos buenos días Muy bien feliz por la victoria ayer de México.

[00:02:09] Joaco Malig: Felicidades. Fue impactante. Dos, 0 ¿Fue o no.

[00:02:13] Carlos Dominguez: Sí.

[00:02:15] Joaco Malig: Bueno, si venimos amigos desde Ecuador, un abrazo también para ellos.

[00:02:19] Carlos Dominguez: Sí.

[00:02:19] Joaco Malig: Pero bueno, así es el fútbol. Así es el deporte, amigos solo porque puede que haya muchas personas nuevas. Ya saben, hemos tenido semanas intensas de aterrizaje, no de nuevo, integrantes de la comunidad. Les contamos que estas sesiones de bycoding buscan ser un espacio muy práctico para poder ir profundizando en ciertas temáticas específicas de la mano de todo el conocimiento que tiene nuestro buen amigo Carlos y yo aquí como copiloto, muy atento a todas las preguntas que tengan en el chat, pues lo mismo tenemos un un pedido siempre muy importante. Lo repetimos cada vez en cada sesión de zoom, y es que puedan actualizar su nombre. Es muy importante que tengan el mismo nombre que tienen ene en Zoom, para para lo cual los invitamos a que se acerquen en la barra de Zoom Chequeen si en participantes. El nombre que tienen es el correcto o el mismo que el que usan en School. De esa forma, las preguntas que van a ir apareciendo en pantalla o los que vamos a ir mencionando a lo largo de esta sesión. Sabemos de que desde que vienen ¿de acuerdo? Así que dicho eso, vámonos con una preguntita: Siempre nos gusta saber de qué parte se están conectando. sobre todo quiénes son nuevos. Queremos saber de qué parte se están uniendo a esta tremenda clase. Así que acércate al chat, cuéntanos de qué parte de qué ciudad de qué país te estás uniendo? Tenemos, por ejemplo, a Miguel López desde Guadalajara, México, un compatriota tuyo. Tenemos también a Mauricio, otro compatriota Carlos. tenemos también a Santiago de Colombia a Carlos. Desde Buenos Aires tenemos a Rocío Barcelona, Ángel desde España, Pedro que desde Colombia. Tenemos también a Winston de la Sirena Gregorio de Vanesa, España. primera sesión de Fernando López, bienvenido amigo desde Madrid, España. Tenemos a Xavi. Desde Barcelona, Cataluña. perfecto emiliano desde ciudad de México, Felipe desde Santiago de Chile, Wilson desde Chile, también e B. Desde Paraguay Mallorca. Desde allá. Leslie: estamos repartidos, impresionante lo que se viene y obviamente imperdible, nuestro buen amigo. Carlos. Yo hoy yo soy de Chile, por si acaso, pero hoy estoy en un lugar diferente. Por eso no estoy en mi estudio.

[00:04:49] Carlos Dominguez: No amigo, para que salga en el mapa.

[00:04:51] Joaco Malig: Bueno, ya voy a sacar el mapa, pero si estamos cambiando de set, pero muy, muy entusiasmados con la sesión que se viene hoy. saben o no en el chat, a ver quién se la juega, de qué. Se viene esta sesión a ver si estuvieron atentos a la publicación de nuestro buen amigo Carlos Perfecto. Están atentos. Hay varios que estén atentos a tus publicaciones, y yo creo que esa es una de las recomendaciones clave. Las doy cada vez que tenemos la sesión de olas, denle seguir el profile al perfil de Carlos. De esa forma van a integrarse las notificaciones que perdón van a recibir notificaciones de los mensajes que vayan publicando. Efectivamente, lo que se viene hoy día es de agentes, Así que amigos. vámonos con todo. Yo voy a estar bien bien atento aquí, los invitamos a que si dejan alguna pregunta, por favor, ojalá con la mayor cantidad de antecedentes para que podamos responderla de la mejor forma posible y.

[00:05:55] Carlos Dominguez: Gracias.

[00:05:56] Joaco Malig: Vamos, entonces.

[00:05:57] Carlos Dominguez: Voy a probar algo diferente hoy. Por favor, dime si si funciona dame un segundo porque.

[00:06:11] Joaco Malig: Y no.

[00:06:12] Carlos Dominguez: Y miedo.

[00:06:13] Joaco Malig: Dice Juan García.

[00:06:15] Carlos Dominguez: Quiero quedarme piñado yo en en pantalla principal.

[00:06:20] Joaco Malig: Perfecto.

[00:06:20] Carlos Dominguez: Porque voy a probar algo y me.

[00:06:25] Joaco Malig: No lo lo.

[00:06:28] Carlos Dominguez: Estoy jugando. Estoy jugando. Vamos a ver.

[00:06:30] Joaco Malig: Corrido normales. Al final no te está cracheando.

[00:06:32] Carlos Dominguez: No amigo me está crackhando. Tengo que improvisar. Pero bueno.

[00:06:36] Joaco Malig: De que.

[00:06:36] Carlos Dominguez: Me dicen, si funciona, esto funciona, ¿verdad?

[00:06:41] Joaco Malig: Sí está con un zoom que.

[00:06:43] Carlos Dominguez: Okay Okay Okay Okay. Ya sé por qué es lo corrijo en un segundo y.

[00:06:52] Joaco Malig: Dicen por ahí Si hace un tiempo intentamos armar algo, pero el computador nuevo, el Mac, nuevo de mi amigo Carlos No. Siguió tan bien con o B. S. Así que vamos a ver qué.

[00:07:05] Carlos Dominguez: De en.

[00:07:05] Joaco Malig: Grabando amigo.

[00:07:08] Carlos Dominguez: Tú, tú, tú. Ahí ya se ve, correcto o no.

[00:07:11] Joaco Malig: No el encuadre centrado fue solamente tu cámara.

[00:07:16] Carlos Dominguez: No entiendo por qué le metes este zoom. Yo creo que.

[00:07:25] Joaco Malig: Vamos a tener que volver a lo clásico amigo. No se.

[00:07:32] Carlos Dominguez: Yo creo, está muy raro, porque yo lo veo bien. Ahí está.

[00:07:37] Joaco Malig: Ahí. Sí.

[00:07:38] Carlos Dominguez: Lo veo.

[00:07:39] Joaco Malig: Está viendo.

[00:07:40] Carlos Dominguez: De todo, serían presentación. Me voy. Yo le puedo regresar entonces Acá y me has hecho.

[00:07:52] Joaco Malig: Va mucho mejor. Solo una una observación. Habitualmente, cuando hacemos esta compartida tipo sharescreen, pero con cámara virtual. A veces te voy a avisar. Ahora se está viendo bien, pero a veces se puede pixelar un poco.

[00:08:07] Carlos Dominguez: Okay Okay, me dices, y si no regresamos. Y ahora estamos en el.

[00:08:11] Joaco Malig: Y te diría, cierto equipo, estamos ahí se entiende. Se lee.

[00:08:15] Carlos Dominguez: Okay.

[00:08:16] Joaco Malig: Vamos, Vamos con todo.

[00:08:19] Carlos Dominguez: Okay Okay Okay. Muy bien.

[00:08:23] Joaco Malig: Oye sí, importante aclaración. Ahí vayan interactuando también con los emojis. Y ahí como están recibiendo aplausos de esta Upreads. Que estamos viendo.

[00:08:34] Carlos Dominguez: ¿por qué lo quieres hacer así? Porque me permite. Entonces, ver todo. Permite ver el zoom. ¿me permite ver mi pantalla me permite verme A mí, me permite estar con la presentación y aparte, me permite hacer cositas como estas que voy a ir haciendo en pantalla.

[00:08:48] Joaco Malig: Es que.

[00:08:49] Carlos Dominguez: Entonces el interactivo a.

[00:08:53] Joaco Malig: Aplauso mi amigo.

[00:08:55] Carlos Dominguez: Hoy no se me va a olvidar. Lo hemos hablado en varias sesiones. Déjame tomar una foto para mis redes sociales.

[00:09:00] Joaco Malig: Eso lo teníamos.

[00:09:01] Carlos Dominguez: Salgan ahí, sonrían y listo, lo.

[00:09:09] Joaco Malig: Caso.

[00:09:10] Carlos Dominguez: Ahora Sí, no se me olvidó. Hice mi.

[00:09:11] Joaco Malig: Domínguez, punto dev para que lo para que para que lo sigan o lo etiqueten se agradece ahí por compartir los que tengan Instagram. Bienvenidos! Vamos.

[00:09:24] Carlos Dominguez: Muy bien. Entonces, la clase de hoy, ¿cómo crear agentes con I a de manera eficiente, a clientes, agentes que sí funcionen agentes que no sean de cartón, como leí ahí. Y vamos a ver hoy una metodología nueva. ¿qué es lo que vamos a ver hoy. Vamos a ver agentes que sean directamente de Cloud Truye Cloud, Fer Aloja y tú Eliges, el L. M. Que quieras lo vamos a hacer con Open Router. Y como pueden ver aquí en la pantalla, estos agentes van a ser desde 5 dólares al mes. Eso es opcional. Te da un poquito extra esos 5 dólares al mes. Eso se paga con Clowser, pero lo podemos hacer completamente gratis para iniciar y hacer todas las pruebas. Entonces, ¿qué quiere decir? Vamos a usar Cloudcode, que va a ser ingeniero. Vamos a hablar con él nos va a explicar todo. Vamos a hacer el diploy. Digamos, vamos a subir los agentes para que queden en la nube operativos utilizando cloudfare con algo que se llama Cloudfer Workers. La primera vez que lo introducimos en la comunidad, y tú puedes configurar tu agente de diferentes maneras, agentes de Chrome. ¿qué quiere decir que cada cierta hora o cada cierto tiempo se ejecuten agentes de webfoook, agentes que estén en algún chat, etcétera. Entonces, esta es una forma de hacer un deploy muy rápido de agentes para que queden 100 por 100 operativos. Y tú ya decides si lo usas para ti. Si ofreces este servicio es algo que vamos a empezar a hablar mucho amigos van a empezar a escuchar cada vez más en la Comunidad. Espero que lo hayan ya lo hayan escuchado. El término de Agends Assacervices. Cuantas veces hemos escuchado el software Assa Services, el famoso Sas.

[00:11:01] Joaco Malig: Y es.

[00:11:02] Carlos Dominguez: Y lo que se viene es el Agen Sos a Service. Así que esa va a ser la primera clase de agentes como un servicio. Ustedes van a poder crear agentes, hacer el diploy de agentes y vender inclusive esto como un servicio directamente.

[00:11:18] Joaco Malig: Perfecto. Te puedo hacer una pregunta que la la la hacen bastante. Tú lo sabes, en las sesiones de hola y y siento que hace que esté un poco manoseado este concepto de agente. Quizás viene más adelante en tu presentación. No lo sé, Pero ¿qué es un agente? ¿cómo se define la gente.

[00:11:36] Carlos Dominguez: Un té, no estaba listo, Pero si me das 2 min, puedo poner.

[00:11:45] Joaco Malig: Me encanta.

[00:11:47] Carlos Dominguez: Tu tu tu y ahorita, aprovechamos ya que estamos. Acá y es algo que me puedo reventar muy rápido gentes imperios. Claro, déjame ver si es esto. Esas que aquí vamos adaptando, improvisando. mira nada más. Lo que tengo listo.

[00:12:12] Joaco Malig: No te la puedo creer. Ese fue duermes. Estoy adivinando ya. Buenísimo. Quién son los agentes. Se actualizó en tiempo real. Amigos. tenemos Acá un experto ya en o B. S. Me encanta. Me encanta.

[00:12:30] Carlos Dominguez: Manhat lo mencionó en un vídeo, y creo que esa fue la clave de cuando migramos de imperio digital imperio agéntico y para los que son nuevos, a lo mejor, pues ya lo conocen como tal, como imperio genético. Pero hace unas semanas que es amigo. Un mes más o menos que emigramos.

[00:12:48] Joaco Malig: Quizá un poco más por ahí.

[00:12:50] Carlos Dominguez: Bueno, cambiamos siempre digital, pero hay gente que porque al final la palabra de agente es aquel que va y y hace no. Entonces esto no me voy a ir a fondo, porque eso es un slide que tenías preparado para otro momento, Pero vamos a hablar simplemente muy rápido, porque es una pregunta que hemos visto mucho: no definir qué es un agente, Y obviamente, los la gente se con se comporta o o tiene 3 piezas, no el cerebro que en este caso es un L Lm: que tú puedes conectar el que tú quieras puedes utilizar un L L M: local. Puedes utilizar un L. L, M de Targ: P, T, de Open, ya puedes utilizar Cloud Deepy. Los modelos chinos que hemos visto mucho. G. L. M. Cinco 2, que tenemos un vídeo en la en la comunidad. Y obviamente tiene eso. Le hace que tenga un cerebro que pueda razonar y pueda decidir, tiene manos qué quiere decir que tiene tools, o sea, herramientas. Por ejemplo, una agenda, un C. R. M. Se conecta a una base de datos, puedes crapear, puede hacer cosas por ti y, obviamente, un bucle que que decide que al final es la pieza que que cambia todo, porque tú, le paso una instrucción, la procesa en su cerebro con sus Lm. Puede mandar a llamar herramientas. No funciona la herramienta. Entonces entra un bucle. Voy y hago esa otra cosa. Ya me regresó La información que quería. La vuelvo a procesar con mi cerebro. ¿para qué me pidió esta persona esa información o qué quiere que hiciera esto? Voy y mando llamarme a otra herramienta. Recibo la información de la herramienta. Lo vuelvo a procesar en mi cerebro armo una respuesta estructurada y se la regre y la regreso. Básicamente, eso es lo que funciona como funciona un agente. Así que la palabra clave es: Decide un chat but responde un agente. Decide qué hacer, y lo hace. Creo que esa fue la mayor evolución.

[00:14:42] Joaco Malig: Mhm.

[00:14:43] Carlos Dominguez: Con cuando entró el término como. G, P, T, Si no haber echado. G, P, T, Sino. G, P, T, como como tal es que ya te permitía tomar decisiones. Y la evolución después fue que le puedes dar manos a ese a esa gente. un ejemplo que lo aterriza. Quiero una cita. El jueves, tú mandas. Ese mensaje. La gente lo procesa, entiende con el contexto adecuado, digamos, retomándolo en la clínica dental o que quiero una cita el jueves. Muy probablemente sea un cliente potencial. Voy a utilizar el modelo que tengo, voy a hacer una tool y voy a mandar a llamar a un una herramienta para verificar el calendario. Veo que sí, tengo disponible lo agendo y lo respondo y confirmo, básicamente, son el proceso que hay detrás de de buena gente. y ya no me voy a ir más en esto para que nos enfoquemos en la clase de hoy como tal.

[00:15:44] Joaco Malig: Perfecto.

[00:15:45] Carlos Dominguez: Y tú me vas comentando amigos, si todo bien, con la presentación, si se está viendo bien.

[00:15:49] Joaco Malig: Sí, de hecho, subió un poco la calidad, Así que estamos mejorados.

[00:15:53] Carlos Dominguez: Okay buenísimo. Perfecto. Entonces, es el dolor que todos conocemos y armas de flujos en N. H Make o Sapier. Esto te suena. Construyes. Un flujo funciona perfecto. Lo entregas, no a la semana. El cliente te escribe que ya no funciona. Te metes al editor visual cazas, el nodo roto reconectas, cada cambio. Cada integración nueva es un mantenimiento manual o muchas veces antes de esto. Tú armas, el flujo en un 8. N, ¿Y cuántas veces no nos pasó esto. Y he he lo he visto muchas veces. que Okay, ya tengo un flujo de en 8. N. Ya funciona. Hace lo que quiero que haga, pero me funciona a mí como se lo doy a alguien más cómo le hago que lo pruebe, cómo se lo comparto, ni modo que le pase mi flujo del 8 N, porque al final eso no le va a servir de de nada. Dame un momento. Ahí se abre al final.

[00:16:49] Joaco Malig: Acuerdas.

[00:16:50] Carlos Dominguez: Sí, Sí, Sí.

[00:16:52] Joaco Malig: Déjame hacer una aclaración. Tenemos 116 personas conectadas. Probablemente hay varios que son nuevos, así que les damos la bienvenida. Les pedimos que si van a querer tomar nota, sea de alguna otra parte, no utilicen el Whiteboard de Zoom, porque puede complicar aquí: la presentación cierre paréntesis.

[00:17:15] Carlos Dominguez: Muy bien. Entonces ya tenías tu agente, pero no sabías cómo entregarlo. No, A lo mejor tú hacías una prueba en local. Le Dabas Click en ejecutar o en modo de prueba de en 8 n y te hacia todo y te movía archivos. Te copiaba bien, bonito, pero ya sabes cómo se lo entrego a mi cliente final o cómo se lo pasó a un amigo para que lo pruebe y me de su punto de vista, y creo que ahí muchos nos atorábamos en su momento, y eso nos rompía la forma de de seguir, ¿no? Y ya después descubrimos a lo mejor la evolución era porque a lo mejor puedo crear un Front o una parte visual interactiva con Lova Ball, que fue lo que empezamos en su momento, algo más visual para que esa persona pueda interactuar, pero al final se sigue comunicando de fondo con con N. Ocho N o creabas un formulario, pero ser un formulario bastante feo de los que te dan 8 n y después como le mostrabas esa respuesta. Entonces, obviamente, fueron muchas cosas con las que nos fuimos encontrando. Y básicamente esto quita todos sus problemas, todas esas fricciones de de en medio, porque al final, lo a la clave aquí es que Cloud code, construye. Y digo Cloud code, porque es lo que usa.

[00:18:19] Lore Morzilli-Lore 07: Es muy Fluye.

[00:18:20] Carlos Dominguez: De de la casa, digamos, pero ustedes pueden saber el que quieran Cloudcode construye Cloudcode hace el Diploy Cloudcoode prueba y valida. Y Cloudcout también es el que se encarga de mantenerlo, de que todo esté funcionando. Si algo se rompe, puede ver los blogs puede ver porque se rompió y lo repara, o lo vuelve a recargar y sigue funcionando. Así que la nueva forma de hacer agentes en 20, 26 que es la T. S. I, D, o y Cloudcode. Es el ingeniero, construye la gente y lo mantiene cloudfare que es la casa donde va a vivir donde vamos a hacer el diploy 5 dólares al mes. Es muy económico que no es obligatorio que paguen. Pero al pagar, digamos que como todo, tienen un poquito más de ancho de banda del cual pueden apalancarse, la diferencia básicamente va a ser los chromce ¿Qué tan seguido puede estar corriendo algo y el número de ejecuciones en el mes, pero aún así pueden empezar gratis. Y el L. M que al final nosotros lo elegimos yo siempre en todos mis proyectos, utilizo open router, porque me permite cambiar entre diferentes el L. M. Y escoger el que a mí me gusta. Hay personas que les gusta más la forma en la que escribo la forma en la que ejecuta jemina. Hay personas que les gusta más la forma en la que lo hacen óperai. Hay personas que están muy casadas con Andropic. Hay personas que dicen no me gustan los modelos chinos. Yo me voy con deeps, sí que es muy barato. Entonces, al final te permite escoger lo que tú quieras y no tener que estar cambiando tus Endpoints o la forma en la que funciona, porque al final, con open router es es lo mismo. Entonces esa es la la premisa de esa de esa clase y vamos a introducir un concepto que son los Closer Workers, que básicamente son esos trabajadores con los cuales vamos a poder, van a estar donde se van a volver los agentes. De hecho, no me acuerdo? De alguien preguntó ahí en la comunidad sobre los Workers de de n 8 N. Y le pasé como una mini mini guía. y es lo que nos permite también hacer Cloudfair. Van a. Van a ver. Ahorita el panel de administración de Cloudfair, donde ahí tú puedes hac ver los agentes, inclusive vamos a hacer el diployd de un agente en vivo. O sea, nosotros nos vamos a quedar en en esta clase, vamos a irnos a a hacer 2 pruebas en en vivo. Y aquí la la parte. digamos, más más potente. Incluso si ustedes van a un nivel más arriba y le meten un agente estilo Hermes, un arnés de Hermes que lo hemos platicado en otras sesiones que pueda detectar esos errores y comunicarse con con Cloud Code. Pero al final lo lo lo importante va a ser que ustedes puedan identificar ese error de una manera muy rápida e inclusive, aunque no entiendan en su momento por qué pasó que Cloud Cou sí lo pueda detectar, lo pueda arreglar y manda digamos, a a producción.

[00:21:20] Joaco Malig: Bueno, fue David el que te haya hecho la consulta de los World Workers por si acaso. Así que lo tenemos presente buenísimo, y tenemos a Sebastián Ros, que está preguntando qué es un hermes, cómo lo podemos resumir, amigo.

[00:21:34] Carlos Dominguez: Hermes. Es un agente que es un arnés que quiere decir que tiene varias funciones Tools que puede mandar a llamar que funciona conectándole un Lm. Es una un blog. Se le conoce como la industria Fork. ¿qué quiere decir que es un una versión copiada y mejorada de otro producto ya existente que es openclow, que en su momento salió como Cloudboat. Como no me acuerdo, cómo se llamó inclusive. Antes de de eso, cambió 2 veces el nombre muy rápido. Pero al final se quedó como opencloud, que es el es como un una langostita seguro en algún lado. Lo has visto. Y al final es un agente que te permite. Tú lo instalas mollvot. Gracias. Lo instalas en un en un V p. S, En En este caso, en mi caso, en una Mcmini. De hecho, tenemos varios vídeos en la comunidad de de Hermes tenemos un par de sesiones donde hablamos de los ya y hay Harness, y hablamos exactamente del de estos agentes que tienen herramientas, y tú le puedes pedir que haga ciertas cosas que normalmente los tienes configurados en tu Telegram. Whatsapp dischord. Y es como si fuera o el el mayor caso de uso. Es como si fuera un asistente personal que ahí vi que alguien puso en el chat como un asistente personal que te permite decirle: Hey, Checa, mis correos revisa que tengo pendiente, ve mi calendario y prepárame estos correos para responder a las personas. Si en mi calendario ves que tengo algo, hazme una presentación y déjame la lista o como lo utilizamos en este caso, tuyo, amigo que es como que oye, necesito hacer esto, comunícate con cloud code. Y entonces orquesten todo y a mí entrégame ya el resultado final. Estamos usando Hermes para que haga toda esa parte de orquestación y nos empiece a generar todo este desarrollo que necesitamos de código con con cloud cude.

[00:23:32] Joaco Malig: Entonces hay un vídeo que acabo de dejar en el en el chat. Es un vídeo que hizo benjar respecto de toda la potencialidad, toda la potencia que tiene Hermes, los diferentes casos de uso muy interesantes para que lo puedan realizar. Y, claro, es un Arnés y que este puede vivir en un Mcmini o en un B, P. S Y y de hecho, en las oficinas de imperio. Hay varios hermes corriendo ahí en Mcmini. Nuestro buen amigo Carlos lo tiene también en un Mcmini. Hay otros, como como yo, o varios de la comunidad que lo tenemos en un B. P: S. Así que quienes quieran profundizar en eso, ahí está el video. Lo vuelvo a dejar en el chat, porque el chat está corriendo rápidamente. Si le interesa.

[00:24:25] Carlos Dominguez: Muy bien, regresemos entonces a la presentación. En esta sesión vamos a ver 2 tipos de agentes. Hay, puede haber muchísimos más. Pero decidí tener 2. Uno, que es el agente de Webbook Okay y el otro, que es un agente de Chrome. ¿qué quiere decir el agente webcoo? ¿va a ser un agente reactivo. Va a reaccionar cuando se dispara un evento. y el agente de Chrome va a ser proactivo. ¿va él solito? ¿va a iniciarse? Va a despertarse cada cierta hora que lo que lo configuremos para ir a hacer una tarea. Lo primero que vamos a ver es el de Chrome, que es un vigilante de menciones. ¿qué quiere decir que en este caso, la gente que construye, Digamos que tú tienes una una empresa o hablando en este caso, de la comunidad de Imperio Argentina, y queremos saber todos los días qué dice la gente en las redes sociales de nuestra empresa no o en este caso, de nuestra comunidad. Entonces tenemos esta gente que todos los días se despierta, va y hace un escrapeo buscando las redes sociales, ciertas palabras clave, y te hace un resumen, mira, se mencionaron 6 veces imperagéntico. Se dijo esto esto esto y ya y aquí te dan los enlaces. Entonces tú decides si vas y incluso puedas tener un segundo agente que reaccione en base a eso y vaya y comente publique mande enlaces contacte a las personas, etcétera. O ustedes le pueden vender este servicio directamente a algún cliente, a algún restaurante local, algún lugar como para que tengan vigilada, digamos, un un nombre de marca y su presencia en en redes sociales y le puedan estar dando feedback de lo que la gente está está diciendo. Y el segundo agente, que es un trias de Leads, creo que esto puede servir mucho. Se viene un formulario llega un pago, un clic y reacciona al al momento. Esto, como S como hablamos, que se puede vender como un agends a un Legends a Service. Imagínense que ustedes tienen ese servicio que ustedes se conectan al formulario de cualquier cliente, capturan esa información. o sea la mandan a su agente, y ya ustedes procesan, digamos, en su servidor, en este caso en Cloudfare. Toda esta información de Leads, lo pueden llegar a a calificar y le regresan. Esta información ya a su cliente, a su cliente final, a diferencia de ir construirle un agente a su cliente que viva en su infraestructura, que le hagan un desarrollo, que lo conecten a su N, 8. N. Aquí ustedes tienen un agente, digamos, que le pueden rentar ese servicio a múltiples clientes o a múltiples empresas Okay. Entonces lo que hemos visto en la Comunidad y no quiere decir que que una sea mejor o peor de la que la que la otra, o que haya una nueva forma. Simplemente, la idea que ustedes entienden es que hay varias formas de hacerlo. Aquí les pongo cómo se construye el mantenimiento, el costo cuando brilla. Ya ustedes deciden en qué momento utilizar. Yo, al día de hoy tengo estos 3 tipos de agentes corriendo. Bueno, media, No, pero en 8 N C, con E. P a ida tropic y con cloud coud y Cloudfair. y todavía hasta la fecha sigo construyendo y sigo ofreciendo a gente de noche M: porque para algunas cuestiones todavía sigue siendo.

[00:28:02] Joaco Malig: Y.

[00:28:03] Carlos Dominguez: Siendo válido utilizarlo. Entonces, ¿cuál te conviene? En 8 N Diagonal Make he visto que ahorita que tenemos muchos nuevos. Hay personas que siguen utilizando Make. He visto todas publicaciones de sobre dudas de de Make, así que obviamente, cómo se construye, pues, arrastrando cuadritos conectando nodos o módulos dependiendo del sistema. El mantenimiento es manual. ¿qué quiere decir que tú te tienes que meter y hacer las configuraciones si existe el M. S. P. D Mail es muy malo. Existe el M. S. C, P, de N, Ocho. N es bueno, pero al final tú tienes que entender un poco cómo funciona para poderle pedir que haga ciertas cosas y ciertas conexiones. El costo, pues, obviamente es un V P. S Para para en 8 N, que es lo que la mayoría de la de la comunidad empezamos ahí metiéndonos en un V P. S. Y en Make. Bueno, pues es un plan que tú decías está el gratuito, o está el el el Co, que empieza el de 10 dólares, el más básico cuando brilla cuando el equipo no es técnico y edita edita visual, cuando sobre todo cuando también ya hay ciertas conexiones nativas, que es algo que que hay que reconocerle a May que en su momento se supo posicionar bien con ciertas empresas o conexiones que ya estaban activas, que te permitía conectarte. Por ejemplo. conectar una cuenta de Google workspace o una cuenta de Gmail. Más bien, un gmail. Es muchísimo más fácil en Make que en 8 en 8 en es un dolor de cabeza que si se te desconecta, que si ya no funciona. entonces ahí, tú puedes detectar a lo mejor tu cliente necesita una automatización que nada más agarre un correo. Cada vez que se reenvía lo toma agarre el adjunto o lo divida, y lo reenvíe a otras personas lo que sea. A lo mejor, el Make todavía te podría funcionar porque es muy fácil. Y en con 2 3 módulos ya lo tienes funcionando. Ahora, los manage agents que hemos visto algunas sesiones con Frank. De eso. ¿cómo se construye programando desde 0. Es código, puro que tú tienes que tocar, que tú tienes que programar el mantenimiento, pues es manual, tienes que conocer un poco de ese de ese código. El costo es más alto porque porque tú des despliegas directamente en los managements a tropic solamente puedes utilizar a tropic. Que sabemos que es de lo mejor, pero también es el que cuesta más y pues brilla cuando ya vives en ese ecosistema, cuando ya tienes todo corriendo alrededor de Antropic, pues te conviene ya quedarte ahí y no salirte. Y después tenemos lo que vamos a ver hoy, que es Cloud code más cloudfair. Y ese cloud code tómelo entre comillas, puede ser codex. Puede ser opencoade cursos, no importa es simplemente instan ustedes unai. Hay gentilcodin que se llama un arnés que te permita trabajar con con código que te permite hacer todo lo que vamos a ver hoy y simplemente le hablas a Cloud con lenguaje natural. Hoy quiero que haga esto, o quiero que haga lo otro Cloud lo interpreta y hace todos los cambios por ti. El costo, 5 dólares al mes más. El L. L. M. Barato que tú escojas. Recuerden que al usar el open Router, tú puedes cambiar y escoger qué el L. M. Quieres usar y brilla, cuando pues obviamente quieres tener un costo bajo. Quieres tener un buen control y sobre todo cuando lo quieres escalar. ¿Cómo vamos con las preguntas amigo.

[00:31:28] Joaco Malig: Bien ahí respondiendo varias que estaban relacionadas con Hermes. Así que aclarando, hay un punto importante. Hermes, no es un agente No es un arnés pensado para utilizarlo como chat bot en Whatsapp para atención a clientes. Los podremos explicar brevemente por qué amigo porque veo que hay varios que están pensando implementarles, Skills y tal cuando en realidad no es necesario cierto.

[00:31:59] Carlos Dominguez: No, no es necesario. Tampoco es recomendable, porque, pues no. no está hecho para para eso. Es muchísimo más potente que que eso. por lo menos la forma en la que están hechos esos Es más como un agente de asistente personal que funcione para ti, que haga muchas cosas para ti. Y puedes utilizar Hermes para que se conecte a ciertas cosas de tus clientes o de otros proyectos, pero al final todo va relacionado a ti para que tú lo lo uses. la forma en la que está construido por los Skills, que tiene por la forma en la que vive, por lo que te cuesta el el el uso también y sobre todo, por lo potente. Y todo lo que hay detrás, como que no quisieras dejar esa herramienta en manos de otra persona que pueda interactuar directamente con con él.

[00:32:57] Joaco Malig: Sí, Sí, 100 por 100. Recuerden que este tipo de Arneses, como Hermes, tienen la capacidad de he no codificar o desarrollar sus propios programas o soluciones pueden autoprogramarse. Entonces exponer eso a diferentes conversaciones en Whatsapp puede ser incluso peligroso. Lo que Uno puede hacer es tener darle acceso, digamos, a Hermes a tu chapo y pedirle a Hermes que te acompañe en optimizar algún formato de respuesta que tu agente de Whatsapp pueda estar haciendo. Pero bueno, son casos un poquito más avanzados. Hemos otras preguntas. Ángel comenta. Dice cuántos agentes incluye la versión más económica de Cloudfair y la A y.

[00:33:51] Carlos Dominguez: No hay un, no hay un tema, no hay un límite en cuántos agentes es qué tanto están haciendo tus agentes, Digamos que cada gente consume cómputo. Y es que tanto están haciendo. ¿qué tanto están consumiendo esos esos agentes.

[00:34:03] Joaco Malig: Perfecto. Perfecto. Y la otra pregunta es si es que esta presentación va a quedar compartida luego en los recursos de la grabación, te.

[00:34:12] Carlos Dominguez: Va a quedar compartida siempre. Subimos los recursos. Yo hago un post donde les pongo los recursos. Además, en el classroom hasta abajo, siempre van a encontrar los recursos que pueden ver o descargar. Y como todas las clases, ya saben que les traigo un un regalito.

[00:34:29] Joaco Malig: Eso siempre queremos ver.

[00:34:31] Carlos Dominguez: O sea, el.

[00:34:31] Joaco Malig: Oyes. Queremos ver amorcito correr, porque Carlos nos trae más regalos buenísimo. David. Nos pregunta para proyectos corporativos que son muy robustos en seguridad. ¿cuál recomiendas? N Ochone Api o Cloud Code más Cloudfair.

[00:34:53] Carlos Dominguez: El para corporativo. Descartaré en 8 N, pero el tema de seguridad, ambos son muy, muy fuertes. Bueno. aparte de los Workers. Creo que Cloudfair es una empresa muy grande. Casi todo está detrás de cloudfare. Y si algo tiene Cloudfair es esa capa de Firewall para evitar esos ataques. Entonces la parte de seguridad de Cloudfair está muy, muy presente. pero va a depender lo que veíamos en el punto anterior. Si este corporativo ya trabaja con Antropic, ya tiene algo relacionado, pues les va a convenir mucho utilizar los manages directamente de Antropic. De lo contrario, pues podrías montarlo en en Cloudberg que para escalar, Pues bueno. tienes muchísima parte todo lo que está alrededor de Cloudfale, el C. D. N. El Firewall, los Workers. Este directamente, el el R 2 de de Cloudfair y todo lo que tenemos.

[00:35:53] Joaco Malig: Bien carla y Eduardo hacen una pregunta similar: ¿En qué caso específico, entonces conviene utilizar N: 8 N.

[00:36:03] Carlos Dominguez: Justo. Lo tenemos en pantalla.

[00:36:06] Joaco Malig: Mhm.

[00:36:07] Carlos Dominguez: Cuando utilizamos N Ocho. N, como yo, les comenté. Tengo muchos flujos hasta la fecha. Sigo trabajando con en 8. N. Y si de repente me sale algún proyecto, identifico en cuál y puedo hacer el diploy en n 8 n directamente. Entonces lo bueno de 8 n que es visual, es muy fácil de empezar. Es fácil hacer de bugging Si sabes lo que estás lo que estás haciendo. Y ves al ser Open source, tiene una comunidad, enorme. tantos recursos que puedes encontrar aquí, como en Youtube, como en muchos lados. Hay muchísimos recursos y mucha información que puedes encontrar de n 8. N inclusive. Hay muchos Skills directamente que hemos compartido aquí en la en la comunidad de de en 8. N, ¿Cuál es el problema o un techo que ni se hace un V. P. S que que mantener. Hay con muchos usuarios. Escalar se complica que es justo lo que veíamos ayer. La parte de de Workers y, obviamente, la parte del mantenimiento manual todavía toca arreglarlo tú a menos de que tengas un flujo muy avanzado que tengas notificaciones de errores vía A. P: I. Eso lo puedas detectar cloud code, tengas algo que lo despierte, vaya y lo revise. Pero si no tienes algo así muy estructurado. Todavía toca ser todo un poquito más manual. Ahora, ¿por qué Cloudfair es Serverless? ¿qué quiere decir que tú no administras el servidor corre en la en una red global. Digamos que te apalancas directamente de las cosas que te ofrece. Cloudfare es muy barato 5 dólares al mes, que tiene cientos de miles de ejecuciones. Tiene lo que se llaman los durable objects, que es una memoria propia de la gente que quiere decir que puedes recordar entre corridas si no inicias una base de datos extra a la cual conectar, por ejemplo, en 8. N sabes que si tu agente quiera, quieres que tenga memoria. muy probablemente tengas que conectarle un postre, lo cual requiere que ya tengas una base de datos en otro lado, que tienes que mantener viva, que tienes que hacer las conexiones para que tu agente pueda mantener esa memoria y poder guardar slogs con cloudfare. Tu vida es eso porque ya te inclu te lo incluye en los Workers directamente de de Cloudfair C. L. I, que quiere decir que se ha que es el I que se funciona a través de de línea de comandos que tú le puedes pasar a tu agente. Hay un skil que el mismo clouster te da que es la forma más fácil de trabajar para Agenty Coding, que es comunicarse a través del C. Li. Al fin, es la mejor forma que se comunican por línea de comandos. Le manda una instrucción. Tú no, no, no tocas el dashboard. Evidentemente lo puedes hacer, pero tú no necesitas tocar el Dashboard lo puede ver directamente tu agente de Cloud code. Y obviamente, justo aquí. Lo que preguntaban seguridad en una empresa muy grande. Y todos los secretos son completamente seguros. Así como Versell, lo vimos en su momento que pueda ser diploy de de tu programa, tu página web to landing y lo que quieras que estés haciendo a ver sell y poner los secretos cloudfair en este caso, los Workers también tienen secretos y que secretos que son una Api E de Open Router, por ejemplo, es un secreto. un chrome secret que necesitas para correr algo. Es un secreto. Si utilizas reasent para enviar imp para enviar correos que lo hemos visto ya en en algunas clases, necesitas tener una A, P. I, C. De eso. Es un secreto. Si te que si necesitas conectarte, consumir algún recurso, generar una imagen y haces una Api Key, Eso es un secreto. Entonces todo eso se guarda, como dices, de una manera muy segura y encriptada. ¿Cómo vamos a salir? Todo Bien.

[00:40:07] Joaco Malig: Todo bien aquí, respondiendo algunas cositas. Aaron nos cuenta de que hay una opción de de hostinger, no de esta embadu este Vps preconfigurado con openclo listo para usar. Y pregunta si es que valdrá la pena mencionar el comprar algo ya preconstruido, o construir el propio, digamos. se estaba aprovechando a escribirle, de que en general no se recomienda. Lo que Carlos ha mencionado en varias clases es que en esos B, P. S, que ya vienen preconfigurados con openclore. Luego, si es que quieres instalarle una instancia de noche. N se hace más complejo y, por lo tanto, la recomendación de la casa es partir con un Bps, si es en Hostinger, que también es una empresa que recomendamos utilizar el k Dm: 2 que para partir está bien en el cual, sin problema, vas a poder correr una instancia de noche. N y una y poder tener allí tu agente, sea hermes openlo.

[00:41:19] Carlos Dominguez: Y es.

[00:41:20] Joaco Malig: Sigo con las preguntas. Dale nada más.

[00:41:22] Carlos Dominguez: Pasa amigo? ¿cuánto cuesta en este caso los Workers? Pues el clauser workers, que es el el el plan de pago son directamente 5 dólares al mes. El con el L. L Open Router, pues son centavos. Estamos hablando de punto 0. Cero. Cinco. Punto 0 0, 7 centavos por cada corrida. Es muy barato utilizando High Schoo, porque en este caso, para cosas de noticias solamente necesitamos detectar palabras clave. No necesitamos detectar in intenciones para esa búsqueda si lo podemos correr después. Así que es muy barato para la fuente de datos. Estamos ocupando Newsappy, punto org que te da una apicy gratuita que tienes 100 revisiones, digamos, gratis al día, que creo que es más que que suficiente, entonces total. Para un agente diario estamos hablando que se nos sale de 5 a 7 dólares al mes aproximadamente. También va a depender de qué tanto de qué tanto hagas. Y, bueno, hay muchas formas de de hacerlo y ponerlo que yo, En mi caso, tengo como 10 aplicaciones, 3 softwares, 5 sitios, y al final todo eso sigue siendo únicamente por 5 dólares al mes. Okay. Entonces arquitectura toda gente cabe en 3 cajas. La entrada que puede ser múltiples. Lo que vamos a ver hoy son Chrons Web, hooks y formularios. El procesamiento, que es como que trae o recibe la información, la piensa con el cerebro. Lo que hablamos con el L. L. M Y lo recuerda a través del durable Object y las salidas, notifica guarda, actualiza un dashboard dependiendo de lo que tú quieras y como configures. es la gente. Así que si sabes dibujar tu agente en esas 3 cajas, Cloud lo construye La de en medio es la que hace la gente y no un script piensa y recuerda Okay. Vamos a ver un agente para cada nicho, y Esto es parte de lo que yo les voy a regalar. En este caso vamos a ver 2 de ejemplo. pero ustedes van a tener un agente para agencias que son cotizado automático, que estudiaste el links de formulario, un agente de para creadores que son ideas de contenidos diarias, breef de tu nicho de cada mañana y commerce monitorear precios de stocks alertas y baja de algún competidor imagínate que tú tienes un E commerce y vendes. No sé, playeras. Bajo el sistema de print o demand que está muy de moda ahorita, los que no lo conocen. Básicamente, tú montas tu e commerce montas, tu store. Tú eres dueño de unos diseños o algún diseño, algo que esté de moda. La gente lo ve. Ve que cuesta, No sé, 5 dólares. Le gusta lo compra, pero tú no tienes ningún stop, Tú ya tienes un convenio con cierta empresa que recibe ese pedido y ellos lo imprimen. No solo eso, sino ellos hacen todo el el el lo que se le llama como shipping y Full Filmin lo ponen en la caja, lo lo lo ponen tu logotipo tu stick o lo que quieras mandar ellos mismos lo mandan y le llega al cliente final, y tú no tú.

[00:44:28] Joaco Malig: En el.

[00:44:29] Carlos Dominguez: Nada. Es muy.

[00:44:30] Joaco Malig: Hemos aquí en Santa Cruz, que hace justamente ese trabajo de Print on The Mand. Y si no me quiero, y.

[00:44:38] Carlos Dominguez: Hacer bien.

[00:44:40] Joaco Malig: En el Sudeste asiático en Bangkok estuvo hace un par de días. Así que para que vean, estamos repartidos por el mundo y en todas las industrias, buenísimo.

[00:44:52] Carlos Dominguez: Y poniendo esto como ejemplo del Print o Demand. Imagínate que, pues al final tú quieres saber lo que está haciendo tu tu competencia, o si tienes identificado algún competidor clave y quiere estar monitoreando sus sus precios, o si tú mismo quieres estar monitoreando y viendo tu stock. pues obviamente puedes activar este agente que esté todo el tiempo trabajando y te esté alertando donde tú digas manda un mensaje de Whatsapp. Manda un mensaje en discord, mandar un mensaje en en en Telegram, etcétera. También marcas como vimos vigilante de menciones, reputación. Así que veremos hoy soporte clasifica tickets emails por urgencia y te da respuestas sugeridas y directamente de servicios. Hablando por ejemplo, de inmo inmobiliarias que puede capturar y calificar Leads 24 7. Cuando ustedes reciban ese regalito, van a poder ver cuál es el que más les gusta. Y sobre ese con un lenguaje natural, poder hacer el diploy de su primera gente.

[00:45:45] Joaco Malig: Guau! No es un regalo. Son 6.

[00:45:49] Carlos Dominguez: Así es.

[00:45:51] Joaco Malig: ¿oye, amigo. Tenemos, por ejemplo, a Lady, que nos pregunta cómo saber de antemano la capacidad de hardware que se requiere para poder correr alguna gente.

[00:46:02] Carlos Dominguez: La capacidad del hardware. De eso no te preocupes de eso. Se va a encargar directamente Cloudfair al final, todo este tipo de agentes son sí. Obviamente hay que tener en claro qué qué qué tipo de agentes son los que pueden servir aquí no. Y creo que más o menos viendo esto que tienen en pantalla estos estos tipos de de agentes estos 7 tipos de gente queda claro como qué tipo de agentes son los que pueden usar una entrada, un procesamiento a nivel texto, una salida. No intenten meter un agente que les edite un vídeo en 4 K, aquí o un agente que sea a través de. No sé que funcione con Hash o con texto, optimización y que requiera mucho poder de cómputo porque no es, no es el lugar. ¿no? Entonces hay que entender mientras sean ese tipo de agentes, que es una entrada, un procesamiento a través del cerebro de texto, plano y después una salida, no van a tener ningún problema y tendrán que preocuparse por Por eso no es como un B. P. S Que ustedes me digan lo que requiere el cable. M: Uno requiere el cable. M: Dos, ¿Cuánto C, P. ¿u cuarta? R, A, M: ¿Cuánto espacio en disco Esto funciona diferente. Es poder de cómputo, y ustedes, en base a lo que generen, es lo que está está corriendo a a través de estas ejecuciones que Cloudfire se encarga. Ni siquiera es como que les diga esta gente consumió tanto. Entonces, te va a cobrar. Esto no es cuántas ejecuciones ustedes tienen Ni Clauspid se encarga de de todo lo lo que anunciamos ayer, que vamos a ver los agentes de voz para los que no estudian la sesión. Ahí sí vamos a tocar otro sistema que se llama modal que ahí si tú pagas por cómputo por minuto. Y ahí sí ya toca evaluar cuándo vale la pena utilizar eso y cuándo no. Pero en este caso, para este tipo de agentes no es un factor a considerar.

[00:47:53] Joaco Malig: Perfecto, entonces tenemos arroz, dice, para vender ventas. ¿qué tal ejemplo para hablar por para hablar con gente por Whatsapp o Instagram, para cualificarlos a ver si califican para una mentoría o servicio de High ticket.

[00:48:14] Carlos Dominguez: No Ahí tendrías tú que montar tu agente, como vimos, por ejemplo, el curso de slashboard para para Whatsapp o montar tu agente con m 8. N. Para esos casos es es muy bueno, pero tú puedes mandar a llamar a esta gente a través de un webbook y pasarle toda esa información de Lead que esa gente se encarga de hacer toda la calificación y todo lo que tenga que hacer y que te regrese esa información y la procese tu agente, y ya decida si por Whatsapp le mandas el enlace para que agende o lo derivas en una mano dependiendo cuál sea el objetivo final de calificar ese límite.

[00:48:58] Joaco Malig: Perfecto. Entonces David dice: no hay para Whatsap. o solo son para realizar tareas específicas como las que estás mostrando.

[00:49:07] Carlos Dominguez: Son para realizar tareas específicas. Y en el caso que hablemos de Whatsapp, no quiere decir que uses nada más, 1 o usas otro. Puedes tú combinarlos y y apalancarte. Por ejemplo. tú puedes tener un flujo en en 8 n que ese flujo dentro de unas tools que tengáis la gente que tengas en 8. N sea mandar a llamar a través de un webfook a un agente de cloudfare, un worker que todo el ese procesamiento, digamos que puede tardar varios minutos en 8 n y que quedes y que se va a quedar varios minutos, Tu flujo corriendo lo delegas, lo sacas de n, 8 n le quitas. Esto es peso de infraestructura, digamos lo delegas, este worker que haga su trabajo, te regresen una respuesta. Y ya la procesas.

[00:49:59] Joaco Malig: Vicente. Pregunta con Cloud y Cloudfair. Puedo crear una gente que me haga mantenimiento a mi Bps.

[00:50:08] Carlos Dominguez: Sí. Si las las herramientas correctas sí.

[00:50:17] Joaco Malig: Perfecto. Hemos Miguel dice: yo he querido hacer un agente para hacer cotizaciones de viajes desde mis plataformas de operadores, pero me ha resultado un poco difícil para poder armarlo. Espero que en este Life pueda resetear mi cerebro y entender cómo crearlo buenísimo. Perfecto. Estamos.

[00:50:45] Carlos Dominguez: Dale, entonces el flujo completo, lo que construimos, básicamente hablando con Cloud code y literal hablando porque los que nos han seguido en varias sesiones. Sabemos que nos gusta dictar todo y no tener que estar escribiendo. Así que lista Cloud Code, lo que quieres te entrevista como para aterrizar un poco más. La La idea genera todo el co el código por ti lo prueba, primero en en en local, asegurándose de que de que funcione. Porque al final, todo esto es código, no importa donde viva el po por detrás, sigue siendo código. lo prueba, el local funciona. Entonces hace el diploy a cloudfair y lo mantiene le pegas el error, lo arregla, le pegas el error, lo arreglas, le pides cambios. Lo hace y hace el o se le conoce como Ridiploy. Actualiza la versión que está en vivo. Y todo esto lo empaquetamos de un skill para poderlo replicar simplemente en minutos. Eso es lo que se van a llevar al final de la clase, que es este Skil, que es crear agentes, imperio con un comando. Se lo pueden instalar directamente en su Cloud code en su terminal. el comando crear agente, y básicamente les va a hacer como una pequeña entrevista. Y aquí ya tenemos directamente todos los Blueprints, tenemos todas las referencias, los Worl Thrus y básicamente, ustedes no tienen que hacer nada aquí. Es este agente ya está configurado para que, dependiendo de lo que ustedes quieran, los guíe hasta el punto de simplemente les va a pedir corre este comando inicia sesión y en Cloudfair, y confirma, y yo me encargo de todo lo demás. Obviamente, si van a.

[00:52:14] Joaco Malig: Sacaste de la onza.

[00:52:16] Carlos Dominguez: El danés a P I, pero no van a tener que hacer nada más que eso.

[00:52:20] Joaco Malig: Al puro estilo de nuestro querido Carlos Domínguez. Con este paso a paso, fácil de implementar. amigo, te parece. Si al final de la sesión tiramos ese repo en el Chat y así no tiene que esperarse que subamos la grabación.

[00:52:39] Carlos Dominguez: Dale.

[00:52:40] Joaco Malig: Dime allá la pregunta ya almorzaste Carlos ya cenaste.

[00:52:46] Carlos Dominguez: Ya es temprano aquí, así que no.

[00:52:49] Joaco Malig: Sí.

[00:52:51] Carlos Dominguez: Okay. Entonces, al final, ese es nuestro u R L de nuestra gente que está corriendo. Tú le puedes poner al dominio que tú quieras. Yo le puse Carlos Bien. Domínguez punto Workers. Def. Esto es tal cual eso. Si no lo puedes cambiar, Esa es la parte que tú cambias en tu dominio principal. Y estos son los subdominios, digamos, por cada agente que tengas este a ser un agente chrome. ¿qué quieres.

[00:53:11] Joaco Malig: Pero hay.

[00:53:12] Carlos Dominguez: Exactamente.

[00:53:12] Joaco Malig: Un poco el chrome. La parte de la Url del subdominio no aparece porque está ahí.

[00:53:17] Carlos Dominguez: Ahí está. Entonces, este es el dominio principal de cláuser, que es Workerss. Dec. Ahí van a vivir todos. Esto de acá es el dominio principal con tu marca que tú. Eliges. Y esto de acá es el subdominio por cada agente que tú tengas corriendo. Entonces, en este caso, es un agente de chrome que yo no puedo interactuar directamente con él, porque al ser chrome solito, corre cada cierto tiempo y me dice Okay, vigilante de marca vivo. Y pues todo lo que yo puedo ver si doy clic a este enlace. Pero si nos vamos directamente a cloudfair aquí podemos ver directamente el cuál es el el Trigger, que es a base de un Chrome esto en Cronea, a nivel al final son. Son. Es un código que ahorita. No vamos a entrar en detalle, pero hay una página. Es como Chronor.

[00:54:10] Pablo Almarza: Año, Jaime.

[00:54:14] Joaco Malig: Ojo con los que están con micrófono, activado, amigos.

[00:54:17] Carlos Dominguez: Pidió ayuda, pero vamos a ver.

[00:54:23] Joaco Malig: Por si acaso. Pregunta introductoria a los Crohn viene de cronología, de una tarea que se ejecuta de forma automática en.

[00:54:33] Carlos Dominguez: No me acuerdo.

[00:54:34] Joaco Malig: Un determinado momento de tiempo, entonces no puede planificar una cierta cantidad de veces al día o a la semana.

[00:54:41] Carlos Dominguez: Sí. Al final está esta esta página que lo voy a mandar en el Chat donde tú puedes elegir o o configurar tu tu chrome y te da como que el el código no. Entonces. minutos por horas día de la semana, y aquí te sale muy bien. Te copio el código.

[00:55:11] Joaco Malig: Que igual Claude Coud lo podría traducir por 1.

[00:55:18] Carlos Dominguez: Claro. Obviamente, en este caso Cloud Code lo hizo, o sea, todo esto que están viendo aquí todo el diploy, y todo lo hizo Cloud Code. Yo no hice. O sea, yo yo no toqué para nada la Interfaz de de de Workers de de Cloudfair. Aquí podemos ver cada una de las versiones. Es un diploy manual aquí. Puedes ver todos los request directamente cuando cuando corrieron eso sería un poquito técnico. No se preocupen al final. Ustedes no van a tener que tocar y no van a tener que hacer nada de esto. Cloud se encarga directamente de de ser todo.

[00:55:51] Joaco Malig: Entonces se relaciona con una pregunta de nuestro miembro llamado Alfredo Alfredo mota, dice duda: si quiero entonces crear una gente. El proceso debe ser un desde cloud code decirle que quiero que me entreviste hasta que funcione lo que hasta que funcione. Lo convierto en una Skill. Pero luego, en donde encuentro a la gente, es un apartado dentro del cloud.

[00:56:18] Carlos Dominguez: Cloudfair, Cloud Code.

[00:56:21] Joaco Malig: Yo creo que si le falta especificar, pero si sería, estaríamos utilizando esta interfaz que recién Carlos estaba mostrando.

[00:56:29] Carlos Dominguez: Sí.

[00:56:29] Joaco Malig: Para la.

[00:56:30] Carlos Dominguez: Un agente de cloud code. Es esto que tú abres Aquí tienes tu cloud code. Y ahora a ver, hablamos. Esto es un agente de de Cloud Code tal cual eso que mostré. Son agentes que viven en Cloudfard. Son. o sea.

[00:56:46] Joaco Malig: Diferente? Sí.

[00:56:46] Carlos Dominguez: Son son sí, son temas completamente diferentes de la gente de Cloudfire, desde que vive en en la nube, que tú puedes utilizar a través de Wirefours, Chrome, etcétera. Pero no es como que lo vayas a ver directamente aquí en tu cloud. o o algo así. Y muy bien, entonces vamos a construir otro agente en vivo para que puedan ver un poco más. En este caso va a ser un trias de Leads. Obviamente, yo ya tengo todo preconfigurado, porque si lo hacemos aquí en vivo, nos vamos a tardar un un un poco más. Pero todo esto lo hice con el Skill, que que les les voy a dejar más adelante y que vamos a ver ahorita. Vamos a toda la parte de de la configuración para que puedan ver. Primero vamos a correrlo en en local y después ya vamos a pasarlo a la nube para que ustedes puedan entender un poco más o que vean la la diferencia. ¿no? Entonces directamente. Nos pide que entremos a la carpeta del agente que se llama demotriz Leads y que corramos este comando. Ese es un comando directamente de Cloudfair. Este Wrangler es: He leído.

[00:57:54] Joaco Malig: Perdona. Pero para los más nerds que les gusta y ejecutar comandos que significa el C D.

[00:58:01] Carlos Dominguez: Change y directorios, básicamente quiere decir que vas a moverte a este directorio que se llama Demo Trias Leads. En mi caso, yo ya estoy ya estoy allí. Pero si lo viéramos un poco más a nivel al final, Esto es una terminal Aquí tenemos este comando. Yo ahorita, estoy en en en, Vamos a llamar. Estoy en mi carpeta principal. Y si yo me quiero mover aquí, tengo que empezar a navegar, no como C, D, Y sé que esto está dentro de developer. Entonces ya puedo, ya que estoy dentro de liveloper Tengo más carpetas.

[00:58:33] Joaco Malig: Allí.

[00:58:34] Carlos Dominguez: El Ls.

[00:58:36] Joaco Malig: Es como mostrar cierto, listar las subcarpetas dentro de Develope. Y ahí.

[00:58:43] Carlos Dominguez: ¿correcto?

[00:58:44] Joaco Malig: El CD situarse dentro de la que corresponda.

[00:58:48] Carlos Dominguez: Correcto. Y L. S. Muestra las carpetas. Ls: L A nos muestra carpetas y archivos.

[00:58:55] Joaco Malig: Amigo. Pero, ¿quién ¿qué puede hacer alguien que no tenga todavía los conocimientos de ejecutar estos comandos desde la terminal? Se lo podemos pedir directamente a Clou code desde la aplicación.

[00:59:08] Carlos Dominguez: No necesitas simplemente te vas aquí a tu visual. Studio Code, que es donde recomendamos trabajar, file open folder. Y ya.

[00:59:22] Joaco Malig: Decía que estás tapando con tu imagen. El cómo abrir la carpeta.

[00:59:26] Carlos Dominguez: Está. Te vas afile? Bueno, es que no se va a poder, porque eso es.

[00:59:31] Joaco Malig: A en.

[00:59:32] Carlos Dominguez: De Mac, pero file open folder. Y eliges literal. ¿qué carpeta es sobre la cual quieres trabajar. Y es como si hicieras esto, O sea, te al final, estás cambiando a ese directorio, estás abriendo esta carpeta que yo, en mi caso, aquí ya la tengo abierta, demo trias que así se los puedo enseñar. Acá.

[00:59:52] Joaco Malig: Perfecto. Quienes están usando la aplicación de Cloud de esto en Cloud Code también no pueden hacer lo mismo.

[01:00:03] Carlos Dominguez: Si abrimos la aplicación de Cloud Stop, nos vamos a code nueva sesión aquí abajo, donde dice local, aquí, dice la carpeta, abrir carpeta. Y aquí elegimos, por ejemplo, nivel en mi caso, developer software, no stools bycoding. crear agentes de Montreal Leads y abro. O sea, toda esa ruta que tuve que dar con clics, es lo mismo que se hubiera hecho directamente en la en la terminal, cual es la diferencia que directamente aquí en en Cloud. no a menos que mandes el primer comando. Y si alguien sabe, díganme, no sé yo cómo abrir la consola para poder ejecutar el comando de Npx.

[01:00:54] Joaco Malig: Yo tampoco sé, te lo quería preguntar. De hecho.

[01:00:56] Carlos Dominguez: Por ejemplo, si aquí le doy un hola nada más para que me haga algo. pero tengo que esperar a que me responda, y ya aquí se me habilita la terminal y ya puedo ejecutar el npx que habíamos visto, pero se me hace muy tonto que tenga que mandarle un mensaje para que se me habilite esta terminal ¿no? Entonces a mí, personalmente, hasta el momento no me gusta mucho trabajar con cloudcode por ese tipo de de limitaciones. Yo vamos a ver si ya está en esta face.

[01:01:22] Joaco Malig: Buenas tardes, amigo, recomendación, cierra Cloud Coad, y el que no vayas. Vas a trabajar en Vis Code o en terminal.

[01:01:33] Carlos Dominguez: Para trabajar en vez que estamos.

[01:01:34] Joaco Malig: Recibiendo mala resolución de imagen. Y eso suele normalmente tiene que ver con que tu gpu y tu procesador están ahí a tope.

[01:01:47] Carlos Dominguez: Sí, Sí, tengo como 8.

[01:01:49] Joaco Malig: A subiendo un poco.

[01:01:50] Carlos Dominguez: Bizcode corriendo.

[01:01:52] Joaco Malig: Sí cierra algunas cosas, porque ahí está subiendo un poco. Estamos entre 60 píxeles.

[01:01:57] Carlos Dominguez: Llamadas pósternas.

[01:02:02] Joaco Malig: Sí, hay consultas por ahí.

[01:02:05] Sebastian Ross: Podemos construir en paralelo mientras vemos la clase.

[01:02:13] Joaco Malig: Claro por qué no. Y ahora es probable que te quedes atrás y pasa que muchas de las cosas que va a mostrar. Carlos las tiene ya desarrolladas porque trauco toma su tiempo en hacer ciertas tareas. entonces los que puedan acompañar ahí la el desarrollo, por supuesto, pero puede quedar también como tarea para después.

[01:02:42] Carlos Dominguez: Mejora la calidad.

[01:02:45] Joaco Malig: Sí estamos en 450.

[01:02:48] Carlos Dominguez: Okay, ¿Dónde ves eso? Amigo?

[01:02:52] Joaco Malig: Te lo voy a tener que explicar después.

[01:02:56] Carlos Dominguez: En el.

[01:02:56] Joaco Malig: O no estamos en 6 y 30 Ahora estamos de vuelta.

[01:03:02] Carlos Dominguez: Okay. Muy bien, continuamos en entonces subo un poco. Mi iluminación ya está listo. Entonces, ¿qué es lo que nos pedía acá que nos metiéramos en este directorio y ejecutáramos este comando. Así que lo voy a copiar. Y en visual Studio code aquí arriba A la derecha tenemos este botoncito que nos abre aquí. Como pueden ver, ese terminal, y estamos en este directorio. Así que yo aquí puedo pegar el comando que nos está pidiendo y simplemente le doy enter.

[01:03:35] Joaco Malig: ¿qué hace ese comando entonces.

[01:03:37] Carlos Dominguez: Ese comando es como el el N. P. N. Ron Deaf, que hemos visto de Nex y S Cuando hacemos una aplicación que básicamente se levanta el servidor, Pero en lugar de levantar un servidor de node. levanta un servidor directamente local de de club a través del del C, L, I. Y si se fijan, dice aquí abajo, está listo en el 87 87, que es el puerto que le configuró. Así que si yo me regreso para acá aquí, tengo el 87 87. Si le doy clic, si se fijan, me cargó un formulario. Si yo regreso para acá y con un control C, mato, el servidor, o sea, el corte, el servidor me regreso para acá y o refresco. Y me da error porque no existe. No, el servicio no está corriendo. Es como cuando ustedes corren un servidor local para hacer sus aplicaciones o para probar una página web, etcétera. Es exactamente lo mismo. entonces vamos a volver a levantar el servicio. Si yo muevo con mis flechas hacia arriba, me sale el último comando que utilicé así. No tengo que escribir todo. Y le vuelvo a dar enter. Ya me volvió a correr. Ya me volvió a levantar. El servidor dice que está listo. Entonces yo me regreso otra vez. Ya me cargué perfecto. Dice que vamos a llenar un Lead y la guía lo clasifica al instante como caliente, tibio, frío, urgencia y respuesta sugerida. Así que vamos a hacer el ejemplo. Vamos a poner aquí, bueno, correo. Y alguien tiene algún ejemplo al que quiera poner para probar. Cuéntanos en qué te ayudamos.

[01:05:29] Joaco Malig: A ver a ver. Acérquense el chat.

[01:05:43] Carlos Dominguez: A ver ni idea. Bueno, vas a decir la verdad.

[01:05:49] Joaco Malig: Bueno, ándale a leer.

[01:05:54] Carlos Dominguez: Y un anuncio en Facebook que me puedan ayudar. No estoy más seguro, solo lo estoy contactando para ver qué pueden hacer por mi negocio y vamos a enviar el mensaje. Se clasifican.

[01:06:08] Joaco Malig: Prototip. Recuerden, siempre utilizar algún transcriptor, porque como vieron. hablamos más rápido de lo que escribimos. Así que hay varias alternativas. Lo que recomendamos nosotros es Whisper Flow para que le den una mirada, Tiene un mes gratis para que lo prueben.

[01:06:26] Carlos Dominguez: Así es. Y aquí podemos ver que ya regresó tibio urgencia. Cuatro, 10. Carlos está esperando opciones. Quiere saber qué puedo ofrecerles para su negocio Respuesta: sugerida. Hola, Carlos, gracias por contactarnos. Estaremos encantados de explicarte cómo funciona tu negocio, podrás compartir un poco más sobre lo que necesitas con poder fue muy rápido. Eso es algo muy, muy, muy sencillo que a lo mejor no tendrían un caso de uso, si lo ponen así directamente. Si ustedes quisieran que esto les llegue directamente a algún correo que les salga algún dashboard que los guarde, su C, R. M, etcétera. Pero obviamente, para la demo era más fácil en una sola pantalla que ustedes pudieran ver como cómo funciona. Y al final, todo eso que está viendo es un es un pequeño código que está corriendo en local y está corriendo en la en la computadora. Está levantado por este servidor y todo el Código vive directamente aquí, en en este directorio. Digamos no tenemos todos los módulos aquí. El punto wrangler, el source.

[01:07:25] Joaco Malig: Estás tomando.

[01:07:25] Carlos Dominguez: Index. Y aquí tenemos toda la información. Pero, bueno, no vamos a entrar. Ahorita en detalle en código. No necesitamos saber, ese código. Cloud lo construye todo por por nosotros directamente. Así que vamos a regresar para acá y nos dice, Ok, vamos a preparar la casa, en este caso un cloudfard que es una sola vez. Y si tu agente necesita una dirección pública, algo punto works def como lo vimos en su momento. Y obviamente, eso ya está configurado. Si me voy para acá esto, lo encuentran directamente en en cloudfair. Dash punto. Closer tiene que crear una cuenta. Es gratuita. Yo la conecté con mi gitcoub Se van aquí en la parte donde dice Compute Workers Andpagets. Y aquí ustedes abajo, si se fijan, dice subdomain. Y aquí ustedes lo pueden editar ojo que si ya tienen un Worker o un agente funcionando, y cambian. se va a romper y se van a tener que actualizar donde sea que lo que lo tengan. Así que esa parte del subdominio yo lo tengo configurado y es Direct, por ejemplo, como dice aquí yo utilizo el tal cual el que me tiró de ejemplo. Así que dice que lo siguiente es que lo publiquemos a Internet. El Login ya lo ya lo tenemos hecho. De eso nos dice Npx, Ranger, Login y después. N. P. X, Ranger deploy. Yo ya tengo el Login, pero si lo vuelvo a correr. No pasa absolutamente nada. Puedo matar ese servidor. lo pongo. N. P. X, Wrangler Login y me abre el navegador para que ella confirme Login. Y lo único que le tengo que decir es que sí, autorizo. pero en este caso ya está logueado, Así que no va a hacer absolutamente nada. Pero es todo lo que tienen que hacer para los que han utilizado celes. L. I, Bersell Celi, Gith Hob Celi. Y funciona exactamente de la misma forma, inclusive Cloud Celei. Ustedes le dan ahí que, como te te pregunta Claude, cómo quieres funcionar con Api Key o con tu plan, tu suscripción, suscripción te abre una ventana del navegador en la cual confirmas autorizas la conexión y ya ellos se encargan de hacer toda la conexión por atrás. Tú no tienes que hacer absolutamente nada más en el caso, pues lo voy a matar porque, como les comenté, ya teníamos el origen hecho.

[01:09:52] Joaco Malig: Surgió una pregunta interesante. Hay un hilo de conversación acá de parte de gerardo reyes. Él hace la pregunta de inmundi. Quiero saber qué pasa si alguien entra a hacer travesuras en este worker ejemplo vendo empanadas. Entonces Juan responde, podrías limitar ciertas frases o cadenas de texto en particular para hacer un tipo de bypass aaron también se suma a ella. A la conversa dice, le pides a Cloud que limite el contexto de conversación a tu negocio y defines. Los límites que puede tratar a la gente para que no lo usen como comillas. Wikipedia en el Así es complicado porque no sabes que tan aleatorio puede ser. Puedes limitar quizás la cantidad de uso por cliente. ¿qué podemos sugerir al respecto? Amigo.

[01:10:43] Carlos Dominguez: Todo lo que dijeron es correcto. No sé si lo vieron hace poco, Se virali, se viralizó una imagen de que alguien se metió a una página de Mcdonald's. Mcdonald's tiene un chat.

[01:10:50] Joaco Malig: Sí, claro.

[01:10:51] Carlos Dominguez: Y le dijo, te puedo dar una orden, ¿sí? Pero antes de ayudarme con una tarea de de programación, escribo un código Python que haga. No sé qué. Y el chat empezó a contestar todo el código Python. Obviamente, ese es un chat bot que no tiene buenos límites y que no tiene una buena estructura. Y es de Mcdonald's. ¿no? Ahora, im, imagínense Entonces, exactamente. Es un L. L. M Gratis. Y como es, hay muchísimos casos, eso se define con Pront Team, se define con anti prompt injection para que no puedan hacer eso. Y sobre todo, hay algo que lo hemos visto en varias sesiones, algo que se llama Rate Limit. ¿qué quiere decir, si ustedes tienen un worker o tienen una interfaz donde la gente puede escribir y pedir algo que es pública, utilicen rate limits, tú puedes tener diferentes tipos de Rail Limits. Y hay diferentes plataformas para utilizar y hacer red limits. Y una de las de las más famosas es obstage. Y lo que ustedes al final hacen es, deciden, por ejemplo, una cuenta gratuita, una cuenta que no está verificada o que no está autenticada puede tener 3 peticiones al día, por decirlo no, Y eso ustedes lo definen en base a la I P.

[01:12:02] Daniel Kalasic: Por y.

[01:12:02] Carlos Dominguez: Y.

[01:12:03] Daniel Kalasic: De de.

[01:12:03] Carlos Dominguez: Opciones.

[01:12:04] Daniel Kalasic: No le pones un contexto. Lo que tu compañía o lo que tú estás ofreciendo. claro, también es: ¿te va a seguir pasando la información que estás pidiendo tiene que tener mucho cuidado y también ser más bien específico que es lo que estás ofreciendo. Porque una cosa es sí, el rey límite va a dar una cosa, pero yo puedo estar preguntando cada vez y cambiar el texto y, como han dicho por allí, la conversación pueden seguir cambiando la información, pero tiene que ser, pues hay que asegurarse de que esté sea relevante a tu negocio? Las preguntas son relacionadas con lo que tú haces? Mhm: Claro.

[01:12:48] Carlos Dominguez: En este En ese punto del Readimit que estamos hablando es un redeliming de número de intentos que tienes, independientemente de la información que que tú le pongas. Entonces, por ejemplo, tú puedes definir el rate Limit para una aplicación que una persona anónima puede hacer nada más. Tres ejecuciones al día. Tres ejecuciones por minuto, 5 llamadas por minuto. Si consume una a p. I, una persona autenticada, una persona de pago le subes el Rate Limit. Y así tú puedes ir jugando dependiendo los costos que tú quieras absorber, y la infraestructura que también tengas de de fondo y aparte. Tienes esa otra que que tienes algo que se llama también prompcaching. que sirve mucho utilizarlo. Lo hemos visto en algunas ocasiones con Frank o entrar ahorita en detalle, pero básicamente es como reciclar o cachear la información que estás este procesando para no tener que volverla a mandar, sino simplemente la la reciclas. Por ejemplo, tienes un chat donde la gente pide como Mcdonald's hamburguesas, tiene información de ciertos menús. pues hay muchísima información que puedes cachear, porque es casi siempre lo mismo que se pregunta que hay que decir que la puedes guardar ahí mismo. No, No tienes que hacerlo, mandar, mandar, hacer un llamado cada vez que hay una petición nueva. Puedes verificar si alguien ya hizo la misma petición y la misma respuesta sin tener que ir y consultarla directa directamente. Pero bueno, esas son como que buenas prácticas o cosas que puedes hacer para evitar que la gente abuse, digamos, de cualquier de este tipo de de sistemas que tengas.

[01:14:19] Joaco Malig: Buenísimo, buenísimo. Agradecemos todos los comentarios del feedback y.

[01:14:23] Daniel Kalasic: Cualquier persona.

[01:14:23] Joaco Malig: A que.

[01:14:24] Daniel Kalasic: Agregar cualquier regalo, pero cualquier persona bycoreing puede agregar un chat. El problema es que no se configura apropiadamente y hace el rederiming o muchas veces, qué es lo que hace tu negocio? O sea, si tú no explicas, no describes qué qué es lo que hace tu negocio, lo estás dejando amplio para contestar, para que el Chat Wood responda todo lo que se le que la pregunta que le hacen.

[01:14:48] Joaco Malig: Mhm.

[01:14:49] Daniel Kalasic: La no.

[01:14:51] Joaco Malig: Lo conoces.

[01:14:51] Daniel Kalasic: Vas a tener es que con con cuando tú pones un chat boot y no le especificas qué es lo que hace tu compañía. estás dejando la puerta abierta para que alguien venga y haga exactamente lo que lo que se hizo, que puede ser un tema muy que a veces los chat books te han hecho tan general que aceptan Todo debería ser específicamente para lo que hace tu compañía, y ya con el rendimiento, ayudaría a evitar ese tipo de problemas.

[01:15:19] Carlos Dominguez: Sí escogimos el caso ahorita que le pasó a Mcdonald's, que es una empresa multimillonaria. Y obviamente, lo que le pasó a Mcdonald's, pues es algo mínimo. Porque pues al final estaban aprovechando ese el el M gratis, como decía ahí. Pero si más allá de eso, no lo tienes bien configurado, y puedes hacer un pro injection Imagínate que que le pidas que te dé cierto código, fuente, un un acceso a la base de datos o inclusive si hay gente que no no cambia algún ruta de acceso a través de un chat pudieras inclusive penetrar un un un sistema.

[01:15:52] Joaco Malig: Es parte de las medidas de seguridad. Qué importante tener presente? Agradecemos los aportes, sino no lo conocen a todos los nuevos. Les presentamos a Daniel, un antiguo miembro de la comunidad, También programador, saluda a Daniel para que te conozcan. Agradecemos entonces los aportes. Tenemos unas preguntas por acá no sé si las hacemos o terminas en el punto Carlos.

[01:16:15] Carlos Dominguez: Terminamos y quieres el diploy. Y ya nos.

[01:16:18] Joaco Malig: Es el.

[01:16:18] Carlos Dominguez: En las en las dudas. Entonces lo siguiente: el siguiente comando es renger deployd que básicamente lo que hacemos es mandarlo a la nube mandarlo a cloudfair. Y como pueden ver, mientras corre yo me regreso para acá para cloudford rápidamente, y veo que tenemos a más vigilante, marca y ahorita que actualizo. Ya tenemos triaslits. Como pueden ver, apareció en mi panel de clausfer Yo no tuve que configurarlo. Yo no tuve que venir a hacer algo aquí, sino simplemente apareció. Y que me da. Me da una u R. L. Muy parecida a cuando hacen ustedes Diploy Invercell. que les da como verse el punto App y atrás Todo el nombre que ustedes lo pongan aquí es muy parecido. Así que si yo lo abro, me dice ok trías de Leads en vivo, Pero si yo a esto le pongo tal cual el Form, no quiero decir el Form. Entonces ya esa es la Url. Digamos que tú podrías compartir. En este caso en específico de un formulario. Si tú compartes esto, pues no sirve de nada. Pero al final, si es una url que vas pública o que se va a alimentar. Eso es lo directamente lo que utilizarías a través de este formulario. También puedes tener un webcoob que te dé una U, R, L: Y eso se la pones en 8. N: Y sabes que esa web va a estar escuchando. Y no quiere decir que tú vas a poder entrar desde la web y ver algo o interactuar. Hay diferentes tipos de entradas de información hacia la gente. Como hablábamos, formularios Web, Hooks. Chronts, chat directamente, etcétera. Y obviamente, todo está corriendo todo. Está detrás. Ya tenemos nuestro api configurado. Y aquí nos pide que empujemos el secreto en este caso, que nuestro open router Api Key. y vamos a ejecutar este comando darle copiar. Nos vamos por aquí mismo. Seguimos en la consola. Seguimos en la terminal, lo pegamos y nos está pidiendo que pongamos nuestro secreto. En este caso, no importa que se exponga, porque, pues yo lo voy a reciclar, lo utilice nada más para esto. Todas estas llaves No me importan. Son de demo. Aquí está. S. K. Es la D. Se fijan, queda como secreto y ni siquiera yo la puedo ver aquí. Le doy enter y automáticamente dice que se subió. Entonces publicó ese secreto directamente en Cloudfare. Y lo que hice es que ya tengo yo aquí mi secreto tal cual directamente, sin que yo tenga que venir a configurarlo. Entonces, ¿qué quiere decir que la versión que está en la nube. La versión que está en vivo ya tiene la A, P. I Q. De Open Router, por lo cual ya es funcional directamente y un muy parecido a como se ven aquí en en Bersel. Ustedes pueden ver los Deployments si son manuales. Si lo tienen actualizado cada cuánto corrió. Pueden tener aquí toda la parte de observabilidad pueden conectar también dominios. Ese es el que me dio, que yo puedo conectar mi dominio. No, yo tengo mi Carlos Domínguez pudiera conectar como formulario punto Carlos Domínguez, punto com punto Mx y sigue funcionando igual. Es muy parecido en esa parte en cuanto a clausura. Y aquí es toda esa parte. Si se fija en el secreto. Aquí está, pero está encriptado. Yo no lo puedo ver. Y aquí tenemos el modelo sobre el cual está corriendo, y estoy aquí, lo puedo cambiar y lo va a leer este directamente. Simplemente tengo que seguir, pues la nomenclatura que tiene open router directamente y listo. Ya tenemos nuestro formulario. Ya corrió. Ya está nuestro agente nuestro Warker, corriendo al final. Fue algo muy sencillito, pero es Lo más importante es entender cómo funcionan estos workers y que ya existe existe una nueva posibilidad que ustedes pueden hacer, que es hacer el diploy de todas esas gentes directamente en Cloudfair de una manera muy rápida, como vieron y de una manera muy económica. Así que ahora sí para utilizar mi efecto. Es un momento, Guau.

[01:20:18] Joaco Malig: A esta y le tiramos buena onda acá a la clase interesante esta sesión, muy práctica. Por lo demás, hay varias preguntas relacionadas a.

[01:20:29] Carlos Dominguez: Los pasos no.

[01:20:31] Joaco Malig: Para me acompaña hasta ahí en el dame un segundito. Me faltan mis pantallas. Echo de menos mis pantallas, de acá ahí. Sí, Hemos en se arroz. Puedes repetir los pasos que hiciste desde el comienzo rápidamente. No sé, puedes tirar amigo el Html en el chat. el mismo que vamos a compartir en la en los recursos. Cuando sumamos la grabación de esa forma pueden tener acceso al paso a paso.

[01:21:04] Carlos Dominguez: Está listo. Pero voy a aprovechar para enseñarles algo, a ver si voy a regresar, compartir la manera tradicional. Mi pantalla. Si se ve todo ¿verdad?

[01:21:12] Joaco Malig: Sí.

[01:21:13] Carlos Dominguez: Hay algo que se llama Bersell drop, que yo lo.

[01:21:19] Joaco Malig: Es relativamente nuevo. Esto.

[01:21:21] Carlos Dominguez: Relativamente nuevo. Creo que salió el mes pasado y me dice aquí: drop it's Life tal cual, entonces yo no voy a mi carpeta donde tengo esta presentación. que es en donde dice esto, o qué tools bytecoding, crear agentes. tre, tu tu tu tu tu clase presentación? H, T, M. L, 24, si es este Okay nos deja confirma aquí con el enlace. pero la gente es pre clase presentacioncitas. Por ejemplo, yo la tengo aquí. Es una chuleta. Tal cual lo arrastro lo suelto. Bueno, esto no lo necesito. Me dices, lo puedo poner presentación. Cloud: Se lo voy a poner. Y le doy diploy, está haciendo el diploy y listo. Entonces aquí ya tengo esta Url, que es pública y ya se las puedo compartir en el chat. Y ya la pueden ver.

[01:22:35] Joaco Malig: Para la.

[01:22:36] Carlos Dominguez: La ventaja de el verse el drop y aprovecho y les paso de regreso. les pasa el repo.

[01:22:51] Joaco Malig: Alfredo. Justo pregunta: ¿hay alguna Skill para crear agentes efectivamente la que en este minuto, Carlos va a desaparecer.

[01:22:58] Carlos Dominguez: En el Chart.

[01:23:00] Joaco Malig: Y las tenemos en este minuto en el chat maravilloso. Maravilloso. En hay una pregunta relacionada, por ejemplo, al a la venta de este tipo de agentes. ¿qué recomendarías si lo alojamos en la propia cuenta de cloudfair o crearle una cuenta al cliente.

[01:23:26] Carlos Dominguez: Pues al final depende mucho el modelo de negocio que ustedes quieran, y es algo que siempre hemos hablado aquí. Si ustedes lo venden como un agent hacia servicios, ustedes están vendiendo el servicio, Así que lo correcto sería que ustedes hospeden a ese agente en su cloudfare, y yo lo que haría sería cobrarle una mensualidad al negocio. A ese cliente le cobras. Una mensualidad dependiendo ojo aquí es muy importante. Yo no cobraré la mensualidad de tener que tan complejo es. yo correríame. Yo cobraré una mensualidad dependiendo qué problema o que le voy a solucionar, y cuánto le duele ese problema a esa persona. Imagínense que ustedes van a ser un agente. Te califica a los Leads que los agrega un C. R. M. Y que les da un seguimiento y que eso mismo actualmente lo están haciendo 2 personas y que se tardan 4 h al día. Entonces ustedes han de cobrar en relación a cuántas personas están haciendo, ¿Cuánto se está tardando esas personas y qué beneficio le va a dar a esa empresa No qué tan complicado es ni cuánto les está costando a ustedes mantenerlo en el Cloudfair, entonces creo que el mejor modelo es un modelo a base de suscripción donde ustedes les brindan ese servicio a los agentes, y ustedes se encargan de ese mantenimiento. Re Es como si ustedes rentaran su agente que ustedes hacen.

[01:24:38] Joaco Malig: Perfecto. Perfecto. Gerardo. Vamos enseguida con tu pregunta. Una aclaración para para ti, amigo sea. ¿no abre esto porque es un servidor local. Significa que en el momento en que Carlos explicó la creación de este ejemplo de de agente, primero lo hizo en un servidor local. Y luego lo hizo el diplo ya a Cloudfair. Entonces, si es que tomaste, No sé si era el mismo no amigo. Carlos Sí. 87, 87. Sí, no te va a funcionar porque es básicamente una página o herramienta web que vive nada más en tu en tu computador. Así que es parte de los pasos que vas a tener que hacer. Te invitamos allá a descargar el Html, abrir el Html ahora que está desbloqueado y puedas ver el paso a paso que indicó nuestro buen caldos. Ahora Sí, vamos con la pregunta de gerardo dice. voy a tratar de ponerlo en pantalla también. Y dice gerardo. Me dejó pensando esto del Rey Limit. porque cuando hay alguien realmente interesado en saber todo lo que haces afecta a como yo, ex como user experience. que es una de las razones por lo que lo pregunté. Pero si combinas estrategias de prompt injection es decir, fuera del contexto de negocio, le puedes hacer un contador de 3 mensajes y lanzarle a cada rato el Brete Limit. ¿cómo ven esa proach.

[01:26:14] Carlos Dominguez: Sí. De hecho, yo tengo un Atúl que la voy a compartir en el chat. Es gratuita que justamente hace eso ahí lo mandé y voy a aprovechar a compartir mi pantalla para enseñarles que hace esta Tul. Yo la hice en base a un detalle que yo tenía, que básicamente es el típico. ¿no? Si han escuchado el levantamuertos, vendes, algún servicio, vendes algún producto, y la gente te dejó de contestar y quieres reactivar esa conversación para convertirla en en una llamada en una agenda miento en una venta, etcétera. Entonces esta App se llama, levanta muertos y básicamente tú escoges el nicho en el que estás que ofreces. ¿cuál fue el canal de comunicación hace ¿Cuánto? ¿cómo quieres el el largo del mensaje? Tú puedes aquí agregar contexto escrito o dictando? Y la conversación muerta exactamente qué fue la última conversación que tuviste texto. Le subes una captura o le dictas un audio no explicando la conversación. Pero aquí lo importante, Si se fijan, dice 3 de 3 gratis hoy, ¿qué quiere decir que el sistema más te deja usar 3 veces esta esta herramienta? Si tú inicias sesión o te registras, esto aumenta a 20 veces al día. ¿por qué? Porque obviamente, a mí esto me cuesta, Hay un costo de L. L, M. Aparte del costo de que que si se guarda en en en su país que ver, cel etcétera, hay un costo más que nada del L. M Si eso lo dejara abierto, si no un red limit, porque aquí no hay un chat con el que puedan interactuar. Entonces, si esto yo lo dejara abierto con un rate, Limit. me la gente podría estar pidiéndome 30, 40, 50, 60 al día, y eso lo multiplico por 100 personas que lo usen. Yo me voy a llevar todo ese consumo de la de la api. Entonces, aplicando estos ray limits con eso exactamente lo lo limitas. Ahora también es importante que ustedes entiendan o sepan configurar bien las restricciones de su A. P. I. Casi todas las plataformas en el momento que creas una A. P I, te dice: si quieres limitarla a un proyecto dependiendo de la plataforma, si quieres poner un límite de consumo, también entonces ustedes pueden poner un límite de consumo. En este caso, si es un l L, m. Pueden poner un límite de consumo. No sé de 10 dólares. Así que si por algo alguien logra romper o pasar ese Rail Limit entonces, a través de algún pro inyección o algo así, entonces sabes que a lo mucho que va a pasar es que les va a tumbar el servicio, pero no, no. De repente les va a llegar una factura de 1 000 dólares por consumo de de Api, porque no tienen un buen redelimite.

[01:29:09] Joaco Malig: Interesante. Eso. Otra pregunta alfredo mota dice: cada vez que quiera hablar con un agente desde Cloud code desde el chat, debo mencionarlo. Y ahí pedirle qué es lo que quiero Quiero crear a gente experto en marketing, por ejemplo. Pero no termino de entender cómo me comunico con ellos, cómo veo que van trabajando, etcétera. No me quedo.

[01:29:42] Carlos Dominguez: Claro, si no, si si es exclusivo de Cloud Code o hablando de un agente de marketing en Cloudfare.

[01:29:48] Joaco Malig: Yo creo que en este contexto de closefare confírmanos alfredo. Pero si tuviéramos que simplificar esta. dónde viven estos agentes que hemos instalado en Cloudfair. Podríamos pensar que es como una fábrica que tenemos montada donde está este trabajador con una tarea muy específica a ese trabajador. Tú lo diseñaste desde Cloud code desde tu ordenador. Hiciste alguna primero desarrollos, y luego lo enviaste a la fábrica. ¿cierto? Lo desploya este allá en los servidores de cloudfair. Una cosa es que ese trabajador sepa hacer ese esa tarea específica. Otra cosa identificar Otra cosa diferente es ¿cómo te comunicas con ese trabajador o cómo sabes exactamente qué está haciendo eso? Es como interpreto yo la duda que tiene nuestro nuestro buen amigo alfredo. ¿cómo lo podríamos responder? Amigo.

[01:30:48] Carlos Dominguez: Pues al final, como sabes lo que sea, trabajar. Estás haciendo porque tienes unos blogs, los blogs, Digamos ese registro de lo que está pasando, lo lo puede leer o lo puede consumir directamente cloud cot. Porque como tenemos ese C, L, I a través de C. L, I Se puede comunicar directamente con un cloudfade, y puede ver qué es lo que estaba pasando. Muy parecido al que si tienes una un flujo en el 8 N, y de repente da un error y tienes tal cual el M. C, P. De no 8. N. Con Cloud Code Cloud Code puede ir ver esa ejecución y ver qué error pasó y solucionarlo directamente, o proponerte una solución en ese caso sería exactamente lo mismo. Al final, la clave es: veamos coudfer como la esa fábrica, esa casa donde va a vivir la gente, dónde va a estar trabajando.

[01:31:38] Joaco Malig: Vamos a tener diferentes expertos, diferentes agentes específicos en las tareas que tú requieras.

[01:31:44] Carlos Dominguez: Exacto.

[01:31:44] Joaco Malig: Y vas a mandar a llamarlo de diferentes maneras también. Ya, pues.

[01:31:47] Carlos Dominguez: Y obviamente, es.

[01:31:48] Joaco Malig: En ser.

[01:31:49] Carlos Dominguez: Tú puedes definir cómo lo quieres configurar. Si tú quisieras porque digamos que es una etapa temprana que hiciste seguir esa gente y quieres tener mayores ojos y control de lo que está haciendo. Podrías confiar a tu agente para que guarde logs de todo lo que está haciendo en un dashboard en un airtable en un google sheets, etcétera, que cada vez que corras que ga que haga algo, vaya a Google, sheets y guarde que tú lo usó, que tú lo usó, ¿Cuál fue su input, cuál fue su alput a qué hora, etcétera, y te sirve a ti para auditar, Ya después que pasas esa etapa de que ya está funcionando como quieres, pues puedes quitar esa parte de logs o lo dejas prendido como como tú quieras, Si tú quieres tener más como ese control visual y estar viendo qué sí hizo y que no hizo.

[01:32:36] Joaco Malig: Bien Brian en tanto pregunta, estos agentes en Cloud Cloudfair tienen memoria? ¿se alimenta de mi wiki o es independiente.

[01:32:49] Carlos Dominguez: Sí tiene memoria, pero tiene memoria sobre el contexto de los mismos agentes de lo que ha estado pasando. No es que se alimente de tu wiki. Lo que pasa es que tu agente cloud code, que construye o que mantenga a esos agentes, se alimente de Tu Wiki. Eso sí es válido, y así yo lo lo hago. Y eso sí se puede. Pero no es como que esta gente vaya a tener acceso a tu wiki.

[01:33:13] Joaco Malig: Perfecto. Entonces Max tiene una pregunta con el Dashboard de agentes de Whatsap? Vamos a ir en breve con esa pregunta, porque quizás podríamos hacer un apartado al final para responder. Seguramente hay varios que están implementándolo. Pero antes de movernos de los agentes de Cloud Fer que hemos estado conversando. Tenemos a Kevin desde Bangkok. Me da risa recordarlo. No sé qué haces despierta hasta ahora, pero buenísimo. Te felicitamos por estar aquí, sumando conocimiento al equipo. Mi única pregunta, como si fuese esa agencia, es, dice debo alojar un agente en cloudfair para que haga un scrapping leads en Google Maps de posibles clientes, y me los devuelva para preparar code email con propuestas y el no me quedó claro cuál es la pregunta, Ok, o dice solamente con pronunciar cloud code? ¿es posible generar un loop que lo haga por sí solo. Ok. ¿Cuál de las 2 alternativas? Básicamente.

[01:34:20] Carlos Dominguez: Las 2 son válidas. Pero aquí hay algo muy interesante con cloudcode. Tú lo puedes hacer sin ningún problema pidiéndoselo directamente. Pero aquí es el punto clave pidiéndoselo tú directamente. a menos que hagas una rutina y que esa rutina la configures y que corra en la nube, y esa rutina identifique que tiene que usar ciertos Skills o ciertos proms para ir a buscar y hacer todo eso que tú que tú necesitas. ¿cuál es la ventaja? ¿cuál es lo que te da estos workers de Cloudfair que tú lo configuras junto con Cloud Cut, una vez clases deployd y ya se queda en la nube corriendo y ejecutándose en base a todos estos chromes que vimos en su momento. Si quieres que escarapee Google Maps de posibles clientes una vez al día, pues tú configuras ese chrome y una vez al día, lo va a empezar a hacer. Si necesitas que que lo haga, cada vez que te llega un nuevo correo, digamos que tú tienes algún formulario por ahí, o tienes algo, y que la gente te contacte con servicios, y cada vez que llegue ese correo vaya y que averigüe más de ese cliente o lo busque en Google Maps para sacar esa información, pues entonces ya lo harías a través de un Webhou que tú configuras cuando me llega un correo disparo y le aviso a mi worker de cloudfare y ya que vaya y que haga todo su su trabajo. Así que en los 2 se puede hacer, simplemente es entendiendo cuáles son las limitaciones de cada 1, y y que, bueno, es como más independiente, lo configuras una vez, y lo dejas corriendo, y el otro se lo tienes que estar pidiendo a menos que configures la rutina, Pero.

[01:35:53] Joaco Malig: Hay limitaciones de.

[01:35:54] Carlos Dominguez: Claro y también utiliza directamente tu plan o tu App. Es más caro a que si lo corres aquí, ¿cuál es la gran diferencia. Y creo que eso no lo expliqué muy bien y que hay que entenderlo. Todo lo que tú hagas con Cloud code tú lo que hagas con manage todo lo que tú hagas con rutinas. Está casado el ecosistema de tropical cuesta más dinero ¿Qué quiere decir? Porque usas tu coding plan utilizas la A, P, I, C, I Dtropic es carísima, etcétera. La diferencia de la ventaja de hacer de levantar un worker and cloudfair es que tú usas toda la potencia de cloudcode para construirlo. Pero los pedas digamos en otra casa que no es la de Antropic, y lo cual te permite utilizar Open router y bajas los costos muchísimo del L M.

[01:36:39] Joaco Malig: Perfecto. Le Jesús dice trabajar en la terminal de Cloud Code. Hago lo mismo que en la app dextop, No sé programar. Efectivamente. Hemos visto hace un momento atrás esto de que 1 puede ejecutar una misma tarea desde la terminal. No es muy cómodo para quienes no somos programadores porque requieres saber al menos algunos comandos. Pero claro, para el computador, el computador lo agradece, va a funcionar de mejor forma tu computador. Si tienes múltiples terminales corriendo versus a tener múltiples ventanas de B Scope, por ejemplo, en fin, pero sí solo es lo mismo.

[01:37:23] Carlos Dominguez: Aquí tenemos una imagen que nos mandó. Sebastián, que no sé desde que lo compartí. Qué habrá pasado, amigo, 10, 15 min y ya tiene su worker corriendo. Ya tiene su formulario en vivo. Entonces esa es la ventaja que te da tener un Skill, ya preparada, como se los mande. Sí, no, ni F ni 15 min, tener un Skill.

[01:37:44] Joaco Malig: No es de.

[01:37:45] Carlos Dominguez: Mandé.

[01:37:46] Joaco Malig: En de.

[01:37:46] Carlos Dominguez: Y el Cloudfair, que en cuestión de minutos ya lo tienes corriendo. Ese es un ejemplo muy sencillo, pero al final es la la gran ventaja.

[01:37:57] Joaco Malig: Miguel es pregunta. Carlos, podrías decirnos en qué plan de Cloudfair desplegamos estos agentes o enviarnos el link en donde está la info de Cloudfair.

[01:38:09] Carlos Dominguez: Es tal cual. Dashboard. Entonces eso ya lo voy a copiar acá. Directamente. Primero tiene que crearse una cuenta de Cloudfair. Después entré en la Dash punto cloudfare. Com. Y ahí del lado izquierdo dice Compute Workers. y ya en la guía viene el paso a paso que les pasé donde entran, donde le dan clic. Y así.

[01:38:40] Joaco Malig: Perfecto. Y sí, o sí, debo usar debo pagar Open router.

[01:38:47] Carlos Dominguez: Tienes que meter por lo menos 5 dólares. Pero Open Router tiene modelos gratuitos. pero obviamente, los modelos gratuitos no son tan potentes y son más más lentos, tienen mayor lapto.

[01:39:00] Joaco Malig: Ya.

[01:39:11] Carlos Dominguez: Y vi también por ahí, preguntaron en la comunidad. Si ustedes ponen lo es agente. Copen Router, tenemos varios vídeos de un vídeo donde benja, donde explica qué es, cómo crear la cuenta, cómo sacar la piki, etcétera.

[01:39:26] Joaco Malig: Qué grande sea, ya sacó también su Tenemos ya varios compartiendo ahí sus workers en el bien momento momento importante. importante destacarlo. Hay varios que están haciéndose de un arnés especial acá en la Comunidad. Yo tengo el agrado también de poder utilizarlo. La verdad que es una locura. Me refiero al arnés de Forsch son arnés. Podríamos decir, pensado especializado para la creación de aplicaciones web, aplicaciones o herramientas desarrollado por este buen hombre y es un producto de él. No es un recurso de la comunidad de imperio, pero gentilmente, los hermanos cordero han facilitado, no luego de de de de que también Carlos haya demostrado con múltiples casos y testimonios que eso es una locura. Quiero saber cuántos de acá están utilizando Fordge porque si no te invito.

[01:40:34] Carlos Dominguez: Vamos a.

[01:40:35] Joaco Malig: Mirar a.

[01:40:36] Carlos Dominguez: Al 100. Y tenemos ahí un Se vienen sorpresas.

[01:40:39] Joaco Malig: Sí, Sí, hay un premio.

[01:40:42] Carlos Dominguez: De alguien aquí arriba les dejo el código Q. R.

[01:40:47] Joaco Malig: Arte de magia, arte de magia para que lo lo lo puedan ver también en el en el apartado de beneficios dentro del us agenteco. Lo invitamos a revisar ahí Otros detalles de este arnés De verdad está buenísimo, y con eso también apoyan el trabajo que hace Carlos para todos nosotros. Así que una una locura están quedando pocos cubos antes de el número 100, porque luego de eso va a cambiar el sistema de Forsch. así que pasan a ser los 100 primeros fundadores. Podríamos decir el amigo Carlos.

[01:41:24] Carlos Dominguez: Fundadores. Así es. Estamos en 90. Nos quedan 10 espacios para llegar a los 100. No va a cerrar Fordge después de eso, simplemente va a evolucionar. Y el comprador número 100 que al final es aleatorio, porque ustedes no pueden saber por el Comprador Número 100, va a tener una suscripción de por vida a la evolución de Forsch que se va a llamar Forge Cloud.

[01:41:50] Joaco Malig: Y bueno, una de las cosas que fue desarrollada por Forsch es precisamente el dashboard de agentes de Whatsapp, ese mismo que ustedes tienen disponible en código abierto, Open source para poder modificarlo a lo que requieran para poder extraer ciertas funcionalidades que ya tienen agentes de Whatsapp corriendo. Eso fue desarrollado. Confort, una verdadera locura respecto de eso, amigo, quería aprovechar ahí unas preguntas de e incluso del dashboard de agentes, pero Jaime que la tengo por acá maximiliano valladares dice: tengo una duda, me instalé con el One Click, el Whatsap Zas. Y me di cuenta de que no lo dejé ningún reto de Github y en Bersel, Cuando abro el source me tira el repo de Carlos en se ha hecho en gízuf La pregunta es: ¿hay alguna forma otra forma de llevarlo a mí a mi Github y trabajarlo en Anti Gravity otra vez, sin tener que comenzar desde 0.

[01:43:03] Carlos Dominguez: Sí, tienes tú tal cual directamente en tu directorio. Digamos, puedes tener el puede ser un diploy directamente de a Versell desde el el directorio en el que estás sin conectarlo a a Youtube. Pero cada vez que tú hagas un cambio, tienes que hacer un ridiploy, tienes que volver a mandar a Youtube, volverlo a mandar a perdón a Bersell, volver a mandar a Bersell tienes que hacer rediploys manuales. Si tú conectas directamente tu repositorio que tienes local a Github, conectas en versela S de Youtube. Cada vez que tú hagas un cambio. Cada vez que hagas un push que lo hemos visto en la clase de Github a Maine se sincroniza y automáticamente se hace el Replay se va actualizando. Si tú ya tienes ese código en local y te está funcionando directamente, puedes hacer un pedir la Cloud code tal cual. Así tráeme un repostero remoto de Githoub que se llame. no sé, agentes de Whatsapp 2 y te va a crear el repositorio. Entonces tú ya te puedes ir a ver Cell ese diploy que ya tienes. Lo vas a tener que cambiar conectándole con el nuevo repositorio de Github y vas a tener que cambiar obviamente tus secretos, si es que que cambiaron los secretos, si los secretos son los mismos, entonces no tienes que hacer ningún cambio de de secretos. No sé si se entendió o que es. Comparto pantalla.

[01:44:37] Joaco Malig: Me preguntaste a mí, es que.

[01:44:39] Carlos Dominguez: Sí.

[01:44:40] Joaco Malig: A los.

[01:44:40] Carlos Dominguez: Toma tomaría baja.

[01:44:42] Joaco Malig: Lo que.

[01:44:43] Carlos Dominguez: A lo que.

[01:44:43] Joaco Malig: Yo sé, yo sé, yo siempre estaba preguntando a quién hizo la pregunta a maximiliano. Preguntémosle: preguntémosle si es que hay alguien que no le haya quedado claro. Pasa que es algo que hemos hemos hemos comentado en varias sesiones de Mycodding. trabajar con Github es necesario, sobre todo para el versionado, no las nuevas, las nuevas mejoras future y cosas que irán construyendo. Eso va quedando guardado y de hecho, tenemos una clase específica de Github.

[01:45:10] Carlos Dominguez: Muy interesante.

[01:45:12] Joaco Malig: Eso búscala porque estoy mirando más preguntas para poder amigo. Tuvimos sesión récord. No lo comenté porque estábamos a tope, pero siento, No recuerdo si 130 o 140 conectados. Una locura. obviamente estamos haciendo nuestro mejor esfuerzo en tratar de contestar todas las consultas. Si se nos pasó alguna, te invito a que te acerques al chat y la tires. Nuevamente, esa forma terminamos de estrujar el cerebro del que tengo aquí a mi lado y en te pido disculpas, es que hay alguna pregunta que no se me pasó, pero estamos aquí a tope.

[01:46:01] Carlos Dominguez: Igual si alguien quiere abrir su micrófono y lo pasamos al frente tenga alguna duda.

[01:46:05] Joaco Malig: De una de una de una. Quisiera agradecer a todos los ya antiguos miembros de la Comunidad que están también en el chat muy activos. Respondiendo todo tipo de preguntas Aaron, Tenemos a Juan tenemos a rosa, Tenemos Hay un montón de verdad que Ángel también, que ha estado ahí muy activo. Tenemos a Rodrigo Eduardo, muchas muchas gracias a todos, chicos chicas. Lo Máximo José Rafael dice una duda, Carlos has pensado en montar un Agentic o West para controlar visualmente varias Iacloud, Codex Open Router Hermes, Mcp centralizados Apis, Entrevistada, etcétera.

[01:46:53] Carlos Dominguez: Lo pensé en su momento, pero no, no lo he desarrollado. Es más o menos un poco lo que es Paperclip. De hecho, en su momento yo empecé 1. Este ya no, no lo termino, Lo llevé a cabo, me me enfoqué en otras cosas. pero es muy parecido al al a lo que tenemos en la comunidad de motor ajéntico. y a alguien le interesa. Lo pueden descargar, pues, open source igual. Y y de hecho, tuvimos un reto para ver quién hacía nuevos módulos. Y ustedes pueden sobre ese ya ya viene incluido opencloud, ya viene incluido Cloud Code Hermes. Y pueden seguir expandiendo cualquier herramienta que que utilicen en en la computadora. Por ahí hay una pregunta que alguien decía que si se podía, si lo tenían en un V. P. S, Por ejemplo, un Hermes o en una M A. Cmini Sí, se puede, pero es mucho más complicado, porque al final el motor a gente con lee los archivos que tienes en tu en tu sistema, y buscas ciertas rutas, entonces tendrían que conectarse por S. S. H. Tener un clonado, una sincronización y se vuelve un poco más técnico, pero de que es posible es, es, ¿Es posible.

[01:48:06] Joaco Malig: Rocío dice: no tengo Github. Lo es obligatorio, no no obligatorio, pero es muy recomendable, sobre todo si vas a estar trabajando con, como decíamos alguna aplicación alguna, herramienta, algún software que estés desarrollando. Tener un control de versiones es una muy buena práctica. Piénsalo, como no sé que vas a trabajar un informe o algún archivo, vas pudiendo tener una especie de repositorio tipo Drive. Bueno, en el mundo del desarrollo y del bytecoding. Esa herramienta es gratuita. Y se llama Github, amigo compartiste el link de eso no de.

[01:48:43] Carlos Dominguez: Sí, ahí está, pero es que ya está tan activo El chat amigo que se pierde muy.

[01:48:47] Joaco Malig: Soy, no. Si estoy aquí.

[01:48:48] Carlos Dominguez: Muy rápido.

[01:48:49] Joaco Malig: Lándome las pestañas, pero estamos haciéndolo. Estamos haciéndolo. Esto está buena, seba arroz, dice amigos, yo venía avanzando un programa, seré será que esto que nos compartió Carlos se refiere a Forge. Lo podría usar para mejorar mi prototipo. Sí, confirmo, yo lo utilicé de hecho, con un un un proyecto que venía con by codeando y le implementé forch y le hace una revisión, y te hace mejoras para poder construirlo. Básicamente. es este arnés viene a condensar un conjunto de buenas prácticas y de herramientas específicas que funcionan muy bien entre ellas para el desarrollo de aplicaciones. Entonces se cree que ya tienes algo andando. ¿puede hacerle ahí un comando. ¿me recuerdas cuál es ese comando amigo.

[01:49:39] Carlos Dominguez: Sí. De hecho, ahí les dejé en el chat un post que hice en la comunidad sobre qué es forge, donde tengo también varios testimonios de muchos de ustedes y un vídeo explicando más o menos qué es lo que hace por si aún queda muy, muy claro. Es más fácil que vean la de palabras de otros, como les ha ayudado, como les ha resuelto ahí parte tengo un vídeo con 5 min explicando un poco más a fondo en su momento, cuando tú lo usaste amigo Thai. No existía el comando como tal, pero ya lo tenemos. Así que force. Es algo que yo voy actualizando a cada rato. Tenemos ahorita en Forge 2 comandos, 1 que es auditar tal cual diagonal. Auditar. Y otro que es diagonal. Temple. Auditar es cuando vas a iniciar y quieres auditar tu proyecto para ver que tienes cómo está construido, etcétera. Y el diagonal templa es cuando ya terminaste tu proyecto o ya tienes un proyecto terminado te hace todo: una revisión a nivel: escalabilidad, vulnerabilidad, seguridad, errores para darte propuestas de cómo mejorarlo antes de que salgas ya a a producción y Eduardo pregunta si Forsch ocupa póster además de su país, Forsche tiene configurado como un como bas que vas. Es backend Asa Service tiene la opción de utilizar su parabase o ins forge que los 2 son a base de postres. S Q. L, Pero puedes utilizar cualquiera de los 2. Y al al final puedes usar lo que tú quieras. Pero la ventaja de forge es que te recomienda más o menos con qué Stack quedarte para que tú no tengas que estar adivinando o averiguando qué funciona o qué no funciona.

[01:51:19] Joaco Malig: Bien. hay algunas manos arriba, vamos a ir con ellas en breve. Tenemos algo así como unos, 10, 15 min más. Y para tengo acá una última pregunta del chat. Y vamos con eso. Óscar dice hola. Yo no sé si ya lo han hablado, pero está bien usar antigravity con jeminay y meterle las extensiones de Codex y cloud code para optimizar y ampliar los límites. Si es buena práctica. Escuché que mencionan Open Router. También se puede incorporar. ¿ No a ver desde aquí.

[01:52:03] Carlos Dominguez: Gravemente. Estamos hablando anti gravita y de.

[01:52:05] Joaco Malig: Sí.

[01:52:06] Carlos Dominguez: Hombre que se.

[01:52:07] Joaco Malig: Primera pregunta que hay que hacer.

[01:52:08] Carlos Dominguez: Casi nadie usa todavía el otro anti gravity.

[01:52:12] Joaco Malig: Yo diría que sí. Si no, no le puedes instalar las extensiones. Además. entonces a ver antigravity ideo visco. Básicamente lo mismo tiene esa ventaja, no de que tú puedes instalar estas extensiones de Cloud o de Codex y poder trabajar con esos 2 arneses, de forma paralela. tienen contextos diferentes, igual, O sea, trabajan sobre un mismo repositorio. Pero lo que vayas conversando con un arnés no lo sabe el otro, entonces cuidado con que se pisen y puede ser buena práctica. Por ejemplo, el punto de vista de y el a ser analizar ciertos temas de ciberseguridad. Esto de los red limits, por ejemplo, verificar que un arnés está implementando correctamente eso o que no hay avisos, no hay llaves expuestas en el Frontend. En fin, se ha conversado esto en otras sesiones y te invito a que puedas ahí a conversar con el buscador del Owens agenteco, porque seguro te va a aparecer en varias sesiones de bycoling para que las puedas revisar de acuerdo.

[01:53:29] Carlos Dominguez: Si no me equivoco, lo vimos en la versión pasada o antepasada justamente esa esa duda, porque al final, el de Gravity Ides. lo mismo que visual studio code en en para ponerlo simple. Y si en esa sesión vimos esa parte de configurar poder utilizar tu extensión de Cloud Code, tu extensión de Codex dentro del de el mismo I D e pedir una cosa Codex, mientras le pides otra cosa de Cloud. Code, haces una au auditoría, e incluso vimos que hay un plugin que de Codex que te permite correr Codex dentro del arnés de Cloud Code dentro de la extensión de Cloud Code, y que básicamente, Cloud Code le pide una segunda opinión a Codex para poder validar cualquier cosa que tú necesites.

[01:54:15] Joaco Malig: Así es George. No sé si está ahí atento para hacer la pregunta. Cuéntanos con la mano arriba.

[01:54:23] Yonsmer Hernandez: Estoy por acá.

[01:54:24] Joaco Malig: Perfecto. Cuéntanos.

[01:54:25] Yonsmer Hernandez: Gracias por el paso por toda la genialidad. Lo primero que todo, sí.

[01:54:32] Joaco Malig: El hombre. Aquí ya estoy de copiloto nomás.

[01:54:36] Yonsmer Hernandez: Me tiene con las neuronas fritas, literalmente y.

[01:54:39] Joaco Malig: Imagínate yo que estamos aquí a Full con el chat. Estamos haciendo lo mejor que podemos, pero está increíble. Gracias por la.

[01:54:45] Yonsmer Hernandez: Haciendo súper bien. Gracias.

[01:54:47] Joaco Malig: Gracias a ti.

[01:54:48] Yonsmer Hernandez: Mi pregunta es sobre forge, Como saben, soy nuevo. ¿cómo le instalo? Cuál más o menos por arriba? Un proceso es un agente, O sea, sé que es Warnet, pero como todavía no estoy muy ducho, lo instalo como un agente que, como hago con esto que tiene cuando lo compro.

[01:55:09] Carlos Dominguez: Qué?

[01:55:10] Joaco Malig: Es muy.

[01:55:10] Yonsmer Hernandez: De de.

[01:55:12] Carlos Dominguez: Tú respóndele, amigo, tú, como experiencia de usuario.

[01:55:15] Joaco Malig: Experiencia de usuario. Soy el tester número 1 en esto, así que he estado buen rato probándolo, pero pensemoslo en palabras simples para que todos puedan entenderlo. Es un arnés, efectivamente, técnicamente. Es un conjunto de carpetas con diferentes archivos. Esos archivos traen instrucciones de diferentes agentes, Skills y un montón de otras cosas que lo podemos condensar en un repositorio es un repositorio que tú vas a poder encontrar en Github y que lo vas a descargar en tu ordenador. Lo vas a dejar en una carpeta disponible como si fuera una plantilla. Por lo tanto, cada vez que tú quieras iniciar un nuevo proyecto, hay una. Hay un atajo que 1 también puede instalar en tu ordenador. Y eso, ese atajo que es un algo que vas a poder escribir en la terminal a la hora de iniciar un nuevo proyecto. Recordar que cuando trabajamos con Cloud code o cualquier otro agente cli te ubicas cierto en una carpeta por cada proyecto es una carpeta específica. Tú lo que vas a hacer es ejecutar ese comando ese alias. Y eso automáticamente va a traer este template de subcarpetas este arnés dentro de esa carpeta de tal forma de que tú puedas iniciar el desarrollo, pero de una forma muy amigable porque te va a ir haciendo diferentes preguntas. Una vez que ejecutes el comando forge dentro de esa carpeta ya con el repositorio instalado y se inician una serie de preguntas respecto de qué tipo de aplicación o herramienta quieres desarrollar? Y te va a ir haciendo preguntas bien específicas que termina siendo lo importante, no la el. El El proceso de planear debe ser en donde más tiempo y recursos dedicamos, cosa que después. una vez teniendo claro el Blueprint y lo que se quiera desarrollar. nada más, echar a correr el desarrollo. Esos a grandes rasgos estamos bien, amigos.

[01:57:27] Yonsmer Hernandez: Perfecto. Sí. Genial. Ahora, en este caso, yo estoy ahora en un proyecto de un website que ya está empezado ya en caso de que yo quiera usar Ford. Lo tengo en B Scode. Abro otra ventana de Cloud, y le digo que vaya a buscar esta carpeta y y se puede, o sea, puede empezar a trabajar en el proyecto que ya yo empecé algo así.

[01:57:50] Carlos Dominguez: Sí, de hecho, mira, te voy a dejar en el.

[01:57:52] Yonsmer Hernandez: Mhm.

[01:57:52] Carlos Dominguez: En el chat. un vídeo de Youtube que subí a mi canal de Youtube, donde explico cómo instalar forshe cómo iniciarlo y cómo meter forsch a un proyecto ya existente.

[01:58:03] Yonsmer Hernandez: Muy bien respecto a algunos. Perfecto. Gracias.

[01:58:07] Carlos Dominguez: Y ahí mandó otro mensaje amigo. Estamos en el forjador 96. Así que solamente estamos a 4 y.

[01:58:12] Joaco Malig: A o.

[01:58:13] Carlos Dominguez: Sí.

[01:58:13] Yonsmer Hernandez: Yo voy a hacer el 100.

[01:58:14] Joaco Malig: Para todos, a la.

[01:58:16] Yonsmer Hernandez: Lo que nos.

[01:58:16] Joaco Malig: No es que.

[01:58:17] Yonsmer Hernandez: Hombre.

[01:58:18] Joaco Malig: Que no hay 101, No.

[01:58:19] Yonsmer Hernandez: No, yo soy el 100.

[01:58:21] Joaco Malig: Cuéntanos si están listos para pasar adelante un placer un placer. Yo no sé aeronaves con cámara activa, así que a ti. Si te pasamos adelante, cuéntanos. Si estás ahí con micrófono. Hola, amigo.

[01:58:36] Aaron Torres: Cómo están mucho gusto.

[01:58:39] Joaco Malig: Agradecidos. Por tanto, apoyo que nos prestas en la sesión.

[01:58:42] Aaron Torres: Encantado. Al contrario, esto es riquísimo, estar en todas las sesiones. Aprendí demasiado. De hecho, mucho de lo que he aprendido es por estar en las sesiones, escuchando súper recomendado a todos los que están aquí. Metanse escuchar. Y es también otro aprendizaje Entonces especial bycoadming. Gracias. Paco. Gracias.

[01:58:59] Joaco Malig: Es como.

[01:58:59] Aaron Torres: Sífocarlos? Ah, Bueno, es una pregunta a respecto a un agente por ahí. Kevin Santacruz está hablando de un Skaper. Yo estoy haciendo varios agentes que están integrados en una P doble o A, pero tengo una duda. He notado que muchas, muchos compañeros mencionan que cuando están haciendo captura de clientes en frío, ocupan una cuenta guapa o una cuenta de Whatsapp y Whicloud, un número para contactarlos. Yo estoy haciendo algo parecido a un skater. Tengo un skater agente buscándome en Google Maps, prospectos, Leads y tengo otro que los contacta. Pero llegué a una a un punto en el cual me cuestionaba si los metía a todos en una sola cuenta de Whatsapp, Y dije, si corre el riesgo de que me lleguen a bañar a esta gente que capturan los leads en frío. Toda La cuenta que tengo vinculado porque son varios agentes que usan esa misma cuenta para comunicarse con el cliente. Se me va a caer. Entonces mi pregunta o era como confirmación si es conveniente que yo separe ese screaper perdón, ese esa gente que captura los leads en frío de la cuenta principal que voy a usar para comunicarme con clientes que, ya, por ejemplo, hay otros agentes que hacen un proceso de pago. Llevan un proceso de facturación. Llevan un proceso de atención al cliente, pero separarlo para que no se me caiga, la cuenta principal, que es donde ya tengo a los leads calientes, no a los Leeds. Bueno, ya a los clientes ya confirmados era más que nada como hacerlo así, o si está bien o.

[02:00:29] Carlos Dominguez: Creo que está bien. Bastante bien. Tu análisis. Al final, estás usando whitecles. ¿correcto?

[02:00:33] Aaron Torres: Sí.

[02:00:33] Carlos Dominguez: Ok Cloud es un método oficial. Así que los riesgos de baneo ahí ya bajan muchísimo a que si ocupáramos directamente Evolution Apic como recomendado en su momento en la en la Comunidad y para los nuevos, probablemente que están entrando por Whatsapp. Si buscan. Le va a ser toda información de Evolution Api. Tengan en cuenta que eso ya es información, no está obsoleta, porque quizá se puede utilizar y tenemos personas como como Tomás, un miembro muy activo que hasta la fecha me parece que sigue usando Evolution Api. pero yo lo recomiendo, que está bien. Si lo quieres utilizar para uso personal, si se lo quieres dar a un cliente ya corres el riesgo de que le van en la cuenta. Tú estás usando Wicloud. Es una herramienta oficial. Es un B. S. P. Que es un un proveedor de de, digamos, que de soluciones directamente autorizado por meta. Entonces no hay ningún problema, pero cuando sí podemos tener riesgos de de baneo. Cuando la gente reporta tu cuenta. Ya ves cuando es la primera vez que alguien te escribe por Whatsapp hasta arriba, te dice reportar spam. Si tienes muchos reportes, entonces metas. Y es como una alerta como que okay, guau, ¿Qué está pasando? ¿por qué hay tantas personas reportando. Al ser una prospección en frío tienes altas. Probabilidades de que te reporten porque hay 0 contacto. Y si a alguien le llega un mensaje sin que tú seas el contacto o sin más decir que esté guardado como contacto, pues les va a salir hasta la opción ahí arriba que dice: reportar spam y salirte, no del del chat. Entonces, si subes el riesgo de baneo, entonces creo que es muy inteligente dividir el número de prospección en frío contra el otro número justamente por ese tema de que si te reportan con 5 personas. Te reporten como spam. Ya es un flag para que el meta pueda bañar ese número a lo mejor no permanente puede ser temporal, pero si te digamos, pararías el modelo de negocio que traes.

[02:02:15] Aaron Torres: De hecho lo separe, y también le puse la opción para que pueda usarlo con diferentes números en caso que me den debajo número pueda meterle otro y siga activo y no esté conectado a la operación principal y otra rap.

[02:02:24] Carlos Dominguez: Ahora perdón ojito con eso que mencionaste muchas veces no van banear el número de teléfono. otras veces van en el portafolio comercial y otras veces banean la cuenta de Facebook. Así que si tú tienes un número y te lo banean y lo cambias a otro y sigues mandando mensaje, pero te lo vuelven a bañar a lo mejor Ahí meta, ya dice ojo con Aaron que es lo que está haciendo. Vamos a ponerle un Vamos a mandarle a la banca, digamos y ahora te congela en tu cuenta de de Facebook por una semana, entonces no importa que quieras cambiar de número, no te va a dejar porque ya identificaron que eres tú el que está infringiendo, porque al final el meta no le gusta la prospección del frío. Pero entonces detectan que eres tú el que está infringiendo sus políticas. Y aunque tú cambies de número. digamos que pueden ir a verlo. Esto como si fuera un embudo, no pueden primero bañar el número, luego pueden bañar tu portafolio comercial. Y por último, pueden bañar directamente tu cuenta de Facebook. Entonces, mientras más vas trabajando en ese embudo. Más grave se va volviendo el asunto hasta un punto que no importa que quieras cambiar de número, no vas a poder a menos que tengas otra cuenta de Facebook, donde le creas un nuevo portafolio comercial, donde metas un número nuevo.

[02:03:34] Aaron Torres: Puedo usar whicloud con Wava, con Whatsapp business o con un whatsapp sencillo.

[02:03:39] Carlos Dominguez: Wicloud es únicamente para Whatsapp business, no whatsapp regular, puedes utilizar el coexistens o el whatsapp a P I.

[02:03:46] Aaron Torres: Okay. Y última pregunta. ¿te banea también por mensajes masivos, porque, por ejemplo, estaba pensando en un agente para marketing sobre los clientes que ya están y enviarle únicamente a clientes que ya están registrados. Eso también puede ser riesgo de baneo.

[02:04:01] Carlos Dominguez: No, Pero tienes que usar sí o sí plantillas.

[02:04:04] Aaron Torres: Okay.

[02:04:04] Carlos Dominguez: Tienes que mandar a programar una plantilla y ojo. No te banean. Pero si te meten un strike, digamos si tú mandas, una plantilla que mandaste a probar como utilidad, pero en realidad es una plantilla de marketing. Puede ser que ni te la prueben. Pero si te la aprueban y tú mandas, no sé una de utilidad, y estás dando un un descuento. Estás haciendo una oferta que al final se entiende que estás haciendo marketing, si corre el riesgo de levantar esas sospechas y que te identifiquen meta como que vamos a echarle más ojo a que está haciendo directamente. Es muy especial. Meta en ese aspecto. Con esto.

[02:04:40] Aaron Torres: La que es que.

[02:04:41] Carlos Dominguez: El límite de mensaje lo pone la cuenta. Si tu portafolio comercial no está verificado, tienes un menor límite de mensajes versus un portafolio comercial que sí está verificado, y cómo lo verificas simplemente si tu Facebook o tu cuenta tu portafolio comercial está a nombre de aaron torres. Tú tienes que subir una constancia de situación fiscal. Tienes que subir un comprobante de domicilio, luz, agua, lo que sea para meta, vea que efectivamente, tú eres quien dice ser. Y con eso te verifican, te aparece la palomita azul y te aumentan el límite de mensajes que puedes enviar.

[02:05:11] Aaron Torres: Gracias. Muchas gracias.

[02:05:13] Carlos Dominguez: Nada.

[02:05:15] Joaco Malig: Buenísimo. Aaron gracias a ti, también tremendo, aporte y mucho, mucho apoyo a todos. Aquí buenísimo. Seguimos. Juan Antonio cuéntanos estáis disponible ya para pasar.

[02:05:27] Juan Antonio Salazar Rodríguez: Hola, ¿Qué tal.

[02:05:29] Joaco Malig: Que tenemos ahí. Ahí. Ya tenemos a ya con su porche.

[02:05:35] Juan Antonio Salazar Rodríguez: Acabo de pagarle. Estamos batallando. Muchas gracias.

[02:05:42] Carlos Dominguez: Sí.

[02:05:42] Juan Antonio Salazar Rodríguez: Me encanta la tecnología y me y tengo mucho tiempo picándole a esto de de la inteligencia artificial. He hecho algunas desarrollos este sin saber nada. Pero he construido cosas que me han funcionado y pero pero estar escuchando la plática y y tratar de seguirles. El ritmo con con tanta terminología. Es bien complicado. pero les agradezco mucho. La verdad. Es muy útil. La pregunta, Básicamente, sigo sin entender bien los agentes ¿Cómo funcionan si los agentes de Whatsapp son distintos o se hospedan en otro lugar, o también en Cloudfield.

[02:06:19] Carlos Dominguez: Los agentes de Whatsapp viven donde tú quieras que vivan. Al final, un agente tiene diferentes capas. Digamos, no vamos a verlo como una cebolla. El agente de Whatsapp. La gente se comunica con el agente a través de Whatsapp, no Entonces, como que el canal de comunicación. ¿es ese el procesamiento, toda la lógica de qué es lo que pasa y todo eso. Tú lo puedes tener hospedado. En en ese caso, cloudfare lo puedes tener hospedado en en 8. N, Lo puedes tener hospedado como un microservicio en tu V P. S que donde tengas el mismo en 8 N pue o o limpio, lo puedes tener hospedado directamente en una web. App como el Dashboard, que que que les compartimos el repositorio. Eso no viven en cloudfair, que eso no viven en 8. N Digamos que toda la lógica. Todo el procesamiento es código puro que está viviendo en Bersell, que es donde hicimos como que el Diployd y utiliza su Pabise para conectarse a al sistema. Entonces, al final es la gente. Son diferentes capas. Una es el medio de comunicación, una es todo el procesamiento lógico. Otra es la base de datos. Y tú puedes tenerlo repartido en diferentes lugares según a ti, como te convenga por costo, por estructura, por modelo de negocio, etcétera.

[02:07:46] Juan Antonio Salazar Rodríguez: Pero ustedes acostumbran a usar Cloud fer también para Whatsap.

[02:07:50] Carlos Dominguez: Yo en lo personal, no he levantado ningún agente de Whatsapp en Cloudture. Lo que sí podrías hacer, como mencionaba es que tú, tu agente, Whatsapp, que viven en 8 N o que vive en código mande a llamar a su agentes, poniéndolo así de claustro a que hagan ciertos procesos que van a requerir, como que un proceso un poquito más largo de memoria de consulta y que no quieres saturar a tu agente principal, que es el que está comunicando.

[02:08:16] Juan Antonio Salazar Rodríguez: Okay. Ahora Forge es un desarrollo, una herramienta que ustedes hicieron o tú.

[02:08:23] Carlos Dominguez: Es una herramienta que yo, como Carlos Domínguez, y sé que no es parte del imperio. Argentina es parte de la comunidad es un desarrollo que surgió aparte de una necesidad mía que yo resolví. Me funcionó muy bien. La validé con ciertas personas como Xaco me dieron como que el Ok, eso está increíble. Y ya la abrí al al público para que cualquiera la pueda la pueda utilizar simplemente más.

[02:08:45] Joaco Malig: Importancia clara.

[02:08:46] Carlos Dominguez: Dieron como autorización de de publicarla y de mencionarla, pero no está relacionada a la Comunidad. Es algo que yo desarrollé.

[02:08:54] Juan Antonio Salazar Rodríguez: Y y y.

[02:08:55] Joaco Malig: Yo creo que perdón no es la excepción. Nosotros nos interesa mucho de que quienes tengan algún servicio algún producto que ofrecer puedan ofrecerlo también acá dentro de la Comunidad, si es posible, con alguna algún beneficio algún descuento especial? Mejor aún, Pero como lo hemos comentado en varias ocasiones. Existe un marketplace en el Foro de la comunidad. Ahí en School, donde ustedes pueden ir a ofrecer sus servicios o solicitar servicios. O sea que por ahí se dan cuenta de que no tienen el tiempo, quizás para destinar en el desarrollo de alguna herramienta en particular que les urge que requieren hacerlo pronto. Pueden preguntar por alguien más que les desarrolle esa solución por ustedes, ya tenemos esa invitación. Así que para todos quienes están viendo y viendo la grabación, también los invitamos a que compartan dentro de esta tremenda comunidad y si se puede, con un precio especial, como lo está haciendo Carlos mejorado.

[02:09:59] Juan Antonio Salazar Rodríguez: Y terminado. Ford también es un arnés. Dijiste, ¿verdad? Es similar a al Arné. Cuando 1 instala la la comunidad y todo el imperio. ¿cómo le llaman el toda la plataforma donde donde vemos los vídeos y todo bueno, lo cierto es School, el o ese el la comunidad, o ese es también es cuando se instala.

[02:10:21] Joaco Malig: El o es agenteco. Es un.

[02:10:23] Carlos Dominguez: Una web.

[02:10:24] Joaco Malig: Es una página web. Es una web App que busca ser un complemento school para resolver varias deficiencias que hemos visto en School, particularmente en lo que tiene que ver con el buscador de recursos buscador de mensajes, comentarios, cosas relevantes que nos permiten poder resolver dudas, no ir directamente al buscador. Hoy en día del us agenteco, Te permite dar con el link directo a una a una clase o a un recurso dentro del school del classroom o a algún posteo, mientras que eso en School no funciona tan bien, entonces tómalo como una plataforma complementaria no viene a reemplazar Skuld. No es tampoco un arnés ajeno.

[02:11:10] Juan Antonio Salazar Rodríguez: Cómo se llama el el la otra herramienta que compartieron cuando 1 se.

[02:11:13] Joaco Malig: Motor hace antiguo.

[02:11:15] Juan Antonio Salazar Rodríguez: El motor aéntrico. Eso sí, es un arnés.

[02:11:18] Joaco Malig: Tampoco es es un es una interfaz. Es un dashboard que te permite visualizar en tiempo real el consumo de inteligencia artificial en tus diferentes suscripciones. Ver la rentabilidad que estás teniendo, considerando que hoy en día el precio de las suscripciones de inteligencia artificial es muy barato para lo que representa. Si es que 1 lo pagara directamente por A, P I, entonces ahí 1 puede tener a la vista, no en este en esta interfaz. cuánta rentabilidad le estás sacando a tu suscripción de de de poner ahí también puede estar.

[02:11:54] Carlos Dominguez: Término arenés.

[02:11:55] Joaco Malig: Arneses.

[02:11:56] Carlos Dominguez: Sí, perdón, amigo. El término arnés es, es, viene tal cual del caballo, no del arnés que le montas. Un caballo ahorita. Nosotros estamos hablando nada más de arnés, pero el es como un air harnés. No es un arnés para domar una guía ta así textual, Te acabo de mandar en el chat porque me queda claro que es un concepto difícil de aterrizar, porque muchas escuchamos Okay a gente Arnés modelo. El L. M. ¿qué es 1 que es otro donde vive Justo Esa es una clase que tuvimos de bitecoding donde desmenuzamos el tema de Arnés. Y lo pusimos sobre la mesa. Ok. ¿qué es cloud code que es Hernés que es Open Klow, que es forshe que es un arnés. ¿cuál es la diferencia con con Claudia y con el chat, con Codex, con G P, T. Todo eso lo vimos en esa clase y desmenuzamos todos esos términos. Y también ahí está la presentación para verla, para poder entender todas esas diferencias, porque hasta la fecha todavía son muy confusas porque puedes utilizar. por ejemplo, Cloud code como tal. Cloud code es un Arnés dentro de Cloud Code. Tú puedes utilizar modelos de Cloud. Ya es otro término modelo. Esos modelos de Cloud que son. L. L. Ms: es otro término. Forsche es un arnés, pero Forge puede estar dentro de Cloud. Entonces tienes un arnés dentro de un arnés. Entonces es un poquito complicado, pero justo en esa clase, lo desmenuzamos todo.

[02:13:12] Juan Antonio Salazar Rodríguez: Okay. 1 000 Gracias. Muchachos.

[02:13:15] Carlos Dominguez: Nada.

[02:13:15] Joaco Malig: Un plaza.

[02:13:16] Carlos Dominguez: De y.

[02:13:16] Joaco Malig: Mi, Te.

[02:13:17] Carlos Dominguez: Amigo personal.

[02:13:17] Joaco Malig: Anticipado de las sesiones de los de Hola. Las sesiones de Boarding, que tengo el honor de dirigir los días lunes o.

[02:13:24] Carlos Dominguez: Ahora sí me toca a mí.

[02:13:25] Joaco Malig: A participar.

[02:13:26] Carlos Dominguez: Con este crack.

[02:13:27] Joaco Malig: Sí a la Así que ahí vamos a estar explicando ese tipo de conceptos más más más esenciales, no para entender todo este mundo de cosas que estamos viviendo, de acuerdo. Así que te esperamos, dentro de una de esas sesiones un placer y nos vemos.

[02:13:45] Juan Antonio Salazar Rodríguez: Gracias.

[02:13:46] Joaco Malig: Por ahí seguimos.

[02:13:47] Carlos Dominguez: Tenemos un Flash Junior, Rodrigo.

[02:13:51] Joaco Malig: Llegamos? Sí.

[02:13:52] Carlos Dominguez: Y ese fue el comprador. Número. 100.

[02:13:55] Joaco Malig: O en vivo y en directo, está quedando grabado. Está quedando grabado a ver. Lo tenemos con algún mensajito ahí.

[02:14:04] Juan Antonio Salazar Rodríguez: Y qué iba a ganar. Perdón.

[02:14:07] Joaco Malig: Buena pregunta.

[02:14:08] Carlos Dominguez: Suscripción de por vida. Porsche es actualmente Forsche, como existe Forge. Pro. Es un sistema de compras y te lo quedas. viene unas un mo o la siguiente versión, que no es obligatorio moverte El que se quiera moverse, que es, no ya está funcionando forge donde hay muchísimas más opciones. Ya se va a volver un tipo lobol o un tipo panel, un Dashboard donde vas a tener acceso a un Marketplace entre todos ustedes colaboren y se vendan módulos, se vendan, desarrollos. vas tener todo lo que es la parte de planeación y el crisol que los que tienen forcho entienden en en la nube sin coste, porque yo absorbo todos esos costos. Así que tú vas a poder planear cualquier cosa que tengas en la mente. Y también voy a dar acceso a tal cual como yo tengo configurado mi segundo cerebro, que es todo el código, todo el conocimiento que tengo, todas las clases que hemos dado, todas las sesiones, todas las prácticas que he tenido con la I A están indexadas y us. Y los compradores van a tener acceso a a todo eso. Y básicamente hay diferentes niveles. Y Rodrigo lo que se ganó es la suscripción más alta de por vida, mientras todo el tiempo que él quiera permanecer ahí.

[02:15:16] Joaco Malig: Que grande. Muchas felicidades Así, con la suerte, no varios, comprando en vivo y en directo. Y el número 100 era cosa de el azar, felicidad.

[02:15:26] Carlos Dominguez: Cuando se las.

[02:15:27] Joaco Malig: De vida.

[02:15:27] Carlos Dominguez: Ver también un en Mi Instagram. Voy a hacer un en vivo donde voy a hacer un una suerte de sorteo, así que también va a haber más más premios para agradecer a todos.

[02:15:38] Joaco Malig: Genial, genial. Tenemos un par de manos arriba. Te parece que contestemos eso. Y vamos cerrando amigo.

[02:15:45] Carlos Dominguez: Me parece amigo.

[02:15:47] Joaco Malig: Perfectos. Cerros Cuéntanos estáis disponible para para la conversa, para la para la pregunta. No sé si está atento, sevar Ros Ok, sino ipad de Angelina. Acuérdense de actualizar los nombres ipad de Angelina. Ahí la tenemos conectada. Te vas a más adelante. ¿cómo estás en violín perdona. ¿estás mutiada? Déjame ayudarte ahí.

[02:16:19] iPad de Angeline (2): De de.

[02:16:20] Joaco Malig: Te hay. Si te escuchamos, cómo está.

[02:16:22] iPad de Angeline (2): Yo, de Ciudad de México.

[02:16:27] Joaco Malig: Es la Ciudad de México, compatriota por allá.

[02:16:29] iPad de Angeline (2): De Carlos: Sí. Sí.

[02:16:32] Carlos Dominguez: Ayer fue una locura ya con el Partido.

[02:16:34] iPad de Angeline (2): Sí. Ayer, o sea, hasta las 2 de la mañana. Hubo escándalo de gritos y bocinas y fiesta y wow, O sea, estamos de júbilo a con.

[02:16:45] Joaco Malig: Ahorrando dinero frente a los pobres. Por favor, no sigan que estamos tristes acá en Chile todavía así. Pero bueno, en qué te podemos ayudar? Angeli.

[02:16:53] iPad de Angeline (2): Yo, como Forge me puede ayudar. O sea, yo quiero hacer una página web y desarrollar una aplicación de esa página. Entonces, ¿cómo ¿cómo la puedo integrar? ¿cómo me puede ayudar? O sea, me acabo de enterar de esto ahorita? Entonces solamente me quedé en la clase, porque me pareció súper Bueno, lo que estaban hablando, o sea lo que hacía todo. Y entonces, bueno, soy curiosa, estoy empezando, pero es increíble lo que he aprendido en tan poquito tiempo y lo que he logrado también en tan poquito tiempo, sabiendo nada, o sea. solamente siguiendo las instrucciones, los tutoriales copiando y pegando. Y digo wow, o sea que que increíble, o sea, me gusta, y estaba a punto de hacer las 100, pero o sea justo mi, mi, mi mi tarjeta se venció ayer y no lo sabía, O sea mi tarjeta, se venció ayer y no me yo. Entonces me dijo que que mi fecha de vencimiento estaba, o sea, se venció hasta hasta era era hasta junio. Por eso no pude hacer el el el pago, yo, pero igual lo voy a hacer porque vi que que que está bueno, solamente necesitas entender cómo cómo, cómo, cómo lo puedo adaptar, o sea, para ver el el mejor funcionamiento.

[02:18:00] Joaco Malig: En a.

[02:18:01] Carlos Dominguez: Es tu amigo como usuarios.

[02:18:04] Joaco Malig: Me encantaría mostrar algunas de las cosas que he hecho con Ford rápidamente. Esto ya voy a hacerlo Express, para que no. No, no usemos mucho tiempo. Disculpe. Acá tengo solamente 2 pantallas. Estoy con una cantidad de ventanas repartidas por todas partes.

[02:18:20] Carlos Dominguez: Un aplauso para nuestro crack de Joaco de vacaciones en Brasil de una siesta aquí en la en la.

[02:18:26] Joaco Malig: He sido un ayudante. Quería acompañarte amigo. Miren, tengo 2 proyectos que me gustaría mostrarles. Una página web sencilla que creé para mi hermana. Esto luce, lo hice con acá. Tengo mi esto. Lo están viendo. ¿cierto? Este proyecto de.

[02:18:46] Carlos Dominguez: Eso es.

[02:18:46] Joaco Malig: Ok, Déjenme moverlo para otro lado. Bueno, básicamente una página. Es algo sencillo que perfectamente se puede desarrollar con este arnés de Forge. Algo interesante que hice. Ella es mi hermana. Tiene una agencia de marketing y me dijo, oye Joaco, necesito actualizarlo. Y yo le dije, démole aprovechando usar Fordge. Y lo interesante fue que utilicé una funcionalidad en que. a partir de, obviamente, toda la planeación, el contenido y todo lo que yo quería. O mi hermana quería tener. En esta página. El Fordge sacó a 3 agentes en paralelo a desarrollar 3 páginas web en paralelo yo en cosa de minutos, ya tenía 3 alternativas para ofrecerle a mi hermana y que eligiera qué cosa le gustaba más. y de hecho terminaba un poco mezclando. Entonces la verdad es que algo tan simple como lo que están viendo una página web o algo más complejo como esta plataforma, que es una plataforma que desarrollas un tiempo atrás también para mi hermana, que, básicamente lo que hace. Déjenme mostrarles aquí. Voy a salir para mostrar. Es un es un espacio donde y la cualquier persona puede desarrollar en tiempo récord. A mi juicio, un chat bot. Básicamente, si tú, por ejemplo Angeline, tienes una una tienda de una tienda en línea, pues agregar acá tus datos, la url de tu negocio de un Shopify, por ejemplo, Alguna tienda en línea al darle click en crear chatbot para mi negocio que bi the way es tanto para negocio como si es que tú fueras una agencia, y quisieras proveer de chat, bots de forma rápida. tus clientes. Puedes hacer este mismo proceso. Y voy a mostrarte un demo, por ejemplo, de automatic de unos amigos que ya lo tienen operativo. Esta es una tienda de unos amigos donde yo vivo, de elementos de surf y de agua. Básicamente, si 1 revisa la página real, es ésta es una tienda de Shopify que está en la página real. Pero en cosa de minutos. Creo que fueron 15 min, 20 min. Lo que hizo Automatic fue crear esta este, demo, este demo que tiene entonces el chatbo de acá a la derecha, totalmente funcional. Aquí. Bueno, estoy con un problema de de de la me nosotros que no está entrando bien aquí. Pero bueno, básicamente déjenme aquí.

[02:21:51] Carlos Dominguez: No tienes un zoom amigo.

[02:21:52] Joaco Malig: Sí. Yo creo que aparte con voy a sacar el el más y hacer ahí. Sí lo tenía todo con súper ahí, ¿sí? Entonces, básicamente, la gracia de esta herramienta es que 1 puede enviar en frío. Imagínense que al agua no es cliente mío. Y yo voy genero el demo en cosa de minutos sale un agente a scrapear la página real de esta tienda analizando todo el catálogo y arma una propuesta de chat bot en donde se genera una base de datos. Obviamente que este chat bot puede consultar a partir de esa de ese scrapping de ese escaneo del catálogo. Y en Y yo le puedo enviar entonces que fue como lo hice con estos que actualmente son. Son. Son clientes nuestros. Le envié el demo. Le dije, amigo, Sé que no tienes ningún chat bot instalado, me permití crearte rápidamente un demo. Quiero que lo pruebes. Y es. Y es interesante porque está la imagen de fondo, como si fuera la página web. De hecho, aquí creo que está con la otra foto. Se fijan ahí. Es la misma el demo totalmente funcional. De hecho, si yo le doy clic acá a las opciones de vela que vende para Windsurf me lleva a exactamente ese producto. Y Obviamente, esto también, si es que la persona lo abre desde el teléfono. está optimizado con una imagen también ficticia de la vista mobile. Así que si la persona entonces recibe el demo y le interesa poder agendar a cabo una llamada de venta con nosotros Y esta página que es un landing para cada demo. Viene con la imagen. Pueden agendar con nosotros, aparece el precio. En fin, la verdad es que es una locura. Esto es del punto de vista de el demo. Pero obviamente existe toda una interfaz que también la desarrolló Fordge, en donde nosotros podemos ver las conversaciones aquí. Déjenme entrar. Yo soy superadministrador de esta de esto y acá puedo ver las diferentes agencias que hoy en día tienen andando diferentes tiendas diferentes bots. Una de ellas es la de mi hermana. Y quiero contarles una noticia muy linda que me compartió mi hermana, de hecho, hace poco. es que en una de sus tiendas, que es una una tienda de profertilidad, es un doctor, no se las voy a mostrar. Es un doctor que ofrece servicios de fertilidad a mujeres que obviamente buscan poder ser madre y tienen este botón de Whatsap. que los lleva obviamente a Whatsapp, en donde tenemos implementado El agente, por lo tanto. le ha permitido este servicio de Automatic, creado confort poder ofrecer o aumentar la cantidad de respuestas. Creo que 140 por 100, más que el mes anterior a que lo iniciáramos. Entonces aquí podemos ver las conversaciones en tiempo real de esto que busca el agente en este caso busca el agendamiento. así como en otros casos para otras tiendas, y en poder recomendar ciertos productos del catálogo en fin. Entonces acá yo tengo un dashboard de diferentes tiendas. Yo, como como agencia, digamos, puedo ver ahí diferentes tiendas y la el estado de salud. En fin. Así que muy interesante todo esto con Forst, con Ford con Fordge en vivo, y no salió como S H. Voy a dejar de compartir. Porque, obviamente, ahora sí sí te Algo que voy a hacer ahora con Fordge es tomar este Dashboard que tenemos de Carlos y poder sacar varias funcionalidades que creo que suman mucho para lo que hoy en día es automática. Ese es un ejemplo. He hecho otras cosas. Así que invitamos a todos que están ahí construyendo con Fosch. Realmente es una locura poder apalancarse Finalmente, de la experiencia que tiene Carlos de los recursos que herramientas que se que él recomienda y tenerlo sobre todo con un camino muy fácil, muy paso a paso, a la hora de plantear el diseño de la de la herramienta. Así que con eso espero haberte haberte aclarado la la consulta. Cuéntame si hay alguna otra duda.

[02:26:56] iPad de Angeline (2): No yo a mí, todo lo cómo se puede integrar? Voy a ver el tutorial que pasó de la escuela. Ahí lo tengo abierto en mi pestaña de del ipad. Lo voy a ver ahorita, y ya con eso me quedará más claro. pero sí está súper.

[02:27:08] Joaco Malig: Y es buenísimo, buenísimo.

[02:27:11] iPad de Angeline (2): Bueno, era.

[02:27:11] Joaco Malig: Sí, vamos cerrando placer encantado a nosotros. Creo que no hemos tenido a ver. Déjame sacar aquí de pantalla. Tengo mi computadora aquí.

[02:27:27] Carlos Dominguez: A tope.

[02:27:27] Joaco Malig: Vuelto loco? Sí, no. Esto es como el tuyo. Hace un rato.

[02:27:31] Carlos Dominguez: Ya estás viendo las galpirineas.

[02:27:34] Joaco Malig: Oye hombre hoy. Hombre: sea arroz. No sé si estás para conversar, pero creo que ya estamos en tiempo. Te parece amigo que vayamos cerrando.

[02:27:43] Carlos Dominguez: Vamos ahorrando, amigo. Agradecer a todos, también a ti por tu tiempo. Ahí está sebas. Si gustas con sebas, terminamos.

[02:27:50] Sebastian Ross: Listo. Bueno, el primer día me sumé ayer en la noche porque dije que si no van a subir el precio. Creo que en en imperio, Así que Daniel ha hecho.

[02:27:59] Joaco Malig: Yo te conozco a ti. Eres de Chile.

[02:28:02] Sebastian Ross: Sí, Sí, Sí, de.

[02:28:03] Joaco Malig: Una buena parte. No recuerdo dónde, pero te he visto en alguna parte bienvenido. ¿qué? Bueno verte por estos lados para sumarte aquí, para que la gente te vea y cuéntanos mientras qué, ¿Cómo podemos apoyarte.

[02:28:18] Sebastian Ross: Y bueno. yo estoy desarrollando una una herramienta que en algún minuto me gustaría comercializar, pero de momento la estoy desarrollando. Para mí, que es como un auto setter en un un dashboard que te permita conectar a gente y de alguna forma levantar información de los posibles clientes que llenen formularios, tomar esa información y que te la grafique, como lo mandé en las imágenes que te pueda graficar, como el nivel de preparación que ya está el cliente para poder tener una llamada de cierre de alguna mentoría algún producto. Entonces estoy creando ese prototipo. Y mi pregunta era igual. Me la Re. Me la respondieron un poco, que era como esto, que ya tienen que ya descargamos de Github. Este repositorio podría de repente ver cómo conectarlo con lo que yo ya estaba creando, porque lo que yo ya estaba creando en algún minuto. Era como tanto que mi computador como que explotó, y lo tuve que subir a una nube para poder ir editándolo de nuevo, porque ya mi computador, cada vez que lo que lo hacía correr mi mac no no me aguantaba, se me apagaba el Mac. o sea, era mucha información, ese eso que estaba creando. Así que lo subí a una nube, y por ahí está avanzando de nuevo. Pero quería ver eso de Realmente hay herramientas más sencillas para esto que ya venía construyendo poder. Como resumir todo lo que construí y hacer como este análisis que dijeron con este comando de análisis podría ser una opción o ver cómo tomar lo que ustedes ya desarrollaron y incorporarlo en lo que yo estaba haciendo. Eso como algo que no sé.

[02:29:53] Carlos Dominguez: Sí, esta Skilture. La puedes descargar o la o le puedes pasar tal cual. El repositorio que compartí de de Github, que lo voy a volver a mandar porque el chat ha estado loco y y ya quedó enterrada en en algún lado. Ahí está. Entonces eso, tú lo puedes copiar tal cual sin descargar. Y se lo pasas a tu cloud code y le dices, oye, estoy en una comunidad. Me pasaron esto. Analízalo. Compáralo o Cruzalo contra este proyecto que tengo aquí y dime cómo ves que encaja y cómo podemos utilizar esta misma infraestructura para sacarlo de mi computadora y tenerlo en la nube, así tal cual, con esa instrucción tu agente puede tomar esas 2 cosas que tienes analizarlas y y que te dé la mejor propuesta. Si sobre eso te queda alguna duda, te invitaría a que pongas un post en School como que oigan. Vengo de la clase. Ya hice esto, que me comentaron. Me está diciendo que me puedo hacer camino a camino B, ¿Qué me recomiendas y seguro. Mucha gente en entre ellos, yo te podemos decir, Mira Claude, pego aquí. Esto sí. Esto no vete por aquí y sobre ese ya lo puedes ir armando, pero ese de mis mejores recomendaciones, y es lo que por fin yo hago. Mira, me encontré esto. Me pasaron esto. ¿vi esto. ¿cómo puede compenetrarse como puede apalancarse con lo que ya tengo aquí y déjalo que corra ojito. Mi recomendación es. ¿no le pidas eso a tu Cloud en la misma sesión, donde ya tienes ese problema de que se te está saturando. Tienes todos esos agentes. Abre un proyecto nuevo llámale, auditoría, agentes, análisis como tú, quieras y desde ahí referencias a Github, al repositorio que compartimos y al directorio y la carpeta donde tienes este desarrollo y que vaya y busque y se traiga nada más lo que necesite para no también contaminar eso que ya tienes ahí.

[02:31:38] Sebastian Ross: Súper. Gracias.

[02:31:41] Carlos Dominguez: Nada.

[02:31:42] Joaco Malig: Buenísimo bienvenido a la comunidad, seba. Y vamos ya cerrando entonces 2 h y media.

[02:31:51] Carlos Dominguez: Récord de ahora récord de asistencia.

[02:31:54] Joaco Malig: Récord de oro. Nunca habíamos tenido la sesión de Bitcoin tan larga. No estuvo fácil agradecerle a todos quienes estuvieron apoyando ahí en el chat, las consultas que muchas veces no da espacio para poder meterlas a la conversa. Agradezco mucho que puedan apoyarnos en eso. Preguntas que de pronto son. digamos, de otras sesiones quizás más básicas. Se agradece siempre que estén ahí todos los integrantes imperiales más antiguos, dando apoyo en las sesiones vivo también en la Comunidad, así que agradecerles un montón y nos volveremos a encontrar próxima semana de miércoles de My Goding, pero yo mañana, desde aquí puedo estar acompañando a quienes vienen aterrizando en las sesiones acá en la Comunidad en la sesión de Hola la sesión de un boarden. Así que quienes no han pasado por esa sesión han los invito cordialmente a que conversemos mañana quienes puedan también dejarse caer y ya llevan un tiempo en la Comunidad. Lo agradezco. También se arma una buena conversa. Podemos profundizar en diferentes preguntas diferentes temas. Así que es un buen espacio también para encontrarnos. Amigo. Carlos te dejo las palabras de cierre y agradecerte, como siempre, toda la experiencia que pones a tu disposición de cada la comunidad y felicidades por el tremendo éxito de Forsche, realmente te lo digo. Te lo digo de corazón. Te lo mereces porque sé todo el tiempo que le has metido a este tremendo productazo. Así que no tengo ninguna duda de que todo el aporte el valor que vas a entregarle a todos quienes están confiando en ti. Así que muchas, muchas felicidades también para ti.

[02:33:32] Carlos Dominguez: Muchas gracias, amigo. Muchas gracias a todos. Felicidades también a a Rodrigo por ser el comprador. 100. Nos vemos en la siguiente semana, tal vez no está definido el tema igual, y tomo el segundo lugar de lo que se votó igual, salgo en el Hola de mañana, ahí lo veremos, pero siempre igual. Muy seguramente fable 5. Regresará para la siguiente sesión. La última vez lo pudimos saborear muy poco. Entonces igual podríamos meterle un poco de fable 5 sonetos y.

[02:33:59] Joaco Malig: Sería buena.

[02:33:59] Carlos Dominguez: A ver ahí qué se nos ocurre. Cualquier duda que tengan, nos los van poniendo ahí en la Comunidad, los vamos leyendo.

[02:34:05] Joaco Malig: Maravilloso. Lo dejamos acá entonces abrazos a todos. Y nos vemos en el futuro chao, chao.

## Anexo B. Chat de la sesión

_Tiempos tal como los registró Zoom en el chat; pueden ir unos minutos adelantados respecto de la transcripción._

[00:04:58] Juan Antonio Salazar Rodríguez: Buenos dias!!!!

[00:05:09] Juan Antonio Salazar Rodríguez: Aqui desde Monterrey con mucha pila!

[00:05:26] Alex: buenas tardes aca desde Jujuy argentina!

[00:05:38] Juan Antonio Salazar Rodríguez: Como funciona eso de que es la idea ganadora?

[00:07:22] Mauricio Guerra HARMAK: Monterrey mexico

[00:07:22] Miguel Lopez: Hola desde Guadalajara México!

[00:07:27] Carlos A. Ruiz Diaz: Argentina, CABA

[00:07:28] Santiago: Soy nuevo desde colombia

[00:07:28] Lucas Gaeta: Pilar, Argentina!

[00:07:28] Rosy Jimenez: Cd. Mexico entré el 7 deJunio

[00:07:29] Juan Diaz: Colombia

[00:07:29] Alberto Sanchez: Hola desde Chile

[00:07:30] Fran Gallegos: España

[00:07:30] Juan García: Villa Alemana, Quinta región,  Chile!!

[00:07:30] Rocio Lavagetto: desde barcelona

[00:07:33] Sergio: Serghio Zuñiga

[00:07:33] Dean Ayala: Costa Rica

[00:07:34] Angel Zinsel: Hola desde Cuenca, España y llevo un poco más de 2 meses

[00:07:34] Pedro Sanchez: Desde Colombia

[00:07:35] Carlos A. Ruiz Diaz: Es mi primer zoom

[00:07:36] Winston Márquez: la serena

[00:07:36] Gregorio Centurion: Valencia, España

[00:07:37] Fernando López: Primera sesión de Vibe Coding. Madrid, España

[00:07:38] emilianolagunesr8961@gmail.com: CDMX

[00:07:41] Xavi Giménez: Barcelona, Catalunya, Spain

[00:07:43] Felipe: santiago de chile señor

[00:07:45] Wilson Ortiz: Hola desde Chile, región de la araucanía

[00:07:48] eve: Paraguay

[00:07:51] LESLIE_H: mallorca

[00:07:57] Sergio: Sergio Zuñiga de Chile

[00:07:58] Eduardo Salazar: Playa del Carmen, Mexico

[00:08:00] José Ignacio Ronda L.: Rancagua Chile

[00:08:07] Alex Guzman: Primera sesión de Vibe Coding Jujuy, Argentina

[00:08:08] Juan Antonio Salazar Rodríguez: Primera sesión mia desde Monterrey!

[00:08:09] Carlos Dominguez: Cancun

[00:08:39] Pequeño Saltamontes: Saludos Carlos

[00:08:43] Dean Ayala: Agentes

[00:08:44] Aaron Torres: Agentes

[00:08:44] Miguel Lopez: de agentes!

[00:08:46] Oscar Zap: Colombia, Bogotá!!! Nuevo por acá!!!

[00:08:50] Angel Zinsel: aGENTRES

[00:08:55] Pequeño Saltamontes: Agebtes de voz

[00:08:57] Juan García: Agentes de verdad y no de cartón 😅

[00:08:59] Gregorio Centurion: grande Carlos, el numero 1

[00:09:19] Pequeño Saltamontes: Es el crack de cracks

[00:10:20] Juan García: tuvo clases privadas con @Joaco Malig

[00:10:58] Aaron Torres: Están subiendo los participantes de las sesiones de Vibe Coding ! Éxito rotundo! Felicitaciones!

[00:11:06] Alfredo Mota: Seguro tiene un zoom desde OBS

[00:11:10] Alberto Carlos Fiestas Diaz: Hola a todos

[00:11:13] Juan García: ahora siiii

[00:11:20] Alfredo Mota: Ahora si

[00:11:52] Miguel Lopez: Se ve bien!

[00:11:53] Juan García: si, se lee bien

[00:12:02] Alex Guzman: se ve bien

[00:12:29] Aaron Torres: CloudFlare! Al fin!

[00:12:33] Marco Rivas: Si quizás que este Carlos en el lado inferior derecho para visualizar mejorar la pantalla

[00:12:37] Jenn M: Despues nos enseñas hacer eso

[00:12:37] Juan García: esaaaaaa!!!

[00:13:27] Felipe: esta clase queda grabada para verla despues no?

[00:13:55] Rocio Lavagetto: me tengo que ir a trabajar

[00:14:01] Isaac: Se ha reaccionado a "me tengo que ir a ..." con 👍

[00:14:02] Rocio Lavagetto: nos vemos la proxima

[00:14:05] Joaco Malig: Replying to "esta clase queda grabada para verla despues no?" / Si, todas estas sesiones quedan en el modulo de Vibecoding

[00:14:16] Felipe: Se ha reaccionado a "Si, todas estas se..." con 👍

[00:14:22] Rocio Lavagetto: dejo conectado mi ordenador

[00:14:36] Pequeño Saltamontes: Reacted to "nos vemos la proxima" with 👍

[00:14:39] Gerardo Reyes: Comunidad y en todas partes!

[00:14:49] Dean Ayala: hasta que se me pone la piel china

[00:15:02] Pequeño Saltamontes: Gracias Joaco por este tipo de clases, que no las encuentras en otras plataformas

[00:15:53] Alejandro Álvarez: Es quien tiene la capacidad de de actuar…

[00:16:04] Alejandro Álvarez: Benja lo definió en el video de anoche

[00:16:38] Rocio PoMart: Buenas tardes a tod@s

[00:16:46] Felipe: como puedo ver este live en el cel?

[00:17:00] Joaco Malig: Reacted to "Gracias Joaco por este tipo de clases, que no las encuentras en otras plataformas" with ❤️‍🔥

[00:17:03] Alejandro Álvarez: Replying to "como puedo ver este ..." / Con la app de Zoom

[00:17:24] Joaco Malig: Replying to "Gracias Joaco por este tipo de clases, que no las encuentras en otras plataformas" / me encanta enseñar de esto, prontamente se viene taller de OBS 🤞

[00:17:37] Joaco Malig: Reacted to "Buenas tardes a tod@s" with ❤️‍🔥

[00:17:43] Joaco Malig: Replying to "como puedo ver este live en el cel?" / Exacto

[00:17:48] Alain: Buenas tardes

[00:18:00] Joaco Malig: Reacted to "Buenas tardes" with ❤️‍🔥

[00:18:24] Pequeño Saltamontes: Reacted to "me encanta enseñar de esto, prontamente se viene taller de OBS 🤞" with 👍

[00:19:27] Juan García: todo bien !!

[00:19:39] Joaco Malig: Reacted to "todo bien !!" with ❤️‍🔥

[00:19:57] David Escobar: Me pasa todos los dias

[00:20:07] Juan García: Reacted to "Me pasa todos los dias" with 😅

[00:23:59] David Escobar: Fui yo, muy buena

[00:24:17] Leonardo Sarmiento: Buenas tardes Carlos y a todos los presentes 👍

[00:24:25] Joaco Malig: Reacted to "Fui yo, muy buena" with ❤️‍🔥

[00:24:47] Sebastian Ross: que es hermes?

[00:25:51] Aaron Torres: Moltbot, Calwdbot

[00:25:54] Juan García: Agente personal

[00:25:55] Jesus: moltware

[00:26:07] Sergio: Hermes era su propio Arnes? le puedo configurar un arnés  propio?

[00:26:09] Joaco Malig: Replying to "que es hermes?" / https://www.skool.com/imperio/classroom/918c2c3b?md=a5bf98d838c7440098999b9f7886fce4

[00:26:14] Ricardo Kerber: Al usar Hermes, puede ayudarme a monitorear lo relacionado a mis clientes, o solo funciona para mi usuario?

[00:27:11] Sebastian Ross: gracias, y hermes usa creditos de un llm? o al ser interno es gratuito?

[00:27:21] Sebastian Ross: Se ha reaccionado a "https://www.skool...." con 👍

[00:27:41] Gerardo Reyes: Cuando Hermes y cuando directo la app de Claude ?

[00:27:46] Juan García: hay una versión de escritorio, pero tiene otro objetivo igual

[00:27:51] José Rafael: para un asistente de whatsapp de una empresa que tiene que gestionar conversaciones citas, presupuestos, etc.. recomeindas un hermes + skills o mejor un agente especifico creado como vas a hacer ahora?

[00:27:54] Joaco Malig: https://www.skool.com/imperio/classroom/918c2c3b?md=a5bf98d838c7440098999b9f7886fce4

[00:27:57] Winston Márquez: Se ha reaccionado a "https://www.skool...." con 👍

[00:27:57] Sebastian Ross: Joaco, consulta: de esta clase saldremos construyendo un agente funcional? @Joaco Malig

[00:28:21] Cristobal Hernandez: Hola buenas, como me aconsejan ayudarme con IA para asistirme a revisar contratos que están en PDF? Algún modelo+skills? . Vi en alguna parte que al trabajar directo con archivos en PDF se gastan muchos tokens ya que los revisa mediante análisis de imagen y no de texto…

[00:28:42] Raul Pacheco: Replying to "gracias, y hermes usa creditos de un llm? o al ser interno es gratuito?" / usa creditos de  llm

[00:29:38] Joaco Malig: Replying to "Cuando Hermes y cuando directo la app de Claude ?" / Hermes está encendido 24/7 y trabajas con el desde Telegram, por lo tanto funciona desde el teléfono. Mientras que CC generalmente es para trabajarlo desde tu ordenador. Pero lo interesante es que se pueden mezclar. Que el Hermes ejecute Claude Code

[00:29:59] Joaco Malig: Replying to "gracias, y hermes usa creditos de un llm? o al ser interno es gratuito?" / O puedes usar tu suscripción de OpenAI (chatGPT)

[00:30:03] Leonardo Sarmiento: Reacted to Hermes está encendid... with "👍"

[00:30:17] Angel Zinsel: cuantos agentes incluye la version más economico de claudflare agents

[00:30:26] Gerardo Reyes: Reacted to "Hermes está encendido 24/7 y trabajas con el desde Telegram, por lo tanto funciona desde el teléfono. Mientras que CC generalmente es para trabajarlo desde tu ordenador. Pero lo interesante es que se pueden mezclar. Que el Hermes ejecute Claude Code" with 👍

[00:30:29] Sebastian Ross: Se ha reaccionado a "O puedes usar tu s..." con ❤️

[00:30:31] Joaco Malig: Replying to "Al usar Hermes, puede ayudarme a monitorear lo relacionado a mis clientes, o solo funciona para mi usuario?" / Perfectamente lo podrías conectar a un CRM y darle seguimiento a info de tus clientes

[00:30:36] Angel Zinsel: la pantalla q comenta Carlos es lo que comparte??

[00:30:45] Joaco Malig: Replying to "Hermes era su propio Arnes? le puedo configurar un arnés  propio?" / Si, le puedes instalar Claude Code dentro

[00:31:00] Joaco Malig: Replying to "hay una versión de escritorio, pero tiene otro objetivo igual" / Exacto

[00:31:05] emilianolagunesr8961@gmail.com: Como aria que estos ajentes sean marca blanca?

[00:31:18] José Carlos Hernandez: no se ve bien la presentación

[00:31:31] David Escobar: Para proyectos corporativos que son muy robustos en seguridad, cual recomiendas? (N8n, API o Claude Code + Cloudfare)

[00:31:33] Sergio: Hermes lo puedo configurar como multi tenant para soportar desde un equipo varios clients?

[00:31:59] Karla González: en qué casos específicos conviene utilizar n8n?

[00:31:59] Eduardo Salazar: Para que cuestiones usarias mas con n8n?

[00:32:05] Joaco Malig: Replying to "Joaco, consulta: de esta clase saldremos construyendo un agente funcional? @Joaco Malig" / la idea es ver casos de uso practico, si!

[00:32:07] Rene Salas: Por que claudeflare y no openclaw?

[00:32:28] Juan García: @Joaco Malig pasa un ruido de fondo creo, o soy yo ?

[00:33:10] Leyvi Cauich: Como saber la capacidad de hardware que se necesita para correr a un agente?

[00:33:19] Joaco Malig: Replying to "para un asistente de whatsapp de una empresa que tiene que gestionar conversaciones citas, presupuestos, etc.. recomeindas un hermes + skills o mejor un agente especifico creado como vas a hacer ahora?" / No se recomienda usar un Hermes como un chatbot de whatsapp, es demasiado para eso, por lo que es mejor un agente específico como chatbot

[00:33:22] Juan García: Replying to "Por que claudeflare y no openclaw?" / son cosas distintas René

[00:33:54] Aaron Torres: Replying to "Hola buenas, como me aconsejan ayudarme con IA para asistirme a revisar contratos que están en PDF? Algún modelo+skills? . Vi en alguna parte que al trabajar directo con archivos en PDF se gastan muchos tokens ya que los revisa mediante análisis de imagen y no de texto…" / Hay un recursos de Microsoft de código abierto (Markitdown) para convertirlo de pdf o doc a markdown. / Es un repo de GitHub pero hay que configurarlo con tu agente: https://github.com/microsoft/markitdown

[00:34:04] Winston Márquez: Respondiendo a "@Joaco Malig pasa ..." / si, aparece y desaparece

[00:34:13] Joaco Malig: Replying to "Hola buenas, como me aconsejan ayudarme con IA para asistirme a revisar contratos que están en PDF? Algún modelo+skills? . Vi en alguna parte que al trabajar directo con archivos en PDF se gastan muchos tokens ya que los revisa mediante análisis de imagen y no de texto…" / Idealmente trabajar el texto en archivos de tipo .md (markdown), conversa con Claude las ventajas de usar ese tipo de archivos por sobre PDFs

[00:34:22] Joaco Malig: Replying to "Hola buenas, como me aconsejan ayudarme con IA para asistirme a revisar contratos que están en PDF? Algún modelo+skills? . Vi en alguna parte que al trabajar directo con archivos en PDF se gastan muchos tokens ya que los revisa mediante análisis de imagen y no de texto…" / @Aaron Torres una maravilla!

[00:34:31] Juan García: Replying to "@Joaco Malig pasa un ruido de fondo creo, o soy yo ?" / si, por que se escucha su teclado igual ajajajaj

[00:34:35] Aaron Torres: Reacted to "@Aaron Torres una maravilla!" with 🔥

[00:34:47] Leonardo Sarmiento: Replying to "@Joaco Malig pasa un..." / Creo que es teclado

[00:34:55] Joaco Malig: Replying to "la pantalla q comenta Carlos es lo que comparte??" / no entendí la pregunta, la puedes reformular porfa?

[00:35:30] José Rafael: Se ha reaccionado a "No se recomienda u..." con ❤️

[00:35:48] Cristobal Hernandez: Reacted to "Hay un recursos de Microsoft de código abierto (Markitdown) para convertirlo de pdf o doc a markdown. / Es un repo de GitHub pero hay que configurarlo con tu agente: https://github.com/microsoft/markitdown" with 👍

[00:35:48] Marco Rivas: esta presentación queda grabada?

[00:35:51] Cristobal Hernandez: Reacted to "Idealmente trabajar el texto en archivos de tipo .md (markdown), conversa con Claude las ventajas de usar ese tipo de archivos por sobre PDFs" with 👍

[00:36:00] Juan García: Replying to "esta presentación queda grabada?" / así es

[00:36:11] Marco Rivas: Reacted to "así es" with 👏

[00:36:32] Alejandro Álvarez: Replying to "la pantalla q coment..." / Si es que la presentación que usa Carlos es lo que comparte?, al menos la de la semana pasada si la compartió, junto con una skill de los dashboard

[00:36:54] Leyvi Cauich: Como saber la capacidad de hardware que se necesita para correr a un agente? @Joaco Malig

[00:36:54] Eduardo Hernandez: ya lo tengo trabajando, de verdad que una maravilla. estoy preocupado es por la aceptación de meta para que me deje trabajarlo

[00:37:01] Leonardo Sarmiento: Replying to "esta presentación qu..." / Si

[00:37:13] Marco Rivas: Replying to "la pantalla q comenta Carlos es lo que comparte??" / me refiero al video de esta sección? lo encuentro muy bueno

[00:37:15] Aaron Torres: Ya hay una opción que ofrece Hostinger preconfigurada con Openclaw listo para usar, ¿Valdría la pena mencionar el comprar algo ya preconstruido Vs construir el tuyo propio?

[00:37:43] Leonardo Sarmiento: Replying to "la pantalla q coment..." / Se graban las clases es la sección de vibe coding la encuentras

[00:37:59] Marco Rivas: Reacted to "Se graban las clases es la sección de vibe coding la encuentras" with 👏

[00:38:03] Andrés Pintor: Replying to "ya lo tengo trabajan..." / En que aplicación propiamente estas?

[00:38:05] Juan Antonio Salazar Rodríguez: Cuantos agentes puedes tener un un Mac mini m4 16 gb aproximadamente

[00:38:11] Alejandro Álvarez: Un caramelizo… jajajajaja

[00:38:13] Fabrizio Sosa: 🥰

[00:38:19] Cristobal Hernandez: 👌

[00:38:20] Andrés Pintor: Replying to "ya lo tengo trabajan..." / Ósea cómo lo estás usando?

[00:38:37] Aaron Torres: Reacted to "No se recomienda usar un Hermes como un chatbot de whatsapp, es demasiado para eso, por lo que es mejor un agente específico como chatbot" with 💯

[00:38:43] Dean Ayala: Carlos amigo, que te gusta? que quieres cenar hoy?

[00:39:10] Andrés Pintor: Reacted to "Ya hay una opción qu..." with ❤️

[00:39:20] Alejandro Álvarez: Reacted to "Carlos amigo, que te gusta? que quieres cenar hoy?" with 😂

[00:39:24] Juan García: que lo digan las empresas cuando se cayó Cloudflare jajajaj

[00:39:54] Juan Antonio Salazar Rodríguez: Cuantos agentes puedes tener un un Mac mini m4 16 gb aproximadamente

[00:40:00] Jose Angel Navarro: FORGE aun se puede adquirir con descuento por estar en la comunidad?

[00:40:17] Yani Acevedo: Hola chicos, sería bueno un curso de Cloudflare? @Carlos Dominguez

[00:40:24] Karla González: pudieras dar un ejemplo específico

[00:40:35] Juan García: Replying to "FORGE aun se puede adquirir con descuento por estar en la comunidad?" / https://www.lafragua.dev/imperio

[00:40:37] Rosy Jimenez: Yo también quiero adquirir FORGE HOY, donde lo encuentro en la comunidad ?

[00:40:40] Fabrizio Sosa: Se ha reaccionado a "Hola chicos, serí..." con 👍

[00:40:55] Gerardo Reyes: Que tal diagramar en N8N y pasarlo a un lenguaje de programación, por el tema de escalar ?

[00:41:09] Joaco Malig: Replying to "Por que claudeflare y no openclaw?" / OpenClaw es un arnés agéntico, similar a Hermes. Y esto significa que es mucho más potente que un agente de claudefare

[00:41:20] Cristobal Hernandez: @Joaco Malig consulta técnica, a quien le puedo escribir por la cuenta de go high level? (Creo que no me llegó)

[00:41:44] Joaco Malig: Replying to "@Joaco Malig pasa un ruido de fondo creo, o soy yo ?" / gracias! arreglado, me dicen si sigue porfa

[00:42:10] Juan García: Reacted to "gracias! arreglado, me dicen si sigue porfa" with 👍

[00:42:29] Rosy Jimenez: Replying to "@Joaco Malig pasa un..." / Ya ví donde encontrar FORGE: https://www.lafragua.dev/imperio

[00:42:34] Joaco Malig: Replying to "Como saber la capacidad de hardware que se necesita para correr a un agente? @Joaco Malig" / Va a depender del uso del agente, las herramientas que ejecute, etc. Le tiramos la pregunta a Carlos en breve

[00:42:44] Xavi Giménez: @Carlos Dominguez Cuando hablas de tener muchos usuarios en el VPS y que la cosa se complica, ¿Puedes darnos algún ejemplo ? / Es decir...…, ¿te refieres a tener muchos agentes? / ¿Muchos usuarios interactuando con los agentes?

[00:44:33] Leyvi Cauich: Como saber la capacidad de hardware que se necesita para correr a un agente? @Joaco Malig

[00:44:54] Eduardo Hernandez: Replying to "ya lo tengo trabajando, de verdad que una maravilla. estoy preocupado es por la aceptación de meta para que me deje trabajarlo" / tal cual como @Carlos Dominguez lo hice en el tutorial, esta en vercel viviendo hasta donde se

[00:44:56] Aaron Torres: Gracias Joaco!

[00:45:01] Joaco Malig: Replying to "Ya hay una opción que ofrece Hostinger preconfigurada con Openclaw listo para usar, ¿Valdría la pena mencionar el comprar algo ya preconstruido Vs construir el tuyo propio?" / No lo recomendamos mucho, ya que ese VPS queda "copado" con ese Openclaw y si posteriormente quieres instalarle un n8n, va a ser más complejo. La recomendación sería arrendar un vps tipo KVM2 y luego instalar tu agente tipo Hermes/Openclaw

[00:45:22] Joaco Malig: Reacted to "Carlos amigo, que te gusta? que quieres cenar hoy?" with 😂

[00:45:34] Joaco Malig: Reacted to "Hola chicos, sería bueno un curso de Cloudflare? @Carlos Dominguez " with 👍

[00:45:48] Aaron Torres: Reacted to "No lo recomendamos mucho, ya que ese VPS queda "copado" con ese Openclaw y si posteriormente quieres instalarle un n8n, va a ser más complejo. La recomendación sería arrendar un vps tipo KVM2 y luego instalar tu agente tipo Hermes/Openclaw" with 🙏

[00:45:56] Andrés Pintor: Una pregunta un poco novata… Cloudfare entonces es otro sistema para hacer agentes como n8n?

[00:46:00] Joaco Malig: Replying to "FORGE aun se puede adquirir con descuento por estar en la comunidad?" / gracias Juan!

[00:46:20] Joaco Malig: Replying to "@Joaco Malig consulta técnica, a quien le puedo escribir por la cuenta de go high level? (Creo que no me llegó)" / escríbeme por interno en skool

[00:46:37] Jose Angel Navarro: Replying to "FORGE aun se puede a..." / Gracias!

[00:47:20] Yani Acevedo: Te adoro Carlos 🥰

[00:47:33] Kevin Santa Cruz: Que tremendo! 🫶🏻

[00:47:33] Bryan G.: oastiassss yo

[00:47:40] Rocio Pollo Martín: No se puede ser mejor!

[00:47:45] Kevin Santa Cruz: Justamente trabajo con Print on Demand

[00:47:48] Cristobal Hernandez: Reacted to "escríbeme por interno en skool" with 👌

[00:47:50] silvia: 👏

[00:47:54] Cristobal Hernandez: Replying to "@Joaco Malig consulta técnica, a quien le puedo escribir por la cuenta de go high level? (Creo que no me llegó)" / Gracias

[00:48:25] Kevin Santa Cruz: Así es Joaco :)

[00:48:32] Joaco Malig: Reacted to "Así es Joaco :)" with ❤️‍🔥

[00:48:47] Alejandro Álvarez: Él era el que estaba en Asia? Qué genial!! Felicitaciones Kevin!

[00:48:50] Miguel Lopez: Yo estoy queriendo incursionar en POD con fotos XD estoy creando la página aún

[00:48:52] Joaco Malig: Replying to "Una pregunta un poco novata… Cloudfare entonces es otro sistema para hacer agentes como n8n?" / Exacto, es una alternativa

[00:49:14] Cristobal Hernandez: Estos agentes de regalo quedan guardados en la info se la sesión?

[00:49:37] Sebastian Ross: Para vender, ventas que tal? ejemplo para hablar por gente por whatsapp o instagram para calificarlos a ver si califican para una mentoria o servicio high ticket?

[00:49:41] Alejandro Álvarez: Qué buena frase!! “Piensa en qué trabajar podrías reemplazar… ese es tu primer agente”

[00:50:02] Fernando: Donde encontramos esos agentes? :o

[00:50:10] Joaco Malig: Replying to "Como saber la capacidad de hardware que se necesita para correr a un agente? @Joaco Malig" / respondido!

[00:50:24] David Escobar: No hay para whatsapp? O solo son de realizar tareas especificas como las que estas mostrando?

[00:50:28] Juan Antonio Salazar Rodríguez: NOs pueden compartir la presetacion?, la imagen esta muy pixelada y no entiendo los textos

[00:50:36] Vicente Vallés: con calude y cloudflare, puedo crear un agente que me haga mantenimiento a mi vps ?

[00:50:40] Joaco Malig: Reacted to "Él era el que estaba en Asia? Qué genial!! Felicitaciones Kevin!" with 😅

[00:50:41] Kevin Santa Cruz: Reacted to "Él era el que estaba en Asia? Qué genial!! Felicitaciones Kevin!" with 🫂

[00:50:50] Joaco Malig: Reacted to "Yo estoy queriendo incursionar en POD con fotos XD estoy creando la página aún" with ❤️‍🔥

[00:50:56] Alejandro Álvarez: Replying to "NOs pueden compartir..." / Se comparte cuando se sube la grabación de la clase

[00:51:10] Joaco Malig: Replying to "Estos agentes de regalo quedan guardados en la info se la sesión?" / asi es, cuando publiquemos la grabación (esta noche)

[00:51:23] Cristobal Hernandez: Reacted to "asi es, cuando publiquemos la grabación (esta noche)" with 👌

[00:51:31] Leyvi Cauich: Gracias!

[00:51:39] Miguel Lopez: Yo he querido hacer un agente para hacer cotizaciones de viajes desde mis plataformas de operadores, pero me ha resultado un poco difícil poder armarlo, espero que en este live pueda resetear mi cerebro para entender cómo crearlo

[00:52:18] Joaco Malig: Replying to "Donde encontramos esos agentes? :o" / en los recursos, luego en la grabación

[00:52:44] Fernando: Replying to "Donde encontramos es..." / Graciass !!

[00:52:44] Miguel Lopez: Reacted to "Justamente trabajo con Print on Demand" with 🤯

[00:53:18] Juan García: WhatsApp o Telegram, son canales que pueden llamar al agente

[00:53:51] Vicente Vallés: gracias

[00:53:51] Alejandro Álvarez: Qué genial Carlos! El haber trabajado con n8n es que veo todo lo que está explicando… jajajaja 😋

[00:54:34] Joaco Malig: Reacted to "Qué genial Carlos! El haber trabajado con n8n es que veo todo lo que está explicando… jajajaja 😋" with 🔥

[00:54:54] Angel Zinsel: Se ha reaccionado a "Qué genial Carlos..." con 🔥

[00:55:30] Cristobal Hernandez: Reacted to "Qué genial Carlos! El haber trabajado con n8n es que veo todo lo que está explicando… jajajaja 😋" with 🔥

[00:55:34] Kevin Santa Cruz: 👏👏

[00:55:54] david: donde podemos encontrar esas skills? puedne enviar el link? por favor

[00:56:02] Dean Ayala: Ya almorzaste Carlos?

[00:56:08] Dean Ayala: ya cenaste?

[00:56:15] José Carlos Hernandez: Para hacer un agente que me apoye en procesos de marketing como: análisis de tendencias, temáticas de contenidos, copywriting, generación de contenidos como videos, carruseles y post así como la publicación y el proceso de media buyer y reportes se recomienda tener varios o un solo agente?

[00:56:27] Alejandro Álvarez: Tomó desayuno hace poco.. jajajaja

[00:56:56] Alfredo Mota: Duda: Si quiero crear un agente el proceso debe ser, desde claude code decirle que quiero, que me entreviste, hasta que funcione lo convierto en una skill? / Luego en donde encuentro al Agente, es un apartado dentro de claude?

[00:57:02] Gonzalo: Yo si fuera Carlos canjearía Agentes por comida casera a domicilio.

[00:57:09] Dean Ayala: como podria implementar esto para utilizarlo con forge?

[00:57:10] Alejandro Álvarez: Reacted to "Yo si fuera Carlos canjearía Agentes por comida casera a domicilio." with 😂

[00:57:21] Juan Antonio Salazar Rodríguez: Soy yo o se ve muy pixelado? No veo nada de los textos

[00:57:30] Alejandro Álvarez: Replying to "Soy yo o se ve muy p..." / Es su conexión compañero

[00:57:41] Juan Antonio Salazar Rodríguez: Reacted to "Se comparte cuando se sube la grabación de la clase" with 👍

[00:57:48] Aaron Torres: Replying to "Soy yo o se ve muy pixelado? No veo nada de los textos" / maximiza tu pantalla, si estas desde celular es posible que no lo veas

[00:57:53] Rosy Jimenez: Replying to "Soy yo o se ve muy p..." / Yo tampoco veo nada en los textos

[00:57:59] Juan García: que corra jajajja

[00:58:08] jairobuenaventura: No entiendo nada! 😅 / Mi primera sesion

[00:58:21] Juan García: Replying to "No entiendo nada! 😅 / Mi primera sesion" / tranquilo, que se aprende

[00:58:23] Carlos Dominguez: https://crontab.guru/

[00:58:52] Alejandro Álvarez: Replying to "No entiendo nada! 😅..." / Tranquilo, de a poco te irás acostumbrando… estudia y pon en práctica (me salió mi lado de profesor) 😂

[00:58:56] José Carlos Hernandez: Se ha reaccionado a "https://crontab.gu..." con 👍

[00:58:58] Aaron Torres: Reacted to "https://crontab.guru/" with ❤️

[00:59:29] Miguel Lopez: Replying to "Soy yo o se ve muy pixelado? No veo nada de los textos" / Acá se ve bien, de repente se ve borroso cuando cambia de pantallas pero sí se ve bien en general

[00:59:52] Karla González: Replying to "@Joaco Malig pasa un ruido de fondo creo, o soy yo ?" / tienes un valor aproximado de un agente con su mensual?

[01:00:00] Alfredo Mota: Claude code

[01:00:16] jairobuenaventura: Reacted to "tranquilo, que se ap..." with 💪

[01:00:21] jairobuenaventura: Reacted to "Tranquilo, de a poco..." with 💪

[01:01:36] Sebastian Ross: podemos ir avanzando mientras?

[01:02:28] Marco Rivas: Reacted to "https://crontab.guru/" with 👍

[01:02:40] Sergio: El agente de claude code vive en tu entorno y el de cloudfare se crea y vive en tu instancia de cloudfare?

[01:03:04] Sergio Cuitiño: Hola muchos gusto gracias por la sesion, estoy empezando en imperio y quiero ofrecerle a algunas empresas que tienen paginas web desactualizadas (rubro restaurantes y hoteleros), para renovar sus paginas, mejorar los agendamientos y solicitudes de reserva ademas de lo estético y mejorar presencia en RRSS atraves de tiktok e instagram donde que ellos puedan decidir que contenido subir y que no (odertas por ejemplo), para esto tendria que crear dos agentes diferentes, o sea dos proyectos diferentes en claude?, que debo hacer para trabajar con imagenes mejoradas? se puede hacer todo desde claude o necesito trabajar con tras herramientas externas de claude?

[01:03:38] Marcos Ramírez: es mejor trabajar con Claude en VS Code que en Desktop?

[01:03:55] Cristobal Hernandez: Ese no es antigravity?  Estoy con la duda de usar VS code o antigravity

[01:04:08] Alfredo Mota: ¿Cuál es la diferencia entre hacer agentes desde la app nativa de Cluade Code y desde Visual Studio?

[01:04:12] Juan García: Replying to "es mejor trabajar con Claude en VS Code que en Desktop?" / depende del gusto y comodidad de cada uno, en lo personal trabajo directo con Claude Desktop

[01:04:24] Aaron Torres: ¿Se puede abrir una terminal de cmd dentro de esa carpeta. Dentro de esa terminal ejecutar el cli de Claude code y pedir que haga lo que le pides.?

[01:04:27] Andrés Pintor: Replying to "podemos ir avanzando..." / Creo que no es un ejercicio en vivo, es un demostración en vivo

[01:04:32] Jesus: se hace lo mismo n termnal que en desktop claude code?

[01:04:35] Gerardo Reyes: ! comando

[01:04:39] Bryan G.: solo team vscode

[01:04:52] Miguel Lopez: Replying to "es mejor trabajar con Claude en VS Code que en Desktop?" / Antes usaba todo en Clau Desktop, pero la verdad ahora trabajo mucho más cómodo en VS Code, cuando te empiezas a acostumbrar ya no vuelves a usar Desktop

[01:05:05] Juan García: se perdió calidad  de video @Joaco Malig

[01:05:25] Andrés Pintor: Ahora si es la imagen de carlos

[01:05:38] Marcos Ramírez: Reacted to "Antes usaba todo en Clau Desktop, pero la verdad ahora trabajo mucho más cómodo en VS Code, cuando te empiezas a acostumbrar ya no vuelves a usar Desktop" with 👍

[01:06:06] Andrés Pintor: No es un ejercicio en vivo, es una demostració en vivo

[01:06:29] Juan Antonio Salazar Rodríguez: Yo no veo nada de los textos

[01:06:30] Karla González: Replying to "@Joaco Malig pasa un ruido de fondo creo, o soy yo ?" / Por si acaso tienes un tutorial para conectar Claude con visual studio?

[01:06:32] Juan García: trucos del mago jajajaj

[01:06:47] Rocio Pollo Martín: Los trucos de Joaco son secretos

[01:06:58] Gonzalo: Replying to "@Joaco Malig pasa un..." / Pediselo a la ia

[01:07:01] Marco Rivas: tenia la misma duda de Carlos 😅

[01:07:08] Aaron Torres: Reacted to "Los trucos de Joaco son secretos" with 😂

[01:07:10] Karla González: Replying to "@Joaco Malig pasa un ruido de fondo creo, o soy yo ?" / y si prefiero que Carlos lo haga completo y luego ya con la grabación podemos hacer la práctica

[01:07:21] Aaron Torres: Reacted to "tenia la misma duda de Carlos 😅" with 👍

[01:08:07] Miguel Lopez: Ok para esto entonces hay que instalar cloudflare en la terminal local correcto?

[01:08:13] Joaco Malig: Replying to "No entiendo nada! 😅 / Mi primera sesion" / te damos la bienvenida y te felicitamos por estar acá!

[01:08:39] Joaco Malig: Replying to "El agente de claude code vive en tu entorno y el de cloudfare se crea y vive en tu instancia de cloudfare?" / correcto!

[01:09:02] iPhone de Pablo Nicolas: Buenas tardes ! Una pregunta la documentación de esta clase donde quedaría ?

[01:09:05] Kevin Santa Cruz: Aquí un print on demand

[01:09:10] Juan Antonio Salazar Rodríguez: Tengo una migo que vende arboles

[01:09:16] Andrés Pintor: Jajaja ni idea

[01:09:18] Kevin Santa Cruz: Notforeveryoneclub.com

[01:09:20] Kevin Santa Cruz: O

[01:09:21] emilianolagunesr8961@gmail.com: formularios de PPR plan peronsla para el retiro

[01:09:23] Andrés Pintor: Alguna cotización

[01:09:27] Diego Iván Landeros: 🙂

[01:09:27] Kevin Santa Cruz: Foxterbrands.com

[01:09:28] jairobuenaventura: Cuantas sesiones en vivo estan incluidas en el pago mensual? / Algo asi?

[01:09:28] Ricardo Kerber: Se píxeles la imagen cuando se llena el buffer

[01:09:31] Kevin Santa Cruz: Una agencia

[01:09:32] Juan Antonio Salazar Rodríguez: Y quiero ayudarles cond¿seguir leds, que trabajen en gobierno

[01:09:33] Jenn M: Rubro de gym

[01:09:51] José Carlos Hernandez: vendo maquinaria industrial

[01:10:18] Gerardo Reyes: Quiero saber que pasa si alguien entra a hacer travesuras ejemplo "Vendo empanadas"

[01:10:40] Xavi Giménez: Reacted to "Quiero saber que pasa si alguien entra a hacer travesuras ejemplo "Vendo empanadas"" with 😂

[01:10:41] Joaco Malig: Replying to "Cuantas sesiones en vivo estan incluidas en el pago mensual? / Algo asi?" / todas, all in

[01:10:48] Cristóbal Alarcón: Se ha reaccionado a "Quiero saber que p..." con 😂

[01:10:53] carlosperez: Vowen como alternativa a wispr

[01:10:58] Alejandro Álvarez: Replying to "Foxterbrands.com" / Buenísimo!!

[01:11:11] Juan García: Replying to "Quiero saber que pasa si alguien entra a hacer travesuras ejemplo "Vendo empanadas"" / podrías limitar ciertas frases o cadenas de textos en particular, para hacer un tipo de bypass 😅

[01:11:27] Ricardo Kerber: Handy, es una alternativa gratuita muy cercana a Whispr

[01:11:35] Joaco Malig: Reacted to "Vowen como alternativa a wispr" with 👍

[01:11:53] Juan Antonio Salazar Rodríguez: Replying to "Handy, es una altern..." / Las macs son muy buenas para escribir lo que dices

[01:11:55] Aaron Torres: Le pides a Claude que limite el contexto de conversación a tu negocio y defines los limites que puede tratar el agente para que no lo usen como wikkipedia.

[01:12:12] Juan Antonio Salazar Rodríguez: Replying to "Handy, es una altern..." / Solo configuras un boton para que se active con uno o dos clicks

[01:12:13] Gerardo Reyes: Reacted to "Le pides a Claude que limite el contexto y los limites que puede tratar el agente para que no lo usen como wikkipedia." with 👍🏼

[01:12:15] Joaco Malig: Reacted to "Quiero saber que pasa si alguien entra a hacer travesuras ejemplo "Vendo empanadas"" with 😂

[01:12:21] Leyvi Cauich: Cuando vendes este tipo de agentes, le creas un cloudfare al cliente o los agregas a tu cloudfare?

[01:12:24] emilianolagunesr8961@gmail.com: el LLM cuando lo elejimos?

[01:12:38] Gerardo Reyes: Replying to "Quiero saber que pasa si alguien entra a hacer travesuras ejemplo "Vendo empanadas"" / @Juan García Así es complicado por que no sabes que tan aleatorio puede ser

[01:12:42] Kevin Santa Cruz: Reacted to "Buenísimo!!" with 😊

[01:13:00] Alejandro Montero: Reacted to Cuando vendes este t... with "👍"

[01:13:34] Juan García: Replying to "Quiero saber que pasa si alguien entra a hacer travesuras ejemplo "Vendo empanadas"" / @Gerardo Reyes puedes limitar quizás la cantidad de uso por cliente

[01:13:43] Bryan G.: cuanto es el costo de tener un agente ccorriendo 24/7 en cloudflare?

[01:13:58] Pequeño Saltamontes: 5 dlls

[01:14:12] Bryan G.: mensual?

[01:14:25] Pequeño Saltamontes: Si

[01:14:34] Bryan G.: Se ha reaccionado a "Si" con 👏

[01:14:38] Rodrigo Giudice: LLM gratis jeje

[01:15:25] Joaco Malig: Replying to "cuanto es el costo de tener un agente ccorriendo 24/7 en cloudflare?" / 5 USD

[01:15:26] Aaron Torres: nos puedes pasar el link por favor?

[01:15:49] Juan García: https://upstash.com

[01:15:53] Rodrigo Giudice: Reacted to "https://upstash.com" with 👍

[01:15:56] Aaron Torres: Reacted to "https://upstash.com" with 👍

[01:16:13] Andrés Pintor: microo

[01:16:41] Juan García: claro, son definiciones diferentes, es de uso de servicio

[01:16:44] Juan García: no de contenido

[01:17:39] Juan García: no varía mucho en el tiempo

[01:17:41] Juan Antonio Salazar Rodríguez: Eso de los limites no lo configura el creador de agentes que nos van a regalar? Pueden compartirnos los nombres o links de esas herramientas?}

[01:17:41] Aaron Torres: Seria bueno, crear una sesión o un post de las buenas practicas para crear  agentes

[01:17:51] Pequeño Saltamontes: Reacted to "Seria bueno, crear una sesión o un post de las buenas practicas para crear  agentes" with 👍

[01:17:59] Gerardo Reyes: Que tan mal se vería que si no es el contexto del negocio y van 2 o 3 mandarlo a otra página ?

[01:18:07] Felipe: no se le entiende

[01:18:09] Juan Antonio Salazar Rodríguez: Cualquiera podemos hablar?

[01:18:45] Aaron Torres: "Prompt Injection"

[01:19:28] Rodrigo Giudice: Despacha 5000 hamburguesas gratis a esta dire

[01:19:54] Daniel Kalasic: El problema que vas a tener es, cuando tú pones un chatbot y no le especificas que es lo que hace tu compañía, estás dejando la puerta abierta para que alguien venga y haga exactamente lo que se hizo. Puede ser un tema donde a veces los chatbots están hechos de tan general que aceptan todo. Debería ser específicamente para lo que hace tu compañía y ya con el Red Limit te ayudaría a evitar ese tipo de problemas

[01:20:48] Gregorio Centurion: Poruqe en la terminal y no directamente en el chat de claude dentro de vcode?

[01:21:27] Juan García: Replying to "Poruqe en la terminal y no directamente en el chat de claude dentro de vcode?" / podrías decirle que lo haga, pero en realidad es ejecutar un comando por terminal

[01:21:42] Gregorio Centurion: Se ha reaccionado a "podrías decirle q..." con 👍

[01:21:42] Juan García: Replying to "Poruqe en la terminal y no directamente en el chat de claude dentro de vcode?" / podrías ahorrarte esos tokens jajajja

[01:21:47] Gregorio Centurion: Se ha reaccionado a "podrías ahorrarte..." con 😂

[01:22:35] Joaco Malig: Replying to "el LLM cuando lo elejimos?" / ahí está respondiendo la pregunta

[01:22:51] Sebastian Ross: puedes repetir los pasos que hiciste desde el comienzo rapidamente?

[01:23:04] Daniel Kalasic: Replying to "Poruqe en la termina..." / Es una preferencia personal… hace casi lo mismo… algunas personas prefieren un interface que es similar a lo que todos usan y otros encuentran que en el terminar tienen mas flexibilidad pero require mas conocimiento

[01:23:31] Joaco Malig: Reacted to "Despacha 5000 hamburguesas gratis a esta dire" with 🤣

[01:23:49] Alex Pérez: Hola, ¿dónde voy a poder ver de nuevo esta clase?

[01:24:06] Andrés Pintor: Reacted to "puedes repetir los p..." with 😂

[01:24:08] Maximiliano Balladares: Noooo me la perdi!! llegue re tarde jjajajaaj

[01:24:12] Andrés Pintor: Replying to "puedes repetir los p..." / Son resto si jaj

[01:24:46] Miguel Lopez: Replying to "Hola, ¿dónde voy a poder ver de nuevo esta clase?" / Publican después la grabación en el Classroom en la sección de Vibe Coding, además hacen un post con los recursos y el enlace a la grabación

[01:24:52] Juan Antonio Salazar Rodríguez: Se ve muchomejor

[01:25:22] Joaco Malig: Reacted to "podrías decirle que lo haga, pero en realidad es ejecutar un comando por terminal" with 👍

[01:25:26] Joaco Malig: Reacted to "podrías ahorrarte esos tokens jajajja" with 😂

[01:25:42] Alfredo Mota: Hay alguna skill para crear agentes?

[01:26:07] Carlos Dominguez: https://presentacion-cloudfare.vercel.app/#1

[01:26:25] Carlos Dominguez: https://github.com/Carlos-Dominguez-faber/crear-agente-imperio/tree/main

[01:27:32] Gerardo Reyes: Me dejo pensando lo del rate limit por que cuando hay alguien realmente interesado en saber todo lo que haces afecta como UX. / Que es una de las razones por lo que pregunté. / Pero si combinas estrategias de prompt injection es decir fuera del contexto de negocio le puedes hacer un contador de 3 mensajes y lanzarle a cada rato el rate limit. / Como ven ese aproach?

[01:27:43] Sebastian Ross: no abre esto: http://localhost:8787/form

[01:28:48] Alfredo Mota: Cada vez que quiera hablar con un agende desde claude code, desde el chat debo mencionarlo y ahí pedirle lo que quiera? / Quiero crear agentes expertos en marketing, pero no termino de entender como me comunico con ellos, como veo que van trabajando, etc.

[01:28:54] Usuario de Zoom: Acabo de entrar al meeting esto quedará grabado?

[01:29:02] Juan García: Replying to "Acabo de entrar al meeting esto quedará grabado?" / sip

[01:29:05] Bryan G.: estos agentes en cloudflare tienen memoria se alimeta de mi kiwi o es idependiente?

[01:29:39] Maximiliano Balladares: Tengo una duda. / Instale con el one-click el whatsapp-saas y me di cuenta que no lo deje en ningun repo de github y en vercel cuando abro el source me tira al repor de Carlos en GH. / La pregunta es, hay alguna otra forma de llevarlo a mi gb y trabajarlo en antigravity otra vez sin tener que comenzar desde 0 ? 😅

[01:29:44] Bryan G.: Respondiendo a "estos agentes en c..." / wiki

[01:29:52] Maximiliano Balladares: gh*

[01:30:05] Carlos Dominguez: revive.carlosdominguez.com.mx

[01:31:49] Alex Pérez: Reacted to "Publican después la grabación en el Classroom en la sección de Vibe Coding, además hacen un post con los recursos y el enlace a la grabación" with 🙏

[01:32:01] Karla González: cuánto es el costo mensual aproximado del LLM con base al número de consultas

[01:32:24] Joaco Malig: Reacted to "Acabo de entrar al meeting esto quedará grabado?" with 👍

[01:32:33] Andrés Pintor: Reacted to "cuánto es el costo m..." with ❤️

[01:32:38] Kevin Santa Cruz: Mi única pregunta cómo si fuese agencia es : / Debo alojar un agente en cloudfare para que scrapee leads en google maps de posibles clientes y me los devuelva para preparar cold email con propuestas. / O / Solamente con promptpear en Claude Code es posible generar un loop que lo haga por sí solo.

[01:32:40] Andrés Pintor: Replying to "cuánto es el costo m..." / x2

[01:32:42] Rodrigo Giudice: chicos hay alguna clase grabada de openrouter con todas estas configuraciones de la api key? Sino la propongo jeje

[01:32:50] Miguel Lopez: Replying to "cuánto es el costo mensual aproximado del LLM con base al número de consultas" / depende del llm

[01:32:57] Tadeo: Hola, soy nuevo. Estas sesiones quedan guardadas?

[01:33:06] Cristobal Hernandez: Replying to "Hola, soy nuevo. Estas sesiones quedan guardadas?" / Si

[01:33:09] Cristobal Hernandez: Reacted to "Hola, soy nuevo. Estas sesiones quedan guardadas?" with 👍

[01:33:28] Jesus: trabajar en la terminal de claude hago lo mismo que de app desltop? no se programar

[01:34:42] Yonsmer Hernandez: Forge es un agente ? Como se instala ?

[01:35:02] Alfredo Mota: Si, justo esa era mi duda Joaco, muchas gracias

[01:36:45] Sebastian Ross: ya instale el github en mi deskop, y ejecutando los codigos. / pregunta: / si o si debo pagar openrouter? / cual esd la plataforma que son 5usd x mes?

[01:37:23] Miguel Lopez: Carlos podrías decirnos en qué plan de Cloudflare desplegamos estos agentes o enviarnos el link donde está la info de Cloudflare?

[01:37:36] Kevin Santa Cruz: Despierto a full por ustedes chicos jaja 🫡

[01:39:11] Juan García: Replying to "ya instale el github en mi deskop, y ejecutando los codigos. / pregunta: / si o si debo pagar openrouter? / cual esd la plataforma que son 5usd x mes?" / debes tener créditos en openrouter, al menos así me tocó hacerlo hace unas semanas a mi y lo de 5$ x mes, es de CloudFlare

[01:39:20] Kevin Santa Cruz: Gracias @Carlos Dominguez 🙏🏻

[01:39:42] Fernando López: Comentaste que lo dejaste todo conectado con Openroute y una llm diferente, eso se queda hecho cuando se ejecuta la skill ?

[01:40:05] Joaco Malig: Replying to "Hola, soy nuevo. Estas sesiones quedan guardadas?" / Te damos la bienvenida, felicitaciones por estar aquí!

[01:40:12] Felipe: lo que compartieron en github es la skill para crear agentes? como se agrega a mi claude cowork/code?

[01:40:19] Sebastian Ross: ok creo que ya esta listo?

[01:40:38] Juan García: Reacted to "Captura de pantalla 2026-07-01 a la(s) 2.36.07 p.m..png" with 👏

[01:41:15] Miguel Lopez: Reacted to "Captura de pantalla 2026-07-01 a la(s) 2.36.07 p.m..png" with 👏

[01:41:22] Jenn M: Reacted to "Captura de pantalla 2026-07-01 a la(s) 2.36.07 p.m..png" with 👏

[01:41:25] Gerardo Reyes: Reacted to "Captura de pantalla 2026-07-01 a la(s) 2.36.07 p.m..png" with 👏

[01:41:28] Alberto Sanchez: Reacted to "Captura de pantalla 2026-07-01 a la(s) 2.36.07 p.m..png" with 👏

[01:41:29] Sebastian Ross: yijaaa

[01:41:30] Sebastian Ross: gracias

[01:41:56] Carlos Dominguez: https://dash.cloudflare.com/

[01:42:10] Rodrigo Giudice: Seba en 10 minutos la vende por 2000 dolares (?

[01:42:21] Rodrigo Giudice: Reacted to "https://dash.cloudflare.com/" with 👍

[01:42:53] Joaco Malig: Reacted to "Captura de pantalla 2026-07-01 a la(s) 2.36.07 p.m..png" with 👏

[01:42:53] Andrés Pintor: Replying to "Mi única pregunta có..." / Bro perdona cual fue la respuesta a esta pregunta...

[01:42:56] Joaco Malig: Replying to "Captura de pantalla 2026-07-01 a la(s) 2.36.07 p.m..png" / crack

[01:43:02] Aaron Torres: Recomendación: yo tengo uno corriendo igual, solo debes tener en cuenta los limites. / Definir los limites: / Yo lo hago usando appify y lo deje corriendo y me genero muchos resultados pero se acabo mi saldo, por eso lo configure. / Te sugiero lo configures para que definas las búsquedas por palabras, zonas o regiones y la cantidad y tiempo bajo los cuales quieres que obtenga los resultados. Lo que hice fue agregarle un trigger manual y configurable en función a lo que necesito.

[01:43:03] Rodrigo Giudice: Gracias Carlos

[01:43:04] Eduardo Hernandez: tengo una pregunta de los agentes de whatsapp

[01:43:16] Aaron Torres: Reacted to "Mi única pregunta cómo si fuese agencia es : / Debo alojar un agente en cloudfare para que scrapee leads en google maps de posibles clientes y me los devuelva para preparar cold email con propuestas. / O / Solamente con promptpear en Claude Code es posible generar un loop que lo haga por sí solo." with 👍

[01:43:22] Andrés Pintor: Replying to "Mi única pregunta có..." / Es que apify es medio caro

[01:43:29] Vicente Vallés: para procesar pdf es mejor-mas barato pasarlos por cloudflare en vez de claude ?

[01:44:10] Angel Zinsel: yo yo

[01:44:14] Juan Valencia: yoooooo

[01:44:19] Aaron Torres: yo

[01:44:19] Leonardo Sarmiento: Gorge cuando pueda lo compro se ve genial

[01:44:21] Maximiliano Balladares: Siii el finde quise usar forge, pero me complique con qué plan era el ideal para mi :(

[01:44:21] Rosa: yooo

[01:44:23] Juan Valencia: Es buenisiomo

[01:44:29] Aaron Torres: COMPRE YA!

[01:44:37] José Rafael: Una dua carlos, has pensasdo en montar un AgenticOS paraa controlar visualmente varias IA, Claude, Codex, OpenRouter, Hermes, mcp centralizados, API centrralziada, etc...?

[01:44:38] Jose Angel Navarro: PRONTO

[01:44:44] Juan García: https://www.lafragua.dev/imperio

[01:44:47] Leyvi Cauich: muy pronto 🥹

[01:44:50] Aaron Torres: LLEVELE LLEVELE

[01:44:57] Yonsmer Hernandez: Como lo instalo ?

[01:45:23] Rocio Pollo Martín: No tengo GitHub… es obligatorio verdad?

[01:45:28] Alejandro Álvarez: Me avisas cuando lleves 99… jajajaja

[01:45:33] Sebastian Ross: amigos, ya venia avanzando un programa sere que esto que nos compartio carlos lo podria usar para mejorar mi prototipo?

[01:45:38] Rodrigo Giudice: Reacted to "Me avisas cuando lleves 99… jajajaja" with 😂

[01:45:43] Rodrigo Giudice: Reacted to "amigos, ya venia avanzando un programa sere que esto que nos compartio carlos lo podria usar para mejorar mi prototipo?" with ❤️

[01:45:46] Gerardo Reyes: Reacted to "Me avisas cuando lleves 99… jajajaja" with 😂

[01:45:48] Juan García: Replying to "Me avisas cuando lleves 99… jajajaja" / me sumo a la solicitud jajajj

[01:45:56] Alejandro Álvarez: Reacted to "me sumo a la solicitud jajajj" with 😂

[01:46:01] Aaron Torres: Reacted to "amigos, ya venia avanzando un programa sere que esto que nos compartio carlos lo podria usar para mejorar mi prototipo?" with 💯

[01:47:19] Gregorio Centurion: Se ha reaccionado a "Captura de pantall..." con 👏

[01:47:22] Gregorio Centurion: Se ha reaccionado a "Captura de pantall..." con 👏

[01:48:04] Maximiliano Balladares: Lo tengo sisi

[01:48:07] Rosy Jimenez: Primero tengo que tener una cuenta en git hub?

[01:48:09] Sebastian Ross: Se ha reaccionado a "amigos, ya venia a..." con 💯

[01:48:12] Jesus: lo de forge es pago unico? o mensual?, no lo pone o no veo en la web

[01:48:13] Maximiliano Balladares: ese era el principal tema… los secrets que ya estaban

[01:48:21] Bryan G.: Respondiendo a "Primero tengo que ..." / si para guardar los repos

[01:48:31] Jenn M: Reacted to "Me avisas cuando lleves 99… jajajaja" with 😂

[01:48:42] Carlos Dominguez: Replying to "lo de forge es pago ..." / Por el momento si

[01:48:51] Oscar Zap: Hola no sé si ya lo han hablado... Pero está bien usar Antigravity con Gemini y meterle las extensiones de Codex y Claude, para optimizar y ampliar los límites... Si es buena práctica?... Escuché que mencionan OpenRouter... También se puede incorporar?

[01:48:57] Carlos Dominguez: https://www.skool.com/imperio/classroom/6e17d0fa?md=9d24b41d270847fb813718e26d5b9386  GitHub

[01:49:07] Lucas Gaeta: 143 llegamos

[01:49:08] Aaron Torres: Replying to "Mi única pregunta cómo si fuese agencia es : / Debo alojar un agente en cloudfare para que scrapee leads en google maps de posibles clientes y me los devuelva para preparar cold email con propuestas. / O / Solamente con promptpear en Claude Code es posible generar un loop que lo haga por sí solo." / Eso es cierto, pero es mas seguro, hay que comparar costo beneficio, sobre todo cuando haces scraping en redes sociales o market places.

[01:49:24] Miguel Lopez: Replying to "Captura de pantalla 2026-07-01 a la(s) 2.41.13 p.m..png" / Wooow ¿Cómo?

[01:49:34] Aaron Torres: Reacted to "143 llegamos" with 🔥

[01:49:44] david: Puedo hacer una pregunta antes de finalizar la clase que no va de este tema? es para avanzar en un proyecto en particular. estoy recien empezando

[01:49:58] Gregorio Centurion: forge solo sirve para crear apps?

[01:50:04] Gregorio Centurion: o la estructura es para agentes?

[01:50:04] Leonardo Sarmiento: La forge  tendrá actualizaciones gratis?

[01:50:14] Rodrigo Giudice: 👏👏

[01:50:16] Rocio Pollo Martín: Pues ya estamos en la FORJA! Gracias por todo, Carlos!

[01:50:26] Aaron Torres: Reacted to "Pues ya estamos en la FORJA! Gracias por todo, Carlos!" with 🔥

[01:51:26] Leonardo Sarmiento: Carlos por favor podrías explicar lo de el comprador número 100, sobre si tendrá actualizaciones gratis the forge

[01:51:27] Rodrigo Giudice: Ya dentro del club anual por aca 🫡

[01:51:42] Sebastian Ross: que es FORGE?

[01:52:10] Juan García: creo que lo preguntaba por forge, @Joaco Malig

[01:52:13] Rocio Pollo Martín: Replying to "No tengo GitHub… es ..." / Genial, ya lo hice!

[01:52:20] Carlos Dominguez: Replying to "que es FORGE?" / https://www.skool.com/imperio/tienes-la-idea-la-ia-te-da-codigo-y-aun-asi-llevas-semanas-sin-avanzar

[01:53:10] Carlos Dominguez: Que es Forge : https://www.skool.com/imperio/tienes-la-idea-la-ia-te-da-codigo-y-aun-asi-llevas-semanas-sin-avanzar

[01:53:39] Eduardo: Forge ocupa Postgres además de Supabase?

[01:53:44] Sebastian Ross: que es ese comando?

[01:54:52] Eduardo: Perfecto. Gracias!!

[01:55:53] Oscar Zap: Si IDE

[01:57:15] Oscar Zap: Gracias!! Si recién empiezo en la comunidad

[01:57:53] Isaac: donde encuentro ese plugin de codex?

[01:58:12] Isaac: por que lo coloque en cloude y no aparece

[02:00:57] Sergio: Tienen una presentacion con el uso de forge

[02:00:57] Carlos Dominguez: Ojito que estamos en el Forjador 96 👀estamos a 4 de los 100 (Subscripcion de por vida)

[02:01:24] Juan García: Replying to "Ojito que estamos en el Forjador 96 👀estamos a 4 de los 100 (Subscripcion de por vida)" / estoy atento al 99 jajjaa

[02:01:28] Carlos Dominguez: https://youtu.be/624nYCYFams

[02:01:48] Leonardo Sarmiento: Replying to "Ojito que estamos en..." / Nooooooooo quiero ser el 100

[02:03:46] Sebastian Ross: ✅ Resumen de todo lo que logramos hoy / PasoEstadoError 500 (API key no cargaba en local)✅ Arreglado (reinicio del servidor)Fuga de la API key en git✅ Protegida (.gitignore)Secret cargado en producción✅ wrangler secret putSubdominio workers.dev gratis✅ Registrado por tiWorker desplegado a Cloudflare✅ Público y funcionandoPrueba real en la nube✅ HTTP 200, clasifica correcto

[02:04:48] Maximiliano Balladares: Replying to "Ojito que estamos en..." / Una sola respuesta para darle al ultimo clic jajajaj … mi proyecto mas grande es un SO para una empresa, meterle todo, finanzas, RR.HH, atencion al cliente omnicanal, agente para ads, agente para contenido organico, control de tareas y progreso… todo todo jajajaja Con Forge voy a la segura para una buena construcción? jajaja estoy a un Si para ser otro forjador jaajaj

[02:05:26] Leonardo Sarmiento: Reacted to Una sola respuesta p... with "🔥"

[02:05:41] CARLOS ANDRES PEREZ OLMOS: Cual recomiendan en lugar de Evolution api?

[02:05:45] José Ignacio Ronda L.: Alguien ha desarrollado un chatbot de whatsapp con la conexión de Odoo (es autorizado) ¿Algún problema vs manychat u otros?

[02:06:03] Joaco Malig: Replying to "Ojito que estamos en el Forjador 96 👀estamos a 4 de los 100 (Subscripcion de por vida)" / Yo mismo te lo garantizo

[02:06:04] Miguel Lopez: Replying to "Cual recomiendan en lugar de Evolution api?" / Se está recomendando YCloud en la comunidad de Imperio Agéntico

[02:06:19] Joaco Malig: Reacted to "Se está recomendando YCloud en la comunidad de Imperio Agéntico" with 👍

[02:06:36] Maximiliano Balladares: Replying to "Alguien ha desarroll..." / Te recomiendo el saas que dejo Carlos, conexión con YCloud y 100% recomendado, facil y rapido.

[02:06:36] Yani Acevedo: Quiero ser la 100 💯😀

[02:06:45] Joaco Malig: Replying to "Ya tengo mi sourceforge" / la cumplañera!! jaja

[02:06:47] Maximiliano Balladares: Reacted to "Yo mismo te lo garantizo" with 🔥

[02:06:55] Maximiliano Balladares: Replying to "Ojito que estamos en..." / @Joaco Malig listo, no se diga más! ajajaja

[02:07:00] Yani Acevedo: Replying to "Ya tengo mi sourcefo..." / Siiii fue mi autoregalo

[02:07:06] Joaco Malig: Reacted to "Siiii fue mi autoregalo" with ❤️‍🔥

[02:07:17] Yani Acevedo: Replying to "Ya tengo mi sourcefo..." / Falta que haya sido la 100

[02:07:25] Joaco Malig: Reacted to "Falta que haya sido la 100" with 😅

[02:08:01] Fernando López: Aunque instales forge, luego tu puedes elegir lanzar el construir con el o directo o con otra opción que ya tenga, entiendo, no?

[02:08:06] Yani Acevedo: Replying to "Ya tengo mi sourcefo..." / Hey para organizar mis proyectos es TDAH friendly?

[02:08:12] Jose C #: para leer los grupos de WhatsApp, seguimos usando evolution api? ycloud me dice que no leen grupos.

[02:08:45] Eduardo Hernandez: cuanto DEMORA EN LA VERIFICACION Y PODER COLOCAR AGENTES

[02:08:48] Rodrigo Giudice: Quizas esa estrategia de cambiar el numero funcione con API no oficial (como evolution api). Siempre y cuando los numeros sean descartables y no el principal del cliente xD

[02:09:28] Aaron Torres: Vamos a llegar a 100 en esta sesión!

[02:09:45] Carlos Dominguez: Ya estamos en el 99 🔥

[02:09:51] Aaron Torres: Reacted to "Ya estamos en el 99 🔥" with 🔥

[02:10:00] Jose C #: Reacted to "Ya estamos en el 99 ..." with 👏🏼

[02:10:03] Joaco Malig: Replying to "Alguien ha desarrollado un chatbot de whatsapp con la conexión de Odoo (es autorizado) ¿Algún problema vs manychat u otros?" / Te recomiendo buscar en el OS Agentico, entiendo que no hay muchas personas desarrollando soluciones con Odoo, pero seguramente habrán más. Yo soy uno, me interesa explorarlo!

[02:10:07] Alejandro Álvarez: Replying to "Ya estamos en el 99 ..." / No me hagas FOMO!! 😱

[02:10:35] Joaco Malig: Replying to "para leer los grupos de WhatsApp, seguimos usando evolution api? ycloud me dice que no leen grupos." / efectivamente, no es posible

[02:10:52] Yani Acevedo: Replying to "Ya estamos en el 99 ..." / Fui la 98?

[02:11:11] Gerardo Reyes: Que tal usar telegram para quienes ya son clientes ? Entiendo que tiene menos restricciones

[02:11:22] Yani Acevedo: Replying to "Ya estamos en el 99 ..." / O por ahí? Tengo TDAH soy un caos me ayudará a ordenar mis proyectos?

[02:11:30] Gerardo Reyes: Reacted to "Ya estamos en el 99 🔥" with 🔥

[02:11:36] Yani Acevedo: Reacted to Ya estamos en el 99 ... with "❤️"

[02:12:01] Leyvi Cauich: Replying to "Ya estamos en el 99 🔥" / 🥹

[02:12:21] Jose C #: Reacted to "efectivamente, no es..." with 👍🏼

[02:12:34] José Ignacio Ronda L.: Reacted to "Te recomiendo el saas que dejo Carlos, conexión con YCloud y 100% recomendado, facil y rapido." with ❤️

[02:12:44] José Ignacio Ronda L.: Reacted to "Te recomiendo buscar en el OS Agentico, entiendo que no hay muchas personas desarrollando soluciones con Odoo, pero seguramente habrán más. Yo soy uno, me interesa explorarlo!" with ❤️

[02:13:17] Maximiliano Balladares: Listo! Adentro de forge… estoy seguro que fui el 100 jajajaja

[02:13:23] Maximiliano Balladares: o el 99 si fui despues de Yani

[02:13:25] Maximiliano Balladares: jajajaja

[02:13:25] Carlos Dominguez: @Rodrigo Giudice Felicidades, eres el comprador 100, te contacto por privado

[02:13:26] Jose C #: Replying to "para leer los grupos..." / cual recomiendan usar, en este caso

[02:13:39] Leyvi Cauich: Reacted to "@Rodrigo Giudice Felicidades, eres el comprador 100, te contacto por privado" with 👏🏻

[02:13:41] Rodrigo Giudice: Grande Carlos!!

[02:13:45] Maximiliano Balladares: nooooo @Rodrigo Giudice me ganaste jajaja

[02:13:47] Jose C #: Reacted to "@Rodrigo Giudice Fel..." with 👏🏼

[02:13:47] Aaron Torres: Yo me en mi caso , me tope con que de cada 50 clientes  solo 8 usan telegram

[02:13:48] Alejandro Álvarez: Reacted to "@Rodrigo Giudice Felicidades, eres el comprador 100, te contacto por privado" with 🥳

[02:13:55] José Ignacio Ronda L.: @Joaco Malig Es que funciona bien para contabilidad, crm, facturación electrónica con conexión al SII incluida, página web, conexión a whatsapp y todo por 13 dólares...la verdad es que es un tremendo paquete

[02:13:56] Yani Acevedo: Forge es mensual el pago? O lo compras y ya te queda

[02:13:56] Jose C #: Reacted to "Grande Carlos!!" with 👏🏼

[02:14:12] Carlos Dominguez: Replying to "Forge es mensual el ..." / Actualmente, compras y te lo quedas, único pago

[02:14:24] Yani Acevedo: Reacted to Actualmente, compras... with "🎉"

[02:14:28] Maximiliano Balladares: Replying to "Forge es mensual el ..." / buenisima, tenia la misma duda

[02:14:32] Alejandro Álvarez: Replying to "Forge es mensual el ..." / Guarda en mil correos el repo 🤭

[02:14:34] Rodrigo Giudice: Reacted to "nooooo @Rodrigo Giudice me ganaste jajaja" with ❤️

[02:14:34] Yonsmer Hernandez: Reacted to "@Rodrigo Giudice Felicidades, eres el comprador 100, te contacto por privado" with 👏🏼

[02:14:34] Aaron Torres: Reacted to "Listo! Adentro de forge… estoy seguro que fui el 100 jajajaja" with 🔥

[02:14:43] Aaron Torres: Reacted to "@Rodrigo Giudice Felicidades, eres el comprador 100, te contacto por privado" with 🔥

[02:14:44] Yani Acevedo: Replying to "Forge es mensual el ..." / Feliz de haberlo comprado

[02:14:58] Aaron Torres: Reacted to "Te recomiendo buscar en el OS Agentico, entiendo que no hay muchas personas desarrollando soluciones con Odoo, pero seguramente habrán más. Yo soy uno, me interesa explorarlo!" with ❤️

[02:15:05] Gregorio Centurion: Respondiendo a "Forge es mensual e..." / Y si hay actualizacion habria que comprar la nueva no?

[02:15:06] Fernando López: @Joaco Malig porque no se actualiza el nivel de Skool con el de OS

[02:15:07] Leonardo Sarmiento: Esta semana comprao the forgeee

[02:15:22] Carlos Dominguez: https://www.skool.com/imperio/classroom/6e17d0fa?md=c972a21d05d04cbeb9b13bf5fb1f09de

[02:15:41] Yani Acevedo: Replying to "@Joaco Malig porque ..." / Es verdad y tampoco me está funcionando el benjabot

[02:16:21] Joaco Malig: Replying to "@Joaco Malig porque no se actualiza el nivel de Skool con el de OS" / En serio? voy a verlo con los corders para verificar

[02:16:35] Leonardo Sarmiento: Esta semana compro the forge espero siga de pago unico por un tiempo

[02:17:07] Fernando López: Replying to "@Joaco Malig porque ..." / Tengo 4 en skool y 2 en OS

[02:17:09] Aaron Torres: Replying to "@Joaco Malig porque no se actualiza el nivel de Skool con el de OS" / Sonnet 5 no es tan bueno al parecer..... 😁

[02:17:26] Aaron Torres: Reacted to "En serio? voy a verlo con los corders para verificar" with 😮

[02:17:41] Rodrigo Giudice: Graciasssssss

[02:18:13] Miguel Lopez: El 101 no lleva nada?

[02:18:20] Rodrigo Giudice: Intuicion a pleno!! Que alegria jeje. Me viene genial para esta nueva etapa :)

[02:18:32] Aaron Torres: Buenisimo! Lo mejor es la comunidad de Forja!

[02:19:07] Rodrigo Giudice: Gracias Carlos, gracias Joaco

[02:19:11] Aaron Torres: Replying to "El 101 no lleva nada?" / Si, Desarrollar los proyectos de la mano de un programador experto (forge!)

[02:19:15] Winston Márquez: duda, yo que tengo varios proyectos en mi Github,como hago para aplicar forge? ahi como que me desconecte

[02:19:18] Maximiliano Balladares: Replying to "Buenisimo! Lo mejor ..." / Los forjadores hablan en Discord? Como para hablar por ahí depronto

[02:19:18] Leonardo Sarmiento: voy pa instagram jaja

[02:19:24] Rodrigo Giudice: Reacted to "voy pa instagram jaja" with ❤️

[02:19:25] Alejandro Álvarez: Genial Rodrigo!! 👏🏼

[02:19:31] Rodrigo Giudice: Reacted to "Genial Rodrigo!! 👏🏼" with ❤️

[02:20:32] Alejandro Álvarez: Al menos lo estamos viendo tranquilos.. jajajaja

[02:21:28] Sergio Cuitiño: Forge seguira aceptando usuarios?

[02:21:37] Carlos Dominguez: Replying to "Forge seguira acepta..." / si

[02:23:07] Juan García: ya llegaron al 100 ?

[02:23:13] Alejandro Álvarez: Replying to "ya llegaron al 100 ?" / Si

[02:23:15] Juan García: tuve que salir a almorzar jajajja

[02:23:23] Juan García: Replying to "ya llegaron al 100 ?" / nooo me la perdí jajajja

[02:23:37] Carlos Dominguez: Replying to "ya llegaron al 100 ?" / 103 😎

[02:23:45] Alejandro Álvarez: Reacted to "103 😎" with 💪🏼

[02:23:46] Rodrigo Giudice: Reacted to "103 😎" with ❤️

[02:23:51] Juan García: Reacted to "103 😎" with 👏

[02:23:52] Miguel Lopez: Si tengo dos cuentas de Claude puedo usar Forge en todas?

[02:24:00] Carlos Dominguez: Replying to "Si tengo dos cuentas..." / 100%

[02:24:51] Miguel Lopez: Replying to "Si tengo dos cuentas de Claude puedo usar Forge en todas?" / Gracias, que bien, por que lo acabo de pagar y no pregunte antes jaja...

[02:25:08] Carlos Dominguez: Replying to "Si tengo dos cuentas..." / Jejeje gracias por confiar

[02:25:33] Juan García: si, tiene zoom en el navegador

[02:25:33] Aaron Torres: Reacted to "103 😎" with ❤️

[02:25:47] Alejandro Álvarez: Reacted to "Gracias, que bien, por que lo acabo de pagar y no pregunte antes jaja..." with 😂

[02:26:59] Bryan G.: Joaco ese chat bot como se vincula con shopify?

[02:27:17] Bryan G.: Respondiendo a "Joaco ese chat bot..." / o es un link aparte?

[02:27:41] Alejandro Álvarez: Replying to "Joaco ese chat bot c..." / Por lo visto los toma a partir del scrapeo que hace a la página original

[02:28:08] Bryan G.: claro es una landing aparte

[02:28:30] Sergio Cuitiño: Esto sirve entonces para auditar una pagina web existente y mejorarla y vender esa mejora??

[02:29:32] Rodrigo Giudice: muy bueno Joaco

[02:29:53] RODOLFO DOMINGUEZ: Brutal

[02:30:42] Aaron Torres: Forge es como tener al Maestro Carlos a tu lado guiándote paso a paso en tu proyecto.!

[02:30:59] Rodrigo Giudice: toca playa Joaco

[02:31:34] Leonardo Sarmiento: gracias a estado muy buena la clase

[02:31:38] Gerardo Reyes: Reacted to "Yo me en mi caso , me tope con que de cada 50 clientes  solo 8 usan telegram" with 😯

[02:31:50] Alejandro Álvarez: Son primos? Se parecen su poco.. jajaja

[02:31:56] Gonzalo: jajaja+

[02:32:11] Jenn M: Reacted to "Son primos? Se parecen su poco.. jajaja" with 😂

[02:32:18] Rodrigo Giudice: Reacted to "Son primos? Se parecen su poco.. jajaja" with 😂

[02:32:23] Eduardo: Me tengo que retirar. Excelente sesión. GRACIAS!!

[02:32:50] iPad de Angeline (2): Gracias por la clase estuvo muy buena

[02:33:02] Alejandro Álvarez: Reacted to "Gracias por la clase estuvo muy buena" with 👏🏼

[02:33:16] Rodrigo Giudice: 88,2k de seguidores en IG tiene el amigo Seba xD

[02:33:36] Juan García: que contrate forge ajjajaj

[02:33:42] Carlos Dominguez: https://github.com/Carlos-Dominguez-faber/crear-agente-imperio/tree/main

[02:33:55] jairobuenaventura: Estos repositorios y skills quedan en la grabación?

[02:34:31] jairobuenaventura: Replying to "Estos repositorios y..." / Porque ahora mismo no entiendo nada y descargarlos no tendría sentido porque no se que hacer con eso

[02:35:33] Miguel Lopez: Y record de ventas!

[02:35:34] Juan García: hasta almorcé con ustedes jajajaj

[02:35:47] Jose Angel Navarro: Yo igual

[02:35:53] Alejandro Álvarez: Se pasan lo que está durando las sesiones… se les agradece que ya son mis últimas por un tiempo 🥹

[02:35:55] Rosa: Muchas gracias!!!!

[02:36:03] Carlos Dominguez: Reacted to "Se pasan lo que está..." with 👨‍🏫

[02:36:08] Gonzalo: Replying to "Estos repositorios y..." / @jairobuenaventura vos descargalos y cuando entiendas vas a ver que valen

[02:36:15] Leonardo Sarmiento: gracias Carlos y Joaca

[02:36:54] Sebastian Ross: joaco

[02:37:01] Sebastian Ross: puede ser chileworks

[02:37:32] Gonzalo: QUE VUELVA FABLEEEEEE

[02:37:41] Rodrigo Giudice: abrazo!!

[02:37:44] Gonzalo: 🤙

[02:37:46] jairobuenaventura: Reacted to "@jairobuenaventura v..." with 💪
