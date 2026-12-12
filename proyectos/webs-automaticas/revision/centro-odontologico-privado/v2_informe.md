# Centro Odontológico Privado: revisión de arte (v2)

**Veredicto: MEJOR** que la web actual · actual **40** → v1 **61** → v2 **77** / 100 · **CON ARREGLOS**

Contra nuestra v1: **+16 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v2, `v1_movil.jpg`, `v1_informe.md` y `anterior_movil.jpg` / `anterior_metricas.json`. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v1 | v2 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 5 | 12 | 13 |
| Imágenes y fotografía | 15 | 6 | 4 | 12 |
| Toque humano | 10 | 4 | 5 | 7 |
| Movimiento y transiciones | 10 | 2 | 4 | 7 |
| Jerarquía y CTA | 10 | 4 | 7 | 8 |
| Tipografía y espaciado | 10 | 4 | 8 | 8 |
| Color y marca | 10 | 5 | 7 | 7 |
| Confianza y verdad | 10 | 6 | 8 | 7 |
| Gráficos e íconos | 5 | 2 | 3 | 4 |
| Técnica | 5 | 2 | 3 | 4 |
| **Total** | **100** | **40** | **61** | **77** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Razones con más peso
1. Las fotos cambian la página: la portada (odontóloga conversando con un paciente) dice 'consultorio cálido' en un segundo; la v1 eran SVG genéricos y la web actual, fotos de banco con texto encimado y sin H1
2. Escena firma real: la frase 'Implantes, ortodoncia…' se ilumina palabra por palabra y abre a un zoom con la familia de tres generaciones; buena idea, pero en el celular hay un tramo de pantalla azul vacía antes de que aparezca la foto
3. Lo que la frena en 77: la foto de la escena no dice que es IA, la cortina deja una caja gris vacía en la captura de página completa y el botón flotante tapa texto

## Por qué subió desde la v1
Imágenes es el eje que más se mueve: la v1 no tenía fotos (máximo 4 por regla) y la v2 tiene tres fotos del rubro con personas. También suben toque humano y movimiento (frase que se ilumina, zoom, cortina). Confianza no sube tanto: la tercera foto no tiene rótulo de IA.

## Defectos de IA en las fotos
Sin defectos visibles: manos de la odontóloga bien formadas (cinco dedos, gesto natural), dientes parejos sin exagerar, sin textos. La familia con camisetas de Argentina es un toque local que suma, aunque roza el cliché.

## Arreglos priorizados
1. Rotular la tercera foto (img/ambiente.jpg, la de la escena zoom, la familia): hoy es la única sin "Imagen ilustrativa generada con IA". Agregar <span class="credito"> dentro de .escena-zoom .wow-stage.
2. Zoom en celular (css/wow.css, [data-wow="zoom"] dentro de @media (max-width:700px)): arranca con inset 26% y deja la .wow-stage azul vacía; bajar el inset inicial a ~12% o darle a .wow-stage la misma foto borrosa de fondo para que nunca se vea un bloque liso
3. Cortina ([data-wow="curtain"] en .foto): el marco queda gris con el rótulo flotando hasta que entra en pantalla; poner la foto con opacidad 0,15 de base o empezar en inset(0 0 60% 0) para que no parezca una imagen rota
4. .flota (botón de llamada) pisa la bajada de la portada y el título 'Todas las especialidades': dejar padding-right:72px en .portada p y en los títulos de lista, o mostrar .flota recién después de pasar la portada
5. Favicon: el único error de consola es un 404 de /favicon.ico; sumar <link rel="icon" href="data:,"> (o el logo) en el <head>. Al subir a Netlify, confirmar que no volvió el sello 'Powered by Netlify' sobre .flota

## Notas
Uso de color: azul petróleo + verde agua, sobrio y de salud. Tipografía Fraunces + sans, buena escala.
- Técnica v2: LCP 56–104 ms y CLS 0 medidos en localhost (en Netlify va a subir algo); el único error de consola es el 404 del favicon. Peso entre 500 y 800 KB por las fotos: sigue bien.
- La v2 se capturó en localhost: el sello 'Powered by Netlify' que tapaba .flota en la v1 no aparece, pero no está resuelto en sitios/netlify.toml. Hay que verificarlo después de subir.
