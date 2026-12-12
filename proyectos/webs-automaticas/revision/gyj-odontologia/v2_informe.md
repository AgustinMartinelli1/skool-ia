# GyJ Odontología: revisión de arte (v2)

**Veredicto: MEJOR** que la web actual · actual **38** → v1 **60** → v2 **75** / 100 · **CON ARREGLOS**

Contra nuestra v1: **+15 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v2, `v1_movil.jpg`, `v1_informe.md` y `anterior_movil.jpg` / `anterior_metricas.json`. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v1 | v2 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 4 | 12 | 13 |
| Imágenes y fotografía | 15 | 5 | 4 | 12 |
| Toque humano | 10 | 4 | 4 | 7 |
| Movimiento y transiciones | 10 | 2 | 4 | 6 |
| Jerarquía y CTA | 10 | 3 | 8 | 8 |
| Tipografía y espaciado | 10 | 4 | 8 | 8 |
| Color y marca | 10 | 5 | 7 | 7 |
| Confianza y verdad | 10 | 6 | 7 | 7 |
| Gráficos e íconos | 5 | 2 | 3 | 3 |
| Técnica | 5 | 3 | 3 | 4 |
| **Total** | **100** | **38** | **60** | **75** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Razones con más peso
1. La web actual queda tapada por un popup de WhatsApp de media pantalla en cada scroll; la v2 tiene un solo protagonista ('Pedí tu turno' por WhatsApp) y fotos con personas reales del rubro
2. Las fotos son de lo mejor de las seis: consultorio con pared coral y plantas (se siente de barrio, no de cadena), odontóloga enseñando a cepillarse a una nena con su mamá: es exactamente 'atendemos a todas las edades'
3. Lo que la frena: los steps en celular dejan huecos grandes y repiten la foto de la portada, y sigue sin reseñas

## Por qué subió desde la v1
Imágenes es el eje que más se mueve: la v1 no tenía fotos (máximo 4 por regla) y la v2 tiene tres fotos del rubro con personas. También suben toque humano y movimiento (frase que se ilumina, steps, cortina). Confianza no sube tanto: la tercera foto no tiene rótulo de IA.

## Defectos de IA en las fotos
Revisé manos y dientes: la mano con guante que sostiene el cepillo y el modelo de dentadura está bien; el modelo dental es correcto. Sin textos rotos. Los dibujitos de dientes de la pared de fondo están borrosos y pasan.

## Arreglos priorizados
1. Rotular la tercera foto (img/ambiente.jpg, la de la escena steps, la recepción): hoy es la única sin "Imagen ilustrativa generada con IA". Agregar <span class="credito"> dentro de [data-wow="steps"] .wow-media.
2. Steps en celular (section.visita-steps, [data-wow="steps"] con @media max-width:760px): la foto fija de 46vh + pasos de 60vh dejan pantallas casi vacías y el paso 2 queda en gris al 35 %; en celular usar la lista simple de 3 pasos (como la v1) o bajar [data-step] a min-height:auto
3. No repetir img/portada.jpg en .wow-media de los steps: es la misma foto del arco de la portada; usar contenido o ambiente, o una cuarta foto
4. Sumar 2 o 3 reseñas reales de Google en #opiniones (hoy no hay ninguna) y sacar el círculo coral decorativo de .portada .arco si no aporta (es el adorno más 'plantilla' de la página)
5. .flota de WhatsApp pisa 'integral' en la bajada de la portada: padding-right en .portada p o mostrarla después de la portada; agregar favicon para el 404

## Notas
Verde oscuro + coral: cálido y distinto a las otras odontologías.
- Técnica v2: LCP 56–104 ms y CLS 0 medidos en localhost (en Netlify va a subir algo); el único error de consola es el 404 del favicon. Peso entre 500 y 800 KB por las fotos: sigue bien.
- La v2 se capturó en localhost: el sello 'Powered by Netlify' que tapaba .flota en la v1 no aparece, pero no está resuelto en sitios/netlify.toml. Hay que verificarlo después de subir.
