#!/usr/bin/env bash
#
# criterio — curated/install.sh
#
# ─────────────────────────────────────────────────────────────────────────────
#  ESTE SCRIPT NO INSTALA NADA POR SÍ SOLO. A PROPÓSITO.
# ─────────────────────────────────────────────────────────────────────────────
#
#  Todo lo de abajo está COMENTADO. Si lo corres tal cual, no pasa nada:
#  imprime un recordatorio y sale con 0.
#
#  Es un menú para leer, no un instalador para ejecutar a ciegas. La idea es que
#  leas cada bloque, decidas cuáles quieres, y copies esas líneas a tu terminal.
#  Instalar siete skills de golpe no te da criterio; te da siete skills peleando
#  por el contexto de tu agente.
#
#  ── Qué NO hace este archivo ────────────────────────────────────────────────
#
#  NO vendoriza código ajeno. En este repo no hay una sola línea escrita por
#  otra persona, ni siquiera de los proyectos MIT. Cada comando de abajo es el
#  comando OFICIAL publicado por su autor, y descarga el código desde SU fuente,
#  bajo SU licencia, con SU atribución intacta.
#
#  Copiar archivos de terceros a este repo te obligaría a arrastrar avisos de
#  copyright, confundiría quién escribió qué, y quedaría desactualizado en dos
#  semanas. Enlazar es más honesto y más útil.
#
#  ── Antes de instalar cualquier cosa ────────────────────────────────────────
#
#  Los comandos cambian. La fuente de verdad es el README de cada autor, no este
#  archivo. Si algo falla, ve al repo original antes de abrir un issue aquí.
#
#  Contexto completo de cada recurso — por qué entra, qué hace, sus advertencias,
#  y la lista de lo que dejamos FUERA y por qué:  curated/README.md
#
#  Licencia de este script: MIT (c) 2026 Carlos Domínguez.
#  Licencia de lo que instalan los comandos: la de cada autor. Está anotada.
#

set -euo pipefail


# ═════════════════════════════════════════════════════════════════════════════
#  ANTES DE EMPEZAR — dos CLIs distintos que se parecen
# ═════════════════════════════════════════════════════════════════════════════
#
#  `skills`     → CLI genérico del ecosistema de agent skills. Instala skills de
#                 cualquier repo.  ej:  npx skills add <owner>/<repo>
#
#  `ui-skills`  → CLI propio de Julien Thibeaut. Es un ROUTER, otro binario.
#                 ej:  npx ui-skills start
#
#  No los confundas. Los dos existen, hacen cosas distintas.
#
#  Ojo con el alcance: `npx skills add` instala en `.claude/skills/` del
#  PROYECTO ACTUAL. Si quieres que aplique a todo, copia después a
#  `~/.claude/skills/`.


# ═════════════════════════════════════════════════════════════════════════════
#  1. hallmark — Nutlope (Hassan El Mghari) / Together AI · MIT
#     https://github.com/Nutlope/hallmark
# ═════════════════════════════════════════════════════════════════════════════
#
#  Skill anti-slop con cuatro verbos. Es la demo más directa: mismo brief con y
#  sin skill. Re-ejecuta el mismo comando para actualizar.
#
#  npx skills add nutlope/hallmark
#
#  Verbos, una vez instalada:
#    hallmark <brief>                  construir
#    hallmark audit <target>           puntúa, no edita
#    hallmark redesign <target>        rediseña preservando copy y estructura
#    hallmark study <screenshot|URL>   extrae el ADN de un sitio que admiras
#
#  Instalación manual, si prefieres ver qué copias:
#    copia skills/hallmark/SKILL.md + skills/hallmark/references/
#    a ~/.claude/skills/hallmark/


# ═════════════════════════════════════════════════════════════════════════════
#  2. emilkowalski/skills — Emil Kowalski · MIT
#     https://github.com/emilkowalski/skills
# ═════════════════════════════════════════════════════════════════════════════
#
#  7 skills de animación e interfaz. El movimiento es el punto más débil del
#  código generado por IA y este pack es el mejor material gratuito que hay.
#
#  npx skills@latest add emilkowalski/skills
#
#  Contiene: emil-design-eng · review-animations · improve-animations
#            find-animation-opportunities · animation-vocabulary
#            apple-design · pick-ui-library
#
#  OJO: las skills son GRATIS y MIT. El curso "Animations on the Web"
#  (animations.dev) es un producto aparte y de pago. No necesitas el curso para
#  usar las skills.


# ═════════════════════════════════════════════════════════════════════════════
#  3. impeccable — Paul Bakaus · Apache-2.0
#     https://github.com/pbakaus/impeccable  ·  https://impeccable.style
# ═════════════════════════════════════════════════════════════════════════════
#
#  Detector determinista: 46 reglas SIN LLM, con exit codes para checks de PR.
#  Ruta canónica (auto-detecta tu harness):
#
#  npx impeccable install
#
#  Alternativa dentro de Claude Code (esto NO va en bash, va en el prompt):
#    /plugin marketplace add pbakaus/impeccable
#    /plugin                       # instala "impeccable" de la lista
#
#  Expone 23 comandos. Son demasiados. En la práctica el 90% del valor está en:
#    /impeccable init        contexto de diseño ANTES del código (escribe PRODUCT.md)
#    /impeccable craft       flujo completo shape-then-build
#    /impeccable critique    revisión UX
#    /impeccable polish      pasada final
#
#  Atajos:  /impeccable pin audit   →  te crea  /audit


# ═════════════════════════════════════════════════════════════════════════════
#  4. frontend-design — Anthropic · LICENSE.txt en el directorio de la skill
#     https://github.com/anthropics/skills/tree/main/skills/frontend-design
# ═════════════════════════════════════════════════════════════════════════════
#
#  No hay comando de bash: se instala desde dentro de Claude Code.
#
#    /plugin marketplace add anthropics/claude-plugins-official
#    /plugin install frontend-design@claude-plugins-official
#
#  Es una skill de UNA PÁGINA de markdown, sin scripts ni references. Ese es el
#  punto didáctico: una skill es contexto bien escrito, no un programa.
#  Se auto-activa al pedir componentes o páginas; no tiene comandos slash.
#
#  NO la confundas con web-artifacts-builder (esa es para artifacts de claude.ai).


# ═════════════════════════════════════════════════════════════════════════════
#  5. ui-skills (router) — Julien Thibeaut (@ibelick) · MIT
#     https://www.ui-skills.com/  ·  https://github.com/ibelick/ui-skills
# ═════════════════════════════════════════════════════════════════════════════
#
#  El router. Enruta tu agente al set mínimo de skills útil para la tarea, en vez
#  de que instales quince y compitan por el contexto.
#
#  npx ui-skills start
#
#  Explorar el catálogo sin instalar nada:
#  npx ui-skills categories
#  npx ui-skills list --category motion
#  npx ui-skills get baseline-ui
#
#  Instalar SOLO baseline-ui — el checklist anti-slop del ecosistema.
#  Nota que aquí se usa el CLI genérico `skills`, no `ui-skills`:
#
#  npx skills add https://github.com/ibelick/ui-skills --skill baseline-ui


# ═════════════════════════════════════════════════════════════════════════════
#  6. interface-design — Damola Akinleye (@Dammyjay93) · MIT
#     https://github.com/Dammyjay93/interface-design
# ═════════════════════════════════════════════════════════════════════════════
#
#  Vía oficial, desde dentro de Claude Code:
#    /plugin marketplace add Dammyjay93/interface-design
#    /plugin menu              # instala "interface-design" y reinicia Claude Code
#
#  Vía CLI de skills (-g = global):
#  npx skills add https://github.com/dammyjay93/interface-design --skill interface-design --agent claude-code -g
#
#  A mano — ojo con la ruta real dentro del repo: es .claude/skills/, NO skills/
#  git clone https://github.com/Dammyjay93/interface-design
#  cp -r interface-design/.claude/skills/interface-design ~/.claude/skills/
#
#  Su eje MEMORY guarda las decisiones de diseño en .interface-design/system.md
#  y las recarga en cada conversación nueva. Es lo único del ecosistema que
#  ataca el drift entre sesiones — la limitación honesta #6 del README.


# ═════════════════════════════════════════════════════════════════════════════
#  7. web-animation-skills — iart-ai · MIT
#     https://github.com/iart-ai/web-animation-skills
# ═════════════════════════════════════════════════════════════════════════════
#
#  9 skills de GSAP, SVG, Lottie y animación web accesible.
#
#  npx skills add iart-ai/web-animation-skills
#
#  Como plugin de Claude Code:
#    /plugin marketplace add iart-ai/web-animation-skills
#
#  SOLO ESTE PACK. iart-ai publica 15 (TikTok, Manim, video, WebGL, mapas...);
#  los otros 14 te desvían del tema de UI.
#
#  El concepto que vale llevarse es el deliver-and-verify loop:
#  renderiza un frame → screenshot → verifica. Hacer que el agente inspeccione
#  su propio output en vez de asumir que salió bien. Transferible a cualquier
#  skill que escribas.


# ═════════════════════════════════════════════════════════════════════════════
#  OPCIONAL — cuelume · Daniel Belyi · MIT
#     https://github.com/Danilaa1/cuelume
# ═════════════════════════════════════════════════════════════════════════════
#
#  Sonidos de interacción sintetizados con Web Audio API. 14 sonidos, cero
#  archivos de audio, cero dependencias de runtime. ESM-only: require() NO sirve.
#
#  npm install cuelume
#
#  ADVERTENCIA HONESTA: proyecto de semanas, un solo autor. Demuéstralo,
#  disfrútalo, piénsalo dos veces antes de meterlo en producción de un cliente.


# ═════════════════════════════════════════════════════════════════════════════
#  SIN INSTALACIÓN — se abren en el navegador
# ═════════════════════════════════════════════════════════════════════════════
#
#  NameThatUI  ·  Argo  ·  gratuito       https://namethatui.com/
#    Diccionario visual de UI. Describes en coloquial, sale el nombre oficial
#    más un brief pegable para tu agente. Su sección /styles nombra y contrasta
#    los estilos visuales con 3-5 señales concretas de cada uno.
#
#  Kinetics  ·  ckissi  ·  MIT            https://kinetics.colorion.co/
#    117 micro-interacciones con física de resortes. DOS sliders: stiffness
#    (80-500, default 320) y damping (5-50, default 24). La masa se muestra
#    fija en 1.0 y NO es ajustable. Cada efecto sale en CSS, React y prompt.


# ═════════════════════════════════════════════════════════════════════════════
#  LO QUE NO ESTÁ AQUÍ, Y POR QUÉ
# ═════════════════════════════════════════════════════════════════════════════
#
#  Por licencia:
#    pixel-point/animate-text  — SIN archivo LICENSE (404 confirmado, la API
#                                devuelve license: null). Sin licencia explícita
#                                = todos los derechos reservados. No se puede
#                                recomendar para trabajo de clientes.
#    SceneAI                   — de pago ($29 y $49 USD/mes), sin tier gratuito.
#                                Un regalo no empieza con un muro de pago.
#
#  Por riesgo:
#    ui-ux-pro-max     — su "integración con el MCP de shadcn" no existe en el
#                        código; vive solo en la metadata de descubrimiento.
#    open-design       — instalación pesada (Node 24 + pnpm pinneado, o Docker),
#                        cientos de issues abiertos, README muy comercial.
#    21st.dev / Magic  — necesita API key; el free tier son 2 acciones al día
#                        SIN generación por IA.
#    facebook/astryx   — en Beta, y es un design system completo, no un kit de
#                        criterio. Excelente caso de estudio, tema equivocado.
#    hyperframes       — render de video desde HTML, no diseño de UI.
#
#  Detalle completo de cada exclusión:  curated/README.md
#
#  Y una nota de método: ninguno de estos criterios habla de popularidad. Las
#  estrellas son volátiles y no prueban calidad. Este repo no cita el número de
#  estrellas de nadie.


echo ""
echo "  criterio — curated/install.sh"
echo ""
echo "  Este script no instaló nada. Es correcto: está diseñado así."
echo ""
echo "  Ábrelo en tu editor, lee los 7 bloques, decide cuáles quieres y copia"
echo "  esas líneas a tu terminal. Instalar todo de golpe no te da criterio."
echo ""
echo "  Contexto de cada recurso, sus advertencias y la lista de exclusiones:"
echo "     curated/README.md"
echo ""

exit 0
