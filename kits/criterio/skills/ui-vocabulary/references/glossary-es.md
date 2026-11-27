# Glosario de UI — español e inglés

Cómo leerlo: busca por la tercera columna, que es como llega el usuario. Entrega la primera (para el código) y la segunda (para la conversación).

El nombre en inglés es el que va en el código. El nombre en español es el que va en la junta con el cliente. No los mezcles: un componente llamado `TarjetaDeUsuario` pelea con cualquier librería con la que vayas a trabajar.

Cuando dos entradas se parezcan, la columna "cuándo usarlo" trae la distinción. Esa distinción es el contenido real de este archivo.

---

## 1. Navegación

| Inglés | Español | Cómo lo describe la gente | Cuándo usarlo |
|---|---|---|---|
| **Navbar / top navigation** | Barra de navegación superior | "el menú de arriba" | Navegación principal de un sitio. Máximo 5 a 7 destinos; si tienes más, necesitas agrupar o pasar a sidebar. |
| **Sidebar / side navigation** | Barra lateral de navegación | "el menú de la izquierda" | Apps con muchas secciones de igual jerarquía. Aguanta más destinos que la barra superior y permite anidar un nivel. |
| **Tab bar / bottom navigation** | Barra de pestañas inferior | "los botoncitos de abajo de la app" | Móvil, entre 3 y 5 destinos principales que el usuario alterna todo el tiempo. No la uses para acciones, solo para destinos. |
| **Tabs** | Pestañas | "las pestañitas para cambiar de sección" | Alternar entre vistas del **mismo** objeto sin cambiar de página. Si el contenido cambia de contexto, no son tabs, es navegación. |
| **Segmented control** | Control segmentado | "los botones pegados donde solo queda uno prendido" | Dos a cuatro opciones excluyentes que filtran o cambian la vista actual. Todas las opciones visibles a la vez. Si son más de cuatro, usa un select. |
| **Breadcrumb** | Ruta de navegación / migas de pan | "la rutita que dice dónde estoy" | Jerarquías de tres niveles o más donde el usuario puede entrar directo desde afuera. Inútil en apps planas. |
| **Pagination** | Paginación | "los numeritos 1, 2, 3 al final de la lista" | Listas largas donde importa poder volver a una página concreta o compartir la URL. Prefiérela sobre scroll infinito en resultados de búsqueda y catálogos. |
| **Page indicator / pagination dots** | Indicador de página / puntos de paginación | "los puntitos debajo del carrusel" | Contenido deslizable corto. Comunica cuántos hay y en cuál estás. Con más de 8 elementos cambia a un contador "3 / 12". |
| **Stepper / wizard** | Asistente por pasos | "el paso 1 de 3 con la barrita" | Procesos largos con orden obligatorio: alta, compra, configuración inicial. Muestra siempre cuántos pasos faltan. |
| **Mega menu** | Megamenú | "el menú gigante que se abre con muchas columnas" | Catálogos amplios con categorías paralelas. Necesita agrupación visible; sin títulos de grupo es solo una lista larga. |
| **Command palette** | Paleta de comandos | "el buscador que sale con Cmd+K" | Herramientas de uso diario e intensivo. Convierte cualquier acción en búsqueda de texto. Es el patrón que más productividad agrega a un producto denso. |
| **Skip link** | Enlace de salto | "el link invisible que aparece al tabular" | Obligatorio en cualquier sitio con navegación larga. Permite saltar directo al contenido con el teclado. Invisible hasta que recibe foco. |
| **Back to top** | Volver arriba | "la flechita para subir" | Páginas de scroll muy largo. Aparece después de cierto desplazamiento, nunca desde el inicio. |
| **Drawer / off-canvas panel** | Panel deslizante / cajón | "el menú que sale de un lado" | Navegación o filtros secundarios que no caben en pantalla. En web suele venir de la izquierda; los paneles de detalle, de la derecha. |
| **Bottom sheet** | Hoja inferior | "el panel que sube desde abajo en el celular" | Móvil. Acciones o contenido secundario al alcance del pulgar. Puede tener varias alturas de reposo. No es un modal salvo que bloquee el fondo. |
| **Floating action button (FAB)** | Botón de acción flotante | "el botón redondo con el + abajo a la derecha" | Una sola acción principal, muy frecuente, en móvil. Uno por pantalla. Si tienes dos, ninguno es el principal. |
| **View switcher** | Selector de vista | "el botón de ver en lista o en cuadrícula" | Cuando el mismo contenido se lee distinto en dos formatos. Recuerda la preferencia del usuario o no sirve de nada. |

---

## 2. Superposiciones

La pregunta que decide todo en esta categoría: **¿bloquea el resto de la pantalla?** Si sí, es modal. Si no, no lo es. Confundirlo cambia el código, el foco de teclado y la experiencia completa.

| Inglés | Español | Cómo lo describe la gente | Cuándo usarlo |
|---|---|---|---|
| **Modal / dialog** | Modal / diálogo | "la ventanita que sale encima y bloquea todo" | Una tarea que hay que terminar o cancelar antes de seguir. Cierra con Escape y con clic fuera, salvo que haya datos sin guardar. Atrapa el foco de teclado dentro. |
| **Alert dialog** | Diálogo de alerta / confirmación | "el ¿estás seguro?" | Solo para acciones destructivas o irreversibles. **No** cierra con clic fuera. El botón de confirmar dice el verbo ("Eliminar"), nunca "Aceptar". |
| **Side sheet / panel** | Panel lateral | "el panel de detalles que sale de la derecha" | Ver o editar el detalle de un elemento sin perder de vista la lista. Alternativa a navegar a otra página. |
| **Popover** | Popover / globo emergente | "el cuadrito que sale al darle clic al ícono" | Contenido interactivo anclado a un elemento: un formulario corto, un filtro, opciones. Se abre con clic y puede tener botones. |
| **Tooltip** | Globo de ayuda / información sobre herramienta | "el textito que sale al pasar el mouse" | Solo texto corto y descriptivo. Nunca contiene botones ni links, nunca guarda información que no esté disponible de otra forma, y tiene que aparecer también con foco de teclado. |
| **Dropdown menu** | Menú desplegable | "el menú que se abre hacia abajo" | Lista de **acciones**. No lo confundas con el select, que sirve para **elegir un valor** dentro de un formulario. |
| **Context menu** | Menú contextual | "el menú del clic derecho" | Acciones sobre un objeto específico en herramientas de escritorio. En web hay que duplicar siempre esas acciones en algún lugar visible. |
| **Toast / snackbar** | Notificación emergente | "el mensajito que sale abajo y se va solo" | Confirmar que algo pasó, sin interrumpir. Se va solo. Si lleva la opción de deshacer, dura más y no desaparece con el mouse encima. Nunca metas ahí un error que requiere acción. |
| **Banner / inline alert** | Aviso / banner | "la barra de aviso hasta arriba" | Estado persistente que afecta a toda la página: mantenimiento, cuenta vencida, modo de prueba. Se queda hasta que se resuelve. |
| **Lightbox** | Visor de imagen ampliada | "cuando le das clic a la foto y se hace grande" | Galerías. Debe permitir navegar entre imágenes con el teclado y cerrar con Escape. |
| **Coach mark / tour tooltip** | Guía de descubrimiento | "el tutorial con flechitas la primera vez" | Máximo tres pasos, saltable siempre. Un tour de ocho pasos es una interfaz que no se explica sola. |
| **Backdrop / scrim** | Fondo atenuado | "cuando se oscurece todo atrás del modal" | Acompaña a lo que bloquea. Si no bloquea, no lleva backdrop. Es la señal visual de "esto primero". |

---

## 3. Formularios y entrada de datos

| Inglés | Español | Cómo lo describe la gente | Cuándo usarlo |
|---|---|---|---|
| **Text field / input** | Campo de texto | "la cajita para escribir" | Texto de una línea. Etiqueta siempre visible arriba: el placeholder como etiqueta desaparece justo cuando el usuario lo necesita. |
| **Textarea** | Área de texto | "la caja grande para párrafos" | Texto de varias líneas. Que crezca con el contenido hasta un tope. |
| **Select** | Lista desplegable / selector | "el de la flechita que despliega opciones" | Elegir **un valor** entre 5 y 15 opciones conocidas. Menos de 5, usa radios; más de 15, usa combobox. |
| **Combobox / autocomplete** | Campo con autocompletado | "el buscador que sugiere mientras escribes" | Listas largas: países, usuarios, productos. Permite escribir y filtrar. |
| **Multi-select / token field** | Selección múltiple con etiquetas | "donde eliges varios y quedan en cuadritos" | Etiquetas, destinatarios, categorías. Cada valor elegido se vuelve un chip que se puede quitar. |
| **Checkbox** | Casilla de verificación | "el cuadrito de la palomita" | Opciones independientes entre sí, o un sí/no dentro de un formulario que se envía. |
| **Radio group** | Grupo de opciones excluyentes | "los circulitos donde solo se elige uno" | De 2 a 5 opciones excluyentes, todas visibles. Siempre hay una preseleccionada. |
| **Toggle / switch** | Interruptor | "el switch de prendido y apagado" | Ajustes que se aplican **al instante**. Si el cambio necesita botón de guardar, lo correcto es un checkbox, no un switch. |
| **Slider** | Deslizador | "la barrita que arrastras" | Valores aproximados donde el resultado se ve al momento: volumen, brillo, zoom. Si el número exacto importa, acompáñalo de un campo numérico. |
| **Range slider** | Deslizador de rango | "la barrita con dos puntitos, de mínimo a máximo" | Filtros de precio, fecha o tamaño. |
| **Number input / stepper** | Campo numérico con más y menos | "el + y el – de la cantidad" | Cantidades pequeñas y discretas. Con más de 10 unidades habituales, deja escribir el número. |
| **Date picker** | Selector de fecha | "el calendarito" | Fechas donde importa el día de la semana o la cercanía. Deja siempre escribir la fecha a mano también. |
| **Time picker** | Selector de hora | "el reloj para elegir la hora" | Horarios y citas. Respeta el formato de 12 o 24 horas de la región. |
| **File upload / dropzone** | Zona de carga de archivos | "donde arrastras el archivo" | Siempre con botón alternativo: arrastrar no funciona con teclado ni en móvil. Muestra formatos y peso máximo antes de que el usuario falle. |
| **Search field** | Campo de búsqueda | "la lupita" | Con más de 20 elementos en pantalla. Si la búsqueda es la acción principal del producto, va en la barra superior y con atajo de teclado. |
| **OTP input** | Campo de código de verificación | "las cajitas del código de 6 dígitos" | Verificación por SMS o correo. Debe aceptar pegar el código completo de una vez; si no, es una tortura. |
| **Password strength meter** | Medidor de fuerza de contraseña | "la barrita que dice si tu contraseña es débil" | Solo si hay reglas reales detrás. Un medidor decorativo enseña a los usuarios a ignorarlo. |
| **Field label** | Etiqueta de campo | "el nombre que va arriba del campo" | Siempre visible y asociada al campo. Es lo que lee un lector de pantalla y lo que amplía el área de clic. |
| **Helper text** | Texto de ayuda | "el textito gris debajo del campo" | Explicar el formato **antes** del error, no después. |
| **Inline validation / error text** | Validación en línea | "el mensaje rojo debajo del campo" | Al salir del campo, no en cada tecla. Di qué está mal y cómo arreglarlo, no solo "campo inválido". Nunca solo con color: lleva ícono y texto. |
| **Form / fieldset** | Formulario / grupo de campos | "el formulario" | Agrupa campos relacionados con un título. Un formulario de 20 campos sin grupos se abandona. |

---

## 4. Contenido y datos

| Inglés | Español | Cómo lo describe la gente | Cuándo usarlo |
|---|---|---|---|
| **Card** | Tarjeta | "el cuadrito con foto y texto" | Objetos independientes que se pueden reordenar o filtrar. Si el contenido es homogéneo y comparable, casi siempre una tabla o una lista funcionan mejor. Nunca metas una tarjeta dentro de otra. |
| **Table / data grid** | Tabla / cuadrícula de datos | "la tablita tipo Excel" | Datos comparables por columna. Números alineados a la derecha y con cifras tabulares. El *data grid* además edita, ordena y fija columnas. |
| **List / list item** | Lista | "el listado de filas" | Elementos de estructura uniforme donde importa el orden o el escaneo rápido. Más ligera que las tarjetas y mucho más densa. |
| **Accordion** | Acordeón | "las preguntas que se abren y se cierran" | Contenido largo y opcional, como preguntas frecuentes. No lo uses para esconder algo que el usuario necesita para decidir. |
| **Disclosure / show more** | Desplegable / ver más | "el 'ver más'" | Un solo bloque de contenido que se expande. El acordeón es un conjunto de estos, coordinados. |
| **Tree view** | Vista de árbol | "el explorador de carpetas" | Jerarquías anidadas y navegables: archivos, categorías, organigramas. |
| **Timeline** | Línea de tiempo | "la línea con los hitos" | Secuencias con fecha: historial, actividad, hoja de ruta. |
| **Stat tile / KPI card** | Ficha de métrica | "el numerote grande del dashboard" | Una métrica por ficha, con su unidad, su periodo y su comparación. Un número sin contexto no informa nada. |
| **Sparkline** | Minigráfica de tendencia | "la rayita de tendencia junto al número" | Acompaña a una métrica cuando la dirección importa más que los valores exactos. |
| **Chart / data visualization** | Gráfica / visualización de datos | "la gráfica" | Elige por la pregunta, no por el gusto: comparar entre categorías es barras; evolución en el tiempo es línea; composición es apilado. Las gráficas de pastel con más de tres rebanadas no se leen. |
| **Badge** | Distintivo / insignia | "el globito rojo con el número" | Contador o estado pegado a un elemento. Con más de 99, se muestra "99+". |
| **Chip / tag** | Etiqueta / chip | "las etiquetitas de categoría" | Metadatos, filtros aplicados, categorías. Si se puede quitar, lleva su tache. |
| **Avatar** | Avatar / foto de perfil | "la fotito redonda" | Representa a una persona o a una organización. Siempre con alternativa cuando no hay imagen: iniciales, nunca un ícono genérico gris. |
| **Avatar group** | Grupo de avatares | "las fotitos encimadas" | Colaboradores o participantes. Muestra tres o cuatro y luego "+5". |
| **Divider / separator** | Separador | "la rayita que divide" | Separa grupos cuando el espacio no alcanza. Si el espacio alcanza, el espacio es mejor separador que la línea. |
| **Callout / admonition** | Recuadro destacado | "el recuadro de nota o de advertencia" | Nota, advertencia o peligro dentro de un texto largo. Máximo tres tipos; con seis colores distintos ya no destaca ninguno. |
| **Blockquote** | Cita destacada | "la cita con la rayita al lado" | Testimonios y citas textuales. En editorial suele ser el segundo nivel tipográfico más fuerte de la página. |
| **Code block** | Bloque de código | "el cuadro negro con el código" | Código de varias líneas, con botón de copiar y el lenguaje visible. Para código dentro de un párrafo, va en línea, no en bloque. |
| **Keyboard key (kbd)** | Tecla | "el cuadrito que muestra Cmd+K" | Mostrar atajos. Debe adaptarse al sistema operativo del usuario: Cmd en Mac, Ctrl en Windows. |
| **Rating** | Calificación | "las estrellitas" | Valoraciones. Muestra siempre cuántas opiniones hay detrás; 5 estrellas de una sola opinión no dice nada. |
| **Progress bar** | Barra de progreso | "la barrita que se va llenando" | Procesos con final conocido. Si no sabes cuánto falta, usa un indicador indeterminado y no mientas con un porcentaje inventado. |
| **Circular progress / ring** | Progreso circular | "la ruedita de porcentaje" | Poco espacio, o cuando el porcentaje es la información principal. |
| **Meter / gauge** | Medidor | "el velocímetro" | Un valor dentro de un rango con zonas buenas y malas: uso de disco, cupo de plan. |
| **Carousel / slider** | Carrusel | "las fotos que se van pasando de lado" | Contenido equivalente donde ninguno tiene prioridad. Ojo: casi todo el mundo ignora todo lo que no sea el primer elemento. Si algo importa, no lo escondas en el slide 3. Nunca lo pongas en automático. |
| **Marquee / ticker** | Marquesina | "el texto que corre de lado" | Logos de clientes o mensajes cortos repetidos. Tiene que pausarse con hover y respetar `prefers-reduced-motion`. |

---

## 5. Estados y retroalimentación

Esta categoría es donde más se nota que nadie usó el producto. El caso feliz siempre está maquetado; estos casi nunca.

| Inglés | Español | Cómo lo describe la gente | Cuándo usarlo |
|---|---|---|---|
| **Spinner / loader** | Indicador de carga | "la ruedita que da vueltas" | Esperas cortas y de duración desconocida. Por debajo de 300ms no muestres nada: el parpadeo se siente peor que la espera. |
| **Skeleton** | Esqueleto de carga | "los bloques grises mientras carga" | Esperas donde ya sabes la forma del contenido. Mejor que el spinner porque evita que la página salte cuando llega el contenido. |
| **Empty state** | Estado vacío | "la pantalla de 'todavía no hay nada'" | Toda lista lo necesita. Tiene tres partes: qué es esto, por qué está vacío, y el botón que lo llena. Un estado vacío que solo dice "sin resultados" es una oportunidad tirada. |
| **Error state** | Estado de error | "la pantalla de que algo salió mal" | Di qué falló, si es culpa del sistema o del usuario, y cuál es el siguiente paso. Un código de error sin acción es un callejón sin salida. |
| **Loading / pending button** | Botón en estado de carga | "el botón que se pone a cargar" | Toda acción que llama al servidor. Se deshabilita y muestra que está trabajando, para evitar el doble envío. |
| **Optimistic UI** | Actualización optimista | "cuando se ve como si ya se hubiera guardado" | Acciones que casi nunca fallan: dar like, marcar como leído. Muestra el resultado de inmediato y revierte si falla. |
| **Undo** | Deshacer | "el 'deshacer' que sale abajo" | Muchas veces es mejor que un diálogo de confirmación: no interrumpe y protege igual. Para lo irreversible, confirmación; para lo reversible, deshacer. |
| **Disabled state** | Estado deshabilitado | "el botón gris que no se puede picar" | Úsalo poco. Un botón deshabilitado sin explicación es un acertijo; casi siempre es mejor dejarlo activo y explicar qué falta al intentarlo. |
| **Focus state** | Estado de foco | "el borde que sale al moverte con el tabulador" | Obligatorio en todo lo interactivo. Si quitas el `outline`, pon algo visible en su lugar. Sin esto, el producto es inusable con teclado. |
| **Hover / active / selected** | Estados de puntero y selección | "cuando le pasas el mouse encima" | Hover no existe en pantallas táctiles: nada esencial puede depender de él. Selección y hover deben distinguirse entre sí. |

---

## 6. Estructura y disposición

| Inglés | Español | Cómo lo describe la gente | Cuándo usarlo |
|---|---|---|---|
| **Hero** | Sección de portada | "la parte de arriba con el título grande" | Primera pantalla. Una sola promesa y una sola acción principal. Centrado está bien si es una decisión; centrado por default es el tell más repetido de la web. |
| **Container** | Contenedor | "lo que hace que el texto no se vaya hasta la orilla" | Ancho máximo del contenido. En texto largo, entre 60 y 75 caracteres por línea; más ancho y la vista se pierde al saltar de renglón. |
| **Grid** | Retícula | "la cuadrícula de columnas" | La estructura invisible que hace que todo se alinee. Si la página se siente accidental, casi siempre falta retícula, no falta estilo. |
| **Bento grid** | Retícula tipo bento | "el mosaico de cuadros de distintos tamaños" | Mostrar varias funciones con jerarquía distinta en una sola pantalla. El tamaño de cada celda tiene que corresponder a su importancia real; si no, es decoración. |
| **Masonry** | Mosaico de alturas variables | "el acomodo tipo Pinterest" | Imágenes de proporciones distintas. Malo para contenido comparable, porque rompe el escaneo por filas. |
| **Split view** | Vista dividida | "la pantalla partida en dos" | Lista a un lado y detalle al otro. El patrón de correo y de cualquier bandeja de trabajo. |
| **Sticky header** | Encabezado fijo | "el menú que se queda pegado al hacer scroll" | Navegación siempre al alcance. En móvil ocupa un espacio caro: considera esconderlo al bajar y mostrarlo al subir. |
| **Sticky CTA bar** | Barra de acción fija | "el botón de comprar que siempre se ve" | Páginas largas de producto. Aparece cuando el botón original sale de pantalla, no desde el principio. |
| **Footer** | Pie de página | "lo de hasta abajo" | Navegación secundaria, legales, contacto. Es donde la gente busca lo que no encontró arriba. |
| **Section** | Sección | "cada bloque de la página" | Unidad de ritmo vertical. El espacio entre secciones sale de la escala del contrato, no de un número improvisado por sección. |
| **Aspect ratio box** | Caja de proporción fija | "para que la imagen no brinque al cargar" | Reservar el espacio de una imagen o video antes de que carguen. Evita el salto de contenido. |
| **Responsive breakpoint** | Punto de quiebre | "cuando cambia el diseño en el celular" | Cambia el layout donde el contenido se rompe, no en el ancho de un modelo de teléfono concreto. |

---

## 7. Patrones de interacción

| Inglés | Español | Cómo lo describe la gente | Cuándo usarlo |
|---|---|---|---|
| **Infinite scroll** | Desplazamiento infinito | "que se vayan cargando solas al bajar" | Contenido de exploración sin fin: redes, galerías. Mal para catálogos y resultados de búsqueda, porque impide volver a un punto y mata el pie de página. |
| **Pull to refresh** | Deslizar para actualizar | "jalar hacia abajo para que se actualice" | Móvil, listas que cambian seguido. Necesita también un botón visible de actualizar. |
| **Drag and drop** | Arrastrar y soltar | "mover las cosas con el mouse" | Reordenar y organizar. Obligatorio ofrecer una alternativa por teclado, o la mitad de tus usuarios no puede hacerlo. |
| **Swipe actions** | Acciones al deslizar | "cuando deslizas la fila y sale el botón de borrar" | Móvil. Acciones frecuentes en listas. Están escondidas: duplícalas en un menú visible. |
| **Filter bar** | Barra de filtros | "los filtros de arriba" | Muestra siempre qué filtros están aplicados como chips, y ofrece limpiar todo. Un filtro activo que no se ve es una llamada a soporte. |
| **Sort control** | Control de orden | "el 'ordenar por'" | Junto al filtro. El criterio activo tiene que estar visible sin abrir el menú. |
| **Micro-interaction** | Microinteracción | "el detallito que responde cuando le picas" | Confirmar que el sistema te escuchó. Menos de 200ms. Es donde vive la sensación de calidad, y también donde más fácil se exagera. |
| **Reveal on scroll** | Aparición al desplazar | "que las cosas aparezcan al ir bajando" | Con moderación y una sola vez. Contenido que aparece tarde es contenido que alguien no leyó. Respeta `prefers-reduced-motion`. |
| **Parallax** | Efecto parallax | "cuando el fondo se mueve más lento que el frente" | Portadas y narrativa visual. Caro en rendimiento y mareante para mucha gente. |
| **Scrollytelling** | Narrativa por desplazamiento | "la historia que se va contando al bajar" | Reportajes y demostraciones de producto. Exige que el contenido tenga sentido también sin el movimiento. |
| **Cookie banner** | Aviso de cookies | "el aviso de las cookies" | Donde la ley lo pida. Rechazar tiene que costar el mismo número de clics que aceptar. |
| **Notification center** | Centro de notificaciones | "la campanita" | Cuando hay eventos que el usuario debe poder revisar después. Necesita estado de leído y forma de marcar todo. |
| **Onboarding checklist** | Lista de primeros pasos | "la listita de tareas para configurar" | Productos con configuración inicial larga. Máximo cinco pasos y con progreso visible. |
| **Paywall** | Muro de pago | "la pantalla de que hay que pagar" | Di el precio antes de pedir la tarjeta y muestra qué se desbloquea exactamente. |

---

## 8. Estilos visuales nombrados

Pedir "un botón bonito" y pedir "un botón en neobrutalismo" producen resultados distintos, y esa diferencia es la clase completa en una línea. Cada estilo se reconoce por señales concretas, no por una vibra.

| Inglés | Español | Señales que lo componen | Cuándo tiene sentido |
|---|---|---|---|
| **Skeuomorphism** | Esqueuomorfismo | Texturas de materiales reales, sombras internas y externas, botones que parecen físicos | Cuando la metáfora física ayuda a entender: instrumentos musicales, mesas de mezcla. |
| **Flat design** | Diseño plano | Cero profundidad, color plano, íconos simples, bordes definidos | Interfaces de sistema y productos donde la claridad manda sobre la personalidad. Es la base de la mediana actual: sin más decisiones encima, se ve genérico. |
| **Neumorphism** | Neumorfismo | Fondo y elementos del mismo color, con sombra clara arriba y oscura abajo; parece relieve suave | Piezas decorativas. Tiene un problema estructural de contraste que lo hace mal candidato para producto real. |
| **Glassmorphism** | Glasmorfismo | Superficies translúcidas con desenfoque de fondo, borde claro de un píxel, capas | Superficies flotantes sobre contenido rico. Cuida el contraste del texto: sobre un fondo que cambia, no está garantizado. |
| **Liquid Glass** | Vidrio líquido | Refracción y deformación óptica del contenido de atrás, brillos en los bordes, respuesta al movimiento | Sistemas que lo soportan de forma nativa. Fuera de ahí es caro de imitar bien. |
| **Web brutalism** | Brutalismo web | HTML casi sin estilo, tipografía de sistema, links azules, cero decoración, estructura expuesta | Manifiestos, portafolios, proyectos que quieren declarar postura. Deliberadamente incómodo. |
| **Neobrutalism** | Neobrutalismo | Contornos negros gruesos, sombras duras desplazadas sin difuminar, bloques de color plano saturado, tipografía pesada | Marcas jóvenes que necesitan destacar. Envejece rápido y satura a los seis meses. |
| **Y2K** | Estilo Y2K | Cromados, degradados metálicos, burbujas, tipografía tecnológica de fin de los noventa | Nostalgia, moda, música. Muy específico de época. |
| **Frutiger Aero** | Frutiger Aero | Brillos, transparencias, verdes y azules, naturaleza y agua, cristal optimista de mediados de los 2000 | Nostalgia de esa época concreta. |
| **Swiss / International style** | Estilo suizo / internacional | Retícula rigurosa, tipografía sin serifas, mucho blanco, alineación estricta, casi ningún adorno | Base tipográfica sólida para cualquier producto serio. Es lo contrario a un capricho: es un sistema. |
| **Editorial** | Editorial | Jerarquía tipográfica de tres o más niveles, columnas, entradillas, cintillos, el espacio separa en vez de la caja | Contenido largo, medios, marca personal. |
| **Claymorphism** | Claymorfismo | Formas infladas y redondas, colores pastel, sombras suaves, apariencia de plastilina | Productos amables para público no técnico. Se vuelve infantil con facilidad. |
| **Minimalism** | Minimalismo | Paleta muy corta, una familia tipográfica, mucho aire, cero elementos que no informen | Cuando el contenido es fuerte. Sin contenido fuerte, minimalismo es solo una página vacía. |
| **Maximalism** | Maximalismo | Muchos colores, capas, patrones, tipografías mezcladas con intención | Marcas culturales y campañas. Exige más disciplina que el minimalismo, no menos. |
| **Retro terminal** | Terminal retro | Monoespaciada, fondo oscuro, fósforo verde o ámbar, cursor parpadeante, ASCII | Herramientas para gente técnica. Cuidado con la legibilidad de textos largos en monoespaciada. |
| **Dark mode** | Modo oscuro | No es un estilo, es un **modo**. Exige su propia escala de superficies y su propio contraste | Productos de uso nocturno o prolongado. Nunca es invertir los colores: los mismos hex no funcionan en los dos modos. |

---

## Cuando no encuentres el término

1. Describe el patrón con precisión: qué lo dispara, si bloquea, dónde vive, qué contiene.
2. Propón el término más cercano y **márcalo como aproximación**. No inventes un nombre que suene técnico.
3. Pregunta por la plataforma: puede que exista con otro nombre en iOS, en Android o en macOS.
4. Agrega la entrada nueva a este archivo. El glosario es del proyecto y crece con él.
