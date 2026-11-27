# 03 — Design tokens en 3 niveles

Un design token es una decisión de diseño con nombre, guardada una sola vez y distribuida a todas las plataformas.

El trabajo arranca en 2014 en Salesforce —el repo `salesforce-ux/theo` se creó el 19 de febrero de 2014, y el Lightning Design System se lanzó públicamente en 2015—. **Jina Anne acuñó el término**; Jon Levine fue el colaborador de ingeniería con quien lo implementó y lo lanzó. Ojo con esa distinción: es coautoría de la implementación, no del término. El problema que resolvían era muy concreto: el mismo azul definido a mano en cinco codebases distintas —iOS, Android, web, partners— derivando lentamente unas de otras hasta que ya no eran el mismo azul.

Hoy existe un formato de intercambio: el **Design Tokens Format Module 2025.10**, publicado el 28 de octubre de 2025. Es una **especificación del Community Group del W3C**, no un estándar W3C — el propio documento dice *"It is not a W3C Standard nor is it on the W3C Standards Track"*. Es un Community Group Report. Llamarlo estándar es el error que alguien te corrige en el chat.

## Los tres niveles

Esto es lo importante y es una convención de la industria, no invento de nadie en particular.

```css
/* Nivel 1 — PRIMITIVOS. Existen. No significan nada. */
--amber-500: #E0A458;
--stone-950:  #1C1917;

/* Nivel 2 — SEMÁNTICOS. El propósito. Aquí, y SOLO aquí, se rebrandea o se hace theming. */
--color-primary:    var(--amber-500);
--color-background: var(--stone-950);

/* Nivel 3 — COMPONENTE. La pared específica. */
--button-bg-primary: var(--color-primary);
--card-border:       var(--color-border);
```

El valor está en la indirección. Un ejemplo real de las consecuencias:

- **Sin capa semántica:** quieres cambiar el acento de ámbar a verde. Es un find-and-replace de `--amber-500` en 200 archivos, y algunos usos de ámbar no eran el acento — eran el color de "warning". Rompes cosas.
- **Con capa semántica:** cambias una línea. `--color-primary: var(--green-500);`. Los primitivos no se mueven. Los componentes tampoco.

Modo oscuro es el mismo argumento. Sólo el nivel 2 tiene una versión dark. Los primitivos son constantes físicas de tu paleta y los tokens de componente heredan sin enterarse.

## Cómo nombrarlos para que el agente no invente

Tres reglas que salvan más tiempo que cualquier otra cosa en este documento:

1. **Los primitivos se nombran por lo que son**, nunca por dónde se usan. `--amber-500`, no `--color-cta`.
2. **Los semánticos se nombran por el rol**, nunca por el color. `--color-danger`, no `--color-red` — el día que danger sea naranja, el nombre no miente.
3. **Nombra el color con descripción humana en `brand.json`**, no sólo el hex. "Ámbar de fragua `#E0A458`" en vez de "naranja". Un modelo que lee "naranja" siente permiso para usar un naranja vecino. Un modelo que lee "Ámbar de fragua #E0A458" no.

Y una regla numérica que no se discute: **máximo tres valores de radio** en todo el proyecto, **máximo dos familias tipográficas**. No son estéticas, son restricciones que el gate verifica.

## Tailwind v4: `@theme` vs `:root`

En Tailwind v4 la configuración del tema se mueve de `tailwind.config.js` a CSS puro con la directiva `@theme`. La documentación oficial usa literalmente el vocabulario de tokens: llama design tokens a color, spacing, tipografía y motion, y "theme variables" al lugar donde los guardas.

```css
@import "tailwindcss";

@theme {
  --color-primary-500: oklch(59.59% 0.24 255);
  --font-display: "Instrument Serif", serif;
  --spacing-md: 1rem;
}
```

La diferencia conceptual, que es donde casi todos se tropiezan: **las theme variables no son sólo custom properties de CSS. Además le ordenan a Tailwind GENERAR las clases utilitarias correspondientes** — `bg-primary-500`, `font-display`, `p-md`.

De ahí sale la regla que debes memorizar:

> **`@theme` si quieres que el token tenga clase utilitaria. `:root` si no.**

En la práctica, mapeado a los tres niveles:

```css
/* Nivel 1 y 2 → @theme: quieres bg-primary, text-muted, rounded-card */
@theme {
  --color-primary: #E0A458;
  --color-surface: #1C1917;
  --radius-card: 0.75rem;
}

/* Nivel 3 → :root: son plomería interna de un componente.
   No quieres una clase `bg-button-bg-primary` contaminando el autocompletado. */
:root {
  --button-bg-primary: var(--color-primary);
  --button-bg-primary-hover: color-mix(in oklch, var(--color-primary) 88%, black);
}
```

Si metes todo en `@theme`, Tailwind genera cientos de utilidades que nadie va a usar y el agente empieza a escribir `class="bg-button-bg-primary"` en un `div` cualquiera, porque existe. Existir es permiso.

Verifica la sintaxis contra la documentación oficial de v4 antes de comprometerte: sigue iterando.

## Un dato que conecta las dos mitades

El release DTCG 2025.10 son **tres módulos** —Format, Color y Resolver—, y es el módulo **Color** el que estandariza los espacios de color modernos: Display P3, Oklch y todo CSS Color Module 4. (El theming vive en Resolver, no en Format: es el otro lugar donde se equivoca casi todo el mundo.) Tailwind v4 usa Oklch en sus ejemplos. Es la misma ola técnica llegando a los dos lados del puente, y por eso `tokens.mjs` de este repo emite Oklch cuando puede.

Nota de higiene histórica: **Theo**, la herramienta original de Salesforce que compilaba tokens a SCSS, XML de Android y JSON de iOS, está **archivada** — su última versión es de junio de 2022. El equivalente vivo hoy es **Style Dictionary**.

→ Sigue con [04 — Anatomía de una skill](04-anatomia-de-una-skill.md).
