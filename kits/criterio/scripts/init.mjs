#!/usr/bin/env node
/**
 * init.mjs — the 8-question interview that writes the contract.
 *
 * Output: brand.json, voice.json, motion.json, brand.css and
 * COMPONENT_RULES.md, in the current directory (or --dir).
 *
 * Two design decisions worth stating out loud:
 *
 * 1. The interview asks about the product, never about hex codes or radii.
 *    Anyone can answer these eight questions; almost nobody can answer
 *    "what is your border radius scale".
 * 2. It never silently fixes an incoherent answer. When a choice contradicts
 *    the archetype it says so, adjusts, and explains — because the gate will
 *    flag it later anyway, and finding out here is cheaper.
 *
 * Usage:
 *   node scripts/init.mjs
 *   node scripts/init.mjs --yes            defaults, no questions
 *   node scripts/init.mjs --dir brand      write into ./brand/
 *   node scripts/init.mjs --force          overwrite without asking
 */

import fs from 'node:fs';
import path from 'node:path';
import readline from 'node:readline/promises';
import { fileURLToPath } from 'node:url';
import { stdin as input, stdout as output } from 'node:process';
import { adjustLightness, contrastRatio, formatContrastRatio, hexToHsl, hueInRange, normalizeHex } from './lib/color.js';
import { ARCHETYPE_RULES, DEFAULT_RESTRICTED_HUE_RANGE } from './lib/checks.js';
import { color } from './lib/term.js';
import { writeTokens } from './tokens.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(HERE, '..');
const TEMPLATES_DIR = path.join(REPO_ROOT, 'templates');
const PRESETS_FILE = path.join(REPO_ROOT, 'presets', 'presets.json');

/**
 * Concrete token values per preset.
 *
 * presets.json holds the POSTURE (the six axes, the archetype, the voice
 * defaults). It deliberately does not hold hex codes: a posture survives a
 * rebrand, a palette does not. These are the starting values the interview
 * stamps into brand.json so that the contract is usable on minute one.
 * Change them in your own contract — that is the whole point.
 */
const PRESET_TOKENS = {
  editorial_monocle: {
    colors: {
      primary: { hex: '#B2542A', name: 'Rust de imprenta', role: 'Accion principal, marcas de seccion, subrayado editorial.' },
      primary_deep: { hex: '#7F3A1B', name: 'Rust quemado', role: 'Hover y pressed del primary.' },
      accent: { hex: '#1D4E4A', name: 'Verde tinta', role: 'Enlaces dentro de texto largo y etiquetas de categoria.' },
      background: { hex: '#FBF9F4', name: 'Papel hueso', role: 'Fondo de pagina. Nunca blanco puro.' },
      surface: { hex: '#F3EFE6', name: 'Papel prensa', role: 'Bloques citados y paneles.' },
      surface_elevated: { hex: '#FFFFFF', name: 'Blanco de galeria', role: 'Modales y fichas destacadas.' },
      border: { hex: '#DCD5C6', name: 'Regla de composicion', role: 'Reglas horizontales y contornos de 1px.' },
      text: { hex: '#171410', name: 'Tinta negra', role: 'Texto principal.' },
      text_muted: { hex: '#56504A', name: 'Tinta diluida', role: 'Entradillas y pies de foto.' },
      text_subtle: { hex: '#6B645C', name: 'Tinta seca', role: 'Creditos y fechas.' },
      success: { hex: '#2F6F4F', name: 'Verde de cierre', role: 'Publicado, confirmado.' },
      danger: { hex: '#96231F', name: 'Rojo de correccion', role: 'Error y borrado.' },
      warning: { hex: '#8A5A0F', name: 'Ambar de galera', role: 'Borrador incompleto.' },
    },
    typography: {
      display: { family: 'Newsreader', weights: [400, 600], use_for: ['Titulares', 'Entradillas', 'Numeros grandes'], avoid_for: ['Interfaz', 'Botones', 'Cualquier cosa bajo 20px'] },
      body: { family: 'Source Sans 3', weights: [400, 600], use_for: ['Cuerpo de texto', 'Interfaz', 'Formularios'], avoid_for: ['Titulares por encima de 32px'] },
    },
    shape: { radius_sm: 0, radius_md: 2, radius_lg: 4, border_width: 1 },
    spacing: { unit: 8, section_y: { sm: 72, md: 112, lg: 160 }, component_gap: { xs: 8, sm: 16, md: 24, lg: 40 } },
    durations_ms: { instant: 80, fast: 160, base: 260, slow: 400 },
    motion_personality: { energy: 2, elasticity: 1, directionality: 2, restraint: 4 },
  },

  modern_minimal: {
    colors: {
      primary: { hex: '#2557D6', name: 'Cobalto de senal', role: 'Accion principal, foco, estado activo.' },
      primary_deep: { hex: '#1B3F9E', name: 'Cobalto profundo', role: 'Hover y pressed del primary.' },
      accent: { hex: '#0F766E', name: 'Verde sobrio', role: 'Segundo nivel: etiquetas y enlaces en texto.' },
      background: { hex: '#FCFCFD', name: 'Gris papel', role: 'Fondo de pagina. Casi blanco, nunca blanco puro.' },
      surface: { hex: '#F4F5F7', name: 'Gris panel', role: 'Tarjetas y paneles.' },
      surface_elevated: { hex: '#FFFFFF', name: 'Blanco elevado', role: 'Modales y popovers.' },
      border: { hex: '#E3E5EA', name: 'Gris contorno', role: 'Separadores y contornos de 1px.' },
      text: { hex: '#14161A', name: 'Tinta grafito', role: 'Texto principal.' },
      text_muted: { hex: '#4C525C', name: 'Grafito claro', role: 'Texto secundario y metadatos.' },
      text_subtle: { hex: '#656C77', name: 'Grafito tenue', role: 'Placeholders y timestamps.' },
      success: { hex: '#15803D', name: 'Verde de exito', role: 'Operacion completada.' },
      danger: { hex: '#B42318', name: 'Rojo de error', role: 'Destruccion y error de validacion.' },
      warning: { hex: '#B45309', name: 'Ambar de aviso', role: 'Estado degradado o incompleto.' },
    },
    typography: {
      display: { family: 'Geist', weights: [500, 600], use_for: ['Titulos de pagina', 'Titulos de seccion'], avoid_for: ['Parrafos', 'Cualquier cosa bajo 18px'] },
      body: { family: 'Geist', weights: [400, 500], use_for: ['Interfaz', 'Parrafos', 'Botones', 'Formularios'], avoid_for: ['Columnas numericas comparables'] },
      mono: { family: 'Geist Mono', weights: [400, 500], use_for: ['IDs', 'Importes', 'Columnas numericas'], avoid_for: ['Prosa', 'Titulos'] },
    },
    shape: { radius_sm: 6, radius_md: 8, radius_lg: 12, border_width: 1 },
    spacing: { unit: 8, section_y: { sm: 56, md: 88, lg: 120 }, component_gap: { xs: 4, sm: 8, md: 16, lg: 24 } },
    durations_ms: { instant: 70, fast: 140, base: 220, slow: 320 },
    motion_personality: { energy: 2, elasticity: 1, directionality: 1, restraint: 4 },
  },

  warm_soft: {
    colors: {
      primary: { hex: '#C2410C', name: 'Terracota encendida', role: 'Accion principal, foco, estado activo.' },
      primary_deep: { hex: '#8C2C08', name: 'Barro cocido', role: 'Hover y pressed del primary.' },
      accent: { hex: '#0F766E', name: 'Verde salvia profundo', role: 'Etiquetas confirmadas y enlaces en texto.' },
      background: { hex: '#FFFBF5', name: 'Lino crudo', role: 'Fondo de pagina. Nunca blanco puro.' },
      surface: { hex: '#FBF1E4', name: 'Papel de algodon', role: 'Tarjetas y paneles.' },
      surface_elevated: { hex: '#FFFFFF', name: 'Blanco cal', role: 'Modales y popovers.' },
      border: { hex: '#E9D9C4', name: 'Arena tamizada', role: 'Contornos de 1px.' },
      text: { hex: '#2B1D12', name: 'Tinta sepia', role: 'Texto principal.' },
      text_muted: { hex: '#5B4A3B', name: 'Corteza seca', role: 'Texto secundario y ayudas de formulario.' },
      text_subtle: { hex: '#6F6054', name: 'Ceniza tibia', role: 'Placeholders y timestamps.' },
      success: { hex: '#2F6F4F', name: 'Verde de confirmacion', role: 'Guardado, confirmado.' },
      danger: { hex: '#A32F2B', name: 'Rojo de cancelacion', role: 'Cancelar, borrar, error.' },
      warning: { hex: '#8A5A0F', name: 'Ambar de aviso', role: 'Dato incompleto o conflicto.' },
    },
    typography: {
      display: { family: 'Fraunces', weights: [400, 600], use_for: ['Titulos de pagina', 'Titulos de seccion'], avoid_for: ['Parrafos', 'Botones', 'Cualquier cosa bajo 20px'] },
      body: { family: 'Nunito Sans', weights: [400, 600], use_for: ['Interfaz', 'Parrafos', 'Botones', 'Formularios'], avoid_for: ['Titulos por encima de 32px'] },
    },
    shape: { radius_sm: 8, radius_md: 12, radius_lg: 20, border_width: 1 },
    spacing: { unit: 8, section_y: { sm: 64, md: 96, lg: 128 }, component_gap: { xs: 8, sm: 12, md: 16, lg: 24 } },
    durations_ms: { instant: 80, fast: 160, base: 240, slow: 360 },
    motion_personality: { energy: 2, elasticity: 2, directionality: 2, restraint: 4 },
  },

  tech_utility: {
    colors: {
      primary: { hex: '#109E5B', name: 'Verde de senal', role: 'Accion principal, foco, estado activo.' },
      primary_deep: { hex: '#0B7343', name: 'Verde prensado', role: 'Hover y pressed del primary.' },
      accent: { hex: '#1F5EDA', name: 'Azul de enlace', role: 'Segundo nivel: enlaces y referencias cruzadas.' },
      background: { hex: '#FAFAFB', name: 'Gris papel', role: 'Fondo de pagina.' },
      surface: { hex: '#F1F2F4', name: 'Gris panel', role: 'Tablas, barras laterales y tarjetas.' },
      surface_elevated: { hex: '#FFFFFF', name: 'Blanco elevado', role: 'Modales, popovers y paleta de comandos.' },
      border: { hex: '#DEE0E5', name: 'Gris contorno', role: 'Lineas de tabla y contornos de 1px.' },
      text: { hex: '#14161A', name: 'Tinta grafito', role: 'Texto principal.' },
      text_muted: { hex: '#4C525C', name: 'Grafito claro', role: 'Encabezados de columna y metadatos.' },
      text_subtle: { hex: '#646B76', name: 'Grafito tenue', role: 'Placeholders y atajos de teclado.' },
      success: { hex: '#15803D', name: 'Verde de exito', role: 'Job completado, deploy sano.' },
      danger: { hex: '#B42318', name: 'Rojo de error', role: 'Fallo, borrado, validacion rota.' },
      warning: { hex: '#B45309', name: 'Ambar de aviso', role: 'Estado degradado.' },
    },
    typography: {
      display: { family: 'IBM Plex Sans', weights: [500, 600], use_for: ['Titulos de vista', 'Titulos de panel'], avoid_for: ['Parrafos largos'] },
      body: { family: 'IBM Plex Sans', weights: [400, 500], use_for: ['Interfaz', 'Tablas', 'Botones', 'Formularios'], avoid_for: ['Columnas numericas comparables'] },
      mono: { family: 'IBM Plex Mono', weights: [400, 500], use_for: ['IDs', 'Logs', 'Metricas', 'Cualquier columna numerica'], avoid_for: ['Prosa', 'Titulos'] },
    },
    shape: { radius_sm: 2, radius_md: 4, radius_lg: 6, border_width: 1 },
    spacing: { unit: 8, section_y: { sm: 40, md: 64, lg: 96 }, component_gap: { xs: 4, sm: 8, md: 12, lg: 16 } },
    durations_ms: { instant: 60, fast: 120, base: 200, slow: 300 },
    motion_personality: { energy: 2, elasticity: 1, directionality: 1, restraint: 5 },
  },

  brutalist_experimental: {
    colors: {
      primary: { hex: '#FF2D00', name: 'Rojo de alto voltaje', role: 'Acento unico: CTA, foco, subrayados. Usarlo poco es lo que lo hace funcionar.' },
      primary_deep: { hex: '#C42200', name: 'Rojo prensado', role: 'Hover y pressed del primary.' },
      accent: { hex: '#0033FF', name: 'Azul de contraste', role: 'Segundo acento, reservado a estados y etiquetas.' },
      background: { hex: '#F4F4F0', name: 'Papel industrial', role: 'Fondo de pagina.' },
      surface: { hex: '#E8E8E2', name: 'Bloque gris', role: 'Bloques y tarjetas.' },
      surface_elevated: { hex: '#FFFFFF', name: 'Blanco de corte', role: 'Modales y popovers.' },
      border: { hex: '#0A0A0A', name: 'Contorno negro', role: 'Bordes gruesos. El borde es estructura, no decoracion.' },
      text: { hex: '#0A0A0A', name: 'Negro de tinta', role: 'Texto principal.' },
      text_muted: { hex: '#3A3A38', name: 'Gris de plomo', role: 'Texto secundario.' },
      text_subtle: { hex: '#5C5C58', name: 'Gris ceniza', role: 'Metadatos y placeholders.' },
      success: { hex: '#0F7A3D', name: 'Verde confirmado', role: 'Operacion completada.' },
      danger: { hex: '#C42200', name: 'Rojo de corte', role: 'Error y destruccion.' },
      warning: { hex: '#8A5A0F', name: 'Ambar de aviso', role: 'Estado limite.' },
    },
    typography: {
      display: { family: 'Archivo Black', weights: [400], use_for: ['Titulares a pantalla completa', 'Numeros grandes'], avoid_for: ['Parrafos', 'Interfaz', 'Cualquier cosa bajo 24px'] },
      body: { family: 'Archivo', weights: [400, 600], use_for: ['Interfaz', 'Parrafos', 'Botones'], avoid_for: ['Titulares grandes'] },
    },
    shape: { radius_sm: 0, radius_md: 0, radius_lg: 0, border_width: 2 },
    spacing: { unit: 8, section_y: { sm: 64, md: 104, lg: 152 }, component_gap: { xs: 4, sm: 8, md: 16, lg: 32 } },
    durations_ms: { instant: 60, fast: 120, base: 200, slow: 300 },
    motion_personality: { energy: 4, elasticity: 2, directionality: 4, restraint: 2 },
  },
};

/** Patterns every contract starts with. Ten entries, the gate asks for 7. */
const FORBIDDEN_PATTERNS = [
  'Hero centrado con titulo enorme, subtitulo gris y dos botones lado a lado',
  'Fila de exactamente tres tarjetas con icono arriba, titulo y dos lineas de texto',
  'Texto con degradado (background-clip: text)',
  'Degradado morado a rosa en cualquier superficie',
  'Glassmorphism: backdrop-filter blur sobre fondos de color',
  'Inter como tipografia de titulos',
  'Emojis usados como iconos de interfaz',
  'Sombras difusas gigantes (blur mayor a 40px) para simular profundidad',
  'Buzzwords de landing SaaS en lugar de una promesa concreta: supercharge, streamline, empower, world-class, enterprise-grade',
  'Tarjeta dentro de tarjeta: dos niveles de elevacion en la misma region',
];

const AVOID_WORDS = [
  'revolucionario', 'transformador', 'innovador', 'disruptivo', 'de vanguardia',
  'cutting-edge', 'next-level', 'game-changing', 'seamless', 'effortless',
  'supercharge', 'streamline', 'world-class', 'enterprise-grade',
  'unlock your potential', 'all-in-one', 'todo en uno',
  'la solucion definitiva', 'lleva tu negocio al siguiente nivel', 'magico',
  'sin esfuerzo', 'empodera', 'sinergia', 'leverage', 'potencia tu',
  'descubre el poder de', 'no es solo X, es Y', 'imagina un mundo donde',
  'built for teams who ship', '✨', '🚀',
];

// ---------------------------------------------------------------------------
// argument parsing
// ---------------------------------------------------------------------------

function parseArgs(argv) {
  const options = { yes: false, force: false, dir: '.', projectRoot: process.cwd() };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--yes' || arg === '-y') options.yes = true;
    else if (arg === '--force' || arg === '-f') options.force = true;
    else if (arg === '--dir') {
      options.dir = argv[i + 1] || '.';
      i += 1;
    } else if (arg === '--preset') {
      options.preset = argv[i + 1];
      i += 1;
    } else if (!arg.startsWith('-')) options.projectRoot = path.resolve(arg);
  }
  return options;
}

// ---------------------------------------------------------------------------
// helpers
// ---------------------------------------------------------------------------

/** Load presets.json, or fail with an explanation instead of a stack trace. */
function loadPresets() {
  if (!fs.existsSync(PRESETS_FILE)) {
    throw new Error(`No encontre ${PRESETS_FILE}. El repo de criterio esta incompleto.`);
  }
  const parsed = JSON.parse(fs.readFileSync(PRESETS_FILE, 'utf8'));
  const presets = Array.isArray(parsed.presets) ? parsed.presets : [];
  if (presets.length === 0) throw new Error('presets/presets.json no tiene ningun preset.');
  return presets;
}

/**
 * Keep only the `_` documentation keys of a template node.
 * The interview inherits the teaching comments of templates/, never the
 * fictional brand that fills them. Docs travel; fiction does not.
 */
function docsOf(node) {
  if (!node || typeof node !== 'object') return {};
  return Object.fromEntries(Object.entries(node).filter(([key]) => key.startsWith('_')));
}

/** Load a template JSON, or an empty object when it is not there. */
function loadTemplate(name) {
  const file = path.join(TEMPLATES_DIR, name);
  if (!fs.existsSync(file)) return {};
  try {
    return JSON.parse(fs.readFileSync(file, 'utf8'));
  } catch {
    return {};
  }
}

/** Merge documentation keys in front of generated data. */
function withDocs(templateNode, data) {
  return { ...docsOf(templateNode), ...data };
}

/**
 * Best-effort BCP 47 tag for the dialect the user described in question 7.
 *
 * The free-text answer is the contract; this tag only exists so tooling can
 * branch on it. When the answer names no language we recognize, we say `und`
 * (BCP 47 for "undetermined") instead of asserting a language that was never
 * chosen — a contract that lies about its own language is worse than one that
 * admits it does not know.
 *
 * @param {string} dialect the raw answer to question 7
 * @returns {string}
 */
export function languageTag(dialect) {
  const text = String(dialect || '').toLowerCase();
  if (/espan|españ|castellano|spanish/.test(text)) {
    // Regional variants only when the answer actually names the country.
    if (/m[eé]xico|mexicano|mx\b/.test(text)) return 'es-MX';
    if (/espa[nñ]a|peninsular|es-es/.test(text)) return 'es-ES';
    if (/argentin|rioplatense|uruguay/.test(text)) return 'es-AR';
    return 'es-419';
  }
  if (/ingl[eé]s|english|en-us|en-gb/.test(text)) return 'en';
  if (/portugu[eé]s|portuguese|brasil/.test(text)) return 'pt-BR';
  if (/franc[eé]s|french/.test(text)) return 'fr';
  return 'und';
}

/** Clamp a number into 1..5, the scale every axis in criterio uses. */
function clampAxis(value, fallback) {
  const numeric = Number(value);
  if (!Number.isFinite(numeric)) return fallback;
  return Math.max(1, Math.min(5, Math.round(numeric)));
}

// ---------------------------------------------------------------------------
// the interview
// ---------------------------------------------------------------------------

const DEFAULTS = {
  product: 'Mi Producto',
  audience: 'Equipos de 2 a 10 personas que envian software cada semana',
  feeling: 'Precision sin friccion: se siente rapido y no pide atencion',
  presetId: null, // resolved to the first preset in presets.json
  brandColor: '',
  device: 'ambos',
  dialect: 'Espanol de Mexico, tuteo (tu / tienes / puedes). Nunca voseo.',
  hype: 2,
};

/** Read every line available on stdin. Used when there is no TTY. */
async function readPipedLines() {
  let data = '';
  for await (const chunk of input) data += chunk;
  return data.split(/\r?\n/);
}

/**
 * Build the ask() used by the interview.
 *
 * With a terminal it is a normal readline prompt. Without one — a pipe, a
 * test, a CI job — the answers are consumed from stdin in order and echoed,
 * so the interview stays scriptable instead of hanging on a prompt nobody
 * can see.
 */
async function createAsker(options) {
  if (input.isTTY) {
    const rl = readline.createInterface({ input, output });
    return {
      interactive: true,
      close: () => rl.close(),
      raw: (prompt) => rl.question(prompt),
      async ask(question, fallback) {
        const suffix = fallback ? color.gray(` [${fallback}]`) : '';
        const answer = (await rl.question(`${question}${suffix}\n${color.cyan('> ')}`)).trim();
        console.log('');
        return answer || fallback;
      },
    };
  }

  const lines = options.yes ? [] : await readPipedLines();
  let cursor = 0;
  return {
    interactive: false,
    close: () => {},
    raw: async () => '',
    async ask(question, fallback) {
      const suffix = fallback ? color.gray(` [${fallback}]`) : '';
      const piped = cursor < lines.length ? String(lines[cursor]).trim() : '';
      cursor += 1;
      const answer = piped || fallback;
      console.log(`${question}${suffix}`);
      console.log(`${color.cyan('> ')}${answer}`);
      console.log('');
      return answer;
    },
  };
}

async function runInterview(presets, options, asker) {
  const answers = { ...DEFAULTS };
  answers.presetId = options.preset || presets[0].id;

  if (options.yes) return answers;

  const ask = (question, fallback) => asker.ask(question, fallback);

  console.log('');
  console.log(color.bold('criterio · entrevista'));
  console.log(color.gray('Ocho preguntas. Ninguna es sobre hex ni sobre pixeles: eso lo deriva el script.'));
  console.log(color.gray('Enter deja el valor entre corchetes.'));
  console.log('');

  answers.product = await ask(color.bold('1/8 ') + '¿Que producto es? Nombre y, en una linea, que hace.', DEFAULTS.product);
  answers.audience = await ask(
    color.bold('2/8 ') + '¿Para quien es? Se especifico. "Todos" significa nadie, y el agente disena para nadie.',
    DEFAULTS.audience
  );
  answers.feeling = await ask(
    color.bold('3/8 ') + '¿Que SENSACION debe transmitir? Una frase, sin adjetivos de folleto.',
    DEFAULTS.feeling
  );

  console.log(color.bold('4/8 ') + 'Direccion visual de partida:');
  presets.forEach((preset, index) => {
    const brands = (preset.reference_brands || []).slice(0, 3).join(', ');
    console.log(`  ${color.bold(String(index + 1))}. ${preset.name} ${color.gray(brands ? `— ${brands}` : '')}`);
  });
  const presetAnswer = await ask(color.gray('Numero del 1 al ' + presets.length), '1');
  const presetIndex = Math.min(Math.max(parseInt(presetAnswer, 10) || 1, 1), presets.length) - 1;
  answers.presetId = presets[presetIndex].id;

  answers.brandColor = await ask(
    color.bold('5/8 ') + '¿Ya tienes color de marca? Pega el hex. Si no, Enter y se usa el del preset.',
    ''
  );
  answers.device = await ask(
    color.bold('6/8 ') + '¿Donde se usa principalmente? movil / escritorio / ambos',
    DEFAULTS.device
  );
  answers.dialect = await ask(
    color.bold('7/8 ') + '¿En que idioma y con que dialecto habla el producto? Se literal: di que si y que no.',
    DEFAULTS.dialect
  );
  answers.hype = await ask(
    color.bold('8/8 ') + 'Nivel de hype del copy, 1 a 5. 1 = una nota tecnica. 5 = un lanzamiento de consola.',
    String(DEFAULTS.hype)
  );

  return answers;
}

// ---------------------------------------------------------------------------
// contract construction
// ---------------------------------------------------------------------------

function buildContract(answers, preset, templates) {
  const notes = [];
  const tokens = PRESET_TOKENS[preset.id] || PRESET_TOKENS.modern_minimal;
  if (!PRESET_TOKENS[preset.id]) {
    notes.push(
      `El preset "${preset.id}" no tiene tokens concretos en init.mjs; se usaron los de modern_minimal como base. Revisa la paleta antes de construir.`
    );
  }

  const colors = JSON.parse(JSON.stringify(tokens.colors));

  // Question 5: the user's own brand color replaces the preset primary, and
  // the pressed shade is derived instead of asked for.
  const userHex = normalizeHex(answers.brandColor);
  if (answers.brandColor && !userHex) {
    notes.push(`"${answers.brandColor}" no es un hex valido, asi que se conservo el primary del preset.`);
  }
  if (userHex) {
    colors.primary = { hex: userHex, name: 'Color de marca', role: 'Accion principal, foco, estado activo.' };
    colors.primary_deep = {
      hex: adjustLightness(userHex, -0.14),
      name: 'Color de marca, presionado',
      role: 'Hover y pressed del primary. Derivado del primary, no elegido aparte.',
    };
    notes.push('Renombra "Color de marca" por un nombre descriptivo propio ("Ambar de fragua", no "naranja"): el nombre es lo que impide que el modelo lo sustituya por un vecino de la paleta.');

    const hsl = hexToHsl(userHex);
    if (hueInRange(hsl.h, DEFAULT_RESTRICTED_HUE_RANGE)) {
      notes.push(
        `AVISO: tu primary tiene hue ${Math.round(hsl.h)}°, dentro de la zona restringida [${DEFAULT_RESTRICTED_HUE_RANGE.join(', ')}]. El gate va a fallar. Si el morado es una decision real, declara el arquetipo Magician o agrega "purple_as_primary" a allowed_behaviors — y escribe por que.`
      );
    }
  }

  // Contrast is checked here, not only at the gate: a warning while the user
  // is still in the terminal is worth more than one in CI.
  const ratio = contrastRatio(colors.text.hex, colors.background.hex);
  if (ratio < 4.5) {
    notes.push(`El contraste de texto sobre fondo es ${formatContrastRatio(ratio)} y el minimo es 4.50:1. Ajusta tokens.colors.text.`);
  }

  const archetypePrimary = preset.archetype?.primary || 'Sage';
  const archetypeSecondary = preset.archetype?.secondary || '';
  const axes = preset.axes || {};
  const voiceDefaults = preset.voice_defaults || {};

  // Voice axes: preset defaults, the user's hype, and then the archetype has
  // the last word — because an archetype that does not restrict is decoration.
  const requestedHype = clampAxis(answers.hype, DEFAULTS.hype);
  const toneAxes = {
    directness: clampAxis(voiceDefaults.directness, 4),
    warmth: clampAxis(voiceDefaults.warmth, 3),
    technicality: clampAxis(voiceDefaults.technicality, 3),
    provocation: clampAxis(voiceDefaults.provocation, 2),
    hype: requestedHype,
  };

  const rule = ARCHETYPE_RULES[archetypePrimary];
  if (rule) {
    const current = toneAxes[rule.axis];
    if (rule.op === '<=' && current > rule.value) {
      toneAxes[rule.axis] = rule.value;
      notes.push(
        `Pediste ${rule.axis} ${current} pero el arquetipo ${archetypePrimary} exige ${rule.axis} <= ${rule.value}. Se ajusto a ${rule.value}. Si querias el ${current}, cambia el arquetipo: las dos cosas a la vez no se sostienen.`
      );
    } else if (rule.op === '>=' && current < rule.value) {
      toneAxes[rule.axis] = rule.value;
      notes.push(
        `El arquetipo ${archetypePrimary} exige ${rule.axis} >= ${rule.value} y tenias ${current}. Se ajusto a ${rule.value}.`
      );
    }
  }

  const device = String(answers.device || 'ambos').toLowerCase();
  const isMobile = device.startsWith('mov') || device.startsWith('mob');

  const brandTemplate = templates.brand || {};
  const voiceTemplate = templates.voice || {};
  const motionTemplate = templates.motion || {};

  // -- brand.json ------------------------------------------------------------
  const brand = {
    _generado_por: 'criterio · scripts/init.mjs. Editalo: la entrevista te da un punto de partida verificable, no un resultado final.',
    _regla_operativa: brandTemplate._regla_operativa,
    schema_version: '1.0',
    brand: {
      name: answers.product,
      product: answers.product,
      tagline: answers.feeling,
      positioning: `${answers.product} para ${answers.audience}.`,
      audience: [answers.audience],
      primary_device: device,
      archetype: withDocs(brandTemplate.brand?.archetype, {
        primary: archetypePrimary,
        secondary: archetypeSecondary,
        ui_translation: `Direccion ${preset.name}. ${(preset.token_defaults && preset.token_defaults.color) || ''}`.trim(),
        allowed_behaviors: preset.choose_when || [],
        forbidden_behaviors: preset.avoid_when || [],
      }),
    },
    visual_posture: withDocs(brandTemplate.visual_posture, {
      density: clampAxis(axes.density, 3),
      expression: clampAxis(axes.expression, 3),
      geometry: clampAxis(axes.geometry, 3),
      warmth: clampAxis(axes.warmth, 3),
      editoriality: clampAxis(axes.editoriality, 2),
      materiality: clampAxis(axes.materiality, 1),
      rationale: {
        _pendiente: 'ESCRIBE UNA FRASE POR EJE. Los numeros vienen del preset; la justificacion es tuya y es lo unico que convierte una eleccion en una decision.',
        density: `Heredado de ${preset.name}. Justificalo con tu producto.`,
        expression: `Heredado de ${preset.name}. Justificalo con tu producto.`,
        geometry: `Heredado de ${preset.name}. Justificalo con tu producto.`,
        warmth: `Heredado de ${preset.name}. Justificalo con tu producto.`,
        editoriality: `Heredado de ${preset.name}. Justificalo con tu producto.`,
        materiality: `Heredado de ${preset.name}. Justificalo con tu producto.`,
      },
    }),
    tokens: withDocs(brandTemplate.tokens, {
      colors: colors,
      typography: tokens.typography,
      shape: tokens.shape,
      spacing: tokens.spacing,
    }),
    component_rules: {
      _nota: 'Version corta y tipada para el agente. La version larga, en prosa y con el POR QUE, vive en COMPONENT_RULES.md.',
      button: {
        variants: ['primary', 'secondary', 'ghost', 'danger'],
        rules: [
          'Un solo boton primary visible por vista. Si hay dos, uno esta mal clasificado.',
          `Altura minima ${isMobile ? 48 : 44}px (objetivo tactil).`,
          'radius_md. Nunca pill (999px) ni cuadrado si el sistema no lo es.',
          'El label empieza con un verbo: "Guardar cambios", no "Cambios".',
          'El variant danger solo aparece en acciones irreversibles y siempre con confirmacion previa.',
          'Estado loading: el ancho del boton no cambia. Se reserva el espacio del label.',
        ],
      },
      card: {
        variants: ['default', 'interactive'],
        rules: [
          'Prohibida la tarjeta dentro de tarjeta. Un solo nivel de elevacion por region.',
          'Fondo surface sobre background. surface_elevated solo en modal y popover.',
          'Borde de border_width en border. Sombra unicamente si la tarjeta es clickeable.',
          'radius_lg en la tarjeta, radius_md en sus elementos internos. Nunca al reves.',
          'Si es interactive, toda la tarjeta es el area clickeable y lleva focus-visible propio.',
        ],
      },
      form: {
        variants: ['stacked', 'inline'],
        rules: [
          'Label visible siempre, arriba del campo. El placeholder nunca sustituye al label.',
          `Altura de campo ${isMobile ? 48 : 44}px, radius_sm, borde de border_width.`,
          'El error va debajo del campo, en danger, con texto que dice como corregirlo.',
          'La validacion corre al salir del campo (blur), nunca en cada tecla.',
          'Un campo por fila salvo pares naturales (fecha + hora).',
        ],
      },
      navigation: {
        variants: isMobile ? ['mobile_tabs', 'topbar'] : ['sidebar', 'topbar'],
        rules: [
          'Maximo 5 destinos de primer nivel. El sexto obliga a repensar la arquitectura de informacion.',
          'El item activo se marca con color de texto y una barra, nunca solo con negrita.',
          isMobile
            ? 'En movil la navegacion es de pestanas inferiores, no hamburguesa.'
            : 'La navegacion no colapsa ni se anima al hacer scroll.',
          'Cada item lleva label de texto. Iconos solos, prohibidos.',
        ],
      },
      modal: {
        variants: ['dialog', 'confirm'],
        rules: [
          'Solo para decisiones que bloquean: confirmar, destruir, o capturar un dato sin el cual no se sigue.',
          'Cierra con Escape, con clic afuera y con un boton de cierre visible. Las tres.',
          'El foco entra al modal al abrir y regresa al disparador al cerrar. Trampa de foco obligatoria.',
          'Fondo surface_elevated, radius_lg, ancho maximo 520px.',
          'Prohibido el modal que abre otro modal.',
        ],
      },
    },
    anti_slop: withDocs(brandTemplate.anti_slop, {
      forbidden_colors: ['#6366F1', '#8B5CF6', '#A855F7'],
      restricted_hue_range_hsl: DEFAULT_RESTRICTED_HUE_RANGE,
      forbidden_patterns: FORBIDDEN_PATTERNS,
    }),
    validation: withDocs(brandTemplate.validation, {
      min_contrast_body: 4.5,
      max_fonts: 2,
      max_radius_values: 3,
      max_primary_color_usage_percent: 18,
    }),
  };

  // -- voice.json ------------------------------------------------------------
  const voice = {
    _generado_por: 'criterio · scripts/init.mjs',
    _regla_operativa: voiceTemplate._regla_operativa,
    schema_version: '1.0',
    voice: {
      name: answers.product,
      language: languageTag(answers.dialect),
      dialect: answers.dialect,
      _nota_dialect: voiceTemplate.voice?._nota_dialect,
      tone_axes: withDocs(voiceTemplate.voice?.tone_axes, {
        ...toneAxes,
        rationale: {
          _pendiente: 'Una frase por eje, igual que en visual_posture.',
          directness: `Heredado de ${preset.name}.`,
          warmth: `Heredado de ${preset.name}.`,
          technicality: `Heredado de ${preset.name}.`,
          provocation: `Heredado de ${preset.name}.`,
          hype: `Pediste ${requestedHype}; el arquetipo ${archetypePrimary} lo dejo en ${toneAxes.hype}.`,
        },
      }),
      principles: [
        'Numeros concretos, nunca adjetivos: "3 pendientes", no "varios pendientes".',
        'Primero que paso, despues que hacer. Todo mensaje de error trae la salida.',
        'El producto nunca se atribuye el merito del trabajo del usuario.',
        'Si algo se puede decir en 8 palabras, no se dice en 20.',
      ],
      vibe: answers.feeling,
      _nota_vibe: voiceTemplate.voice?._nota_vibe,
      avoid_words: AVOID_WORDS,
      _nota_avoid_words: voiceTemplate.voice?._nota_avoid_words,
      safe_words: [
        'guardado', 'listo', 'pendiente', 'revisar', 'confirmar', 'cambiar',
        'tu cuenta', 'tu equipo', 'sin cambios', 'a tiempo',
      ],
      sentence_rules: {
        prefer: [
          'Frases de 12 palabras o menos en interfaz; hasta 20 en textos de ayuda.',
          'Voz activa con sujeto explicito: "Guardamos tu cambio", no "El cambio ha sido guardado".',
          'Verbo al principio en botones y acciones.',
          'Cifras en digitos: "3 elementos", no "tres elementos".',
        ],
        avoid: [
          'Tricolon: tres elementos en serie como recurso retorico ("rapido, simple y potente"). Prohibido.',
          'Voz pasiva y construcciones con "ha sido".',
          'Signos de exclamacion en la interfaz.',
          'Preguntas retoricas como titulo de seccion.',
          'Title Case en espanol: mayuscula solo en la primera palabra.',
        ],
      },
      cta_style: 'Directo y descriptivo del resultado, nunca del esfuerzo. Un CTA dice que va a pasar despues del clic.',
      cta_primary: { channel: 'app_signup', examples: ['Crear mi cuenta', 'Empezar ahora'] },
      cta_secondary: {
        channel: 'contacto',
        examples: ['Ver como funciona'],
        rule: 'El secundario nunca compite visualmente con el primario: variant ghost, mismo tamano, sin fondo.',
      },
      code_switching: withDocs(voiceTemplate.voice?.code_switching, {
        allowed: ['dashboard', 'login', 'email', 'link', 'backup'],
        forbidden: ['insight', 'onboarding', 'workflow', 'feature', 'user', 'tracking', 'engagement'],
        rule: 'Se permite el anglicismo solo cuando ya es la palabra que el usuario dice en voz alta. Ante la duda, se traduce.',
      }),
    },
  };

  // -- motion.json -----------------------------------------------------------
  const motion = {
    _generado_por: 'criterio · scripts/init.mjs',
    _regla_operativa: motionTemplate._regla_operativa,
    schema_version: '1.0',
    personality: withDocs(motionTemplate.personality, tokens.motion_personality),
    durations_ms: withDocs(motionTemplate.durations_ms, tokens.durations_ms),
    easing: {
      _nota: motionTemplate.easing?._nota,
      default: 'cubic-bezier(0.2, 0.7, 0.2, 1)',
      entrance: 'cubic-bezier(0.16, 1, 0.3, 1)',
      exit: 'cubic-bezier(0.4, 0, 1, 1)',
      emphasis: 'cubic-bezier(0.34, 1.06, 0.64, 1)',
    },
    easing_gsap: {
      _nota: motionTemplate.easing_gsap?._nota,
      default: 'power2.out',
      entrance: 'expo.out',
      exit: 'power2.in',
      emphasis: 'back.out(1.06)',
    },
    safe_props: ['transform', 'opacity', 'color', 'background-color', 'border-color', 'box-shadow', 'clip-path'],
    unsafe_props: ['width', 'height', 'padding', 'margin', 'top', 'left', 'right', 'bottom'],
    _nota_props: motionTemplate._nota_props,
    stagger: { subtle: 0.06, tight: 0.03, max_items: 8 },
    rules: [
      'Entrada con ease-out. Salida con ease-in. Nunca al reves.',
      'El feedback de una interaccion directa (clic, hover, tecla) nunca pasa de 200ms.',
      'Solo se animan propiedades de safe_props. Si necesitas una de unsafe_props, cambia el enfoque.',
      'Los reveals de texto van por linea con clip-path, nunca letra por letra.',
      'Nada se anima dos veces: si un elemento ya entro, no vuelve a entrar al hacer scroll.',
      'Un solo elemento en movimiento por region de la pantalla.',
      'Todo respeta prefers-reduced-motion sin excepciones.',
    ],
    reduced_motion: {
      strategy: 'disable_transform',
      css_class: 'motion-reduce:transition-none motion-reduce:transform-none motion-reduce:animate-none',
      keep_animating: ['opacity', 'color', 'background-color', 'border-color'],
    },
  };

  return { brand, voice, motion, notes, preset, tokens, isMobile };
}

// ---------------------------------------------------------------------------
// COMPONENT_RULES.md
// ---------------------------------------------------------------------------

/** Pick the reading of an axis by band: 1-2 low, 3 middle, 4-5 high. */
function band(value, low, mid, high) {
  if (value <= 2) return low;
  if (value === 3) return mid;
  return high;
}

function buildComponentRules({ brand, voice, motion, preset }) {
  const colors = brand.tokens.colors;
  const shape = brand.tokens.shape;
  const posture = brand.visual_posture;
  const hex = (role) => (colors[role] ? colors[role].hex : '—');
  const name = (role) => (colors[role] ? colors[role].name : '');
  const fonts = Object.entries(brand.tokens.typography)
    .filter(([key]) => !key.startsWith('_'))
    .map(([role, def]) => `| \`${role}\` | ${def.family} | ${(def.use_for || []).join(', ')} | ${(def.avoid_for || []).join(', ')} |`)
    .join('\n');

  const componentSections = Object.entries(brand.component_rules)
    .filter(([key]) => !key.startsWith('_'))
    .map(([component, definition]) => {
      const rules = definition.rules.map((r) => `- ${r}`).join('\n');
      return `### ${component}\n\nVariantes: ${definition.variants.map((v) => `\`${v}\``).join(', ')}\n\n${rules}`;
    })
    .join('\n\n');

  return `# COMPONENT_RULES.md — ${brand.brand.product}

> Generado por criterio. **Este es el archivo que el agente lee antes de escribir
> cualquier componente.** \`brand.json\` tiene los valores; esto tiene el POR QUE.
> Si los dos se contradicen, gana \`brand.json\` y hay que corregir este archivo.

Direccion visual de partida: **${preset.name}**${preset.reference_brands ? ` (referencias: ${preset.reference_brands.slice(0, 3).join(', ')})` : ''}.
Arquetipo: **${brand.brand.archetype.primary}**${brand.brand.archetype.secondary ? ` con ${brand.brand.archetype.secondary} de fondo` : ''}.

---

## 0. Antes de escribir una sola linea

1. Lee \`brand.json\`. No inventes un token que no este ahi: si te falta uno, **pregunta**.
2. Lee \`voice.json\` antes de escribir cualquier texto visible, incluidos placeholders y estados vacios.
3. Si una decision no esta cubierta aqui, resuelvela con el eje numerico mas cercano de \`visual_posture\` y dilo en tu respuesta.

---

## 1. Postura visual

| Eje | Valor | Que significa aqui |
|---|---|---|
| density | ${posture.density}/5 | ${band(posture.density, 'Aire generoso. Menos cosas por pantalla es la decision, no un descuido.', 'Densidad media: agrupa, no aprietes.', 'Cabe mas informacion por pantalla a proposito. Gaps chicos.')} |
| expression | ${posture.expression}/5 | ${band(posture.expression, 'Neutralidad deliberada. La personalidad no va en la decoracion.', 'Personalidad en pocos lugares y siempre los mismos.', 'Se esperan decisiones visuales fuertes y consistentes.')} |
| geometry | ${posture.geometry}/5 | ${band(posture.geometry, 'Formas suaves. El angulo recto se lee frio aqui.', 'Redondeo moderado, sin llamar la atencion.', 'Esquinas casi vivas. Radios chicos.')} |
| warmth | ${posture.warmth}/5 | ${band(posture.warmth, 'Paleta fria. El color de marca es el unico punto de calor.', 'Neutra: el acento hace todo el trabajo de temperatura.', 'Paleta calida. Nada de blanco puro ni grises azulados.')} |
| editoriality | ${posture.editoriality}/5 | ${band(posture.editoriality, 'Interfaz pura. La tipografia sirve, no protagoniza.', 'La tipografia tiene voz en titulos, no en la interfaz.', 'La tipografia protagoniza: escala amplia, jerarquia marcada.')} |
| materiality | ${posture.materiality}/5 | ${band(posture.materiality, 'Plano. La profundidad la da el contraste, no la sombra.', 'Capas y sombras cortas para separar niveles.', 'Textura y profundidad explicitas, con moderacion.')} |

---

## 2. Color

| Rol | Hex | Nombre | Cuando |
|---|---|---|---|
| primary | \`${hex('primary')}\` | ${name('primary')} | Accion principal, foco, estado activo. **Maximo ${brand.validation.max_primary_color_usage_percent}% del area visible.** |
| primary_deep | \`${hex('primary_deep')}\` | ${name('primary_deep')} | Hover y pressed del primary. |
| accent | \`${hex('accent')}\` | ${name('accent')} | Segundo nivel. Nunca compite con primary en la misma vista. |
| background | \`${hex('background')}\` | ${name('background')} | Fondo de pagina. |
| surface | \`${hex('surface')}\` | ${name('surface')} | Tarjetas y paneles. |
| surface_elevated | \`${hex('surface_elevated')}\` | ${name('surface_elevated')} | Solo modales y popovers. |
| border | \`${hex('border')}\` | ${name('border')} | Unico color de borde del sistema. |
| text | \`${hex('text')}\` | ${name('text')} | Texto principal. |
| text_muted | \`${hex('text_muted')}\` | ${name('text_muted')} | Texto secundario. |
| text_subtle | \`${hex('text_subtle')}\` | ${name('text_subtle')} | Placeholders y metadatos. |

Reglas:

- Consume el color por su variable de componente (\`--button-bg-primary\`), no por su hex ni por su primitivo.
- Contraste minimo de texto normal: **${brand.validation.min_contrast_body}:1**. Si no llega, no se envia.
- Prohibidos por contrato: ${brand.anti_slop.forbidden_colors.join(', ')}. Y cualquier hue entre ${brand.anti_slop.restricted_hue_range_hsl[0]} y ${brand.anti_slop.restricted_hue_range_hsl[1]}.

---

## 3. Tipografia

| Rol | Familia | Usar en | NO usar en |
|---|---|---|---|
${fonts}

Maximo **${brand.validation.max_fonts} familias** en todo el producto. La jerarquia se construye con tamano y peso, no agregando una tercera fuente.

---

## 4. Forma y espacio

- Radios: \`radius_sm ${shape.radius_sm}px\`, \`radius_md ${shape.radius_md}px\`, \`radius_lg ${shape.radius_lg}px\`. **No existe un cuarto valor.**
- Grosor de borde: ${shape.border_width}px, uno solo en todo el sistema.
- Unidad base de espacio: ${brand.tokens.spacing.unit}px. Todo espaciado es multiplo de esa unidad.
- Aire vertical entre secciones: ${Object.values(brand.tokens.spacing.section_y).join(' / ')}px.

---

## 5. Movimiento

- Duraciones, y nada mas que estas: ${Object.entries(motion.durations_ms).filter(([k]) => !k.startsWith('_')).map(([k, v]) => `\`${k}\` ${v}ms`).join(', ')}.
- Entrada con \`ease-entrance\`, salida con \`ease-exit\`. Invertirlo es la causa numero uno de que algo "se sienta raro".
- Se animan **solo**: ${motion.safe_props.join(', ')}.
- No se animan **nunca**: ${motion.unsafe_props.join(', ')}. Animar layout dispara reflow en cada frame. Para mover, \`transform\`. Para revelar, \`clip-path\`.
- Todo respeta \`prefers-reduced-motion\`.

---

## 6. Componentes

${componentSections}

---

## 7. Texto dentro de la interfaz

- Dialecto: ${voice.voice.dialect}
- Hype permitido: ${voice.voice.tone_axes.hype}/5.
- Palabras prohibidas (extracto): ${voice.voice.avoid_words.slice(0, 8).join(', ')}. La lista completa esta en \`voice.json\`.
- Nada de tricolon, nada de Title Case, nada de signos de exclamacion en interfaz.

---

## 8. Lo que esta prohibido en este proyecto

${brand.anti_slop.forbidden_patterns.map((p) => `- ${p}`).join('\n')}

---

Verifica con:

\`\`\`bash
npx criterio gate
\`\`\`
`;
}

// ---------------------------------------------------------------------------
// writing
// ---------------------------------------------------------------------------

/**
 * Never overwrite by surprise. With a terminal it asks; without one it keeps
 * the existing file and says so. `--force` is the only way to destroy work.
 */
async function confirmOverwrite(file, options, asker) {
  if (!fs.existsSync(file)) return true;
  if (options.force) return true;
  if (!asker.interactive) return false;
  const answer = (
    await asker.raw(`${color.yellow('Ya existe')} ${path.basename(file)}. ¿Lo sobrescribo? [s/N] `)
  )
    .trim()
    .toLowerCase();
  return answer === 's' || answer === 'si' || answer === 'y';
}

async function main() {
  const options = parseArgs(process.argv.slice(2));
  const presets = loadPresets();
  const asker = await createAsker(options);
  const answers = await runInterview(presets, options, asker);

  const preset = presets.find((p) => p.id === answers.presetId) || presets[0];
  const templates = {
    brand: loadTemplate('brand.json'),
    voice: loadTemplate('voice.json'),
    motion: loadTemplate('motion.json'),
  };

  const built = buildContract(answers, preset, templates);
  const outDir = path.resolve(options.projectRoot, options.dir);
  fs.mkdirSync(outDir, { recursive: true });

  const files = [
    { name: 'brand.json', content: `${JSON.stringify(built.brand, null, 2)}\n` },
    { name: 'voice.json', content: `${JSON.stringify(built.voice, null, 2)}\n` },
    { name: 'motion.json', content: `${JSON.stringify(built.motion, null, 2)}\n` },
    { name: 'COMPONENT_RULES.md', content: buildComponentRules(built) },
  ];

  const written = [];
  const skipped = [];

  for (const file of files) {
    const target = path.join(outDir, file.name);
    // eslint-disable-next-line no-await-in-loop
    const allowed = await confirmOverwrite(target, options, asker);
    if (!allowed) {
      skipped.push(file.name);
      continue;
    }
    fs.writeFileSync(target, file.content, 'utf8');
    written.push(file.name);
  }
  asker.close();

  console.log('');
  console.log(color.bold('criterio · contrato escrito'));
  console.log(color.gray(`destino: ${outDir}`));
  console.log('');
  for (const name of written) console.log(`  ${color.green('+')} ${name}`);
  for (const name of skipped) console.log(`  ${color.yellow('=')} ${name} ${color.gray('(ya existia, no se toco — usa --force para sobrescribir)')}`);

  // brand.css is compiled, never hand-written.
  if (written.includes('brand.json')) {
    const tokensResult = writeTokens({ projectRoot: outDir, quiet: true });
    console.log(`  ${color.green('+')} brand.css ${color.gray(`(${tokensResult.counts.primitives} primitivos · ${tokensResult.counts.semantic} semanticos · ${tokensResult.counts.component} de componente)`)}`);
  }

  if (written.length === 0) {
    console.log('');
    console.log(color.yellow('No se escribio nada: ya tenias un contrato aqui.'));
    console.log(color.gray('Usa --force si quieres reemplazarlo, o corre el gate sobre el que ya existe.'));
    console.log('');
    return;
  }

  if (built.notes.length > 0) {
    console.log('');
    console.log(color.bold('Lee esto antes de seguir:'));
    for (const note of built.notes) console.log(`  ${color.yellow('·')} ${note}`);
  }

  console.log('');
  console.log(color.bold('Siguiente paso:'));
  console.log(`  ${color.cyan('npx criterio gate')}   ${color.gray('verifica el contrato. Exit 0 = pasa.')}`);
  console.log('');
  console.log(color.gray('Y despues, en tu agente: "Lee brand.json y COMPONENT_RULES.md antes de escribir cualquier componente."'));
  console.log('');
}

// CLI entry point. Importing this file never runs the interview and never
// writes anything — the same guard tokens.mjs uses. Without it, any `import`
// of this module (a test, a tool, another script) starts asking questions and
// drops a contract into whatever directory happened to be the cwd.
if (import.meta.url === `file://${process.argv[1]}`) {
  main().catch((error) => {
    console.error('');
    console.error(color.red(error.message));
    console.error('');
    process.exit(1);
  });
}
