# Checklist de auditoría

Dos partes. La primera son los ocho checks que `scripts/gate.mjs` ejecuta y que puedes reproducir a mano si el script no está. La segunda es lo que ningún script puede medir y por eso te toca a ti.

---

# Parte 1 — Los 8 checks del gate

Todos son binarios. Pasan o no pasan. `gate.mjs` sale con 0 si los ocho pasan y con 1 si alguno falla o si no encuentra contrato.

Siete de los ocho leen el contrato (`brand.json`, `voice.json`, `motion.json`). Solo el séptimo lee el código del proyecto. Esto importa cuando traduces un fallo: casi siempre lo que se arregla es un campo del JSON, no un componente.

El gate busca el contrato en `brand/` y, si no está ahí, en la raíz. También acepta una ruta: `node scripts/gate.mjs ./mi-app`.

---

## 1. `forbidden_colors`

**Qué revisa.** Que `tokens.colors.primary` y `tokens.colors.accent` no sean ninguno de los hex listados en `anti_slop.forbidden_colors[]`. Si el contrato no trae la lista, el gate usa por defecto los tres morados de la mediana: `#6366F1`, `#8B5CF6`, `#A855F7`.

**Falla típica.** El contrato se escribió rápido y el primario quedó en el hex que el modelo propuso solo.

**Fix.** Elige el hex desde la marca, no desde el default. Si no sabes cuál, toma el preset de `presets/presets.json` más cercano a tu posicionamiento y parte de ahí.

**Por qué existe.** Es la comprobación más barata que existe: tres hex literales que aparecen en una cantidad desproporcionada de interfaces generadas.

---

## 2. `restricted_hues`

**Qué revisa.** Convierte `tokens.colors.primary` a HSL y verifica que su tono no caiga dentro de `anti_slop.restricted_hue_range_hsl`, por defecto `[235, 285]`. Solo mira el primario, no toda la paleta.

**La excepción, tal como está implementada.** El check pasa aun dentro del rango si `brand.archetype.primary` es `Magician`, o si `brand.archetype.allowed_behaviors[]` incluye `purple_as_primary`. Cualquiera de las dos vale, y las dos son declaraciones explícitas: nadie cae en ellas por accidente.

**Falla típica.** El primario es un índigo o un violeta saturado, que es exactamente el default estadístico.

**Fix.** Mueve el tono fuera del rango, o declara la excepción y anota el porqué en `generation_notes`. Una excepción sin justificación escrita se vuelve a cerrar en la siguiente auditoría.

**Por qué existe.** Es la respuesta técnica al tell de color más reconocible. Un rango numérico no se puede discutir con el agente; un "evita el morado" sí.

**Precisión para cuando alguien pregunte.** El `bg-indigo-500` que se volvió el símbolo del asunto venía de **Tailwind UI**, la librería de componentes de pago, no de Tailwind CSS core. En agosto de 2025 Adam Wathan se disculpó públicamente por haberlo puesto en todos los botones de Tailwind UI cinco años antes.

---

## 3. `max_fonts`

**Qué revisa.** Cuántas familias únicas hay en `tokens.typography`, contra `validation.max_fonts` (2 por defecto). Cuenta superfamilias: "IBM Plex Sans" e "IBM Plex Mono" son una sola decisión, no dos, y el gate las colapsa. De un stack CSS solo cuenta la primera familia; el resto son fallbacks.

**Falla típica.** Una display, una body y una mono de tres familias sin relación entre sí.

**Fix.** Reusa. Display y body suelen poder ser la misma familia con pesos distintos, y una mono de la misma superfamilia no cuenta como segunda. Borra la sobrante de `tokens.typography`, o sube `validation.max_fonts` y escribe por qué.

**Por qué existe.** Cada familia extra es una decisión más que el agente puede tomar mal en la siguiente sesión.

---

## 4. `max_radius_values`

**Qué revisa.** Cuántos valores distintos tienen las claves que empiezan con `radius` en `tokens.shape`, contra `validation.max_radius_values` (3 por defecto).

**Falla típica.** Cinco o seis valores casi iguales. O el caso opuesto y más común: un solo valor en absolutamente todo.

**Fix.** Tres radios con función declarada: `sm` para controles (botón, input, badge), `md` para tarjetas y paneles, `lg` para superficies grandes (modal, hoja, contenedor de sección). Colapsa los que casi coinciden: la diferencia entre 10 y 12 no la ve nadie, el desorden sí se siente.

**Por qué existe.** Es la regla más fácil de verificar y la que más rápido convierte un conjunto de componentes en un sistema. Además es numérica: el agente no puede discutirla.

**Nota.** El gate cuenta los radios **del contrato**, no los del CSS. Contar los del código es revisión manual, y va en la Parte 2.

---

## 5. `contrast_body`

**Qué revisa.** El contraste WCAG 2.x de `tokens.colors.text` sobre `tokens.colors.background`, contra `validation.min_contrast_body` (4.5 por defecto). Solo ese par.

**Falla típica.** Gris claro sobre blanco elegido "porque se ve más elegante", o texto blanco sobre un primario de luminosidad media.

**Fix.** Ajusta la luminosidad **del texto**, no la del fondo. El fondo suele ser la decisión de marca; el texto es el que se acomoda.

**Lo que este check no cubre.** No mira `text` sobre `surface` ni `text_muted` sobre `background`. Verifícalos tú: un color que no llega a 4.5:1 no puede usarse para texto de cuerpo, solo para elementos decorativos, y eso va escrito en `COMPONENT_RULES.md`.

**Por qué existe.** Es la única regla de esta lista que tiene consecuencias legales en varios países, y la única que un usuario puede sentir directamente.

---

## 6. `archetype_coherence`

**Qué revisa.** Cruza `brand.archetype.primary` de `brand.json` contra `voice.tone_axes` de `voice.json`. Las reglas implementadas son cinco:

| Arquetipo | Exige |
|---|---|
| `Outlaw` | `provocation` >= 4 |
| `Sage` | `hype` <= 1 |
| `Creator` | `hype` <= 2 |
| `Caregiver` | `warmth` >= 4 |
| `Lover` | `warmth` >= 4 |

Los otros siete arquetipos no tienen regla numérica asociada y el check pasa. Que pase no significa que sean coherentes: significa que esa coherencia te toca juzgarla a ti.

**Falla típica.** El arquetipo se eligió por cómo suena y la voz se escribió después, sin volver a mirarlo.

**Fix.** No lo resuelvas tú: es una decisión de negocio. Preséntalo como elección binaria —o se mueve el eje de tono, o se cambia el arquetipo— y deja que el usuario elija. Las dos cosas a la vez producen un producto que no se cree a sí mismo.

**Por qué existe.** El arquetipo no es decoración: si no restringe nada, no está haciendo nada.

---

## 7. `animated_props_safe`

**Qué revisa.** Es el único check que lee código. Recorre los archivos `.css`, `.tsx` y `.jsx` del proyecto (saltándose `node_modules`, `dist`, `build`, `.next` y demás), busca declaraciones `transition` y `transition-property`, y falla si alguna toca una propiedad de `motion.unsafe_props`. Por defecto: `width`, `height`, `top`, `left`, `right`, `bottom`, `padding`, `margin`.

Compara token por token, así que `max-width` o `background-color` no producen falsos positivos.

**Falla típica.** Un `transition: all 0.3s ease` que se coló en un componente. `all` es el peor caso posible: incluye todas las propiedades inseguras a la vez.

**Fix.**
- Sustituye animaciones de tamaño por `transform: scale()`. Sustituye animaciones de posición por `transform: translate()`. Para un acordeón, `grid-template-rows` o `clip-path` antes que `height`.
- Nunca `transition: all`. Enumera las propiedades.

**Por qué existe.** Animar propiedades de layout obliga al navegador a recalcular la disposición en cada frame. Es una regla de rendimiento con consecuencia visible: la interfaz se siente pesada aunque los milisegundos sean correctos. Aquí una decisión técnica se vuelve un dato que un script puede verificar, y ese es el punto didáctico completo.

**Lo que este check no cubre.** No revisa duraciones ni curvas, y no verifica que exista un bloque `prefers-reduced-motion`. Eso es revisión manual: duraciones desde las cuatro variables nombradas, feedback de interacción por debajo de 200ms, entrada con `ease-out` y salida con `ease-in`, y `prefers-reduced-motion` respetado siempre.

---

## 8. `anti_slop_patterns`

**Qué revisa.** Que `anti_slop.forbidden_patterns[]` tenga al menos 7 entradas no vacías. Es un check de que el contrato prohíbe algo, no de qué prohíbe.

**Falla típica.** La entrevista se saltó la pregunta de las anti-referencias y el bloque quedó con dos entradas genéricas.

**Fix.** Nombra los defaults que **este** proyecto rechaza, con nombre propio. Siete prohibiciones concretas valen más que cuarenta genéricas: una lista larga se ignora, una lista con nombre se respeta.

**Por qué existe.** Lo que no se hace es más informativo que lo que sí. Un agente con una lista de prohibiciones nombradas produce menos slop que uno con una lista de aspiraciones.

---

## Lo que el gate no revisa y mucha gente asume que sí

Dilo cuando alguien pregunte, porque prometer verificación que no existe es peor que no verificar:

- **No hay un check de integridad del contrato.** Si falta `brand.json`, cada check que lo necesita falla por su cuenta con el mensaje de archivo faltante. Si no hay contrato en ningún lado, el gate sale con 1 antes de correr nada.
- **No lee `COMPONENT_RULES.md`.** Ese archivo es para el agente y para ti.
- **No mide cuánto se usa el primario** en el CSS. `validation.max_primary_color_usage_percent` es una regla del contrato que verificas a ojo: si tapas el botón principal con el dedo y sigues viendo el primario tres veces en pantalla, sobra.
- **No busca `voice.avoid_words[]` en el copy.** Un grep tuyo sobre el texto de la interfaz cubre esto en un minuto.
- **No cuenta radios ni familias en el código**, solo en el contrato.

---

# Parte 2 — Lo que el gate no puede ver

Máximo cinco hallazgos de esta lista por auditoría, y siempre etiquetados como tu lectura, no como fallo del contrato.

## Jerarquía

- ¿Se distingue en qué orden hay que leer la pantalla a un metro de distancia y con los ojos entrecerrados?
- ¿La jerarquía se resuelve con más de una herramienta (tamaño, peso, color, espacio) o solo con tamaño?
- ¿Hay exactamente una acción principal por pantalla?

## Estructura

- ¿El hero está centrado porque se decidió o porque es el default?
- ¿Las features son tres tarjetas idénticas cuando en realidad una importa más que las otras dos?
- ¿Hay íconos que no distinguen nada y solo rellenan hueco?
- ¿Hay tarjetas dentro de tarjetas, o borde y sombra haciendo el mismo trabajo?

## Estados

- ¿Existe estado vacío en cada lista y colección?
- ¿Existe estado de carga, y es un esqueleto con la forma del contenido real o un spinner genérico?
- ¿Los mensajes de error dicen qué hacer después, o solo que algo falló?
- ¿Hay deshacer en las acciones destructivas, o al menos confirmación?

## Coherencia con la postura declarada

Esta es la pregunta central de la auditoría, y la que ningún auditor externo puede hacer:

- El contrato dice `density: 4`. ¿La pantalla está densa o está aireada?
- El contrato dice `warmth: 5`. ¿La paleta se siente cálida o solo tiene un acento naranja?
- El contrato dice `editoriality: 5`. ¿La tipografía manda o hay bordes y cajas por todos lados?
- El contrato dice `materiality: 1`. ¿Hay sombras que no deberían estar?

Cuando encuentres una brecha entre un eje y la implementación, repórtala citando el número. "Tu `warmth` es 5 y tu paleta tiene un solo acento cálido sobre grises azulados" es un hallazgo accionable; "se siente frío" no lo es.

## Accesibilidad más allá del contraste

- Botones de solo ícono con etiqueta accesible.
- Foco de teclado visible en todo lo interactivo; nada de `outline: none` sin sustituto.
- El color no es el único portador de significado en estados y validaciones.
- Áreas táctiles de al menos 44px de lado en móvil.
- Orden de tabulación que sigue el orden visual.

## Voz

El gate no toca el copy. Esta parte es tuya:

- ¿Aparece alguna entrada de `voice.avoid_words[]` en el texto de la interfaz? Un grep lo resuelve en un minuto.
- ¿El copy lo escribió el agente en una sesión donde solo leyó `brand.json` y nunca abrió `voice.json`? Se nota en los adjetivos.
- Cuando encuentres una, **reescribe la frase, no la palabra**. Cambiar "revolucionario" por "innovador" no arregla nada: el problema es que ahí iba un dato. Sustituye el adjetivo por el número que lo respalda.

**Nota sobre `avoid_words`.** Son ejemplos propios del proyecto. Lo que está documentado públicamente es la categoría de vocabulario de plantilla, no cada frase concreta. No presentes una frase específica como "tell documentado" en un README o en clase salvo que tengas la fuente.

---

# Formato del reporte

```
GATE: 6/8

BLOQUEA EL DEPLOY (1)
  [contrast_body] text #8A8A8A sobre background #FFFFFF = 3.45:1
    Rompe validation.min_contrast_body: 4.5 de brand.json
    Es el piso legal de legibilidad en varios países, y se siente directamente.
    Fix: baja tokens.colors.text a #6B6B6B (5.33:1). Ajusta el texto, no el fondo.

ROMPE EL CONTRATO (1)
  [max_radius_values] 6 valores en tokens.shape: 4, 6, 8, 10, 12, 16
    Rompe validation.max_radius_values: 3
    Tres radios con función se leen como sistema; seis, como que nadie decidió.
    Fix: radius_sm 4 para controles, radius_md 10 para tarjetas, radius_lg 16 para
         superficies grandes. Borra los tres sobrantes.

MEJORA EL CRITERIO (2) — lectura, no fallo
  Tu contrato dice editoriality: 5, pero cada sección está dentro de una tarjeta con
  borde. En editorial la separación la hace el espacio, no la caja.
  Ninguna de las tres listas tiene estado vacío.

Si el mismo fallo aparece dos veces seguidas, la regla del contrato está mal escrita,
no el agente distraído.
```
