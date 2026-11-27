---
name: landing-negocio
description: Construye la demo de la página web de un negocio local, como si ya fuera suya, con colores y fotos de su giro, la voz del negocio, su calificación de Google, movimiento en tres capas y un formulario que arma el WhatsApp. Cada demo sale distinta, con 100 en PageSpeed y sin «AI slop». También adapta al negocio un template pegado (por ejemplo, de Motion Sites). Úsalo cuando pidan «la landing del negocio número 1», la página de un negocio, el Prompt 5 o 5B del taller, o peguen un template.
---

# La demo de su página web

**Qué es:** una demo de cómo podría quedar **su** página web. El dueño la abre en su celular y piensa «así quiero verme». Si le gusta, se hacen dos o tres cambios y se vende. **No es un diagnóstico:** no le dice qué tiene bien ni qué tiene mal. Eso, si acaso, va en la conversación de venta, nunca en la página.

**Los números que la respaldan:**
- **PageSpeed de Google: 95 o más** en Rendimiento, Accesibilidad y Prácticas recomendadas. La referencia saca 100 en las tres.
- **El SEO sale entre 60 y 66 a propósito:** el `noindex` de la demo le pide a Google que no la muestre. Sin `noindex` sube a 100.

**Antes de escribir, lee `referencia.html`** (está junto a este archivo). Es una demo terminada de una veterinaria ficticia: la vara de calidad. De ahí copias **el nivel, el ritmo entre secciones, el sistema de movimiento y el código del formulario y del mapa**. Lo que **no** copias es su cara: cada demo combina sus propias variantes, paleta, letra y fotos (Paso 3), para que dos negocios nunca salgan iguales. Los textos salen siempre de los datos de **tu** negocio.

Habla con el usuario como principiante: dile qué estás haciendo en frases cortas, sin jerga.

**¿Te pegaron un template?** (el prompt de un diseño, por ejemplo de Motion Sites, o el Prompt 5B del taller) Entonces lee `desde-template.md`, junto a este archivo, y síguelo. Ahí el template pone el diseño y el movimiento, y de este archivo valen la regla de oro y los Pasos 1, 5 y 8.

## La regla de oro: es su página, habla como el negocio

- La página le habla **al cliente del negocio**, con la voz del negocio: «te explicamos», «agenda con nosotros», «nuestros clientes».
- Nunca habla del negocio en tercera persona («la clínica te contesta», «sus reseñas») ni le habla al dueño.
- Nada de análisis:
  - ni conteos de temas de reseñas («Tratamiento · 12»);
  - ni comparaciones con su página actual;
  - ni números de PageSpeed;
  - ni «problemas», «lo que te falta» u «oportunidades».
- Tampoco promesas que el negocio no ha hecho: tiempos de respuesta («te contestamos en 5 minutos»), garantías, precios o disponibilidad.
- La palabra «propuesta» o «muestra» solo aparece en el aviso de arriba y en el pie.
- **Lista para vender:** todo lo que se ve es real y funciona (WhatsApp, llamar, horario, mapa). Lo que no sale de una fuente no entra a la página o se escribe de forma que siga siendo cierto.

## Paso 1 · Junta los datos

1. Lee `mi-perfil.md` (quién vende) y busca el negocio en `prospectos/top5.md`. Si el usuario no dijo cuál, usa el #1.
2. Con el navegador, abre su ficha en Google Maps y lee el panel principal (`div[role="main"]`). Anota:
   - nombre exacto, categoría, calificación, número de reseñas, dirección, teléfono, horario y colonia;
   - lo que dice la ficha en «Información» (estacionamiento, accesible, con cita, a domicilio…);
   - servicios que mencionen la ficha, sus reseñas o su página actual;
   - de 2 a 3 frases **reales** y cortas de reseñas, con el nombre de pila y la inicial;
   - los **temas de las reseñas** (pestaña «Reseñas»), que sirven para escribir los textos («paciencia» → «revisamos con calma»), **nunca para mostrarlos como números**;
   - a quién nombran las reseñas («el doctor Gerardo»), para escoger fotos que no lo contradigan;
   - **sus colores**, si se ven en las fotos de la ficha (letrero, fachada, uniformes). Solo los colores: nunca bajes sus fotos ni copies su logo.
3. Revisa qué usaron las demos que ya existen en `landings/`: en cada `index.html`, los atributos de `<html>` (`data-portada`, `data-razones`, `data-opiniones`, `data-servicios`), la paleta del `:root` y la fuente; en cada `datos.md`, las fotos. Lo usas en el Paso 3 para que esta demo no se parezca a ninguna.
4. Guarda todo en `landings/<slug>/datos.md` (`slug` = el nombre comercial corto, sin la descripción que algunos agregan después de « - » o «|», en minúsculas, sin acentos y con guiones; por ejemplo, `smiledent`). Marca como «por confirmar» lo que no salga de una fuente.

**Nunca inventes** reseñas, premios, años de experiencia, precios ni certificaciones.

## Paso 2 · Escribe el guion antes del código

Agrega a `datos.md` una sección `## Guion` con esto, y solo después escribe el HTML:

- **Tres titulares** (la promesa del giro + «Tu <giro> en <ciudad>.») y cuál elegiste.
- **Tres razones para elegirlos**, en la voz del negocio, cada una con su prueba: un tema que repiten las reseñas («paciencia» → «Revisamos con calma») o un dato de la ficha (estacionamiento, acceso para silla de ruedas, horario de sábado). Sin prueba, la razón no entra.
- **Los servicios**, los que salen de la ficha o de las reseñas.
- **Los tres pasos de la primera visita** (escríbenos → te atendemos → seguimiento). Solo lo que es cierto para cualquier negocio del giro o sale de las reseñas.
- **Las frases de reseñas** que vas a usar.
- **La combinación** del Paso 3: variantes, paleta, letra y fotos, y en una línea por qué.
- **Lo que tomas de las referencias de tu giro:** lee su sección en `referencias-por-giro.md` (junto a este archivo) y anota 2 o 3 patrones que le queden a este negocio (una sección, una prueba, una forma de invitar a agendar). Nunca textos, fotos ni logos de esas páginas.

Cada sección contesta una pregunta del cliente: ¿me pueden atender?, ¿por qué ustedes?, ¿qué hacen?, ¿cómo es ir?, ¿qué dicen otros?, ¿cómo agendo?, ¿dónde están? La que no contesta ninguna, sale.

## Paso 3 · El mundo sale del giro, y la combinación es suya

- **La ciudad es un dato:** va en el titular («Tu veterinaria en Cancún»), en la dirección y en el mapa. Que el negocio esté en Cancún no lo vuelve playa. La única excepción son los giros que venden el lugar (tours, buceo, hoteles, restaurantes de playa): ahí el paisaje sí es el mundo.
- **Temperatura.** Los giros de confianza y cuidado (veterinaria, dentista, estética, fisioterapia, consultorios, despachos, restaurantes de día) van **claros y cálidos**: fondo claro, texto oscuro, un color de marca fuerte y un acento. Así se ven las buenas páginas de clínicas. Los giros de noche o con carácter (barbería, taller, bar, tatuajes) pueden ir **oscuros**, con la foto bajo un velo.
- **Sus colores primero.** Si anotaste sus colores en el Paso 1, úsalos como color de marca: la demo se siente suya desde el primer vistazo. Si no, usa una paleta de la tabla: la que menos se haya usado en `landings/`.
- **El fondo claro lleva un toque del color de marca** (un blanco verdoso, azulado o rosado), nunca crema o beige por reflejo.

| Giro | Temp. | Paleta A (marca · acento · fondo) | Paleta B | Foto de portada | Promesa del titular |
|---|---|---|---|---|---|
| Veterinaria | clara | verde `#24503a` · mostaza `#e9a93a` · `#f2f6ef` | marino `#1d2f4f` · menta `#7cc4ae` · `#f4f8fa` | una mascota feliz con su dueño, luz natural | «Él también es familia.» |
| Dentista | clara | azul `#0f4c6e` · menta `#5fd6c6` · `#f1f6f8` | verde agua `#0e5a52` · coral `#ff8a6b` · `#f2f7f6` | una sonrisa real o un consultorio luminoso | «Sonríe tranquilo.» |
| Estética, spa, uñas | clara | ciruela `#5a2a48` · rosa polvo `#e8a7b6` · `#faf5f7` | oliva `#4d5a2a` · durazno `#f2b48c` · `#f6f7f1` | manos, textura, calma | «Tu rato para ti.» |
| Fisioterapia, gimnasio | clara | marino `#1f3a5f` · coral `#ff6f59` · `#f1f4f8` | pizarra `#23303b` · lima `#c5e063` · `#f3f5f2` | movimiento, una persona entrenando | «Vuelve a moverte sin dolor.» |
| Restaurante, café | clara | chile `#6b2a18` · oliva `#8f9440` · `#fbfaf7` | azul tinta `#1e3a5a` · mostaza `#e8b03a` · `#f7f8fa` | el platillo estrella, de cerca | «Aquí se come como en casa.» |
| Abogado, contador, notaría | clara | tinta `#243150` · sello `#b23c25` · `#f5f6f8` | verde botella `#1f3d33` · oro viejo `#c09a4b` · `#f4f6f4` | escritorio, documentos, manos firmando | «Tus trámites, en orden.» |
| Barbería | oscura | carbón `#141414` · latón `#c9a227` · hueso `#efe9df` | azul noche `#101a2b` · cobre `#c8743e` · `#eef0f3` | manos trabajando un corte, primer plano | «Sal como te imaginaste.» |
| Taller mecánico | oscura | grafito `#16191d` · naranja `#ff7a1a` · `#e9ebee` | verde militar `#1b2117` · amarillo señal `#f2c230` · `#eceee9` | herramienta o motor en detalle | «Sin sorpresas en la cuenta.» |
| Otro giro | la que le quede | del producto principal | otra del mismo producto | el resultado que el cliente compra | lo que el cliente quiere sentir |

- **El acento** (mostaza, menta, coral…) es para estrellas, formas y detalles, nunca para texto: no da contraste.
- **Titular:** en dos partes. La promesa en peso grueso y «Tu <giro> en <ciudad>.» en peso fino, del color de marca. Puedes ajustar la promesa a lo que repiten sus reseñas.
- **Tipografía:** una sola familia de display con carácter y `system-ui` para el texto. Giros claros: Bricolage Grotesque (grotesca amable) o Fraunces (serif suave, para consultorios y despachos que quieren verse más formales). Giros oscuros: Unbounded o Bricolage Grotesque. Usa la que menos se haya usado en `landings/`. Nunca Inter, Poppins, Montserrat, Playfair ni Instrument Sans.

### Que ninguna demo se parezca

La referencia tiene una variante de cada fila; las demás están en su CSS, en el bloque «Variantes». Elige una de cada fila y escríbela en `<html>`:

| Fila | Variantes | Cuándo le queda |
|---|---|---|
| `data-portada` | **arco**: foto vertical en arco, círculo del acento detrás y tarjeta de Google abajo a la izquierda · **marco**: foto vertical en rectángulo redondeado, un bloque del acento desplazado detrás y la tarjeta arriba a la derecha · **ventana**: texto centrado arriba y la foto horizontal y ancha abajo, con una píldora del acento | arco y marco con foto vertical; ventana con una foto horizontal con aire (un consultorio, un local, una escena) |
| `data-razones` | **columnas**: tres columnas con línea arriba · **numeros**: el título a un lado y las razones numeradas 01, 02, 03 al otro | numeros cuando las razones son largas |
| `data-opiniones` | **dos**: dos citas lado a lado · **destacada**: una cita grande y la otra chica debajo | destacada cuando una cita es claramente la mejor |
| `data-servicios` | **izquierda** o **derecha**: de qué lado va la foto | al lado contrario de la foto de la portada |

**Cómo eliges:** en cada fila, la variante que menos se haya usado en `landings/` (lo revisaste en el Paso 1). Si empatan, la que mejor le quede a sus fotos y a sus textos. En la primera demo de la carpeta, cualquiera que le quede: no tiene que ser la de la referencia. Lo mismo con la paleta y la letra: así cinco negocios del mismo giro salen con cinco caras distintas y el mismo nivel.

## Paso 4 · La página, en este orden

1. **Aviso de demo**, arriba y discreto: «Vista previa · propuesta de diseño para <Negocio>, preparada por <nombre del vendedor>. No es el sitio oficial.»
2. **Encabezado fijo** (`position: sticky`): una marca simple en SVG con el nombre (nunca su logo), 2 o 3 links (Servicios · Opiniones · Ubicación; se esconden en celular) y el botón «Agenda tu cita». Fondo sólido, sin vidrio ni blur.
3. **Portada**, en la variante que elegiste:
   - el titular, una bajada en la voz del negocio, «Agenda por WhatsApp» (lleva al formulario), «Llamar al <número>» y 2 o 3 datos cortos de la ficha como etiquetas (Perros y gatos · Estacionamiento gratis);
   - la foto del giro con la forma del acento de su variante, y encima una **tarjeta de Google**: «Calificación en Google», la nota grande, estrellas SVG y «<N> reseñas». Sin el logo de Google;
   - en celular va el titular, luego la foto (que se vea en la primera pantalla) y luego la bajada y los botones. El encabezado fijo ya lleva el botón de agendar;
   - en un giro oscuro, la foto va a todo lo ancho bajo un velo sólido del tono más oscuro al 60-76 % (nunca un degradado), con la tarjeta de Google abajo.
4. **Por qué nos eligen:** las tres razones del guion, en su variante (columnas o numeradas), separadas por líneas finas (en celular, una debajo de otra). Sin íconos genéricos ni tarjetas.
5. **Servicios:** una foto de contenido y, al lado, los servicios en **filas**, cada uno con un ícono de línea dibujado en SVG (24 × 24, trazo de 1.8, todos del mismo grosor), el nombre y una línea. Nunca tarjetas.
6. **Así es tu primera visita:** los tres pasos del guion, con su número en un círculo y unidos por una línea (en celular, en vertical).
   - **La sección de su giro:** si las referencias de tu giro tienen una sección que el cliente busca primero (el menú en un restaurante, la galería de trabajos en uñas o barbería, el equipo en un despacho o una barbería), agrégala después de los servicios con el mismo nivel de la página. Si la página queda muy larga, puede tomar el lugar de la primera visita. Las fotos de trabajos van ilustrativas hasta que el negocio pase las suyas.
7. **Lo que dicen nuestros clientes:**
   - un título en la voz del negocio («Lo que dicen quienes ya nos confiaron a su mascota»);
   - la calificación en una línea («5.0 en Google · 103 reseñas»);
   - de 2 a 3 citas reales y grandes, en su variante (dos o destacada), con comillas del color de acento y nombre de pila e inicial;
   - un link «Lee las <N> reseñas en Google».
   - Sin conteos de temas.
8. **Agenda desde aquí:** el bloque del color de marca, el momento fuerte de la página. A un lado, el título y el teléfono; al otro, el formulario en una tarjeta clara que arma el mensaje de WhatsApp. Las opciones del giro van como chips. Agrega «¿Cuándo te acomoda?» (Mañana · Tarde · Lo antes posible) y el nombre. Nunca muestres horarios disponibles que no conoces.
9. **Dónde estamos:** la dirección en grande, el horario real, los datos de la ficha (estacionamiento, acceso), un mapa **que solo carga si lo piden** (un dibujo simple con «Ver el mapa aquí» y «Abrir en Google Maps») y el teléfono.
10. **Pie** con dirección y el aviso, y el **botón flotante de WhatsApp**.

**Ritmo y balance** (el de la referencia, en todas las variantes):
- El fondo alterna: claro → claro con una línea arriba → bloque suave del tinte → claro → blanco con líneas → **bloque del color de marca** (la agenda) → claro → pie oscuro. Un solo bloque fuerte por página y nunca dos fondos iguales seguidos sin una línea entre ellos.
- Cada sección lleva el mismo aire arriba y abajo (`clamp(56px, 8vw, 104px)`), el contenido a lo ancho de `1180px` como máximo y 20 px a los lados.
- Las secciones de dos columnas usan proporciones desiguales (`.85fr 1.15fr` o `1.08fr .92fr`) y alternan de qué lado va la foto.
- Escala de textos: titular hasta ~66 px con interlineado .96, títulos de sección `clamp(30px, 3.6vw, 48px)`, texto de 17 px con interlineado 1.6. Esquinas de 28 px en fotos, 18 a 26 px en tarjetas y botones de píldora.
- En escritorio ninguna sección pasa de pantalla y media; en celular todo va en una columna, con la foto de la portada en la primera pantalla.

El código del formulario y del mapa (sin librerías):

```html
<script>
document.getElementById('form-cita').addEventListener('submit', function (e) {
  e.preventDefault();
  var d = new FormData(this), nombre = (d.get('nombre') || '').trim();
  var txt = 'Hola, ' + (nombre ? 'soy ' + nombre + '. ' : '') + 'Quiero una cita para ' + d.get('trat') + ', de preferencia ' + d.get('cuando') + '.';
  location.href = 'https://wa.me/<NUMERO>?text=' + encodeURIComponent(txt);
});
document.getElementById('ver-mapa').addEventListener('click', function () {
  var f = document.createElement('iframe');
  f.src = 'https://www.google.com/maps?q=<DIRECCION CODIFICADA>&output=embed';
  f.title = 'Mapa de <Negocio>';
  document.getElementById('mapa').appendChild(f);
  this.closest('.marca-mapa').hidden = true;
});
</script>
```

## Paso 5 · Los recursos (de aquí sale el 100)

La demo es la carpeta `landings/<slug>/` con `index.html`, `img/`, `fonts/` y `vercel.json` (se publica en Vercel en el Prompt 6).

**Fotos** (de Unsplash, licencia gratuita):
1. Con el navegador busca en `https://unsplash.com/s/photos/<tema>?license=free`. Nunca uses las de **Unsplash+** (llevan un «+» en la esquina): son de pago.
   - **Busca con palabras de este negocio**, no solo del giro: la especie o la raza que mencionan sus reseñas («perrita salchicha», «golden»), su servicio estrella, el ambiente que se ve en su ficha. Haz dos o tres búsquedas distintas.
   - **No tomes ninguna de las tres primeras fotos** de un resultado: todos los agentes las eligen y las demos salen iguales.
   - **Nunca repitas** una foto que ya use otra demo de `landings/` (lo revisaste en el Paso 1). Anota en `datos.md` el `photo-id` y el link de cada foto.
2. Descárgalas en AVIF desde su CDN, con `curl`, a `img/`:
   - **portada arco o marco:** un recorte vertical `https://images.unsplash.com/<photo-id>?fm=avif&fit=crop&crop=faces&w=560&h=900&q=40`, el mismo para celular y escritorio;
   - **portada ventana:** un recorte horizontal `...?fm=avif&fit=crop&crop=faces&w=<960|1440>&h=<w×2/3>&q=40`, con `srcset` y `sizes="(max-width:1180px) 92vw, 1140px"`, el mismo para celular y escritorio;
   - **portada oscura (a todo lo ancho):** escritorio `...?fm=avif&fit=crop&crop=faces&w=<960|1440>&h=<w×2/3>&q=40` y celular `...&w=560&h=900&q=40`;
   - si la portada es una textura o un paisaje sin protagonista (agua, tela), agrega `&blur=25`. Con una persona o una mascota, nunca;
   - **foto de contenido:** `...?fm=avif&fit=crop&crop=faces&w=<480|800>&h=<w×1.25>&q=48`.
3. Si la foto tiene personas, que no contradiga las reseñas: si hablan de «el doctor Gerardo», que sea un hombre.
4. Todas llevan la leyenda «Foto ilustrativa». Las del negocio entran cuando pague.
5. En el HTML, la portada lleva `width`, `height`, `fetchpriority="high"` y su `<link rel="preload" as="image">` (en la oscura, `<picture>` con `<source media="(max-width: 640px)">` y un preload por recorte, cada uno con `media`). Las demás fotos van con `srcset`, `sizes` y `loading="lazy"`.

**Fuente:** descarga el `.woff2` del subconjunto *latin* de Google Fonts (pide la hoja de estilos con un *user-agent* de Chrome y baja la URL de `/* latin */`) a `fonts/`. Decláralo con `@font-face` y `font-display:swap`, y precárgalo con `<link rel="preload" as="font" type="font/woff2" crossorigin>`.

**Cero terceros al cargar:** nada de Google Fonts en línea, CDNs, jQuery, analítica ni el iframe de Maps (va bajo demanda). Todo el CSS va dentro de `<style>` y el JavaScript es solo el del formulario y el mapa.

**Lo demás:**
- favicon en línea (un SVG en *data URI*);
- `<meta name="robots" content="noindex">`;
- datos estructurados del tipo que corresponda al giro (`Dentist`, `VeterinaryCare`, `HairSalon`, `AutoRepair`, `Restaurant`… o `LocalBusiness`) con dirección, teléfono y horario reales, sin `aggregateRating`;
- el archivo `vercel.json`:

```json
{
  "headers": [
    { "source": "/(.*)", "headers": [
      { "key": "X-Robots-Tag", "value": "noindex, nofollow" },
      { "key": "X-Content-Type-Options", "value": "nosniff" } ] },
    { "source": "/(img|fonts)/(.*)", "headers": [
      { "key": "Cache-Control", "value": "public, max-age=31536000, immutable" } ] }
  ]
}
```

## Paso 6 · Cero «AI slop» (las reglas de impeccable)

- Sin etiqueta chiquita encima del título (el *eyebrow*).
- Sin filas de tarjetas iguales de ícono + título + texto, y sin la plantilla de «número gigante con etiqueta».
- Sin texto con degradado, sin vidrio ni blur decorativo, sin una barra de color en un solo lado de una caja redondeada.
- Sin fondo crema o beige por reflejo y sin degradados cian o morados de adorno: los colores salen del Paso 3 y van en planos sólidos.
- Sin emoji ni el carácter ★ como íconos: íconos SVG dibujados, todos del mismo grosor.
- **Sin frases de plantilla:** «Bienvenido a», «Somos líderes», «Solución integral», «En el mundo actual», «Calidad y calidez», «Tu mejor opción», «Expertos en tu salud», ni signos de admiración en los títulos.
- Las superficies del navegador también llevan el diseño: `::selection`, `:focus-visible`, `scrollbar-color`, `caret-color` y un `::placeholder` con contraste suficiente.
- Contraste AA en todo el texto, también sobre la foto. Texto de lectura de 16 px o más (el aviso, las etiquetas y el pie pueden ir de 12 a 14 px), botones de 44 px o más, interlineado de 1.3 o más en párrafos y citas, `text-wrap: balance` en los títulos y `text-wrap: pretty` en los párrafos.
- Un titular largo no pasa de unos 66 px en escritorio.

## Paso 7 · El movimiento: tres capas

La página tiene que sentirse viva. **Copia el bloque de movimiento de `referencia.html`** (el comentario «Movimiento en tres capas») y ajústalo a tu página. Todo es CSS, sin librerías:

1. **La portada entra** (al cargar, en cadena, en menos de 1.5 s):
   - el titular sube línea por línea desde una máscara (`overflow: clip` en cada línea);
   - la bajada y los botones se destapan de arriba abajo, y las etiquetas asoman una tras otra;
   - la foto hace un zoom suave de 1.14 a 1 (se ve desde el primer cuadro);
   - la forma del acento crece y después flota despacio;
   - la tarjeta de Google aterriza y sus estrellas se encienden una por una.
2. **La página se revela al bajar** (ligado al scroll):
   - el encabezado gana sombra al bajar y la portada hace un parallax leve;
   - los títulos se destapan, las razones suben escalonadas y las filas de servicios se deslizan;
   - los íconos de los servicios **se dibujan trazo a trazo** (`pathLength="1"` en cada trazo, `stroke-dasharray: 1` y la animación de `stroke-dashoffset`);
   - la línea de la primera visita se dibuja y los números aparecen; las comillas giran al entrar, el formulario sube y el mapa se abre.
3. **Todo responde al tocar:** los íconos de los botones giran un poco, el ícono de cada servicio se asoma al pasar el mouse, los chips se hunden al tocarlos y el botón flotante de WhatsApp late tres veces y se queda quieto.

Las reglas, para que el movimiento no cueste el 100 ni el contraste:
- **Solo se anima `transform`, `translate`, `clip-path`, `stroke-dashoffset` y `box-shadow`.** Nunca `width`, `height`, `top` ni `margin`.
- **El texto nunca arranca transparente** (nada de `opacity` en texto): si sale atenuado, falla en contraste. Se revela con máscara o con `clip-path`.
- **La foto de portada se ve desde el primer cuadro** (solo zoom): es el elemento que mide el LCP (lo que más tarda en pintarse de la portada).
- Las entradas usan `animation-fill-mode: backwards`, para que al terminar no quede ningún recorte que tape un borde o un foco.
- Lo ligado al scroll va dentro de `@supports (animation-timeline: view())`, y todo el movimiento dentro de `@media (prefers-reduced-motion: no-preference)`. Quien pide menos movimiento ve la página quieta y completa.
- Salida suave exponencial (`cubic-bezier(.16,1,.3,1)`), sin rebote, sin marquesinas infinitas y sin nada que parpadee. Lo único que se repite sin fin es la forma del acento flotando despacio.

## Paso 8 · Revisa, critica, mide y entrega

1. Ábrele la página al usuario (`open` en Mac, `start` en Windows). Para revisarla tú con la extensión de Chrome, que no abre archivos locales, sirve la carpeta con `python3 -m http.server 8765` (en Windows, `python`), ábrela en tu pestaña y apaga el servidor al terminar. Chrome de escritorio no baja de ~500 px de ancho: para revisar a 390 px, mete la página en un `iframe` de 390 px y comprueba que nada se desborde (dentro del iframe, `document.documentElement.scrollWidth` igual a `innerWidth`).
2. **Relee la página como si fueras el cliente del negocio.** Si alguna frase suena a análisis, a tercera persona o a vendedor, reescríbela.
3. **La crítica.** Califica del 1 al 10 y corrige todo lo que saque menos de 8 antes de entregar:
   - **¿Se nota que lo hizo una IA?** Si se la enseñas a alguien y le dices que la hizo una IA, ¿te cree de inmediato? Entonces reprueba.
   - **Variedad:** puesta junto a las demás demos de `landings/`, ¿se distingue a primera vista (portada, colores, letra, fotos)? Si parece hermana de otra, cambia la variante o la paleta.
   - **Jerarquía:** ¿el botón de agendar se encuentra en 2 segundos, en celular y en escritorio?
   - **Emoción:** ¿se siente como el giro (cálida, limpia, confiable) o como una plantilla?
   - **Celular:** ¿se ve tan cuidada como en escritorio? ¿La foto aparece en la primera pantalla?
   - **Voz:** ¿todo suena al negocio, con el mismo tú o usted de principio a fin?
   - **Movimiento:** ¿la portada entra con vida, la página se revela al bajar y todo responde al tocar, sin marear? Prueba también con «reducir movimiento» activado: la página debe verse completa.
4. Opcional: la **captura de celular** para mandarla por WhatsApp. Chrome de escritorio no baja de ~500 px de ancho, así que se captura un marco (es una foto de tu propia página, no navegar):
   - crea `_marco.html` con un `iframe` de 390 × 2600 que apunte a `index.html`;
   - en Mac: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --force-prefers-reduced-motion --screenshot=<ruta>/captura-celular.png --window-size=390,2600 --hide-scrollbars --virtual-time-budget=6000 file://<ruta>/_marco.html`;
   - borra el marco y revisa que se vean las caras de la portada y que no haya nada cortado.
5. **PageSpeed de Google**, cuando la publiquen en Vercel (Prompt 6): abre `https://pagespeed.web.dev/analysis?url=<link>&form_factor=mobile`, espera los círculos y lee solo los círculos y las métricas. Repite en escritorio. Si Rendimiento sale debajo de 95, revisa en este orden:
   - que la foto de portada no pese más de 60 KB;
   - que nada cargue de terceros;
   - que la fuente esté precargada.
6. Dile al usuario, en seis líneas o menos:
   - dónde quedó;
   - las calificaciones de la crítica y qué corregiste;
   - qué no pudiste probar (por ejemplo, PageSpeed queda pendiente hasta publicarla);
   - qué datos están «por confirmar»;
   - que puede pedir cambios en lenguaje normal, y que sigue el **Prompt 6**.
