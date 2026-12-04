# Shorts virales educativos (metodología + skills)

Metodología para generar Shorts tipo "faceless" de alta retención (ciencia,
cómo funcionan las cosas, historia) con guion fuerte + animación por código, y
los dos skills que la implementan. Se cruza con el proyecto
`proyectos/shorts-top3/`.

## Originales (sin modificar)
- `faceless-shorts-scriptwriter.skill` — bundle (ZIP) del skill de guionado.
- `higgsfield-code-video-pipeline-v2-skill.md` — skill del pipeline de video.

## Versiones usables (instaladas)
- `.claude/skills/faceless-shorts-scriptwriter/` — SKILL.md + `references/`
  (examples, story-shapes) + `scripts/count_words.py`.
- `.claude/skills/higgsfield-code-video-pipeline-v2/SKILL.md`.

## Qué hace cada skill
- **faceless-shorts-scriptwriter** — flujo guiado: 5 ideas chequeadas (verdad +
  apto para publicar) → pregunta cuál → pregunta duración (45/61/90 s) → guion
  en estructura **Hook · Build · Explain · Payoff**, adaptado al estilo visual y
  con un contador de palabras (`count_words.py`) para clavar los segundos. Si hay
  un conector de YouTube (vidIQ) usa data de demanda y *outliers*.
- **higgsfield-code-video-pipeline-v2** — de un guion a un Short terminado:
  elige estilo (2D en mundo 3D / 8-bit por código / 3D completo), arma escenas
  por código, usa Higgsfield para voz y assets, renderiza vertical 1080×1920 @30fps
  y revisa el video final. No publica solo.

## Reglas clave de la metodología
- **Duración**: apuntar a ~61 s (no es requisito de plataforma), gancho cada ~10 s.
- **Estilos**: 2D que mira a cámara dentro de mundo 3D · 8-bit generado por código
  (cero imágenes externas) · 3D completo. La cámara nunca estática.
- **Monetización/calidad**: contenido propio y original (YouTube penaliza el
  copy-paste); la etiqueta IA no baja la monetización si es original; medir el
  canal con consistencia (mínimo ~10 videos), no por un solo video.

## Research de YouTube con vidIQ
Hay conector de **vidIQ** disponible (se conecta desde la tarjeta Connect / `/mcp`).
Ambos skills lo aprovechan para elegir temas con data (`keyword_research`,
`outliers`, `trending_videos`) en vez de a ojo.
