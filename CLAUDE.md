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
  Faltan los zips de skills que nombran las guías (whatsapp-saas-meta-skills-v1.2, meta-business-verification).
- Mi primer cliente (prospección en Maps, landing de muestra, script y cierre) → `materiales/mi-primer-cliente/`,
  skills `landing-negocio`, `script-venta` y `cerrar-venta` instalados; resumen en `notas/mi-primer-cliente.md`.
- Anuncios con IA (Claude + Meta Ads, "Marketing Machine") → `materiales/anuncios-con-ia/` (transcripción completa,
  guías de las Fábricas de Videos y Gráficos), skill `todo-es-un-anuncio`; resumen en `notas/anuncios-con-ia.md`.
  Kits aparte: github.com/benjacord/mm-kit-videos y mm-kit-graficos.
- Crear agentes en Cloudflare + OpenRouter ("La Forja") → skill `crear-agente-imperio` instalado; info en
  `materiales/crear-agente-imperio/`. El skill pide tuteo, pero con Agustín seguir en rioplatense.

Las compus del usuario son Windows con Windows PowerShell 5.1: no usar `&&` ni `VAR=valor comando` en los comandos que le paso.
