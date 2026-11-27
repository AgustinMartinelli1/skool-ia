# Presets y arquetipos

## Los 6 ejes

Todos van de 1 a 5. Sustituyen a los adjetivos. Un número se discute; "moderno" no.

| Eje | 1 | 5 |
|---|---|---|
| `density` | aire abundante, poco por pantalla | compacto, mucha información por pantalla |
| `expression` | neutro, callado, se quita del camino | expresivo, con voz, se hace notar |
| `geometry` | orgánico, redondeado, blando | geométrico, recto, anguloso |
| `warmth` | frío (azules, grises azulados, blanco clínico) | cálido (ámbar, terracota, papel, crema) |
| `editoriality` | interfaz de producto, el chrome manda | editorial, la tipografía y el ritmo de lectura mandan |
| `materiality` | plano absoluto, sin profundidad | material: sombra, grano, textura, capas |

Dos confusiones comunes que tienes que desambiguar en la entrevista:

- **`density` no es `expression`.** Una pantalla puede estar apretada y ser callada (Figma) o tener mucho aire y gritar (una landing de moda).
- **`materiality` no es `editoriality`.** Papel con grano es materiality alta; columnas, cintillos y jerarquía tipográfica fuerte es editoriality alta. Monocle tiene editoriality 5 y materiality 2.

---

## Los 5 presets

Las marcas se citan como **referencia de dirección visual**, no como plantilla a copiar. Sirven para que el usuario entienda de qué estás hablando en tres segundos.

### 1. `tech-utility` — referencia: Linear, Vercel

| Eje | Valor |
|---|---|
| density | 4 |
| expression | 2 |
| geometry | 4 |
| warmth | 1 |
| editoriality | 2 |
| materiality | 2 |

**Cuándo:** herramientas para gente técnica, dashboards, infraestructura, developer tools. El producto tiene que verse rápido y competente antes que simpático.

**Se siente así porque:** poco radio, contraste alto, una sola familia bien graduada, casi nada de color fuera de los estados. El color se gana el derecho de aparecer.

**Riesgo:** es el preset más cercano a la mediana del corpus. Si eliges este, los anti-patrones de `anti-patterns.md` te importan el doble, porque el margen entre "sobrio" y "genérico" es angosto.

### 2. `editorial-monocle` — referencia: Monocle

| Eje | Valor |
|---|---|
| density | 2 |
| expression | 3 |
| geometry | 4 |
| warmth | 3 |
| editoriality | 5 |
| materiality | 2 |

**Cuándo:** contenido largo, marca personal, medios, portafolios, cualquier cosa donde leer sea la acción principal.

**Se siente así porque:** la tipografía es el diseño. Medida de línea controlada, jerarquía de tres niveles clara, márgenes generosos, casi ningún borde. Las cajas se sustituyen por espacio.

**Riesgo:** sin disciplina de medida de línea y de escala tipográfica, colapsa en "documento de Word con buena fuente".

### 3. `warm-soft` — referencia: Mailchimp

| Eje | Valor |
|---|---|
| density | 2 |
| expression | 4 |
| geometry | 1 |
| warmth | 5 |
| editoriality | 3 |
| materiality | 3 |

**Cuándo:** productos para no técnicos, salud, educación, comunidad, onboarding largo. Cuando el usuario llega con miedo a equivocarse.

**Se siente así porque:** radios amplios, paleta cálida, ilustración con personalidad, copy que habla como persona. La calidez del copy y la de la paleta tienen que ir juntas o suena falso.

**Riesgo:** infantilizar. Calidez no es condescendencia; revisa `voice.json` con más cuidado que la paleta.

### 4. `precision-tool` — referencia: Figma, Raycast

| Eje | Valor |
|---|---|
| density | 5 |
| expression | 2 |
| geometry | 3 |
| warmth | 2 |
| editoriality | 1 |
| materiality | 3 |

**Cuándo:** herramientas de uso diario e intensivo. Paneles, editores, consolas, cualquier cosa con atajos de teclado.

**Se siente así porque:** todo es pequeño y legible a la vez, los controles están agrupados por función, hay capas reales (paneles, popovers, overlays) y el foco de teclado es visible siempre.

**Riesgo:** ilegible a los 40 años del usuario. Densidad 5 obliga a contraste alto y a números tabulares en cualquier dato.

### 5. `loud-experimental` — referencia: MSCHF

| Eje | Valor |
|---|---|
| density | 3 |
| expression | 5 |
| geometry | 5 |
| warmth | 3 |
| editoriality | 4 |
| materiality | 4 |

**Cuándo:** campañas, lanzamientos, marcas que compiten por atención y no por confianza. Vida útil corta y deliberada.

**Se siente así porque:** rompe reglas a propósito y de forma consistente. Escala tipográfica brutal, color plano saturado, contornos duros, decisiones que se notan.

**Riesgo:** es el único preset donde "romper la regla" es la regla, y por eso es el que más disciplina exige. Si rompes al azar, no es experimental: es descuidado. Escribe en `generation_notes` **cuál** regla se rompe y **cuál** se respeta pase lo que pase (contraste y foco de teclado nunca se negocian).

---

## Cómo ajustar sin romper el preset

- Máximo dos ejes movidos, máximo un punto cada uno. Los presets están calibrados como conjunto.
- Si el usuario quiere mover tres o más, no está ajustando: está en el preset equivocado. Vuelve a proponer.
- `warmth` y `geometry` suelen moverse juntos hacia arriba. Un producto muy cálido y muy anguloso se lee como contradicción, salvo que sea deliberado y esté anotado.
- `density` alta obliga a contraste alto. Si subes `density`, revisa el contraste otra vez.

---

## Los 12 arquetipos, traducidos a UI

La columna que importa es la tercera. La teoría no diseña nada; el comportamiento prohibido sí.

| Arquetipo | Promesa | Traducción a UI | No hace nunca |
|---|---|---|---|
| **Innocent** (Inocente) | simplicidad y confianza | paleta clara, formas suaves, copy sin jerga, un solo camino visible | urgencia artificial, cuentas regresivas, letra chiquita |
| **Explorer** (Explorador) | libertad y descubrimiento | mapas, fotografía a sangre, navegación no lineal | flujos de un solo carril, modales que bloquean |
| **Sage** (Sabio) | verdad y entendimiento | densidad de información alta, tablas, citas, fuentes visibles | signos de exclamación, promesas sin dato, `hype` alto |
| **Hero** (Héroe) | superación y logro | jerarquía fuerte, CTA grande y único, progreso visible | ambigüedad en el siguiente paso, decoración sin función |
| **Outlaw** (Forajido) | ruptura de reglas | contraste extremo, tipografía que incomoda, layouts asimétricos | tono corporativo, sellos de confianza genéricos |
| **Magician** (Mago) | transformación | transiciones con presencia, revelados, gradientes intencionales | prometer magia y entregar formulario de 12 campos |
| **Lover** (Amante) | intimidad y belleza | fotografía protagonista, tipografía con carácter, mucho aire | densidad alta, UI de tablero de control |
| **Jester** (Bufón) | juego | microinteracciones inesperadas, ilustración, copy con chiste | chistes en errores, pagos o datos sensibles |
| **Caregiver** (Cuidador) | protección | estados vacíos que acompañan, mensajes de error que resuelven, deshacer siempre | acciones destructivas sin confirmación ni deshacer |
| **Creator** (Creador) | expresión | lienzo grande, chrome que desaparece, personalización real | encerrar al usuario en plantillas |
| **Ruler** (Gobernante) | control y orden | rejilla estricta, jerarquía formal, paleta corta y disciplinada | improvisar un token nuevo, mezclar familias |
| **Everyman** (Hombre común) | pertenencia | lenguaje llano, defaults sensatos, cero jerga | elitismo tipográfico, precios ocultos |

### Cómo se usa el arquetipo en el contrato

```
"archetype": {
  "primary": "Sage",
  "secondary": "Everyman",
  "ui_translation": "Explica antes de vender. La pantalla puede estar llena si cada dato se gana el lugar.",
  "allowed_behaviors": ["mostrar la fuente del dato", "tablas densas", "notas al pie"],
  "forbidden_behaviors": ["signos de exclamación", "urgencia artificial", "adjetivos sin número detrás"]
}
```

**Coherencia que el gate revisa.** Solo cinco arquetipos tienen regla numérica implementada, y se verifican contra `voice.tone_axes`:

| Arquetipo | Exige |
|---|---|
| `Outlaw` | `provocation` >= 4 |
| `Sage` | `hype` <= 1 |
| `Creator` | `hype` <= 2 |
| `Caregiver` | `warmth` >= 4 |
| `Lover` | `warmth` >= 4 |

Un *Sage* con `hype` en 3 ya es una contradicción declarada: o baja el `hype` o cambia el arquetipo. Las dos cosas a la vez producen un producto que no se cree a sí mismo.

Los otros siete arquetipos pasan el check porque no tienen regla asociada, no porque cualquier voz les quede. Un *Ruler* con `hype` en 5 es igual de incoherente; simplemente ahí el que lo detecta eres tú, no el script.

**Excepción del rango de tono restringido:** el rango HSL `[235, 285]` está prohibido por defecto para el color primario. Se levanta de dos maneras, las dos explícitas: que `brand.archetype.primary` sea *Magician*, o que `brand.archetype.allowed_behaviors[]` incluya `purple_as_primary`. En ambos casos el usuario lo confirma y queda anotado en `generation_notes`. Que tu arquetipo sea *Magician* no obliga a usar violeta; solo permite discutirlo.
