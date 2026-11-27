# Catálogo de anti-patrones

No es una lista de cosas feas. Es una lista de **defaults**: lo que un modelo produce cuando nadie decidió por él. Ninguno de estos elementos es malo en sí mismo; son malos cuando aparecen porque nadie eligió.

Regla de uso: no copies este catálogo completo dentro de `brand.json`. Traduce a `anti_slop.forbidden_patterns[]` **solo los que aplican a este proyecto**, con nombre. Una lista de 40 prohibiciones genéricas se ignora; una de seis con nombre propio se respeta.

---

## Por qué existen los tells

Un modelo entrenado con millones de interfaces devuelve la mediana de esas interfaces. La mediana no es el promedio de lo bueno: es lo que más se repite. Por eso el slop es reconocible aunque cada pieza esté correctamente ejecutada. El antídoto no es "más calidad", es **una decisión declarada**, que es exactamente lo que el contrato guarda.

---

## 1. Color

### El índigo por defecto

El tell más citado. Un producto tras otro con el mismo azul-violeta saturado como color primario.

Precisión que sí importa, porque alguien te la va a corregir en vivo: el `bg-indigo-500` que se volvió meme viene de **Tailwind UI**, la librería de componentes de pago, **no** de Tailwind CSS core. En agosto de 2025 Adam Wathan se disculpó públicamente por haberlo puesto en todos los botones de Tailwind UI cinco años antes.

**Antídoto en el contrato:** `restricted_hue_range_hsl: [235, 285]`. El gate lo aplica al color primario: si su tono cae ahí, falla. La excepción se declara explícitamente, con el arquetipo *Magician* o con `purple_as_primary` en `brand.archetype.allowed_behaviors[]`. Los tres morados más repetidos (`#6366F1`, `#8B5CF6`, `#A855F7`) además están prohibidos por hex literal en `anti_slop.forbidden_colors[]`.

### El gradiente violeta-a-rosa

Fondo o texto con degradado de violeta a rosa o a cian. Es la firma visual de "generado sin brief".

**Antídoto:** si el proyecto usa gradientes, que estén en `tokens` con hex de inicio y fin y un `use_for`. Un gradiente elegido es distinto de un gradiente por default.

### Texto con degradado en los titulares

Titular con `background-clip: text` y degradado. Se ve bien una vez y luego se ve en todas partes. Además suele romper el contraste medible.

**Antídoto:** prohíbelo salvo que el eje `expression` esté en 4 o 5, y aun así en un solo lugar de toda la interfaz.

### Un solo color haciendo todo el trabajo

El primario en el botón, en el borde, en el ícono, en el badge, en el link, en el hover. Cuando el color primario aparece en todas partes, deja de significar "aquí".

**Antídoto:** `validation.max_primary_color_usage_percent`. El primario marca la acción principal; el resto vive en grises, bordes y estados. Este es un límite que se revisa a ojo: el gate no cuenta usos de color en el CSS.

---

## 2. Tipografía

### La familia por defecto

Cuando el modelo no tiene instrucción, elige la fuente que más aparece en su entrenamiento: Inter en la web moderna. La fuente no tiene nada de malo. Elegirla sin haberla elegido, sí.

**Antídoto:** `tokens.typography` con `family` explícita, `weights[]` acotados y `avoid_for[]`. Si acabas usando Inter, que sea porque la comparaste con tres más.

### Escala tipográfica sin jerarquía

Tres tamaños que se parecen demasiado: 16, 18, 20. El resultado es una página donde todo pesa lo mismo y la vista no sabe dónde empezar.

**Antídoto:** salto real entre niveles. Si el eje `editoriality` es alto, el salto entre título y cuerpo tiene que ser evidente a un metro de distancia.

### Todo en el mismo peso

Regular para todo, o negrita para todo. La jerarquía se resuelve con tamaño, peso, color y espacio: usar uno solo de los cuatro es dejar tres herramientas en la caja.

### La display metida en el cuerpo del texto

Una fuente con carácter a 14px en un párrafo de 90 caracteres por línea. Ilegible.

**Antídoto:** `avoid_for[]`. Este campo existe exactamente para esto.

---

## 3. Forma y espacio

### El mismo radio en todo

Radio de 16px en el botón, en la tarjeta, en el input, en el avatar, en el modal. Es el tell más barato de detectar y el más fácil de arreglar.

**Antídoto:** `validation.max_radius_values: 3`, y que los tres tengan función: `sm` para controles, `md` para tarjetas, `lg` para superficies grandes. Un botón y un modal no tienen por qué compartir esquina.

### Espaciado sin sistema

Márgenes de 13px, 22px, 37px, elegidos uno por uno. La retícula desaparece y la página se siente accidental.

**Antídoto:** `spacing.unit` de 4 u 8 y toda la escala derivada de ahí.

### Tarjetas dentro de tarjetas

Una superficie elevada dentro de otra superficie elevada dentro de un contenedor con borde. Tres bordes para separar dos cosas.

**Antídoto:** una regla en `COMPONENT_RULES.md`: un nivel de elevación por región. Si necesitas separar dentro de una tarjeta, usa espacio o una línea, no otra tarjeta.

### Borde y sombra a la vez

La sombra ya dice "esto está encima". El borde también. Juntos se leen como indecisión.

---

## 4. Estructura

### El hero centrado de siempre

Titular centrado, subtítulo centrado, dos botones centrados, todo sobre un fondo con degradado suave. Es la estructura más repetida de la web actual.

**Antídoto:** no está prohibido centrar. Está prohibido centrar **por default**. Si el hero va centrado, que sea porque el eje `editoriality` o el arquetipo lo pidieron, y que quede escrito.

### Las tres tarjetas

Sección de features resuelta como tres columnas iguales, con ícono de línea arriba, título de tres palabras y dos líneas de texto. Siempre tres, siempre iguales, siempre en fila.

**Antídoto:** si hay cinco features, muestra cinco. Si una importa más, que sea más grande. La simetría perfecta es la forma más rápida de decir "no jerarquicé nada".

### Íconos de línea genéricos como relleno

Un ícono por tarjeta porque la tarjeta se veía vacía. Si el ícono no distingue a esa tarjeta de la de al lado, no está informando: está decorando un hueco.

### Estados que no existen

El caso feliz maquetado con esmero y ningún estado vacío, de carga o de error. Es donde más se nota que nadie usó el producto.

**Antídoto:** una regla en `COMPONENT_RULES.md`: toda lista tiene estado vacío, toda carga tiene esqueleto o indicador, todo error dice qué hacer después.

---

## 5. Movimiento

Estas son reglas de rendimiento y de percepción, no de gusto. Van en `motion.json` y el gate las revisa.

### Animar propiedades de layout

`transition: width`, `height`, `top`, `left`, `padding`, `margin`. Cada frame obliga al navegador a recalcular la disposición de la página, y se siente pesado incluso cuando el número de milisegundos es correcto.

**Antídoto:** `safe_props` (`transform`, `opacity`, `color`, `background-color`, `border-color`, `box-shadow`, `clip-path`) y `unsafe_props`. El gate recorre los `.css`, `.tsx` y `.jsx` del proyecto y falla si encuentra una `transition` sobre una prop insegura. Las duraciones y el bloque de `prefers-reduced-motion` no los verifica: esos los revisas tú.

### Todo a 500ms

La duración por defecto de quien no eligió duración. Hace que la interfaz se sienta lenta y muerta.

**Antídoto:** cuatro duraciones nombradas (`instant`, `fast`, `base`, `slow`) y una regla: el feedback de interacción nunca pasa de 200ms.

### Curva equivocada en la dirección equivocada

`ease-in` en una entrada hace que el elemento arranque lento y llegue de golpe. Entrada con `ease-out`, salida con `ease-in`. Y `linear` no existe para movimiento de UI, solo para giros continuos.

### Animar lo que ocurre muchas veces

Una transición bonita en el hover de una fila de tabla es una transición que el usuario va a ver 300 veces por sesión. Ahí el movimiento estorba.

### Ignorar `prefers-reduced-motion`

No es opcional. El sistema operativo ya sabe quién no quiere movimiento; ignorarlo es ignorar una preferencia explícita del usuario.

---

## 6. Copy

### Adjetivos donde van números

"Increíblemente rápido" no dice nada. "Responde en 200ms" sí. El copy genérico es el mismo fenómeno que el diseño genérico: la mediana del corpus.

**Antídoto:** `voice.principles[]` con "números concretos, nunca adjetivos", y `voice.avoid_words[]`.

### El vocabulario de las plantillas

Familias de palabras que aparecen en cualquier página de producto y por lo tanto no distinguen ninguna: promesas de transformación, superlativos de velocidad, verbos de potenciar y desbloquear, adjetivos de "sin fricción".

Escribe las tuyas en `avoid_words[]`. Son ejemplos propios del proyecto, no una lista canónica: lo que está documentado como fenómeno es la **categoría** de buzzwords, no cada frase individual. No presentes una frase concreta como "tell documentado" salvo que la tengas en una fuente citable.

### El tricolon automático

"Rápido, simple y potente." Tres adjetivos con coma y una "y" al final. Es una de las estructuras más repetidas en los taglines generados, y no comunica nada. (No le pongas porcentaje: no hay una fuente que lo mida, y el número inventado es justo lo que esta lista te enseña a no hacer.)

**Antídoto:** `sentence_rules.avoid[]` con "tricolon".

### El chiste en el lugar equivocado

Copy juguetón en un mensaje de error, en un cobro fallido o en un borrado. Ahí el usuario quiere una instrucción, no una personalidad.

---

## 7. Accesibilidad, que también es diseño

Estos no son "tells de IA", son fallas que el código generado arrastra sistemáticamente. Van en `COMPONENT_RULES.md`.

- Texto de bajo contraste como decisión estética. Gris claro sobre blanco no es elegante, es ilegible. El piso es 4.5:1 para texto de cuerpo.
- Botones de solo ícono sin etiqueta accesible.
- Foco de teclado eliminado con `outline: none` y nada en su lugar.
- Color como único portador de significado: si el estado de error solo se comunica con rojo, no se comunica.
- Áreas táctiles menores a 44px de lado en móvil.
- Acciones destructivas sin confirmación ni deshacer.

---

## Nota sobre las fuentes

Las listas públicas de tells de UI generada por IA vienen de tres tipos de fuente: detectores deterministas de proyectos abiertos, documentación de accesibilidad y rendimiento, y contenido de marketing de agencias con interés comercial en el tema. Los tres son útiles; solo el tercero conviene citarlo con atribución explícita ("según tal estudio") y no como investigación independiente.

Cuando cites un tell en clase o en un README, cita la categoría documentada, no un ejemplo inventado que suene bien.
