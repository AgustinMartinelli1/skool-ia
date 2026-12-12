# Ortodoncia Rosario: revisión de arte (v2)

**Veredicto: MEJOR** que la web actual · actual **36** → v1 **58** → v2 **70** / 100 · **CON ARREGLOS**

Contra nuestra v1: **+12 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v2, `v1_movil.jpg`, `v1_informe.md` y `anterior_movil.jpg` / `anterior_metricas.json`. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v1 | v2 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 4 | 12 | 13 |
| Imágenes y fotografía | 15 | 6 | 3 | 9 |
| Toque humano | 10 | 3 | 4 | 6 |
| Movimiento y transiciones | 10 | 3 | 4 | 6 |
| Jerarquía y CTA | 10 | 3 | 8 | 8 |
| Tipografía y espaciado | 10 | 4 | 8 | 8 |
| Color y marca | 10 | 4 | 7 | 7 |
| Confianza y verdad | 10 | 4 | 6 | 5 |
| Gráficos e íconos | 5 | 3 | 3 | 4 |
| Técnica | 5 | 2 | 3 | 4 |
| **Total** | **100** | **36** | **58** | **70** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Razones con más peso
1. La portada pegó: adolescente sonriendo con brackets, foto cálida y nítida; dice 'ortodoncia' sin leer nada. La web actual no tiene H1 ni botón y muestra contadores que se contradicen (122.980 y 143.000 pacientes)
2. La escena firma elige mal la foto: el zoom muestra una peatonal con una torre gótica y una catedral que no existen en Rosario. Es un lugar inventado, sin relación con la ortodoncia, y quien es de Rosario lo nota
3. Queda en el límite (70) por esa foto, el WhatsApp con característica 11 sin confirmar y la tercera foto sin rótulo de IA

## Por qué subió desde la v1
Imágenes es el eje que más se mueve: la v1 no tenía fotos (máximo 4 por regla) y la v2 tiene tres fotos del rubro con personas. También suben toque humano y movimiento (frase que se ilumina, zoom, cortina). Confianza no sube tanto: la tercera foto no tiene rótulo de IA.

## Defectos de IA en las fotos
Portada: piel, ojos y brackets bien resueltos. Escena de la peatonal: la bandera está bien, pero la arquitectura es inventada y la multitud de fondo tiene caras empastadas que de cerca se notan.

## Arreglos priorizados
1. Cambiar img/ambiente.jpg de la .escena-zoom: sacar la peatonal inventada y poner una escena del consultorio (ortodoncista ajustando brackets a un chico, con la mamá al lado). Prompt propuesto y cotizado abajo
2. Rotular la tercera foto (img/ambiente.jpg, la de la escena zoom): hoy es la única sin "Imagen ilustrativa generada con IA". Agregar <span class="credito"> dentro de .escena-zoom .wow-stage.
3. Confirmar con el negocio el WhatsApp 11 5199-3558 (característica de Buenos Aires para un consultorio de Rosario) antes de mandar; está en .flota, en el botón de la portada y en el formulario
4. La tarjeta 'Sáb' (.portada .google) tapa la boca y los brackets, que son justo el producto: moverla al borde inferior izquierdo, fuera de la cara
5. Zoom en celular con tramo azul vacío y cortina gris (mismos arreglos de css/wow.css que en el resto); .flota pisa 'turno' en la bajada; favicon 404

## Notas
Azul marino + amarillo: firme, se diferencia de las otras dos odontologías.
- Técnica v2: LCP 56–104 ms y CLS 0 medidos en localhost (en Netlify va a subir algo); el único error de consola es el 404 del favicon. Peso entre 500 y 800 KB por las fotos: sigue bien.
- La v2 se capturó en localhost: el sello 'Powered by Netlify' que tapaba .flota en la v1 no aparece, pero no está resuelto en sitios/netlify.toml. Hay que verificarlo después de subir.

## Imagen con Higgsfield (propuesta, NO generada)
Reemplazo de `img/ambiente.jpg` (escena zoom):
- Modelo: Seedream 5.5 (`seedream_5_5`), 9:16, 1 imagen.
- Prompt: *Bright modern orthodontic clinic, orthodontist in navy scrubs adjusting a teenager's braces in the chair, mother sitting beside smiling, soft morning light, realistic documentary photo, natural skin texture, no text*
- Costo cotizado: **1,5 créditos** (quote_ref `quote:liojYbjbKESjNGKzC3c3ig`). No se genera hasta que lo apruebes.

