/**
 * color.js — color math for criterio.
 *
 * Zero dependencies. Pure functions, no I/O.
 * Everything here exists to turn a hex string into something a gate can verify:
 * a hue angle (to catch the purple default) and a contrast ratio (WCAG 2.x).
 */

/** Hue-family names, ordered by upper bound in degrees. Used to name primitives. */
const HUE_NAMES = [
  [14, 'red'],
  [32, 'orange'],
  [47, 'amber'],
  [63, 'yellow'],
  [88, 'lime'],
  [149, 'green'],
  [168, 'emerald'],
  [190, 'teal'],
  [200, 'cyan'],
  [214, 'sky'],
  [234, 'blue'],
  [255, 'indigo'],
  [275, 'violet'],
  [291, 'purple'],
  [320, 'fuchsia'],
  [345, 'pink'],
  [360, 'rose'],
];

/** Lightness thresholds -> numeric step, mirroring the familiar 50..950 ramp. */
const LIGHTNESS_STEPS = [
  [0.97, 50],
  [0.93, 100],
  [0.85, 200],
  [0.75, 300],
  [0.63, 400],
  [0.5, 500],
  [0.4, 600],
  [0.3, 700],
  [0.2, 800],
  [0.11, 900],
  [0.0, 950],
];

/**
 * Normalize a hex string to the `#RRGGBB` form (uppercase).
 * Accepts `#abc`, `abc`, `#aabbcc`, `aabbcc`. Returns null if unparseable.
 * @param {string} value
 * @returns {string|null}
 */
export function normalizeHex(value) {
  if (typeof value !== 'string') return null;
  const raw = value.trim().replace(/^#/, '');
  if (/^[0-9a-fA-F]{3}$/.test(raw)) {
    const [r, g, b] = raw.split('');
    return `#${(r + r + g + g + b + b).toUpperCase()}`;
  }
  if (/^[0-9a-fA-F]{6}$/.test(raw)) return `#${raw.toUpperCase()}`;
  return null;
}

/**
 * True when the value is a parseable 3- or 6-digit hex color.
 * @param {string} value
 * @returns {boolean}
 */
export function isHex(value) {
  return normalizeHex(value) !== null;
}

/**
 * Resolve a color token to a hex string.
 *
 * The contract allows two shapes, and both are legitimate:
 *   "primary": "#9C4A2F"
 *   "primary": { "hex": "#9C4A2F", "name": "Terracota quemada", "role": "..." }
 * The second is preferred — a descriptive name is what stops a model from
 * swapping the color for a neighbour of the palette — but the tooling must
 * never force it.
 *
 * @param {string|{hex?:string}} value
 * @returns {string|null} normalized `#RRGGBB`, or null
 */
export function resolveHex(value) {
  if (value && typeof value === 'object' && !Array.isArray(value)) {
    return normalizeHex(value.hex);
  }
  return normalizeHex(value);
}

/**
 * Descriptive name of a color token, when the contract carries one.
 * @param {string|{name?:string}} value
 * @returns {string} the name, or an empty string
 */
export function colorName(value) {
  if (value && typeof value === 'object' && !Array.isArray(value) && value.name) {
    return String(value.name);
  }
  return '';
}

/**
 * Convert hex to 8-bit RGB channels.
 * @param {string} hex
 * @returns {{r:number,g:number,b:number}|null} channels in 0..255, or null
 */
export function hexToRgb(hex) {
  const normalized = normalizeHex(hex);
  if (!normalized) return null;
  return {
    r: parseInt(normalized.slice(1, 3), 16),
    g: parseInt(normalized.slice(3, 5), 16),
    b: parseInt(normalized.slice(5, 7), 16),
  };
}

/**
 * Convert 8-bit RGB to HSL.
 * @param {{r:number,g:number,b:number}} rgb channels in 0..255
 * @returns {{h:number,s:number,l:number}} h in 0..360, s and l in 0..1
 */
export function rgbToHsl({ r, g, b }) {
  const rn = r / 255;
  const gn = g / 255;
  const bn = b / 255;
  const max = Math.max(rn, gn, bn);
  const min = Math.min(rn, gn, bn);
  const delta = max - min;
  const l = (max + min) / 2;

  if (delta === 0) return { h: 0, s: 0, l };

  const s = delta / (1 - Math.abs(2 * l - 1));
  let h;
  if (max === rn) h = 60 * (((gn - bn) / delta) % 6);
  else if (max === gn) h = 60 * ((bn - rn) / delta + 2);
  else h = 60 * ((rn - gn) / delta + 4);
  if (h < 0) h += 360;

  return { h, s, l };
}

/**
 * Convert HSL back to 8-bit RGB.
 * @param {{h:number,s:number,l:number}} hsl h in 0..360, s and l in 0..1
 * @returns {{r:number,g:number,b:number}}
 */
export function hslToRgb({ h, s, l }) {
  const c = (1 - Math.abs(2 * l - 1)) * s;
  const hp = (((h % 360) + 360) % 360) / 60;
  const x = c * (1 - Math.abs((hp % 2) - 1));
  let rgb;
  if (hp < 1) rgb = [c, x, 0];
  else if (hp < 2) rgb = [x, c, 0];
  else if (hp < 3) rgb = [0, c, x];
  else if (hp < 4) rgb = [0, x, c];
  else if (hp < 5) rgb = [x, 0, c];
  else rgb = [c, 0, x];
  const m = l - c / 2;
  return {
    r: Math.round((rgb[0] + m) * 255),
    g: Math.round((rgb[1] + m) * 255),
    b: Math.round((rgb[2] + m) * 255),
  };
}

/**
 * Convert HSL to a `#RRGGBB` string.
 * @param {{h:number,s:number,l:number}} hsl
 * @returns {string}
 */
export function hslToHex(hsl) {
  const { r, g, b } = hslToRgb(hsl);
  const hex = (value) => Math.max(0, Math.min(255, value)).toString(16).padStart(2, '0');
  return `#${hex(r)}${hex(g)}${hex(b)}`.toUpperCase();
}

/**
 * Shift a color's lightness by a delta, keeping hue and saturation.
 * Used to derive the hover/pressed shade of a brand color the user supplied,
 * instead of asking them for a second hex they have not thought about.
 * @param {string} hex
 * @param {number} delta e.g. -0.14 to darken
 * @returns {string|null}
 */
export function adjustLightness(hex, delta) {
  const hsl = hexToHsl(hex);
  if (!hsl) return null;
  const l = Math.max(0.02, Math.min(0.98, hsl.l + delta));
  return hslToHex({ ...hsl, l });
}

/**
 * Convert hex straight to HSL.
 * @param {string} hex
 * @returns {{h:number,s:number,l:number}|null}
 */
export function hexToHsl(hex) {
  const rgb = hexToRgb(hex);
  return rgb ? rgbToHsl(rgb) : null;
}

/**
 * WCAG 2.x relative luminance.
 * https://www.w3.org/TR/WCAG21/#dfn-relative-luminance
 * @param {string} hex
 * @returns {number|null} 0..1
 */
export function relativeLuminance(hex) {
  const rgb = hexToRgb(hex);
  if (!rgb) return null;
  const channel = (value) => {
    const c = value / 255;
    return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
  };
  return 0.2126 * channel(rgb.r) + 0.7152 * channel(rgb.g) + 0.0722 * channel(rgb.b);
}

/**
 * WCAG 2.x contrast ratio between two colors. Order does not matter.
 * https://www.w3.org/TR/WCAG21/#dfn-contrast-ratio
 * @param {string} foreground
 * @param {string} background
 * @returns {number|null} 1..21
 */
export function contrastRatio(foreground, background) {
  const l1 = relativeLuminance(foreground);
  const l2 = relativeLuminance(background);
  if (l1 === null || l2 === null) return null;
  const lighter = Math.max(l1, l2);
  const darker = Math.min(l1, l2);
  return (lighter + 0.05) / (darker + 0.05);
}

/**
 * Format a contrast ratio the way designers read it: `4.53:1`.
 * @param {number|null} ratio
 * @param {number} [decimals=2]
 * @returns {string}
 */
export function formatContrastRatio(ratio, decimals = 2) {
  if (typeof ratio !== 'number' || !Number.isFinite(ratio)) return 'n/a';
  return `${ratio.toFixed(decimals)}:1`;
}

/**
 * Human-readable hue family for a hue angle, e.g. 258 -> "violet".
 * Low-saturation colors collapse to "neutral" because a hue name would lie.
 * @param {number} h hue in degrees
 * @param {number} [s=1] saturation 0..1
 * @returns {string}
 */
export function hueName(h, s = 1) {
  if (s < 0.08) return 'neutral';
  const angle = ((h % 360) + 360) % 360;
  for (const [limit, name] of HUE_NAMES) {
    if (angle <= limit) return name;
  }
  return 'rose';
}

/**
 * Numeric step (50..950) for a lightness value. Lighter color -> smaller step.
 * @param {number} l lightness 0..1
 * @returns {number}
 */
export function lightnessStep(l) {
  for (const [threshold, step] of LIGHTNESS_STEPS) {
    if (l >= threshold) return step;
  }
  return 950;
}

/**
 * Build a primitive token name from a hex color, e.g. `#E0A458` -> "amber-400".
 * Names describe the color, never the role — that is level 2's job.
 * @param {string} hex
 * @param {string} [fallbackRole] used when the hex cannot be parsed
 * @returns {string}
 */
export function primitiveName(hex, fallbackRole = 'color') {
  const hsl = hexToHsl(hex);
  if (!hsl) return String(fallbackRole).replace(/_/g, '-');
  return `${hueName(hsl.h, hsl.s)}-${lightnessStep(hsl.l)}`;
}

/**
 * Ordered candidate names for a primitive, best first.
 *
 * Two colors of the same family and lightness would collide on one name.
 * Rather than falling back to `amber-500-2`, which means nothing, this offers
 * the neighbouring steps of the ramp — `amber-600`, `amber-400` — so the
 * generated CSS still reads like a palette.
 *
 * @param {string} hex
 * @param {string} [fallbackRole]
 * @returns {string[]}
 */
export function primitiveNameCandidates(hex, fallbackRole = 'color') {
  const hsl = hexToHsl(hex);
  if (!hsl) return [String(fallbackRole).replace(/_/g, '-')];
  const family = hueName(hsl.h, hsl.s);
  const base = lightnessStep(hsl.l);
  const ramp = LIGHTNESS_STEPS.map(([, step]) => step);
  const index = ramp.indexOf(base);
  const ordered = [base];
  for (let distance = 1; distance < ramp.length; distance += 1) {
    if (ramp[index + distance] !== undefined) ordered.push(ramp[index + distance]);
    if (ramp[index - distance] !== undefined) ordered.push(ramp[index - distance]);
  }
  return ordered.map((step) => `${family}-${step}`);
}

/**
 * True when a hue angle falls inside an inclusive [min, max] range.
 * @param {number} h hue in degrees
 * @param {[number, number]} range
 * @returns {boolean}
 */
export function hueInRange(h, range) {
  if (!Array.isArray(range) || range.length !== 2) return false;
  const [min, max] = range;
  const angle = ((h % 360) + 360) % 360;
  if (min <= max) return angle >= min && angle <= max;
  // wrap-around range, e.g. [350, 10]
  return angle >= min || angle <= max;
}
