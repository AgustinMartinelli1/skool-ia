# Ortodoncia Rosario: revisión de arte (v3)

**Veredicto: MEJOR** que la web actual · actual **36** → v1 **58** → v2 **70** → v3 **73** / 100 · **CON ARREGLOS**

Contra la v2: **+3 puntos**. Revisé `movil.jpg`, `movimiento.jpg`, `escritorio.jpg` y `metricas.json` de la v3, `v2_informe.md` y la web actual. No volví a capturar.

## Planilla

| Eje | Máx | Actual | v2 | v3 |
|---|---|---|---|---|
| Primera pantalla y claridad | 15 | 4 | 13 | 12 |
| Imágenes y fotografía | 15 | 6 | 9 | 12 |
| Toque humano | 10 | 3 | 6 | 6 |
| Movimiento y transiciones | 10 | 3 | 6 | 6 |
| Jerarquía y CTA | 10 | 3 | 8 | 7 |
| Tipografía y espaciado | 10 | 4 | 8 | 8 |
| Color y marca | 10 | 4 | 7 | 7 |
| Confianza y verdad | 10 | 4 | 5 | 6 |
| Gráficos e íconos | 5 | 3 | 4 | 4 |
| Técnica | 5 | 2 | 4 | 5 |
| **Total** | **100** | **36** | **70** | **73** |

Umbrales: 80 o más → LISTA PARA MANDAR · 70 a 79 → CON ARREGLOS · menos de 70 → NO TODAVÍA.

## Lo que pedía la v3, verificado

- **Escenas fijadas fuera:** OK: la peatonal inventada desapareció; ahora la banda es la ortodoncista atendiendo a una nena, rotulada. Los pasos son lista.
- **Logo real + aviso:** OK: logo "Consultorio de Ortodoncia Rosario" sobre una caja blanca, se lee bien.
- **Turnos para pacientes actuales:** OK: "¿Ya sos paciente? Consultá, agendá o modificá tu turno de control con tu DNI. Gestionar mi turno" en el bloque de turnos.
- **Rótulo de IA:** OK en las tres fotos generadas.
- **Flotante oculto en portada + favicon:** OK, consola limpia.

## Razones con más peso
1. Sube porque se fue el mayor error de la v2: la peatonal con catedral inventada. Ahora las tres fotos son del rubro (nena en el sillón, ortodoncista con un adolescente con brackets) y todas rotuladas
2. El enlace para pacientes actuales y el logo real la acercan al negocio de verdad
3. Sigue en CON ARREGLOS: el WhatsApp 11 5199-3558 sin confirmar, el botón principal queda debajo del pliegue en celular, la foto de servicios sale como caja vacía y no hay reseñas

## Arreglos priorizados
1. Confirmar con el negocio el 11 5199-3558 (característica de Buenos Aires para un consultorio de Rosario) antes de mandar: está en .flota, en la portada, en el bloque de turnos y en 'Dónde estamos'. Es lo único que puede hacer quedar mal la demo.
2. Portada en celular: con el texto centrado, la foto y el párrafo, el botón 'Escribinos por WhatsApp' queda cortado al pie de la primera pantalla. Subir los botones arriba de la foto o achicar la foto a ~38vh en @media (max-width:700px).
3. Revelado de la foto de servicios (css/wow.css, [data-wow="curtain"] dentro de .servicios .foto): arranca en clip-path inset(0 0 100% 0), la imagen tiene loading="lazy" y se dispara recién con rootMargin -12%; en las capturas de celular y escritorio queda una caja lisa con solo el rótulo. Sacar loading="lazy" de esa imagen, arrancar en inset(0 0 55% 0) (o poner la foto al 15 % de opacidad de base) y disparar antes con rootMargin "0px 0px 15% 0px" en seen() de js/wow.js. Es un revelado suave, no una escena fijada.
4. Portada en escritorio: la foto es una franja ancha que en la primera pantalla solo muestra los ojos de la chica; usar la foto a la derecha del texto (como en COP y GyJ) o un recorte más alto con object-position en la sonrisa, que es el producto.
5. Sumar 2 o 3 reseñas reales de Google antes del bloque de turnos; es la única odontología de las tres sin ninguna prueba social.

## Notas
- Sin escenas fijadas al scroll ni imágenes que cambian al scrollear: no se proponen.
- Técnica v3: 104 ms de LCP y CLS 0 en localhost, sin errores de consola, sin desborde. Botones chicos: solo los chips del formulario (INPUT).
- La tarjeta 'Sáb' ya no tapa la boca en celular; en escritorio queda sobre el mentón, pasable.
- No hace falta generar imágenes nuevas en esta vuelta.
