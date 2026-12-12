# Holiday Bakery: revisión de arte

**Veredicto: NO TODAVÍA** · anterior **sin capturas** → nueva **6,0**

La web actual (holidaybakerymiami.com) bloquea navegadores automáticos, así que no hay capturas de la anterior. Juzgo solo la nueva.

## Puntajes (1 a 10)
| Eje | Nueva |
|---|---|
| Claridad (5 s) | 7 |
| Jerarquía y CTA | 7 |
| Tipografía y espaciado | 8 |
| Color y marca | 7 |
| Imágenes | 3 |
| Movimiento | 6 |
| Confianza y verdad | 4 |
| Técnica | 7 |
| "Se nota la IA" (10 = no se nota) | 5 |
| **Promedio** | **6,0** |

## Por qué no todavía
1. **Hay un dato contradictorio en la primera pantalla:** la tarjeta dice "1975, la panadería abrió sus puertas" (`sello` en `negocios/holiday-bakery.json`), mientras que la bajada y el chip dicen "desde 1999". El dueño lo va a ver en 2 segundos y se pierde toda la confianza.
2. **La ilustración del pan no se entiende:** es un arco con dos rayas que parece un fantasma o un casco, no una barra de pan cubano. En una panadería, las ganas de comer son el 80 % de la venta, y acá no hay nada que dé hambre. Además se repite en la portada y en `.servicios .foto`.
3. **Horarios:** en el bloque de pedido se leen como un chorizo ("5931 W 16th Ave · Lun a sáb 5:30 AM – 7 PM · 5931 W 16th Ave · Domingo…"). En la lista de abajo están bien.

Lo bueno: la tipografía (Fraunces), la paleta marrón y dorado, que va con el giro, el formulario de bandejas (qué necesitás y para cuántos), que es justo el negocio fuerte de ellos, y la técnica: 62 KB, LCP de 0,6 s y sin errores.

## Imágenes (SVG en vez de fotos)
Acá **las ilustraciones SVG la hacen claramente menos vendible.** Para una panadería prefiero cualquier foto real de sus pastelitos, aunque sea de su propio Instagram o Google Maps y con permiso para la muestra. Si no hay forma, propongo imágenes ilustrativas generadas con su rótulo. Prompt para Higgsfield (Seedream 5.5): "overhead shot of a tray of Cuban guava and cheese pastelitos and ham croquetas on parchment, warm morning light, bakery counter, appetizing, no text, no logos". Modelo: Seedream 5.5, 2 imágenes (portada y servicios). **Antes de generar hay que cotizar con la herramienta de costos y esperar la aprobación del gasto.**

## Arreglos priorizados
1. **Corregir el sello:** en `negocios/holiday-bakery.json`, cambiar `sello.grande` "1975" por "1999", o elegir otro dato (por ejemplo "2 locales en Hialeah"). Después hay que regenerar.
2. **Cambiar la ilustración del pan** (`.portada .escena` y `.servicios .foto`) por fotos reales de sus productos, o por las generadas si se aprueba el gasto.
3. **El sello "Powered by Netlify" tapa `.flota`** y la bajada. Hay que desactivarlo en Netlify o subir `.flota`.
4. **Horario en el bloque del formulario:** mostrar solo "Todos los días desde 5:30 AM" y dejar el detalle para "Dónde estamos".
5. **Sumar reseñas reales de Google** (`opiniones` vacío): una panadería con 4,5 estrellas en Maps tiene que mostrarlo.
