# Kit de nombres de UI

Tu agente no falla porque no sepa hacer un menú. Falla porque le pediste "un menú"
y hay once cosas que se llaman menú. Cuando le pides el componente **por su nombre**,
deja de improvisar: activa el patrón que ya conoce, con su comportamiento de teclado,
su accesibilidad y sus estados.

Cómo se usa esta tabla: busca por la primera columna, que es como lo dirías en voz
alta. Usa la segunda en el código y en el prompt. La tercera es la línea lista para
pegar — ajústale el detalle de tu caso y ya.

Los nombres van en inglés a propósito. Es el estándar del que salieron las librerías,
la documentación y el entrenamiento del modelo; traducirlos rompe la referencia.

---

## Navegación

| Cómo lo dices | Nombre real | Cómo pedírselo al agente |
|---|---|---|
| "el menú de arriba" | **navbar / site header** | "Un navbar con máximo 5 destinos, logo a la izquierda, item activo marcado con color y barra inferior, sin colapsar al hacer scroll." |
| "las tres rayitas del celular" | **hamburger menu** | "Un hamburger menu que abre un drawer de pantalla completa; botón de 44px, `aria-expanded`, cierra con Escape y devuelve el foco al botón." |
| "la rutita que dice dónde estoy" | **breadcrumbs** | "Breadcrumbs con separador `/`, el último item sin link y marcado `aria-current='page'`; solo si la jerarquía tiene 3 niveles o más." |
| "las pestañitas para cambiar de sección" | **tabs** | "Tabs para alternar vistas del mismo objeto, navegación con flechas del teclado, `role='tablist'`, sin recargar la página." |
| "los botones pegados donde solo queda uno prendido" | **segmented control** | "Un segmented control de 3 opciones excluyentes que filtra la lista actual; todas visibles a la vez, sin dropdown." |
| "los puntitos del carrusel" | **pagination dots / page indicator** | "Pagination dots debajo del carrusel: el activo cambia de tamaño y de color, son clickeables y con más de 8 elementos se convierten en un contador '3 / 12'." |
| "el paso 1 de 3 con la barrita" | **stepper / wizard** | "Un stepper horizontal de 3 pasos con el actual resaltado, los completados con palomita, y que siempre se pueda volver al anterior sin perder datos." |
| "el botón redondo con el + abajo a la derecha" | **FAB (floating action button)** | "Un FAB con la acción principal de la pantalla, uno solo, anclado abajo a la derecha con margen seguro sobre el área táctil del sistema." |

---

## Cosas que se abren encima

La pregunta que ordena toda esta categoría: **¿bloquea el resto de la pantalla?**
Si sí, es modal. Si no, no lo es. Confundirlo cambia el código, el foco de teclado y
lo que siente el usuario.

| Cómo lo dices | Nombre real | Cómo pedírselo al agente |
|---|---|---|
| "la ventanita que sale encima y bloquea todo" | **modal / dialog** | "Un modal de máximo 520px de ancho, con focus trap, cierre con Escape y con clic en el backdrop, y el foco de vuelta al disparador al cerrar." |
| "el ¿estás seguro?" | **alert dialog** | "Un alert dialog para la acción destructiva: NO cierra con clic fuera, el botón de confirmar dice el verbo ('Eliminar') y el foco inicial va en Cancelar." |
| "el menú que sale de un lado" | **drawer / off-canvas panel** | "Un drawer desde la izquierda para la navegación en móvil, con backdrop, cierre por gesto y por Escape, animado solo con `transform`." |
| "el panel que sube desde abajo en el celular" | **bottom sheet** | "Un bottom sheet con dos alturas de reposo, arrastrable, con el handle visible arriba; que no bloquee el fondo salvo que sea decisión obligatoria." |
| "el menú que se abre hacia abajo" | **dropdown menu** | "Un dropdown menu de acciones anclado al botón, navegable con flechas, que cierra al elegir o con Escape. No es un select: aquí hay acciones, no valores." |
| "el textito que sale al pasar el mouse" | **tooltip** | "Un tooltip de una línea, sin botones ni links adentro, que también aparece con foco de teclado y desaparece con Escape." |
| "el mensajito que sale abajo y se va solo" | **toast / snackbar** | "Un toast de confirmación abajo a la derecha, 4 segundos, que pausa su temporizador con el mouse encima; los errores que requieren acción NO van aquí." |
| "cuando le das clic a la foto y se hace grande" | **lightbox** | "Un lightbox con navegación por flechas, cierre con Escape, y la imagen a tamaño real sin recortar en móvil." |

---

## Estructura y contenido

| Cómo lo dices | Nombre real | Cómo pedírselo al agente |
|---|---|---|
| "la portada grande de arriba" | **hero** | "Un hero alineado a la izquierda —no centrado— con una promesa concreta, un solo CTA primario y una captura real del producto a la derecha." |
| "la cajita con sombra donde va cada cosa" | **card** | "Cards con fondo `surface`, borde de 1px, `radius_lg` en la tarjeta y `radius_md` adentro; sombra solo si la card entera es clickeable. Prohibida la card dentro de card." |
| "el cuadrito de color que dice el estado" | **badge / pill / chip** | "Un badge de estado con texto e icono, nunca solo color; usa el token semántico (`success`, `danger`, `warning`), no un hex suelto." |
| "las secciones que se abren y se cierran" | **accordion** | "Un accordion donde solo uno está abierto a la vez, el header es un `<button>` con `aria-expanded` y la altura se anima sin animar `height`." |
| "la tablita de datos" | **data table** | "Una data table con header fijo, columnas numéricas alineadas a la derecha en tipografía mono, orden por columna y densidad de fila configurable." |
| "los grises que parpadean mientras carga" | **skeleton** | "Skeletons con la forma exacta del contenido final para que no haya salto de layout; animación de `opacity`, nunca de `width`, y respeta `prefers-reduced-motion`." |
| "la pantalla de cuando no hay nada todavía" | **empty state** | "Un empty state que diga qué es esto, por qué está vacío y cuál es la acción para llenarlo, con el botón de esa acción adentro. Sin ilustración genérica." |
| "la barrita que se va llenando" | **progress bar** | "Una progress bar determinada con el porcentaje en texto al lado; si no puedes saber el porcentaje real, usa un indicador indeterminado y dilo." |
| "la foto redonda del usuario" | **avatar** | "Un avatar circular con fallback de iniciales sobre color derivado del nombre, y `alt` con el nombre completo de la persona." |
| "los renglones que dicen dato: valor" | **description list** | "Una description list de dos columnas, etiqueta en `text_muted` y valor en `text`, alineadas en una rejilla y no con espacios." |

---

## Formularios

| Cómo lo dices | Nombre real | Cómo pedírselo al agente |
|---|---|---|
| "el calendarito" | **date picker** | "Un date picker que además permita escribir la fecha a mano, navegable con teclado, con el rango válido delimitado y formato local explícito." |
| "el buscador que sugiere mientras escribes" | **combobox / autocomplete** | "Un combobox con filtrado, navegación por flechas, `aria-activedescendant` y un estado de 'sin resultados' que proponga la acción de crear." |
| "el switch de prendido y apagado" | **toggle / switch** | "Un toggle para el ajuste que se aplica al instante; si hiciera falta un botón de guardar, entonces es un checkbox y no un switch." |
| "donde arrastras el archivo" | **file upload / dropzone** | "Una dropzone con botón alternativo de selección —arrastrar no funciona con teclado—, que muestre formatos y peso máximo antes del error." |
| "las cajitas del código de 6 dígitos" | **OTP input** | "Un OTP input de 6 casillas que acepte pegar el código completo de una vez, avance solo y permita retroceder con Backspace." |
| "el mensaje rojo debajo del campo" | **inline validation** | "Validación en línea al salir del campo (blur), nunca en cada tecla; el mensaje dice cómo corregirlo y lleva icono además del color." |
| "el buscador que sale con Cmd+K" | **command palette** | "Una command palette con Cmd+K, búsqueda difusa sobre acciones y destinos, resultados agrupados y navegación completa por teclado." |

---

## El prompt de la clase

Cuando ya tienes el nombre, el prompt deja de ser un deseo y pasa a ser una orden
verificable. Esta es la forma:

```
No me des un menú bonito: te lo pido por su nombre.

Quiero un [NOMBRE DEL COMPONENTE EN INGLÉS].
Comportamiento: [qué hace al abrir, al cerrar, al fallar].
Teclado: [qué tecla hace qué; cómo entra y sale el foco].
Estados: default, hover, focus-visible, disabled, loading, error, vacío.
Tokens: usa solo los de brand.json. Si te falta uno, para y dímelo.
Prohibido: lo que esté en anti_slop.forbidden_patterns.
```

Los cuatro renglones del medio son los que separan un componente de una captura de
pantalla. Un `dropdown menu` sin navegación por flechas y sin `Escape` no es un
dropdown: es un div que se ve como uno.

---

## Cuando el nombre no está en esta tabla

Aquí hay ~30 componentes, los que aparecen en casi cualquier producto. Para el resto:

- **[namethatui.com](https://namethatui.com/)** — gratis, sin instalación. Describes
  la cosa en coloquial y te devuelve el nombre oficial, el símbolo de API y un brief
  para el agente. Verifica cada término contra Apple HIG, WAI-ARIA/WCAG y WHATWG HTML,
  y mantiene el nombre atado a su plataforma en vez de fingir vocabulario universal.
  Está en inglés y cubría 71 elementos cuando lo revisé.
- **[`skills/ui-vocabulary`](../skills/ui-vocabulary/SKILL.md)** — lo mismo dentro de
  Claude Code y en español: le describes el componente y sale con el nombre correcto
  más el brief. Su glosario largo, con la columna de "cuándo usarlo" que distingue
  los pares que todo el mundo confunde, está en
  [`glossary-es.md`](../skills/ui-vocabulary/references/glossary-es.md).

→ Por qué el vocabulario es la mitad del trabajo: [`05-vocabulario-de-ui.md`](05-vocabulario-de-ui.md)
