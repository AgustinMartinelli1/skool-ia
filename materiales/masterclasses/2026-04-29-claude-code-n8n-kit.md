# Masterclass IA en Acción — Claude Code + N8N: Kit, MCP y Skills desde 0: el n8n-automation-kit de Carlos y un flujo de Make convertido a n8n en vivo

> Recap de la sesión del miércoles 29 de abril de 2026. Sirve como resumen para repasar la clase y como contexto para tus agentes (Claude Code, Codex, Hermes, Grok Bot). Incluye metadata, resumen, método, prompts, preguntas del chat con sus respuestas, recursos, la transcripción completa y el chat limpio.

## 1. Metadata

- **Sesión:** IA en Acción · Masterclass de los miércoles (en esa época, Vibe Coding)
- **Tema:** conectar Claude Code con n8n desde cero con el kit de Carlos (MCP de n8n, Playwright y Coolify, skills, agentes, `CLAUDE.md` y `MEMORY.md`), y convertir en vivo una automatización de Make a n8n
- **Fecha:** miércoles 29 de abril de 2026, 13:04 (Chile continental)
- **Duración de la grabación:** 1 h 44 min
- **Experto:** Carlos Dominguez
- **Host / copiloto:** Joaco Malig
- **Participaron con micrófono:** Glenda y Jorge Arrau
- **Apoyo en el chat:** Angel Loría y Pablo
- **Material de la clase:** [n8n-automation-kit](https://github.com/Carlos-Dominguez-faber/n8n-automation-kit), repositorio abierto que Carlos preparó para esta clase
- **Nota de tiempos:** todos los tiempos de este recap corresponden a la grabación publicada. Los del chat están ajustados al mismo reloj y son aproximados.
- **Nota de calidad:** la transcripción es automática de Zoom; en este recap se corrigieron los nombres técnicos más frecuentes (Claude Code, n8n, MCP, Coolify, Easypanel, Playwright, Antigravity, Seedance, ElevenLabs, OpenRouter, PDF.co, etc.). Puede quedar algún error en nombres poco comunes. Los precios y modelos son los que se dijeron en esa fecha.

## 2. Resumen en un párrafo

Después de cerrar Núcleo, la sesión se dedicó a usar Claude Code para crear y depurar flujos de n8n. Carlos abrió con un caso real: un flujo de n8n, hecho por completo con Claude Code, que produce reels con guion, imagen de referencia, clips de Seedance 2.0, voz de ElevenLabs, subtítulos y marca de agua, apoyado en microservicios de ffmpeg que el mismo Claude Code levantó en Coolify (alrededor de US$1.50 por video). Luego regaló el n8n-automation-kit y lo instaló desde cero en una carpeta vacía de Antigravity: clonar el repositorio, instalar la skill a nivel usuario o de proyecto, configurar `.mcp.json` con las credenciales en `.env.local`, reiniciar la sesión y probar la conexión descargando los workflows como JSON. Como desafío, Claude Code tradujo el blueprint de Make «Ebooks personalizados» a n8n de forma autónoma; solo falló el nodo disparador de Google Sheets, que Carlos terminó reemplazando por un Apps Script que llama a un webhook. En el camino explicó el rewind con Esc Esc para ahorrar tokens, Playwright normal y headless, `/btw`, por qué el kit sirve para flujos deterministas y no tanto para nodos de agente, y cómo cobrar por automatizaciones.

## 3. Bloques de la sesión (tiempos de la grabación)

| Tiempo | Bloque | Lo clave |
|---|---|---|
| 00:00–00:04 | Bienvenida | Renombrarse en Zoom con el nombre de la comunidad. No hay un solo camino en el desarrollo agéntico. |
| 00:04–00:11 | Demo: fábrica de reels en n8n | Guion, hook, imagen de referencia, Seedance 2.0, ElevenLabs, merge con ffmpeg, subtítulos y marca de agua. Unos US$1.50 por video. Se ve un reel de ejemplo con voz clonada. |
| 00:11–00:17 | Requisitos y el kit | n8n en un VPS. Por qué Carlos pasó de Easypanel a Coolify. Qué trae el n8n-automation-kit. |
| 00:17–00:20 | Carpeta nueva y `git clone` | Proyecto vacío en Antigravity. Necesitas GitHub autenticado en tu computador. GitHub Desktop sirve igual. |
| 00:20–00:29 | Instalar la skill | Nivel usuario (`~`) o de proyecto. No instales 500 skills a nivel usuario. Sonnet basta. Ver un Markdown con Ctrl+Shift+V. |
| 00:29–00:38 | Configurar los MCP | De `.mcp.json.example` a `.mcp.json`. Credenciales en `.env.local`, nunca en el chat. API key de n8n y token de Coolify con acceso total. Reiniciar la sesión. |
| 00:38–00:45 | Preguntas de instalación | Qué es Coolify, usar Claude Code sin Antigravity, instalar desde un .zip, `MEMORY.md`, `git` en VS Code. |
| 00:45–00:48 | Prueba de conexión | Bajar todos los workflows como JSON a `workflows/`. Flujos deterministas sí; nodos de agente, con cuidado. |
| 00:48–00:54 | Desafío: Make a n8n | El blueprint «Ebooks personalizados». OpenRouter, PDF.co, Gmail y acceso a Google por CLI. |
| 00:54–00:58 | La Forja y n8n | `/avivar` es de La Forja. Front hecho con La Forja y n8n como backend. |
| 00:58–01:05 | El flujo creado y el nodo roto | Documentación vieja de nodos (1.x contra 2.x). Pedir revisión con Playwright. Esc Esc y rewind para no arrastrar errores. |
| 01:05–01:12 | Playwright normal y headless | Lo mantiene Microsoft, corre sobre Chromium. Reiniciar en la carpeta del kit. Enseñarle el nodo correcto y que lo documente. |
| 01:12–01:17 | Resumen y las 7 skills | Contexto para los recién llegados. Jorge Arrau: el kit incluye las mismas skills de n8n que ya circulaban. |
| 01:17–01:25 | Credenciales y copiloto | Callback URL de Google. Front con Claude Design. Usar el chat de Claude como copiloto para ahorrar tokens de Claude Code. |
| 01:25–01:30 | Apps Script y Claude en Chrome | Script que dispara un webhook al agregar una fila. La extensión de Chrome corrige el error en la misma ventana. Modo cola con workers. |
| 01:30–01:35 | Tokens y `/btw` | Claude y Claude Code comparten el mismo límite. Preguntas aisladas en el chat. El MCP de Coolify detectó y reinició un servicio. |
| 01:35–01:38 | Make o n8n | Por qué la comunidad trabaja solo con n8n. |
| 01:38–01:41 | Vender automatizaciones | Dos modelos: en tu VPS con mensualidad, o infraestructura del cliente con fee por mantenimiento. |
| 01:41–01:44 | Cierre | Convertir el aprendizaje en una skill de Make a n8n. El flujo de ebooks se sube al repositorio. |

## 4. El método paso a paso (para replicarlo)

### 4.1 Lo que se puede lograr: la fábrica de reels

El flujo de demostración, armado entero por Claude Code en n8n:

1. Genera el guion y el hook.
2. Crea una imagen de referencia con GPT Image 2 (la transcripción registra «image 2 0 de GPT») para mantener la consistencia.
3. Manda la referencia a Seedance 2.0, genera los clips y los descarga.
4. Genera con ElevenLabs la voz en off de cada clip (en el ejemplo, una voz clonada).
5. Llama a un microservicio de ffmpeg en el VPS que une cada clip con su voz (clips de unos 12 segundos).
6. Une todos los clips en un video de unos 60 segundos.
7. Agrega subtítulos estilo Hormozi y la marca de agua con el logo (otro microservicio).
8. Entrega el video listo para redes.

Los microservicios corren en Coolify y también los escribió Claude Code. Carlos dejó notas adhesivas (sticky notes) en el flujo que documentan cada parte, también generadas por Claude Code.

**Costos que dio Carlos:** el video de ejemplo salió en alrededor de US$1.50, casi todo por Seedance. Con toda la infraestructura y un promedio de 60 creativos al mes (reels, carruseles y UGC), unos US$130 al mes. Es un clon de un sistema que hizo para un cliente, por eso no lo regala.

### 4.2 Qué necesitas antes de empezar

- **n8n corriendo en un VPS.** En la comunidad se ha enseñado con Easypanel; Carlos lleva meses con Coolify porque no limita la cantidad de servicios o proyectos, levanta microservicios con facilidad y tiene un MCP para que Claude Code lo configure por ti (incluso varios n8n en modo worker).
- **GitHub autenticado en tu computador** (nombre y email configurados) para poder clonar. Si `git` no existe en tu terminal, revisa el curso de Antigravity, donde se enseña a conectar GitHub.
- **Claude Code** en cualquiera de sus formas: extensión en Antigravity o VS Code, CLI en la terminal o la app de escritorio. Funciona igual; solo cambia la interfaz.
- **Modelo:** Sonnet. Aquí solo se siguen instrucciones; con Opus 4.7 «van a quemar tokens a lo bestia».

### 4.3 Qué trae el n8n-automation-kit

| Pieza | Para qué |
|---|---|
| `.mcp.json.example` | Plantilla de los MCP de n8n, Playwright y Coolify |
| Skills de n8n | Las 7 skills de un tercero que ya se habían compartido en la comunidad (Carlos no recordó el autor) |
| Skill propia de Carlos | Levantar microservicios en Coolify |
| 2 agentes especializados en n8n | Construir y revisar flujos |
| `CLAUDE.md` tipo cuestionario | Lo rellenas: cómo trabajas, qué flujos usas y cuáles no, si es para un cliente o para ti |
| `MEMORY.md` | Registra errores encontrados, fixes, credenciales problemáticas, patrones que funcionaron y nodos con comportamiento especial. El kit mejora con el uso |
| Doble validación | El agente valida por MCP y además por Playwright |
| Configuración de Playwright | Abre tu perfil de Chrome con la sesión de n8n ya iniciada, así ve lo mismo que tú |
| Subworkflows y sticky notes | Convenciones para documentar los flujos |
| README | Los pasos de instalación |

### 4.4 Instalación desde cero

1. **Carpeta nueva.** En Antigravity, *Open Folder* y crea una carpeta vacía (Carlos simuló un cliente: `clients/n8n-imperio`, así lo registra la transcripción).
2. **Clona el repositorio.** En la terminal, `git clone https://github.com/Carlos-Dominguez-faber/n8n-automation-kit`, o pídele a Claude «clona este repositorio». Si lo clonaste con GitHub Desktop, solo abre esa carpeta.
3. **Instala la skill.** El comando del README la copia a tus skills: venir en el repositorio no significa que esté instalada. También puedes pedírselo a Claude: «ayúdame a instalar esta skill a nivel de usuario».
4. **Configura los MCP.** Copia `.mcp.json.example` a `.mcp.json` (con `cp` o pidiéndoselo a Claude) y pide ayuda para llenarlo. Carlos activó solo n8n, Coolify y Playwright.
5. **Credenciales en `.env.local`,** nunca en el chat. Pídele a Claude que cree el archivo y pega tú los valores: la URL de n8n completa con `https://`, la API key de n8n (*Settings* → *n8n API*; Carlos la puso con vencimiento de 7 días), la URL de Coolify y su token de acceso, y el perfil de Chrome para Playwright (el agente te da un comando para abrir Chrome y verificar cuál perfil tiene n8n abierto). Si vas a usar Supabase o levantar microservicios, también su token y la ruta de GitHub.
6. **Reinicia.** Cierra y vuelve a abrir la conversación de Claude Code cada vez que instales una skill o configures un MCP, para que se carguen.
7. **Prueba la conexión.** Carlos pidió listar sus workflows y guardar cada uno como JSON en `workflows/`. Bajó 6. Así el agente conoce tus flujos, tus nodos y tu forma de trabajar antes de construir algo nuevo.

**Ojo con el token de Coolify:** para levantar microservicios necesita nivel root, es decir, acceso total a tu administrador de Docker: puede crear, borrar y volver a desplegar servicios.

**Ojo con la Callback URL de Google:** la URL de redirección de n8n tiene que coincidir con la de tu dominio. Si instalaste con Easypanel y una dice tu dominio y otra el host de Easypanel, Google rechaza la autenticación.

### 4.5 Skills a nivel usuario o de proyecto

- **Usuario** (la ruta empieza con `~`, en `~/.claude/skills`): está disponible en todos tus proyectos. Conviene si trabajas mucho con n8n o para varios clientes.
- **Proyecto** (en la carpeta `.claude` del proyecto): conviene si usas n8n de vez en cuando. Primero inicia el proyecto (`/init`) y luego instala ahí la skill: si no, es el huevo y la gallina.
- **No descargues las más de 500 skills de Imperio a nivel usuario:** se cargan en cada proyecto como contexto y te matan la entrada de tokens. Elige tus batallas.
- **Una skill es texto:** un `.md` con un encabezado que dice de qué trata y cuándo usarla, más instrucciones y documentos de referencia. Puedes mejorarla con el tiempo.
- **Tip:** en VS Code o Antigravity, Ctrl+Shift+V muestra el Markdown con formato, más fácil de leer.
- **`MEMORY.md`, igual que `CLAUDE.md`, existe a nivel usuario y de proyecto.** La memoria tiene que ser selectiva: si le metes demasiado, el agente empieza a alucinar con recuerdos que chocan. Para la memoria general, Carlos recomienda el segundo cerebro en Obsidian.

### 4.6 Para qué sirve (y para qué no)

- **Sí:** flujos deterministas, con lógica cerrada (pasa esto, haz esto, entra en un loop, vuelve).
- **Con cuidado:** flujos con nodos de AI Agent (chat model, memoria, tools, prompts), nodos de la comunidad o nodos muy específicos. Según las pruebas de Carlos, el MCP y las skills todavía se quedan cortos ahí. Sí se pueden llamar modelos (por ejemplo, por OpenRouter) dentro de un flujo.
- **El reparto de roles:** en los flujos deterministas, tú orquestas y Claude ejecuta. En los nodos de agente se invierte: tú los configuras y Claude te ayuda con la planeación, los prompts y las tools.
- **Además de crear:** también sirve para traer workflows, revisar credenciales y depurar.

### 4.7 El desafío: Make a n8n

Se tomó el blueprint de Make «Ebooks personalizados», una automatización que Joaco había construido en vivo en Make el año anterior (le tomó unas 2 horas, módulo a módulo). Hace esto: alguien llena un Google Form; se genera el índice del libro, se guarda, se escribe capítulo por capítulo, se junta el texto en Markdown, se convierte a HTML, se genera el PDF y se envía por correo.

1. **Carlos le pasó el JSON** y pidió analizarlo y recrearlo en n8n.
2. **Claude propuso el mapeo:** Google Sheets como trigger (n8n no tiene nodo nativo de Forms, así que lee la hoja de respuestas), OpenAI, Set y el resto, con la arquitectura recomendada.
3. **Carlos respondió sus preguntas:** usar OpenRouter, 5 capítulos para la demo, PDF.co para el PDF, envío por correo, y le dijo que tiene acceso a su Google por CLI (Google Cloud SDK) para crear la hoja con datos de prueba.
4. **Claude creó el flujo completo de forma autónoma,** con documentación.
5. **Falló el nodo disparador.** Una conexión curva y de otro color indica que esa conexión no existe; el ícono roto, que el nodo no existe. Pasa porque la documentación que usan el MCP y las skills a veces se quedó en la versión 1.x de n8n.
6. **Revisión con Playwright:** «no agregaste el nodo correcto para un trigger de Google Sheets; conéctate vía Playwright, revísalo y haz una prueba». El MCP de Playwright no estaba cargado en esa sesión porque faltaba reiniciar en la carpeta del kit. Después de reiniciar, el agente cambió el nodo, lo documentó y le puso nombre.
7. **Credenciales de Google:** la cuenta de demo no las tenía, así que Carlos las creó en vivo.
8. **Cambio de trigger:** a Carlos no le gusta el trigger de Google Sheets (prefiere Data Tables). Lo reemplazó por un Apps Script en la hoja que manda la fila a un webhook de n8n cada vez que se agrega una. Un error del script lo corrigió con la extensión de Claude para Chrome, que trabaja sobre la ventana que estás viendo y fue más rápida que volver a Claude Code.
9. **Cola de ejecución:** su n8n de pruebas está en modo cola con workers (lo usa para un SaaS multiusuario hecho en Next.js con n8n de backend), y la ejecución se demoró. Claude Code detectó un error de configuración con el MCP de Coolify y reinició el servicio solo.

Por tiempo no se vio el flujo completo funcionando; Carlos se comprometió a subirlo al repositorio como muestra.

**Lo que haría en un proyecto real:** decirle «este es el nodo correcto, se llama así; documéntalo» para que quede en la memoria y la próxima vez lo haga bien.

### 4.8 Ahorrar tokens: rewind, `/btw` y un copiloto

- **Esc Esc (rewind):** el primer Esc detiene la ejecución en curso; el segundo abre el rewind, que te devuelve al punto que elijas con tu prompt cargado. Los tokens gastados no vuelven, pero la conversación ya no arrastra los mensajes del error: cada nueva petición reenvía todo el historial, así que diez idas y vueltas de errores se cobran otra vez en cada mensaje siguiente.
- **`/btw` (by the way):** hace una pregunta rápida sin detener el proceso en curso.
- **Pregunta aislada, en otro lado:** si la duda no tiene que ver con la conversación, hazla en el chat de Claude; si la haces en Claude Code se queda en el historial y se sigue sumando. Ambos usan el mismo límite de tu plan.
- **El copiloto de Joaco:** un proyecto en el chat de Claude por cada cosa que construye. Cuando Claude Code le responde algo muy técnico, lo copia al chat y le pide «explícamelo en simple». Carlos hace lo mismo con Codex dentro de Antigravity, que puede leer los documentos del mismo proyecto.

### 4.9 Playwright, normal o headless

- **Normal:** abre un navegador que ves. **Headless:** trabaja de fondo, sin ventana. Corre sobre Chromium, la base de Chrome, y también puede usar Firefox o Safari, según Carlos.
- Es de código abierto, lo desarrolla y mantiene Microsoft.
- En un VPS con Ubuntu (como suele estar OpenClaw) es 100 % headless; sirve para scrapear páginas sin un actor de Apify. En la Mac mini de Carlos puede usar los dos modos.
- Si el perfil de Chrome ya está en uso, debería abrir un segundo navegador.

### 4.10 Vender automatizaciones

| Modelo | Cómo funciona |
|---|---|
| En tu infraestructura | El flujo corre en tu VPS y tu n8n; le conectas al cliente lo suyo (por ejemplo, su número de WhatsApp). Es lo que hace Benja con su agencia y lo que hace Carlos con automatizaciones sencillas, con una mensualidad. |
| En la del cliente | Para proyectos grandes, Carlos pide acceso a una cuenta de Gmail del cliente, compra el VPS, instala y configura n8n, conecta las credenciales y entrega documentación con accesos. El cliente paga tokens y APIs, y además una mensualidad por corrección de errores, caídas, actualizaciones de n8n y nodos que quedan obsoletos. |

## 5. Prompts de la clase

Carlos los dictó en vivo; aquí se reconstruyen a partir de la transcripción.

### Configurar los MCP

```text
Agarra el archivo .mcp.json.example y crea una copia para configurar el .mcp.json. Ayúdame a configurarlo.
```

```text
Por ahora solo n8n, Coolify y Playwright. Mejor créame un archivo .env.local y ahí te pego las URLs y las API keys.
Te confirmo: mi perfil de Chrome es el Default.
```

### Probar la conexión y darle contexto

```text
Haz una prueba de conexión a n8n.
```

```text
Conéctate a mi n8n, lista todos los workflows que tengo y guarda cada uno como un archivo JSON en la carpeta workflows.
```

### Convertir un flujo de Make

```text
Estoy haciendo una prueba en vivo. Quiero que revises este archivo. Es un JSON que fue creado en Make.
Revísalo, analízalo y ve cómo podemos recrear esto directamente en n8n.
```

```text
Tienes acceso a mi Google vía CLI. Aprovecha para generar el Google Sheet que necesites
y mete un poco de información dummy para hacer las pruebas.
```

### Corregir un nodo con Playwright

```text
Estoy revisando el workflow y todo se ve bien, salvo el primer nodo. No agregaste el nodo correcto
para un trigger de Google Sheets. Necesito que te conectes vía Playwright, lo revises y hagas una prueba
para asegurarte de que tenemos el nodo trigger correcto.
```

### Convertir lo aprendido en una skill (prompt sugerido a partir de la clase)

```text
Ya que entendiste cómo convertir automatizaciones de Make a n8n, y con los errores que guardaste en MEMORY.md,
créame una skill que se encargue de transferir automatizaciones de Make a n8n.
```

## 6. Ideas y criterios que dejó la sesión

- **No hay un único camino:** este es el flujo de trabajo de Carlos; si a ti te funciona otro, compártelo.
- **Toma los kits como referencia y ajústalos.** Si ya tienes tus skills y tu agente «entrenado», pon el kit en una carpeta aparte, pídele a Claude que compare y quédate con tu propia versión.
- **La memoria convierte errores en conocimiento:** con el `MEMORY.md` y el `CLAUDE.md` del kit, cada flujo convertido deja lecciones, y al final puedes pedir una skill de Make a n8n más rápida y con menos errores.
- **n8n antes que Make:** la comunidad decidió hace meses trabajar solo con n8n. Es casi gratis en tu VPS (Make cobra cada mes y por uso), la integración con Claude Code es mucho mejor y es más flexible. Los templates de Make del classroom se pueden traducir con este kit. *(Joaco)*
- **Un front para n8n ayuda a venderlo:** un trigger de Google Drive o de una hoja no es amigable para el cliente. Carlos suele hacer un dashboard donde la persona inicia sesión, sube archivos o llena datos y ve el resultado, con n8n detrás. Así se combinan La Forja (front) y n8n (backend). Joaco agregó que también se puede hacer el front con Claude Design (así lo registra la transcripción).
- **Casos de uso para profesionales:** el flujo de ebooks sirve, por ejemplo, para un nutricionista o un terapeuta que envía un reporte personalizado a partir de un formulario; Joaco recordó que Benja lo usó para un nutricionista.

## 7. Preguntas del chat y respuestas

**1. ¿Cuánto cuesta crear un video como ese?** *(Juan Sebastian Valencia)*
Alrededor de US$1.50 por video, casi todo por Seedance. Unos US$130 al mes con toda la infraestructura y 60 creativos. *(Carlos)*

**2. ¿El flujo de creativos se regala?** *(Dardo Einar Mochi)*
No: es para mostrar lo que se puede lograr; lo cobró a un cliente. *(Carlos)*

**3. ¿La Forja influye al importar este repositorio?** *(Juan Sebastian Valencia)*
No; hoy no se trabajó con La Forja. *(Carlos, Joaco)*

**4. ¿Clonar desde la terminal es igual que con GitHub Desktop?** *(Joaco, Equipo)*
Sí. Con GitHub Desktop eliges la carpeta local y después la abres en Antigravity, VS Code o la terminal. *(Carlos)*

**5. ¿Instalo la skill a nivel usuario o de proyecto?** *(Joaco, Pablo)*
Depende de cuánto uses n8n (ver 4.5). *(Carlos, Joaco)*

**6. ¿Se puede hacer todo hablando con Claude y no por terminal?** *(jesus)*
Sí: copia la ruta de la carpeta de la skill y pídele «ayúdame a instalar esta skill a nivel de usuario». *(Carlos)*

**7. ¿Se puede usar sin Antigravity?** *(Glenda)*
Sí. Claude Code funciona igual como extensión de VS Code, en la terminal o en la app de escritorio. *(Carlos)*

**8. ¿Puedo pasarle el .zip a Claude para que instale todo a nivel usuario?** *(Dean Ayala)*
Sí: descarga el .zip desde GitHub, ábrelo con Claude Code y pídele que lea el README y ejecute los pasos; te pedirá credenciales y qué MCP conectar. *(Carlos)*

**9. ¿El `MEMORY.md` va mejor a nivel usuario o de proyecto?** *(dorian)*
Los dos existen; la memoria debe ser selectiva (ver 4.5). *(Carlos)*

**10. Pegué el repositorio en la terminal de VS Code y no se clonó.** *(Glenda)*
Hay que escribir `git clone` antes de la URL *(Pablo, Angel Loría)* y tener GitHub instalado y configurado; si no, la terminal no reconoce `git`. Joaco le dejó el curso de Antigravity. *(Carlos, Joaco)*

**11. ¿Se puede pedir a Claude un enlace para abrir rápido un archivo en una subcarpeta?** *(Joaco)*
Dentro del editor, las rutas en azul son enlaces. Para el explorador de Windows, pídele la ruta y pégala, o pídele que lo abra él. El `.env` siempre va en la raíz. *(Carlos)*

**12. ¿Qué es Coolify?** *(Dean Ayala)*
Una interfaz para administrar lo que instalas en tu VPS: un orquestador de contenedores Docker, como Easypanel o Dokploy, donde cada servicio queda aislado con su configuración y recursos. *(Joaco, Carlos)*

**13. ¿En qué modelo se ejecuta esto para optimizar tokens?** *(dorian)*
Sonnet. *(Joaco, Carlos)*

**14. ¿Claude puede configurar un agente para un flujo no determinista?** *(jesus)*
Se puede llamar a modelos dentro de un flujo, pero con los nodos de agente Carlos recomienda que tú lo configures y Claude te ayude con la planeación. *(Carlos)*

**15. ¿Cómo se ayuda a un profesional como un psicólogo o un médico?** *(Javier Ángeles Mar)*
Con flujos como el de ebooks: un formulario genera un documento personalizado. *(Joaco)*

**16. Mencionaste una forma más limpia de iniciar que `/init`. ¿Cómo la consigo?** *(David Castillo)*
Es `/avivar`, de La Forja, en getforja.com/imperio. `/init` es el comando de Claude Code para inicializar un repositorio. *(Joaco)*

**17. ¿Se puede combinar La Forja con esto?** *(Dean Ayala)*
Sí: La Forja para el front y n8n como backend. *(Carlos)*

**18. ¿Se puede para crear posts en LinkedIn?** *(iPhone de jaime)*
Sí, hay que configurarlo. *(Angel Loría)*

**19. ¿Qué diferencia hay entre las 7 skills de n8n que ya usaba y este kit?** *(Jorge Arrau)*
Son las mismas skills. El kit suma la configuración de los MCP de n8n y Coolify, Playwright, el `CLAUDE.md` y la estructura del proyecto. *(Carlos)*

**20. ¿Cómo se resolvió el error del primer nodo? ¿Lo arregló Playwright?** *(Juan Sebastian Valencia)*
El agente lo revisó con Playwright, cambió el nodo por el correcto y lo documentó. *(Carlos)*

**21. Si ya tengo un proyecto y un agente entrenado, ¿empiezo de cero con este kit o actualizo el mío?** *(Ulises M Nunez)*
Ponlo en otra carpeta, pídele a Claude que lo compare con lo tuyo y trae solo lo que te sirve. *(Carlos)*

**22. ¿Qué es un script?** *(Angel Loría)*
Una función que se ejecuta; aquí, la que manda cada fila nueva de la hoja a un webhook de n8n. *(Carlos, Joaco)*

**23. Si uso Claude y Claude Code a la vez, ¿gastan del mismo límite?** *(Rosa Asensio)*
Sí, con tu plan Pro o Max *(Angel Loría, Joaco)*. Lo que cambia es el contexto que arrastra cada pregunta (ver 4.8). *(Carlos)*

**24. ¿Make y n8n funcionan igual de bien? Construyo anuncios en Meta Ads para captar clientes.** *(Eleodoro Arellano gorigoytía)*
n8n (ver sección 6). *(Joaco)*

**25. ¿Cómo se vende una automatización? ¿Instalación y luego fee mensual?** *(Juan Sebastian Valencia)*
Ver 4.10. *(Carlos)*

**26. Si ya tengo una automatización en Make, ¿cómo me paso a n8n?** *(Eleodoro Arellano gorigoytía)*
Exporta el blueprint (un JSON) desde Make y pásaselo a tu agente con este kit, como en la clase. *(Joaco)*

**27. ¿Dónde veo la grabación?** *(Equipo, Rodrigo Aguilar, mariana, Javier Ángeles Mar, Alex Morales, Dean Ayala)*
En el módulo de Vibe Coding del classroom, en el desplegable de sesiones de los miércoles. *(Joaco)*

### Preguntas que quedaron sin responder en vivo

- ¿Qué skills recomiendas para un scraper con su propia interfaz? *(Alex Morales)*
- ¿En qué módulo aprendo a hacer la fábrica de reels? *(Equipo)*
- Para una agencia de IA, ¿cómo usaría esto para captar clientes? *(dorian)*

## 8. Recursos mencionados

- [n8n-automation-kit](https://github.com/Carlos-Dominguez-faber/n8n-automation-kit)
- [La Forja (descuento Imperio)](https://www.getforja.com/imperio)
- [Grabaciones de las sesiones de los miércoles](https://www.skool.com/imperio/classroom/6e17d0fa?md=0aada44d8b06462dba96de54e15a7c07)
- [Lección del classroom compartida por Carlos durante el desafío de Make](https://www.skool.com/imperio/classroom/a65de4cd?md=c4621ce2736b47bdb36253f13f21ea7e) (por el momento, posiblemente la del template de ebooks)
- [Lección del classroom que Joaco le dejó a Glenda](https://www.skool.com/imperio/classroom/6e17d0fa?md=0b7de29dffb745678476fe3d23f64919) (sobre conectar GitHub, según la conversación)
- Mencionados sin enlace: Coolify, Easypanel, Dokploy, Seedance 2.0, GPT Image 2, ElevenLabs, ffmpeg, OpenRouter, PDF.co, Google Cloud SDK, Apps Script, Claude en Chrome, Claude Design, Codex, Apify, Data Tables de n8n, curso de n8n desde cero y curso de Antigravity

## 9. Anuncios y compromisos

- **Kit abierto:** el n8n-automation-kit queda disponible para la comunidad, y el enlace va en la grabación.
- **Flujo de ebooks:** Carlos se comprometió a subir al repositorio la automatización convertida, como muestra.
- **Onboarding del jueves 30 de abril:** Joaco invitó a los nuevos a conocer la plataforma y sus recursos.

## Anexo A. Transcripción completa

[00:00:22] Joaco Malig: Buenas buenas. ¿cómo están equipo, pero hay agradecimiento por la los minutos de espera. Estamos ya con Carlos disponibles listos para una nueva sesión de bytecoding. Así que les damos la bienvenida a todos ustedes y, como siempre, algunas indicaciones, para que podamos aprovechar este rato muy práctico de desarrollo de construcción. En algunas recomendaciones vamos a estar bien atentos a el chat para que puedan ir tirando ahí sus preguntas. Junto a eso, también indicarles que pueden ir reaccionando en zoom. Tenemos la posibilidad de que lo puedan hacer y un favor para aquellos que son nuevos. Invitamos. Tengo ya algunos que están con el nombre desactualizados. Los invitamos a que puedan actualizarlo a el nombre que tengan en la Comunidad. Para eso van a la barra de zoom y pueden renombrarse. Y dicho eso, nos vamos. Entonces, la sesión. estamos aquí con nuestro buen amigo Carlos Carlos, ¿Cómo te encuentras.

[00:01:36] Carlos Dominguez: ¿qué tal amigo como estamos? Buenos días, Todo muy bien por acá.

[00:01:42] Joaco Malig: Y te pasó adelante. Oye. Tenemos sesión ya con tema claro. Después de haber tenido estas últimas semanas de desarrollo de núcleos para quienes no sepan una aplicación que ya está disponible en repositorio, al menos en la comunidad. Hay un post que hizo Carlos y lo que tenemos para hoy Carlos, ¿Qué es lo que se viene.

[00:02:04] Carlos Dominguez: Hoy vamos a ver cómo usar Cloud code con N 8. N. No es la única forma, pero es la forma que yo en particular, llevo utilizando, y es la que me gusta. y es la que se me hace mejor a mi estilo de trabajar. Entonces vamos a ir toda la configuración de en 8 N con Cloud Code usando el M. C. P. Mejores prácticas, y ahí les preparé algo que les tengo un regalito. En un momento se los voy a te los voy a enseñar y va a quedar abierto para la comunidad, para que lo puedan usar.

[00:02:42] Joaco Malig: Maravilloso, ahí importante, Yo lo hemos conversado bueno con Carlos, en privado, obviamente, y también con varios de de la Comunidad. Y es que en este mundo de del desarrollo con agentes de inteligencia artificial, no el famoso bitecoding o desarrollo agentico. No es que exista un camino único cierto de desarrollo. Hay diferentes formas de trabajo o work flows. Y lo que estamos haciendo haciendo aquí yo con ustedes, al menos aprendiendo del Worldflow que Carlos tiene que Carlos e interesante el como programador para quienes no lo conozcan, ¿cierto? Ya desarrollaba código de antes de la era de la inteligencia artificial. Así que es interesante. Como eso se apalanca con lo que hoy en día nos permite los modelos de inteligencia artificial y poder desarrollar sin necesidad de escribir algunas líneas de código. Pero, claro, hay diferentes flujos, Y eso es lo interesante. Quizás alguno de ustedes está y está implementando algo que le está resultando bien en sus flujos de trabajo. Con Cloud Code los invitamos a que compartan. Eso de verdad es que así todos podemos ir mejorando nuestras formas de trabajar. Así que Carlos. Estoy muy ansioso para poder saber qué es lo que se nos viene hoy día en esto de integrar Cloucode con N Ochone, porque ya algo se ha visto, pero hoy vamos a entrar en profundidad.

[00:04:16] Carlos Dominguez: Muy bien. Te parece si comparte pantalla y empezamos.

[00:04:20] Joaco Malig: Hágale, pues hágale pues, y yo estoy aquí trayéndome mi robot para estar pudiendo revisar los mensajes.

[00:04:30] Carlos Dominguez: No me han dicho que ahorita me habilites.

[00:04:33] Joaco Malig: Ahí va.

[00:04:34] Carlos Dominguez: Y empiezo y listo perfecto. Lo confirmo entonces y se ve la pantalla.

[00:04:47] Joaco Malig: Sí. Perfecto.

[00:04:49] Carlos Dominguez: Muy bien. Entonces, ¿qué vamos a ver hoy? Cloud Code, y en 8. N, Como siempre, vamos a empezar abriendo un nuevo proyecto, generando un nuevo proyecto de manera local. Primero en mi computadora vamos a seguir utilizando anti gravity con lección de cloud code como hemos venido trabajando. Y les quiero enseñar un poquito antes lo que el tipo de producción que podemos lograr con esto y el regalo que les voy a dejar para que ustedes lo implementen. Entonces, primero, este es un en 8 N que tengo de prueba. Tengo muchísimas instancias corriendo este flujo completo, incluido esta nota me la creó Cloud Code completamente desde 0. Él supo qué tiene que hacer, generó todo y e hizo todo de manera autónoma este otro flujo que ven aquí exactamente lo mismo. Este es un flujo que lo que hace. Les explico un poco es para generar reels utilizando Syds. Dos punto 0 te genera todos los clips. Bueno, primero te genera un guión. Te genera el hook. Después se genera una imagen de referencia utilizando image 2 0 de G, P, T, Esto lo manda a a seans para tener la la consistencia de la generación de estos vídeos. Te genera todos los clips, los descarga los trae, te genera con elevenlabs, el voice over de cada 1 de los clips que va a llevar Después de hacer eso, van a llamar un microservicio que tengo funcionando en mi V. P, S, Con, F, F, M, P, G, que básicamente hace un merge del video y de la voz de los clips que me generó el sidance con el voice overday levinglabs. los pega. Entonces tenemos ya clips de 12 s, más o menos con el vídeo. Decía, y la voz que yo escogí de Eleven Labs. Después de eso, ¿qué es lo que hace pega. Ahora, todos los clips juntos para generar el vídeo completo de de más o menos 60 s después de eso, Le Pega, subtítulos profesionales, estilo Ormosi. Y al final hace todo ese pegado de los clips finales con el Voicever, con los subtítulos. Y me genera ese vídeo final que va a estar listo para subir a mis redes. Toda la lógica, toda esta estructura fue montada directamente con en 8 N y Cloud Code. Y el mismo Cloud Code fue el que generó todos estos microservicios. Necesitamos, Bueno, Y por aquí se me olvidó mencionar un microservicio, que es el microservicio de agregar marcas de agua a los videos con nuestro logotipo, todo lo eso todo eso lo hacemos directamente también desde nuestro microservicio que lo tenemos todo montado en publifare. Aquí tenemos nuestro en 8. N Y este microservicio que nos hizo directamente Cloud Code, que es lo que nos permite hacer todo ese proceso. Así es como que la.

[00:07:56] Joaco Malig: Del lugar. Esto es, lo podemos.

[00:07:57] Carlos Dominguez: Podemos lograr creer.

[00:07:58] Joaco Malig: Cantidad de cosas que hace este flujo impresionante sacó aplauso. Ahí estamos recibiendo varios aplausos de parte de la audiencia Carlos. ver para creer. ¿tenemos algún vídeo hecho ya con este sistema.

[00:08:12] Carlos Dominguez: Tenemos un vídeo. Esto que estoy haciendo es nuevo. Es un clon de algo que ya tengo funcionando para para un cliente que yo le desarrolle, y esto es algo que yo estoy implementando para poderlo escalar, digamos, y revender. Pero déjame abrir mi otro navegador. Y voy a buscar un vídeo final para que lo podamos ver a A. No, no está.

[00:08:50] Joaco Malig: Voy a estar aquí bien atento con el chat, Recuerden, y los que no han actualizado su nombre al nombre de la comunidad. Los invitamos a que lo hagan, porque tengo ahí un mensaje de alguien que se llama equipo primera vez que se conecta a estas clases, bienvenido o bienvenida. No sabemos tu nombre. Si puedes renombrarte en la barra de zoom participantes, buscas tu nombre, y pones. Pones renombrar. y recibimos la pregunta Carlos de parte de Juan Sebastián: ¿cuánto costaría crear un vídeo de este tipo en este sistema.

[00:09:26] Carlos Dominguez: Es relativamente barato. Lo más caro es sigans. pero más o menos el vídeo que les voy a mostrar, Ahorita Tale o como en unos un dólar 50 por el modelo de accidentes, que es el más caro.

[00:09:48] Joaco Malig: Perfecto y que.

[00:09:50] Carlos Dominguez: Próximamente.

[00:09:51] Joaco Malig: Subtítulos.

[00:09:52] Carlos Dominguez: Contemplando toda la infraestructura que está de fondo más un promedio de 60 creativos generados al mes, considerando Reels carruseles reels U. G. C, aproximadamente El costo es como de 130 dólares. Y bueno, y ese es un ejemplo de, como se ve el vídeo. No sé si tengo audio, amigo, me confirmas. Hay audio.

[00:10:17] Joaco Malig: No, no estamos recibiendo hoy.

[00:10:18] Carlos Dominguez: Okay. Déjame dejar de compartir, compartir de nuevo, compartir sonido. Y me confirma si ahora, si hay audio.

[00:10:31] Audio shared by Carlos Dominguez: Es seguro, pero limita el crecimiento real de tu patrimonio a largo plazo sin diversificación ni estrategia estructural. No es cuánto ganas en intereses es como diversificas y estructuras el riesgo, dentro de un portafolio sólido y bien planificado.

[00:10:45] Carlos Dominguez: Esta voz es una voz clonada.

[00:10:46] Audio shared by Carlos Dominguez: Imaginación, de.

[00:10:47] Carlos Dominguez: Crujiente.

[00:10:48] Audio shared by Carlos Dominguez: Se basa en.

[00:10:48] Carlos Dominguez: Los subtítulos con los que él escogió, pero ahí te pueden agregar muchísimos subtítulos.

[00:10:55] Audio shared by Carlos Dominguez: De aquí.

[00:10:55] Carlos Dominguez: Y todo este proceso fue completamente automatizado justo con el Worldflow, que les enseñé.

[00:11:00] Audio shared by Carlos Dominguez: Construyes, patrimonio.

[00:11:02] Joaco Malig: Tremendo.

[00:11:02] Audio shared by Carlos Dominguez: Profundizar en esta estrategia, comenta inversión y accede a un análisis detallado que transformará tu perspectiva financiera.

[00:11:13] Carlos Dominguez: Eso es.

[00:11:14] Joaco Malig: Que es.

[00:11:14] Carlos Dominguez: Lo dejo impresionante. No.

[00:11:17] Joaco Malig: Impresionante respondiendo entonces a la a algunas preguntas. Estamos en una sesión de bycoding porque vamos a aprender como desde Cloud Code. Podemos operar en 8. N, que es lo que estamos viendo en pantalla. Y Carlos nos partió mostrando casos de usos que nos va a compartir. Así que vamos a sumergirnos en esta aventura, equipos y cualquier pregunta. Estamos aquí atentos, bestial, Dice brenda.

[00:11:50] Carlos Dominguez: Entonces, ¿qué necesitamos? Obviamente, tener una cuenta o 1 un en 8 n corriendo en el V. P. S. En la Comunidad. Hemos recomendado las sesiones que han visto que yo subo son utilizando Easypanel Sin embargo, ya llevo varios meses utilizando Coolify, como pueden ver aquí. Algunas personas les he recomendado la implementación de de Coolify. ¿por qué? Por el motivo principal de que no tienes límite en cuanto al número de servicios, proyectos que puedes tener. Es muy fácil levantar este tipo de microservicios. Y para mi gusto en lo personal. Lo que más me gusta es que tiene el M. C. P. Que en el Cloud, code perdón se puede conectar y hacer toda la configuración por ti. Si quieres levantar algo en Docker directamente un microservicio, Si quieres levantar varios en 8 N s en modo Worker, como tengo aquí, que le no me acuerdo, ¿Quién le recomendé el otro día en la comunidad, Todo te lo hace publify de manera autónoma. Obviamente con un buen pront. Y para eso llegamos a esto, que preparé justo para esta clase, pero va a quedar disponible para todos. Voy a compartir el repositorio aquí en el chat, y básicamente que lo estoy dejando aquí. Aquí. Podemos ver el ritmo. Se llama N en 8 N Euromation Kit. Aquí está el Msp configurado que necesitamos para conectarnos a en 8. N el M. C. P. Que necesitamos para playrate, para poder hacer esas pruebas. En tu Ent. Hemos venido platicando en las sesiones de Bitecodding y el M. C. P configurado para Coolyfy por si quieren implementar también esto con Cooly Fire. que le estoy dando, Aparte de eso, un cloud Md que va a ser estilo cuestionario, que ustedes van a tener que rellenar donde le van a dar contexto a Cloud de la forma en que les gusta trabajar, los flujos que utilizan. que no los utilizan. ¿qué no utilizan, si es para algún cliente, si es para ustedes, etc. Skills de N 8 N que ya vienen, no son las creadas por mí. Son Skills, creadas por una persona que no recuerda el nombre, personas que siempre hemos compartido en varias ocasiones de Bitecoding, que son esas 6 Skills que de hecho.

[00:14:06] Joaco Malig: Gracias a las 7.

[00:14:06] Carlos Dominguez: En el que.

[00:14:07] Joaco Malig: En el en sí, sí, Sí.

[00:14:11] Carlos Dominguez: Y bueno, son esas Skills en en en particular, más un Skill, que yo creé exclusiva. Para Para esto le estoy entregando 2 agentes especializados para M. Ocho N más aparte, los riffmi, para que entiendan cómo cómo pueden trabajar con con esto. Entonces Aquí tenemos toda la arquitectura, se fijan. Tenemos el Skill, que es el que yo el que es el que diseñé para levantar los microservicios en Kooly Fire, doble capa de validación: la que hace la gente vía Msp más aparte, la caga Vía playrive. También le estoy dejando aquí las configuraciones para poder utilizar subworkplos y Work Flows, dejar notas con sticknotes para que su agente vaya y deje este tipo de notas, como les enseñé aquí, y deje quede documentado todo el el proceso. También tenemos qué más tenemos aquí. La integración de microservicios y en parte de la doble validación es que ustedes puedan configurar su playrite para que cuando clausco les abra el navegador, abra la misma sesión que ya tienen con las credenciales iniciadas. así que pueda ver en vivo lo que lo mismo que ustedes están viendo y no vaya a abrir algún navegador que no tenga ninguna sesión iniciada. Y van a tener que ustedes, en ese momento, ahí, iniciar en 8 N acordarse de las credenciales o pasárselas, Se les enseño cómo configurarlo para que abra justamente la sesión de Chrome que necesiten y obviamente tenemos el Cloud Md. configurado cuando ustedes van a tener que responder a estas dudas. Va a haber un pequeño cuestionario y nuestro Memory Md, donde va a ir recordando errores encontrados en pixes credenciales problemáticas, patrones que funcionaron gochas del zero nodos de comportamiento especial. Y de esa forma se va a ir automejorando conforme ustedes más lo vayan utilizando.

[00:16:07] Joaco Malig: No estoy estoy en shock. Yo debo admitir esto. No no lo sabía. Yo llegué. Estoy igual de sorprendido que ustedes equipo. porque nuestro querido Carlos se puso la capa de viejito pascuero y adelantó la Navidad. Esto está en llamas y si se han fijado imperio. Está en llamas porque venimos repartiendo una cantidad de sorpresas que ya falta el tiempo para poder aprovecharlas. Pero esto está espectacular. Entonces este kit de automatización para n 8. N, como dice Dean, se puso las 10. Nuestro querido carlos espectacular. Oye, y está buenísimo. Entonces, la recomendación acá Carlos para poder importar este repositorio que acabas de compartir. Y a todo esto sugerimos que desde ya le hagan click al link que envió Carlos está en el chat y que puedan abrir la pestaña, déjenla abierta, porque, claro, esto lo vamos a subir luego cuando subamos la grabación, pero eso puede ser más tarde. Así que para que lo abran desde ya y vayan quizás de la mano con la explicación de Carlos que va a hacer ahora. Vamos a. como siempre, crear una carpeta específica para en 8 n dentro de acá de anti gravity o no.

[00:17:23] Carlos Dominguez: Vamos a crear una carpeta ahorita. Voy a hacer todo el proceso desde 0 desde clonarlo y configurarlo para que vean cómo se hace y también quede en la grabación. Entonces lo primero, como decíamos, tenemos anti gravity abierto. Voy a darle open folder. En este caso me voy a mi carpeta de Developer. Voy a escoger. ¿ En este caso vamos a simular que es para un cliente. Así que voy a abrir mi carpeta de clients y voy a abrir crear una nueva carpeta, y vamos a llamarle. Hacemos en 8 N Imperio. Y voy a darle crear. Y obviamente, esta carpeta está vacía. No hay contexto. No tenemos absolutamente nada, que es como empezarían todos ustedes. digamos, es muy bueno. Es mi recomendación como estaríamos empezando, ya que tenemos aquí. ¿qué es lo que tenemos que hacer? Primero es clonar el repositorio. No es el que les mande y tenemos dedos. Le pasan el link a su agente de Cloud y le pide cloname este repositorio, o lo ejecutamos aquí abajo en la consola, como hemos visto, el comando tal cual es Githlon y la Url. ¿qué les pasa ojo con esto? Para que esto funcione, ustedes tienen que tener ya una cuenta de Github conecta en su computadora, deben tener ya deben estar autenticados que si han seguido en los diferentes cursos que tenemos en la Comunidad, espero que a este punto ya lo tengan, ya deben tener iniciado o autenticado saber quién a nivel local, qué constan usando, tienes que confiar su nombre, su email listos para poder clonar repositorios. Ese es un así que cualquiera lo puede clonar.

[00:19:04] Joaco Malig: Tenemos entonces una pregunta relacionada con esto: Esta clonación a través de la terminal con este comando es equivalente a clonarlo en el Github Desktop o no.

[00:19:17] Carlos Dominguez: Pues al final, cuando lo clonas en Gitcop Dext de esto perdón, tienes que escoger un repostero local o una carpeta de local donde va a ir ese proyecto, pues si tú lo clonas desde Git Dexter, lo único que tendrás que hacer es con anti gravity visual studio o directamente en el en la en la consola. Si quieres utilizar Cloudcodell y abrir directamente ese esa carpeta, digamos donde ya lo clonaste previamente.

[00:19:41] Joaco Malig: Perfecto.

[00:19:44] Carlos Dominguez: Okay, Entonces, en ese caso, estamos empezando de 0. Le voy a dar enter. Y si se fijan que pasó, pues me trajo todo el proyecto directamente a la computadora y ya estamos listos para para instalar lo siguiente: todas las instrucciones están en el ritmi del proyecto para que sepan lo que tenemos que que hacer.

[00:20:11] Joaco Malig: Mientras tenemos ahí a Carlos atendiendo un asunto ahí está de vuelta. Parece.

[00:20:14] Carlos Dominguez: Listo. Entonces, si seguimos las instrucciones del ritmi aquí nos dice que clonemos perfecto, ya clonado. Tenemos que ejecutar este comando. ¿y qué es lo que hace? Simplemente está copiando la Skill a instalarla en nuestras skills de Cloud Skill que viene aquí, porque viene aquí configurada, pero no quiere decir que esté instalada. pues ejecutamos.

[00:20:37] Joaco Malig: Se instalarían a nivel de este proyecto en ot training o a nivel global en Cloud.

[00:20:44] Carlos Dominguez: Okay, Eso es una muy buena pregunta. Si nos fijamos aquí el hecho de que nuestro comando tenga este símbolo aquí está diciendo que lo vamos a tener a nivel usuario, esta skill de clock. y no quisiéramos que sea a nivel usuario, nada más que es exclusivo a nivel de proyecto. Entonces tendríamos que apuntar a nuestro punto clave que tengamos a nivel de este proyecto ahorita. No tenemos 1, porque no hemos iniciado. Todavía no hemos abierto nada con con Cloud ahorita. Simplemente estamos copiando y configurando todo.

[00:21:19] Joaco Malig: Y recomendarías que fuera a nivel usuario global.

[00:21:24] Carlos Dominguez: Las encontró. Skins Nhl Start: perdón Dime.

[00:21:33] Joaco Malig: Sí, la pregunta es: recomendarías instalarlo a nivel usuario global? O, en realidad, estos Skills son más de uso personal de en este proyecto. Y cada vez que queramos automatizar para n 8 N crear ciertas cosas directamente usando Cloud Code, nos veníamos a este proyecto con antigravity y y tenemos, digamos, los Skills.

[00:21:59] Carlos Dominguez: Creo que va a depender mucho. El va a depender mucho lo que es el uso que le vayamos a a dar. ¿qué quiere decir si eres una persona que trabaja mucho con un 8 N con varios clientes y ofreces mucho tu servicio, probablemente te convenga tenerlo a nivel usuario. ¿no? Si eres una persona que hace Mycoding o trabaja el marketing, algunas otras cosas, y en 8 los de vez en cuando. Pues bueno, a lo mejor te convenga. A nivel proyecto, va a depender mucho el uso y el caso de cada una de las de las personas. Y nos pregunta Jesús si podemos hacer esto hablando con Cloud y no por terminal 100 por 100, que es lo que deseamos. Va a haber una sesión aquí de Cloud nueva y le simplemente le puedo decir, Mira, por ejemplo, me voy para acá Me voy a Skills y o copiar este directorio Copy relative y le puedo decir, ayúdame a instalar esta izquierda nivel de usuario y listo, y el cloud se va a encargar de hacer todo. Obviamente tengan en cuenta que se configuran Msp o Instalen, un skill tienen que cerrar y abrir este chat para que se actualice y se cargue ese contacto.

[00:23:27] Joaco Malig: Exacto. Alma dice. Gracias. Carlos. Si fuéramos budistas, te llevarías buen karma para 7 días al compartir esta carpeta de Githup, que genial gran comentario, gran comentario ahí de alma a la y Rodrigo Dice, claro, tiene la misma duda. Soy nuevo y me gustaría saber si esto que ha grabado. Por supuesto que esto queda guardado. Y no solo eso, va a estar disponible en el Community, o es así que para los nuevos, los espero mañana que vamos a estar dando todas las recomendaciones, los Tips, para que puedan entender bien la plataforma y sacar el máximo provecho a todos los recursos que seguimos nutriendo ahí. Así que, bueno, continuamos en que estamos estamos instalando Estas Skills para.

[00:24:17] Carlos Dominguez: Pedimos a claustro.

[00:24:21] Joaco Malig: Si hubiéramos querido instalarlo a nivel de carpeta de proyecto. Hubiera tenido sentido iniciar una sesión con Cloud y sí.

[00:24:31] Carlos Dominguez: Que correcto ejecutar Init para que me genere el el repositorio con su punto clave y todo, y ya sobre eso lo ejecutan ya el proyecto. Porque si no, Pues como que el huevo y la gallina no ¿Qué haces? Primero, es el proyecto un skil, Pero tienes que ser un skil con claus, donde todavía no hay un proyecto.

[00:24:51] Joaco Malig: Tal cual perfecto.

[00:24:53] Carlos Dominguez: Obviamente, aquí está tardando un poquito más, porque está yendo a buscar Esto lo hace mucho con el fine o el el Greve Ok dentro de clientes en 8 M Imperio Name Skill. Por más que yo le pase, esto lo está yendo.

[00:25:11] Joaco Malig: Se fue para arriba.

[00:25:12] Carlos Dominguez: Las cosas de Claudio deja de nos verificar algo que bueno estoy con soneto. Está perfecto para ese tipo de proyectos. Lo que necesitamos hacer, No necesitamos opus para nada. Y usando pus 4, 7: van a quemar tokens a lo bestia, porque ya tenemos todo configurado. Simplemente es seguir instrucciones, seguir instrucciones. Así que Sonet está perfecto para esto.

[00:25:35] Joaco Malig: Bien.

[00:25:38] Carlos Dominguez: Ok, obviamente ya está instalada en este caso, porque ya lo había ejecutado yo cuando lo creé, ¿no? Por eso me está diciendo eso.

[00:25:46] Joaco Malig: claro a nivel a nivel global. Perfecto. Entonces, para aclarar la consulta de Pablo que dice: quiere entender la diferencia entre instalarlo en el proyecto a nivel a nivel de usuario o a nivel proyecto. Y es que estas estas skills básicamente son superpoderes o, en palabras simples instrucciones específicas para que la gente de gloucode pueda ejecutar tal procedimiento y logre ciertos resultados específicos. Esos son las Skills, y esas que son instrucciones o Proms, literalmente. De hecho, Carlos. Y se puede abrir alguna para poder mostrarnos esos archivos punto Md. Y que vamos a ver, son literalmente archivos de texto que arriba traen este este encabezado que le indica a la gente de qué trata esta Skill y cuándo ejecutarla? Bueno, esas Skills se pueden instalar en un proyecto específico, si es que nosotros vamos lo que hablaba recién Carlos. De Vamos a querer utilizar esto de Neo, 8 N para contadas veces. Bueno, lo podemos manejar a nivel local en este proyecto. Pero en cambio, tú puedes tener Skills que descargaste quizás de la comunidad que descargaste de Github o de cualquier parte incluso creadas por ti y que las quieras tener presentes a nivel global en todos los proyectos. A eso nos referíamos con instalarlo a nivel usuario, que es cuando en la en el directorio aparece esa esa colita de chancho. No que indica que es. Está en la carpeta de Cloud, pero a nivel usuario, por lo tanto, va a estar presente en todas las sesiones cuando inicias en cualquier proyecto cierto, la sesión de Cloud.

[00:27:31] Carlos Dominguez: Y habiendo dicho esto, quiero aclarar porque, por ejemplo, he visto que ha surgido esta duda en lo que hemos platicado en cuanto a recomendación y buenas prácticas. cosas que no recomiendo hacer, por ejemplo, las más de 500 Skills, que tenemos en imperio digital. Lo peor que podrían hacer es descargar las 500, instalarlas a nivel usuario. ¿por qué? Porque son Skills, que probablemente algunas usen muy poco tan Skills, muy de nicho de muy de contexto, depende del proyecto. Y si se acuerdan de las acciones que hemos tenido de Bitcoin. Si ustedes cargan esas 500 o más 500 Steel de nivel usuario. Cada proyecto que ustedes trabajen en Cloud Code va a tener esas 500 Skills cargadas como contexto, lo cual les va a matar su input de una manera brutal. Por eso hay que saber ahora sí que elegir sus batallas. ¿qué? Skills: Sí, me conviene utilizar a nivel usuario. Y qué Skills mejor dejo a nivel proyecto.

[00:28:29] Joaco Malig: Yo creo que las Skills son pueden ser dinámicas. Uno puede ir mejorando las Skills, sobre todo si son creadas por ti o las descargaste, digamos, y no estas, conforme con el resultado de el agente, al aplicar ese Skill: Bueno, lo puedes ir optimizando y tenerla para ciertos proyectos. Entonces. no sé si seguimos tenemos trabajando a la gente o.

[00:28:54] Carlos Dominguez: Vamos a seguir si quieres que estemos trabajando en algo, Si nos enfocamos en las preguntas. Bueno, este es un Script, como se ve siempre empezar con en description y después ya instrucciones generales. Aquí nos está diciendo que tenemos estas 6 documentos o marcas, perdón, 5 documentos, marcas de referencia que ahora, si que va a referenciar este Skill. que se puede apoyar con esto y algo nada más con un pequeño Tip. Y esto muchas veces marcan. Como hemos hablado. No es fácil de leer para el usuario. Es un archivo, que es fácil lectura para los agentes. Sin embargo, tanto en visual studio code como en anti gravity. Si ustedes aprietan control Chive les va a dar, como que la versión leíble bonita que ustedes van a poder leer, y es mucho más fácil leer y a poner todo lo que es el formato aplicado, en lugar de verlo así de esta forma como control. Shif V Lo ven ya de una forma un poquito más bonita y más fácil de digerir.

[00:29:57] Joaco Malig: De larga o de corta.

[00:29:59] Carlos Dominguez: B de Vaca.

[00:30:02] Joaco Malig: De debates porque está bueno, no es.

[00:30:05] Carlos Dominguez: Ser médico.

[00:30:07] Joaco Malig: Muy bien.

[00:30:08] Carlos Dominguez: Entonces, ¿qué tenemos que hacer? Por último, si seguimos las instrucciones de Ritmi, tenemos que hacer las configuraciones del Msp y al estudiando cómo sería un Msp, el Msp punto example que esto tal cual no es un Msp, sino yo le estoy diciendo qué es lo que tienen que poner ustedes y cómo se conecta, ¿verdad? Aquí tenemos el de N. Ocho N. Tenemos el de Playright, y tenemos el de Cooly Fire. Entonces tenemos dedos. O ejecutamos este comando Cp de copiar copias este Msp. Ya hice un example a un M. C, J. O si no nos queremos meter en esto, de estar ejecutando comandos. simplemente le podemos ir a cloud code. agarra el archivo de Msp Json example y crea una copia para configurar el punto. Msp Json Y ayúdame a configurarlo. Muchas veces aquí cuando dicto me toca corregir. No sé por qué me sigue poniendo la S.

[00:31:15] Joaco Malig: Me pasa igual. Ms: P, Siempre lo tira con S.

[00:31:19] Carlos Dominguez: Y por más que lo corrijo, no, no se lo aprendo. La mandamos a instrucción. Lo que nos va a hacer es agarrar esto. Crear una copia le va a quitar básicamente el example. Y ese archivo es el que va a entender Cloudpode, que se puede utilizar nos va a ayudar con la parte de la de la configuración. y vamos a poder hacer las conexiones. Recuerden que para usar la Skill. Y para usar Msp tenemos que cerrar y volver a abrir este este chat, digamos para que se reinicie y se levanten esos esos servicios. Me hizo que el Cloud está vacío. Sin datos reales, aún porque, como les decía, es es como un framework para que ustedes hagan eso, que necesitamos la url de noche. N A, p. I, D. New: Ocho. N Settings, Apic Api Key opcional de Kulify Url Masacs Token. tu país. En caso que ustedes quieran usar su país para guardar algo en este caso, y los los Works que yo les enseñe demo guardan información en su país. El chrome profile para playrite el perfil que tienes guardado y el Youtube Path y lo necesitas, este caso de Youtube Path: ¿Por qué? Porque nosotros, al levantar un microservicio con Kooly Fire, tenemos que crear primero un repositorio en Gitbook, y lo cual necesitamos sincronizar para levantar ese servicio. Entonces, dice, ¿qué edad espera los datos para configurar cuáles son los envíos que quieres activar? Le voy a decir, por ahorita solamente en 8 m publifa y Playgraight, y me va a ayudar con toda esa configuración. Dice Perfecto. Dame los 3 valores. Url Apic Url Token y perfil de chrome que tienes. Ejecuta esto para poder ver el perfil. Esto, que es lo que va a ser. Ejecutamos este comando en consola o en terminal. y nos va a abrir una sesión o nos va a abrir una ventana de chrome y tenemos que verificar que la que nos abra tea, en la que tenemos en 8 n iniciado en este caso. Yo ya sé que es el default, así que le puedo decir sin ningún problema, pero vamos a trabajar en estas 2 Ahora, ojo como recomendación, Yo siempre les dicho: no peguen Apic Kiss ni peguen nada de eso directamente aquí en el chat. Así que vamos a decirle a Claudio. mejor, créame, un archivo punto en punto local, y ahí te pego los U. R Ls. Y Api Is, Y te confirmo, mi Trump es el default. Mientras hacemos esto, vámonos a nuestro n ochon settings en 8 Enea Pi Pretty Api. y luego es que expira 7 días. De todas formas, la voy a rotar ahorita y le voy a Dar Save y copio toda esta a p. I y dice: perfecto, creíble, archivo punto t punto local, n n ochon Aromation Keid con ese formato y pega tus valores o que.

[00:34:37] Joaco Malig: Le pregunta porque es muy cierto. Muchas veces la gente de ella te pide que le arrojes en el chat, los tokens, las estas credenciales que, por supuesto no hay que hacer. Hemos Y cuando le pedimos este documento, este archivo en punto local, que es para las variables de entorno, donde 1 manualmente va a esa a ese archivo a pegar las credenciales. Tengo una consulta muy mínima, pero desde el chat 1 puede pedirle que te entregue la Url, el directorio de ese archivo, porque hay muchas veces que me ha pasado. Le pido, digamos que me cree 1 de estos documentos tipo plantilla para poder pegar dentro todas las credenciales y me cuesta encontrarlo dentro de los repositorios, cuando son proyectos muy grandes. Hay una posibilidad de como que exista una especie de hipervínculo y que me permita abrir rápidamente esas carpetas o ese archivo.

[00:35:46] Carlos Dominguez: Sí hay, pero está raro que te pase eso. Porque el E. M siempre va en la raíz. Entonces tienes un archivo. El E M siempre tiene que estar aquí en la en la raíz. Entonces. Y al tener este engrane, en teoría, debe ser muy fácil de poder localizar.

[00:36:02] Joaco Malig: En realidad.

[00:36:02] Carlos Dominguez: Okay. Si te fijas esto que está como en azulito, es un hipervínculo, yo le puedo dar clic y me manda directo para allá.

[00:36:12] Joaco Malig: Sí exacto. La pregunta es más bien, con con subcarpetas podemos tener algo parecido como una especie de hipervínculo que me abra dentro del explorer rápidamente dónde está esa carpeta de la que me me menciona ciertas veces.

[00:36:29] Carlos Dominguez: Pero no aquí, sino tal cual en tu explorador de archivos de tu Windows, por ejemplo.

[00:36:33] Joaco Malig: Por ejemplo.

[00:36:35] Carlos Dominguez: Hasta donde yo sé, no, O sea, tú le puedes pedir que te lo abra él, pero no que te dé ese hasta te pueda dar la ruta. Pues sí, le puedes ir. Dame la ruta de este archivo y tú lo abres explorador de Windows y Pegas la ruta y te va a mandar directamente para para allá.

[00:36:52] Joaco Malig: Vale. Entiendo. Entiendo de la.

[00:36:55] Carlos Dominguez: Entonces ya nos hizo eso la Url que tenemos que darle, pues. como todos saben, la Url de nuestro en 8 N es tal cual la copiamos aquí. Lo que tengamos aquí ya está en este caso. Es punto. App: Pero si fuera punto com, punto, com, etcétera, La url que tenemos desde el Http S completo para Coolify. Lo mismo nos está viendo la U, R. L. Es acá y nos está pidiendo el Cooly fight access token que ese nos vamos en la parte de aquí. Si Tokens Appy tokens esta. Le vamos a darle que expire igual en 7 días. Pero el agua acaba ahorita quitando. Para ponerle, demo. necesitan para poder crear y levantar todos los microservicios que sea a nivel de root. Básicamente le están dando acceso completo a su administrador de docker, lo cual quiere decir que va a poder eliminar servicios, crear servicios, levantar servicios Ridiployd de servicios, crear conexiones, etcétera, entonces va a tener full acceso a a todo tu con tu administrador de dockers, entonces nada más para que lo tengan en cuenta. Vamos a crearlo. Vamos a darle copiar. Y me dice que lo copie bien porque va a desaparecer. Me regreso para acá y lo pego. Voy a guardar este archivo Y recuerden lo que les dije. Hay que cerrar esta conversación, regresar para acá volverla a abrir para que recargue el Msp y el Skil Y lo pusieron listo. Haz una prueba de conexión a en 8. N. Y Y ahora sí, mientras ejecuta esto, no sé si tengamos alguna duda.

[00:38:46] Joaco Malig: Sí tenemos varias. Vamos. Bueno, tenemos la última. Es de dean pregunta. ¿qué es Cooly Five? No estoy familiarizado. Es: Bueno, lo decíamos al inicio. ¿cierto? Es una interfaz que nos permite poder visualizar los diferentes Y como instalaciones, se podría decir que 1 puede tener dentro de un B, P, S.

[00:39:15] Carlos Dominguez: Correcto. Es como un emisor de 12 y lo hemos hablado a lo largo de varios cursos que tenemos de cómo cuando instalamos el 8 N en Easy Panel, cuando levantamos Evolution Apic, también hay hay varios tutoriales sobre eso. Charlgoot, que también hemos levantado inclusive en lo que es núcleo. Yo les dejé un skill para poder hacer un diployd de sus web apps directamente a su P. P. S, o donde lo tenga, con Docker, ya sea Duployd y Sypanel o el mismo Willy fallo 2 ver, de manera natural. digamos, un organizador de contenedores y contenedores donde tienes un servicio que está contenido, como dice el nombre aislado de los demás, con sus configuraciones y sus recursos.

[00:40:05] Joaco Malig: Bien, tenemos otra pregunta. Tiene que ver con a ver si es que se podría copiar este proyecto. Me imagino que se refería a el repositorio, una pregunta de glenda. si es que no tiene anti gravity, imagino que la pregunta está entonces relacionada con Cloud code desde la aplicación de Cloudcode.

[00:40:35] Carlos Dominguez: Correcto. Lo hemos platicado en varias sesiones de Bingcoding. Hay varias formas de usar cloud code. Una es como extensión dentro de Antiglavity visual, Studio code que exactamente lo mismo. La otra es utilizando directamente de manera nativa en Cloud Code Ly, que es decir, desde consola. Y la otra que hemos platicado es utilizando la aplicación de clouddestop, que es como el clas code 2 0, Digamos que hace poquito sacaron en todas esas variantes. Funciona exactamente de la misma manera. Lo único que cambia es la interfaz que nosotros estamos viendo. Pero lo que está de fondo, lo que está detrás es lo mismo.

[00:41:10] Joaco Malig: Pregunta de Din, ¿Podemos pedirle a cloud que simplemente instale todo esto todo el Workflow a nivel usuario, pasándole el punto Zip y no clonando. El repositorio.

[00:41:24] Carlos Dominguez: Pues al final ustedes tendrán que irse al repositorio descargarlo Pat, clonarlo y eso y convertirlo en un punto Cip. Entonces, para poder tener ese punto siempre computadora, necesitan clonar el repositorio en un principio.

[00:41:38] Joaco Malig: Yo creo que se refería al punto Zip, que 1 encuentra en Github, que 1 puede descargar.

[00:41:45] Carlos Dominguez: Okay. Si descargas directamente desde Gitcob, el punto Zip. tendrías que pedirle a Cloud Code. O sea, abres, Le tienes que ir como lee el ritmi y ejecuta los pasos necesarios para instalar y dejar configurado todo esto. Y te va a hacer varias preguntas. ¿qué quieres conectar el Msp? Dan tus credenciales? Todo lo que me está diciendo.

[00:42:07] Joaco Malig: Perfecto pregunta aparte, viene activo el chat Hoy día me encanta. Dorian. Pregunta. El Memory punto M de es mejor a nivel usuario o a nivel proyecto para que se retroalimente en loop.

[00:42:21] Carlos Dominguez: Los 2, así como tienes un cloud Md: a nivel usuario, a nivel proyecto, también tienes un memory Md a nivel usuario y a nivel proyecto. ¿por qué? Porque hay cosas que no quieres a nivel usuario, que recuerde todo. Porque si no la memoria. Recuerden que tiene que ser selectiva. Si le metes demasiada información, el mismo agente va a empezar a alucinar, porque puede ser que haya memoria que choque o que no entienda cómo cómo funciona ahora, a nivel usuario, qué es lo mejor utilizar? El segundo cerebro de obsidian, como hemos platicado. Ya tenemos vídeos en la comunidad para que tenga esos enlaces sus wikis y se acuerde de todo y y vaya actualizando su memoria y vaya auto corrigiendo y vaya teniendo contexto de todo lo que está pasando.

[00:43:03] Joaco Malig: Tenemos una última pregunta de Glenda. Desde Viscode se pega el repositorio en la terminal. Fue lo que hice y no lo generó. Confirman al cliente aquí comando ejecutaste y que terminal estás corriendo porque recordar, existen diferentes terminales. Una para Mac Windows tiene un par, si no me equivoco, que tenemos.

[00:43:28] Glenda: Que te aparece en B, S, C, O: Pero bueno, S, supongo que la otra opción de que comentamos es en Github, descargar el Zip, y de ahí pasarlo a a la carpeta en el finder del proyecto.

[00:43:49] Carlos Dominguez: Sí. Recuerden, para que funcione lo que mencionamos en un principio, ya tienen que tener Youtube conectado y configurado en su computadora. Y en este caso me hizo el estudio Coach, porque si no lo tienes, entonces una no va a saber la terminal que es el Comando Git, no tienes ya Github instalado y configurado el comando.

[00:44:07] Glenda: Y como.

[00:44:08] Carlos Dominguez: No existe en ese comando o no lo reconoce.

[00:44:11] Glenda: Como una extensión te refieres no Carlos en en en B. S. Coad.

[00:44:17] Carlos Dominguez: No.

[00:44:18] Glenda: Simplemente que yo la haya trabajado ya con ello.

[00:44:21] Carlos Dominguez: Exactamente. Se te instala aquí. Drup Se le y eso lo vimos en el curso de anti Gravity. Te Recomiendo que veas el curso para no no explicar ahorita cómo lo lo configuramos. Pero ahí enseñamos cómo conectar Youtube con anti gravity, que es lo mismo que hizo el estudio code para poder hacer todos estos comandos de Git Klown, porque al final, ya cuando estás trabajando en el día a día y quieras mantener todo esto actualizado. Lo que hemos visto en las otras sesiones de bytecoding es hacer lo que es eso que se llama Git Push y Git Comic, que es como mandar a tu remote a tu gift. Los cambios que que tienes para mantenerlo actualizado. Y ahí inicias tener también Youtube, conectado para poder hacer todo eso.

[00:44:58] Glenda: Okay. Vale. Y Co: ¿Cómo me dices que puedo verlo? Vuélvemelo.

[00:45:02] Joaco Malig: Te lo estoy buscando. Te lo dejo en el chat enseguida.

[00:45:05] Glenda: Genial. Gracias.

[00:45:07] Carlos Dominguez: Muy bien, voy a ejecutar. Mientras este comando en lo que seguimos jugando preguntas, Como pueden ver ya, la conexión es exitosa. Me pidió que reinicio. Una vez más. tengo mi carpeta de Word Plus que esto es parte de la estructura que le estoy dejando en ese repuesto de Gitbook. Tenemos Starters y está, pero al final está vacío. No, yo lo que le estoy pidiendo. Es conéctate a mi en 8 en el lista. Todos los Wordpress que tengo y guarda cada 1 como un archivo Json en la carpeta work flow. Esto que nos sirve como para que tenga ese contexto Cuando yo le pida algo, ya sepa cómo están mis workflos, ¿Cómo están mis Jasons: ¿Cómo trabajo, qué nodos utilizo, etcétera. Así que voy a mandar el comando. Y si todo se ejecutó bien. Y si todo se configuró bien. Tendría que ya hacer la conexión a mi en 8 N y descargar y traerme todos los Warfrase que yo tengo. Así que nos N 8 N o la conexión entre Cloudloud y en 8 N no solo sirve para yo ir a hacer. Worldflows. También me puedo traer World. Puedo ver las credenciales. Puedo hacer ese the booging que se necesite. Y como podemos ver aquí se empiezan a generar esos archivos que me está trayendo en la carpeta Worldcross como le pedí. Y al final esto es el jason completo del Flus. Y aquí mismo. Ok, 6 works guardados en worlflos. Y aquí yo tengo todo. Así que yo le puedo decir, ve y lee este Warflow entiende y trabaja sobre sobre esto.

[00:46:37] Joaco Malig: Amigo Confírmame. Estamos. Jo: Estamos corriendo. Sonic: ¿cierto?

[00:46:41] Carlos Dominguez: Sí, todo lo estamos haciendo con con sonic.

[00:46:48] Joaco Malig: Perfecto.

[00:46:52] Carlos Dominguez: Alguien tiene alguna idea de algún work flow que que quiera realizar para que se lo pidamos a la a la gente tengan en cuenta que algo muy importante, y lo menciono en el ritmo del archivo. La idea de utilizar Cloud Code pon con esto es generar World Flows determinísticos. ¿qué quiere decir World Flows con una lógica muy cerrada. Y pasa esto haz Esto haz Esto sexto entra un loop regresa haz otra vez. Mi recomendación es no utilizar esta metodología para generar World Plus, no determinístico qué quiere decir World Plus que tengamos la gente día que tenga que hacer evaluaciones, interpretaciones. Siento que para eso Cloud coude o los el M. C, P. Y sobre todo, los skills que tenemos tal vez no son las suficientemente buenos como para que vaya y te agregue un nodo de de aging te haga la configuración, te conecte el modelo, te conecte, los tools, todavía no llega a ese a ese nivel, o por lo menos todas las pruebas que yo he hecho cuando tienes que utilizar sobre todo nodos de la comunidad nodos, muy específico o ciertas partes de ella. Agents tal vez se queda muy corto. Es como para cosas muy específicas y muy determinista.

[00:48:13] Joaco Malig: A mí se me ocurre que podríamos coger alguna de las automatizaciones en Make que hay en la Co, en el classroom que no use inteligencia artificial, sea de hermínístico y que podamos traducirlo hacia en ochoena usando este sistema. ¿qué opinas.

[00:48:30] Carlos Dominguez: Muy bien. Me parece muy bien. Déjame buscar una rápido en otra pantalla. A continuación, Smake, automatizaciones tiene que ser algo tampoco que nos requiera crear tantas plataformas, cuentas y.

[00:48:47] Joaco Malig: Sí, Tú te cuento Igual. Dorian Igual, dice.

[00:48:54] Carlos Dominguez: Parece el de.

[00:48:54] Joaco Malig: Para una agencia a día. ¿cómo lo usaría? Cuéntanos Dorian? Si tienes algún algún caso de uso específico como para.

[00:49:03] Carlos Dominguez: Porque está muy.

[00:49:04] Joaco Malig: De y.

[00:49:05] Carlos Dominguez: Igual.

[00:49:06] Joaco Malig: Sí, porque precisamente queremos que no tenga inteligencia artificial, sea más bien determinístico, mucha lógica. Mientras tenemos una pregunta de dardo ah de einar Mochi, cómo está amigo Hoy Hablaban de una automatización para creativos. Sí, es el que mostramos al inicio, pero eso va a quedar de regalo. Me parece, no amigo?

[00:49:29] Carlos Dominguez: No. Eso que enseñe de automación de creativos es para enseñarles lo que se puede llegar a generar. Con esto.

[00:49:35] Joaco Malig: Ya ya.

[00:49:36] Carlos Dominguez: Que es muy determinista, pero no eso no se los puedo regalar porque le cobré bastante al cliente. Por eso.

[00:49:44] Joaco Malig: Sí, está bien, está bien, Está bien lo que se.

[00:49:46] Carlos Dominguez: A entonces.

[00:49:47] Joaco Malig: Es de.

[00:49:47] Carlos Dominguez: Cargue el.

[00:49:48] Joaco Malig: Es repositorio maravilloso.

[00:49:50] Carlos Dominguez: Ese reposo a la calle. Entonces me voy a ir aquí a andemos de noche a un imperio. Y dentro de aquí, lo a.

[00:50:01] Joaco Malig: Hay una propuesta. Tenemos algo? ¿cómo ayudar a algún profesional? Como psicólogo médico. y siguen muy amplio amigos, vamos con algo más.

[00:50:11] Carlos Dominguez: Algo más específico de terminístico. Vamos a dar el ejemplo de Make también, porque si lo logramos hacer funcionar, creo que todas las autonomaciones que existen, que encuentren en Make pueden ustedes convertirlas. Entonces le voy a decir.

[00:50:23] Joaco Malig: Sí.

[00:50:24] Carlos Dominguez: Ok, Estoy haciendo una prueba en vivo. Quiero que revises este archivo. Ese es un Json, que fue creado en make revísalo, analízalo, y ve cómo podemos recrear esto directamente en N 8 N. Y lo que voy a hacer es el de Ebooks personalizados.

[00:50:48] Joaco Malig: Bueno, pero igualitos a.

[00:50:51] Carlos Dominguez: Tocado en México. Entonces voy a referenciar el archivo que se llama crear. De hecho, tú lo hici tú lo usaste en una de tus sesiones en vivo. No.

[00:51:01] Joaco Malig: Sí, Sí, sí, sí. Igual Usa inteligencia artificial para la creación de cada capítulo. Si no.

[00:51:07] Carlos Dominguez: Pero bueno, no importa porque podemos utilizar ahí. Open Router y mandamos a llamar un modelo, Lo que yo les les comentaba que no, no utilicemos porque no es de terminístico, o sea, para aclarar. Sí, podemos utilizar. Y, de hecho, yo aquí tengo bastante i a tal cual. Por ejemplo, aquí a aquí estoy mandando llamar Open Router. Estoy mandando a llamar un modelo Gpt, 4 Uno, 1 000. Esto puede ser lo que yo les comentaba, que no es muy bueno todavía. Este flujo es para utilizar tal cual vas a poner un tríger chet el que sea.

[00:51:44] Joaco Malig: El nodo de agente no.

[00:51:46] Carlos Dominguez: Ella. Agend con los Chat Model, con los Memory, con.

[00:51:49] Joaco Malig: Eso es.

[00:51:49] Carlos Dominguez: Esta parte se rompe también. No es porque requiere mucha configuración manual de poner proms conectar tools fronteo. Entonces yo le sugiero que esto se asistan más como que quiero hacer esto. Ayúdame con el fronteo, las tools todo, no tanto que aquí se invierte. Lo que estamos haciendo. Ahorita es que ustedes son orquestadores y Cloudbag ejecutar todo lo que yo les sugiero es cuando vayan a trabajar con módulos o con nodos, como Age en conectar chat, models, tools, etcétera. Ustedes sean los orquestadores y para los los que ejecuten y que Clow sea el que haga la planeación. Vamos a ver qué nos dice, dice, Ok, análisis, el flujo de Make en 8 años. ¿qué hace este Worklore Trigger: ¿Alguien llene un Google. Phone genera el esquema índice de libro personalizado guarda el esquema y te da capítulo por capítulo recupera. El esquema genera el contenido de cada capítulo, acumula. El texto completo en Margrand convierte Mcdonald Html y genera el Pdf final. mapeado de medianoche. N Google Sheet Streager, y noche no tiene un nativo de Forms, se lee la hoja de respuesta Open a G. P. Treat Completion Set note y todo lo que tenemos que hacer arquitectura recomendada ventajas. Lo construimos de saber, tienes credencial, tenía 8. N, Entonces yo lo vuelvo a contestar. ¿no? Pero tengo open router úsalo. Cuántos capítulos genera en este caso 5 para la demo. Pdf: Co: prefieres otra opción para el P. D, F: Creo que no tengo aquí. P: D, F, Co: Pero tengo una cuenta, y lo puedo generar muy fácilmente. Vamos a decirle. P, D, F, Co: Está bien Y y se envía por mail. Y aquí otra cosa que tengo. Tú tienes acceso a mi Google vía cli. Así que aprovecha para generar el Google Sheet que necesites mete un poco de información Domi para hacer las pruebas. ¿Tenemos alguna otra pregunta en la que ejecutamos todo esto.

[00:54:10] Joaco Malig: Sí, estoy respondiendo a algunas. David Castillo. Preguntaba sobre el work float de Carlos, la famosa forja, quien no la estamos utilizando hoy día no es parte de la temática de hoy, pero ahí dejamos en el chat la url getforja, com imperio para que puedan acceder a ese work float. Y es en ese work flow. Cuando desarrollamos aplicaciones, ¿cierto? Está pensada para el desarrollo de aplicaciones web o móviles es que usamos el comando de avivar en el cuando trabajamos directamente con Cloud Code, entonces y tenemos un repositorio, ya armado que Cloud ha trabajado anteriormente. El comando que recomendamos para iniciar la sesión es init de inicializar por si acaso.

[00:55:02] Carlos Dominguez: Y es aquí. Por ejemplo, me dice que Me Token ya expiró el que el que utilice con el con el cli y me dice que mejor lo va a hacer vía Playgrate, pero no quiero que lo haga vía Playgrate. Así que ahorita. Yo lo voy a lo voy a corregir. Vamos a ver que tanto ha hecho de guardar código. me está pidiendo que haga aquí un lado.

[00:55:35] Joaco Malig: Y.

[00:55:41] Carlos Dominguez: Ajá.

[00:55:42] Joaco Malig: Sí tenemos una pregunta de si es que hay alguna forma de combinar la forja. Este sistema que hemos utilizado en las últimas sesiones de bycouding, estas sesiones de día miércoles. Si se puede combinar con lo que estamos viendo hoy día de en 8 N. Y ¿Y hay alguna? ¿existe algún punto donde puedan actuar de manera funcional? Pregunta Dean Ayala.

[00:56:14] Carlos Dominguez: Lo que se me ocurre, que yo lo lo he hecho, tal cual es crear un Front para en 8. N, ¿Qué quiere decir que muchas de las aplicaciones o de las cosas que hacemos con 8 N no son tan fáciles de vender o de entregar otra visual, Porque, por ejemplo, si tenemos un trigger que sea un Spreship o que suba en un archivo en Google, Drive te vuelve un poco. No es tan amigable para la persona como que ve y sube la Google Drive, o no pueden ver como que el proceso entonces que suelo hacer yo generar como un dashboar, un frondo donde la persona puede iniciar sesión arrastra los archivos, los archivos se suban a Google, a Google Drive o ponga una captura de información, y eso se guarda en el chips y el que el resultado te lo muestre de vuelta en.

[00:57:06] Joaco Malig: Buena idea.

[00:57:07] Carlos Dominguez: En esa web App o en ese o en ese.

[00:57:09] Joaco Malig: El backend lo manejas en N 8. N y el Front lo haces con la forja, básicamente no.

[00:57:15] Carlos Dominguez: Exactamente eso. Es como con una forma en la que se pueden complementar bien. Google Cloud. S. D. K, que es lo que me permite, cómo se llama que tenga acceso a a mi, a mi correo, a mi Google, Chips y todo.

[00:57:38] Joaco Malig: Con respecto a la pregunta de Javier Ángeles, Mar preguntaba si es que tenemos algún caso de uso como para poder ayudar a algún profesional. Como psicólogo o médico, fíjate que este este Warflow, que estamos recreando hacia N 8. N, Voy a dejar el enlace. o si tú lo tienes a mano. Carlos del del Template o del de la plantilla Make esta interesante porque lo que hace es a partir de las respuestas que una persona.

[00:58:11] Carlos Dominguez: Ahí está.

[00:58:11] Joaco Malig: Entregan un formulario. El flujo. Lo que hace es crear toda una documentación que es en este caso un ebook y y la crea una documentación muy personalizada en base a las respuestas del formulario. Entonces, si lo llevamos al caso de uso de un y por de un terapeuta, por ejemplo. y no me equivoco, creo que Benja lo utilizó en ese sentido. Era un nutricionista que hacía ciertas preguntas en un formulario de acuerdo a el gasto calórico, condiciones digamos. físicas, y qué tipo de entrenamiento realiza tal persona y el nutricionista. Entonces, automáticamente le enviaba un reporte muy personalizado a la persona que completaba el formulario. Eso lo habíamos creado en Make hace como año y medio atrás. y ahora se viene en formato n 8 N. Y estamos básicamente haciendo la reconversión no de make eing ochone a través de Cloud Code. Ahora estamos peleando, eso sí, con algunas algunas cuentas que necesitamos tener listas. Es normal para que el flujo pueda correr completamente.

[00:59:41] Carlos Dominguez: Ahora ya me generó esto, y esto lo hizo completamente de manera autónoma, como podemos hacer crear Books personalizados. Demo me puse la documentación. Aquí me puso lo que tengo que tener en cuenta. Acá. Vemos cómo se ve bien, salvo. Una cosa que esto. Si se fijan algo que se pueden dar cuenta cuando vean esta como curva que está conectada de aquí y no es una línea recta y tiene ese color. Quiere decir que este no lo está dando error, que esta conexión no existe. Okay.

[01:00:08] Joaco Malig: Y lo.

[01:00:09] Carlos Dominguez: Probablemente en base a la documentación. ¿cuál imagino? Perdón.

[01:00:14] Joaco Malig: La imagen de ese mismo nodo que está rota también.

[01:00:17] Carlos Dominguez: Ah, correcto. Eso que te sale aquí es que no hay nada. Esto suele pasar mucho en algún tipo de nodos. ¿por qué? Porque la documentación, lo que hace vía M. C. P. Cloud: es más, a los Skills que hay algunas cosas están actualizadas otra vez. Yo me he dado cuenta que referencia a la documentación vieja, no han hecho la actualización correcta desde que pasamos de la versión 1 X a que pasamos a la versión 2 X, entonces hay algunas cosas rotas, pero la ventaja de tener playrite es que yo le puedo decir esto. Por ejemplo, dice que creó el Worldflow, el World pre perdón. Y me dice que el Gouge le agregaría en 8. M. Entonces yo le puedo decir. sabes que estoy revisando el Worldflow y todo se ve bien salvo El primer nodo. No es correcto. No agregaste el nodo correcto para un trigger de Google Sheets. Necesito que te conectes vía playgrate lo revises y hagas una prueba para asegurarte que tenemos el nodo trigger correcto. pues vamos a mandar ese comando y ahorita. Me debería de abrir tal cual. El navegador está perfecto y me está pidiendo esa sesión, lo cual no está bien porque no está bien configurado esto. Entonces, ¿qué voy a hacer. Recuerde lo que Habl, Lo que hablamos para no seguir quemando ese contexto. Skate Skate me regreso y me voy a regresar a este comando entonces.

[01:01:44] Joaco Malig: Detenerme acá que este es un dato muy interesante que nos compartiste Carlos. Y es que cuando equivocamos con algún paso en el en la conversación con el agente de I A, y queremos rectificar información en este caso. Carlos le va a pedir que abra el explorador de Chrome en una sesión diferente para que esté cargadas las credenciales de neutrón. Entonces. ¿qué sucede que en vez de continuar con un siguiente mensaje y decirle: Hey, para para quiero que hagas otra sesión. te equivocaste claro. Lo que hacemos es un tip que yo lo aprendí hace poquito, que me está funcionando muy bien para el ahorro de Tokens. Y es que se trata de devolverse el famoso rewandow.

[01:02:31] Carlos Dominguez: Rewind.

[01:02:34] Joaco Malig: Y con eso yo tú puedes elegir cuál de los.

[01:02:38] Carlos Dominguez: Desde aquí o aprietas 2 veces. Skate es lo mismo. R. E. Whindi, te cuánto tiempo y qué es lo que pasa, te regrese a este punto. Te abro un nuevo chat. Te deja cargado el prompt que tú mandaste, y tú de aquí continuas si se vuelve a equivocar o te diste cuenta que no fuiste específico con las instrucciones Skate Skate Skate Skate lo un skate para la ejecución que está en curso. El segundo Skate te hable el rewind. y con eso le dices regrésate y te voy a volver a dar la instrucción porque ya me di cuenta que no. No quiere decir que esos toques no se consumieron, ya quemamos un poquito de tokens. Pero ¿qué quiere decir? Recuerden que lo que son los Input Tokens es compuesto, y yo mando un mensaje, 2, mensajes, 3 mensajes, 4 mensajes, 10 mensajes y del 10 al 20 fue ir y venir por errores. Cuando yo mando Otro siguiente mensaje va a ser un mensaje 21, pues cada vez que alcohol va y todos esos 10 mensajes de errores y los va a volver a mandar, los va a volver a mandar, los va a volver a mandar cada request a sus servidores, y eso va a ir aumentando mi token. Pero si hago un skate skate y rewind, y lo vuelvo a mandar ese mensaje, 11 que fue el error. ya no lo va a tomar en cuenta. Es como si fuera un mensaje completamente nuevo. Y cuando continúa la conversación no se va a seguir compilando todos esos mensajes de ir y venir que fui reparando errores. Voy a volver a mandar la instrucción en lo específico y no vuelve a funcionar. No importa. Me regreso otra vez con Rewan Rewine. Y hasta que. bueno con sket Skype para el r e wine, ya está que entiende. Recuerde que Playgrate hay de 2 modos: Playrite que tal cual abre un navegador que tú puedes ver, y puedes ver cómo interactuar. Y está el Playgrateheadless, que no abre un navegador que tú veas visualmente. Pero si lo está haciendo de fondo. Pero aquí me está dando error, porque estoy viendo que ya está en uso ese ese navegador. Pero no importa, debe ser suficientemente inteligente para abrir un segundo navegador con eso. Y siempre era de esas de estas sesiones usan el perfil temporal Msp, Chrome etc. No te chrome default, porque el Msp ahí es donde el proyecto solo carga. Al iniciar Cloud C. Está reiniciar Cloudcode desde la carpeta de noche de Normation Kid para que tome efecto. Cuando la haga, se traiga. La Msp arrancará con Josep Default. Ya tendrás tu opción derecho. Activa. Mientras tanto, puedo investigar el problema del trío directamente vía a P. I. Vamos a esperar a que haga la investigación vía A. P. I: cerramos. Abrimos y le pedimos que haga otra vez la detección vía. M, C, P, Esto porque no lo habíamos configurado la la vez pasada. Y no hicimos ese reinicio. Solo lo hicimos con el Msp de Cooly Fiyi en 8 in.

[01:05:45] Joaco Malig: Claro.

[01:05:46] Carlos Dominguez: Alguna otra pregunta, mientras.

[01:05:51] Joaco Malig: Yo tengo una y profundicemos en lo de Playrite, porque para mí se ha transformado en 1 de los de la herramienta fundamental a la hora de construir con Cloud Code para que le demos ojos. Y manos estas son palabras tuyas Carlos. a el agente de inteligencia artificial. Básicamente, playrite le permite, como hemos visto, crear cierto, o sea, abrir una sesión en Chrome. Y es muy interesante el comentario que hiciste recién de que existen 2 variantes en Play Write. Está el Headless y está el normal. Digamos. headless es que abre la una sesión de Chrome, pero tú no estás viendo lo que está haciendo el agente. Mi.

[01:06:43] Carlos Dominguez: En el.

[01:06:43] Joaco Malig: Los recuerdos.

[01:06:44] Carlos Dominguez: Teoría, Palabras exactas. No abro una sesión de Chrome abre una sesión de chromium. Es como que la base que está detrás de Chrome.

[01:06:53] Joaco Malig: Entiendo, entiendo, es eso lo que usaría, por ejemplo, un agente de openlo.

[01:06:58] Carlos Dominguez: Exactamente.

[01:06:58] Joaco Malig: Se puede.

[01:06:59] Carlos Dominguez: La Headless.

[01:06:59] Joaco Malig: Sí. Y tú.

[01:07:01] Carlos Dominguez: Aquí es configurar un agente de openclock y te haga scrapeo de cierta página. Y no hay actores de apicfire o algún otro servicio ya específico para esa página, lo puedes ver a través de playgrate si lo tienes en tu V. P. S, por ejemplo, en un ubuntu. Ahí sería 100 por 100 Headless. Y lo tienes como es mi caso, en una mac mini corriendo, entonces puedo usar Headless, o puedo usar normal porque sí tiene la funcionalidad de abrir un navegador como.

[01:07:31] Joaco Malig: Okay. ¿quién fue el creador de esta de esta maravilla de playbrate. Me intriga mucho.

[01:07:39] Carlos Dominguez: Puf. No sé, vamos a a googlearlo.

[01:07:44] Joaco Malig: Las preguntas que se hago perdón, pero es que encuentro que es una genialidad poder permitirle a un agente inteligencia artificial que haga.

[01:07:54] Carlos Dominguez: Microsoft. Preeglar es una herramienta de código abierto, desarrollada y mantenida por Microsoft.

[01:08:04] Joaco Malig: Interesante y siempre.

[01:08:06] Carlos Dominguez: De San.

[01:08:06] Joaco Malig: Va a abrir Chrome o Chromium.

[01:08:11] Carlos Dominguez: No. Tú puedes configurarlo. Puede abrir. Chrome puede abrir Safari y Firefox Me me parece, en versión regular en Headless, según yo trabaja sobre Chromium. lo que nos dice parámetros corregidos, pero para validar visualmente necesitamos reiniciar y nos pide abrir desde N 8 n armation kit. Porque ahora ya abrir desde demo en 8 n imperio, nos está pidiendo abrir. Desde el 8 N Armation Kit vamos a hacer una prueba. Voy a cerrar esto. Voy a abrir de nuevo esta, no hice lo que me dijo, pero vamos a ver si puede. Y mientras hace esto, voy a refrescar para ver qué son los cambios que hizo vía a P. I sobre la conexión. Y como podemos ver, sigue sin funcionar. Este no es el nodo correcto. Yo me he dado cuenta que muchas veces llega a cometer, como que estos errores hay ciertos nodos que le cuestan mucho, mucho trabajo. Mira, aquí. Me está diciendo que para para cuestiones de tiempo Lo voy a ac iniciar sesión sí, porque tengo que reiniciar y abrir el otro directorio para que cargue el Msp, etcétera. Ya lo abrimos, y ya estoy. Vamos a aplicar lo mismo que dije Sketscape continuo intento de nuevo. Yo inicio sesión cuando

[01:10:08] Joaco Malig: 1 000 000 de.

[01:10:10] Carlos Dominguez: Saben lo que están haciendo. Ya lo veremos. Sería mucho más fácil si yo tal cual meto el nodo correcto. Y digo, mira, este es el nodo que tienes que utilizar. Se llama así. Ese es este estilo documéntalo para que en la la próxima que te lo pida, ya sepa lo que tienes que que hacer, lo documenta, lo hace. Y ya queda. Funcionaría la próxima vez que le pida que algo que tenga un tigre de Google, chips. Y ahora vas a ver, porque ya yo le dije, le enseñé cómo hacerlo.

[01:10:38] Joaco Malig: Totalmente igual. Nos estamos exigiendo, porque estamos acá haciendo una traducción de un template que tenemos antiguo, no en la comunidad de Meik solo como referencia. No sé si hay gente acá conectada, pero yo hice este este work float End Make en unas sesiones en vivo el año pasado. Debemos de habernos demorado 2 h fácil en esa sesión y vamos construyendo el módulo, digamos, el flujo módulo a módulo muy lento, y lo que acaba de pasar es. estoy impactado, Creó todo el flujo, a excepción de este primer nodo, que tiene que ver con la identificación de una nueva fila en una planilla, pero que, bueno, igual podría eventualmente reemplazarlo. De hecho, aparentemente, lo que está haciendo el El agente va a agregar un nuevo trigger, por lo que estamos viendo.

[01:11:38] Carlos Dominguez: Sí, como vemos, está lleno de la documentación. Va a buscar qué es lo que existe y él está manejando todo. Yo no estoy tocando nada. Podemos ver aquí de fondo corriendo playgrate. Y ya obviamente, honestamente, si yo lo hubiera hecho. o sea, si estuviera yo trabajando en esto, le hubiera dicho: mira, ese es el nodo. Por esto yo lo corrijo y dejo que él entienda y lo y lo documente ahorita. Por Por cuestiones de de esto estamos haciéndolo de esta de esta manera.

[01:12:13] Joaco Malig: Invitamos a que dejen las preguntas en el chat, si es que hay más preguntas de esto o relacionado a esto. Bienvenidos bienvenida a las preguntas mientras vemos la magia que está pasando aquí con Play Wright. Y yo te voy a decir que Max me mandó una canción a ver si la reconocen Ahí escuchaba esta canción, el último vídeo de Youtube. Carlos.

[01:12:47] Carlos Dominguez: No me suena.

[01:12:48] Joaco Malig: No les suena? Ah, bueno, vamos a. Vamos a a buscar los vídeos de Youtube. Los últimos vídeos han tenido varias canciones con perdón. Varias los últimos vídeos han tenido esta canción que está como presente y me la paso para que lo usemos en los intros. Así que.

[01:13:12] Carlos Dominguez: Déjame adivinar. Fue creada con ella.

[01:13:15] Joaco Malig: No, no. C: No sé. Puede ser como son estos muchachos de los cordero Alex Morales no podía estar toda la clase. ¿qué es lo que estamos haciendo? ¿de qué es el flujo? Estamos Estamos jugando con la integración que existe entre Cloud Code y N 8. N. Lo que hizo Carlos fue compartirnos un repositorio con varias Skills y varias digamos, cosas listas, para que podamos integrar Cloudcode con n ochon. Y en este momento estamos haciendo un desafío interesante En Voy a compartir en todo caso un mensajito en el chat para los recién llegados. Como digo, estamos trabajando en la vinculación de Cloud code en antigravity y con N 8 en a través de un repositorio creado para esta clase que pueden encontrar en la Url que les dejé en el chat. Y el desafío que estamos haciendo acá. Estamos tomando una una. un escenario, un flujo en Make, y lo estamos reconvirtiendo a n ochone usando este repositorio. Así que súper interesante y específicamente, que es lo que hace este este flujo, esta automatización con a partir de ciertas respuestas en un formulario genera ebooks personalizados, entonces está pensado, por ejemplo, con el caso de que se yo un nutricionista nutricionista. Bien, digo invita a que potenciales clientes contesten un formulario y les envía un un ebook personalizado en base a ciertas preguntas, por ejemplo. y Jorge adelante estas con la mano arriba, ¿cómo estás Jorge.

[01:15:14] Jorge Arrau: Sí. Hola. ¿qué tal oye? Mira Es que me confunde un poquito porque hace un tiempo, en algunos de estos vídeos de Benja compartió una un Github con unos Skills para manejar el N 8. N y yo bajé Esos ki que eran 7 Skills. Me acuerdo. los bajé y con eso trabajé. He desarrollado un montón de flujos con n 8 n desde Cloud sin problema. Entonces a mí me gustaría saber cuál sería la diferencia entre trabajar con esos 7 Skills y trabajar con este sistema, que claramente es más, es más profundo y probablemente tiene muchas más instrucciones que lo otro. Pero me gustaría entender cuál sería la diferencia para tenerlo más claro, porque estoy un poquito confundido con eso.

[01:16:14] Carlos Dominguez: Son los mismos. Skills que mencionamos en un inicio. Aquí están esos 77 Skills. ¿cuál es la diferencia que este es un repositorio que engloba esos Skills, la configuración del Mcp de en 8 N más la configuración de Kooly Fire por si quieren levantar el servicio de nechones de manera automática. Si no lo tienen levantar los microservicios. El Cloud Md básicamente es ya un proyecto con toda la estructura para trabajarlo con en 8 N desde desde 0.

[01:16:49] Jorge Arrau: Ya.

[01:16:50] Carlos Dominguez: Pero esos skills ya están incluidos aquí.

[01:16:54] Jorge Arrau: Perfecto.

[01:16:57] Joaco Malig: Y tenemos a Juan Sebastián Valencia. Pregunta: no me quedó claro. La solución al error del primer nodo. ¿cómo fue que se abordó es Playrite. ¿quién está solucionándolo?

[01:17:11] Carlos Dominguez: Sí, pero yo creo que es el que hizo todo. De hecho, vemos que ya lo hizo. Es igual si Cierro esto ya lo cambio y todo el que daba error y agregó el correcto. Y lo documentó y le puso el nombre, y todo nada más. Aquí hay un detalle que no había considerado. Obviamente, yo no tengo credenciales en esta cuenta, demo así que tocará creer las las credenciales. Ahorita. Voy a intentar hacerlo rápido para no tomar mucho mucho tiempo. Entonces.

[01:17:39] Joaco Malig: Y

[01:17:41] Carlos Dominguez: Aquí vas a tener un detalle. Puedo cerrar esto no importa. Ya no necesito que acceda. Voy a actualizar esto. Y aquí lo conecto rápido. Vamos. Acá 0, predential. algo que tienen que tomar en cuenta que su Callback u R. L. Tiene que ser igual que tienen aquí, porque a veces pasa que se lo están haciendo con Easypanel Tienen el u R. L, con su dominio, sí. Y aquí tienen otro que diga Easy, Panel, Host, etcétera. Y ustedes intenten hacer la autenticación. Desde aquí les va a dar error. Se los va a a rechazar nada más para que tengan eso en en cuenta. Entonces voy a intentar hacer la conexión bastante rápido y es. Tenemos vídeos al respecto de esto. Pero para poder hacer la prueba.

[01:18:32] Joaco Malig: Esta clase está genial. ¿saben dónde encontraré la grabación ahí en el chat. Estamos dejando todas estas grabaciones de las sesiones de los días miércoles. Están dentro del módulo anti gravi perdón, bytecoding y hay un desplegable donde aparecen las sesiones en vivo de Bychaling.

[01:18:56] Carlos Dominguez: Voy a intentar hacer esto rápido. Cogemos el.

[01:19:00] Joaco Malig: Álex morales, dice: ya está hecho el fork del repo. Gracias, buenísimo.

[01:19:05] Carlos Dominguez: Perfecto.

[01:19:06] Joaco Malig: Buenísimo. Y para quienes estén ya jugando con la forja está interesante lo que la idea que compartías Carlos de, por ejemplo, para esta misma aplicación que que perdón para este mismo flujo en N 8. N podemos crearle un front y vendérselo a algún terapeuta, por ejemplo, para que pueda manejar la creación de Ebooks personalizados en su nicho en el y poder gestionar ahí. El envío etcétera. Puede ser una.

[01:19:44] Carlos Dominguez: ¿correcto?

[01:19:44] Joaco Malig: Un camino interesante.

[01:19:50] Carlos Dominguez: Aquí. Estoy haciendo rápido porque esto ya lo hemos visto en varias ocasiones. Me gustaba Agregar esta retina equivale.

[01:20:00] Joaco Malig: Ahora no es necesario la forja para crear el Front, ¿cierto? La interfaz se la recomendamos. Obviamente. Es un producto que tiene Carlos a disposición que lo estamos dejando también en el chat, pero en todo caso. podemos utilizar también Cloud Design, por ejemplo, para hacer todo el front de una un flujo en en 8 n y conectarlo con este, con lo que queramos construir en nuestra instancia de Nochebuena. Está buenísimo. También.

[01:20:33] Carlos Dominguez: ¿correcto? Okay, ya hice la la conexión. Y esto es cuando sale una una fila. Así que si yo puedo tomar esto como ejemplo. y eso.

[01:21:01] Joaco Malig: ya viene con los proms de la creación de los capítulos. ¿cierto?

[01:21:07] Carlos Dominguez: No haberme puesto honestamente a ver que es lo que hizo. Ahorita. Vamos a revisar. Quiere ver que halle. Esto se llama Formi responsas One que en realidad no existe. No formulario, ahorita conectado, pero no me gustan mucho este nodo de este trier. Yo. Lo que suelo hacer, por lo general es no utilizar Google Jeets en primer lugar como para eso, uso el table. Pero si t tuviera que hacer esto, yo preferiría generar un script que dispare un werebook de noche. N: cada vez que se agregue un cómo se llama cada vez que se agregue un nuevo registro aquí, creo que sería much, pero.

[01:21:56] Joaco Malig: Claro.

[01:21:59] Carlos Dominguez: Pero es todo Petch Extevent.

[01:22:03] Joaco Malig: Ulises. Complementando la pregunta que había hecho Jorge sobre la diferencia de este repositorio y el anterior. entonces es recomendable, si ya tienes un proyecto y un agente comillas entrenado y no empezar desde 0 con este nuevo github. o sería más bien quizá mejor actualizarlo.

[01:22:26] Carlos Dominguez: Te tendría que ver qué es lo que ya tienes. Honestamente, yo lo descargaría en una carpeta y le diría a mi Cloud. Mira, tengo este proyecto que me pasaron analízalo, que es lo que ya tengo. ¿qué nos sirve, ¿Qué nos podemos traer? Y al final. la mejor forma de trabajar con los agentes y con los estilos que tú lo ajustes a tus necesidades. Tómalo como inspiración tómalo como referencia y la clave cátedra ajuste a la forma en la que tú trabajas a tus necesidades y y trabaja sobre sobre eso, O sea, qué a quédate con tu propia versión que a ti, te que a ti te sirva.

[01:23:01] Joaco Malig: Claro.

[01:23:02] Carlos Dominguez: No, no está llegando.

[01:23:03] Joaco Malig: Si no.

[01:23:03] Carlos Dominguez: Así que vamos a hacer una prueba muy rápido.

[01:23:07] Joaco Malig: Me parece también.

[01:23:08] Carlos Dominguez: Ya tengo esto.

[01:23:10] Joaco Malig: He sido compartía, es a la hora de trabajar con cloud code. Al menos esto es parte de mi flujo de trabajo, y me está funcionando muy bien, es tener abierta también una ventana de Cloudchat como medio copiloto. Entonces, y cuando tengas alguna pregunta de qué hacer. Por ejemplo, si actualizar esto, estas Skills, que tú ya tienes de neo 8 n con este repositorio que te compartimos de la comunidad, y tienes esa duda. Seguramente podrías hacer esa pregunta a la gente de Cloud Code, pero también podrías hacerla antes a el chat de Cloud y darle un darle contexto, y que por ahí puedas tener una conversación y no gastar tu ventana de contexto, ni el uso de cloud code en antigrávide o donde sea que lo esté utilizando. Me ha funcionado bien, al menos a mí poder tener siempre un copiloto de cloud para cada 1 de los proyectos que estoy desarrollando mediante bytecoding. Y si a eso, por ejemplo. lo llevas hacia crear los famosos proyectos. Si no me equivoco, a ver cómo se llaman proyectos dentro de la projects, la ventana de chat ¿cierto? Puedes tener crear un proyecto de él, literalmente lo que estás construyendo y varios chats, cosa que queden ahí en un mismo contexto esas esas conversaciones de copiloto que te acompañan a la hora de ir creando o construyendo junto a la gente de Cloud Code. Así que está? Bueno, al menos a mí, me ha ayudado a ahorrar una buena cantidad de tokens. ¿qué estáis haciendo Carlos? ¿qué estamos haciendo en este armando un script para enviar.

[01:25:09] Carlos Dominguez: Estoy armando un skate para quitarnos el trigger de de este que digo que no me gusta a mí, pero esos los triggers no me gustan. Entonces te pueden dar consumit head con spreciar select event. Aquí nos va guiando. Todo es un frontsumi o on Change chinos, Sformes. Vamos a darle Save. Y básicamente, lo que debería de hacer. Y ahorita hacemos. Una prueba es que cuando yo copie, pegué o haré una fila, se dispare hacia mi Webfort.

[01:25:45] Joaco Malig: Y sería un script, Un script. Es un algoritmo, Es una, es, está en lenguaje de programación y es muy lógico cuando le le pides que te bueno, Carlos lo está haciendo ahí con la illa, pero un script.

[01:26:03] Carlos Dominguez: Básicamente es una función que ejecutamos y le estoy pidiendo que mande a llamar a este web. Entonces, en teoría ya está. Puedo hacer un R o N para probar a Cannon Reperson Fireding, value on for Meet, doss okay. Ahora, ¿qué otra opción de utilizar cloud code es que hay un hay un una extensión de chrome de Cloud no que que pueden utilizar. y la ventaja es que es como un tipo mini play. Write, digamos. Yo le puedo decir, revisa el horror que me dio y corrígelo. y es más rápido. Lo tengo trabajando aquí y puede trabajar. Está trabajando sobre la pantalla, sobre lo que yo estoy viendo. Hay muchísimas formas de utilizar cloud. Y aquí está tomando un screenshot. Está haciendo un un un tour de javascript. Y probablemente corrija esto, y y todo y sería más rápido que yo. Me Regresara cloud code de de anti gravity y diga: mira, me dio este error. Ah ok, cambia esto. pues aquí está siendo Claudio directamente todo en esta ventana que yo le di acceso, que es la que estoy trabajando.

[01:27:28] Joaco Malig: Ni 10 s se demora.

[01:27:35] Carlos Dominguez: Mhm.

[01:27:35] Joaco Malig: Los que están más colgados con lo que está pasando en este minuto. Lo que estamos viendo, esto de los scripts y demás. Es una solución que nuestro querido amigo Carlos Programador está desarrollando en reemplazo de los webhous que envía Google Sheets cuando recibimos un nuevo, una nueva fila ya básicamente recordar que este flujo funciona con que una persona completa, un formulario, un Google form literalmente y ese formulario está vinculado a una planilla de Google. Entonces, cuando aparece una nueva fila, ese es el trigger. Ese es el disparador que activa todo este flujo de N Ochone. Y eso, precisamente tiene relación con el nodo que tenía problemas, entonces lo que está haciendo Carlos corrígeme. Carlos, si estoy equivocado, pero estás reemplazando esa activación que envía la planilla de Google cuando aparece una nueva fila, ¿correcto?

[01:28:41] Carlos Dominguez: Correcto y ahorita. Estoy viendo si ya se disparó. Voy a ejecuciones y veo que está a y un esto es por la forma en la que yo tengo configurado el ochone. Esto de Q. Normalmente no no pasa. Eso es porque yo lo tengo. Yo tengo configurado n 8 N con un modo que se llama workers. Esto, ¿para qué me sirve? Porque yo lo que tengo es un front, un tipo saas hecho en Nets. Y es una web Ap que es multitrange decir que varias personas se pueden conectar, y el Backend está corriendo en n 8. N, Los tengo varios workers que lo que hacen es que ponen en cola todas las peticiones que van llegando y las van trabajando para no saturar y no tirar tal cual mi vps. Entonces, por eso está puesto en eso. Yo tengo un delay en cuanto a las colas, pero normalmente esto ustedes no lo no lo verían de esa forma. Pero ahorita. Justamente estamos utilizando este 8 N que yo tengo de pruebas para poder hacer eso.

[01:29:46] Joaco Malig: Perfecto. Perfecto. Se entiende.

[01:29:48] Carlos Dominguez: Lo que hicimos fue crear el Script. Aquí estamos probando que se está disparando, dice Compliter está disparando. Cuando yo agrego una nueva línea y se dispara el código que creamos aquí. Básicamente, lo que estoy mandando es toda la información de esa línea a en 8. N. Esto lo recibe y lo procesa, pero estoy pensando que el el modo cola no fue la.

[01:30:14] Joaco Malig: Bueno, pero tenemos más preguntas para ir haciendo la espera. Nuestra querida amiga Rosa Asensio, ¿Cómo está Rosa y dice una pregunta se utilizó a la vez. Cloud y Cloud Code no gasta los tokens del mismo sitio? Creo que esa pregunta está relacionada con lo que comenté yo? Y la respuesta es sí. Obviamente tenemos una misma capacidad de Tokens para tu suscripción dependiendo de si es plan pro o Max, como dice Ángel. Pero claro, lo que a lo que yo me refería es que esto es un supuesto ahí. Carlos. No sé qué te parece, pero cuando vamos como resolviendo ciertas dudas puntuales apoyándonos de un chat y no directamente tirándolas en Cloud Code, me da la impresión de que el uso de tokens es menor porque Cloud Code va a tener de partida. No sé. La Msp desconectado va a tener que leer documentación del repositorio donde está trabajando la sesión, etcétera, etcétera, etcétera, y por lo tanto. puede ser buena idea ir apoyándose a ideas de forma complementaria con los chats de Cloud. ¿qué opinas de eso.

[01:31:28] Carlos Dominguez: Sí tal cual. Obviamente, consume el mismo tus mismos. Token lo va a generar del mismo del mismo lado. ¿ Y y tú nada más. Quieres, como con una pregunta muy en específico, lo puedes preguntar, tal cual directamente en en el Cloud de Yayo Cloud Chat, como dice Joaco. o también hay un comando que se llama. o sea, diagonal b w como pay, the Way te permite hacer una pregunta rápida, sin ejecu sin terminar el proceso que se esté ejecutando, Teniendo en cuenta el consumo de tokens, depende del tipo de preguntas. Y la pregunta va relacionada, y ese auto te va a servir para el contexto de esa conversación úsalo ahí mismo. Es una pregunta completamente aislada. ¿te sale más barato ir a Claudia y hacerle esa pregunta en específico, porque recordemos lo que decíamos, se van compilando todo ese input. Entonces, si tienes una tiras 10, pronto, 10 conversaciones, 10 preguntas y la onceava, que es algo no relacionado a eso. Cuando sigas la conversación, esa ya se va a quedar ahí y se va a seguir compilando. Así que te sale más barato irte a Cloudchat y hacer esa pregunta rápido y directamente allá.

[01:32:42] Joaco Malig: Sí, Sí, Quizá no. No te vas a tirarlo, pero a mí me me ha pasado bastante, y y y Es por eso que empecé a usar este este sistema. Es cuando la gente de Cloud code, me responde algo que yo no tengo idea y que es algo muy técnico. Entonces, ¿qué hago? ¿qué hago yo? Agarro esa respuesta. Me la llevo a Cloudchat. y le digo explícamelo en simple. porque si eso mismo se lo pidiera a Cloud Code es repetir básicamente el contexto, el output de de de la gente. Entonces ¿correcto? Medio que voy co de copiloto con un traductor que me va haciendo. La cosa más simple y, por sobre todo. me va enseñando si esa es la idea. Yo voy construyendo y voy haciendo muchas preguntas, tal como aquí tengo mareado a Carlos, a veces haciendo preguntas que para él quizás pasan por alto o las tiene ya muy entendidas. Bueno, es un poco la idea de de ir construyendo y aprendiendo.

[01:33:47] Carlos Dominguez: Y lo hemos hablado en otras sesiones. Te lo puedes llevar hasta cloud, coud, perdón a cloud, chat o clock ellai como como tal. o tal cual yo, lo que uso mucho Aquí Tengo códex y le puedo preguntar a Codex algo que me que me dio Cloud Code, o si me lo genera un documento, pues como está dentro de este mismo anti gravity, yo puedo referenciar los mismos documentos que tengo aquí, de de este lado.

[01:34:11] Joaco Malig: Pero la respuesta la tendrías que copiar ¿cierto?

[01:34:15] Carlos Dominguez: Y si no puede verlo, el output de.

[01:34:17] Joaco Malig: A y.

[01:34:18] Carlos Dominguez: Aquí, a menos que utilicemos Podex Review. Y ahí sí puede verlo, pero y se sigue compilando para este input.

[01:34:29] Joaco Malig: Claro.

[01:34:30] Carlos Dominguez: Al final del tiempo que lo que está haciendo, como yo tengo configurado modo Workers. Como Como le dije, al parecer, hay un error en la en la configuración. La ventaja de que tenga la conexión Msp a Coolify es que se pudo conectar a mi Msp de Coolify y detectó cuál es el error y está reiniciando el servicio. Y está haciendo todo directamente esto. Así, yo me voy para acá para Coolify Dashboard. Aquí. Yo puedo ver que esto está en amarillo, que está reiniciandose. Y todo esto yo no lo tuve que hacer. Lo hizo directamente Cloudpode al al Msp.

[01:35:10] Joaco Malig: Heliodoro nos pregunta heliodoro arellano. Nos pregunta. Make y Enotrine funcionan igual de bien para automatizar pensando en que estoy construyendo anuncios en Meta Adds para captar clientes, mostrar disponibilidad de productos, etcétera. ¿cuál recomiendan para esto? ¿quién dispara la recomendación? Es usar N ochone.

[01:35:41] Carlos Dominguez: Make.

[01:35:41] Joaco Malig: Flujo de automatización. Nosotros, ya, como Comunidad, tomamos la decisión hace varios meses, ya. por no decir quizás un año, el utilizar solamente N 8 N. Y por eso es que ya no estamos creando contenido obeja. Tampoco está creando contenido de Make, y los motivos se podrían resumir en los siguientes. En primer lugar. N 8. N es casi gratis. tú lo requieres instalar en tu Vps, y no necesitas estar pagando una suscripción mensual. A diferencia de Make, que te cobra cada mes y te cobra por el uso. Si Nes, Si tienes flujos con mucho uso, te puede llegar a salir bastante caro. En segundo lugar, la integración que tiene cloud Code, que es la temática de esta sesión. Es mucho mejor, sobre todo con estos Skills, y estas cosas. Este remo que nos ha compartido Carlos hoy día es mucho mejor la integración hacia N 8 N en el y la diría que si no hay por donde perderse en 8 n mucho más flexible, más potente que Make. Así que recomendación de la casa. Dale con n 8 n tenemos un curso n 8 n desde 0 para que lo puedas revisar. Y hemos. Y como vimos ya con este repositorio, puedes tomar los diferentes flujos que existen en la comunidad de Make y traducirlos hacia N 8 N. Obviamente, hay que ir haciendo un un ida y vuelta para poder dejarlo optimizado, tal como lo que nos pasó cierto en esta sesión, en donde un nodo en particular requería mayor atención. Y fue la gente. Incluso con este esta funcionalidad de Play Wright, que fue a revisar cuál era el problema que sucedía y lo arregló. Así que en cosa de minutos teníamos corriendo n 8 en un flujo que inicialmente era de Make. Así que la recomendación final es Dale con el ochone. Busquen ahí también los diferentes casos de uso. Ahí están las los templates que se pueden descargar de Make. Lo pueden llevar a su cloud code y lo implementan directamente en N 8 en Así que eso Juan Sebastián pregunta a la hora de auto de pasar la automatización a la venta. Cómo se procede? Se ofrece la instalación y la puesta en marcha y el óptimo funcionamiento, y luego un fee mensual. ¿cómo lo recomendarías tú? Carlos que te manejas con la venta de automatizaciones.

[01:38:31] Carlos Dominguez: Hay diferentes formas de hacerlo. Y antes de responder eso, ¿cómo ves amigos y aprovechamos, para concluir, lamentablemente, por cuestiones del N Ocho. N. No No puedes ver la la automacia completa, pero me comprometo a subirla en el repositorio, como muestra para que la quiera utilizar, pero aún así creo que la clase sirve mucho para responder varias dudas y ver como funciona la la conexión y todo lo que se puede hacer y para responder, ¿ Depende muchísimo la forma de trabajar para lo ha hablado en varias las sesiones, él personalmente con su agencia. Ellos lo que suelen hacer es todo lo que es el flujo de noche. N: y todo lo que es la infraestructura. Lo corren ellos en su propio V. P. S, en su propio en 8. N y le dan al cliente la automatización final si lo va a guardar, si es un Whatsapp, pues se lo conecta con el número de cliente, pero todo está corriendo en el V P. S de de ellos, de la Agencia. Yo, personalmente, a mí me lo a mí lo que me gusta hacer Okay dependiendo qué es lo que tiene que hacer si es una tomación muy, muy sencilla, pues a lo mejor al cliente no le no le conviene. Yo le cobro un fin mensual, o lo mantengo en mi V en mi v. P. S. En mi instancia de un 8 N, y ya está. Pero si es algo muy, muy grande o que va a requerir varios flujos, digamos, yo siempre les digo que voy a necesitar un acceso a una cuenta de de Gmail. Yo con eso, les creo. El el el compro, el V. P: S: Creo toda la configuración. Documento todo configuro. El N Ocho. L lo instalo. Conecto, las credenciales. Ha Hago toda la configuración Le entrego una documentación con las credenciales, con los accesos y, obviamente, el cliente se encarga de pagar todo el consumo de tokens apis que lo requieran los los flujos y se le cobra un fin mensual por corrección de errores que si se cayó algo que si hay que actualizar el 8 N. Y que si un flujo un nodo, ya quedó, ¿ Fue la palabra en español. Pero si ya ya quedó obsoleto y había que hacer un cambio en una actualización. Todo eso. Digamos que va, aparte de la de la mensualidad.

[01:40:47] Joaco Malig: Perfecto. Muy buenos tips, muy buenos. Tips. Y una última pregunta. Dice que. por último, si ya tengo armada, una automatización en Make. Y quiero cambiarme a N 8. N: Bueno, precisamente lo que hicimos hoy día puedes ir a Make. pues exportar el Blueprint se llama en Make, que literalmente es un archivo. Json. Y ese archivo es lo que usó Carlos en esta sesión de hoy cuando fue a la comunidad, al catálogo que tenemos de lujos de Make. y ese archivo, ¿cierto? Se lo pasas a tu agente que tengas entre comillas, cierto entrenado con este repositorio que compartimos hoy día. que bide the Way. Vamos a dejarlo de nuevo en el chat para que puedan instalarlo quienes no lo hayan hecho. Y Y bueno, sigue adelante con el proceso de conversión, no de este flujo de Make hacia N 8 N Dale con eso, el heliodoro y cuéntanos ¿Cómo te va mientras estoy dejando ahí el kit que nuestro buen amigo Carlos nos preparó para la sesión de hoy muy interesante, la sesión, Mucho aprendizaje, así que invitamos a que ahí compartan mensajes de buena onda de agradecimiento para Carlos por esta tremenda sesión carlos agradecidos como siempre, y.

[01:42:15] Carlos Dominguez: Igual. Vamos a dejar la Url en la grabación para que la tengan ahí a la mano.

[01:42:20] Joaco Malig: Todo el rato. Sí, Sí, sí, todo el rato. Grabación que va a estar. Entonces en el módulo de bytecoding ahí aparece un desplegable con las grabaciones de las sesiones de los días miércoles de Bytecoding con Karmas. Así que aplauso para Carlos tremenda la sesión y vamos cerrando con tus palabras amigo.

[01:42:39] Carlos Dominguez: Y gracias, amigo. Entonces va a quedar subido eso. Recuerden que al final hay muchas formas de hacerlo. Como preguntaba Jorge aquí también está incluido las Skills, que que mencionaba Benja, que ya hemos compartido en varias en varias sesiones. inclusive Si ustedes quisieran, podrían pasarle 2, 3 flujos que ya tengan en Make a su agente y decirle o que conversen en 8, N, corregirlos, hacer todo este proceso que estamos haciendo. Por eso es importante que tenga ese Memory y el Cloud que estoy pasando, porque voy a ir guardando y almacenando todos esos errores. Y ya con eso ustedes le pueden decir Okay, ya que entendiste cómo funciona tenerme un skill que se encargue de transferir automatizaciones de Make en 8 N y cada vez que lo necesiten hacer. Ya vamos a tener ese skill generada y lo va a ser de una manera mucho más rápida y con menos errores, porque ya va a tener todo ese conocimiento y contexto de cómo hacerlo.

[01:43:32] Joaco Malig: Perfecto. Lo dejamos hasta Acá entonces. Muchas gracias. Carlos, que tengan un buen.

[01:43:36] Carlos Dominguez: De un.

[01:43:37] Joaco Malig: De tarde y de.

[01:43:38] Eduardo Santos: Y las.

[01:43:38] Joaco Malig: De Maykoy Chao, Eduardo. Y todos los que están ahí conectados chao lo dejamos hasta acá Bye.

## Anexo B. Chat de la sesión

_Tiempos tal como los registró Zoom en el chat; pueden ir unos minutos adelantados respecto de la transcripción._

[00:03:39] Dean Ayala: Forge X N8N

[00:03:56] Dean Ayala: 😅

[00:08:04] Equipo: holaaa mi primera clase, me perdi jejejej

[00:09:14] Juan Sebastian Valencia: Cuanto cuesta crear 1 video de ese tipo???

[00:09:29] Glenda: Reacted to "holaaa mi primera cl..." with 😂

[00:10:07] Equipo: donde puedo aprender hacer eso en que modulo?

[00:11:17] Glenda: Bestial!

[00:11:33] Carlos Dominguez: Reacted to "Forge X N8N" with 😂

[00:13:05] Carlos Dominguez: https://github.com/Carlos-Dominguez-faber/n8n-automation-kit

[00:13:49] Dean Ayala: Que genial

[00:16:14] Dean Ayala: Que increible JAJAJA

[00:16:29] Dean Ayala: Se puso la 10 como decimos en Costa Rica

[00:16:52] Angel Loría: Increíble Carlos, justo lo que necesitaba en este momento

[00:17:13] Juan Sebastian Valencia: La forja influencia en algo a la hora de importar este repositorio para crear esta automatización?

[00:17:23] Carlos Dominguez: Replying to "La forja influencia ..." / No

[00:17:32] Equipo: lo clone en github deskop esta bien tenerlo ahí?

[00:17:57] Joaco Malig: Replying to "La forja influencia en algo a la hora de importar este repositorio para crear esta automatización?" / No, hoy no estaremos trabajando con La Forja

[00:19:36] Juan Sebastian Valencia: Reacted to "No, hoy no estaremos..." with 👍

[00:19:41] Equipo: entendido gracias

[00:20:09] jesus: esta genial Carlos Gracias!!

[00:21:18] Equipo: yo tendre que hacerlo mañana que se renueve la semena de tokens 😅 queda grabado esto?

[00:21:25] jesus: Pudes hacerlo, hablando con Claude? y no por terminal jeje

[00:22:50] Rodrigo Aguilar: Reacted to "yo tendre que hacerl..." with 👍

[00:22:56] Alma: Gracias Carlos.  Si fuéramos budistas te llevarías buen karma para 7 vidas al compartir esa carpeta de github 😝

[00:23:11] Pablo: podeis aclarar la diferencia entre instalarrlo en el proyecto o a nivel usuario?

[00:23:13] Rodrigo Aguilar: Replying to "yo tendre que hacerl..." / Yo tengo la misma duda, soy nuevo y me gustaría saber si se queda guardado

[00:23:35] jesus: Reacted to "podeis aclarar la di..." with 👍

[00:23:47] jesus: Reacted to "Gracias Carlos.  Si ..." with 👏

[00:24:19] Glenda: Se puede iniciar el proyecto en Claude code? / De que manera puedo copiar como acabas de hacer si no tengo antigravity?

[00:24:51] Glenda: Ah! Como sería el comando?

[00:25:19] Dean Ayala: podemos pedirle a claude que simplemente instale todo el workflow a nivel usuario pasandole el .zip?

[00:25:23] Alex Morales: Disculpa que he entrado un poco tarde y quizás ya lo has explicado. Estoy desarrollando un scraper con su propia interfaz. Que skills recomendarías para este tipo de proyecto ?

[00:28:34] Pablo: perfecto, creo que lo he entenfdido, muchas gracias

[00:29:17] dorian: el memory.md es mejor a nivel usuario o proyecto para que se retroalimente en loop

[00:29:17] Joaco Malig: Reacted to "podeis aclarar la diferencia entre instalarrlo en el proyecto o a nivel usuario?" with 👍

[00:30:13] iPhone de jaime: Genial! Eso lo hace vsc?

[00:31:23] mariana: Hola ingrese tarde perdón, luego donde puedo ver la clase grabada? hoy estoy complicada con el horario

[00:33:05] Joaco Malig: Para los recién llegados, estamos trabajando en la vinculación de Claude Code (en Antigravity) con n8n a través de un repositorio creado para esta clase que pueden encontrar aquí: https://github.com/Carlos-Dominguez-faber/n8n-automation-kit

[00:33:53] mariana: Reacted to "Para los recién lleg..." with 👍🏻

[00:34:33] Javier Ángeles Mar: Reacted to "Para los recién lleg..." with 👍

[00:37:06] Javier Ángeles Mar: Reacted to "Hola ingrese tarde p..." with 👍

[00:37:43] dorian: antigraviti el panel lateral me ordeno todo y organizo el el pc, ese te puede ayudar

[00:38:15] Dean Ayala: Ques coolify?

[00:38:29] Dean Ayala: No estoy familiarizado

[00:39:13] dorian: en que modelo se ejecuta esto? para optimizar tokens

[00:41:41] Glenda: Desde vs code se pega el repositorio en la terminal? / Fue lo que hice y no lo generó.

[00:42:23] Pablo: con el comando clon delante @Glenda

[00:45:58] Joaco Malig: Replying to "Desde vs code se pega el repositorio en la terminal? / Fue lo que hice y no lo generó." / https://www.skool.com/imperio/classroom/6e17d0fa?md=0b7de29dffb745678476fe3d23f64919

[00:46:29] Glenda: Replying to "Desde vs code se peg..." / Genial! Gracias.

[00:46:47] Joaco Malig: Replying to "en que modelo se ejecuta esto? para optimizar tokens" / estamos corriendo Sonnet

[00:47:20] Glenda: Replying to "con el comando clon ..." / Delante de que? Donde? Que me pierdo…jjajaj

[00:47:40] dorian: para una agencia ia como lo usaría?

[00:48:39] Angel Loría: Replying to "con el comando clon ..." / Ahí en el repositorio copia el comando y lo pegas a la terminal, VS Code o Antigravity y con eso queda copiado. Solamente ve que este en tu carpeta de trabajo

[00:48:52] Dardo Einar Mochi: Hoy hablaban de una automatización  para creativos?

[00:49:29] Javier Ángeles Mar: Replying to "Desde vs code se peg..." / tenemos algo como ayudar a algún profesional como psicólogo, medico ?

[00:50:04] dorian: claro para mi agencia y captación de clientes?

[00:51:02] David Castillo: En una clase grabada, mencionaste de una forma mas “limpia” de iniciar en vez de utilizar el /init el cual era un archivo que vendías / Nos puedes indicar como obtenerlo contigo? Entre tanta clase no se ni donde buscarlo y si esta vigente.?

[00:51:17] iPhone de jaime: No sé si estoy entendiendo, llegue algo tarde. Se puede para crear posts en linkedin?

[00:51:19] David Castillo: Creo que era /avivar

[00:53:06] Joaco Malig: Replying to "En una clase grabada, mencionaste de una forma mas “limpia” de iniciar en vez de utilizar el /init el cual era un archivo que vendías / Nos puedes indicar como obtenerlo contigo? Entre tanta clase no se ni donde buscarlo y si esta vigente.?" / https://www.getforja.com/imperio

[00:53:11] jesus: al final Claude si puede ayudar a configuar el agente? para hacer un flujo no determinista?

[00:53:36] Angel Loría: Replying to "No sé si estoy enten..." / Sí es posible, solo hay que configurarlo

[00:54:36] David Castillo: Grax!

[00:54:40] Carlos Dominguez: Reacted to "Creo que era /avivar" with 👍

[00:54:44] Joaco Malig: Replying to "En una clase grabada, mencionaste de una forma mas “limpia” de iniciar en vez de utilizar el /init el cual era un archivo que vendías / Nos puedes indicar como obtenerlo contigo? Entre tanta clase no se ni donde buscarlo y si esta vigente.?" / Con ese workflow de la Forja es que usamos el comando /avivar para iniciar sesiones

[00:55:21] Dean Ayala: Hay alguna forma de combinar la forja con esto que vemos hoy? Existe algun punto donde puedan actuar de manera funcional?

[00:57:20] Dean Ayala: Que genial

[00:58:09] Carlos Dominguez: https://www.skool.com/imperio/classroom/a65de4cd?md=c4621ce2736b47bdb36253f13f21ea7e

[01:13:09] Alex Morales: No he podido estar en toda la clase. / ¿Que es lo que estamos haciendo? / ¿De que es el flujo?

[01:13:11] Ulises M Nunez: esa no es la de gravity falls ?

[01:14:06] Joaco Malig: Para los recién llegados, estamos trabajando en la vinculación de Claude Code (en Antigravity) con n8n a través de un repositorio creado para esta clase que pueden encontrar aquí: https://github.com/Carlos-Dominguez-faber/n8n-automation-kit

[01:14:21] Alex Morales: Justo iba a pedir ahora la URL del repo! Gracias :)

[01:14:34] Alex Morales: Cuando se sube la clase grabada ?

[01:14:54] Juan Sebastian Valencia: No me quedo claro la solución al error del primer nodo ee como se abordó. Es playwright quien la esta soluciónnando?

[01:17:39] Javier Ángeles Mar: esta clase esta genial. Saben donde encontraré la grabación?

[01:17:50] Alex Morales: Ya he hecho fork del repo, gracias

[01:18:46] Joaco Malig: Replying to "esta clase esta genial. Saben donde encontraré la grabación?" / https://www.skool.com/imperio/classroom/6e17d0fa?md=0aada44d8b06462dba96de54e15a7c07

[01:19:30] dorian: que es la forja?

[01:19:49] Javier Ángeles Mar: Replying to "esta clase esta geni..." / Gracias @Joaco Malig

[01:20:15] Joaco Malig: Replying to "que es la forja?" / https://www.getforja.com/imperio

[01:20:37] Ulises M Nunez: complementando la pregunta que había echo  Jorge Arrau sobre la diferencia de este repositorio y el anterior  . entonces es recomendable seguir si ya tienes un proyecto y un agente "entrenado"  y no empezar desde  cero con este nuevo GitHub? seria mas bien quizá actualizarlo ?

[01:23:05] Ulises M Nunez: Copy  , Gracias!!

[01:23:44] Angel Loría: Qué es un script? Lo mencionaron ahora que estaban mostrando el google sheets

[01:25:48] Jorge Arrau: Disculpen, me tengo que ir 🙏, muchas gracias Carlos y Joaco

[01:26:17] Joaco Malig: Reacted to "Disculpen, me tengo que ir 🙏, muchas gracias Carlos y Joaco" with 🤙

[01:28:30] Rosa Asensio: una pregunta, si utilizo a la vez Claude y Claude code no gasta los tokens del mismo sitio?

[01:29:17] Angel Loría: Replying to "una pregunta, si uti..." / Si tienes Claude Code con tu plan pro o max si te consume losmismos tokens (me acaba de pasar)

[01:29:36] Rosa Asensio: Replying to "una pregunta, si uti..." / gracias!!

[01:32:50] Rosa Asensio: ok muchas gracias!!1

[01:35:06] Eleodoro Arellano gorigoytía: Make y n8n funcionan igual de bien para automatizar? pensando en que estoy construyendo anuncios en meta ads para captar clientes, mostrar disponibilidad de productos, etc. cual recomiendan para hacer esto?

[01:36:47] Juan Sebastian Valencia: A la hora de pasar la automatización a la venta como se procede? Se ofrece la instalación y la puesta en marcha y el optimo funcionamiento y luego un fee mensual???

[01:40:38] Ulises M Nunez: obsoleto

[01:40:39] Eleodoro Arellano gorigoytía: gracias joaco, por ultimo, si ya tengo armada una automatización en make y quiero cambiarme a N8n?

[01:41:56] Joaco Malig: https://github.com/Carlos-Dominguez-faber/n8n-automation-kit

[01:41:57] Eleodoro Arellano gorigoytía: perfecto! clarísimo, gracias

[01:42:24] Eleodoro Arellano gorigoytía: Gracias Carlos! 🫡

[01:42:31] Dean Ayala: Cuando se sube la grabacion>

[01:42:36] Javier Ángeles Mar: Si.. muchas gracias Carlos!!, estuvo genial.

[01:43:41] Glenda: Muchas gracias!

[01:43:47] Angel Loría: Gracias Carlos y Joaco
