# 1 Auto Center Corp: revisión de arte

**Veredicto: MEJOR** · anterior **5,9** → nueva **6,4**

## Puntajes (1 a 10)
| Eje | Anterior | Nueva |
|---|---|---|
| Claridad (5 s) | 6 | 8 |
| Jerarquía y CTA | 6 | 6 |
| Tipografía y espaciado | 5 | 8 |
| Color y marca | 6 | 7 |
| Imágenes | 6 | 3 |
| Movimiento | 5 | 6 |
| Confianza y verdad | 8 | 7 |
| Técnica | 4 | 8 |
| "Se nota la IA" (10 = no se nota) | 7 | 5 |
| **Promedio** | **5,9** | **6,4** |

## Razones con más peso
1. **Claridad y tipografía:** la anterior grita un H1 de 6 renglones en mayúsculas cursivas y tiene 4 widgets peleándose abajo (accesibilidad, idioma, "Need help?", "Text us"). La nueva abre con "No surprises on the bill. Your auto repair shop in Hialeah." en Unbounded, que es fuerte y se lee de un vistazo.
2. **Técnica:** la anterior tiene 65 botones chicos, un 404, 778 KB y 85 pedidos. La nueva tiene 76 KB, 3 pedidos y ningún error.
3. **Pierde confianza visual:** la anterior muestra los sellos de ASE y TechNet 36/36 y una foto real del taller con un auto. En la nueva hay una llave inglesa en SVG, repetida dos veces, y la certificación queda solo como texto.

## Imágenes (SVG en vez de fotos)
En un taller la llave inglesa queda "correcta" pero no aporta nada, y perder los sellos de ASE y TechNet es perder prueba. Esos logos son marcas de certificación que el taller tiene derecho a mostrar, así que se pueden usar con su permiso. Una foto real del taller (de su Google Maps) vale más que cualquier ilustración. No propongo generar: un taller inventado se nota y no es verdad.

## Arreglos priorizados
1. **El botón principal de la portada queda abajo del pliegue y tapado por el sello "Powered by Netlify"** (`.portada .acciones`). Hay que desactivar el sello en Netlify y achicar `.escena .arco` en el celular (por ejemplo `aspect-ratio: 16/6`) para que "Book your service" entre en la primera pantalla.
2. **Sumar los sellos de ASE y TechNet** a la portada, junto a los chips, y una foto real del taller en `.servicios .foto` en lugar de la segunda llave.
3. **Horario mal armado:** en `negocios/1-auto-center.json`, `horario` mete "Hollywood shop · 720 S Dixie Hwy · (954) 239-7422" como si fuera un horario. En el bloque de turnos se lee como un renglón confuso. Hay que separarlo en `direccion` (dos locales) y dejar `horario` solo para horas.
4. **El sello "264+ Google reviews" no dice el puntaje.** Hay que agregar las estrellas (por ejemplo "4,8 ★ · 264 reseñas"), con el número real de Maps.
5. **La reseña destacada en tipografía display** se lee pesada en el celular (9 renglones en Unbounded bold). Hay que pasarla a la fuente de texto con un tamaño de 22 px.
