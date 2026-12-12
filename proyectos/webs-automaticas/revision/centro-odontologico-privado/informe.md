# Centro Odontológico Privado: revisión de arte (v3)

**Veredicto: MEJOR** que la web actual · actual **40** → v1 **61** → v2 **77** → v3 **80** / 100 · **LISTA PARA MANDAR**

Contra la v2: **+3 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v3, `v2_informe.md` y la web actual. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v2 | v3 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 5 | 13 | 13 |
| Imágenes y fotografía | 15 | 6 | 12 | 13 |
| Toque humano | 10 | 4 | 7 | 8 |
| Movimiento y transiciones | 10 | 2 | 7 | 6 |
| Jerarquía y CTA | 10 | 4 | 8 | 8 |
| Tipografía y espaciado | 10 | 4 | 8 | 7 |
| Color y marca | 10 | 5 | 7 | 7 |
| Confianza y verdad | 10 | 6 | 7 | 9 |
| Gráficos e íconos | 5 | 2 | 4 | 4 |
| Técnica | 5 | 2 | 4 | 5 |
| **Total** | **100** | **40** | **77** | **80** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Lo que pedía la v3, verificado

- **Escenas fijadas fuera (zoom y steps):** OK: la familia es una banda estática con rótulo de IA; los pasos son lista numerada con línea. La frase que se ilumina queda, sin fijar.
- **Logo real + aviso de vista previa:** OK: logo COP con la manzana en el encabezado fijo; aviso arriba, claro y sin tapar el H1.
- **Historia 1991, equipo con matrícula, galería real, 19 prepagas visibles:** OK: bloque "1991" con dirección (Tuber y Gregoret), 25 profesionales con matrícula, 4 fotos reales (salas de espera, consultorio, ortodoncia) con pie, prepagas en grilla con buscador, siempre visibles.
- **Rótulo de IA en cada foto generada:** OK: portada, familia y foto de implantes rotuladas. Las fotos reales dicen "Fotos de su sitio actual".
- **Botón flotante oculto en portada + favicon:** OK: en el cuadro 0 s no está .flota; consola sin errores (el 404 del favicon desapareció).

## Razones con más peso
1. Ahora es SU sitio: logo real, historia desde 1991, 25 profesionales con matrícula, galería con fotos reales de la clínica y las 19 prepagas siempre a la vista. Confianza pasa de 7 a 9
2. Se resolvieron los cinco arreglos de la v2 (rótulo de la familia, zoom vacío, cortina, .flota sobre la portada, favicon) y la técnica queda limpia: 0 errores, LCP 88 ms, CLS 0
3. Llega justo a 80: el revelado de la foto de especialidades todavía muestra una caja gris vacía al scrollear, el bloque de prepagas se pega a 'Nuestra clínica' sin aire y la lista de 25 nombres en celular son dos pantallas de texto

## Arreglos priorizados
1. Revelado de la foto de servicios (css/wow.css, [data-wow="curtain"] dentro de .servicios .foto): arranca en clip-path inset(0 0 100% 0), la imagen tiene loading="lazy" y se dispara recién con rootMargin -12%; en las capturas de celular y escritorio queda una caja lisa con solo el rótulo. Sacar loading="lazy" de esa imagen, arrancar en inset(0 0 55% 0) (o poner la foto al 15 % de opacidad de base) y disparar antes con rootMargin "0px 0px 15% 0px" en seen() de js/wow.js. Es un revelado suave, no una escena fijada.
2. Aire entre secciones: 'Consultá por otras prepagas u obras sociales.' queda pegado al título 'Nuestra clínica' (celular y escritorio). Darle padding-top (el mismo de las demás secciones, ~72 px) a la sección de la galería.
3. Equipo en celular: 25 nombres en una columna son casi dos pantallas. Mostrar los 8 primeros y un botón 'Ver los 25 profesionales' (details/summary), o dos columnas compactas; en escritorio dejarlo como está.
4. 'Fotos de su sitio actual' quedó debajo de la galería y arriba del título del equipo, como si fuera un antetítulo de 'Nuestro equipo'. Pasarlo como pie de la galería (debajo de las fotos, alineado y en gris) o sacarlo, ya que cada foto tiene su pie.
5. Color: el verde manzana del logo no aparece en ningún otro lado. Usarlo en un detalle (números del 'Por qué nos eligen' o el subrayado de 1991) para que la paleta salga del logo y no de la plantilla.

## Notas
- Sin escenas fijadas al scroll ni imágenes que cambian al scrollear: no se proponen.
- Técnica v3: 88 ms de LCP y CLS 0 en localhost, sin errores de consola, sin desborde. Botones chicos: solo los chips del formulario (INPUT).
- Antes de mandar: confirmar con el negocio que está bien mostrar nombres y matrículas (están en su sitio público, pero conviene avisarlo en el mensaje).
- No hace falta generar imágenes nuevas en esta vuelta.
