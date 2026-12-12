# Ortodoncia Rosario: revisión de arte

**Veredicto: MEJOR** · anterior **4,6** → nueva **6,6**

## Puntajes (1 a 10)
| Eje | Anterior | Nueva |
|---|---|---|
| Claridad (5 s) | 5 | 8 |
| Jerarquía y CTA | 3 | 7 |
| Tipografía y espaciado | 4 | 8 |
| Color y marca | 5 | 7 |
| Imágenes | 6 | 5 |
| Movimiento | 5 | 6 |
| Confianza y verdad | 4 | 6 |
| Técnica | 3 | 7 |
| "Se nota la IA" (10 = no se nota) | 6 | 5 |
| **Promedio** | **4,6** | **6,6** |

## Razones con más peso
1. **La anterior no tiene botón principal:** hay un slider con "CAMBIA TU SONRISA" y nada para hacer. El WhatsApp flotante pisa el texto, no hay H1 y el copyright es de 2021. La nueva pone "Pedí tu turno" en la cabecera y "Escribinos por WhatsApp" en la portada.
2. **Técnica:** la anterior tiene 3 errores de consola (contenido mixto http, Flickity roto, un 404), LCP de 2,4 s y 1,5 MB. La nueva no tiene errores, carga en 0,65 s y pesa 121 KB.
3. **Verdad:** la anterior muestra contadores ("122.980 pacientes", "103 especialistas") que cambian mientras se ven y no se pueden verificar. La nueva no inventa cifras: el sello dice "Sáb, también atendemos de 8 a 13 h", que es un dato real y útil.

## Imágenes (SVG en vez de fotos)
La foto de banco de la sonrisa de la anterior es el único punto donde le gana a la nueva. La nueva usa una foto CC0 de un aparato removible sobre un modelo de yeso (con crédito). Es pertinente, pero clínica y poco amable: no da ganas. Para ortodoncia lo que vende es una sonrisa. Opción sin inventar: pedirle al cliente un antes y después de un paciente con permiso. Si se usa IA, que sea una foto ilustrativa genérica de una sonrisa con brackets, con el rótulo de foto ilustrativa. Prompt sugerido para Higgsfield (Seedream 5.5): "close-up natural smile of a young adult with clear ceramic braces, soft daylight, neutral background, editorial dental photography, no text". **Antes de generar hay que cotizar y pedir aprobación del gasto.**

## Arreglos priorizados
1. **El sello "Powered by Netlify" tapa el botón "Escribinos por WhatsApp"** de la portada (en `.portada .acciones`) y también `.flota`. Hay que desactivarlo en Netlify o subir `.flota` y darle aire abajo a la portada.
2. **Revisar el teléfono `11 5199-3558`:** tiene característica de Buenos Aires y el negocio está en Rosario. Hay que confirmar que es el WhatsApp actual antes de mandar, porque si está mal el formulario entero no sirve.
3. **Cambiar la foto del aparato sobre yeso** (`.servicios .foto`) por una sonrisa con brackets, real del cliente o ilustrativa con su rótulo.
4. **Agregar reseñas reales de Google:** `opiniones` está vacío.
5. **La portada centrada ("ventana")** con el diente queda bien. Igual habría que bajar el tamaño de la ilustración en el celular para que el botón principal entre en la primera pantalla.
