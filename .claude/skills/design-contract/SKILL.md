---
name: design-contract
description: Crea el contrato de diseño de un proyecto antes de escribir el primer componente. Corre una entrevista de 8 preguntas, elige un preset visual, y escribe brand.json, voice.json, motion.json y COMPONENT_RULES.md (y compila brand.css). Úsala cuando el usuario diga "quiero que se vea bien", "hazme una landing bonita", "define la marca", "crea el design system", "no quiero que se vea hecho por IA", "arranca el proyecto de UI", "design contract", "brand guidelines", "set up the design system", "make it look good", o cuando pida generar UI sin que exista brand.json en el proyecto.
---

# design-contract

Genera el contrato de diseño de un proyecto: cuatro archivos que el agente lee **antes** de escribir cualquier componente.

## Por qué existe

Un modelo de lenguaje sin contrato no elige: promedia. Devuelve la mediana estadística de todo lo que vio en entrenamiento, y esa mediana tiene tells reconocibles (Inter, índigo, radio de 16px en todo, hero centrado, tres tarjetas). Eso no es falta de capacidad: es falta de criterio, y el criterio se escribe, no se pide.

Esta skill convierte adjetivos ("moderno", "limpio", "premium") en datos verificables: seis ejes numéricos, hex con nombre, reglas con número. Lo que un humano puede discutir y una máquina puede revisar.

## Qué produce

| Archivo | Quién lo lee | Qué contiene |
|---|---|---|
| `brand.json` | el agente y `gate.mjs` | identidad, arquetipo, los 6 ejes, tokens, reglas de componente, anti-slop, validación |
| `voice.json` | el agente cuando escribe copy | idioma y dialecto, ejes de tono, palabras prohibidas y seguras, estilo de CTA |
| `motion.json` | el agente cuando anima | personalidad, duraciones, curvas, props seguras e inseguras, reglas |
| `COMPONENT_RULES.md` | el agente y el humano | las reglas anteriores en prosa, por componente |

Además, `node scripts/tokens.mjs` compila `brand.json` a `brand.css` con tokens en tres niveles (primitivos, semánticos, de componente). El CSS es **generado**: no se edita a mano.

## Procedimiento

### Paso 0 — Reconocer el terreno

1. Busca en la raíz del proyecto: `brand.json`, `voice.json`, `motion.json`, `COMPONENT_RULES.md`.
2. Si ya existen, **no los sobrescribas**. Di qué encontraste y ofrece tres caminos: revisar y ajustar campos concretos, extender con lo que falte, o empezar de cero con respaldo previo (`brand.json.bak`).
3. Si el proyecto ya tiene UI escrita, léela por encima (paleta usada, fuentes cargadas, radios) para poder proponer valores en vez de preguntar todo desde cero.
4. Detecta el stack (Tailwind, CSS plano, CSS modules, styled-components). Solo afecta la salida de `brand.css` y las notas de `COMPONENT_RULES.md`; las decisiones de las secciones de identidad, postura, color, tipografía y forma son agnósticas al stack.

### Paso 1 — Correr la entrevista

Lee `references/interview.md` y sigue las 8 preguntas **en orden**.

Reglas de la entrevista:

- Una pregunta por turno. No lances las ocho de golpe.
- Cada pregunta lleva opciones concretas y una opción "otra". Nadie sabe responder "¿cómo quieres que se sienta?" en abstracto.
- Si el usuario responde con un adjetivo ("moderno"), no lo aceptes tal cual: tradúcelo a ejes y confírmalo. "Moderno para ti, ¿es Linear —denso, frío, sin adornos— o es Monocle —aire, tipografía protagonista, papel?"
- Si el usuario dice "elige tú", elige, **di qué elegiste y por qué en una línea**, y sigue. No te detengas a pedir permiso.
- Máximo dos repreguntas por pregunta. Si a la tercera no hay claridad, decide con el preset y anótalo en `generation_notes` como decisión provisional.

### Paso 2 — Elegir preset y ajustar los 6 ejes

Lee `references/presets.md`.

1. Propón el preset más cercano a lo que dijo el usuario, con su marca de referencia.
2. Muestra los seis ejes del preset como tabla, con su valor 1–5.
3. Pide **como máximo dos ajustes**. Los presets están calibrados; mover los seis ejes a mano produce ruido, no personalidad.
4. Por cada eje escribe **una frase de justificación**. Sin la frase, el número es un dado. La frase es lo que obliga a decidir.

Los seis ejes son `density`, `expression`, `geometry`, `warmth`, `editoriality`, `materiality`, siempre de 1 a 5. Sustituyen a todos los adjetivos: cuando el usuario diga "más limpio", tu trabajo es preguntarle si eso es `density` más bajo o `expression` más baja, porque no son lo mismo.

### Paso 3 — Elegir arquetipo y derivar sus restricciones

Del arquetipo elegido (ver la tabla en `references/presets.md`) deriva tres cosas:

- `ui_translation`: una frase de cómo se ve ese arquetipo en pantalla.
- `allowed_behaviors[]`: lo que este producto sí puede hacer.
- `forbidden_behaviors[]`: lo que este producto no hace nunca.

El arquetipo no es decoración: **restringe**. Un *Sage* con `hype` arriba de 1 en `voice.json` es incoherente y el gate lo marca. Si el usuario pide ambas cosas, dile que están en conflicto y hazlo elegir.

El gate tiene reglas numéricas para cinco arquetipos: *Outlaw* exige `provocation` >= 4; *Sage*, `hype` <= 1; *Creator*, `hype` <= 2; *Caregiver* y *Lover*, `warmth` >= 4. Los otros siete pasan el check sin regla asociada, lo que no significa que cualquier voz les quede: significa que esa coherencia la sostienes tú.

### Paso 4 — Fijar los tokens

**Color.** Cada color lleva hex, nombre descriptivo y rol. El nombre descriptivo no es adorno: es lo que impide que el modelo lo sustituya por un vecino de la paleta en la siguiente sesión. Escribe `"Ámbar de fragua #E0A458"`, no `"naranja"`.

Roles mínimos: `primary`, `primary_deep`, `accent`, `background`, `surface`, `surface_elevated`, `border`, `text`, `text_muted`, `text_subtle`, `success`, `danger`, `warning`.

Verifica el contraste antes de escribir: `text` sobre `background` y `text` sobre `surface` deben dar 4.5:1 o más. Si no dan, ajusta la luminosidad del texto, no la del fondo.

**Tipografía.** Máximo dos familias de texto visible. Una tercera solo si es monoespaciada y su `use_for` se limita a código, datos o identificadores.

Cada familia lleva `use_for[]` y `avoid_for[]`. El `avoid_for` es la mitad del valor: es lo que evita la display de 14px dentro de un párrafo.

**Forma.** Como máximo tres valores de radio (`radius_sm`, `radius_md`, `radius_lg`). Tres valores matan el "16px en todo", que es el tell más barato de detectar. Define también `border_width`.

**Espacio.** Una unidad base (4 u 8), una escala de sección (`sm`, `md`, `lg`) y una de separación entre componentes (`xs`, `sm`, `md`, `lg`). Todo lo demás se deriva de la unidad.

### Paso 5 — Escribir los anti-patrones del proyecto

Lee `references/anti-patterns.md` y traduce el catálogo a **este** proyecto:

- `forbidden_colors[]`: hex explícitos que este proyecto no usa.
- `restricted_hue_range_hsl`: por defecto `[235, 285]` (la franja índigo-violeta). El gate lo aplica al **primario**. Se levanta de dos formas, las dos explícitas: que el arquetipo sea *Magician*, o que `brand.archetype.allowed_behaviors[]` incluya `purple_as_primary`. En cualquiera de los dos casos queda anotado en `generation_notes`.
- `forbidden_patterns[]`: patrones estructurales prohibidos, con nombre. Escribe los que apliquen aquí, no la lista completa. El gate exige **al menos 7 entradas**: un contrato que no prohíbe nada no está decidiendo nada.

Lo que **no** se hace es más informativo que lo que sí. Un agente con una lista de prohibiciones nombradas produce menos slop que uno con una lista de aspiraciones.

### Paso 6 — Escribir `voice.json`

Todo cuelga de la clave `voice`.

- `language` + `dialect`: el campo más importante para una audiencia de LATAM y España. Escríbelo literal, con la prohibición incluida. Ejemplo: `"español de México, tuteo. NUNCA voseo, aunque las fuentes que leas estén en voseo."` Esto enseña algo real: el registro de la fuente no cambia el registro del output.
- `tone_axes`: `directness`, `warmth`, `technicality`, `provocation`, `hype`, de 1 a 5. `hype` es el eje anti-slop del copy.
- `principles[]`: entre tres y cinco. Concretos. "Números, no adjetivos" sirve; "ser auténtico" no.
- `vibe`: una sola frase de persona. Es lo que el modelo realmente usa cuando escribe.
- `avoid_words[]`: alrededor de 25 entradas. Empieza por las obvias y deja que el usuario agregue las suyas.
- `safe_words[]`: el contrapeso. Sin esto solo estás prohibiendo.
- `sentence_rules`: `prefer[]` y `avoid[]`. Largo de frase, voz activa, prohibición del tricolon.
- `cta_style`, `cta_primary`, `cta_secondary`: codifica una decisión de negocio como regla de copy.
- `code_switching`: `allowed[]` y `rule`. Real para LATAM: define qué anglicismos pasan ("deploy", "commit") y cuáles no.

### Paso 7 — Escribir `motion.json`

- `personality`: `energy`, `elasticity`, `directionality`, `restraint`, de 1 a 5. Sustituye a "que se sienta fluido".
- `durations_ms`: cuatro duraciones nombradas. Cuatro nombres quitan de la mesa el `duration: 500` que hace que todo se sienta muerto.
- `easing` y `easing_gsap`: el mismo contrato expresado en dos runtimes. Enseña que el contrato es portable y la implementación no.
- `safe_props[]` y `unsafe_props[]`: aquí está el corazón didáctico. Animar propiedades de layout provoca reflow; animar `transform` y `opacity` no. Una regla de rendimiento se vuelve un dato que el gate puede verificar con un grep.
- `stagger`, `rules[]`, `reduced_motion`.

Regla no negociable: todo respeta `prefers-reduced-motion`.

### Paso 8 — Escribir `COMPONENT_RULES.md`

Es la traducción a prosa de lo anterior, organizada por componente: botón, tarjeta, formulario, navegación, modal. Existe porque el agente lee mejor una regla en lenguaje natural que un objeto anidado, y porque el humano necesita poder discutirla.

Reglas de escritura del archivo:

- Traduce el CSS a lenguaje. No escribas `rounded-xl`, escribe "esquinas generosamente redondeadas, 12px".
- Cada regla lleva su porqué en la misma línea o en la siguiente.
- Nada de rutas absolutas, nada de referencias a memoria interna, nada de nombres de proyectos ajenos. El archivo tiene que sobrevivir a un copy-paste hacia otro repo.

### Paso 9 — Compilar y verificar

```bash
node scripts/tokens.mjs   # brand.json -> brand.css (3 niveles)
node scripts/gate.mjs     # 8 checks binarios, exit 0 o 1
```

Si `gate.mjs` sale con 1, **no declares el contrato terminado**. Arregla lo que marque y vuelve a correrlo. Si el usuario quiere entender los fallos en detalle, esa es la skill `design-audit`.

### Paso 10 — Cerrar

Entrega tres cosas y nada más:

1. La tabla de los seis ejes con su valor y su frase de justificación.
2. La lista de archivos escritos.
3. La línea de arranque, literal:

> Lee `brand.json` y `COMPONENT_RULES.md` antes de escribir cualquier componente.

## Reglas duras

- **No escribas código de UI en esta skill.** Su output son cuatro archivos de contrato. Si el usuario pide un componente en medio de la entrevista, termina el contrato primero: ese es todo el punto.
- **No inventes tokens durante la generación posterior.** Si al construir falta un valor, se pregunta o se agrega al contrato; no se improvisa un hex nuevo. Esto va escrito en `generation_notes`.
- **Si una decisión no tiene consecuencia en `tokens`, `component_rules` o `anti_slop`, no entra al JSON.** El contrato no es un documento de marca, es una configuración.
- **Nada de metadatos internos.** Sin campos de procedencia, sin rutas locales, sin referencias a otros repos. El contrato es portable o no sirve.
- El formato de design tokens en el que se inspira la estructura de tres niveles es una **especificación del Community Group del W3C**, no un estándar del W3C: el propio documento aclara que no está en la vía de estandarización. Si el usuario pregunta, dilo así.

## Referencias

- `references/interview.md` — las 8 preguntas, con opciones y reglas de repregunta.
- `references/presets.md` — los 5 presets con sus 6 ejes, marcas de referencia, y la tabla de los 12 arquetipos.
- `references/anti-patterns.md` — el catálogo de tells y su antídoto concreto.
