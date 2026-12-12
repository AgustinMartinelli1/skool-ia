# GyJ Odontología: revisión de arte

**Veredicto: MEJOR** · anterior **4,7** → nueva **6,8**

## Puntajes (1 a 10)
| Eje | Anterior | Nueva |
|---|---|---|
| Claridad (5 s) | 4 | 8 |
| Jerarquía y CTA | 5 | 8 |
| Tipografía y espaciado | 4 | 8 |
| Color y marca | 5 | 8 |
| Imágenes | 4 | 4 |
| Movimiento | 3 | 6 |
| Confianza y verdad | 7 | 7 |
| Técnica | 4 | 7 |
| "Se nota la IA" (10 = no se nota) | 6 | 5 |
| **Promedio** | **4,7** | **6,8** |

## Razones con más peso
1. **La anterior queda tapada por un popup de WhatsApp (EguBox)** que ocupa media pantalla en todas las capturas del celular. Además tiene texto justificado con huecos, y la lista de obras sociales es un paredón de 60 renglones.
2. **La nueva tiene un solo protagonista:** "Pedí tu turno" con el ícono de WhatsApp en la cabecera, más un formulario corto que arma el mensaje (tratamiento, obra social, horario). Las obras sociales quedan resumidas en chips.
3. **Técnica:** pasa de CLS 0,219, 619 KB y 81 pedidos a CLS 0, 67 KB y 3 pedidos.

## Imágenes (SVG en vez de fotos)
No tiene ninguna foto, y **el mismo diente se usa dos veces**: en la portada y en `.servicios .foto`. Eso delata que es una plantilla. La paleta verde con coral es linda y propia. Aun así, un consultorio sin una sola cara ni un solo sillón se siente vacío, y es la muestra menos "real" de las tres de Rosario. Con una foto del frente del local de Dorrego 57 o del equipo subiría a 7. No propongo generar con IA: fotos falsas de un consultorio real serían inventar.

## Arreglos priorizados
1. **El sello "Powered by Netlify" tapa `.flota`** (el WhatsApp verde) y pisa la bajada de la portada. Lo inyecta Netlify: hay que desactivarlo en el sitio o subir `.flota` a `bottom: 84px`.
2. **La ilustración de `.servicios .foto` repite la de la portada.** Hay que cambiarla por otra composición (por ejemplo un cepillo o un espejo dental) o sacar la figura y dejar la lista sola.
3. **Agregar reseñas:** `opiniones` está vacío. Hay que traer 2 o 3 reseñas reales de Google Maps con nombre e inicial. Sin eso la confianza queda en 7.
4. **Bajada de la portada:** "Atendemos de manera particular y por más de sesenta obras sociales, en Dorrego 57" es larga para el celular. Hay que cortarla en dos oraciones.
5. **Entrada de la portada:** solo se mueve la tarjeta "+60". Hay que darle una entrada suave al titular.
