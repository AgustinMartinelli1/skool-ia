# Recursos curados

Regla dura de este repo: **`criterio` enlaza, nunca copia.**

No vas a encontrar aquí una sola línea de código de terceros. Ni siquiera de los
proyectos MIT. Vendorizar código ajeno te obliga a arrastrar el aviso de copyright,
confunde la atribución y envejece en dos semanas. Lo que sí encuentras es el
**comando oficial de cada autor**, su **licencia verificada** y una frase de por qué
entra.

Si un comando cambia, la fuente de verdad es el README del autor, no este archivo.

---

## Las 7 skills que sí entran

| # | Skill | Autor | Licencia | Comando oficial |
|:-:|---|---|---|---|
| 1 | **hallmark** | Nutlope (Hassan El Mghari) / Together AI | MIT | `npx skills add nutlope/hallmark` |
| 2 | **skills** (7 skills) | Emil Kowalski | MIT | `npx skills@latest add emilkowalski/skills` |
| 3 | **impeccable** | Paul Bakaus | Apache-2.0 | `npx impeccable install` |
| 4 | **frontend-design** | Anthropic | LICENSE.txt en el directorio de la skill | `/plugin marketplace add anthropics/claude-plugins-official`<br>`/plugin install frontend-design@claude-plugins-official` |
| 5 | **ui-skills** (router) | Julien Thibeaut (@ibelick) | MIT | `npx ui-skills start` |
| 6 | **interface-design** | Damola Akinleye (@Dammyjay93) | MIT | `/plugin marketplace add Dammyjay93/interface-design` |
| 7 | **web-animation-skills** | iart-ai | MIT | `npx skills add iart-ai/web-animation-skills` |

Instálalas en ese orden si vas a instalar varias: 1 y 3 son las que más cambian el
output inmediato; 5 es el router que te ayuda a decidir el resto.

---

### 1. hallmark — Nutlope / Together AI · MIT

<https://github.com/Nutlope/hallmark> · demo: <https://www.usehallmark.com>

```bash
npx skills add nutlope/hallmark   # re-ejecuta para actualizar
```

**Por qué entra.** Es la demo central de una clase de UI: mismo brief sin skill vs
con skill, y ves la diferencia al instante. Su objetivo declarado es exactamente el
tema: *"refuses the on-distribution defaults every LLM was trained into"*.

**Cómo se usa.** Cuatro verbos:

```
hallmark <brief>              construir
hallmark audit <target>       puntúa, no edita
hallmark redesign <target>    rediseña preservando copy y arquitectura de información
hallmark study <screenshot|URL>   extrae el ADN de un sitio que admiras
```

`audit` es el que sirve en clase para revisar el código feo que ya trajeron los
alumnos. `study` es el que enseña que un contrato se puede *extraer*, no solo
escribir.

**Anatomía, como material didáctico.** Un `SKILL.md` grande más un directorio
`references/` con archivos por dominio (`anti-patterns.md`, `slop-test.md`,
`typography.md`, `motion.md`, `microinteractions.md`, y subcarpetas `components/`,
`genres/`, `macrostructures/`, `themes/`, `verbs/`). Es el mejor ejemplo público de
"una skill es contexto bien organizado".

> **Nota de honestidad.** El README declara 57 slop-test gates; su propio archivo
> interno `references/slop-test.md` dice 58. Es una inconsistencia del repo. No
> cites el número — cita el mecanismo.

También corre dentro de proyectos existentes (detecta Astro, Next, Tailwind v4,
`tokens.json` en un pre-flight) y edita in-place respetando el stack; el
HTML + CSS autocontenido es el formato de sus páginas de ejemplo, no su única salida.

---

### 2. emilkowalski/skills — Emil Kowalski · MIT

<https://github.com/emilkowalski/skills>

```bash
npx skills@latest add emilkowalski/skills
```

**Quién es.** Design Engineer en Linear, antes en Vercel. Autor de Sonner y Vaul.

**Por qué entra.** El movimiento es el punto más débil del código generado por IA:
ease-in en entradas, 500ms donde van 150ms, animaciones en acciones de alta
frecuencia. Este repo destila criterio real en reglas ejecutables.

**Las 7 skills del pack:**

| Skill | Qué hace |
|---|---|
| `emil-design-eng` | La principal: animación más consejo de diseño |
| `review-animations` | Revisión estricta contra sus reglas |
| `improve-animations` | Audita todo el codebase en 8 categorías y escribe planes autocontenidos en `plans/` — nunca toca tu código |
| `find-animation-opportunities` | Dónde falta movimiento |
| `animation-vocabulary` | Cómo pedirle animaciones a una IA con el nombre correcto |
| `apple-design` | Principios de las charlas de WWDC traducidos a web |
| `pick-ui-library` | Qué librería elegir y por qué |

**Lo más valioso pedagógicamente** es `improve-animations`: el modelo caro audita y
escribe planes, un modelo barato los ejecuta. Es la arquitectura multi-agente de La
Forja, en un repo público que puedes leer.

> **Dos advertencias.** (a) Las skills son gratis y MIT; el curso *Animations on the
> Web* de animations.dev es aparte y de pago — no confundas una cosa con la otra ni
> presentes el curso como necesario. (b) `npx skills add` instala en `.claude/skills`
> del **proyecto actual**. Si lo quieres global, cópialo a `~/.claude/skills/`.

---

### 3. impeccable — Paul Bakaus · Apache-2.0

<https://github.com/pbakaus/impeccable> · docs: <https://impeccable.style>

```bash
npx impeccable install    # ruta canónica: auto-detecta el harness
```

En Claude Code también sirve la vía de marketplace:

```
/plugin marketplace add pbakaus/impeccable
/plugin        # instala "impeccable" de la lista
```

**Quién es.** Paul Bakaus, creador original de jQuery UI, ex-Developer Advocate en
Google.

**Por qué entra.** Es el detector determinista: **46 reglas sin LLM**, con exit codes
para usar en checks de PR. Ahí está la lección — cuando una regla es numérica, el
agente no la puede discutir. Es exactamente la tesis detrás de `gate.mjs`, pero
hecha por alguien más y contra su propio criterio en vez del tuyo.

`/impeccable init` escribe `PRODUCT.md` (audiencia, brand voice, anti-references) y
opcionalmente `DESIGN.md`. O sea: contexto de diseño **antes** del código. Misma
tesis que `criterio`, implementación distinta — vale la pena que compares las dos.

**Advertencia útil.** Expone 23 comandos. Son demasiados para memorizar; en la
práctica el 90% del valor está en `init` + `craft` + `critique` + `polish`. Con
`/impeccable pin audit` te creas el atajo `/audit`.

No es exclusivo de Claude Code: soporta varios harnesses. Y no te elimina el slop —
lo reduce.

---

### 4. frontend-design — Anthropic

<https://github.com/anthropics/skills/tree/main/skills/frontend-design>

```
/plugin marketplace add anthropics/claude-plugins-official
/plugin install frontend-design@claude-plugins-official
```

**Licencia:** el directorio de la skill incluye su propio `LICENSE.txt`. Revísalo
antes de reutilizar contenido; el repo raíz no declara una licencia SPDX estándar.

**Por qué entra.** Es el mejor ejemplo de que **una skill es contexto bien escrito,
no un programa**. Es deliberadamente corta: una sola página de markdown, sin
scripts, sin archivos de referencia. Y aun así cambia el output, porque obliga al
agente a comprometerse con una dirección estética extrema (brutalmente minimal,
caos maximalista, retro-futurista, orgánico, lujo, editorial, art déco, industrial)
en vez de promediar, más cinco ejes de ejecución: tipografía, color y tema, motion,
composición espacial, y fondos/detalles visuales.

Se auto-activa cuando pides construir componentes o páginas. No tiene comandos slash.

> **No la confundas con `web-artifacts-builder`**, que es para artifacts
> multi-componente de claude.ai con React/Tailwind/shadcn. Hay un issue abierto en
> el propio repo de Anthropic pidiendo que aclaren la diferencia. Y no cites número
> de versión: el `plugin.json` no declara una.

---

### 5. ui-skills — Julien Thibeaut · MIT

<https://www.ui-skills.com/> · <https://github.com/ibelick/ui-skills>

```bash
npx ui-skills start                    # el router: enruta al set mínimo útil para tu tarea
npx ui-skills categories
npx ui-skills list --category motion
npx ui-skills get baseline-ui
```

Instalación directa de una sola skill (ojo: el CLI genérico `skills` es un binario
distinto de `ui-skills`):

```bash
npx skills add https://github.com/ibelick/ui-skills --skill baseline-ui
```

**Por qué entra.** Es el mapa del ecosistema, hecho por el autor de prompt-kit y
motion-primitives. Su registro cubre 182 entradas, incluidas las skills de
Anthropic, MengTo, Emil Kowalski, shadcn-ui, antfu, Vercel Labs y Addy Osmani.
El sitio expone `/llms.txt` y `/skills/registry.txt` para que el propio agente
navegue el catálogo.

**La joya es `baseline-ui`**, que se describe literalmente como *"Quickly deslop UI
code"*. Su contenido es una lista de MUST/NEVER accionables y demostrables:
`h-dvh` en vez de `h-screen`, animar solo `transform` y `opacity` y jamás
`width`/`height`/`top`/`left`, nunca pasar de 200ms en feedback de interacción,
ease-out en entrada, respetar `prefers-reduced-motion`, `text-balance` en headings y
`text-pretty` en párrafos, `tabular-nums` en datos, `aria-label` obligatorio en
botones de solo icono, `AlertDialog` para acciones destructivas.

Es el checklist anti-slop del ecosistema con nombre propio. Léelo al lado de
`checklists/ui-review.md` de este repo y verás que coinciden en casi todo — eso es
buena señal para los dos.

---

### 6. interface-design — Damola Akinleye · MIT

<https://github.com/Dammyjay93/interface-design>

```
/plugin marketplace add Dammyjay93/interface-design
/plugin menu        # instala "interface-design" y reinicia Claude Code
```

Alternativa vía CLI de skills:

```bash
npx skills add https://github.com/dammyjay93/interface-design --skill interface-design --agent claude-code -g
```

A mano, ojo con la ruta real dentro del repo (es `.claude/skills/`, no `skills/`):

```bash
git clone https://github.com/Dammyjay93/interface-design
cp -r interface-design/.claude/skills/interface-design ~/.claude/skills/
```

**Por qué entra.** Tres ejes: *craft* (jerarquía visual con un "approval bar"),
*memory* y *enforcement* (`/interface-design:audit` más checkpoints que obligan a
declarar depth, surfaces, borders y spacing antes de escribir cada componente).

**El eje *memory* es lo único del ecosistema que ataca el drift entre sesiones**:
guarda las decisiones de diseño en `.interface-design/system.md` y las recarga
automáticamente en cada conversación nueva. Es la limitación honesta #6 del README
de `criterio`, resuelta por alguien más. Vale la pena mirarlo.

---

### 7. web-animation-skills — iart-ai · MIT

<https://github.com/iart-ai/web-animation-skills>

```bash
npx skills add iart-ai/web-animation-skills
```

Como plugin de Claude Code:

```
/plugin marketplace add iart-ai/web-animation-skills
```

**Por qué entra — y por qué solo este pack.** iart-ai publica 15 packs de motion
(TikTok, Manim, video, WebGL, mapas, ecommerce). Para una clase de UI el relevante
es **uno**: `web-animation-skills`, con 9 skills de GSAP, SVG, Lottie y animación
web accesible. Los otros 14 te desvían del tema.

**El concepto que vale llevarse** es el *deliver-and-verify loop*: renderiza un
frame → toma screenshot → verifica. O sea, hacer que el agente **inspeccione su
propio output** en vez de asumir que salió bien. Eso es transferible a cualquier
skill que escribas, animes o no.

> Contexto para que decidas informado: los packs son el marketing open source de
> iart.ai, un producto comercial de motion con IA, y los enlaces del README llevan
> UTM. La licencia MIT es real y el código es útil; solo conviene saber de dónde
> viene. Detalle técnico: la rama por defecto del hub es `master`, no `main` — los
> enlaces a `raw.githubusercontent.com/.../main/` dan 404.

---

## Recursos de navegador — cero instalación

No son skills. No se instalan. Se abren en una pestaña y se usan con las manos.
Son, en la práctica, los dos que más rápido cambian el output de un alumno.

### NameThatUI — Argo · gratuito

<https://namethatui.com/>

Diccionario visual de UI. Describes la cosa en coloquial —"los puntitos debajo del
carrusel"— y te devuelve el **nombre oficial**, el símbolo de API y un **brief listo
para pegarle a tu agente**. Buscador con Cmd+K. Cada entrada trae demo en vivo,
anatomía y explicación en lenguaje llano.

**Por qué importa tanto.** El vocabulario es la causa raíz número uno de la UI
genérica: si no sabes cómo se llama lo que quieres, pides "un menú bonito" y el
modelo te devuelve el promedio de todos los menús. El ciclo que enseña es:
veo algo → NameThatUI me da el nombre → se lo pido por su nombre → deja de ser
genérico.

Su sección **/styles** ("Name That Vibe") es un atlas de estilos que nombra y
contrasta Skeuomorphism, Neumorphism, Glassmorphism, Liquid Glass, Web Brutalism,
Neobrutalism, Y2K, Frutiger Aero y Flat Design, con 3–5 señales concretas de cada
uno (Neobrutalism: contornos negros gruesos, sombras duras desplazadas, bloques de
color plano saturado).

Su metodología declarada (/methodology) verifica cada término contra Apple HIG y su
Developer Documentation para SwiftUI/AppKit/UIKit, contra WAI-ARIA / ARIA APG / WCAG
para semántica y accesibilidad, y contra WHATWG HTML / MDN para la plataforma web —
manteniendo el nombre atado a su plataforma en vez de fingir vocabulario universal.

Gratis, sin muro de pago, financiado con patrocinio. Independiente: no está afiliado
ni respaldado por Apple, W3C ni MDN. Sin MCP, sin CLI, sin skill: la integración con
Claude Code es humana, copiando el brief.

> Esta es la pieza que inspiró la skill propia `ui-vocabulary` de este repo.
> NameThatUI es en inglés y vive en el navegador; `ui-vocabulary` hace lo mismo
> offline, en español y dentro del agente. Usa las dos.

### Kinetics — ckissi · MIT

<https://kinetics.colorion.co/> · <https://github.com/ckissi/kinetics>

Galería de **117 micro-interacciones basadas en física de resortes** (spring physics)
en vez de curvas de easing de duración fija. Tres categorías de 39 efectos cada una:
*Interaction & Input*, *Feedback & State* y *Surface & Motion*.

Ajustas dos sliders y ves el readout en vivo antes de copiar:

- `stiffness` — rango 80–500, default 320
- `damping` — rango 5–50, default 24

> La masa se muestra fija en **1.0** en el readout y **no es ajustable**. Son dos
> sliders, no tres.

Cada efecto se entrega en **tres formatos con pestañas**: CSS, React y un prompt de
IA listo para pegar. Ejemplo real: el efecto *Card Resize* entrega
`transition: height 0.5s cubic-bezier(0.34, 1.56, 0.64, 1)`, el componente React
equivalente, y un prompt que dice explícitamente *"Pure CSS transitions — no JS
height measurement, no max-height hacks"*.

Licencia MIT. El repo es un sitio Astro que puedes clonar y correr local
(`npm install && npm run dev`, localhost:4321), pero **no se distribuye como paquete
npm**: el uso previsto es copiar el snippet. Parte de la familia Colorion, la suite
de herramientas del mismo autor.

---

## Pulido opcional

### cuelume — Daniel Belyi · MIT

<https://www.npmjs.com/package/cuelume> · <https://github.com/Danilaa1/cuelume>

```bash
npm install cuelume
```

Sonidos de interacción sintetizados en vivo con Web Audio API. Cero archivos de
audio, cero dependencias de runtime. No es un motor de audio: es una **paleta curada
de 14 sonidos** (chime, sparkle, droplet, bloom, whisper, tick, press, release,
toggle, success, error, page, loading, ready).

```html
<button data-cuelume-press data-cuelume-release>Guardar</button>
<a data-cuelume-hover="tick">Ver más</a>
```

```js
import { bind } from "cuelume";
bind();                       // una vez, y listo
// o imperativo:
import { play } from "cuelume";
play("success");
```

Defaults sensatos: hover throttleado a 1 cada 150ms, requiere puntero fino (no
dispara en touch), un solo `AudioContext` lazy, SSR-safe, y `play()` es no-op
silencioso si Web Audio está bloqueado. En React: `useEffect(() => { bind(); }, [])`.

Es ESM-only — `require()` **no** está soportado.

**Por qué está aquí.** Es la dimensión que el agente nunca propone por sí solo, y es
el ejemplo perfecto de la lección de accesibilidad: la app es dueña del setting,
cuelume solo lo aplica (no lee ni escribe storage). Emparéjalo con
`prefers-reduced-motion`.

> **Advertencia honesta:** es un proyecto de semanas y de un solo autor. Pruébalo,
> demuéstralo, disfrútalo — piénsalo dos veces antes de meterlo en producción de un
> cliente.

---

## Qué dejamos fuera y por qué

Esta sección es la mitad del valor de este archivo. Una lista de links que solo
suma es fácil de escribir; decir qué **no** te conviene instalar, y por qué, es lo
que cuesta.

### Excluidos por licencia

| Recurso | Motivo |
|---|---|
| **pixel-point/animate-text** | **Sin archivo LICENSE.** El 404 está confirmado y la API de GitHub devuelve `license: null`. Sin licencia explícita significa "todos los derechos reservados" por defecto — no se puede recomendar para trabajo de clientes. Agravante: un solo día de actividad registrada (23–24 abr 2026) y tres meses sin tocarse. Es una pena, porque el catálogo de specs de animación de texto se ve bien hecho. Si el autor le pone una licencia, entra. |
| **SceneAI** | Producto de pago propietario ($29 y $49 USD/mes, ambos con 1 asiento). **No hay tier gratuito.** Regalar un enlace a un muro de pago no es un regalo. Sirve como mención de 30 segundos en clase para mostrar la *anatomía* de un prompt largo — que son 15–30 líneas describiendo layout, tipografía, movimiento y paleta, no "hazme una landing bonita" — pero nunca dentro de este repo. Y no tiene MCP ni CLI ni skill: el flujo es copiar y pegar a mano. |
| **Cualquier copia de archivos de terceros** | Aunque sean MIT. Vendorizar te obliga a mantener el aviso de copyright, envejece en semanas y confunde la atribución. Los comandos oficiales en `install.sh` son más honestos y más útiles. |

### Excluidos por riesgo de vender humo

| Recurso | Motivo |
|---|---|
| **ui-ux-pro-max** | Su popularidad es desproporcionada frente a su peso técnico. Peor: su anunciada "integración con el MCP de shadcn" **no existe** — la frase vive solo en la metadata de descubrimiento del skill, sin una sola línea de implementación en el cuerpo, y el README oficial ni la menciona. Su valor real son tablas de datos consultables (estilos, paletas, pares tipográficos), no criterio — y el criterio es lo que enseña la clase. Máximo: una mención de contraste. |
| **nexu-io/open-design** | Impresionante como demo en pantalla y su idea (`DESIGN.md` como contrato de marca, export a PPTX/PDF que un cliente acepta) coincide con la tesis de este repo. Pero: crecimiento de estrellas con un ratio anómalo, cientos de issues abiertos, README fuertemente comercial (nube de pago, programa "Fellow"), y una instalación pesada (Node 24 + pnpm pinneado, o Docker). **No lo metas en un repo que tu comunidad va a instalar.** Muéstralo ya corriendo, no lo instales en vivo. |
| **21st.dev / Magic MCP** | Requiere API key, y el free tier son 2 acciones al día **sin** generación por IA. Un regalo no debe empezar con un cobro ni con un vendor lock-in. Sirve en clase como contraejemplo honesto — genera precisamente el look shadcn/Tailwind que todo el mundo reconoce como "hecho por IA" — pero no en el repo. |
| **facebook/astryx** | Está en Beta, y sobre todo: es un **design system completo**, no un kit de criterio. Se desvía del tema y agrega peso. Es un caso de estudio excelente para otra clase ("cómo hacer que el agente use TU design system en vez de inventar", con el truco del script en `package.json` para invocar el CLI de forma confiable), y por eso va como enlace en `docs/99-fuentes.md`, no como recurso instalable aquí. |
| **Los otros 14 packs de iart-ai** | TikTok, Manim, video, WebGL, mapas, ecommerce. Solo entra `web-animation-skills`. Los demás desvían del tema de UI. |
| **hyperframes** | No es diseño de UI: es render de video desde HTML. Nada que ver con este bloque. |

### Una regla que puedes reusar

Antes de meter una skill de terceros en un repo que tu comunidad va a instalar,
pregúntate cuatro cosas:

1. **¿Tiene archivo LICENSE?** Si no, es "todos los derechos reservados". Fuera.
2. **¿Puede el alumno usarla completa sin pagar?** Si el valor real está tras un
   muro, no es un regalo.
3. **¿Lo que promete existe en el código?** Busca la implementación, no la
   descripción.
4. **¿Se instala en menos de un minuto?** Si necesita Node pinneado o Docker, va
   como demo, no como dependencia.

Ninguna de las cuatro habla de popularidad. Las estrellas son volátiles y no prueban
calidad: este repo no cita el número de estrellas de nadie, incluido el suyo.
