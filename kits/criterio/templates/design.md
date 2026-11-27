# design.md — Contrato de diseño

> **Qué es este archivo.** El contrato portable de tu producto. Está en Markdown a propósito:
> lo lee un humano en dos minutos y lo pegas tal cual en Claude Code, Cursor, Codex, v0 o
> cualquier agente que aparezca el año que viene. Si de todo `criterio` solo lees un archivo,
> que sea este.
>
> **Cómo se usa.** Le dices a tu agente: *"Lee `design.md` y `COMPONENT_RULES.md` antes de
> escribir cualquier componente."* Eso es todo.
>
> **Reglas de escritura del propio contrato** (aplican a cada sección de abajo):
> 1. Siempre el hex, nunca el nombre del color a secas.
> 2. Siempre el *porqué*, en una frase. Una decisión sin justificación se revierte sola.
> 3. Traduce el CSS a lenguaje: `rounded-xl` → "esquinas generosamente redondeadas, 12px".
> 4. Las secciones 1 a 5 son agnósticas al stack. No mencionan Tailwind, React ni nada.
>
> Este archivo viene **lleno con una marca ficticia (Sereno)** para que se entienda solo.
> Reemplaza el contenido; conserva la estructura.

---

## 1. Identity

| Campo | Valor |
|---|---|
| **Producto** | Sereno |
| **Tagline** | La agenda que tu consultorio no tiene que pensar. |
| **Categoría** | Agenda y expedientes clínicos para práctica privada |
| **Audiencia** | Psicólogos independientes en LATAM, consultorio de 1 a 3 personas. Atienden mitad presencial, mitad en video. Agendan por teléfono y WhatsApp. No son usuarios técnicos y no quieren serlo. |
| **Arquetipo** | Caregiver (primario) · Sage (secundario) |

**Por qué esta sección existe:** sin audiencia declarada, el agente diseña para "todos", que es
lo mismo que diseñar para nadie — y lo que sale es la mediana estadística de todas las
interfaces que vio en entrenamiento. "Psicólogo con 4 minutos entre pacientes" produce
decisiones distintas a "growth manager frente a un dashboard todo el día".

**Qué NO es Sereno** (las anti-referencias importan tanto como las referencias):
no es un CRM, no es un ERP médico, no es una app de bienestar con meditaciones.

---

## 2. Posture — los 6 ejes

Cada eje va del 1 al 5. Estos seis números sustituyen a todos los adjetivos.
"Que se vea moderno" no se puede verificar; `density: 2` sí.

| Eje | 1 ←→ 5 | Valor | Por qué |
|---|---|---|---|
| **Density** | mucho aire ←→ cada píxel ocupado | **2** | El usuario abre esto entre sesión y sesión, con la cabeza en otra parte. Menos cosas por pantalla es una decisión clínica, no estética. |
| **Expression** | neutro ←→ imposible de ignorar | **3** | Suficiente personalidad para no parecer software de hospital; no tanta como para distraer de una nota clínica. |
| **Geometry** | redondeado ←→ ángulos vivos | **2** | El producto toca material emocionalmente cargado. Los ángulos rectos aquí leen como institución, no como consultorio. |
| **Warmth** | frío/azul ←→ cálido/terracota | **5** | Máximo deliberado. Es lo único que separa a Sereno de cualquier CRM azul y es coherente con el arquetipo Caregiver. |
| **Editoriality** | app pura ←→ revista impresa | **3** | Los títulos tienen voz propia; la lista de citas del día sigue siendo una lista. |
| **Materiality** | plano total ←→ textura y profundidad | **2** | Papel apenas insinuado con el fondo hueso y una sombra sutil. Nada de ruido ni texturas. |

**La frase de justificación es obligatoria.** Es lo que obliga a decidir en vez de elegir al
azar. Si no puedes escribir el porqué de un número, ese número no está decidido: está copiado.

> Los presets de `presets/presets.json` son atajos para llegar a estos seis números.
> Lo que se firma son los números, no el nombre del preset.

---

## 3. Color

| Rol | Hex | Nombre descriptivo | Uso |
|---|---|---|---|
| primary | `#9C4A2F` | Terracota quemada | Acción principal, foco, estado activo |
| primary_deep | `#6E3220` | Barro cocido | Hover y pressed del primary |
| accent | `#2F6F5E` | Verde salvia profundo | Sesión confirmada, enlaces en texto largo |
| background | `#FBF7F2` | Lino crudo | Fondo de página |
| surface | `#F5EFE7` | Papel de algodón | Tarjetas y paneles |
| surface_elevated | `#FFFFFF` | Blanco cal | Modales, popovers, editor de nota |
| border | `#E2D8CC` | Arena tamizada | Separadores y contornos de 1px |
| text | `#2A2521` | Tinta sepia | Texto principal — 14.22:1 |
| text_muted | `#5C534B` | Corteza seca | Secundario y metadatos — 7.05:1 |
| text_subtle | `#6F655C` | Ceniza tibia | Placeholders y timestamps — 5.33:1 |
| success | `#2F6F4F` | Verde de confirmación | Sesión confirmada, pago recibido |
| danger | `#A32F2B` | Rojo de cancelación | Cancelar, borrar, error |
| warning | `#8A5A0F` | Ámbar de aviso | Conflicto de horario |

**Por qué el nombre descriptivo:** *"Terracota quemada #9C4A2F"* sobrevive; *"naranja"* no.
Un modelo sustituye un naranja por cualquier otro naranja sin pensarlo dos veces, pero no
reemplaza algo que tiene nombre propio y una razón detrás. El nombre es un candado.

**El fondo nunca es blanco puro.** `#FFFFFF` a pantalla completa es una de las señales más
claras de que nadie decidió el fondo.

---

## 4. Typography

| Rol | Familia | Pesos | `use_for` | `avoid_for` |
|---|---|---|---|---|
| **display** | Fraunces | 400, 600 | Títulos de página y de sección; números grandes del resumen del día | Párrafos · etiquetas de formulario · cualquier cosa bajo 20px · botones |
| **body** | IBM Plex Sans | 400, 500, 600 | Todo el texto de interfaz, párrafos, botones, formularios, tablas | Títulos por encima de 32px |
| **mono** | IBM Plex Mono | 400, 500 | Horas de sesión, importes, folios, columnas numéricas que se comparan verticalmente | Prosa · títulos · decoración "técnica" sin dato numérico detrás |

**Por qué `avoid_for` es la mitad del valor.** Sin él acabas con la tipografía display en un
párrafo de 14px porque "es la fuente de la marca". El `avoid_for` es lo que hace que el token
sea un contrato y no una sugerencia.

**Máximo 2 familias.** Aquí hay tres entradas pero dos familias reales: IBM Plex Sans y
IBM Plex Mono son la misma superfamilia. Si eliges una mono de otra familia, son tres — súbelo
en `validation.max_fonts` y justifica por qué.

**Escala:** 12 · 14 · 16 · 20 · 24 · 32 · 48. Siete tamaños, ninguno más.

---

## 5. Space & Shape

- **Unidad base: 8px.** Todo espaciado es múltiplo de 8. Única excepción permitida: 4px en
  espacios internos apretados (icono a texto dentro de un botón).
- **Escala de sección (aire vertical entre bloques grandes):** sm 64 · md 96 · lg 128.
- **Gap de componente (aire dentro de un componente):** xs 8 · sm 12 · md 16 · lg 24.
- **Radios — máximo 3 valores en todo el sistema:** `sm 4px` (campos, chips) ·
  `md 8px` (botones, inputs) · `lg 14px` (tarjetas, modales).
- **Ancho de borde: 1px.** Uno solo.

**Por qué máximo 3 radios:** es una regla numérica, no estética. Un agente no puede discutirla.
Y mata el "16px en todo", que es el default que hace que dos productos sin ninguna relación se
vean idénticos.

**Regla de anidación de radios:** el contenedor lleva el radio mayor y sus hijos el menor.
Nunca al revés — un radio grande dentro de uno pequeño se ve roto aunque nadie sepa explicar por qué.

---

## 6. Motion

El detalle completo vive en `motion.json`. Lo esencial:

- **Cuatro duraciones y nada más:** instant 80ms · fast 160ms · base 240ms · slow 360ms.
  Techo absoluto: nada dura más de 360ms. Esto es lo que elimina el `duration: 500` por
  defecto que hace que toda la UI generada se sienta muerta.
- **Entrada con ease-out, salida con ease-in.** Invertirlo es la causa número uno de que
  una animación "se sienta rara" sin que nadie sepa por qué.
- **Solo se animan:** `transform`, `opacity`, `color`, `background-color`, `border-color`,
  `box-shadow`, `clip-path`.
- **Nunca se animan:** `width`, `height`, `padding`, `margin`, `top`, `left`, `right`,
  `bottom`. Animar propiedades de layout dispara reflow en cada frame. Esto no es opinión
  de diseño, es medición — y `scripts/gate.mjs` lo verifica grepeando tu CSS.
- **Feedback de interacción directa: nunca más de 200ms.**
- **Reveals de texto por línea con `clip-path`, jamás letra por letra.**
- **`prefers-reduced-motion` se respeta siempre**, con estrategia `disable_transform`:
  se apaga el movimiento, se conservan los cambios de opacidad y color que comunican estado.

---

## 7. Anti-slop markers

Lo que está **prohibido en este proyecto**, con nombre y apellido. Esta sección es más
informativa que todas las anteriores juntas: definir el borde es lo que hace que el interior
signifique algo.

**Colores prohibidos:** `#6366F1`, `#8B5CF6`, `#A855F7` — los indigo y violeta por defecto de
la paleta de Tailwind CSS. No están prohibidos por feos: están prohibidos porque son el valor
que aparece cuando nadie decidió nada.

**Rango de matiz restringido:** HSL `[235, 285]`. Cualquier color de marca cuyo *hue* caiga
ahí falla el gate. Excepción única y explícita: si el arquetipo primario es *Magician*, el
rango se permite — ahí el violeta es una decisión, no una inercia.

**Patrones prohibidos:**

1. Hero centrado con título enorme, subtítulo gris y dos botones lado a lado.
2. Fila de exactamente tres tarjetas con icono arriba, título y dos líneas de texto.
3. Texto con degradado (`background-clip: text`).
4. Degradado morado a azul en cualquier superficie.
5. Glassmorphism: `backdrop-filter: blur` sobre fondos de color.
6. Inter como tipografía de títulos.
7. Emojis usados como iconos de interfaz.
8. Sombras difusas gigantes (blur > 40px) para simular profundidad.
9. Copy de landing SaaS genérica del tipo "hecho para equipos que entregan" o "desbloquea tu potencial".
10. Iconos de librería genérica sin curar: si se reconoce el set entero, se nota.

**Comportamientos prohibidos por arquetipo** (Caregiver): urgencia artificial (temporizadores,
"quedan 2 lugares"), gamificación (rachas, insignias, confeti), upsell dentro del flujo de
atención a un paciente, y copy que celebra al usuario ("¡Eres una estrella!").

> El arquetipo no decora: **restringe**. Un *Sage* con `hype: 4` es incoherente, y el gate
> lo detecta cruzando `brand.json` contra `voice.json`.

---

## 8. Generation notes

Instrucciones para el agente. Cómo comportarse cuando el contrato no cubre el caso.

1. **Si dudas, pregunta. No inventes un token nuevo.** Ante un valor que no está en este
   contrato, detente y pregunta cuál usar. Un token inventado se propaga a veinte archivos
   antes de que alguien lo note.
2. **El contrato gana sobre el default de la librería.** Si el componente de shadcn/ui trae
   `rounded-md` y aquí dice 8px, se cambia el componente.
3. **Nunca uses valores literales en el código.** Todo sale de las variables CSS generadas
   desde `brand.json`. Un `#9C4A2F` escrito a mano es una fuga del contrato.
4. **Antes de cada componente, lee `COMPONENT_RULES.md`.** Las reglas por componente son más
   específicas que este archivo y ganan en caso de conflicto.
5. **Al terminar, corre `node scripts/gate.mjs`.** Exit 0 pasa; exit 1 te dice qué arreglar.
   No marques el trabajo como terminado con el gate en rojo.
6. **Si una decisión de este contrato te parece equivocada, dilo — pero no la cambies solo.**
   El contrato se modifica editando `brand.json`, no improvisando en un componente.
7. **No agregues dependencias para resolver un problema visual** sin preguntar antes.

---

### Archivos hermanos

| Archivo | Qué contiene | Quién lo lee |
|---|---|---|
| `design.md` | Este contrato, en prosa | Humanos y cualquier agente |
| `brand.json` | El mismo contrato, tipado | Agentes y `scripts/gate.mjs` |
| `voice.json` | Cómo habla el producto | Agentes, al escribir copy |
| `motion.json` | Cómo se mueve el producto | Agentes, al animar |
| `COMPONENT_RULES.md` | Reglas por componente | Agentes, antes de cada componente |
| `brand.css` | Los tokens en 3 niveles (generado) | El código |
