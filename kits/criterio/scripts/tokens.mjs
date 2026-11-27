#!/usr/bin/env node
/**
 * tokens.mjs — compiles brand.json + motion.json into brand.css.
 *
 * The whole point is the three levels, kept visibly separate:
 *
 *   level 1  primitives  --amber-400: #E0A458;          the value. Means nothing.
 *   level 2  semantic    --color-primary: var(--amber-400);   the purpose.
 *   level 3  component   --button-bg-primary: var(--color-primary);   the wall.
 *
 * Rebranding touches level 2 only. That is the payoff, and the reason the
 * generated file carries the explanation inline: whoever opens brand.css
 * should learn the model from the file itself.
 *
 * Usage:
 *   node scripts/tokens.mjs [ruta-del-proyecto] [--out brand.css] [--quiet]
 */

import fs from 'node:fs';
import path from 'node:path';
import { colorName, hexToRgb, primitiveName, primitiveNameCandidates, resolveHex } from './lib/color.js';
import { loadContract } from './lib/contract.js';
import { color } from './lib/term.js';

/** Fallback motion contract, used when motion.json is absent. */
const MOTION_FALLBACK = {
  durations_ms: { instant: 80, fast: 160, base: 240, slow: 360 },
  easing: {
    default: 'cubic-bezier(0.4, 0, 0.2, 1)',
    entrance: 'cubic-bezier(0.16, 1, 0.3, 1)',
    exit: 'cubic-bezier(0.4, 0, 1, 1)',
    emphasis: 'cubic-bezier(0.34, 1.56, 0.64, 1)',
  },
  stagger: { subtle: 0.06, tight: 0.03 },
};

/** Turn an arbitrary label into a safe CSS custom-property fragment. */
function slug(value) {
  return String(value)
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

/** Keys prefixed with `_` document the contract for humans. Never data. */
function dataEntries(object) {
  if (!object || typeof object !== 'object') return [];
  return Object.entries(object).filter(([key]) => !String(key).startsWith('_'));
}

/** Normalize a dimension to a CSS length: 8 -> "8px", "0.5rem" -> "0.5rem". */
function toLength(value) {
  if (value === null || value === undefined || value === '') return null;
  if (typeof value === 'number') return `${value}px`;
  const text = String(value).trim();
  return /^-?\d+(\.\d+)?$/.test(text) ? `${text}px` : text;
}

/** Numeric px value of a length, or null when it is not px-based. */
function pxValue(length) {
  const match = /^(-?\d+(?:\.\d+)?)px$/.exec(String(length).trim());
  return match ? Number(match[1]) : null;
}

/**
 * A small registry that guarantees unique primitive names and dedupes by value.
 */
function createPrimitiveRegistry() {
  const byValue = new Map(); // value -> variable name
  const used = new Set(); // taken names
  const entries = []; // ordered [{name, value, note}]

  return {
    /**
     * Register a primitive. Returns the variable name to reference.
     * Same value registered twice returns the same name — primitives dedupe.
     */
    add(preferred, value, note = '') {
      if (byValue.has(value)) return byValue.get(value);
      // `preferred` may be a single name or an ordered list of candidates.
      const candidates = Array.isArray(preferred) ? preferred : [preferred];
      let name = candidates.find((candidate) => !used.has(candidate));
      if (!name) {
        let counter = 2;
        name = `${candidates[0]}-${counter}`;
        while (used.has(name)) {
          counter += 1;
          name = `${candidates[0]}-${counter}`;
        }
      }
      used.add(name);
      byValue.set(value, name);
      entries.push({ name, value, note });
      return name;
    },
    entries() {
      return entries;
    },
    size() {
      return entries.length;
    },
  };
}

/**
 * Turn a family name into a usable CSS font stack.
 *
 * brand.json stores the decision ("Fraunces"), not the implementation. The
 * fallback only ever renders while the webfont is loading or when it failed,
 * so it is chosen by role, not by classification.
 */
function fontStack(family, role) {
  const text = String(family).trim();
  if (text.includes(',')) return text; // the contract already declared a stack
  const quoted = /\s/.test(text) ? `"${text}"` : text;
  const fallback = /mono/i.test(role)
    ? 'ui-monospace, SFMono-Regular, Menlo, monospace'
    : 'system-ui, -apple-system, "Segoe UI", sans-serif';
  return `${quoted}, ${fallback}`;
}

/** Render a \`--name: value;\` line with an optional trailing comment. */
function declaration(name, value, note = '') {
  const base = `  --${name}: ${value};`;
  return note ? `${base.padEnd(46)} /* ${note} */` : base;
}

/**
 * Compile a contract into CSS.
 * @param {{brand:object, motion?:object|null}} input
 * @returns {{css:string, counts:{primitives:number,semantic:number,component:number,motion:number,total:number}}}
 */
export function buildTokenCss({ brand, motion }) {
  if (!brand) throw new Error('buildTokenCss necesita brand.json');

  const motionContract = motion || MOTION_FALLBACK;
  const colors = (brand.tokens && brand.tokens.colors) || {};
  const typography = (brand.tokens && brand.tokens.typography) || {};
  const shape = (brand.tokens && brand.tokens.shape) || {};
  const spacing = (brand.tokens && brand.tokens.spacing) || {};

  const primitives = createPrimitiveRegistry();
  const semantic = [];
  const component = [];
  let motionCount = 0;

  // -- level 1 + 2: colors ---------------------------------------------------
  const colorRef = {};
  const colorLines = [];
  for (const [role, raw] of dataEntries(colors)) {
    const hex = resolveHex(raw);
    if (!hex) continue;
    // The descriptive name of the token travels into the primitive comment:
    // "Terracota quemada" survives a rebrand; "naranja" does not.
    const name = primitives.add(primitiveNameCandidates(hex, role), hex, colorName(raw));
    colorRef[role] = name;
    colorLines.push(declaration(`color-${slug(role)}`, `var(--${name})`));
  }

  // Scrim for overlays: derived from the text color, not invented.
  const textHex = resolveHex(colors.text);
  let scrimName = null;
  if (textHex) {
    const rgb = hexToRgb(textHex);
    scrimName = primitives.add(
      `${primitiveName(textHex, 'text')}-a60`,
      `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, 0.6)`,
      'overlay derivado del texto'
    );
    colorLines.push(declaration('color-scrim', `var(--${scrimName})`));
  }

  // -- level 1 + 2: typography ----------------------------------------------
  const typeRef = {};
  const typeLines = [];
  for (const [role, definition] of dataEntries(typography)) {
    const family = definition && typeof definition === 'object' ? definition.family : definition;
    if (!family) continue;
    const head = String(family).split(',')[0].trim().replace(/^['"]|['"]$/g, '');
    const name = primitives.add(`font-stack-${slug(head)}`, fontStack(family, role), '');
    typeRef[role] = name;
    typeLines.push(declaration(`font-${slug(role)}`, `var(--${name})`));

    const weights = definition && Array.isArray(definition.weights) ? definition.weights : [];
    if (weights.length > 0) {
      typeLines.push(declaration(`weight-${slug(role)}`, String(weights[0])));
      if (weights.length > 1) {
        typeLines.push(declaration(`weight-${slug(role)}-strong`, String(weights[weights.length - 1])));
      }
    }
  }

  // -- level 1 + 2: shape ----------------------------------------------------
  const shapeRef = {};
  const shapeLines = [];
  for (const [key, raw] of dataEntries(shape)) {
    const length = toLength(raw);
    if (!length) continue;
    const px = pxValue(length);
    const preferred = px === null ? `size-${slug(length)}` : `size-${px}`;
    const name = primitives.add(preferred, length, '');
    const semanticName = key.startsWith('radius')
      ? `radius-${slug(key.replace(/^radius_?/, '')) || 'base'}`
      : slug(key).replace(/_/g, '-');
    shapeRef[key] = semanticName;
    shapeLines.push(declaration(semanticName, `var(--${name})`));
  }

  // -- level 1 + 2: spacing --------------------------------------------------
  const spaceLines = [];
  const unit = toLength(spacing.unit);
  if (unit) {
    const name = primitives.add(`size-${pxValue(unit) ?? slug(unit)}`, unit, 'unidad base');
    spaceLines.push(declaration('space-unit', `var(--${name})`));
  }
  for (const [group, prefix] of [
    ['component_gap', 'gap'],
    ['section_y', 'section-y'],
  ]) {
    const scale = spacing[group];
    if (!scale || typeof scale !== 'object') continue;
    for (const [step, raw] of dataEntries(scale)) {
      const length = toLength(raw);
      if (!length) continue;
      const px = pxValue(length);
      const name = primitives.add(px === null ? `size-${slug(length)}` : `size-${px}`, length, '');
      spaceLines.push(declaration(`${prefix}-${slug(step)}`, `var(--${name})`));
    }
  }

  // -- level 1 + 2: motion ---------------------------------------------------
  const motionLines = [];
  const durations = motionContract.durations_ms || MOTION_FALLBACK.durations_ms;
  for (const [step, ms] of dataEntries(durations)) {
    const numeric = Number(ms);
    if (!Number.isFinite(numeric)) continue;
    const name = primitives.add(`time-${numeric}`, `${numeric}ms`, '');
    motionLines.push(declaration(`duration-${slug(step)}`, `var(--${name})`));
    motionCount += 1;
  }
  const easings = motionContract.easing || MOTION_FALLBACK.easing;
  for (const [role, curve] of dataEntries(easings)) {
    if (!curve || typeof curve !== 'string') continue;
    const name = primitives.add(`bezier-${slug(role)}`, String(curve), '');
    motionLines.push(declaration(`ease-${slug(role)}`, `var(--${name})`));
    motionCount += 1;
  }
  const stagger = motionContract.stagger || {};
  for (const [step, seconds] of dataEntries(stagger)) {
    if (step === 'max_items') continue; // a count, not a delay
    const numeric = Number(seconds);
    if (!Number.isFinite(numeric)) continue;
    const ms = Math.round(numeric * 1000);
    const name = primitives.add(`time-${ms}`, `${ms}ms`, '');
    motionLines.push(declaration(`stagger-${slug(step)}`, `var(--${name})`));
    motionCount += 1;
  }

  semantic.push(...colorLines, ...typeLines, ...shapeLines, ...spaceLines, ...motionLines);

  // -- level 3: component ----------------------------------------------------
  const ref = (role, fallback) => (colorRef[role] ? `var(--color-${slug(role)})` : fallback);
  const radiusMd = shapeRef.radius_md || shapeRef.radius_sm || shapeRef.radius_lg;
  const radiusLg = shapeRef.radius_lg || radiusMd;
  const radiusSm = shapeRef.radius_sm || radiusMd;
  const borderWidth = shapeRef.border_width ? 'var(--border-width)' : '1px';
  const fontBody = typeRef.body ? 'var(--font-body)' : 'inherit';
  const fontDisplay = typeRef.display ? 'var(--font-display)' : fontBody;

  component.push(
    declaration('button-bg-primary', ref('primary', 'currentColor')),
    declaration('button-fg-primary', ref('background', '#FFFFFF')),
    declaration('button-bg-primary-hover', ref('primary_deep', ref('primary', 'currentColor'))),
    declaration('button-bg-ghost', 'transparent'),
    declaration('button-fg-ghost', ref('text', 'currentColor')),
    declaration('button-radius', radiusMd ? `var(--${radiusMd})` : '8px'),
    declaration('button-font', fontBody),
    declaration('button-transition', 'var(--duration-fast) var(--ease-default)'),
    '',
    declaration('card-bg', ref('surface', ref('background', '#FFFFFF'))),
    declaration('card-fg', ref('text', 'currentColor')),
    declaration('card-border', `${borderWidth} solid ${ref('border', 'currentColor')}`),
    declaration('card-radius', radiusLg ? `var(--${radiusLg})` : '12px'),
    declaration('card-gap', 'var(--gap-md, 16px)'),
    '',
    declaration('input-bg', ref('surface', ref('background', '#FFFFFF'))),
    declaration('input-fg', ref('text', 'currentColor')),
    declaration('input-placeholder', ref('text_subtle', ref('text_muted', 'currentColor'))),
    declaration('input-border', `${borderWidth} solid ${ref('border', 'currentColor')}`),
    declaration('input-border-focus', `${borderWidth} solid ${ref('primary', 'currentColor')}`),
    declaration('input-radius', radiusSm ? `var(--${radiusSm})` : '6px'),
    '',
    declaration('nav-bg', ref('background', '#FFFFFF')),
    declaration('nav-fg', ref('text', 'currentColor')),
    declaration('nav-fg-muted', ref('text_muted', ref('text', 'currentColor'))),
    declaration('nav-border', `${borderWidth} solid ${ref('border', 'currentColor')}`),
    '',
    declaration('modal-bg', ref('surface_elevated', ref('surface', '#FFFFFF'))),
    declaration('modal-fg', ref('text', 'currentColor')),
    declaration('modal-radius', radiusLg ? `var(--${radiusLg})` : '12px'),
    declaration('modal-overlay', scrimName ? 'var(--color-scrim)' : 'rgba(0, 0, 0, 0.6)'),
    declaration('modal-heading-font', fontDisplay)
  );

  const productName = (brand.brand && (brand.brand.product || brand.brand.name)) || 'este proyecto';
  const generated = new Date().toISOString().slice(0, 10);
  const primitiveLines = primitives.entries().map((entry) => declaration(entry.name, entry.value, entry.note));

  const css = `/* =========================================================================
   brand.css — generado por criterio (scripts/tokens.mjs)
   Proyecto: ${productName}
   Generado: ${generated}

   NO edites este archivo a mano: se regenera. Las decisiones viven en
   brand.json y motion.json. Aqui solo se compilan.

   Tres niveles, y el orden importa:

     1. primitivos  el valor crudo. No significa nada todavia.
     2. semanticos  el proposito. AQUI y solo aqui se rebrandea o se hace theming.
     3. componente  la pared especifica. Lo que consume tu CSS.

   Regla practica: tus componentes solo usan variables del nivel 3. Si un
   componente referencia un primitivo, acabas de romper la posibilidad de
   cambiar la marca sin tocar 40 archivos.
   ========================================================================= */

:root {
  /* -----------------------------------------------------------------------
     NIVEL 1 — PRIMITIVOS
     El valor literal. Nombrados por lo que SON (amber-400), nunca por para
     que sirven. Si algun dia el primario deja de ser ambar, este bloque no
     cambia: cambia el nivel 2.
     ----------------------------------------------------------------------- */

${primitiveLines.join('\n')}

  /* -----------------------------------------------------------------------
     NIVEL 2 — SEMANTICOS
     El proposito. Este es el unico bloque que tocas para rebrandear, para
     hacer un tema oscuro o para probar una direccion visual distinta.
     ----------------------------------------------------------------------- */

${semantic.join('\n')}

  /* -----------------------------------------------------------------------
     NIVEL 3 — COMPONENTE
     La pared especifica. Lo que tus botones, cards e inputs consumen de
     verdad. Un componente que lee de aqui nunca necesita saber que color es.
     ----------------------------------------------------------------------- */

${component.join('\n')}
}

/* Respeta la preferencia del sistema. No es opcional. */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
`;

  const counts = {
    primitives: primitives.size(),
    semantic: semantic.filter((line) => line.trim().startsWith('--')).length,
    component: component.filter((line) => line.trim().startsWith('--')).length,
    motion: motionCount,
  };
  counts.total = counts.primitives + counts.semantic + counts.component;

  return { css, counts };
}

/**
 * Compile and write brand.css.
 * @param {{projectRoot?:string, out?:string, quiet?:boolean}} [options]
 * @returns {{file:string, counts:object}}
 */
export function writeTokens(options = {}) {
  const projectRoot = path.resolve(options.projectRoot || process.cwd());
  const contract = loadContract(projectRoot);

  if (!contract.brand) {
    throw new Error(
      `No encontre brand.json en ${path.join(projectRoot, 'brand')}/ ni en ${projectRoot}/. Corre primero: npx criterio init`
    );
  }

  const { css, counts } = buildTokenCss({ brand: contract.brand, motion: contract.motion });
  const brandDir = contract.paths.brand ? path.dirname(contract.paths.brand) : projectRoot;
  const outFile = path.resolve(options.out ? path.resolve(projectRoot, options.out) : path.join(brandDir, 'brand.css'));

  fs.mkdirSync(path.dirname(outFile), { recursive: true });
  fs.writeFileSync(outFile, css, 'utf8');

  if (!options.quiet) {
    console.log('');
    console.log(color.bold('criterio · tokens'));
    console.log(color.gray(`escrito: ${path.relative(projectRoot, outFile) || outFile}`));
    console.log('');
    console.log(`  nivel 1 · primitivos  ${color.bold(String(counts.primitives))}`);
    console.log(`  nivel 2 · semanticos  ${color.bold(String(counts.semantic))} ${color.gray(`(${counts.motion} de motion)`)}`);
    console.log(`  nivel 3 · componente  ${color.bold(String(counts.component))}`);
    console.log(color.gray(`  total                 ${counts.total} variables`));
    console.log('');
  }

  return { file: outFile, counts };
}

// CLI entry point. Importing this file never writes anything.
if (import.meta.url === `file://${process.argv[1]}`) {
  const args = process.argv.slice(2);
  const options = { quiet: args.includes('--quiet') };
  for (let i = 0; i < args.length; i += 1) {
    const arg = args[i];
    if (arg === '--out') {
      options.out = args[i + 1];
      i += 1;
    } else if (!arg.startsWith('-') && !options.projectRoot) {
      options.projectRoot = arg;
    }
  }
  try {
    writeTokens(options);
  } catch (error) {
    console.error(color.red(error.message));
    process.exit(1);
  }
}
