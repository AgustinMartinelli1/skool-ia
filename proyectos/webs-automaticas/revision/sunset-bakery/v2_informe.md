# Sunset Bakery & Cafe: revisión de arte (v2)

**Veredicto: MEJOR** que la web actual · actual **61** → v1 **62** → v2 **74** / 100 · **CON ARREGLOS**

Contra nuestra v1: **+12 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v2, `v1_movil.jpg`, `v1_informe.md` y `anterior_movil.jpg` / `anterior_metricas.json`. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v1 | v2 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 8 | 12 | 13 |
| Imágenes y fotografía | 15 | 13 | 4 | 10 |
| Toque humano | 10 | 7 | 5 | 7 |
| Movimiento y transiciones | 10 | 3 | 4 | 7 |
| Jerarquía y CTA | 10 | 6 | 8 | 8 |
| Tipografía y espaciado | 10 | 5 | 8 | 8 |
| Color y marca | 10 | 6 | 7 | 8 |
| Confianza y verdad | 10 | 9 | 8 | 5 |
| Gráficos e íconos | 5 | 3 | 3 | 4 |
| Técnica | 5 | 1 | 3 | 4 |
| **Total** | **100** | **61** | **62** | **74** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Razones con más peso
1. La v2 gana en claridad, jerarquía y técnica: la web actual pesa 48 MB, desborda en escritorio y repite diez botones rojos 'Order Now'; la v2 tiene un solo protagonista y un pedido armado
2. Pero el negocio YA tiene fotos reales y buenas de sus pastelitos, croquetas, ropa vieja y del local; reemplazarlas por fotos IA es un retroceso en verdad, y la mujer IA detrás del mostrador, justo después de 'Andy and Mich…', se lee como si fuera la dueña
3. El rótulo 'Imagen ilustrativa generada con IA' está en castellano en una página en inglés

## Por qué subió desde la v1
Imágenes es el eje que más se mueve: la v1 no tenía fotos (máximo 4 por regla) y la v2 tiene tres fotos del rubro con personas. También suben toque humano y movimiento (frase que se ilumina, zoom, cortina). Confianza no sube tanto: la tercera foto no tiene rótulo de IA.

## Defectos de IA en las fotos
Portada (pastelito con café cubano): bien. La mujer del mostrador tiene una mano de dedos correctos; los panes de la vitrina se repiten un poco, pero pasan. Sin textos rotos.

## Arreglos priorizados
1. Usar las fotos reales del negocio (pastelitos, croquetas, ropa vieja, el local) en .portada, .foto y la escena, con permiso del cliente, y dejar la IA solo donde no haya foto real
2. Escena zoom (img/ambiente.jpg): sacar la mujer IA de la parte de la historia de Andy y Mich o rotularla bien; el alt dice 'A couple behind the counter' y la foto muestra una sola persona. Corregirlo
3. Rótulo de las fotos en inglés en sitios con idioma 'en' ('Illustrative AI-generated image') en .credito y figcaption: lo resuelve generar.py según negocios/*.json → idioma
4. Rotular la tercera foto (img/ambiente.jpg, la de la escena zoom): hoy es la única sin "Imagen ilustrativa generada con IA". Agregar <span class="credito"> dentro de .escena-zoom .wow-stage.
5. Zoom en celular con tramo bordó vacío y cortina rosa vacía (css/wow.css); .flota tapa 'and' en la bajada; favicon 404

## Notas
En la planilla nueva la web actual saca 13 en imágenes, porque sus fotos son reales y del producto, y 1 en técnica (48 MB).
- Técnica v2: LCP 56–104 ms y CLS 0 medidos en localhost (en Netlify va a subir algo); el único error de consola es el 404 del favicon. Peso entre 500 y 800 KB por las fotos: sigue bien.
- La v2 se capturó en localhost: el sello 'Powered by Netlify' que tapaba .flota en la v1 no aparece, pero no está resuelto en sitios/netlify.toml. Hay que verificarlo después de subir.
