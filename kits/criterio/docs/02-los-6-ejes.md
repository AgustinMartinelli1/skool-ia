# 02 — Los 6 ejes

El problema de "que se vea profesional pero con personalidad" es que no se puede verificar. No hay forma de que un script te diga si lo cumpliste, y no hay forma de que un agente sepa si se pasó.

Los 6 ejes reemplazan todos esos adjetivos por seis números del 1 al 5. Un humano los puede discutir. Una máquina los puede leer. Y cada uno tiene consecuencia directa en CSS, que es la única prueba de que el eje sirve para algo.

## Los ejes

### `density` — cuánto aire hay

**1** = espacioso, editorial, mucho respiro. **5** = denso, tipo terminal o Bloomberg.

Consecuencia: la unidad base de espaciado y la escala de secciones. Density 1 te da secciones con `padding-block: 8rem`. Density 5 te da `2rem` y filas de tabla de 32px de alto.

Regla: si tu producto es una herramienta que la gente usa ocho horas al día, density baja te va a costar scroll y a odiar. Si es una landing que se lee una vez, density alta la hace ilegible.

### `expression` — cuánto se nota que alguien decidió

**1** = neutro, invisible, sistema. **5** = expresivo, opinionado, con firma.

Consecuencia: cuántos elementos "no funcionales" existen. Expression 1 no tiene texturas, ni ilustraciones, ni tipografía display; expression 5 tiene un heading de 96px en una serif rara y un color que no es de una paleta de Tailwind.

Este es el eje que la IA baja a 1 por default. Si no lo subes tú, nadie lo sube.

### `geometry` — qué tan blandas son las esquinas

**1** = todo recto, radio 0. **5** = pastilla, radios grandes, formas orgánicas.

Consecuencia: `radius_sm`, `radius_md`, `radius_lg` y el grosor de borde. Máximo tres valores de radio en todo el proyecto. Esa regla sola mata el "16px en todo" que es el tell más visible de la sección 01.

Geometry 1 con borde de 2px te da neobrutalismo. Geometry 5 con borde 0 te da algo tipo iOS.

### `warmth` — la temperatura del sistema

**1** = frío, azules y grises azulados, clínico. **5** = cálido, cremas, terracotas, ámbar.

Consecuencia: el matiz de los neutrales, que es la decisión más ignorada y más determinante. Un gris de fondo `#F5F5F4` (cálido) contra `#F8FAFC` (slate, frío) cambia la sensación de todo el producto sin tocar ni un componente.

Warmth es también donde peleas contra el índigo. Si tu warmth es 4, un acento en el rango de matiz 235–285 es incoherente y el gate te lo marca.

### `editoriality` — cuánto manda la tipografía

**1** = la tipografía transporta información y ya. **5** = la tipografía es el layout; hay jerarquía de revista, medidas de columna, contraste brutal entre display y body.

Consecuencia: escala tipográfica, `max-width` de párrafo, si existe una fuente display separada de la body. Editoriality 5 sin `max-width: 68ch` en los párrafos es una contradicción que se ve a un metro de la pantalla.

### `materiality` — qué tanto pretende ser algo físico

**1** = plano puro, sin sombra ni profundidad. **5** = sombras, capas, blur, grano, texturas.

Consecuencia: la escala de sombras, si hay `backdrop-filter`, si hay ruido de fondo. Este es el eje donde vive toda la línea histórica: skeuomorfismo, flat, neumorfismo, glassmorphism, neobrutalismo, Liquid Glass. Elegir materiality es elegir un lugar en esa línea, en vez de heredar el promedio.

## Por qué números y no palabras

Tres razones concretas.

**1. Obligan a decidir.** No puedes poner 5 en los seis ejes. Density 5 con editoriality 5 no existe; una revista densa es un periódico y un periódico es otra cosa. La tensión entre ejes es la que produce una dirección real en vez de una lista de deseos.

**2. Son verificables.** `gate.mjs` puede leer `geometry: 2` y fallar si encuentra cuatro valores de radio distintos en tu CSS. No puede hacer nada con "esquinas modernas".

**3. Son discutibles con un cliente.** "Le subimos expression de 2 a 4" es una conversación de treinta segundos. "Que se vea con más personalidad" es una junta de una hora.

## La regla de la frase

Cada eje lleva su número **y una frase de justificación**. No opcional.

```
expression: 4 — "Compite contra bancos. Si se ve como banco, perdimos."
density: 2 — "Se usa una vez al mes para tomar una decisión cara. Que respire."
```

Sin la frase, eliges números al azar y el agente no sabe qué hacer cuando el contrato no cubre un caso. Con la frase, sí: extrapola desde el porqué.

## Los 5 presets

`presets/presets.json` trae cinco combinaciones ya resueltas con marcas de referencia, para que no arranques de cero: tech-utility (Linear, Vercel), editorial (Monocle), warm-soft (Mailchimp), product-tool (Figma, Raycast) y expressive (MSCHF). Elige el más cercano y mueve dos ejes. Eso es suficiente para dejar de verte como todos.

→ Sigue con [03 — Design tokens en 3 niveles](03-design-tokens-en-3-niveles.md).
