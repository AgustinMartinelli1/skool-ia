# 06 — Motion que no se siente muerto

El movimiento es el punto más débil del código generado por IA, y también el más fácil de arreglar, porque casi todo se reduce a cuatro números y dos curvas.

Un botón que "salta" en vez de acelerar. Un modal que tarda 500ms donde van 200. El mismo fade-in en absolutamente todo. Nada de eso es un bug — el código corre. Pero se siente muerto, y "muerto" es exactamente el adjetivo que no puedes poner en un ticket.

Este documento lo convierte en datos.

## Las cuatro duraciones

La decisión más dañina en animación es `duration: 500`. Aparece porque medio segundo suena razonable si nunca lo mediste.

```json
"durations_ms": { "instant": 80, "fast": 160, "base": 240, "slow": 360 }
```

- **instant (80ms)** — cambios de color en hover, estados de foco.
- **fast (160ms)** — feedback directo de interacción: press, toggle, tooltip.
- **base (240ms)** — entradas y salidas de elementos: dropdown, popover, toast.
- **slow (360ms)** — transiciones de superficie grande: modal, drawer, cambio de página.

Regla dura: **el feedback de interacción nunca pasa de 200ms.** Arriba de eso, la interfaz se siente lenta aunque sea rápida, porque el usuario ya movió el dedo y la pantalla sigue en camino.

La regla complementaria: **entre más frecuente la acción, más corta la animación.** Un elemento que se abre cuarenta veces por sesión no lleva 360ms. La primera vez es elegante; la décima es un peaje.

## Las curvas: la regla que arregla la mitad de los casos

> **Entrada con ease-out. Salida con ease-in.**

Es contraintuitivo y por eso lo hacen mal. Un elemento que entra debe llegar rápido y frenar suave — el usuario ya lo está esperando, cada milisegundo del arranque es espera pura. Un elemento que sale hace lo contrario: arranca lento y acelera al irse, porque ya no importa.

`ease-in-out` en una entrada es el error más común y produce exactamente esa sensación de pegajoso.

`linear` sólo sirve para movimiento continuo sin principio ni fin: spinners, marquesinas, barras de progreso indeterminadas. Nada más.

Para spring physics: dos parámetros mandan, **stiffness** (qué tan fuerte tira) y **damping** (qué tan rápido se calma). Damping bajo produce rebote; damping alto, un frenado seco. Kinetics (kinetics.colorion.co) es una galería gratuita donde mueves esos dos sliders y ves el resultado en vivo antes de copiar — en tres formatos: CSS, React y un prompt de IA listo para pegar. Nota práctica: sólo hay **dos** sliders; la masa se muestra fija en 1.0 y no es ajustable.

## Qué se anima y qué no

Ésta es una regla de performance que se vuelve dato verificable, y por eso vive en `motion.json`.

```json
"safe_props":   ["transform","opacity","color","background-color",
                 "border-color","box-shadow","clip-path"],
"unsafe_props": ["width","height","padding","margin","top","left","right","bottom"]
```

`transform` y `opacity` los resuelve el compositor y no tocan el layout. `width`, `height`, `top` y compañía disparan reflow en cada frame — el navegador recalcula la posición de todo lo demás sesenta veces por segundo. En un componente aislado no lo notas; en una tabla de 200 filas se cae.

Traducciones concretas:

- No animes `width` para una barra de progreso → anima `transform: scaleX()`.
- No animes `height` para un acordeón → usa `grid-template-rows: 0fr → 1fr`, o `clip-path`.
- No animes `top`/`left` para mover algo → `transform: translate()`.

`gate.mjs` grepea tu CSS y falla con exit 1 si encuentra `transition: width`. No es una sugerencia.

## Cuatro reglas más que caben en una tarjeta

1. **Reveals de texto por línea, con `clip-path`. Nunca por letra.** El reveal letra por letra se ve impresionante en un demo de tres palabras y es ilegible en un párrafo.
2. **Stagger sutil: 0.06s entre elementos, 0.03s si son muchos.** Arriba de 0.1s deja de leerse como un grupo y se lee como una fila de espera.
3. **Un solo movimiento por interacción.** Si el botón cambia de color, se encoge, proyecta sombra y muestra un tooltip al mismo tiempo, no percibes ninguno.
4. **Si no comunica algo, bórralo.** Toda animación responde una de tres preguntas: ¿de dónde vino esto?, ¿a dónde se fue?, ¿mi clic sirvió? Si no responde ninguna, es decoración con costo de performance.

## `prefers-reduced-motion` no es opcional

Hay gente para quien tu parallax produce náusea literal. La regla es simple: bajo `prefers-reduced-motion: reduce`, quitas transform y movimiento, y **conservas** los cambios de opacidad y color, que siguen comunicando estado sin desplazar nada.

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

Esa versión global es la red de seguridad. Lo correcto es hacerlo por componente, conservando lo que informa.

## El contrato

Todo lo anterior vive en `templates/motion.json`: cuatro números de `personality` (energy, elasticity, directionality, restraint), las cuatro duraciones, las curvas en `cubic-bezier` con su equivalente de GSAP, las listas de props seguras e inseguras, el stagger y las reglas en prosa.

Que estén las curvas de CSS y las de GSAP en paralelo enseña lo importante: **el contrato es portable, la implementación no.** Cambias de runtime y el contrato sigue siendo el mismo.

→ Sigue con [99 — Fuentes](99-fuentes.md).
