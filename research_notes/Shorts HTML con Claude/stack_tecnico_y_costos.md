# Stack técnico y costos: Shorts verticales (9:16, 15-60 s) desde animaciones HTML/CSS/JS, orquestados con Claude Code

> Investigado el 1-dic-2026. Límites de esta investigación: en esta sesión en la nube **no se pudieron abrir directamente** remotion.dev, elevenlabs.io ni la API de GitHub (la red de la sesión las bloquea). Casi todo sale de los resúmenes de búsqueda web (WebSearch), que citan las páginas oficiales. Las cantidades de estrellas y la fecha del último commit de cada repo **no se verificaron** (ver Gaps). Todos los precios están en USD.

---

## 1. Renderizadores de HTML/código a video (Remotion, HyperFrames, Revideo, Motion Canvas, Editly, Puppeteer+ffmpeg, Lottie)

### Takeaway
Hay dos candidatos serios para que Claude Code escriba el código: **HyperFrames** (de HeyGen, HTML puro, Apache 2.0, pensado para agentes, sin cobro por render) y **Remotion** (React, el más maduro, con skills oficiales para Claude Code y la mejor herramienta de subtítulos). Para Agustín, que no programa, HyperFrames es el más simple porque cada escena es una página HTML. Remotion es gratis mientras su "empresa" tenga menos de 4 personas.

### Cited Findings
**Remotion: licencia y precio (2026)**
- Es gratis para cualquier persona o empresa chica. Una empresa de 4 o más personas en general necesita licencia paga, y lo que cuenta es la cantidad total de empleados. — [Remotion License FAQ](https://www.remotion.dev/docs/license/faq); [Remotion pricing](https://remotion.dev/pricing)
- Licencia "Automators": **0,01 USD por render, con un gasto mínimo de 100 USD/mes**. Desde noviembre de 2026, las imágenes fijas (stills) no cuentan como render. — [Remotion License FAQ](https://www.remotion.dev/docs/license/faq)
- Licencia "Creators": 25 USD/mes por cada persona que hace videos, sin mínimo de puestos. Si se combina con Automators, rige el mínimo de 100 USD y lo que se paga en puestos cuenta para ese mínimo. La licencia Enterprise tiene un mínimo de 500 USD/mes. — [Remotion terms](https://remotion.dev/docs/license/terms)
- Remotion puede cotizar un precio mayor si los requisitos implican más esfuerzo o riesgo. — [Remotion License FAQ](https://www.remotion.dev/docs/license/faq)
- Remotion Lambda (render en AWS): según el ejemplo oficial, 1 minuto de video con la Lambda por defecto (2048 MB) cuesta **~0,021 USD en arranque en frío**. Un tercero informa ~0,017 USD con la Lambda ya caliente. Ese número cubre solo el cómputo de Lambda: S3, transferencia y logs se pagan aparte. Embeber video dentro de la composición sube bastante el costo. — [Remotion Lambda cost example](https://www.remotion.dev/docs/lambda/cost-example); [Wireflow](https://www.wireflow.ai/blog/remotion-pricing)

**Remotion y Claude Code**
- Remotion publica **Agent Skills oficiales** para Claude Code, Codex, Cursor y otros. Se instalan con `npx skills add remotion-dev/skills` o con el plugin oficial de Claude Code desde el marketplace. El skill general se llama `remotion-best-practices` y hay sub-skills como /remotion-create, /remotion-studio y /remotion-render. — [Remotion docs: AI skills](https://www.remotion.dev/docs/ai/skills); [Tella](https://www.tella.com/blog/how-to-use-remotion-agent-skills-with-claude-code)
- "Skills 2.0" reescribió los skills desde cero, los dividió en módulos y les sacó las opiniones de diseño. Según Tella, el plugin reemplazó al viejo MCP de Remotion. — [AlphaSignal](https://alphasignal.ai/news/remotion-ships-skills-2-0-so-ai-agents-write-video-code-smarter); [Tella](https://www.tella.com/blog/how-to-use-remotion-agent-skills-with-claude-code)
- En los marketplaces hay muchas copias de terceros (davila7, jdrhyne y otros). Conviene instalar solo la de remotion-dev. — [Claude Marketplaces](https://claudemarketplaces.com/skills/jdrhyne/agent-skills/remotion)

**HeyGen HyperFrames**
- Es un framework **gratis y open source (Apache 2.0)** que convierte HTML, CSS, medios y animaciones "seekable" en MP4 **determinísticos**. Abre cada frame en Chrome headless y lo codifica con FFmpeg. Los comandos son `npx hyperframes init`, `npx hyperframes preview` y `npx hyperframes render`, y el `index.html` también se puede abrir directo en Chrome. — [GitHub heygen-com/hyperframes](https://github.com/heygen-com/hyperframes); [HeyGen developers](https://developers.heygen.com/hyperframes-overview)
- Viene con agent skills y existe como plugin y conector oficial de Claude. — [claude.com/plugins/hyperframes](https://claude.com/plugins/hyperframes); [claude.com/connectors/hyperframes-heygen](https://claude.com/connectors/hyperframes-heygen)
- HeyGen dice que sacó a propósito los umbrales por render y por cantidad de puestos que tiene la licencia de Remotion. — [HyperFrames vs Remotion (HeyGen)](https://hyperframes.heygen.com/guides/hyperframes-vs-remotion)
- Velocidad: un benchmark **publicado por la propia HeyGen** dice que, con el mismo prompt en Claude Opus 4.7, HyperFrames tardó 60 s y Remotion 162 s más un build inicial de 4 minutos. La medición incluye la generación del código y no aclara en qué plataforma corrió. Hay un comentario de la comunidad (anecdótico) que lo describe como "más fácil de arrancar, pero gasta muchos tokens, es más lento y le va peor en diseño" que a Remotion. — [búsqueda: comparativas HyperFrames vs Remotion](https://dev.to/andrew-ooo/hyperframes-review-heygens-html-to-video-for-ai-agents-170i); [aicoolies](https://aicoolies.com/comparisons/hyperframes-vs-remotion)
- En Windows: hace falta FFmpeg instalado. Con unos 4 workers suele andar mejor, y el modo Docker es más lento pero da la misma salida en cualquier plataforma. Chromium 147 o más nuevo eliminó `beginFrame`; desde la versión 0.4.2, HyperFrames lo detecta y pasa a capturar con screenshots. Hay un comando `npx hyperframes benchmark` para ajustar la configuración. — [HyperFrames performance](https://hyperframes.heygen.com/guides/performance); [HyperFrames rendering](https://hyperframes.heygen.com/guides/rendering); [autoae Windows setup](https://autoae.online/blog/hyperframes-topic2video-windows-setup)

**Revideo / Motion Canvas / otros**
- Revideo es un fork de Motion Canvas: le agrega render headless como función, soporte de audio y despliegue en Cloud Run. Motion Canvas solo renderiza contenido en canvas y está pensado como editor más que como librería. Descargas semanales aproximadas (2026): @revideo/core ~3K, Motion Canvas ~8K, Remotion ~60K. — [Remotion compare: Motion Canvas](https://www.remotion.dev/docs/compare/motion-canvas); [pkgpulse](https://www.pkgpulse.com/guides/remotion-vs-motion-canvas-vs-revideo-programmatic-video-2026)
- No encontré información de 2026 sobre si Revideo sigue mantenido. — [pkgpulse](https://www.pkgpulse.com/guides/remotion-vs-motion-canvas-vs-revideo-programmatic-video-2026)

### Inferences
- **Para Agustín (Windows, no programa, Claude Code):** conviene **HyperFrames**, porque el código es HTML/CSS/JS común, que es justo lo que pide el brief. Es Apache 2.0, así que no hay sorpresas de licencia si después vende el servicio a clientes, y tiene plugin oficial de Claude. La alternativa es **Remotion** si se necesita algo más maduro: subtítulos tipo TikTok, plantillas y Lambda. Va a ser gratis mientras sea él solo o una empresa de menos de 4 personas. Si arma un SaaS con 4 o más personas, Remotion pasa a costar como mínimo 100 USD/mes.
- Puppeteer o Playwright capturando frames + ffmpeg (timecut, puppeteer-screen-recorder) hace lo mismo que HyperFrames pero "a mano". No tiene sentido armarlo de cero existiendo HyperFrames. Editly sirve para concatenar clips y textos (JSON a video), no para animar HTML. Lottie sirve como recurso dentro de Remotion o HyperFrames, no como renderizador.
- Un Short de 30 a 60 s a 1080x1920 y 30 fps son entre 900 y 1800 frames. En una PC común debería renderizarse en minutos, no horas, pero **no hay benchmarks independientes en Windows** (ver Gaps).

### Gaps
- Estrellas, fecha del último commit y estado de mantenimiento de HyperFrames, Remotion, Revideo, Motion Canvas, Editly, timecut y puppeteer-screen-recorder: la API de GitHub estaba bloqueada en esta sesión.
- No hay benchmarks independientes de velocidad de render en una PC con Windows; los únicos números de velocidad son los de HeyGen.
- No se confirmó el texto exacto actual de la licencia en remotion.dev/license (la página estaba bloqueada); los números salen de los resúmenes de búsqueda del FAQ y los términos.

---

## 2. Voz en off / TTS: precios 2026 y calidad en español

### Takeaway
Un Short de 45 s tiene unos 700-800 caracteres de guion, así que **la voz cuesta entre 0 y 0,08 USD por video** con cualquier proveedor. La calidad y el acento importan más que el precio. ElevenLabs sigue siendo la referencia en español con acento elegido o con una voz clonada. **Ojo: OpenAI anunció que gpt-4o-mini-tts se apaga el 6-ene-2027**, así que no conviene construir sobre ese modelo.

### Cited Findings
- **ElevenLabs API:** Multilingual v2/v3 cuesta **0,10 USD cada 1.000 caracteres** y Flash/Turbo **0,05 USD cada 1.000** (latencia ~75 ms). La página oficial también muestra "v3 Conversational" a 0,04 USD/1K y un modelo "v4" sin precio visible. En los planes por suscripción, Flash/Turbo consumen 0,5 créditos por carácter y Multilingual 1 crédito. — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api); [Puter (jun-2026)](https://developer.puter.com/tutorials/elevenlabs-api-pricing/); [ModelsLab (sep-2026)](https://modelslab.com/elevenlabs-api-pricing)
- Hay cifras viejas de terceros (Flash 0,04 y Multilingual 0,17 USD/1K) que parecen desactualizadas. — [pnbachduong review](https://pnbachduong.github.io/ai-tools-review/elevenlabs-api-pricing-explained-for-developers.html)
- **OpenAI gpt-4o-mini-tts:** 0,60 USD por 1M de tokens de entrada y 12 USD por 1M de tokens de audio de salida (un calculador de terceros dice 10 USD). **Está programado para apagarse el 6-ene-2027.** — [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-4o-mini-tts); [resumen de búsqueda sobre la página de deprecaciones de OpenAI](https://developers.openai.com/api/docs/models/gpt-4o-mini-tts)
- **Google Cloud TTS Chirp 3: HD:** 30 USD por 1M de caracteres. Neural2 y WaveNet tienen 1M de caracteres gratis por mes; otra fuente dice que Chirp 3 HD también tiene 1M gratis, pero eso no está confirmado. — [Google Cloud TTS pricing](https://cloud.google.com/text-to-speech/pricing)
- **Azure Neural HD:** un listado de terceros da ~22 USD por 1M de caracteres. La página oficial no mostraba precios cuando se consultó, así que este dato es débil. — [AssemblyAI TTS pricing](https://www.assemblyai.com/blog/tts-api-pricing); [Azure pricing](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/)
- **Fish Audio:** pago por uso, sin suscripción. S2.1 Pro cuesta ~15 USD por 1M de bytes UTF-8 y el español está entre sus idiomas. — [Fish Audio docs pricing](https://docs.fish.audio/developer-platform/models-pricing/pricing-and-rate-limits); [Novita](https://blogs.novita.ai/best-text-to-speech-api-2026/)
- **Kokoro (82M):** son pesos abiertos que se pueden correr localmente gratis. Un comparativo de terceros lo lista hospedado a ~0,70 USD/1M de caracteres, con un ELO de 1.059 (calidad más baja que las opciones comerciales). — [Inworld TTS pricing comparison](https://inworld.ai/resources/tts-api-pricing-comparison)
- **Cartesia:** se cobra por créditos (por ejemplo, el plan Scale da 8M créditos/mes por 2.868 USD/año). No encontré un precio específico para español. — [CloudTalk](https://www.cloudtalk.io/blog/cartesia-pricing/)

### Inferences
- Costo por video, calculado para un guion de ~800 caracteres:
  - ElevenLabs Multilingual: ~0,08 USD
  - ElevenLabs Flash: ~0,04 USD
  - Google Chirp 3 HD: ~0,024 USD (posiblemente 0 dentro del free tier)
  - Fish Audio: ~0,012 USD
  - Kokoro local: 0 USD
- Por mes:
  - Con 90 videos (3 por día) son ~72.000 caracteres: ElevenLabs Multilingual ~7,2 USD.
  - Con 150 videos (5 por día) son ~120.000 caracteres: ~12 USD.
- Para español rioplatense, lo más seguro es **clonar la voz de Agustín** o elegir una voz argentina de la biblioteca de ElevenLabs. Los modelos open source como Kokoro suelen dar un español neutro o peninsular de calidad menor. Esto es una inferencia, no está verificado en las fuentes.

### Gaps
- No encontré pruebas independientes de 2026 sobre la calidad del acento rioplatense en cada proveedor.
- No se verificaron los precios de los planes de suscripción de ElevenLabs (Starter, Creator, Pro) porque elevenlabs.io estaba bloqueado.
- No hay precio confirmado de Azure ni de Cartesia para español.

---

## 3. Generación de B-roll con IA (Higgsfield, Veo, Kling, Seedance, Sora, Runway)

### Takeaway
El B-roll con IA es **opcional y es lo que más hace subir el costo**. Con animación HTML pura cuesta 0 USD. Si se agrega 1 o 2 clips cortos por video, el costo va de ~0,35 USD (Kling) a varios dólares (Veo 3.1). El conector de Higgsfield que Agustín ya tiene sale ~0,04-0,05 USD por crédito.

### Cited Findings
- **Veo 3.1 (Gemini API):** ~0,40 USD/s en 720p-1080p y 0,60 USD/s en 4K, con tiers Fast y Lite más baratos. Otras fuentes dicen 0,20 USD/s, y la cifra de 0,75 USD/s de febrero de 2026 parece vieja. — [invideo (ago-2026)](https://invideo.io/blog/ai-video-model-pricing)
- **Sora 2:** de 0,10 USD/s (sora-2, 720p) a 0,70 USD/s (sora-2-pro, 1080p), con batch a la mitad. **La API tenía apagado programado para el 24-sep-2026**, así que en diciembre de 2026 probablemente ya no está disponible. — [CometAPI](https://www.cometapi.com/ai-video-api-pricing/); [WaveSpeed](https://www.wavespeed.ai/blog/posts/ai-video-generation-news-2026/)
- **Kling 3.0:** ~0,07 a 0,112 USD/s según el proveedor. Hay un listado de fal.ai de principios de 2026 a ~0,029 USD/s. — [Atlas Cloud](https://www.atlascloud.ai/pl/blog/tips/2026-ai-video-api-face-off-comparing-price-fidelity-and-api-documentation); [devtk](https://devtk.ai/en/blog/ai-video-generation-pricing-2026/)
- **Seedance 2.0:** Fast ~0,09-0,10 USD/s y Pro ~0,25 USD/s. No tiene un precio oficial fijo. — [Atlas Cloud](https://www.atlascloud.ai/blog/cheapest-ai-video-generation-api-2026); [CometAPI](https://www.cometapi.com/ai-video-api-pricing/)
- **Higgsfield:**
  - Planes según el blog oficial: Starter 15 USD/mes por 200 créditos, Plus 49 USD por 1.000 y Ultra 129 USD por 3.000. Otras fuentes dan precios distintos, por ejemplo Ultra 99 USD con pago anual.
  - Costo por crédito: ~0,049 USD en Plus.
  - Costo por clip (fuente de mayo de 2026): Veo 3 con audio, 58 créditos por clip de 8 s; Veo 3 Fast, 22 créditos; Seedance 2.5, ~72 créditos.
  - Los créditos que no se usan vencen al renovar.
  - Plus y Ultra incluyen ventanas de 7 días de Kling 3.0 sin consumir créditos en la web.
  - Fuentes: [Higgsfield blog](https://higgsfield.ai/blog/higgsfield-pricing-explained); [HeyGen blog](https://www.heygen.com/blog/higgsfield-pricing); [Krea](https://www.krea.ai/blog/higgsfield-pricing-explained-2026-unlimited-credits-and-real-monthly-costs)

### Inferences
- Clip de 5 s con Kling a ~0,10 USD/s: ~0,50 USD.
- Clip de 8 s con Veo 3.1 a 0,40 USD/s: ~3,20 USD.
- Clip de Veo 3 Fast en Higgsfield (22 créditos × ~0,045 USD): ~1 USD.
- Para un canal de animaciones de código, conviene que el B-roll sea la excepción: imágenes estáticas o un clip corto como gancho, no en cada escena.

### Gaps
- No se encontraron precios de Runway para 2026.
- Los precios de Seedance 2.5 y Kling 4.0 todavía no están estables.
- Todo sale de revendedores o agregadores, no de páginas oficiales de precios.

---

## 4. Música libre de reclamos de Content ID y subtítulos automáticos

### Takeaway
La música más segura es la **YouTube Audio Library** (desde YouTube Studio). Para los subtítulos estilo karaoke, el camino probado es **whisper.cpp con timestamps por palabra + `@remotion/captions`**, que viene listo en la plantilla oficial TikTok de Remotion.

### Cited Findings
- Los temas libres de regalías de la Audio Library de YouTube **no reciben reclamos de Content ID**, y la biblioteca solo está disponible en YouTube Studio. — [YouTube Help: Audio Library](https://support.google.com/youtube/answer/3376882?hl=en)
- La biblioteca de audio de Shorts funciona distinto: genera un reclamo especial de Content ID que no se puede disputar. Si se usa música de afuera, el Short queda expuesto a reclamos comunes. **Un Short de más de 1 minuto con un reclamo de Content ID activo se bloquea.** Que una canción diga "free" no la protege. — [YouTube Help: safe music](https://support.google.com/youtube/answer/15577610?hl=en); [Music eligibility for Shorts](https://support.google.com/youtube/answer/13486873?hl=en-419)
- Otras fuentes con licencia para Shorts, Reels y TikTok: Uppbeat y Epidemic Sound. — [Uppbeat](https://uppbeat.io/blog/royalty-free-and-copyright-free-music/copyright-safe-music-for-shorts-reels-and-tiktok-how-to-post-without-claims-or-mutes); [Epidemic Sound](https://www.epidemicsound.com/youtube/music-for-youtube-shorts/)
- Subtítulos con Remotion:
  - `@remotion/install-whisper-cpp` transcribe con `tokenLevelTimestamps` y `toCaptions()` convierte el resultado (reemplaza a `convertToCaptions`, que quedó deprecado).
  - `createTikTokStyleCaptions()` de `@remotion/captions` arma "páginas" de palabras para resaltar la palabra activa.
  - Las versiones de whisper.cpp 1.0.54 o anteriores no traen timestamps por token.
  - La plantilla oficial template-tiktok instala Whisper.cpp sola.
  - Fuentes: [Remotion convert-to-captions](https://remotion.dev/docs/install-whisper-cpp/convert-to-captions); [create-tiktok-style-captions](https://remotion.dev/docs/captions/create-tiktok-style-captions); [template-tiktok](https://github.com/remotion-dev/template-tiktok)

### Inferences
- Si el guion lo escribe Claude y la voz la genera el TTS, el texto ya se conoce: alcanza con alinear tiempos. ElevenLabs ofrece timestamps por carácter en su API (dato de conocimiento previo, no verificado acá), lo que permitiría saltear Whisper. Whisper local (whisper.cpp) es gratis y anda en Windows.
- Para la música, lo más seguro es bajar algunas pistas de la Audio Library, guardarlas en una carpeta del proyecto y dejar que el pipeline elija una. Sin APIs de terceros.

### Gaps
- No se verificó si ElevenLabs devuelve timestamps por palabra en la versión de 2026.
- No se investigó la precisión de Whisper en español rioplatense.

---

## 5. Publicación automática (YouTube Data API, programadores con API, cross-posting)

### Takeaway
Subir a YouTube por API es gratis, pero **un proyecto de Google Cloud no verificado deja todos los videos en privado** hasta que se pase la auditoría de cumplimiento. El atajo más simple es un programador con API como **Upload-Post** (desde ~16-24 USD/mes, publica en YouTube, TikTok e Instagram con una sola llamada) o subir directo con la API después de pasar la auditoría.

### Cited Findings
- **Bloqueo en privado:** "todos los videos subidos vía videos.insert desde proyectos de API no verificados creados después del 28-jul-2020 quedan restringidos a modo privado". — [YouTube Data API videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert)
- **Cuota:** la referencia actual dice que `videos.insert` cuesta 1 unidad en un cupo aparte ("Video Uploads"), con un límite por defecto de **100 llamadas por día**. Páginas oficiales más viejas decían 100 o 1.600 unidades, y un blog dice que el cambio llegó en diciembre de 2025. Las fuentes no coinciden: hay que revisar la consola. — [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert); [determine quota cost](https://developers.google.com/youtube/v3/determine_quota_cost)
- **Auditoría:** para pedir más cuota o sacar la restricción hay que completar el "YouTube API Services - Audit and Quota Extension Form" y demostrar que se cumplen los términos de servicio. — [Quota and Compliance Audits](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits)
- **Upload-Post:** plan pago desde 24 USD/mes (16 USD/mes con pago anual) con posteos ilimitados, plan gratis de 10 subidas por mes y unas 22 plataformas (TikTok, Instagram, YouTube, LinkedIn, X y otras). No tiene reseñas verificadas en G2, Capterra ni Trustpilot (a junio de 2026). — [Upload-Post pricing](https://www.upload-post.com/pricing.md); [Upload-Post comparison](https://www.upload-post.com/pricing-comparison)
- **Ayrshare:** el plan más barato cuesta 149 USD/mes y no tiene plan gratis para siempre. Es más fuerte en analíticas y engagement. — [Ayrshare pricing](https://www.ayrshare.com/pricing.md); [Ayrshare vs Upload-Post](https://www.ayrshare.com/compare/upload-post-api-alternative/)
- El conector de Higgsfield que Agustín ya tiene trae herramientas para publicar en TikTok (`tiktok_connect`, `tiktok_prepare_publish`, `tiktok_publish_status`). Esto se observó en las herramientas disponibles en esta sesión, no en una fuente web.

### Inferences
- `publishAt` (la publicación programada nativa de YouTube) exige subir el video como `private` con fecha de publicación. Con un proyecto no auditado, el video quedaría privado para siempre, así que **la programación nativa por API recién sirve después de la auditoría**. Esto es conocimiento previo sobre la API, no verificado en esta búsqueda.
- 3 a 5 subidas por día están muy por debajo del límite de 100 subidas diarias.
- Lo recomendado para arrancar: **Upload-Post** (~24 USD/mes) para YouTube, TikTok e Instagram en paralelo, mientras se tramita la auditoría de la API propia. La otra opción es generar el video y que Agustín lo suba a mano y lo programe desde YouTube Studio, que es gratis y a 3 por día lleva unos 5 minutos.

### Gaps
- No se verificaron los precios 2026 de Buffer, Metricool ni Repurpose.io, ni si sus APIs publican Shorts.
- No hay un dato oficial y fechado que aclare la discrepancia sobre el costo de cuota de `videos.insert` (1 vs 100 vs 1.600 unidades).
- No se averiguó cuánto tarda hoy la auditoría.

---

## 6. Orquestación y dónde renderizar

### Takeaway
**El render tiene que correr donde haya Chrome completo y FFmpeg:** la PC de Agustín, un VPS o GitHub Actions. **No en Cloudflare Workers.** Claude Code escribe el guion y el HTML; las rutinas en la nube tienen un tope de 15 corridas por día en el plan Max, que alcanza para 5 videos diarios si se agrupan.

### Cited Findings
- **Rutinas de Claude Code** (lanzadas el 14-abr-2026): Pro tiene hasta 5 rutinas por día, **Max hasta 15** y Team/Enterprise hasta 25. Las corridas extra se pueden cobrar como uso adicional. Hay un reporte anterior (marzo de 2026, preview) de un límite de 3 en Max 5x. — [Introducing routines in Claude Code](https://claude.com/resources/articles/introducing-routines-in-claude-code); [docs scheduled tasks](https://code.claude.com/docs/en/web-scheduled-tasks); [GitHub issue #40124](https://github.com/anthropics/claude-code/issues/40124)
- Según DataCamp, en junio de 2026 hubo confusión porque se separaron las sesiones interactivas de las cargas automatizadas. — [DataCamp](https://www.datacamp.com/tutorial/claude-code-usage-limits)
- **Cloudflare Browser Rendering (ahora "Browser Run"):**
  - Plan gratis: 10 minutos de navegador por día y 3 navegadores concurrentes.
  - Plan pago: 10 horas por mes incluidas y después 0,09 USD por hora; 10 navegadores concurrentes incluidos y 2 USD por cada uno extra.
  - Las fuentes no coinciden sobre el tope de concurrencia (30 vs 120).
  - Fuentes: [Browser Run pricing](https://developers.cloudflare.com/browser-run/pricing/index.md); [Browser Run limits](https://developers.cloudflare.com/browser-run/limits/index.md)

### Inferences
- **Cloudflare:**
  - Los Workers no pueden ejecutar FFmpeg ni un Chromium propio.
  - Browser Run da un navegador remoto para screenshots, pero capturar 900 a 1.800 frames por video y codificarlos con FFmpeg no es práctico ahí. El plan gratis de 10 minutos por día ni alcanza para un video.
  - Cloudflare sirve para el disparador o cron, para guardar archivos (R2) y para los webhooks, no para renderizar.
- **Opciones de render, de la más simple a la más automática:**
  - **(a) La PC de Agustín:** costo 0. Claude Code local escribe el código y corre `npx hyperframes render`. La PC tiene que estar prendida.
  - **(b) GitHub Actions:** los runners Linux traen Chrome y FFmpeg instalables, así que un workflow puede renderizar y subir. Para repos privados hay minutos gratis por mes; el número 2026 no se verificó.
  - **(c) VPS de ~5-10 USD/mes:** con n8n + Docker de HyperFrames/Remotion, lo más robusto para correr todos los días.
  - **(d) Remotion Lambda:** ~0,02 USD por minuto renderizado, pero necesita AWS. Es demasiado complejo para alguien que no programa.
- El flujo recomendado para "varios por día" es **una sola rutina diaria de Claude Code que genere los 3 a 5 guiones y composiciones en lote**, haga commit al repo y que GitHub Actions o el VPS rendericen y publiquen. Así se usa 1 de las 15 corridas diarias.
- n8n self-hosted (que Agustín ya conoce) sirve como cron, para llamar al TTS y publicar vía Upload-Post. La parte creativa (el código HTML) conviene que la haga Claude.

### Gaps
- No se verificaron los precios 2026 del plan Max (100/200 USD por mes es conocimiento previo, no confirmado acá).
- Tampoco el consumo de tokens real de generar 5 composiciones por día dentro de los límites semanales de Max.
- No se verificaron los minutos gratis de GitHub Actions en 2026.

---

## 7. Proyectos open source para Shorts "faceless" automáticos

### Takeaway
**MoneyPrinterTurbo** es el proyecto más popular y activo (MIT, Windows, más de 100K estrellas), pero arma videos con stock de Pexels, voz y subtítulos, **no con animaciones HTML**. Para lo que busca Agustín, la mejor base es la plantilla oficial **template-tiktok de Remotion** o el plugin de HyperFrames.

### Cited Findings
- **MoneyPrinterTurbo:** licencia MIT; anda en Windows 10, macOS y Linux. La versión 1.3.3 (24-jul-2026) agregó vista previa de la voz, música opcional y control de velocidad de clips. Tiene ~101K estrellas según DEV y ~138,5K según explainx (4-nov-2026). No sirve para videos largos 16:9. — [DEV Community](https://dev.to/creeta/101k-stars-and-cant-do-long-form-moneyprinterturbos-limit-26jk); [explainx](https://explainx.ai/blog/moneyprinterturbo-github-trending-138k-stars-ai-short-video-generator-sponsors-terms-risks-2026)
- **ShortGPT:** licencia MIT, ~7,8K estrellas. Su ContentVideoEngine usa stock de Pexels. Conviene tomarlo como framework para forkear, no como app lista. No se encontró su estado de 2026. — [DEV Community](https://dev.to/creeta/101k-stars-and-cant-do-long-form-moneyprinterturbos-limit-26jk)
- **Remotion template-tiktok:** subtítulos animados con Whisper.cpp incluido. — [GitHub remotion-dev/template-tiktok](https://github.com/remotion-dev/template-tiktok)
- **HyperFrames:** forks comunitarios como "hyperframes-claude-video-editor" y guías "topic-to-video" para Windows. — [GitHub Pyasapanchi](https://github.com/Pyasapanchi/hyperframes-claude-video-editor); [autoae](https://autoae.online/blog/hyperframes-topic2video-windows-setup)

### Inferences
- Agustín no necesita un repo "faceless" completo: Claude Code + HyperFrames o Remotion + TTS ya cubren lo que hace MoneyPrinterTurbo y además permiten animaciones de código, que es lo que diferencia el canal.

### Gaps
- No se verificó el último commit de ShortGPT ni de otros repos tipo "AI shorts generator" (no había acceso a la API de GitHub).

---

## 8. Modelo de costos por video y por mes

### Takeaway
Con animaciones HTML y sin B-roll de IA, **el costo variable es de ~0,05-0,10 USD por video**. A 3 o 5 por día eso son **~5 a 15 USD por mes más las suscripciones** (Claude Max, que Agustín ya tiene, y opcionalmente Upload-Post a ~24 USD). Lo que dispara el costo es el B-roll de video con IA: de +45 a +960 USD por mes.

### Cited Findings (insumos)
- ElevenLabs: 0,10 USD/1K caracteres (Multilingual) y 0,05 USD/1K (Flash). — [ElevenLabs API pricing](https://elevenlabs.io/pricing/api)
- Remotion: gratis para individuos o menos de 4 personas; Automators 0,01 USD por render con mínimo de 100 USD/mes. Lambda ~0,02 USD por minuto. — [Remotion FAQ](https://www.remotion.dev/docs/license/faq); [Lambda cost example](https://www.remotion.dev/docs/lambda/cost-example)
- HyperFrames: Apache 2.0, 0 USD. — [GitHub](https://github.com/heygen-com/hyperframes)
- Kling ~0,07-0,11 USD/s; Veo 3.1 ~0,40 USD/s; Higgsfield ~0,045 USD por crédito. — [Atlas Cloud](https://www.atlascloud.ai/pl/blog/tips/2026-ai-video-api-face-off-comparing-price-fidelity-and-api-documentation); [invideo](https://invideo.io/blog/ai-video-model-pricing); [Higgsfield blog](https://higgsfield.ai/blog/higgsfield-pricing-explained)
- Upload-Post: 16-24 USD/mes; subir con la API de YouTube: 0 USD. — [Upload-Post](https://www.upload-post.com/pricing.md); [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert)
- Claude Max: 15 rutinas por día. — [Claude routines](https://claude.com/resources/articles/introducing-routines-in-claude-code)

### Inferences (cálculos propios; supuestos: Short de 45 s, ~800 caracteres de guion, 90 videos/mes a 3 por día y 150 a 5 por día)

**Costo por video (USD)**

| Rubro | Mínimo (todo local) | Recomendado | Con B-roll Kling (2×5 s) | Premium (Veo 3.1, 2×8 s) |
|---|---|---|---|---|
| Guion + código (LLM) | 0 (incluido en Claude Max) | 0 (Claude Max) | 0 | 0 |
| Voz (TTS) | 0 (Kokoro local) | 0,08 (ElevenLabs Multilingual) | 0,08 | 0,08 |
| Visuales | 0 (HTML) | 0 (HTML) | ~1,00 | ~6,40 |
| Música | 0 (Audio Library) | 0 | 0 | 0 |
| Subtítulos | 0 (whisper.cpp) | 0 | 0 | 0 |
| Render | 0 (PC propia) | 0 (PC/Actions) | 0 | 0 |
| Publicación | 0 (API YouTube o manual) | ~0,27 (Upload-Post 24 USD ÷ 90) | ~0,27 | ~0,27 |
| **Total por video** | **~0** | **~0,35** | **~1,35** | **~6,75** |

**Costo por mes (USD, sin contar Claude Max, que ya se paga)**

| Escenario | 3 por día (90 videos) | 5 por día (150 videos) |
|---|---|---|
| Mínimo (todo local, subida manual o API) | ~0 | ~0 |
| Recomendado (ElevenLabs + Upload-Post) | 7 + 24 = **~31** | 12 + 24 = **~36** |
| + VPS para render sin PC prendida | +5-10 → **~40** | **~45** |
| + B-roll Kling (2 clips de 5 s por video) | **~121** | **~186** |
| + B-roll Veo 3.1 (2 clips de 8 s por video) | **~607** | **~996** |
| Alternativa B-roll: plan Higgsfield Ultra (3.000 créditos ≈ 136 clips de Veo 3 Fast a 22 créditos) | 129 USD/mes (~1,5 clips por video a 3 por día) | no alcanza a 5 por día con 1 clip cada uno |
| Si se usa Remotion como empresa de 4 o más personas | +100 (mínimo Automators) | +100 |

- Si en lugar de la suscripción de Claude se usara la API de Claude para guion y código, habría un costo extra por video que **no se verificó** en esta investigación (ver Gaps).
- **Pipeline recomendado:**
  1. Una rutina diaria de Claude Code (o local, a mano) genera N guiones en español rioplatense y N composiciones HyperFrames en HTML.
  2. ElevenLabs genera la voz (clonada o argentina) con un script.
  3. whisper.cpp o los timestamps del TTS generan subtítulos por palabra.
  4. Se suma música de la Audio Library desde una carpeta local.
  5. Se renderiza con `npx hyperframes render` en la PC (al principio) o en GitHub Actions o un VPS (después).
  6. Se publica en YouTube, TikTok y Reels con Upload-Post (o con la API de YouTube una vez auditado el proyecto), programado con `publishAt` o desde el scheduler.
  7. Opcional: un clip gancho de Higgsfield o Kling, solo en algunos videos.
  - Remotion queda como alternativa si se necesitan las plantillas de subtítulos TikTok o Lambda.

### Gaps
- No se verificaron los precios de la API de Claude (por token) para el caso "sin suscripción".
- No se verificó el precio 2026 del plan Max ni cuántos tokens consume generar 5 composiciones por día.
- No hay datos medidos de tiempo de render por video en Windows.
- No se verificó el costo de los minutos de GitHub Actions para repos privados en 2026.
