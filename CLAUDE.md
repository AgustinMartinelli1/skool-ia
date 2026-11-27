# Contexto para Claude

Repo personal de Agustín para un curso de Skool sobre IA, cloud y creación de servicios/proyectos con IA.
Se usa desde dos computadoras y desde Claude Code en la nube. Responder en español rioplatense.

## Objetivo
Ayudar a cursar más fácil: guardar y ordenar los materiales que va pasando, resumir clases,
convertir lo que enseña el curso en skills/agentes reutilizables y construir los proyectos.

## Convenciones
- Materiales del curso → `materiales/<NN-modulo>/` (nombres en minúscula-con-guiones).
- Apuntes → `notas/<NN-modulo>/<NN-clase>.md`, empezando con un resumen de 5 líneas.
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

Las compus del usuario son Windows con Windows PowerShell 5.1: no usar `&&` ni `VAR=valor comando` en los comandos que le paso.
