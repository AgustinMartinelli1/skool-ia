# Otra versión, desde un template

Lo usas cuando el usuario pega el prompt de un template (por ejemplo, uno de Motion Sites) y pide una versión de la landing de un negocio con ese diseño. Es el Prompt 5B del taller.

**El reparto:** el template pone la cara (la composición de la portada, la letra, el efecto especial y el movimiento). El negocio pone todo lo demás: textos, datos, fotos, color de acento y contacto. Sigue siendo una demo de **su** página, no del producto del template.

**De `SKILL.md` siguen valiendo:** la regla de oro, el Paso 1 (los datos), el Paso 5 (los recursos) y el Paso 8 (revisar y medir). Los Pasos 3, 4, 6 y 7 los reemplaza el template, con las reglas de este archivo. Del Paso 6 se van las reglas de estilo (vidrio, letras prohibidas, etiquetas sobre los títulos) y **se quedan las de accesibilidad**: texto de lectura de 16 px o más, botones de 44 px o más, contraste AA, foco visible y las superficies del navegador.

**La carpeta:** `landings/<slug>-template/`, con el mismo `slug` corto de la versión normal (Paso 1), y dentro `index.html`, `img/`, `fonts/`, `vercel.json` y `datos.md`.

## 1 · Junta los datos

Haz el Paso 1 de `SKILL.md` y guarda todo en el `datos.md` de **tu** carpeta.

Si al mismo tiempo otra sesión está haciendo la versión normal del mismo negocio (el Prompt 5), no la esperes y no toques su carpeta `landings/<slug>/`. Abre tu propia pestaña de Chrome y ciérrala al terminar. Si una página no carga porque el navegador está ocupado, espera unos segundos y reintenta.

## 2 · Lee el template antes de escribir

Agrega a `datos.md` una sección `## Template` con:
- **La portada:** dónde va cada cosa (titular, textos chicos, botón, detalles de las esquinas).
- **La letra:** sus familias y pesos.
- **Los colores:** los neutros (fondo, texto) y el de acento.
- **El efecto especial:** lo que hace único al template (un reflector que sigue al mouse, texto que se arma letra por letra, una foto que se divide…).
- **El movimiento:** cada animación con su duración, su retraso y su curva.
- **Lo que no sirve para un negocio:** textos en inglés, nombres de marca del template, links falsos, imágenes y videos propios del template.

Si el template no le queda al giro (uno oscuro y dramático para una pediatra), dilo en una línea y sigue: ajusta el color y la foto, no la estructura.

Después escribe el `## Guion`: el titular y la bajada en la voz del negocio, los servicios, las opiniones que vas a usar y qué texto del negocio va en cada lugar del template.

## 3 · Tradúcelo a una sola página

Aunque el template pida React, Vite, Tailwind, Next.js o librerías de animación, la demo es **una sola página en HTML, CSS y JavaScript, sin librerías**, igual que las demás demos. Así no hay nada que instalar, carga rápido y se publica igual en el Prompt 6. Tiene que verse y moverse como el template:
- **Clases de Tailwind:** pásalas a CSS con los mismos valores (espacios, tamaños, radios, colores). Sus cortes de pantalla son `sm` 640 px, `md` 768 px y `lg` 1024 px.
- **Estado de React** (abrir el menú, seguir el mouse): JavaScript simple con `addEventListener`.
- **Íconos de librerías** (lucide y similares): el SVG dentro del HTML.
- **Letras:** las del template, aunque sean de las que el Paso 3 evita, descargadas a `fonts/` como dice el Paso 5 (nunca Google Fonts en línea). Dos familias como máximo.
- **Efectos pesados:** usa su versión ligera, que se vea igual:
  - un canvas que se vuelve imagen en cada cuadro → una máscara de CSS (`mask-image: radial-gradient(...)`) que se mueve con variables de CSS;
  - un componente que se redibuja en cada cuadro → un `requestAnimationFrame` que solo cambia variables de CSS;
  - GSAP, Framer Motion o Three.js → animaciones de CSS (y lo ligado al scroll, dentro de `@supports (animation-timeline: view())`);
  - un video de fondo → una foto del giro con un zoom lento.

**El celular primero.** El dueño va a abrir la demo en su celular, desde WhatsApp, y ahí no hay mouse:
- Lo que sigue al mouse, en celular se mueve solo (un recorrido lento y suave) y sigue el dedo cuando lo tocan (`pointermove`, con listeners `passive`).
- Lo que solo pasa al pasar el mouse (`hover`), en celular se ve desde el inicio o pasa al tocar.
- Si el template pone el texto encima de una foto a pantalla completa, en celular el texto no tapa la cara: el titular arriba, la cara en medio y los botones abajo (o un velo detrás del texto).
- Revisa a 390 px que la portada se lea completa y que nada se desborde.

**Menos movimiento:** con `prefers-reduced-motion: reduce`, la página se ve quieta y completa, y el efecto especial queda en una pose bonita (por ejemplo, el reflector fijo sobre la cara de la foto).

## 4 · Las fotos

- **Nunca uses las imágenes, videos ni modelos 3D del template.** Son del template, no del negocio, y cargan de otro servidor. Cámbialos por fotos del giro de Unsplash, con todas las reglas del Paso 5: búsquedas con palabras del negocio, nada de las tres primeras de un resultado, sin repetir fotos de otras demos, AVIF y la leyenda «Foto ilustrativa».
- **Si el efecto usa dos imágenes que hacen pareja** (una de base y otra que se revela encima), usa la misma foto dos veces con distinto tratamiento: por ejemplo, la base en blanco y negro y más oscura (`filter: grayscale(1) brightness(.55)`) y la que se revela, a color. Es un solo archivo.
- Una textura, un degradado o una forma abstracta del template se puede quedar si va con los colores del negocio.
- La foto de portada se ve desde el primer cuadro (solo zoom, nunca `opacity`): es lo que mide el LCP (lo que más tarda en pintarse).
- **Elige rápido:** busca una foto con espacio libre donde el template pone el texto y que también sirva en recorte vertical para celular. Con dos o tres búsquedas basta: si ninguna queda perfecta, toma la mejor y ajusta el encuadre con `object-position`.

## 5 · La página completa

El template casi siempre es solo una portada. Para vender hace falta más. Usa **en todo** la letra, los colores, los radios, los botones y las curvas de movimiento del template:

1. **El aviso de demo** del Paso 4 de `SKILL.md`. En una portada a pantalla completa, va como una franja delgada arriba que no tape el menú.
2. **La portada del template**, con el negocio en cada lugar:
   - el titular grande, con la promesa del giro y la ciudad, tan grande como el del template si cabe; si la ciudad no cabe, la segunda parte va más chica;
   - los textos chicos: la bajada en la voz del negocio y 2 o 3 datos de la ficha;
   - el botón principal: «Agenda por WhatsApp» (lleva al formulario), y cerca, «Llamar al <número>»;
   - la calificación de Google (la nota, estrellas SVG y «<N> reseñas») en el lugar de un dato o una tarjeta del template, sin el logo de Google;
   - los detalles de las esquinas (un año, una pista para bajar) con algo real: la colonia, el horario, «Baja para ver más»;
   - el menú: el nombre del negocio con la letra del template (nunca su logo), los links a Servicios · Opiniones · Ubicación y el botón «Agenda tu cita». Si el template trae menú de celular, también.
3. **Servicios**, en filas o en la forma que traiga el template, nunca en tarjetas iguales de ícono.
4. **Opiniones**: de 2 a 3 citas reales con nombre de pila e inicial, la calificación en una línea y el link «Lee las <N> reseñas en Google».
5. **Agenda desde aquí**: el formulario que arma el mensaje de WhatsApp (el código del Paso 4 de `SKILL.md`).
6. **Dónde estamos**: dirección, horario real y el mapa que solo carga si lo piden (el código del Paso 4).
7. **El pie**, con el aviso, y el botón flotante de WhatsApp.

Es más corta que la versión normal a propósito: sin «Por qué nos eligen» ni «Así es tu primera visita». La portada es la protagonista.

**Lo que va sobre la foto necesita su versión para fondo claro:** si el menú del template es de vidrio con texto blanco, al salir de la portada se vuelve sólido (un `IntersectionObserver` sobre la portada que le pone una clase al menú). Lo mismo para cualquier cosa fija que se quede encima de las secciones claras.

**Los textos:** todo en español y en la voz del negocio, con la regla de oro de `SKILL.md`. Nada del template se queda en inglés, ni sus nombres de marca. El `<title>` es «<Negocio> · <giro> en <ciudad>».

**Los colores:** los neutros del template (el negro, el blanco) se quedan. El de acento sale de los colores del negocio o de la paleta de su giro (la tabla del Paso 3 de `SKILL.md`). Contraste AA en todo el texto, también sobre la foto.

**El movimiento:**
- El de la portada es el del template, con sus curvas y su orden. Si su entrada termina después de 1.5 segundos, acorta los retrasos para que termine antes.
- Las secciones de abajo entran con las mismas curvas del template.
- Si el template hace aparecer el texto de la portada con `opacity` o `blur` al cargar, se queda.
- El texto que queda encima del efecto (por ejemplo, cuando el reflector pasa detrás del titular) lleva una sombra suave o un velo, para que se lea en cualquier punto.
- Lo que se revela al bajar nunca usa `opacity` en el texto: si el texto se queda a medio aparecer, falla en contraste. Usa `transform` o `clip-path`.

**Lo de siempre** (Paso 5): favicon en línea, `noindex`, datos estructurados del giro, `vercel.json` y cero terceros al cargar.

## 6 · Revisa y entrega

Haz el Paso 8 de `SKILL.md`, con estos cambios en la crítica:
- En lugar de **Variedad**, califica la **Fidelidad**: puesta junto al template, ¿se reconoce su portada y su efecto especial?
- Agrega **Negocio**: ¿se siente como su giro y como su página, o como el producto del template?
- En **Celular**: ¿el efecto especial se ve y se siente en el teléfono, sin mouse?

Si al terminar ya existe `landings/<slug>/datos.md` (la versión normal), revisa que ninguna foto se repita entre las dos.

Al entregar, dile al usuario en una línea qué cambiaste del template y por qué (por ejemplo: «cambié React por una página sola y el reflector ahora también se mueve en el celular»).
