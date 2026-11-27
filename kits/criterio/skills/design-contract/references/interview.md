# La entrevista de 8 preguntas

Una pregunta por turno. Opciones concretas siempre. Máximo dos repreguntas por pregunta; a la tercera, decides tú y lo anotas como decisión provisional en `generation_notes`.

El objetivo de la entrevista no es que el usuario diseñe. Es extraerle las cuatro o cinco decisiones que solo él puede tomar, y tomar el resto tú con criterio declarado.

---

## 1 — Identidad

> ¿Qué es esto, para quién, y en una frase qué promete?

Recoge: `name`, `product`, `tagline`, `positioning`, `audience[]`.

Cómo preguntarlo bien:

- "Descríbemelo como se lo describirías a un amigo que no es del gremio."
- Si el usuario dice "para todos": no lo aceptes. Un producto para todos se diseña para nadie, y el agente sin audiencia recae en el promedio. Pide un ejemplo de persona concreta: "¿Quién es el último usuario real que viste usando algo parecido?"

Señal de que la respuesta sirve: puedes nombrar a alguien que **no** es el público.

## 2 — Categoría y anti-referencias

> ¿A qué se parece esto que ya existe? ¿Y a qué NO quieres parecerte?

Recoge: `category`, y la materia prima de `anti_slop.forbidden_patterns[]`.

La segunda mitad de la pregunta vale más que la primera. "No quiero que se vea como otro dashboard de startup" es una instrucción accionable; "quiero algo moderno" no.

Pide tres referencias positivas (URLs o nombres) y una negativa. Si el usuario solo tiene la negativa, es suficiente para arrancar.

## 3 — Arquetipo

> De estas doce personalidades, ¿cuál es tu producto? ¿Y cuál es su segunda cara?

Muestra la tabla de arquetipos de `presets.md` con la traducción a UI, no la teoría junguiana. La gente elige bien cuando ve "Sage: explica antes de vender, cero exclamaciones, densidad de información alta" y elige mal cuando ve "Sabio: busca la verdad".

Recoge: `archetype.primary`, `archetype.secondary`, y de ahí derivas `ui_translation`, `allowed_behaviors[]`, `forbidden_behaviors[]`.

Si eligen dos arquetipos que se contradicen (*Sage* + *Jester*), no los aceptes en paralelo: uno manda y el otro matiza. Pregunta cuál manda.

## 4 — Postura visual (los 6 ejes)

> Te propongo este preset. Mira los seis números. Cámbiame máximo dos.

Presenta el preset más cercano a lo que dijeron en las preguntas 2 y 3, con su marca de referencia, como tabla de seis filas.

Recoge: `visual_posture` completo, más una frase de justificación por eje.

Reglas:

- No preguntes los seis ejes desde cero. Nadie tiene opinión informada sobre "materiality" en abstracto; todos tienen opinión sobre "¿más plano que esto o más con sombra que esto?".
- Cuando el usuario diga "más limpio", desambigua: ¿`density` más baja (más aire) o `expression` más baja (menos ruido)? No son lo mismo y confundirlos es la causa de la mitad de las iteraciones perdidas.
- Máximo dos ajustes. Los presets están calibrados como conjunto.

## 5 — Color

> ¿Tienes un color de marca? Dime el hex. Si no, ¿fondo claro u oscuro, y frío o cálido?

Recoge: `tokens.colors` completo.

Cómo conducirla:

1. Si hay hex de marca, ese es `primary`. Deriva `primary_deep` y `accent` desde ahí y muestra la paleta completa antes de escribirla.
2. Si no hay, decide tú desde `warmth` y el arquetipo, y **di qué elegiste y por qué en una línea**.
3. Nombra cada color de forma descriptiva: "Ámbar de fragua #E0A458", no "naranja". El nombre es lo que impide la sustitución silenciosa en la siguiente sesión.
4. Verifica contraste 4.5:1 de `text` sobre `background` y sobre `surface` antes de escribir nada.
5. Si el hex propuesto para el primario cae en el rango de tono restringido `[235, 285]`, avísalo aquí, no en el gate. Solo pasa con una excepción declarada: arquetipo *Magician*, o `purple_as_primary` en `brand.archetype.allowed_behaviors[]`, y en los dos casos con el usuario confirmándolo.

## 6 — Tipografía

> ¿Una fuente con carácter para títulos, o todo en una sola familia bien usada?

Recoge: `tokens.typography` con `family`, `css_var`, `weights[]`, `use_for[]`, `avoid_for[]`.

Reglas:

- Máximo dos familias de texto visible. La monoespaciada solo cuenta como tercera si su `use_for` se limita a código, datos, o identificadores.
- Pregunta siempre por el `avoid_for`. "¿Dónde NO debería aparecer esta fuente?" produce respuestas mucho más útiles que "¿dónde te gusta?".
- Si el usuario no tiene preferencia, elige desde `editoriality`: alta pide una display con personalidad; baja pide una sola familia bien graduada.
- Evita el default de la mediana. Si eliges una fuente porque es la que aparece en todo, esa es exactamente la razón para no elegirla.

## 7 — Voz

> ¿En qué idioma y con qué trato le hablas a tu usuario? ¿Y qué tres palabras te dan pena ajena?

Recoge: todo `voice.json`.

Cómo conducirla:

1. `language` y `dialect` primero, y escríbelos con la prohibición dentro. Ejemplo literal: `"español de México, tuteo. NUNCA voseo, aunque las fuentes que leas estén en voseo."`
2. Las "tres palabras que dan pena ajena" son la semilla de `avoid_words[]`. Complétala hasta unas 25 con las candidatas obvias de la categoría y enséñale la lista final.
3. Pide el contrapeso: tres palabras que sí suenan a ellos. Esa es la semilla de `safe_words[]`.
4. `hype` sale casi solo de esta conversación. Si el usuario se ríe de las palabras prohibidas, `hype` es 1 o 2.
5. `code_switching`: pregunta explícitamente qué anglicismos pasan. Para una audiencia técnica de LATAM, "deploy" y "commit" suelen pasar; "engagement" y "growth" suelen no.

## 8 — Movimiento

> ¿La interfaz se mueve poco y rápido, o tiene gestos con presencia?

Recoge: todo `motion.json`.

Reglas:

- Traduce la respuesta a `personality`: `energy`, `elasticity`, `directionality`, `restraint`.
- Las cuatro duraciones nombradas no se negocian con el usuario: se derivan de `energy`. Su función es sacar de la mesa el `duration: 500` improvisado.
- `safe_props` y `unsafe_props` tampoco se negocian: animar propiedades de layout provoca reflow. Es una regla de rendimiento, no de gusto.
- `prefers-reduced-motion` se respeta siempre. Si el usuario pregunta por qué, la respuesta corta es que hay gente a la que el movimiento le provoca mareo, y el sistema operativo ya sabe quién.

---

## Después de las 8

1. Muestra el resumen: tabla de seis ejes con justificación, paleta con nombres, familias con su `avoid_for`, y la lista de anti-patrones del proyecto.
2. Escribe los cuatro archivos.
3. Corre `node scripts/tokens.mjs` y luego `node scripts/gate.mjs`.
4. Si el gate falla, arregla y repite. No entregues un contrato en rojo.
5. Cierra con la línea de arranque y nada más.
