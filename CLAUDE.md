# Contexto para Claude

Repo personal de Agustín para un curso de Skool sobre IA, cloud y creación de servicios/proyectos con IA.
Se usa desde dos computadoras y desde Claude Code en la nube. Responder en español rioplatense.

## Objetivo
Ayudar a cursar más fácil: guardar y ordenar los materiales que va pasando, resumir clases,
convertir lo que enseña el curso en skills/agentes reutilizables y construir los proyectos.

## Convenciones
- Materiales del curso → `materiales/<tema>/` (nombres en minúscula-con-guiones), listados en `materiales/README.md`.
- Apuntes → `notas/<tema>.md`, empezando con un resumen de 5 líneas.
- Cada proyecto en su carpeta en `proyectos/<nombre>/` con su propio README.
- Kits de terceros copiados sin `.git` en `kits/<nombre>/`; no modificarlos (las mejoras van en el proyecto que los use).
- Si el curso entrega un skill, prompt de sistema o agente: guardar el original en `materiales/`
  y la versión usable en `.claude/skills/<nombre>/SKILL.md` o `.claude/agents/<nombre>.md`.
- Nunca commitear videos, `.env`, API keys ni la carpeta `.perfil-navegador`.
- Al terminar cambios: commit con mensaje en español y push.

## Herramientas
- `herramientas/descargar-videos/descargar.py`: baja videos de Skool (Mux/Loom/YouTube/Vimeo/Wistia)
  con yt-dlp + Playwright usando la sesión del navegador. Se corre en la compu del usuario
  (necesita su login), no en la nube.

## Registro del curso
Comunidad: **Imperio Agéntico** (skool.com/imperio).
- Curso "Dashboard Agentes de Whatsapp" → proyecto `proyectos/whatsapp-saas/` (instalación en curso).
- Curso "CRM Omnicanal - IG, FB, WA, Voz, Web y Email" (20 clases) → videos descargados.
- Meta Tech Provider (WhatsApp Cloud API, coexistencia) → `materiales/meta-tech-provider/`, resumen en `notas/meta-tech-provider.md`.
  Skills whatsapp-meta-app-review y whatsapp-saas-meta-infra instalados (salen de vocero-crm-ajolote);
  falta meta-business-verification y whatsapp-app-review-video.
- Mi primer cliente (prospección en Maps, landing de muestra, script y cierre) → `materiales/mi-primer-cliente/`,
  skills `landing-negocio`, `script-venta` y `cerrar-venta` instalados; resumen en `notas/mi-primer-cliente.md`.
- Anuncios con IA (Claude + Meta Ads, "Marketing Machine") → `materiales/anuncios-con-ia/` (transcripción completa,
  guías de las Fábricas de Videos y Gráficos), skill `todo-es-un-anuncio`; resumen en `notas/anuncios-con-ia.md`.
  Kits aparte: github.com/benjacord/mm-kit-videos y mm-kit-graficos.
- Repos de Carlos Domínguez (profesor) → catálogo en `materiales/repos-carlos-dominguez.md`: skills en `.claude/skills/`,
  kits chicos en `kits/`, apps grandes se clonan con `herramientas/clonar-apps-carlos.ps1`. Objetivo: armar un SaaS a futuro.
- Masterclasses de los miércoles (n8n kit, agente Cloudflare 5 USD, cobro WhatsApp oct-2026) → `materiales/masterclasses/`,
  resumen en `notas/masterclasses.md`. Falta el skill "WhatsApp Doctor" y la calculadora de costos.
- Análisis (dic-2026): Shorts con HTML + Claude para monetizar → `notas/youtube-shorts-html-analisis.md`
  (notas de investigación en `research_notes/`). Conclusión: 1.000 USD mes 1 por AdSense no es realista; vender Shorts a negocios sí.
- Proyecto `proyectos/shorts-top3/`: Shorts "Top 3 del día" en HTML (reportero animado Tomi, voz es-AR Edge TTS,
  render Playwright+ffmpeg, subida por YouTube Data API). La rutina diaria sigue `RUTINA.md`. Falta: client_secret.json en la PC.
- Shorts virales educativos (metodología faceless + animación por código) → `materiales/shorts-virales/`,
  skills `faceless-shorts-scriptwriter` (guion Hook·Build·Explain·Payoff con contador de palabras) y
  `higgsfield-code-video-pipeline-v2` (guion → video 2D-en-3D / 8-bit / 3D, voz+assets Higgsfield) instalados.
  Hay conector de **vidIQ** disponible (research de YouTube; se conecta desde la tarjeta Connect o `/mcp`).
- Proyecto `proyectos/webs-automaticas/` ("Ancla Studio"): muestras de webs para negocios con web vieja + mail de propuesta.
  Prueba dic-2026: 3 Rosario (USD 250) + 3 Miami (USD 600), borradores en Gmail. Demos en ancla-studio-demos.netlify.app.
  Panel "Antes y después": https://claude.ai/artifact/BT3uqCwiQJbfDq4uHUjNzf (db colección `negocios`: estado, veredicto, puntajes).
- Diseño: agente `.claude/agents/director-de-arte.md` + `herramientas/revision-visual/capturar.py` para juzgar todo lo visual
  (¿mejor que lo anterior?). Skills de diseño instalados: higgsfield-website-skill, hf-clothing, logo-vector-redraw.
- Crear agentes en Cloudflare + OpenRouter ("La Forja") → skill `crear-agente-imperio` instalado; info en
  `materiales/crear-agente-imperio/`. El skill pide tuteo, pero con Agustín seguir en rioplatense.

Las compus del usuario son Windows con Windows PowerShell 5.1: no usar `&&` ni `VAR=valor comando` en los comandos que le paso.
Ruta del repo en su PC: `C:\Users\marti\Desktop\saas skool git\skool-ia` (tiene espacios: siempre entre comillas).
El Escritorio real puede estar en OneDrive (`C:\Users\marti\OneDrive\Escritorio`): no usar `GetFolderPath('Desktop')`.
