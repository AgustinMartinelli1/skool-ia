# COMPONENT_RULES.md — Mi Producto

> Generado por criterio. **Este es el archivo que el agente lee antes de escribir
> cualquier componente.** `brand.json` tiene los valores; esto tiene el POR QUE.
> Si los dos se contradicen, gana `brand.json` y hay que corregir este archivo.

Direccion visual de partida: **Tech Utility** (referencias: Figma, Raycast, Datadog).
Arquetipo: **Creator** con Sage de fondo.

---

## 0. Antes de escribir una sola linea

1. Lee `brand.json`. No inventes un token que no este ahi: si te falta uno, **pregunta**.
2. Lee `voice.json` antes de escribir cualquier texto visible, incluidos placeholders y estados vacios.
3. Si una decision no esta cubierta aqui, resuelvela con el eje numerico mas cercano de `visual_posture` y dilo en tu respuesta.

---

## 1. Postura visual

| Eje | Valor | Que significa aqui |
|---|---|---|
| density | 4/5 | Cabe mas informacion por pantalla a proposito. Gaps chicos. |
| expression | 2/5 | Neutralidad deliberada. La personalidad no va en la decoracion. |
| geometry | 4/5 | Esquinas casi vivas. Radios chicos. |
| warmth | 2/5 | Paleta fria. El color de marca es el unico punto de calor. |
| editoriality | 1/5 | Interfaz pura. La tipografia sirve, no protagoniza. |
| materiality | 1/5 | Plano. La profundidad la da el contraste, no la sombra. |

---

## 2. Color

| Rol | Hex | Nombre | Cuando |
|---|---|---|---|
| primary | `#109E5B` | Verde de senal | Accion principal, foco, estado activo. **Maximo 18% del area visible.** |
| primary_deep | `#0B7343` | Verde prensado | Hover y pressed del primary. |
| accent | `#1F5EDA` | Azul de enlace | Segundo nivel. Nunca compite con primary en la misma vista. |
| background | `#FAFAFB` | Gris papel | Fondo de pagina. |
| surface | `#F1F2F4` | Gris panel | Tarjetas y paneles. |
| surface_elevated | `#FFFFFF` | Blanco elevado | Solo modales y popovers. |
| border | `#DEE0E5` | Gris contorno | Unico color de borde del sistema. |
| text | `#14161A` | Tinta grafito | Texto principal. |
| text_muted | `#4C525C` | Grafito claro | Texto secundario. |
| text_subtle | `#646B76` | Grafito tenue | Placeholders y metadatos. |

Reglas:

- Consume el color por su variable de componente (`--button-bg-primary`), no por su hex ni por su primitivo.
- Contraste minimo de texto normal: **4.5:1**. Si no llega, no se envia.
- Prohibidos por contrato: #6366F1, #8B5CF6, #A855F7. Y cualquier hue entre 235 y 285.

---

## 3. Tipografia

| Rol | Familia | Usar en | NO usar en |
|---|---|---|---|
| `display` | IBM Plex Sans | Titulos de vista, Titulos de panel | Parrafos largos |
| `body` | IBM Plex Sans | Interfaz, Tablas, Botones, Formularios | Columnas numericas comparables |
| `mono` | IBM Plex Mono | IDs, Logs, Metricas, Cualquier columna numerica | Prosa, Titulos |

Maximo **2 familias** en todo el producto. La jerarquia se construye con tamano y peso, no agregando una tercera fuente.

---

## 4. Forma y espacio

- Radios: `radius_sm 2px`, `radius_md 4px`, `radius_lg 6px`. **No existe un cuarto valor.**
- Grosor de borde: 1px, uno solo en todo el sistema.
- Unidad base de espacio: 8px. Todo espaciado es multiplo de esa unidad.
- Aire vertical entre secciones: 40 / 64 / 96px.

---

## 5. Movimiento

- Duraciones, y nada mas que estas: `instant` 60ms, `fast` 120ms, `base` 200ms, `slow` 300ms.
- Entrada con `ease-entrance`, salida con `ease-exit`. Invertirlo es la causa numero uno de que algo "se sienta raro".
- Se animan **solo**: transform, opacity, color, background-color, border-color, box-shadow, clip-path.
- No se animan **nunca**: width, height, padding, margin, top, left, right, bottom. Animar layout dispara reflow en cada frame. Para mover, `transform`. Para revelar, `clip-path`.
- Todo respeta `prefers-reduced-motion`.

---

## 6. Componentes

### button

Variantes: `primary`, `secondary`, `ghost`, `danger`

- Un solo boton primary visible por vista. Si hay dos, uno esta mal clasificado.
- Altura minima 44px (objetivo tactil).
- radius_md. Nunca pill (999px) ni cuadrado si el sistema no lo es.
- El label empieza con un verbo: "Guardar cambios", no "Cambios".
- El variant danger solo aparece en acciones irreversibles y siempre con confirmacion previa.
- Estado loading: el ancho del boton no cambia. Se reserva el espacio del label.

### card

Variantes: `default`, `interactive`

- Prohibida la tarjeta dentro de tarjeta. Un solo nivel de elevacion por region.
- Fondo surface sobre background. surface_elevated solo en modal y popover.
- Borde de border_width en border. Sombra unicamente si la tarjeta es clickeable.
- radius_lg en la tarjeta, radius_md en sus elementos internos. Nunca al reves.
- Si es interactive, toda la tarjeta es el area clickeable y lleva focus-visible propio.

### form

Variantes: `stacked`, `inline`

- Label visible siempre, arriba del campo. El placeholder nunca sustituye al label.
- Altura de campo 44px, radius_sm, borde de border_width.
- El error va debajo del campo, en danger, con texto que dice como corregirlo.
- La validacion corre al salir del campo (blur), nunca en cada tecla.
- Un campo por fila salvo pares naturales (fecha + hora).

### navigation

Variantes: `sidebar`, `topbar`

- Maximo 5 destinos de primer nivel. El sexto obliga a repensar la arquitectura de informacion.
- El item activo se marca con color de texto y una barra, nunca solo con negrita.
- La navegacion no colapsa ni se anima al hacer scroll.
- Cada item lleva label de texto. Iconos solos, prohibidos.

### modal

Variantes: `dialog`, `confirm`

- Solo para decisiones que bloquean: confirmar, destruir, o capturar un dato sin el cual no se sigue.
- Cierra con Escape, con clic afuera y con un boton de cierre visible. Las tres.
- El foco entra al modal al abrir y regresa al disparador al cerrar. Trampa de foco obligatoria.
- Fondo surface_elevated, radius_lg, ancho maximo 520px.
- Prohibido el modal que abre otro modal.

---

## 7. Texto dentro de la interfaz

- Dialecto: Espanol de Mexico, tuteo (tu / tienes / puedes). Nunca voseo.
- Hype permitido: 2/5.
- Palabras prohibidas (extracto): revolucionario, transformador, innovador, disruptivo, de vanguardia, cutting-edge, next-level, game-changing. La lista completa esta en `voice.json`.
- Nada de tricolon, nada de Title Case, nada de signos de exclamacion en interfaz.

---

## 8. Lo que esta prohibido en este proyecto

- Hero centrado con titulo enorme, subtitulo gris y dos botones lado a lado
- Fila de exactamente tres tarjetas con icono arriba, titulo y dos lineas de texto
- Texto con degradado (background-clip: text)
- Degradado morado a rosa en cualquier superficie
- Glassmorphism: backdrop-filter blur sobre fondos de color
- Inter como tipografia de titulos
- Emojis usados como iconos de interfaz
- Sombras difusas gigantes (blur mayor a 40px) para simular profundidad
- Buzzwords de landing SaaS en lugar de una promesa concreta: supercharge, streamline, empower, world-class, enterprise-grade
- Tarjeta dentro de tarjeta: dos niveles de elevacion en la misma region

---

Verifica con:

```bash
node scripts/gate.mjs
```
