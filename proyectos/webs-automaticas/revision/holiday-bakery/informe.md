# Holiday Bakery: revisión de arte (v3)

**Veredicto: MEJOR** que la web actual · actual **–** → v1 **53** → v2 **77** → v3 **78** / 100 · **CON ARREGLOS**

Contra la v2: **+1 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v3, `v2_informe.md` y la web actual (no hay). No volví a capturar.

## Planilla

| Eje | Máx | Actual | v2 | v3 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | – | 13 | 13 |
| Imágenes y fotografía | 15 | – | 13 | 13 |
| Toque humano | 10 | – | 6 | 6 |
| Movimiento y transiciones | 10 | – | 6 | 6 |
| Jerarquía y CTA | 10 | – | 8 | 8 |
| Tipografía y espaciado | 10 | – | 8 | 8 |
| Color y marca | 10 | – | 8 | 7 |
| Confianza y verdad | 10 | – | 7 | 8 |
| Gráficos e íconos | 5 | – | 4 | 4 |
| Técnica | 5 | – | 4 | 5 |
| **Total** | **100** | **–** | **77** | **78** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Lo que pedía la v3, verificado

- **Escenas fijadas fuera:** OK: el panadero es una foto suelta y "Así de fácil es tu pedido" es una lista. Ya no se repite la foto de pastelitos.
- **Logo real + aviso:** OK: el logo retro "Holiday Bakery · sabor latino" le da personalidad; el aviso está arriba.
- **Título de plantilla:** OK: "Así es tu primera visita" pasó a "Así de fácil es tu pedido".
- **Rótulo de IA:** OK en las tres fotos (en escritorio .flota tapa la mitad del rótulo del panadero).
- **Flotante oculto en portada + favicon:** OK, consola limpia.

## Razones con más peso
1. Se resolvieron casi todos los arreglos de la v2: título de plantilla, foto repetida, steps vacíos, rótulo del panadero, favicon y flotante sobre la portada
2. El logo real le da carácter, pero es azul y naranja sobre una paleta bordó: suma identidad y resta coherencia
3. Se queda en 78: la foto de servicios sale como caja vacía, el horario del bloque de pedido sigue en una línea corrida (y solo con W 16th Ave) y no hay reseñas ni fotos propias

## Arreglos priorizados
1. Revelado de la foto de servicios (css/wow.css, [data-wow="curtain"] dentro de .servicios .foto): arranca en clip-path inset(0 0 100% 0), la imagen tiene loading="lazy" y se dispara recién con rootMargin -12%; en las capturas de celular y escritorio queda una caja lisa con solo el rótulo. Sacar loading="lazy" de esa imagen, arrancar en inset(0 0 55% 0) (o poner la foto al 15 % de opacidad de base) y disparar antes con rootMargin "0px 0px 15% 0px" en seen() de js/wow.js. Es un revelado suave, no una escena fijada.
2. Horario del bloque 'Pide tu bandeja': hoy dice 'W 16th Ave · lun a sáb 5:30 AM – 7 PM · W 16th Ave · domingo…' en una línea y omite Miami Lakes. Mostrar los dos locales en lista (como ya está en 'Dónde estamos') o poner 'Abierto todos los días desde las 5:30 AM' y remitir a Ubicación.
3. Sumar 2 o 3 reseñas reales de Google antes del pedido (las otras panaderías y el taller ya las tienen).
4. Pedirle al negocio fotos de sus bandejas y pastelitos y reemplazar las ilustrativas: en panadería la foto real vende más, como se ve en Sunset.
5. Color: llevar el azul del logo a un detalle (números de los pasos o el subrayado de 'desde 1999') para que logo y página parezcan la misma marca. En escritorio, correr el rótulo del panadero o la .flota para que no se tapen.

## Notas
- Sin escenas fijadas al scroll ni imágenes que cambian al scrollear: no se proponen.
- Técnica v3: 132 ms de LCP y CLS 0 en localhost, sin errores de consola, sin desborde. Botones chicos: solo los chips del formulario (INPUT).
- No hay web actual para comparar: el veredicto es contra la v2.
- No hace falta generar imágenes nuevas en esta vuelta.
