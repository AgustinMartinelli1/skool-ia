# GyJ Odontología: revisión de arte (v3)

**Veredicto: MEJOR** que la web actual · actual **38** → v1 **60** → v2 **75** → v3 **77** / 100 · **CON ARREGLOS**

Contra la v2: **+2 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v3, `v2_informe.md` y la web actual. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v2 | v3 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 4 | 13 | 13 |
| Imágenes y fotografía | 15 | 5 | 12 | 11 |
| Toque humano | 10 | 4 | 7 | 7 |
| Movimiento y transiciones | 10 | 2 | 6 | 6 |
| Jerarquía y CTA | 10 | 3 | 8 | 8 |
| Tipografía y espaciado | 10 | 4 | 8 | 8 |
| Color y marca | 10 | 5 | 7 | 6 |
| Confianza y verdad | 10 | 6 | 7 | 9 |
| Gráficos e íconos | 5 | 2 | 3 | 4 |
| Técnica | 5 | 3 | 4 | 5 |
| **Total** | **100** | **38** | **75** | **77** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Lo que pedía la v3, verificado

- **Escenas fijadas fuera:** OK: los pasos son una lista con línea; la recepción es una foto suelta rotulada. Ya no se repite la foto de portada.
- **Logo real + aviso:** A medias: el logo redondo azul a 46 px no se lee ("GyJ" ilegible) y es azul en una página verde.
- **64 obras sociales siempre visibles con buscador:** OK: título "(64)", buscador y lista completa en dos columnas; cierra con "También atendemos de manera particular".
- **Rótulo de IA:** OK en las tres fotos.
- **Flotante oculto en portada + favicon:** OK: sin .flota en el cuadro inicial y consola sin errores.

## Razones con más peso
1. Mejor que la v2 en confianza: las 64 obras sociales reales con buscador son exactamente lo que busca el paciente de GyJ, y el aviso de vista previa más el logo dejan claro de quién es
2. Se arreglaron la foto repetida, los steps vacíos, el rótulo de la recepción, el favicon y el flotante sobre la portada
3. No llega a 80: la foto de servicios aparece como caja gris vacía (con el rótulo de IA flotando), el logo es ilegible y no combina, y sigue sin reseñas

## Arreglos priorizados
1. Revelado de la foto de servicios (css/wow.css, [data-wow="curtain"] dentro de .servicios .foto): arranca en clip-path inset(0 0 100% 0), la imagen tiene loading="lazy" y se dispara recién con rootMargin -12%; en las capturas de celular y escritorio queda una caja lisa con solo el rótulo. Sacar loading="lazy" de esa imagen, arrancar en inset(0 0 55% 0) (o poner la foto al 15 % de opacidad de base) y disparar antes con rootMargin "0px 0px 15% 0px" en seen() de js/wow.js. Es un revelado suave, no una escena fijada.
2. Logo (img.logo, height=46): el círculo azul no se lee a ese tamaño. Subirlo a 56–60 px y sumar al lado el texto 'GyJ Odontología' en la tipografía de la página, como hace COP; o pedirle al negocio el logo en versión horizontal.
3. Color de marca: el logo es azul y la página verde. Probar el azul del logo como color de acento (números de pasos, íconos de servicios) o pasar el verde a un azul petróleo; hoy parecen dos marcas distintas.
4. Sumar 2 o 3 reseñas reales de Google en una sección 'Lo que dicen nuestros pacientes' antes de 'Pedí tu turno' (COP, Sunset y 1 Auto Center ya las tienen; acá falta).
5. Lista de obras sociales en celular: son unas tres pantallas. Dejarla visible como pidió el usuario, pero fijar el buscador arriba de la lista mientras se scrollea dentro de la sección (position:sticky en el input) para que no haya que volver a subir.

## Notas
- Sin escenas fijadas al scroll ni imágenes que cambian al scrollear: no se proponen.
- Técnica v3: 108 ms de LCP y CLS 0 en localhost, sin errores de consola, sin desborde. Botones chicos: solo los chips del formulario (INPUT).
- El círculo coral detrás de la foto de portada sigue siendo el adorno más 'plantilla' de la página; no es grave.
- No hace falta generar imágenes nuevas en esta vuelta.
