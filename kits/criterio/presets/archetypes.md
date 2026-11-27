# Los 12 arquetipos, traducidos a UI

> **De dónde salen.** Son los doce arquetipos de marca de Margaret Mark y Carol S. Pearson
> (*The Hero and the Outlaw*, 2001), un marco clásico de estrategia de marca. Aquí no interesa
> la teoría: interesa que cada arquetipo **restringe** decisiones concretas de interfaz y de copy.
>
> **Para qué sirve en `criterio`.** El arquetipo es el único campo de `brand.json` que el gate
> cruza contra `voice.json`. No es decoración: si declaras *Sage* y luego pones `hype: 4`,
> el contrato es incoherente y `scripts/gate.mjs` lo detecta. Un arquetipo que no prohíbe nada
> no está haciendo su trabajo.
>
> **Cómo elegir.** Uno primario y uno secundario, nada más. El secundario aporta matiz, no
> contradicción. Si necesitas tres, todavía no decidiste.

---

## Tabla rápida

| Arquetipo | Promesa | Regla dura sobre `voice.json` | Marca conocida |
|---|---|---|---|
| Innocent | Simplicidad y optimismo | `warmth ≥ 4` · `provocation ≤ 2` | Dove |
| Everyman | Pertenencia sin pretensión | `hype ≤ 2` · `technicality ≤ 3` | IKEA |
| Hero | Superar el obstáculo | `directness ≥ 4` | Nike |
| Outlaw | Romper la regla | `provocation ≥ 4` | Harley-Davidson |
| Explorer | Libertad y descubrimiento | `warmth ≤ 3` | Patagonia |
| Creator | Hacer algo que no existía | `hype ≤ 2` | Adobe, Figma |
| Ruler | Control y orden | `provocation ≤ 2` · `hype ≤ 2` | Mercedes-Benz |
| Magician | Transformación | Único con permiso sobre el hue `[235,285]` | Disney |
| Lover | Intimidad y deseo | `warmth ≥ 4` | Chanel |
| Caregiver | Proteger al otro | `warmth ≥ 4` · `provocation ≤ 2` | Johnson & Johnson |
| Jester | Alegría y ligereza | `hype ≤ 3` · `technicality ≤ 3` | Mailchimp |
| Sage | Entender antes de actuar | `hype ≤ 1` | The Economist |

---

## 1. Innocent

**Promesa:** las cosas pueden ser simples y salir bien.

**Traducción a UI:** poco por pantalla, un solo camino visible, cero configuración inicial.
Ilustración por encima de fotografía. Paletas claras, radios amplios. Los estados vacíos son
amables, no instructivos.

**Permite:** onboarding de un solo paso · valores por defecto que funcionan sin tocarlos ·
copy en primera persona del plural.
**Prohíbe:** paneles de ajustes avanzados en primer plano · advertencias en rojo para cosas
reversibles · cinismo o ironía en el copy.

---

## 2. Everyman

**Promesa:** esto es para gente como tú, sin pose.

**Traducción a UI:** convenciones respetadas a rajatabla — el usuario reconoce cada patrón
porque ya lo vio en otro lado. Fotografía de personas reales. Nada de tipografía experimental.
La accesibilidad no es una casilla: es el punto entero.

**Permite:** patrones familiares sin reinventar · precios visibles y explicados ·
lenguaje coloquial.
**Prohíbe:** jerga · exclusividad ("solo para pros") · interfaces que presumen de sí mismas.

---

## 3. Hero

**Promesa:** te doy lo que necesitas para ganar.

**Traducción a UI:** la acción principal es imposible de perder de vista. Progreso visible,
métricas de logro, antes y después. Contraste alto, geometría firme. La interfaz empuja hacia
adelante.

**Permite:** barras de progreso y objetivos · comparativas explícitas · CTA con verbo fuerte.
**Prohíbe:** ambigüedad sobre el siguiente paso · flujos que se ramifican sin recomendación ·
tono tentativo ("quizá quieras…").

---

## 4. Outlaw

**Promesa:** la regla que todos siguen está mal.

**Traducción a UI:** rompe una convención a propósito y la sostiene en todo el producto.
Geometría 5, expression 5, radio 0. Contraste extremo. El copy discute. Es el único arquetipo
donde la fricción deliberada puede ser correcta.

**Permite:** romper la retícula donde hay una razón · nombrar al competidor · humor negro.
**Prohíbe:** ser raro sin criterio (una decisión fuerte, no veinte) · calidez de más ·
pedir disculpas por existir.

---

## 5. Explorer

**Promesa:** hay más afuera y te ayudo a llegar.

**Traducción a UI:** el contenido invita a navegar en vez de completar tareas. Mapas, colecciones,
scroll horizontal legítimo. Fotografía amplia. Paleta terrosa o fría, nunca dulce.

**Permite:** navegación no lineal · descubrimiento por exploración · densidad baja con imagen grande.
**Prohíbe:** embudos cerrados de un solo camino · urgencia artificial · encierro del usuario
en un flujo del que no puede salir.

---

## 6. Creator

**Promesa:** te doy las herramientas; lo que hagas es tuyo.

**Traducción a UI:** densidad alta y aceptable, porque el usuario vive dentro. Atajos de teclado
de primera clase. La interfaz se aparta cuando el usuario trabaja. El producto **nunca** se
atribuye el mérito del resultado.

**Permite:** paneles densos · personalización profunda · lenguaje técnico preciso.
**Prohíbe:** celebrar al usuario ("¡increíble trabajo!") · plantillas presentadas como el
resultado final · `hype` por encima de 2.

---

## 7. Ruler

**Promesa:** aquí hay orden y alguien responde.

**Traducción a UI:** jerarquía visual estricta, retícula sin excepciones, un solo acento.
Nada se mueve más de lo necesario. Permisos, roles y auditoría visibles. La consistencia es
el mensaje.

**Permite:** densidad media-alta · lenguaje formal · trazabilidad de cada acción.
**Prohíbe:** improvisación visual entre pantallas · humor · elementos decorativos sin función.

---

## 8. Magician

**Promesa:** algo se transforma y no tienes que entender cómo.

**Traducción a UI:** el momento del resultado es el centro del diseño y todo lo demás se le
subordina. Transiciones con más presencia que en cualquier otro arquetipo. Profundidad y
materialidad altas.

**Permite:** animaciones de mayor peso narrativo · ocultar la complejidad del proceso ·
**es el único arquetipo con permiso explícito sobre el rango de matiz HSL `[235, 285]`** —
aquí el violeta es una decisión, no la inercia del modelo.
**Prohíbe:** prometer transformación sin mostrarla · esconder también el costo o el riesgo ·
movimiento decorativo que no explique el cambio.

---

## 9. Lover

**Promesa:** esto se siente bien y es para ti.

**Traducción a UI:** materialidad alta, tipografía con carácter, fotografía cuidada.
El detalle importa más que la función bruta. Warmth alto. El espacio en blanco se lee como lujo.

**Permite:** imagen de gran formato · microinteracciones de placer · copy sensorial.
**Prohíbe:** densidad alta · estética de utilidad · lenguaje de eficiencia ("optimiza tu…").

---

## 10. Caregiver

**Promesa:** te cuido, sobre todo de tus propios errores.

**Traducción a UI:** densidad baja, confirmaciones antes de destruir, autoguardado visible,
estados vacíos que enseñan el siguiente paso. Los mensajes de error dicen qué pasó y cómo se
arregla, en ese orden. Warmth alto.

**Permite:** deshacer en todo lo reversible · recordatorios · tono cálido y directo a la vez.
**Prohíbe:** urgencia artificial (temporizadores, "quedan 2 lugares") · gamificación (rachas,
insignias, confeti) · upsell dentro de un flujo sensible · culpar al usuario en un error.

---

## 11. Jester

**Promesa:** esto puede ser ligero.

**Traducción a UI:** sorpresas pequeñas en lugares de baja consecuencia — estados vacíos,
404, confirmaciones — y absoluta seriedad en los de alta consecuencia. Color saturado,
ilustración con personalidad.

**Permite:** copy con humor en momentos de espera o error leve · ilustración protagonista ·
microinteracciones juguetonas.
**Prohíbe:** humor en pantallas de pago, borrado o datos sensibles · chistes que envejecen ·
humor que le cuesta un segundo extra al usuario que tiene prisa.

---

## 12. Sage

**Promesa:** entiende antes de decidir.

**Traducción a UI:** el contenido manda y la interfaz desaparece. Tipografía de lectura larga
impecable, editoriality alta, materiality baja. Los datos se muestran con su fuente. Nada
de exclamaciones.

**Permite:** texto largo como elemento principal · tablas y notas al pie · lenguaje preciso
y técnico.
**Prohíbe:** `hype` por encima de 1 · afirmaciones sin respaldo · adjetivos donde cabe un número ·
CTA que apuran la decisión.

---

## Cómo lo verifica el gate

`scripts/gate.mjs` cruza `brand.json.archetype.primary` contra `voice.json.tone_axes` con la
tabla de reglas duras de arriba. Ejemplos de fallo real:

- Arquetipo **Sage** con `hype: 3` → falla. El Sage argumenta, no promete.
- Arquetipo **Caregiver** con `warmth: 2` → falla. Cuidar en frío no es cuidar.
- Arquetipo **Outlaw** con `provocation: 1` → falla. Un Outlaw que no incomoda a nadie no
  es un Outlaw, es un Everyman con tipografía rara.
- Color primario con matiz HSL en `[235, 285]` y arquetipo distinto de **Magician** → falla.

> Ese es el salto que enseña este archivo: el gate no valida valores sueltos, valida
> **coherencia entre dos archivos**. Puedes tener un `brand.json` impecable y un `voice.json`
> impecable, y aun así estar contando dos historias distintas.
