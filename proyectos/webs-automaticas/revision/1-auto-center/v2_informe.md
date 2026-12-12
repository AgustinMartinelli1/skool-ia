# 1 Auto Center: revisión de arte (v2)

**Veredicto: MEJOR** que la web actual · actual **51** → v1 **60** → v2 **74** / 100 · **CON ARREGLOS**

Contra nuestra v1: **+14 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v2, `v1_movil.jpg`, `v1_informe.md` y `anterior_movil.jpg` / `anterior_metricas.json`. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v1 | v2 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 8 | 12 | 13 |
| Imágenes y fotografía | 15 | 6 | 3 | 12 |
| Toque humano | 10 | 6 | 6 | 7 |
| Movimiento y transiciones | 10 | 2 | 4 | 6 |
| Jerarquía y CTA | 10 | 5 | 8 | 8 |
| Tipografía y espaciado | 10 | 4 | 8 | 8 |
| Color y marca | 10 | 5 | 6 | 6 |
| Confianza y verdad | 10 | 9 | 7 | 6 |
| Gráficos e íconos | 5 | 3 | 3 | 4 |
| Técnica | 5 | 3 | 3 | 4 |
| **Total** | **100** | **51** | **60** | **74** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Razones con más peso
1. La web actual tiene contenido real (reseñas, garantía 36/36, ASE) pero en el celular la tapan cuatro flotantes ('Need help?', 'Text us', idioma, accesibilidad) y tiene 65 botones chicos; la v2 dice 'No surprises on the bill' con un mecánico explicando el presupuesto: promesa y prueba en la misma pantalla
2. Fotos del rubro bien elegidas: disco y caliper de freno con guantes y el taller con dos autos en elevador y palmeras de Miami
3. La frenan el rótulo de IA en castellano en una página en inglés, los steps en celular con huecos y un texto cortado por .flota

## Por qué subió desde la v1
Imágenes es el eje que más se mueve: la v1 no tenía fotos (máximo 4 por regla) y la v2 tiene tres fotos del rubro con personas. También suben toque humano y movimiento (frase que se ilumina, steps, cortina). Confianza no sube tanto: la tercera foto no tiene rótulo de IA.

## Defectos de IA en las fotos
Mecánico con tablet: manos y reloj bien. Freno: geometría del disco y del caliper creíble, guantes sin dedos raros. Taller sin carteles con letras inventadas.

## Arreglos priorizados
1. Rótulo de las fotos en inglés ('Illustrative AI-generated image') en .credito y figcaption: hoy dice 'Imagen ilustrativa generada con IA' en un sitio en inglés (generar.py, según idioma)
2. Rotular la tercera foto (img/ambiente.jpg, la de la escena steps, el taller): hoy es la única sin "Imagen ilustrativa generada con IA". Agregar <span class="credito"> dentro de [data-wow="steps"] .wow-media.
3. Steps en celular (section.visita-steps): pantallas vacías y foto de portada repetida en el paso 1; en celular usar lista o reducir [data-step] y no reusar img/portada.jpg
4. .flota tapa 'Monday to F…' en 'Two locations' y el borde del botón de portada: padding-right en el texto o mostrar .flota después de la portada
5. Color: el amarillo del logo solo aparece en una mancha detrás de la foto; usarlo en el sello 264+ o en los números de los pasos para que se sienta la marca. Favicon 404

## Notas
'264+ Google reviews' sale de negocios/1-auto-center.json; conviene confirmar el número el día que se manda.
- Técnica v2: LCP 56–104 ms y CLS 0 medidos en localhost (en Netlify va a subir algo); el único error de consola es el 404 del favicon. Peso entre 500 y 800 KB por las fotos: sigue bien.
- La v2 se capturó en localhost: el sello 'Powered by Netlify' que tapaba .flota en la v1 no aparece, pero no está resuelto en sitios/netlify.toml. Hay que verificarlo después de subir.
