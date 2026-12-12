# Camino al 10 — reglas que tiene que cumplir TODA demo de Ancla Studio

Lo usan el generador (antes de armar), el agente `camino-al-10` (después de armar) y el director de arte (para puntuar).
Si una regla no se cumple, la demo no sale. Cada regla dice qué mirar y cómo se arregla.

## A. Verdad y confianza (lo que el dueño detecta en 10 segundos)
1. **Cero contradicciones.** Si dice "11 especialidades", se ven las 11. Si dice "64 obras sociales", están las 64.
   Horarios, teléfonos, dirección y nombres idénticos en todas las páginas y en el pie.
2. **Lo real arriba, lo ilustrativo abajo.** Si el negocio tiene fotos propias buenas (equipo, local, producto, trabajos),
   la portada usa ESAS. La IA o el stock solo rellenan donde no hay nada propio, y siempre con su leyenda.
3. **Nada de gente inventada haciendo de clientes del negocio** (familias, pacientes) si se puede evitar. Si hace falta,
   stock con licencia libre (Pexels/Unsplash/Openverse) antes que IA, y nunca clichés (camiseta de Argentina, pulgares arriba).
4. **Reseñas reales:** calificación de Google con cantidad de reseñas + 3 o 4 reseñas textuales con nombre e inicial.
   Si no hay, no se inventan: se usa otra prueba (años, matrículas, certificaciones, clientes conocidos).
5. **Mapa real** (Google Maps embebido al tocar) + foto de la fachada o del edificio si existe. Nunca un dibujo de calles.

## B. Que sea de ESTE negocio y no una plantilla
6. **Textos con datos propios, no frases de rubro.** Prohibido: "Tecnología actual", "Atención personalizada",
   "Calidad y confianza", "Para toda la familia" sin un dato atrás. Cada razón lleva un número, nombre o hecho propio
   (año de fundación, cantidad de profesionales, nombre del director, marca de equipos, zona).
7. **El color del logo manda.** El acento del sitio sale del logo (botones, subrayados, detalles), no de una paleta genérica del rubro.
8. **Todas las pestañas de la web vieja tienen su página nueva** (o se fusionan a propósito y se dice dónde quedó cada cosa).
   Cada página trae sus fotos propias: equipo con caras, instalaciones, productos, trabajos, notas.

## C. Que se lea y se use fácil
9. **Una pantalla, un protagonista.** Secciones con aire entre sí (nunca dos títulos pegados), ritmo variado
   (no todas las secciones con el mismo padding, el mismo radio y la misma sombra: correr `tells_check.py`).
10. **Nada de paredes de texto.** Resumen de 2 líneas + "¿cuándo lo necesito?" o "qué incluye" + texto completo desplegable.
11. **Turno / compra / contacto en 2 toques desde cualquier página**, y el formulario arma el WhatsApp o el mail.
12. **Pie completo:** dirección, horario, teléfono, mail, redes que ya tengan, links a las páginas.

## D. Movimiento con criterio
13. **Sí:** entradas suaves, cascada en grillas (equipo, galería), contadores que suben (años, cantidad), cortinas en fotos,
    micro video de 4–6 s en loop, mudo y liviano (<1,5 MB) en la portada SOLO si hay un buen plano real o uno generado muy creíble.
14. **No:** escenas fijas que cambian con el scroll (pin/scrub), parallax que tapa texto, nada que se mueva mientras se lee.

## E. Técnica (se verifica con capturar.py)
15. Celular 390 px, tablet 1024 y compu 1440: sin desborde horizontal, nada tapa fotos ni textos, botones de 44 px,
    sin errores de consola, sin imágenes rotas, imágenes livianas (<250 KB cada una).

## Cómo se puntúa "el 10"
- Cumple todo A + B → mínimo 85. Sin A cumplido, tope 75 aunque se vea lindo.
- C + D + E completos → 90 a 95.
- El último tramo (95+) es oficio: una idea visual propia del negocio (por ejemplo, el verde manzana del logo de COP
  como hilo conductor), fotos de muy buen nivel y textos que suenan al dueño.
