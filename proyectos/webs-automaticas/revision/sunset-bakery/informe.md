# Sunset Bakery & Cafe: revisión de arte (v3)

**Veredicto: MEJOR** que la web actual · actual **61** → v1 **62** → v2 **74** → v3 **80** / 100 · **LISTA PARA MANDAR**

Contra la v2: **+6 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v3, `v2_informe.md` y la web actual. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v2 | v3 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 8 | 13 | 13 |
| Imágenes y fotografía | 15 | 13 | 10 | 12 |
| Toque humano | 10 | 7 | 7 | 8 |
| Movimiento y transiciones | 10 | 3 | 7 | 6 |
| Jerarquía y CTA | 10 | 6 | 8 | 8 |
| Tipografía y espaciado | 10 | 5 | 8 | 8 |
| Color y marca | 10 | 6 | 8 | 7 |
| Confianza y verdad | 10 | 9 | 5 | 9 |
| Gráficos e íconos | 5 | 3 | 4 | 4 |
| Técnica | 5 | 1 | 4 | 5 |
| **Total** | **100** | **61** | **74** | **80** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Lo que pedía la v3, verificado

- **Escenas fijadas fuera:** OK: el salón es una banda estática; "How to order" es lista.
- **Fotos de su propio sitio:** OK: portada (pastelito de guayaba), salón con vitrina y foto de servicios son del negocio, con pie "Photo from their current website". Se fue la mujer IA detrás del mostrador.
- **Logo real + aviso en inglés:** OK el aviso ("Private preview… not the official website and not for sale"). El logo rojo redondo a 46 px no se lee.
- **Rótulos en el idioma de la página:** OK en los pies visibles, pero los alt siguen en castellano ("Bandeja de pastelitos de guayaba", "El salón de Sunset Bakery & Cafe con su vitrina", "Pastelitos de guayaba recién horneados").
- **Flotante oculto en portada + favicon:** OK, consola limpia.

## Razones con más peso
1. El gran cambio es de verdad: usa las fotos reales del negocio y reseñas de su sitio (Kenneth, Joe, Juliette); la v2 las reemplazaba por IA. Confianza pasa de 5 a 9
2. Mantiene lo que la v2 ya hacía mejor que la web actual: un solo protagonista ('Order for your office or party'), 614 KB contra 48 MB y sin desborde
3. Llega a 80 con lo justo: la foto de servicios sale como caja rosa vacía, el logo es ilegible y la foto del salón es un panorámico de baja calidad

## Arreglos priorizados
1. Revelado de la foto de servicios (css/wow.css, [data-wow="curtain"] dentro de .servicios .foto): arranca en clip-path inset(0 0 100% 0), la imagen tiene loading="lazy" y se dispara recién con rootMargin -12%; en las capturas de celular y escritorio queda una caja lisa con solo el rótulo. Sacar loading="lazy" de esa imagen, arrancar en inset(0 0 55% 0) (o poner la foto al 15 % de opacidad de base) y disparar antes con rootMargin "0px 0px 15% 0px" en seen() de js/wow.js. Es un revelado suave, no una escena fijada.
2. Alt en inglés en sitios/sunset-bakery/index.html: 'Bandeja de pastelitos de guayaba', 'El salón de Sunset Bakery & Cafe con su vitrina' y 'Pastelitos de guayaba recién horneados' (lo resuelve generar.py según idioma, como ya hace con los rótulos).
3. Logo (img.logo): el sello rojo a 46 px es un punto. Subirlo a 56–60 px y sumar 'Sunset Bakery & Cafe' en texto al lado, o pedir la versión horizontal.
4. Foto del salón (img/ambiente.jpg, banda): es un panorámico con distorsión y poca resolución; a ancho completo en escritorio se nota. Mostrarla en un contenedor de 1100 px máximo o usar otra foto del sitio (vitrina de pastelitos de cerca).
5. La .flota tapa el final del pie 'Photo from their curren…' en la banda en celular; correr el pie a la izquierda o subirlo.

## Notas
- Sin escenas fijadas al scroll ni imágenes que cambian al scrollear: no se proponen.
- Técnica v3: 124 ms de LCP y CLS 0 en localhost, sin errores de consola, sin desborde. Botones chicos: solo los chips del formulario (INPUT).
- Fotos del negocio: mencionarlo en el mensaje de venta ('usé sus fotos para que vea cómo quedaría').
- No hace falta generar imágenes nuevas en esta vuelta.
