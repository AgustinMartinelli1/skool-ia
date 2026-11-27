# Checklist de cierre — revisión de UI

El bloque copy-paste que pegas en Claude Code al terminar cualquier build.

Diez preguntas. Todas se contestan con SÍ o NO mirando el código, sin discutir de
gusto. Esa es la idea: una revisión que no depende de que alguien tenga "ojo".

---

## El bloque para pegar

```
Revisa la UI que acabas de escribir contra estas 10 preguntas.
Responde cada una con SÍ/NO y, si es NO, con el fix concreto en una línea.
No reescribas nada todavía: primero el diagnóstico completo.

1.  ¿Cada color que usaste está declarado en brand.json?
    ¿Alguno tiene hue entre 235 y 285?

2.  ¿Cuántas familias tipográficas hay en pantalla?
    ¿Alguna se usó en un contexto que su avoid_for[] prohíbe?

3.  ¿Cuántos valores de border-radius distintos existen en lo que escribiste?
    ¿Más de 3?

4.  ¿El texto de cuerpo pasa 4.5:1 de contraste contra su fondo real
    (el fondo que le queda encima, no el del body)?

5.  ¿Hay jerarquía visual más allá de "texto más grande = título"?
    Nombra qué otro recurso usaste: peso, color, espacio, regla, posición.

6.  ¿Alguna transición anima width, height, padding, margin, top, left,
    right o bottom? Esas causan reflow.

7.  ¿Las entradas usan ease-out y las salidas ease-in?
    ¿Algún feedback de interacción pasa de 200ms?

8.  ¿Existe una regla de prefers-reduced-motion que cubra lo que animaste?

9.  ¿El copy contiene alguna palabra de voice.json avoid_words[]?
    ¿El dialecto coincide con voice.json?

10. ¿Los inputs tienen indicador de campo requerido y estado de error visible?
    ¿Los botones de solo icono tienen aria-label?
```

---

## Por qué cada pregunta

No las memorices. Entiende de dónde salen y vas a poder escribir las tuyas.

### 1. Colores fuera del contrato · hue 235–285

El rango `[235, 285]` en HSL es el indigo/morado que el modelo produce por default.
No porque sea malo, sino porque es lo más común en el corpus con el que se entrenó.
La disculpa pública de Adam Wathan (agosto 2025) por haber hecho que cada botón de
**Tailwind UI** —la librería de pago, no Tailwind CSS core— fuera `bg-indigo-500`
explica el mecanismo.

Un color que no está en `brand.json` es un color que nadie eligió. Suele aparecer
en estados de hover, en bordes y en sombras: los tres lugares donde el agente
improvisa cuando el contrato no llega.

**Excepción legítima:** si tu `archetype` es *Magician*, el morado puede ser una
decisión real. Declárala explícitamente en `anti_slop` y el gate la respeta.

### 2. Cuántas fuentes, y en qué contexto

Dos familias son suficientes casi siempre. Tres ya piden justificación.

Pero el problema más frecuente no es el número: es el **contexto**. Por eso cada
token tipográfico de `brand.json` lleva `use_for[]` y `avoid_for[]`. La mitad del
valor de definir una fuente display está en escribir que **no** va en párrafos de
14px. Sin ese campo, el agente la usa donde le caiga bien.

### 3. Máximo 3 valores de radio

Regla numérica, no estética. Un agente no la puede discutir.

El tell documentado es el `border-radius` uniforme de 16px en todo —botón, card,
input, modal, avatar y badge con el mismo valor—. Cuando todo tiene el mismo radio,
el radio deja de comunicar nada. Tres valores te obligan a decidir qué es pequeño,
qué es mediano y qué es grande, que es una decisión de jerarquía disfrazada de
decisión de forma.

### 4. Contraste 4.5:1 contra el fondo REAL

El detalle está en "real". El agente calcula el contraste contra el fondo del
`body` y se olvida de que ese texto vive dentro de una card elevada, sobre un
gradiente o encima de una imagen. El caso clásico es el texto gris sobre un fondo
de color: pasa el cálculo teórico y falla en pantalla.

4.5:1 es el mínimo de WCAG AA para texto de cuerpo. Es un piso, no una meta.

### 5. Jerarquía más allá del tamaño

El tell es literal: *"any visual hierarchy beyond 'bigger text = header'"* aparece
en la lista de lo que **falta** en las UIs generadas por IA.

El tamaño es la herramienta más obvia y la más barata. Pídele que nombre cuál otra
usó: peso tipográfico, color, espacio en blanco, una regla horizontal, posición en
la retícula, o densidad. Si no puede nombrar ninguna, la jerarquía es plana aunque
los tamaños varíen.

### 6. Props que causan reflow

Esta es la regla que mejor demuestra el punto de todo `criterio`: una preocupación
de performance convertida en **dato verificable**.

- **Seguras** (compositor, no tocan layout): `transform`, `opacity`, `color`,
  `background-color`, `border-color`, `box-shadow`, `clip-path`.
- **Inseguras** (fuerzan reflow en cada frame): `width`, `height`, `padding`,
  `margin`, `top`, `left`, `right`, `bottom`.

`transition: width 300ms` no es una opinión de diseño que se pueda debatir. Es un
recálculo de layout 60 veces por segundo. Se cambia por `transform: scaleX()` y se
acabó la discusión.

`gate.mjs` hace grep de esto en tu CSS y falla con exit 1.

### 7. Dirección de la curva y duración del feedback

Dos reglas, las dos con motivo físico:

- **Entrada con ease-out, salida con ease-in.** Lo que llega desacelera al aterrizar;
  lo que se va acelera al irse. Al revés se siente mal aunque nadie sepa explicar
  por qué. El error más común del código generado por IA es `ease-in` en entradas.
- **Feedback de interacción, nunca más de 200ms.** Un hover o un press de 500ms se
  siente lento porque compite con tu propio movimiento. Las cuatro duraciones
  nombradas de `motion.json` —80 / 160 / 240 / 360— existen precisamente para
  matar el `duration: 500` que el agente pone en todo.

### 8. prefers-reduced-motion

No es una casilla de accesibilidad que se marca al final. Es una preferencia del
sistema operativo que alguien activó porque el movimiento le provoca malestar real.

Si animaste algo, tiene que existir la rama que lo desactiva. `motion.json` declara
la estrategia en `reduced_motion` para que el agente no la improvise cada vez.

### 9. Copy que se delata

Los tells de copy son los que una audiencia no diseñadora reconoce más rápido:
"Build the future of work", "your all-in-one platform", "scale without limits", el
hedging ("may help you", "can potentially") y los superlativos genéricos
("best-in-class", "cutting-edge").

`voice.json` tiene `avoid_words[]` con esas ~25 entradas y `safe_words[]` como
contrapeso — porque prohibir sin ofrecer alternativa no funciona.

La segunda mitad de la pregunta es el dialecto. Si `voice.json` dice español de
México con tuteo, el output no puede salir en voseo porque una de las fuentes que
el agente leyó estaba en voseo. El registro de la fuente no cambia el registro del
output. Es una de las cosas que más rápido se rompe y menos se revisa.

### 10. Estados de formulario y botones de icono

Lo documentado que **falta** en las UIs generadas: indicadores de campo requerido y
validación de input. El agente entrega el estado feliz y nada más — sin error, sin
carga, sin vacío, sin deshabilitado.

Y el `aria-label` en botones de solo icono: un botón cuyo contenido es un SVG es un
botón mudo para un lector de pantalla.

---

## Cómo usar esto en la práctica

**Al terminar un build.** Pega el bloque. Lee el diagnóstico completo antes de
dejar que arregle nada — la lista entera te dice más que cada punto por separado.

**Antes de enseñárselo a un cliente.** Las preguntas 4, 8 y 10 son las que te
ahorran una conversación incómoda.

**Como paso automático.** `node .criterio/scripts/gate.mjs` cubre de forma
determinista las preguntas 1, 2, 3, 4 y 6, y sale con exit 1 si algo falla. Las
otras cinco necesitan que el agente lea el código: para eso está este bloque.

**Lo que este checklist NO cubre.** Composición, jerarquía de información, si el
layout es aburrido, si la idea es perezosa. Diez preguntas binarias atrapan lo
verificable. Lo demás sigue siendo tuyo — y está bien que así sea.
