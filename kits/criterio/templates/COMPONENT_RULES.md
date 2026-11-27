# COMPONENT_RULES.md — Reglas por componente

> **Qué es este archivo.** Las reglas que el agente lee **antes de escribir cada componente**.
> `design.md` define el sistema; esto define los casos. En conflicto, gana este archivo.
>
> **La regla de las reglas:** cada línea de aquí tiene que poder verificarse mirando el código
> o la pantalla. "El botón se siente sólido" no es una regla. "Altura mínima 44px" sí lo es.
> Si escribes un adjetivo, todavía no escribiste una regla.
>
> Viene lleno con la marca ficticia **Sereno** (agenda para consultorios de psicología).
> Los valores en `backticks` salen de `brand.json` — cámbialos ahí, no aquí.

---

## Button

**Variantes:** `primary` · `secondary` · `ghost` · `danger`. Cuatro. No hay una quinta.

1. **Un solo `primary` visible por vista.** Si aparecen dos, uno de los dos está mal
   clasificado: bájalo a `secondary`. Verificable contando en pantalla.
2. **Altura mínima 44px** en cualquier viewport, incluido escritorio. Es el objetivo táctil
   mínimo y también el que evita el botón de 32px que solo se puede clickear con mouse.
3. **Radio `radius_md` (8px).** Nunca pill (`999px`) ni cuadrado (`0px`). El pill es el default
   estadístico de la UI generada; el cuadrado contradice `geometry: 2`.
4. **El label empieza con verbo:** "Agendar sesión", no "Sesión". "Guardar nota", no "Nota".
   Verificable leyendo la primera palabra.
5. **Máximo 3 palabras en el label.** Cuatro significa que el botón está haciendo el trabajo
   de un texto explicativo que falta arriba.
6. **`danger` solo en acciones irreversibles**, y siempre precedido de confirmación. Un botón
   rojo que no destruye nada entrena al usuario a ignorar el rojo.
7. **Estado `loading`: el ancho del botón no cambia.** Se reserva el espacio del label y se
   sustituye por el indicador. Un botón que se encoge mueve todo lo que tiene al lado.
8. **`disabled` nunca se usa sin explicación adyacente.** Si el botón está apagado, hay un
   texto de 1 línea debajo que dice qué falta. Un botón gris mudo es un callejón sin salida.
9. **Icono opcional, siempre a la izquierda del label**, tamaño 16px, gap 8px. Nunca un botón
   de solo icono sin `aria-label`.
10. **Transición:** `background-color` y `border-color` en `instant` (80ms). El botón no se
    escala ni se mueve al hacer hover.

---

## Card

**Variantes:** `default` · `interactive` · `summary`.

1. **Prohibida la tarjeta dentro de tarjeta.** Un solo nivel de elevación por región.
   La tarjeta anidada es uno de los tells más reconocibles de UI generada sin criterio.
2. **Fondo `surface` sobre `background`.** `surface_elevated` está reservado a modales y
   popovers. Si una tarjeta usa `surface_elevated`, o está mal, o debería ser un modal.
3. **Borde de 1px en `border`. Sombra únicamente si la tarjeta es clickeable** (`interactive`).
   La sombra comunica "esto se puede levantar"; en una tarjeta estática es ruido.
4. **`radius_lg` (14px) en la tarjeta, `radius_md` (8px) en sus elementos internos.**
   Nunca al revés: un radio grande dentro de uno pequeño se ve roto.
5. **Padding interno: 24px en escritorio, 16px por debajo de 640px.** Un solo valor por
   breakpoint, igual en los cuatro lados.
6. **Si es `interactive`, toda la tarjeta es el área clickeable** — no solo el título — y lleva
   su propio `focus-visible` de 2px en `primary` con 2px de separación.
7. **Prohibida la fila de exactamente tres tarjetas iguales con icono arriba, título y dos
   líneas de texto.** Es un patrón listado explícitamente en `anti_slop.forbidden_patterns`.
   Si el contenido son tres cosas, preséntalas como lista, tabla o dos + una destacada.
8. **La tarjeta no lleva sombra Y borde Y fondo distinto al mismo tiempo.** Elige dos de los
   tres para separarla del fondo. Los tres juntos es exceso de señal.
9. **Altura no fija.** Las tarjetas de una misma fila igualan altura por grid, nunca por un
   `height` en píxeles que recorte contenido.

---

## Form

**Variantes:** `stacked` (por defecto) · `inline` (solo búsqueda y filtros).

1. **Label visible siempre, arriba del campo.** El placeholder **nunca** sustituye al label:
   desaparece al escribir y el usuario pierde el contexto justo cuando lo necesita.
   Verificable: si hay un `placeholder` sin `<label>` asociado, está mal.
2. **Altura de campo 44px, `radius_sm` (4px), borde 1px en `border`.** El campo lleva el radio
   más chico del sistema porque su forma no debe competir con la del botón que lo acompaña.
3. **El error va debajo del campo, en `danger`, y dice cómo corregirlo.** "Fecha inválida" no
   sirve; "Usa el formato DD/MM/AAAA" sí. Verificable: todo mensaje de error contiene un verbo
   en imperativo.
4. **La validación corre al salir del campo (`blur`), nunca en cada tecla.** Validar mientras
   se escribe marca en rojo un correo a medio teclear y castiga al usuario por ir a la mitad.
5. **Un solo criterio de marcado:** o marcas los obligatorios, o marcas los opcionales con
   "(opcional)". Nunca los dos a la vez. En Sereno se marcan los opcionales, porque casi todo
   es obligatorio.
6. **Un campo por fila**, salvo pares naturales que se leen juntos: fecha + hora, ciudad + CP.
7. **El foco es visible y no se elimina jamás.** `outline: none` sin sustituto es una falla
   de accesibilidad, no una decisión estética. Anillo de 2px en `primary`, offset 2px.
8. **El botón de envío nunca está deshabilitado por defecto.** Deja que el usuario lo presione
   y muéstrale los errores. Un botón apagado sin decir por qué es un muro sin puerta.
9. **Autoguardado en formularios largos** (nota clínica, expediente), con marca de tiempo
   visible del tipo "Guardado 14:32". Coherente con el arquetipo Caregiver: el sistema protege
   al usuario de su propio error.
10. **Nada de `type="text"` para datos que tienen tipo.** `email`, `tel`, `date`, `number`
    activan el teclado correcto en móvil. Verificable en el HTML.

---

## Navigation

**Variantes:** `sidebar` (escritorio) · `topbar` · `mobile_tabs` (bajo 768px).

1. **Máximo 5 destinos de primer nivel.** El sexto no se agrega: obliga a repensar la
   arquitectura de información. Regla contable, no estética.
2. **El item activo se marca con color de texto `primary` más una barra de 2px.** Nunca solo
   con negrita: el peso tipográfico por sí solo no se distingue de un vistazo.
3. **En móvil, pestañas inferiores, no hamburguesa.** El usuario cambia de vista muchas veces
   por sesión; esconder la navegación detrás de un clic extra le cuesta cada vez.
4. **La navegación no colapsa, no se esconde ni se anima al hacer scroll.** El header que
   aparece y desaparece es un patrón heredado de landing pages y aquí solo genera pérdida de
   orientación.
5. **Cada item lleva label de texto.** Iconos solos, prohibidos — incluso con tooltip. Verificable:
   ningún `<a>` de navegación contiene únicamente un `<svg>`.
6. **El logo del producto siempre lleva a la vista principal**, y esa vista es la agenda del
   día, no una página de bienvenida.
7. **Máximo 2 niveles de profundidad.** Si necesitas un tercero, esa sección merece su propia
   vista con navegación interna.
8. **La ruta actual se refleja en la URL.** El usuario tiene que poder recargar y volver al
   mismo sitio, y compartir un enlace a una vista concreta.

---

## Modal

**Variantes:** `dialog` · `confirm` · `sheet` (deslizante, solo móvil).

1. **Un modal solo aparece para decisiones que bloquean:** confirmar, destruir, o capturar un
   dato sin el cual el flujo no continúa. Nunca para mostrar información que cabía en la página.
2. **Cierra con `Escape`, con clic en el fondo y con un botón de cierre visible. Las tres.**
   Verificable: si falta una de las tres vías, está mal.
3. **Trampa de foco obligatoria.** El foco entra al modal al abrir y **regresa al elemento
   que lo disparó** al cerrar. `role="dialog"` y `aria-modal="true"`.
4. **Fondo `surface_elevated`, `radius_lg`, ancho máximo 520px.** Un modal de 900px es una
   página que se disfrazó de modal.
5. **El fondo de la página se oscurece con negro al 40%**, sin `backdrop-filter: blur`
   — el glassmorphism está en `anti_slop.forbidden_patterns`.
6. **En `confirm`, el botón destructivo nunca tiene el foco inicial.** El foco arranca en
   "Cancelar". Verificable en el código: `autoFocus` va en el botón seguro.
7. **En `confirm`, el título nombra la consecuencia concreta:** "¿Cancelar la sesión de Ana del
   viernes?" en lugar de "¿Estás seguro?". El título dice qué se pierde.
8. **Prohibido el modal que abre otro modal.** Si la decisión tiene dos pasos, es un flujo de
   dos pantallas, no dos capas apiladas.
9. **Entrada en `base` (240ms) con `entrance`; salida en `fast` (160ms) con `exit`.**
   Se anima `opacity` y `transform: translateY(8px)`. Nunca `top`, `height` ni `width`.
10. **El scroll del fondo se bloquea mientras el modal está abierto**, y se restaura en la
    misma posición al cerrar.

---

## Antes de dar por terminado cualquier componente

- [ ] Ningún valor literal en el código: todo sale de las variables CSS del contrato.
- [ ] Ningún radio fuera de los 3 declarados.
- [ ] Ninguna propiedad de `unsafe_props` animada.
- [ ] Contraste de texto ≥ 4.5:1 sobre su fondo real.
- [ ] Foco visible en todo lo que se puede enfocar con teclado.
- [ ] El copy pasa `voice.json`: sin palabras de `avoid_words`, sin tricolon, en tuteo.
- [ ] `node scripts/gate.mjs` devuelve exit 0.
