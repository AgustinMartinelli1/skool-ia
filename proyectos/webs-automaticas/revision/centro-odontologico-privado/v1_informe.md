# Centro Odontológico Privado: revisión de arte

**Veredicto: MEJOR** · anterior **4,7** → nueva **6,8**

Revisé `anterior_movil.jpg`, `movil.jpg`, `movimiento.jpg` y los dos `metricas.json`. Las capturas ya estaban hechas y no volví a capturar.

## Puntajes (1 a 10)
| Eje | Anterior | Nueva |
|---|---|---|
| Claridad (5 s) | 4 | 8 |
| Jerarquía y CTA | 5 | 7 |
| Tipografía y espaciado | 4 | 8 |
| Color y marca | 5 | 7 |
| Imágenes | 4 | 5 |
| Movimiento | 4 | 6 |
| Confianza y verdad | 6 | 8 |
| Técnica | 4 | 7 |
| "Se nota la IA" (10 = no se nota) | 6 | 5 |
| **Promedio** | **4,7** | **6,8** |

## Razones con más peso
1. **Primera pantalla:** la anterior no tiene H1. Arranca con un slider de fotos de banco y el texto "Los Mejores Profesionales en un solo lugar" encimado y cortado. La nueva dice qué es, dónde está y qué hacer ("Toda la odontología, en un solo lugar. Tu centro odontológico en Rosario." y "Pedí tu turno" en la cabecera).
2. **Técnica:** la anterior tiene CLS 0,351 (la página salta mientras carga), LCP de 1,4 s, 1,7 MB y 20 textos de menos de 14 px. La nueva tiene CLS 0, LCP de 0,47 s, 110 KB y ningún error de consola.
3. **Verdad:** la nueva usa los testimonios reales del sitio (Magui G., Adriana H.), el horario y la dirección reales, y muestra el aviso de "vista previa… no es el sitio oficial".

## Imágenes (SVG en vez de fotos)
El diente en SVG está prolijo y acompaña la paleta. Igual es genérico: el mismo esquema (círculo, bloque, ícono de línea y tarjeta con un número) se repite en las 6 muestras. La única foto real es la CC0 de instrumental (Nilo Velez), que tiene crédito y es pertinente, aunque fría. Para un consultorio la ilustración no resta tanto: queda mejor que una foto de banco mala. Lo que sí vendería más es una foto del consultorio o del equipo. No hace falta generar con Higgsfield: alcanza con pedirle al cliente 2 fotos reales de su consultorio.

## Arreglos priorizados
1. **El sello "Powered by Netlify" tapa el botón flotante (`.flota`)** y pisa texto en todas las pantallas del celular. No está en el HTML: lo agrega Netlify. Hay que sacarlo desde la configuración del sitio en Netlify. Si no se puede, subir `.flota` a `bottom: 84px` y dejarle espacio abajo al `body`.
2. **El botón flotante no tiene sentido acá:** el modo de contacto es mail o teléfono y no hay WhatsApp. Conviene que `.flota` sea un botón de llamada (`tel:+543414483132`) o sacarlo.
3. **Entrada de la portada:** entre 0 y 2 s solo se mueve la tarjeta `.google`. Hay que darle una entrada al titular (subir 12 px y aparecer en 400 ms) para que tenga vida sin marear.
4. **El ícono de "Implantes" (`servicios`, ícono `implante`)** se lee como un tornillo suelto. Hay que revisarlo junto con el de "Periodoncia", que se ve cortado detrás del sello de Netlify.
5. **Mapa falso:** "Ver el mapa acá" y "Abrir en Google Maps" son dos botones para lo mismo. Hay que dejar uno solo, el que carga el mapa embebido.
