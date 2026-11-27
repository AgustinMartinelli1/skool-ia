# 05 — Vocabulario de UI

La causa raíz número uno de la UI genérica no es el modelo. Es que no sabes cómo se llama lo que quieres.

Cuando pides "un menú bonito", el agente devuelve el promedio estadístico de todos los menús. Cuando pides "un segmented control de tres opciones, con el indicador deslizándose entre ellas", devuelve eso. Es el mismo modelo, la misma temperatura, el mismo día. Cambió el sustantivo.

## El ciclo

1. Ves algo que te gusta.
2. Averiguas cómo se llama.
3. Se lo pides a tu agente **por su nombre**.
4. El output deja de ser genérico.

El paso 2 es el que casi nadie hace. Para eso existe **NameThatUI** (namethatui.com), gratis y sin instalación: describes la cosa en coloquial —"los puntitos debajo del carrusel"— y te devuelve el nombre oficial, el símbolo de API y un brief para pegarle a tu agente. Verifica cada término contra Apple HIG y su documentación de SwiftUI/AppKit/UIKit, contra WAI-ARIA / ARIA APG / WCAG y contra WHATWG HTML / MDN, y mantiene el nombre atado a su plataforma en vez de fingir vocabulario universal. Al verificarlo tenía 71 elementos (32 de macOS, 39 de web).

La skill `ui-vocabulary` de este repo hace lo mismo, offline y en español.

## Glosario mínimo

Los que más se piden mal, con el nombre que sí funciona en un prompt.

| Lo que dices | Cómo se llama | Qué pedir exactamente |
|---|---|---|
| "los puntitos del carrusel" | **pagination dots** / page indicator | "page indicator de N puntos, el activo se ensancha a pastilla" |
| "el menú de la izquierda" | **sidebar** / navigation rail | "sidebar colapsable a rail de 64px con solo íconos" |
| "el cuadrito que sale al pasar el mouse" | **tooltip** | "tooltip con 400ms de delay de entrada, 0ms entre tooltips vecinos" |
| "el globito con el número" | **badge** / notification dot | "badge numérico, tabular-nums, corta en 99+" |
| "la ventanita de abajo que sale y se va" | **toast** / snackbar | "toast que entra desde abajo, 4s, con acción de deshacer" |
| "el menú de tres puntos" | **overflow menu** (trigger: kebab) | "overflow menu con kebab, agrupado, destructivo hasta abajo separado" |
| "el botón de encendido" | **toggle** / switch | "switch, no checkbox: aplica de inmediato sin guardar" |
| "las pestañitas conectadas" | **segmented control** | "segmented control de 3, con indicador que se desliza" |
| "la barra de arriba que se queda pegada" | **sticky header** | "sticky header que se compacta a 56px al hacer scroll" |
| "el cajón que sube desde abajo" | **bottom sheet** / drawer | "bottom sheet con snap points en 40% y 90%" |
| "el buscador que sale con Cmd+K" | **command palette** | "command palette con búsqueda fuzzy y grupos" |
| "el esqueleto gris mientras carga" | **skeleton** | "skeleton con la forma real del contenido, sin shimmer" |
| "el textito de abajo del input" | **helper text** / error text | "helper text persistente; el error lo reemplaza, no se apila" |
| "el cuadro de arrastrar archivos" | **dropzone** | "dropzone con estado hover, dragging y rejected" |
| "cuando no hay nada todavía" | **empty state** | "empty state con una acción primaria, sin ilustración" |
| "la miguita de pan" | **breadcrumb** | "breadcrumb con colapso en el medio si pasa de 4 niveles" |
| "el switch de claro/oscuro" | **theme toggle** | "theme toggle de 3 estados: light / dark / system" |
| "la ventana que bloquea todo" | **modal** vs **dialog** vs **alert dialog** | destructivo → "alert dialog", el resto → "dialog" |
| "el menú que se abre al hacer clic" | **dropdown menu** (acciones) vs **select** (valor) | si eliges un valor de formulario es select, no dropdown |
| "cuando se acomoda solo en el celular" | **responsive** / breakpoints | "de 2 columnas a stack en el breakpoint md" |

## Distinciones que valen más que el resto de la tabla

**Modal vs. dialog vs. alert dialog.** Un alert dialog interrumpe y exige decisión; se usa para acciones destructivas y no se cierra al hacer clic afuera. Si le pides "modal" al agente para borrar una cuenta, te da algo que se cierra con Escape y con clic fuera. Pide alert dialog.

**Toggle vs. checkbox.** El toggle aplica el cambio de inmediato. El checkbox marca una intención que se confirma con un botón de guardar. Si tu formulario tiene botón de guardar y usaste toggles, mentiste.

**Dropdown menu vs. select.** El primero dispara acciones. El segundo elige un valor de un formulario. Tienen semántica de accesibilidad distinta y el agente lo hace bien si lo nombras bien.

## Nombra también el estilo

La otra mitad del vocabulario es la estética, y ahí también hay nombres propios: **skeuomorphism**, **flat design**, **neumorphism**, **glassmorphism**, **Liquid Glass**, **web brutalism**, **neobrutalism**, **Y2K**, **Frutiger Aero**. NameThatUI los cataloga en su sección "Name That Vibe" con 3–5 señales concretas de cada uno — por ejemplo neobrutalismo: contornos negros gruesos, sombras duras desplazadas, bloques de color plano saturado.

Ejercicio de cinco minutos que enseña más que cualquier documento: pídele a tu agente el mismo componente en tres estilos nombrados y compáralos contra el default de morado-degradado-Inter. La diferencia no viene del modelo. Viene del sustantivo.

→ Sigue con [06 — Motion que no se siente muerto](06-motion-que-no-se-siente-muerto.md).
