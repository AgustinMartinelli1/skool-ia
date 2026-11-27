/**
 * checks.js — the 8 binary checks of the criterio gate.
 *
 * Contract of every check:
 *   input : the loaded contract object
 *           { brand, voice, motion, projectRoot }
 *   output: { id, pass, actual, expected, fix }
 *
 * `actual` must always report what was really found, never a restatement of
 * the rule. A gate that only echoes the rule teaches nothing.
 */

import fs from 'node:fs';
import path from 'node:path';
import {
  colorName,
  contrastRatio,
  formatContrastRatio,
  hexToHsl,
  hueInRange,
  normalizeHex,
  resolveHex,
} from './color.js';

/** Colors that are banned outright: the three default AI purples. */
export const DEFAULT_FORBIDDEN_COLORS = ['#6366F1', '#8B5CF6', '#A855F7'];

/** Hue window (HSL degrees) reserved for the purple/indigo default. */
export const DEFAULT_RESTRICTED_HUE_RANGE = [235, 285];

/** Layout-triggering properties that must never be transitioned. */
export const DEFAULT_UNSAFE_PROPS = [
  'width',
  'height',
  'top',
  'left',
  'right',
  'bottom',
  'padding',
  'margin',
];

/** Minimum number of named anti-slop patterns a serious contract carries. */
export const MIN_FORBIDDEN_PATTERNS = 7;

/** Archetype -> voice constraint. Read as: "this archetype demands this". */
export const ARCHETYPE_RULES = {
  Outlaw: { axis: 'provocation', op: '>=', value: 4 },
  Sage: { axis: 'hype', op: '<=', value: 1 },
  Creator: { axis: 'hype', op: '<=', value: 2 },
  Caregiver: { axis: 'warmth', op: '>=', value: 4 },
  Lover: { axis: 'warmth', op: '>=', value: 4 },
};

/** Directories never worth scanning for animated properties. */
const SKIPPED_DIRS = new Set([
  'node_modules',
  '.git',
  '.next',
  '.nuxt',
  '.svelte-kit',
  '.turbo',
  '.cache',
  'dist',
  'build',
  'out',
  'coverage',
  'vendor',
  '.criterio',
]);

const SCANNED_EXTENSIONS = new Set(['.css', '.tsx', '.jsx']);
const MAX_SCANNED_FILES = 3000;
const MAX_FILE_BYTES = 512 * 1024;

// ---------------------------------------------------------------------------
// internal helpers
// ---------------------------------------------------------------------------

function result(id, pass, actual, expected, fix) {
  return { id, pass, actual, expected, fix: pass ? '' : fix };
}

/**
 * Keys prefixed with `_` are documentation inside the contract (`_nota`,
 * `_escalas`, `_regla_operativa`). They are for the human reading the JSON,
 * never data. Every loop over the contract must skip them.
 */
function isMeta(key) {
  return String(key).startsWith('_');
}

/** Entries of an object with the documentation keys removed. */
function dataEntries(object) {
  if (!object || typeof object !== 'object') return [];
  return Object.entries(object).filter(([key]) => !isMeta(key));
}

/**
 * Collapse a font family to its superfamily so that "IBM Plex Sans" and
 * "IBM Plex Mono" count as one decision, which is what they are. A designer
 * who picks a matched sans/mono pair did not pick two typefaces.
 */
const STYLE_SUFFIXES = new Set([
  'sans',
  'serif',
  'mono',
  'display',
  'text',
  'condensed',
  'narrow',
  'extended',
  'rounded',
  'variable',
]);

export function familyRoot(family) {
  const words = String(family)
    .split(',')[0]
    .trim()
    .replace(/^['"]|['"]$/g, '')
    .split(/\s+/);
  while (words.length > 1 && STYLE_SUFFIXES.has(words[words.length - 1].toLowerCase())) {
    words.pop();
  }
  return words.join(' ');
}

function get(object, dottedPath, fallback = undefined) {
  const parts = dottedPath.split('.');
  let current = object;
  for (const part of parts) {
    if (current === null || current === undefined || typeof current !== 'object') return fallback;
    current = current[part];
  }
  return current === undefined ? fallback : current;
}

function missingContract(id, file, fix) {
  return result(id, false, `no se encontro ${file}`, `${file} presente y valido`, fix);
}

/** Collect every file under root that we are willing to grep. */
function collectSourceFiles(root) {
  const found = [];
  const queue = [root];
  while (queue.length > 0 && found.length < MAX_SCANNED_FILES) {
    const dir = queue.shift();
    let entries;
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch {
      continue;
    }
    for (const entry of entries) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        if (SKIPPED_DIRS.has(entry.name) || entry.name.startsWith('.')) continue;
        queue.push(full);
      } else if (entry.isFile() && SCANNED_EXTENSIONS.has(path.extname(entry.name))) {
        found.push(full);
      }
    }
  }
  return found;
}

/**
 * Find transitions declared over layout-triggering properties.
 * Matches `transition:` and `transition-property:` in CSS and in CSS-in-JS
 * string literals, then compares each token exactly so that `max-width` or
 * `background-color` never produce a false positive.
 *
 * `all` counts as an offender on its own: it is the most common way a layout
 * property ends up animated, precisely because nobody wrote its name. A gate
 * that only looks for the literal string `width` misses the case that causes
 * the problem most often.
 */
function findUnsafeTransitions(files, unsafeProps) {
  const unsafe = new Set(unsafeProps.map((p) => p.toLowerCase()));
  const hits = [];
  const declaration = /transition(?:-property)?\s*:\s*([^;{}'"`]+)/gi;

  for (const file of files) {
    let text;
    try {
      const stat = fs.statSync(file);
      if (stat.size > MAX_FILE_BYTES) continue;
      text = fs.readFileSync(file, 'utf8');
    } catch {
      continue;
    }
    if (!text.includes('transition')) continue;

    let match;
    declaration.lastIndex = 0;
    while ((match = declaration.exec(text)) !== null) {
      const value = match[1];
      const tokens = value.split(/[,\s]+/).map((t) => t.trim().toLowerCase()).filter(Boolean);
      const offenders = tokens.filter((t) => unsafe.has(t) || t === 'all');
      if (offenders.length === 0) continue;
      const line = text.slice(0, match.index).split('\n').length;
      for (const prop of offenders) {
        hits.push({ file, line, prop });
      }
    }
  }
  return hits;
}

// ---------------------------------------------------------------------------
// the 8 checks
// ---------------------------------------------------------------------------

/**
 * 1. forbidden_colors — primary and accent cannot be the AI-default purples.
 */
export function forbiddenColors(contract) {
  const id = 'forbidden_colors';
  const brand = contract.brand;
  if (!brand) return missingContract(id, 'brand.json', 'Corre `node scripts/init.mjs` para generar el contrato.');

  const banned = (get(brand, 'anti_slop.forbidden_colors', null) || DEFAULT_FORBIDDEN_COLORS)
    .map(normalizeHex)
    .filter(Boolean);
  const roles = ['primary', 'accent'];
  const found = [];

  for (const role of roles) {
    const raw = get(brand, `tokens.colors.${role}`, null);
    const hex = resolveHex(raw);
    if (hex && banned.includes(hex)) found.push(`${role}=${hex}`);
  }

  const actualParts = roles.map((role) => {
    const raw = get(brand, `tokens.colors.${role}`, null);
    const hex = resolveHex(raw);
    const name = colorName(raw);
    if (!hex) return `${role}=sin definir`;
    return `${role}=${hex}${name ? ` (${name})` : ''}`;
  });

  return result(
    id,
    found.length === 0,
    actualParts.join(', '),
    `ninguno en la lista prohibida (${banned.join(', ')})`,
    `Cambia ${found.join(' y ')} por un hex fuera de la lista. Elige el color desde la marca, no desde el default del modelo: si no sabes cual, toma el preset de presets/presets.json que mas se parezca a tu posicionamiento.`
  );
}

/**
 * 2. restricted_hues — the primary hue cannot land in the purple window,
 *    unless the brand earned the exception (Magician, or purple_as_primary).
 */
export function restrictedHues(contract) {
  const id = 'restricted_hues';
  const brand = contract.brand;
  if (!brand) return missingContract(id, 'brand.json', 'Corre `node scripts/init.mjs` para generar el contrato.');

  const range = get(brand, 'anti_slop.restricted_hue_range_hsl', null) || DEFAULT_RESTRICTED_HUE_RANGE;
  const raw = get(brand, 'tokens.colors.primary', null);
  const hex = resolveHex(raw);

  if (!hex) {
    return result(
      id,
      false,
      `primary=${(raw && raw.hex) || raw || 'sin definir'} (no es un hex valido)`,
      'primary debe ser un hex de 6 digitos',
      'Escribe tokens.colors.primary como "#RRGGBB". Sin hex no hay contrato: el modelo elige por ti.'
    );
  }

  const hsl = hexToHsl(hex);
  const hue = Math.round(hsl.h);
  const inRange = hueInRange(hsl.h, range);

  const archetype = get(brand, 'brand.archetype.primary', '');
  const allowed = get(brand, 'brand.archetype.allowed_behaviors', []) || [];
  const hasException =
    String(archetype).toLowerCase() === 'magician' ||
    allowed.some((behavior) => String(behavior).toLowerCase().includes('purple_as_primary'));

  const pass = !inRange || hasException;
  const name = colorName(raw);
  const actual = `primary=${hex}${name ? ` (${name})` : ''} → hue ${hue}° · arquetipo ${archetype || 'sin definir'}${hasException ? ' · excepcion activa' : ''}`;

  return result(
    id,
    pass,
    actual,
    `hue fuera de [${range[0]}, ${range[1]}] o excepcion explicita`,
    `El hue ${hue}° cae en la zona morado/indigo, que es el default estadistico de todo modelo. Elige un primary fuera de [${range[0]}, ${range[1]}]. Si el morado es una decision real y no una inercia, declara el arquetipo "Magician" o agrega "purple_as_primary" a brand.archetype.allowed_behaviors — y justifica por que.`
  );
}

/**
 * 3. max_fonts — count unique font families across the typography block.
 */
export function maxFonts(contract) {
  const id = 'max_fonts';
  const brand = contract.brand;
  if (!brand) return missingContract(id, 'brand.json', 'Corre `node scripts/init.mjs` para generar el contrato.');

  const limit = Number(get(brand, 'validation.max_fonts', 2));
  const typography = get(brand, 'tokens.typography', {}) || {};
  const families = new Map(); // superfamily -> roles that use it
  let entryCount = 0;

  for (const [role, definition] of dataEntries(typography)) {
    const family = definition && typeof definition === 'object' ? definition.family : definition;
    if (!family || typeof family !== 'string') continue;
    entryCount += 1;
    // Only the first family of a CSS stack counts; the rest are fallbacks.
    // Sans/mono siblings of one superfamily count as a single decision.
    const root = familyRoot(family);
    if (!root) continue;
    if (!families.has(root)) families.set(root, []);
    families.get(root).push(role);
  }

  const unique = [...families.keys()];
  const pass = unique.length <= limit;
  const detail = unique.length
    ? unique.map((root) => `${root} (${families.get(root).join('/')})`).join(', ')
    : 'ninguna';

  return result(
    id,
    pass,
    `${unique.length} familias en ${entryCount} entradas: ${detail}`,
    `<= ${limit} familias unicas (las variantes sans/mono de una misma superfamilia cuentan como una)`,
    `Tienes ${unique.length} familias y el contrato permite ${limit}. Reusa una: casi siempre display y body pueden ser la misma familia con pesos distintos, y una mono de la misma superfamilia no cuenta como segunda. Borra la sobrante de tokens.typography o sube validation.max_fonts si de verdad la necesitas — y escribe por que.`
  );
}

/**
 * 4. max_radius_values — a single radius everywhere is lazy; five is noise.
 */
export function maxRadiusValues(contract) {
  const id = 'max_radius_values';
  const brand = contract.brand;
  if (!brand) return missingContract(id, 'brand.json', 'Corre `node scripts/init.mjs` para generar el contrato.');

  const limit = Number(get(brand, 'validation.max_radius_values', 3));
  const shape = get(brand, 'tokens.shape', {}) || {};
  const values = new Map();

  for (const [key, value] of dataEntries(shape)) {
    if (!key.startsWith('radius')) continue;
    const normalized = String(value).trim();
    if (!normalized) continue;
    if (!values.has(normalized)) values.set(normalized, []);
    values.get(normalized).push(key);
  }

  const unique = [...values.keys()];
  const pass = unique.length <= limit;

  return result(
    id,
    pass,
    `${unique.length} valores: ${unique.length ? unique.join(', ') : 'ninguno'}`,
    `<= ${limit} valores unicos de radio`,
    `Tienes ${unique.length} radios distintos. Colapsa los que casi coinciden — la diferencia entre 10px y 12px no la ve nadie, pero si se siente el desorden. Deja como maximo ${limit} en tokens.shape.`
  );
}

/**
 * 5. contrast_body — body text over background, WCAG 2.x.
 */
export function contrastBody(contract) {
  const id = 'contrast_body';
  const brand = contract.brand;
  if (!brand) return missingContract(id, 'brand.json', 'Corre `node scripts/init.mjs` para generar el contrato.');

  const minimum = Number(get(brand, 'validation.min_contrast_body', 4.5));
  const textRaw = get(brand, 'tokens.colors.text', null);
  const backgroundRaw = get(brand, 'tokens.colors.background', null);
  const text = resolveHex(textRaw);
  const background = resolveHex(backgroundRaw);

  if (!text || !background) {
    return result(
      id,
      false,
      `text=${text || 'sin definir'}, background=${background || 'sin definir'}`,
      'ambos como hex de 6 digitos',
      'Define tokens.colors.text y tokens.colors.background como hex. Sin los dos no se puede calcular contraste.'
    );
  }

  const ratio = contrastRatio(text, background);
  const pass = ratio >= minimum;

  return result(
    id,
    pass,
    `${text} sobre ${background} = ${formatContrastRatio(ratio)}`,
    `>= ${minimum.toFixed(2)}:1 (WCAG 2.x, texto normal)`,
    `${formatContrastRatio(ratio)} no alcanza ${minimum.toFixed(2)}:1. Oscurece tokens.colors.text o aclara tokens.colors.background hasta pasar. El gris claro sobre blanco es el fallo de accesibilidad mas comun de la UI generada.`
  );
}

/**
 * 6. archetype_coherence — the archetype in brand.json must survive contact
 *    with the tone axes in voice.json. An archetype that restricts nothing
 *    is decoration.
 */
export function archetypeCoherence(contract) {
  const id = 'archetype_coherence';
  const brand = contract.brand;
  const voice = contract.voice;

  if (!brand) return missingContract(id, 'brand.json', 'Corre `node scripts/init.mjs` para generar el contrato.');
  if (!voice) {
    return missingContract(
      id,
      'voice.json',
      'El arquetipo se verifica cruzando brand.json contra voice.json. Corre `node scripts/init.mjs` para generar el gemelo verbal.'
    );
  }

  const archetype = get(brand, 'brand.archetype.primary', '');
  const axes = get(voice, 'voice.tone_axes', null) || get(voice, 'tone_axes', {}) || {};
  const rule = ARCHETYPE_RULES[archetype];

  if (!rule) {
    return result(
      id,
      true,
      `arquetipo ${archetype || 'sin definir'} (sin regla numerica asociada)`,
      'arquetipo coherente con voice.tone_axes',
      ''
    );
  }

  const value = Number(axes[rule.axis]);
  const hasValue = Number.isFinite(value);
  const pass = hasValue && (rule.op === '>=' ? value >= rule.value : value <= rule.value);

  return result(
    id,
    pass,
    `arquetipo ${archetype}, ${rule.axis}=${hasValue ? value : 'sin definir'}`,
    `${archetype} exige ${rule.axis} ${rule.op} ${rule.value}`,
    `Un ${archetype} con ${rule.axis}=${hasValue ? value : 'sin definir'} es incoherente. O bajas/subes voice.tone_axes.${rule.axis} a ${rule.value}${rule.op === '>=' ? ' o mas' : ' o menos'}, o cambias el arquetipo por uno que si describa como hablas. Las dos cosas son decisiones legitimas; tener las dos a la vez no.`
  );
}

/**
 * 7. animated_props_safe — grep the project for transitions over layout
 *    properties. This is the one check that reads code, not the contract.
 */
export function animatedPropsSafe(contract) {
  const id = 'animated_props_safe';
  const root = contract.projectRoot || process.cwd();
  const unsafeProps = get(contract, 'motion.unsafe_props', null) || DEFAULT_UNSAFE_PROPS;

  const files = collectSourceFiles(root);
  const hits = findUnsafeTransitions(files, unsafeProps);
  const pass = hits.length === 0;

  const sample = hits.slice(0, 3).map((hit) => {
    const relative = path.relative(root, hit.file) || path.basename(hit.file);
    return `${relative}:${hit.line} (${hit.prop})`;
  });

  const actual = pass
    ? `${files.length} archivo${files.length === 1 ? '' : 's'} .css/.tsx/.jsx revisado${files.length === 1 ? '' : 's'}, 0 transiciones sobre props de layout`
    : `${hits.length} transicion(es) sobre props de layout — ${sample.join('; ')}${hits.length > 3 ? ` y ${hits.length - 3} mas` : ''}`;

  return result(
    id,
    pass,
    actual,
    `0 transiciones sobre ${unsafeProps.join(', ')} ni sobre "all"`,
    `Animar esas propiedades obliga al navegador a recalcular layout en cada frame y el movimiento se siente pegajoso. Cambia a transform y opacity: en vez de animar width usa scaleX, en vez de top usa translateY, en vez de padding mueve el contenido con transform. Si el ofensor es "all", nombra las propiedades una por una: "transition: all" anima tambien las de layout sin que nadie lo haya decidido. Lista completa de props seguras en motion.json.`
  );
}

/**
 * 8. anti_slop_patterns — a contract that forbids nothing forbids nothing.
 */
export function antiSlopPatterns(contract) {
  const id = 'anti_slop_patterns';
  const brand = contract.brand;
  if (!brand) return missingContract(id, 'brand.json', 'Corre `node scripts/init.mjs` para generar el contrato.');

  const patterns = get(brand, 'anti_slop.forbidden_patterns', []) || [];
  const count = Array.isArray(patterns) ? patterns.filter((p) => String(p).trim()).length : 0;
  const pass = count >= MIN_FORBIDDEN_PATTERNS;

  return result(
    id,
    pass,
    `${count} patrones prohibidos declarados`,
    `>= ${MIN_FORBIDDEN_PATTERNS} entradas en anti_slop.forbidden_patterns`,
    `Solo tienes ${count}. Lo que NO se hace es mas informativo que lo que si: nombra los defaults que este proyecto rechaza (hero centrado con tres cards, gradiente de texto, sombras moradas, iconos de emoji como ilustracion, buzzwords de landing SaaS). Agrega al menos ${MIN_FORBIDDEN_PATTERNS - count} mas a anti_slop.forbidden_patterns.`
  );
}

/**
 * All checks in display order, each with a short human label for the report.
 */
export const CHECKS = [
  { id: 'forbidden_colors', label: 'Colores prohibidos', run: forbiddenColors },
  { id: 'restricted_hues', label: 'Zona de hue restringida', run: restrictedHues },
  { id: 'max_fonts', label: 'Limite de tipografias', run: maxFonts },
  { id: 'max_radius_values', label: 'Limite de radios', run: maxRadiusValues },
  { id: 'contrast_body', label: 'Contraste de texto', run: contrastBody },
  { id: 'archetype_coherence', label: 'Coherencia de arquetipo', run: archetypeCoherence },
  { id: 'animated_props_safe', label: 'Props animadas seguras', run: animatedPropsSafe },
  { id: 'anti_slop_patterns', label: 'Patrones anti-slop', run: antiSlopPatterns },
];

/**
 * Run every check against a loaded contract.
 * @param {{brand?:object, voice?:object, motion?:object, projectRoot?:string}} contract
 * @returns {Array<{id:string,label:string,pass:boolean,actual:string,expected:string,fix:string}>}
 */
export function runAllChecks(contract) {
  return CHECKS.map(({ id, label, run }) => {
    try {
      return { label, ...run(contract) };
    } catch (error) {
      return {
        id,
        label,
        pass: false,
        actual: `el check lanzo un error: ${error.message}`,
        expected: 'el check corre sin excepciones',
        fix: 'Revisa que el JSON del contrato sea valido y tenga la forma esperada.',
      };
    }
  });
}
