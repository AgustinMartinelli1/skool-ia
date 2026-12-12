# Holiday Bakery: revisión de arte (v2)

**Veredicto: MEJOR** que la v1 (la web actual no se pudo capturar) · actual **sin capturas** → v1 **53** → v2 **77** / 100 · **CON ARREGLOS**

Contra nuestra v1: **+24 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v2, `v1_movil.jpg`, `v1_informe.md` y nada de la web actual (bloquea navegadores automáticos). No volví a capturar.

## Planilla

| Eje | Máx | Actual | v1 | v2 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | – | 11 | 13 |
| Imágenes y fotografía | 15 | – | 2 | 13 |
| Toque humano | 10 | – | 4 | 6 |
| Movimiento y transiciones | 10 | – | 4 | 6 |
| Jerarquía y CTA | 10 | – | 7 | 8 |
| Tipografía y espaciado | 10 | – | 8 | 8 |
| Color y marca | 10 | – | 7 | 8 |
| Confianza y verdad | 10 | – | 4 | 7 |
| Gráficos e íconos | 5 | – | 3 | 4 |
| Técnica | 5 | – | 3 | 4 |
| **Total** | **100** | **–** | **53** | **77** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Razones con más peso
1. El salto más grande de las seis (+24): la v1 tenía un pan en SVG que parecía un fantasma; ahora la portada es una bandeja de pastelitos de guayaba y queso que da hambre, y hay fotos de la bandeja de catering en una oficina y del panadero sacando pan cubano
2. Se corrigió la contradicción de la v1 (sello 1975 contra 'desde 1999'): ahora todo dice 1999
3. La frenan los steps en celular (huecos y foto repetida), el texto de plantilla 'Así es tu primera visita' en una panadería y la falta de reseñas

## Por qué subió desde la v1
Imágenes es el eje que más se mueve: la v1 no tenía fotos (máximo 4 por regla) y la v2 tiene tres fotos del rubro con personas. También suben toque humano y movimiento (frase que se ilumina, steps, cortina). Confianza no sube tanto: la tercera foto no tiene rótulo de IA.

## Defectos de IA en las fotos
Pastelitos con hojaldre y relleno creíbles; la bandeja de catering tiene manos agarrando comida bien formadas; el panadero tiene la mano con el repasador bien resuelta. Sin textos.

## Arreglos priorizados
1. Cambiar el título de section.visita 'Así es tu primera visita' por 'Cómo pedir tu bandeja' (en una panadería nadie hace 'primera visita'; se nota la plantilla)
2. Rotular la tercera foto (img/ambiente.jpg, la de la escena steps, el panadero): hoy es la única sin "Imagen ilustrativa generada con IA". Agregar <span class="credito"> dentro de [data-wow="steps"] .wow-media.
3. Steps en celular: la foto fija repite la portada (pastelitos) y deja pantallas casi vacías; en celular mostrar los 3 pasos en lista o bajar el min-height de [data-step]; usar la foto del panadero en el paso 3
4. Sumar 2 reseñas reales de Google y, si el cliente responde, reemplazar las fotos IA por fotos de sus productos (en panadería la foto real vende más que cualquier ilustrativa)
5. Ordenar el horario del bloque de pedido (hoy es una línea corrida de dos locales y dos horarios) en una lista por local; .flota tapa 'cariño' en la bajada; favicon 404

## Notas
Web actual sin capturas: el sitio del negocio bloquea navegadores automáticos, así que el veredicto se compara contra la v1.
- Técnica v2: LCP 56–104 ms y CLS 0 medidos en localhost (en Netlify va a subir algo); el único error de consola es el 404 del favicon. Peso entre 500 y 800 KB por las fotos: sigue bien.
- La v2 se capturó en localhost: el sello 'Powered by Netlify' que tapaba .flota en la v1 no aparece, pero no está resuelto en sitios/netlify.toml. Hay que verificarlo después de subir.
