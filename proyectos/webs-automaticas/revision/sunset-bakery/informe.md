# Sunset Bakery & Cafe: revisión de arte

**Veredicto: PEOR** · anterior **6,2** → nueva **5,9**

## Puntajes (1 a 10)
| Eje | Anterior | Nueva |
|---|---|---|
| Claridad (5 s) | 7 | 7 |
| Jerarquía y CTA | 6 | 4 |
| Tipografía y espaciado | 6 | 8 |
| Color y marca | 7 | 7 |
| Imágenes | 9 | 2 |
| Movimiento | 5 | 6 |
| Confianza y verdad | 7 | 6 |
| Técnica | 2 | 8 |
| "Se nota la IA" (10 = no se nota) | 7 | 5 |
| **Promedio** | **6,2** | **5,9** |

## Razones con más peso
1. **Las fotos:** la web actual tiene fotos propias de pastelitos, croquetas, ropa vieja y del local que dan hambre de verdad. La nueva las cambia por una taza en SVG. Para una panadería es un paso atrás que el dueño va a notar al instante: "mi web tiene mi comida, la tuya tiene un dibujito".
2. **El botón dice "Book now"**, que en una panadería no tiene sentido (no se reserva un pastelito). Sale de `generar.py` (línea 35: `"cta": "Book now"` para todo el inglés, sin mirar el giro). La anterior dice "View menu" y "Order now".
3. **Técnica:** acá la nueva gana por goleada. La anterior pesa **48 MB** con 119 pedidos, LCP de 1,3 s y desborde en escritorio. La nueva pesa 67 KB con LCP de 0,4 s. Es el mejor argumento de venta, pero solo no alcanza para que se vea mejor.

## Imágenes (SVG en vez de fotos)
**Las SVG la hacen menos vendible que la web que ya tienen.** La salida correcta no es generar con IA: el negocio ya tiene buenas fotos propias. Para la muestra se pueden usar 2 o 3 de sus fotos (la de pastelitos de guayaba y la de croquetas), con el aviso de que son las de su web actual. Así la propuesta queda "tu comida, pero en una web que carga 700 veces más liviana". No hace falta gastar en Higgsfield.

## Arreglos priorizados
1. **Usar las fotos propias del negocio** en `.portada .escena` y `.servicios .foto`, comprimidas en WebP, en lugar de la taza.
2. **Cambiar el CTA:** en `generar.py`, que el texto dependa del giro (panadería: "Order now" o "Order ahead"; taller: "Book now"). Hoy la cabecera y la portada dicen "Book now".
3. **Horario incompleto:** `horario` solo tiene "Monday to Friday 6 AM – 6 PM" y no dice nada del fin de semana. Hay que confirmar si abren sábado y domingo (una panadería cubana casi seguro abre) y completarlo, porque así parece que cierran el finde.
4. **El sello "Powered by Netlify" tapa `.flota`** y la bajada. Hay que desactivarlo en Netlify o subir `.flota`.
5. **Mostrar el link de Uber Eats** como segundo botón, porque hoy solo figura en un chip. Hay que sumarlo en `.acciones` de la portada.
