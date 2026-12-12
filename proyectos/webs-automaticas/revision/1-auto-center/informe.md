# 1 Auto Center Corp: revisión de arte (v3)

**Veredicto: MEJOR** que la web actual · actual **51** → v1 **60** → v2 **74** → v3 **81** / 100 · **LISTA PARA MANDAR**

Contra la v2: **+7 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v3, `v2_informe.md` y la web actual. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v2 | v3 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 8 | 13 | 14 |
| Imágenes y fotografía | 15 | 6 | 12 | 12 |
| Toque humano | 10 | 6 | 7 | 8 |
| Movimiento y transiciones | 10 | 2 | 6 | 6 |
| Jerarquía y CTA | 10 | 5 | 8 | 8 |
| Tipografía y espaciado | 10 | 4 | 8 | 8 |
| Color y marca | 10 | 5 | 6 | 6 |
| Confianza y verdad | 10 | 9 | 6 | 9 |
| Gráficos e íconos | 5 | 3 | 4 | 5 |
| Técnica | 5 | 3 | 4 | 5 |
| **Total** | **100** | **51** | **74** | **81** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Lo que pedía la v3, verificado

- **Escenas fijadas fuera:** OK: la foto real del taller es una banda; "How it works" es lista.
- **Sellos ASE, TechNet y RepairPal:** OK: debajo de los botones de portada, nítidos, con alt. Refuerzan la garantía 36/36.
- **Fotos de su sitio:** OK: la banda es el taller real (mecánicos con remera 1 Auto), rotulada "Photo from their current website".
- **Rótulo de IA en inglés:** OK: "Illustrative image generated with AI"; alt en inglés.
- **Flotante oculto en portada + favicon:** OK, consola limpia.

## Razones con más peso
1. La mejor primera pantalla de las seis: 'No surprises on the bill.' + mecánico explicando el presupuesto + 264+ reseñas + sellos ASE/TechNet/RepairPal antes del primer scroll
2. Ahora tiene la prueba que tenía la web actual (reseñas con nombre, garantía 36/36, taller real) sin sus cuatro flotantes ni 65 botones chicos
3. Lo que la frena: la foto de servicios aparece como caja vacía (en escritorio un bloque gris entero), el logo se lee mal y el amarillo de la marca sigue sin usarse

## Arreglos priorizados
1. Revelado de la foto de servicios (css/wow.css, [data-wow="curtain"] dentro de .servicios .foto): arranca en clip-path inset(0 0 100% 0), la imagen tiene loading="lazy" y se dispara recién con rootMargin -12%; en las capturas de celular y escritorio queda una caja lisa con solo el rótulo. Sacar loading="lazy" de esa imagen, arrancar en inset(0 0 55% 0) (o poner la foto al 15 % de opacidad de base) y disparar antes con rootMargin "0px 0px 15% 0px" en seen() de js/wow.js. Es un revelado suave, no una escena fijada.
2. Logo (img.logo): a 46 px el '1 AUTO' es un escudo chico ilegible. Subirlo a 56–60 px o sumar '1 Auto Center' en texto al lado.
3. Color: el amarillo del logo solo aparece en la mancha detrás de la foto y en las comillas. Usarlo en los números de 'How it works' o en el '264+' para que se sienta la marca y no un negro genérico.
4. La garantía '3-year / 36,000-mile' se repite cuatro veces (bajada, chip, 'Fixed right the first time' y la frase grande). Dejarla en la frase grande y el chip; en la bajada hablar de las dos sedes o del español.
5. Revisar la foto real del taller en la banda: es oscura y con mucho ruido; subir un poco la exposición (filter: brightness(1.08)) o recortarla hacia los mecánicos.

## Notas
- Sin escenas fijadas al scroll ni imágenes que cambian al scrollear: no se proponen.
- Técnica v3: 104 ms de LCP y CLS 0 en localhost, sin errores de consola, sin desborde. Botones chicos: solo los chips del formulario (INPUT).
- Antes de mandar, confirmar que el número de Hollywood (954) 239-7422 sigue vigente.
- No hace falta generar imágenes nuevas en esta vuelta.
