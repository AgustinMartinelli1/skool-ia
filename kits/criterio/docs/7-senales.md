# Las 7 señales de que tu web la diseñó el promedio

Auditoría manual. No instalas nada, no corres ningún comando: abres tu sitio en
el navegador y respondes siete preguntas. Diez minutos.

Cada señal trae tres cosas:

- **Cómo verlo** — dónde mirar, sin herramientas.
- **El umbral** — el número exacto que usa `criterio gate` para lo mismo, cuando
  existe. Cuando no existe lo dice.
- **El fix** — una línea. La que le pegas a tu agente.

Una señal aislada no significa nada. Cuatro o más significa que nadie decidió:
la interfaz salió de la mediana estadística del corpus, no de tu producto.

> Si prefieres que lo mida un script en vez de tus ojos:
> `npx criterio init` y `npx criterio gate` hacen la parte numérica de esta lista.
> Vuelve al [README](../README.md) para el quickstart.

---

## 1 · El morado indigo

**Cómo verlo.** Mira tu botón principal, tus links y tu gradiente de hero. Si el
acento es un morado azulado —el de Tailwind UI, el de casi todo lo generado desde
2023— es este. Para confirmarlo: clic derecho → Inspeccionar → mira el hex.

**El umbral del gate.** Dos checks. `forbidden_colors` rechaza `#6366F1`, `#8B5CF6`
y `#A855F7` de forma literal. `restricted_hues` va más lejos y rechaza **cualquier
hue entre 235° y 285°** en HSL como color primario, salvo que declares el arquetipo
`Magician` o agregues `purple_as_primary` a `allowed_behaviors` — es decir, salvo
que el morado sea una decisión y no una inercia.

**El fix.** Cambia el primary por un hex fuera de `[235, 285]` que puedas justificar
en una frase; si no tienes ninguno, toma el del preset que más se parezca a tu
posicionamiento en `presets/presets.json`.

---

## 2 · Una sola tipografía para todo, y es Inter

**Cómo verlo.** Compara el titular con el texto de cuerpo y con los botones.
Si los tres son la misma familia en distinto tamaño, no hay sistema tipográfico:
hay una fuente. Si además esa fuente es Inter —o Roboto, o Geist— es el default
de la industria, no una elección.

**El umbral del gate.** `max_fonts` permite **máximo 2 familias únicas**
(`validation.max_fonts`, valor por defecto `2`). Las variantes de una misma
superfamilia cuentan como una: "IBM Plex Sans" e "IBM Plex Mono" son una decisión,
no dos. Ojo con lo que el gate **no** hace: no prohíbe Inter por nombre. Lo que sí
hace el contrato es listar "Inter como tipografía de titulares" entre los
`forbidden_patterns`, y obligar a cada familia a declarar su `use_for[]` y su
`avoid_for[]`.

**El fix.** Deja una familia para display y otra para cuerpo —o una sola con dos
pesos muy separados, 400 y 700, nunca 400 y 500— y escribe en `brand.json` para qué
sirve cada una y para qué no.

---

## 3 · El pill con ✨ flotando sobre el H1

**Cómo verlo.** Justo encima del titular del hero: una cápsula de borde redondeado,
fondo tenue, texto pequeño en mayúsculas y un emoji de destello o cohete.
"✨ Ahora con IA". "🚀 v2.0 disponible". Es el saludo del corpus.

**El umbral del gate.** No hay check numérico que mire ese pill: el gate lee tu
contrato y hace grep sobre tu CSS, no renderiza la página. Lo que sí existe es que
`✨` y `🚀` están en `voice.avoid_words` del contrato generado, "Emojis usados como
iconos de interfaz" está en `anti_slop.forbidden_patterns`, y el check
`anti_slop_patterns` exige **mínimo 7 patrones prohibidos declarados**. Es decir:
el gate no lo detecta, tu contrato lo prohíbe y tu agente lo lee antes de escribir.

**El fix.** Borra el pill; si el anuncio importa de verdad, va como banner arriba
de la página, con fecha y con link, no como decoración sobre el titular.

---

## 4 · Hero centrado, titular enorme, un CTA debajo

**Cómo verlo.** Tapa el logo con la mano. Si tu hero podría ser el de cualquier
SaaS del último año —todo centrado en una columna, titular de 60px, subtítulo gris,
uno o dos botones— entonces el layout no comunica nada de tu producto.

**El umbral del gate.** Tampoco es medible con un número: la composición no se
audita con grep. Es el primer patrón de la lista `anti_slop.forbidden_patterns` que
`init` escribe en tu contrato ("Hero centrado con título enorme, subtítulo gris y
dos botones lado a lado"), y el check `anti_slop_patterns` verifica que esa lista
tenga al menos 7 entradas vivas.

**El fix.** Rompe la simetría por una razón: alineado a la izquierda con una imagen
o un dato real a la derecha, o directamente sin hero si tu producto se explica mejor
mostrando la interfaz.

---

## 5 · Exactamente tres cards con icono debajo del hero

**Cómo verlo.** Baja una pantalla. ¿Hay una fila de tres cajas iguales, cada una con
un icono lineal arriba, un título de dos palabras y dos líneas de texto gris? Tres
es el número que sale cuando nadie contó: no salió de que tengas tres beneficios,
salió de que tres cajas caben bien en una fila.

**El umbral del gate.** Está declarado como patrón prohibido ("Fila de exactamente
tres tarjetas con icono arriba, título y dos líneas de texto"), dentro del mismo
check `anti_slop_patterns` (mínimo 7). El gate cuenta las reglas que declaraste, no
las cajas de tu página.

**El fix.** Escribe primero cuántos beneficios reales tienes y muéstralos en ese
número —dos, cinco, uno— con el texto que un cliente diría, no con un icono lineal
que podría ir en cualquier otro sitio.

---

## 6 · El mismo radio de 16px en absolutamente todo

**Cómo verlo.** Compara las esquinas del botón, de la card, del input y del modal.
Si las cuatro tienen la curva idéntica, no hay escala de forma: hay un valor que se
aplicó por defecto. El síntoma opuesto también cuenta: siete radios distintos que
nadie decidió tampoco son un sistema.

**El umbral del gate.** `max_radius_values` permite **máximo 3 valores únicos** de
radio en `tokens.shape` (`validation.max_radius_values`, valor por defecto `3`).
Tres es suficiente para tener jerarquía —input, card, modal— y pocos para que se
lea como un sistema.

**El fix.** Define `radius_sm`, `radius_md` y `radius_lg`, y aplica la regla de que
el contenedor lleva el radio mayor y lo que va adentro el menor, nunca al revés.

---

## 7 · La sombra genérica, idéntica en cada superficie

**Cómo verlo.** Mira si tus cards, tus dropdowns y tus modales tienen la misma
sombra difusa y grande. Si la respuesta es sí, la sombra no está diciendo nada:
una sombra es información sobre elevación, y si todo está elevado, nada lo está.
Sospecha extra si la sombra es morada o azulada.

**El umbral del gate.** Este es el único de los siete que el gate no mide de ninguna
forma numérica: no hay tokens de sombra en el contrato todavía. Lo que hay es el
patrón prohibido "Sombras difusas gigantes (blur mayor a 40px) para simular
profundidad" y la regla de `COMPONENT_RULES.md` para `card`: **sombra únicamente si
la tarjeta es clickeable**, un solo nivel de elevación por región y prohibida la
tarjeta dentro de tarjeta.

**El fix.** Quita todas las sombras y devuélvelas solo donde algo flota de verdad
—dropdown, popover, modal—; para separar bloques que no flotan usa un borde de 1px.

---

## Qué hacer con el resultado

| Señales que encontraste | Lectura |
|:-:|---|
| 0 – 1 | Hay decisiones detrás. Revisa que estén escritas en algún lado, o se pierden en la siguiente sesión del agente. |
| 2 – 3 | Mezcla de decisión e inercia. Vale la pena escribir el contrato y correr el gate. |
| 4 o más | Nadie decidió. El modelo te dio la mediana de su corpus y salió correcta, accesible y anónima. |

El siguiente paso no es rediseñar: es escribir qué decides tú y qué no. Eso es lo
que hace `npx criterio init` en ocho preguntas, y lo que `npx criterio gate`
verifica cada vez que tu agente vuelve a tocar la interfaz.

→ La causa de fondo, con fuentes: [`01-por-que-todo-se-ve-igual.md`](01-por-que-todo-se-ve-igual.md)
→ Los 8 checks del gate, uno por uno: [`../skills/design-audit/references/checklist.md`](../skills/design-audit/references/checklist.md)
