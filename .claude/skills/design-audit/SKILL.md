---
name: design-audit
description: Audita la UI de un proyecto contra SU PROPIO contrato de diseño (brand.json, voice.json, motion.json, COMPONENT_RULES.md), corre scripts/gate.mjs y traduce cada fallo a lenguaje humano con el fix concreto. Si no hay contrato, propone crearlo. Úsala cuando el usuario diga "revisa la UI", "por qué se ve mal", "esto se ve hecho por IA", "audita el diseño", "checa si respeta la marca", "corre el gate", "revisa antes del deploy", "design audit", "review my UI", "check the design", "does this match the brand".
---

# design-audit

Revisa la interfaz contra el contrato del proyecto, no contra un gusto ajeno.

## En qué se diferencia de otros auditores

Los auditores de diseño que ya existen en el ecosistema juzgan tu código contra **su** criterio: sus reglas, su idea de lo que es una buena interfaz. Son útiles y vale la pena instalarlos.

Esta skill hace otra cosa: juzga tu código contra **el contrato que tú escribiste**. Si tu contrato dice `warmth: 5` y tu botón es azul frío, eso es un fallo aquí aunque el azul esté impecablemente ejecutado. Y al revés: si tu contrato declara `expression: 5` y una regla rota está anotada como deliberada, aquí no es un fallo.

La diferencia importa pedagógicamente: un auditor externo te enseña sus reglas; este te enseña a sostener las tuyas.

## Procedimiento

### Paso 1 — Localizar el contrato

Busca `brand.json`, `voice.json`, `motion.json` y `COMPONENT_RULES.md` en la carpeta `brand/` del proyecto y, si no están ahí, en la raíz. Son los dos lugares donde el gate los busca; también acepta una ruta como argumento (`node scripts/gate.mjs ./mi-app`).

**Si no hay contrato**, para aquí. No improvises un criterio propio y no audites contra la nada. Di exactamente esto:

> No encuentro un contrato de diseño en este proyecto. Sin contrato solo puedo darte mi opinión, que es justo lo que produce el problema que quieres arreglar. ¿Creamos uno? Son 8 preguntas y unos 5 minutos.

Y ofrece pasar a la skill `design-contract`. Si el usuario insiste en una revisión sin contrato, dale un diagnóstico corto (paleta detectada, familias detectadas, cuántos radios distintos, si hay transiciones sobre propiedades de layout) y márcalo claramente como **observación, no auditoría**.

**Si el contrato está incompleto** (existe `brand.json` pero falta `motion.json`, por ejemplo), audita lo que se pueda y reporta lo que falta como el primer hallazgo.

### Paso 2 — Correr el gate

```bash
node scripts/gate.mjs
```

Exit 0 significa que los ocho checks pasan. Exit 1 significa que alguno falló —o que no encontró contrato— y la salida dice qué. Siete de los ocho checks leen el contrato; solo `animated_props_safe` lee el código del proyecto.

Con `--json` la misma corrida sale como JSON, útil si quieres procesar los resultados en vez de leerlos.

Corre el gate **siempre**, aunque el usuario solo haya pedido "una opinión". El gate es la parte objetiva; tu lectura es la parte interpretativa. No las mezcles.

Si `scripts/gate.mjs` no existe en el proyecto (por ejemplo, el usuario copió solo el contrato), dilo y haz la revisión manual siguiendo `references/checklist.md`, que contiene los mismos ocho checks descritos para hacerlos a ojo.

### Paso 3 — Traducir cada fallo

Esta es la parte que hace útil la skill. La salida cruda de un gate es un código y una ruta; nadie aprende de eso.

Por cada fallo entrega **exactamente cuatro cosas**, en este orden:

1. **Qué encontró** — el hallazgo concreto, con archivo y línea si la hay.
2. **Qué regla de tu contrato rompe** — citando el campo literal, por ejemplo `validation.max_radius_values: 3`. Sin esta línea, el usuario cree que es tu opinión.
3. **Por qué esa regla existe** — una sola frase. Es lo único que hace que la próxima vez no vuelva a pasar.
4. **El fix** — concreto, aplicable, con el valor exacto. No "considera reducir los radios", sino "cambia los cinco radios distintos a `radius_sm: 4px` para controles, `radius_md: 10px` para tarjetas, `radius_lg: 20px` para superficies grandes".

Ejemplo del formato:

> **`max_radius_values`: 6 valores distintos en `tokens.shape`** (4, 6, 8, 10, 12, 16)
> Rompe `validation.max_radius_values: 3` de tu `brand.json`.
> Tres radios con función distinta se leen como sistema; seis se leen como que nadie decidió.
> Fix: colapsa a `radius_sm: 4` para controles, `radius_md: 10` para tarjetas y `radius_lg: 16` para superficies grandes, y borra los tres sobrantes. La diferencia entre 10 y 12 no la ve nadie; el desorden sí se siente.

### Paso 4 — Priorizar

No entregues quince hallazgos planos. Ordénalos en tres bloques:

- **Bloquea el deploy** — contraste por debajo de 4.5:1, foco de teclado eliminado, acciones destructivas sin confirmación, color como único portador de significado. Son fallas de acceso, no de gusto.
- **Rompe el contrato** — los fallos del gate que no son de accesibilidad.
- **Mejora el criterio** — lo que el gate no puede medir: jerarquía débil, simetría por default, estados vacíos ausentes, copy que promedia. Aquí va tu lectura, y aquí dices que es tu lectura.

Máximo cinco hallazgos en el tercer bloque. Un reporte de treinta puntos no se aplica.

### Paso 5 — Ofrecer arreglar

Ofrece aplicar los fixes de los dos primeros bloques directamente. Antes de tocar código:

- Nunca cambies el contrato para que el código pase. Si el código dice 6 radios y el contrato dice máximo 3, se arregla el código. La única excepción es que el usuario decida conscientemente cambiar la regla, y entonces se cambia el contrato, se anota el porqué en `generation_notes`, y se vuelve a correr el gate.
- Después de aplicar, corre el gate otra vez y muestra el resultado. Una auditoría que no termina en exit 0 no terminó.

### Paso 6 — Cerrar

Cierra con tres líneas: cuántos checks pasan de ocho, qué queda pendiente, y qué regla del contrato conviene revisar si el mismo fallo ya apareció dos veces.

Un fallo repetido no es descuido del agente: es una regla mal escrita en el contrato. Dilo.

## Los 8 checks del gate

Detalle completo en `references/checklist.md`.

| # | Check | Lee | Falla cuando |
|---|---|---|---|
| 1 | `forbidden_colors` | contrato | `tokens.colors.primary` o `accent` está en `anti_slop.forbidden_colors[]` |
| 2 | `restricted_hues` | contrato | el hue de `tokens.colors.primary` cae en `anti_slop.restricted_hue_range_hsl` sin excepción declarada |
| 3 | `max_fonts` | contrato | hay más familias únicas en `tokens.typography` que `validation.max_fonts` |
| 4 | `max_radius_values` | contrato | hay más valores distintos de radio en `tokens.shape` que `validation.max_radius_values` |
| 5 | `contrast_body` | contrato | `tokens.colors.text` sobre `background` da menos de `validation.min_contrast_body` |
| 6 | `archetype_coherence` | contrato | el arquetipo de `brand.json` contradice `voice.tone_axes` (por ejemplo *Sage* con `hype` arriba de 1) |
| 7 | `animated_props_safe` | **código** | hay una `transition` sobre una prop de `motion.unsafe_props` en algún `.css`, `.tsx` o `.jsx` |
| 8 | `anti_slop_patterns` | contrato | `anti_slop.forbidden_patterns[]` tiene menos de 7 entradas |

Ojo con lo que el gate **no** hace, porque es lo que más se asume de más: no valida que existan los cuatro archivos como un check aparte (si falta `brand.json`, cada check que lo necesita falla por su cuenta, y si no hay contrato el gate sale con 1 antes de correr nada); no lee `COMPONENT_RULES.md`; no cuenta cuánto se usa el primario en el CSS; no busca `avoid_words` en el copy; y no revisa duraciones ni `prefers-reduced-motion`. Todo eso es revisión manual y va en el bloque tres.

## Reglas duras

- **No inventes reglas.** Si algo te parece feo y no está en el contrato, va en el bloque tres etiquetado como tu lectura, nunca como fallo.
- **No cambies el contrato para que el código pase.**
- **No reportes sin correr el gate.** Y no reportes solo el gate: los checks 1 a 8 no ven jerarquía ni estados vacíos.
- **Cita el campo literal** en cada fallo. Es lo que convierte una discusión de gustos en una de cumplimiento.
- **No compares con otros productos.** "Se parece a un dashboard de startup" no es un hallazgo; "tu contrato dice `expression: 4` y toda la interfaz está en grises con el primario solo en un botón" sí lo es.

## Referencias

- `references/checklist.md` — los 8 checks en detalle, cada uno con su umbral, su fallo típico y su fix, más la lista de revisión manual para lo que el gate no puede medir.
