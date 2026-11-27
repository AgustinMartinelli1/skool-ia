# Anatomía de un prompt de UI que sí funciona

La razón por la que un prompt genera UI que no parece de IA es la **especificidad
del brief**, no el modelo.

Es fácil de comprobar tú mismo: abre cualquier biblioteca de prompts de UI que se
vendan como "listos para usar" y mira uno de cerca. No son una frase. Son 15 a 30
líneas describiendo layout, tipografía, movimiento y paleta. Nadie está pagando por
un truco de wording; están pagando por el trabajo de decidir.

Este archivo es ese trabajo, hecho gratis y en orden.

---

## El prompt que no funciona

```
Hazme una landing bonita y moderna para mi SaaS de facturación.
```

Once palabras. Tres de ellas —bonita, moderna, SaaS— son instrucciones vacías:
no eliminan ninguna opción. El agente tiene que rellenar unas cuarenta decisiones y
las rellena con la mediana de su corpus. Vas a obtener Inter, indigo, hero centrado,
tres cards con icono y radio 16px en todo, y no porque el modelo sea malo, sino
porque es lo único que le dejaste.

**Regla:** un adjetivo que no elimina opciones no es una instrucción. Es decoración.

---

## Las 6 partes de un prompt que sí funciona

Piénsalo como un embudo: cada parte quita opciones de la mesa.

### 1. Contexto — quién y para qué

Antes de cualquier cosa visual.

```
Producto: sistema de facturación para contadores independientes en México.
Usuario: contador de 45 años, 8 horas al día en pantalla, 40+ clientes,
teclado antes que mouse. Trabaja con montos y RFCs, no con imágenes.
Momento: revisa 30 facturas seguidas al cierre de mes.
```

Sin audiencia, el agente diseña "para todos", que es diseñar para nadie. Y fíjate
que ese párrafo ya decidió cosas: densidad alta, tipografía tabular, atajos de
teclado visibles, cero decoración. No tuviste que pedirlas.

### 2. Postura — números, no adjetivos

Los seis ejes del contrato, del 1 al 5, **cada uno con una frase que lo justifica**.
La frase es lo importante: obliga a decidir en vez de elegir al azar.

```
density: 4        — 40 facturas por pantalla vale más que el aire.
expression: 2     — es una herramienta de trabajo, no una marca que hay que notar.
geometry: 2       — esquinas casi rectas; la precisión es el mensaje.
warmth: 2         — neutro frío. Nadie quiere que su contabilidad sea "amigable".
editoriality: 1   — cero momentos editoriales. Esto es una tabla, no una revista.
materiality: 2    — plano. Sombras solo para indicar elevación real, nunca para adornar.
```

"Que se vea profesional" no es verificable. `density: 4` sí, y sobre todo se puede
**discutir**: alguien puede decirte que 4 es demasiado y esa es una conversación
productiva que "que se vea profesional" te impide tener.

### 3. Tokens — hex, nombres y roles

Nunca nombres genéricos de color. Siempre el hex, siempre un nombre descriptivo y
siempre el rol.

```
Primario   #1B4D3E   "Verde archivo"        acciones, foco, links
Acento     #C25E00   "Naranja sello"        solo alertas y saldos vencidos
Fondo      #FAFAF7   "Papel"                lienzo
Superficie #FFFFFF                          filas de tabla, cards
Borde      #E2E1DB                          separadores; 1px, nunca 2
Texto      #1A1A17 / #6B6B63 / #9A9A92      cuerpo / atenuado / sutil

Tipografía
  body     Söhne — tablas, formularios, UI. avoid_for: titulares grandes.
  mono     Söhne Mono — montos, RFC, folios. tabular-nums obligatorio.
  Dos familias. No hay display: este producto no necesita una voz alta.

Forma      radios: 2px, 4px, 8px. Tres valores, ni uno más.
Espacio    unidad base 4px. Gaps de componente: 4 / 8 / 12 / 20.
```

El nombre descriptivo —"Verde archivo", no "verde oscuro"— es lo que impide que el
modelo lo sustituya por un vecino de la paleta a las tres respuestas.

### 4. Movimiento — duraciones nombradas y props prohibidas

```
Duraciones: instant 80ms · fast 160ms · base 240ms · slow 360ms.
Entradas con ease-out. Salidas con ease-in.
Feedback de interacción: nunca más de 200ms.
Anima solo: transform, opacity, color, background-color, border-color,
            box-shadow, clip-path.
NUNCA animes: width, height, padding, margin, top, left, right, bottom.
Todo respeta prefers-reduced-motion.
En una tabla de 40 filas no hay stagger de entrada. Aparece y ya.
```

La última línea vale por las otras siete: es una decisión de contexto que ninguna
regla general te iba a dar.

### 5. Lo prohibido — el campo más informativo

Lo que **no** se hace informa más que lo que sí. Al agente le queda menos espacio
para improvisar.

```
Prohibido en este proyecto:
- Cualquier hue entre 235 y 285 (indigo/morado por default).
- Gradientes. Ninguno, en ningún lado.
- Emojis como iconos.
- Un cuarto valor de radio.
- Texto centrado fuera del estado vacío.
- Copy con: revolucionario, all-in-one, seamless, potencia, transforma,
  supercharge, cutting-edge, "el futuro de".
- Sombras decorativas. Solo elevación real.
```

### 6. Ambigüedad — qué hacer cuando no sabe

La parte que casi nadie escribe y la que más cambia el resultado en sesiones largas.

```
Si algo no está definido aquí: pregunta. No inventes un token nuevo.
Si necesitas un color que no está en la paleta, propón el hex y espera.
Si un componente no tiene regla, dime cuál usarías y por qué antes de escribirlo.
```

Sin esta parte, el agente rellena el hueco con la mediana y no te avisa. Con ella,
el hueco se vuelve una pregunta — y cada pregunta que te hace es una decisión que
recuperas.

---

## El atajo, cuando ya tienes contrato

Todo lo de arriba es lo que `init.mjs` te deja escrito en `brand.json`,
`voice.json`, `motion.json` y `COMPONENT_RULES.md`. Una vez que existen, el prompt
largo se colapsa en esto:

```
Lee brand.json y COMPONENT_RULES.md antes de escribir cualquier componente.

Construye la vista de listado de facturas: tabla de 40 filas, filtro por
estatus y rango de fechas, selección múltiple, acción masiva de descarga.
Incluye estados de vacío, carga y error.
```

Tres líneas de trabajo, porque las otras treinta ya están en disco y no se
renegocian en cada sesión. Eso es todo el punto de tener un contrato: pagar la
especificidad **una vez**.

---

## Los cuatro errores más caros

**Adjetivos sin consecuencia.** "Moderno", "limpio", "profesional", "elegante". Si
la palabra no elimina ninguna opción, no está haciendo trabajo. Cámbiala por un
número, un hex o una prohibición.

**Referencias sin eje.** "Como Linear" no le dice al agente *qué* de Linear:
¿la densidad? ¿el color? ¿el movimiento? ¿la voz? Una referencia sirve cuando la
acompañas del eje: "densidad como Linear, calidez como Mailchimp".

**Pedirlo todo de un tirón.** Una landing completa en un prompt te da un promedio
de todo. Componente por componente, contra el mismo contrato, te da consistencia
real — y te deja corregir barato.

**No pedir los estados feos.** Vacío, carga, error, deshabilitado, límite excedido,
texto larguísimo, cero resultados. Si no los pides, no existen, y son exactamente
donde tu UI se va a romper frente a un usuario real.

---

## Cómo lo practicas

1. Toma un componente que ya generaste sin contrato.
2. Escribe las 6 partes para ese componente. Diez minutos, a mano.
3. Pídeselo otra vez al agente, en sesión nueva.
4. Corre `node .criterio/scripts/gate.mjs` sobre los dos resultados.
5. Compara. No el gusto: el número de decisiones que **tú** tomaste en cada caso.

Ese número es lo único que separa una UI tuya de la mediana del corpus.
