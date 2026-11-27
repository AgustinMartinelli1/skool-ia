---
name: ui-vocabulary
description: Traduce descripciones coloquiales de elementos de interfaz a su nombre técnico correcto en inglés y español, y devuelve el brief listo para pedírselo al agente. Úsala cuando el usuario describa algo sin saber cómo se llama ("los puntitos debajo del carrusel", "el menú que sale de un lado", "la ventanita que bloquea todo", "el buscador de Cmd+K", "eso que se queda pegado arriba"), cuando pregunte "cómo se llama esto", "cómo se dice X en diseño", "qué es un popover", "diferencia entre modal y drawer", "what is this UI element called", "name that UI", o cuando pida un componente con un nombre impreciso.
---

# ui-vocabulary

Glosario español-inglés de componentes, patrones y estilos de interfaz, más el brief para pedírselos al agente.

## Por qué existe

La causa raíz número uno de la UI genérica no es el modelo: es el vocabulario. Si pides "un menú bonito", el agente devuelve el promedio estadístico de todos los menús que vio. Si pides "un command palette con búsqueda difusa, agrupada por sección, con atajos visibles a la derecha", devuelve otra cosa.

El ciclo que enseña esta skill es corto: **veo algo → sé cómo se llama → lo pido por su nombre → el output deja de ser genérico.**

Existen diccionarios visuales excelentes en la web para esto. Este vive dentro del agente, funciona sin conexión, y está en español, que es lo que le falta al resto.

## Procedimiento

### Paso 1 — Entender qué describe el usuario

El usuario casi nunca llega con el nombre. Llega con una descripción coloquial, una captura, una URL, o un gesto ("eso que se abre desde abajo").

Antes de buscar en el glosario, aclara tres cosas si no están claras:

1. **Plataforma.** Web, iOS, Android, macOS o escritorio. Importa porque el mismo elemento tiene nombres distintos en cada una, y usar el nombre de la plataforma equivocada produce el componente equivocado. Un *bottom sheet* de móvil y un *drawer* de web se parecen y no son lo mismo.
2. **Qué lo dispara.** Hover, clic, scroll, atajo de teclado, o aparece solo. Esto separa un tooltip de un popover, y un toast de un banner.
3. **Si bloquea o no.** Un elemento que impide interactuar con el resto de la pantalla es modal; uno que no, no lo es. Es la distinción que más se confunde y la que más cambia el código.

### Paso 2 — Buscar en el glosario

Lee `references/glossary-es.md`. Está organizado por categoría y cada entrada trae cuatro columnas: nombre en inglés, nombre en español, cómo lo describe la gente, y cuándo usarlo.

Busca primero por la columna coloquial. Es la que corresponde a cómo llegó el usuario.

Si hay dos candidatos parecidos, **preséntalos juntos con la diferencia**. Ese contraste es donde está el aprendizaje: "lo que describes puede ser un popover o un tooltip; la diferencia es que el tooltip solo informa y aparece con hover, y el popover puede tener botones y se abre con clic. ¿Cuál necesitas?"

Si no está en el glosario, dilo. No inventes un nombre que suene técnico. Describe el patrón, propón el término más cercano marcándolo como aproximación, y sugiere agregar la entrada al glosario.

### Paso 3 — Entregar la ficha

Devuelve siempre estas cinco cosas, en este orden:

1. **Nombre en inglés** — es el que hay que usar en el código, en los nombres de archivo y de componente.
2. **Nombre en español** — es el que sirve para hablar con el cliente y con el equipo.
3. **Qué es, en una frase.**
4. **Con qué se confunde** — el vecino más cercano y la diferencia en una línea.
5. **El brief para el agente** — el bloque copiable del paso 4.

Nada más. Una ficha de vocabulario que ocupa media pantalla no se usa.

### Paso 4 — Escribir el brief

Aquí está la mitad del valor de la skill. El nombre correcto por sí solo mejora poco; el nombre correcto **más las decisiones que ese componente exige** es lo que cambia el output.

Un brief útil responde siempre a lo mismo:

- **Nombre técnico** y plataforma.
- **Anatomía**: de qué partes se compone.
- **Comportamiento**: qué lo abre, qué lo cierra, qué pasa con Escape y con el clic fuera.
- **Estados**: vacío, cargando, error, deshabilitado, seleccionado.
- **Accesibilidad**: rol, etiqueta, foco, navegación por teclado.
- **Lo que NO debe hacer**: la línea que más rendimiento tiene, porque acota el espacio de improvisación.

Ejemplo del formato de salida completo:

> **Page indicator** (en) · **Indicador de página** (es)
> Los puntos debajo de un carrusel que muestran cuántos elementos hay y en cuál estás.
> No lo confundas con *pagination*: la paginación es para listas largas, lleva números y se hace clic; el indicador de página es para contenido deslizable y muchas veces ni siquiera es interactivo.
>
> Brief para el agente:
> ```
> Necesito un page indicator para el carrusel de testimonios.
> Anatomía: un punto por slide, el activo se distingue por opacidad y ancho, no por color.
> Comportamiento: es clicable y salta al slide; se actualiza también al deslizar.
> Estados: activo, inactivo, hover, foco de teclado visible.
> Accesibilidad: <nav> con aria-label, cada punto es un <button> con aria-label
> "Ir al testimonio 2 de 5" y aria-current en el activo.
> No: no uses más de 8 puntos; si hay más, cambia a contador "3 / 12".
> No animes width con transition; usa transform: scaleX.
> ```

### Paso 5 — Conectar con el contrato

Si el proyecto tiene `brand.json` y `COMPONENT_RULES.md`, léelos y **ajusta el brief a esos tokens**: radio, colores, duraciones, reglas del componente si ya existen.

Si no hay contrato y el usuario está por construir varios componentes, menciónalo una sola vez: nombrar bien un componente arregla ese componente; un contrato arregla todos los siguientes. Y ofrece la skill `design-contract`. Una vez, sin insistir.

## Cómo enseñar con esto

Tres ejercicios que funcionan y caben en cinco minutos cada uno:

1. **Nombra la pantalla.** Abre cualquier producto conocido y nombra en voz alta cada elemento visible. Lo que no puedas nombrar es exactamente lo que no vas a poder pedir.
2. **El mismo componente en tres estilos.** Pide el mismo botón o la misma tarjeta en tres estilos nombrados de la sección de estilos del glosario, y compara contra el default. La diferencia entre "hazme un botón bonito" y "hazme un botón en neobrutalismo" es la clase entera en una línea.
3. **Traduce hacia atrás.** Toma un brief que ya funcionó y quítale los nombres técnicos. Compara los dos outputs.

## Reglas duras

- **No inventes nombres.** Si no sabes, dilo y describe el patrón.
- **Mantén la plataforma pegada al término.** Un mismo elemento se llama distinto en web, en iOS y en macOS, y fingir un vocabulario universal es lo que hace que el agente genere el componente de la plataforma equivocada.
- **El inglés es para el código, el español es para la conversación.** No traduzcas nombres de componentes dentro del código: un componente llamado `TarjetaDeUsuario` rompe la convención de cualquier librería con la que vayas a trabajar.
- **Nombrar no es diseñar.** Esta skill te dice cómo se llama y qué decisiones exige. Cuál elegir depende del contrato del proyecto.

## Referencias

- `references/glossary-es.md` — más de 90 componentes y patrones con nombre en inglés, nombre en español, descripción coloquial y cuándo usarlos, más la sección de estilos visuales nombrados.
