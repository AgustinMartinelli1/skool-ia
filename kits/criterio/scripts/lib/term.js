/**
 * term.js — terminal output helpers.
 *
 * ANSI when there is a TTY, plain text when there is not. Piping the gate into
 * a file or a CI log must produce something a human can still read.
 */

const supportsColor =
  process.stdout.isTTY === true &&
  !process.env.NO_COLOR &&
  process.env.TERM !== 'dumb';

const ESC = String.fromCharCode(27);

/** Wrap text in an ANSI code, or return it untouched when color is off. */
function wrap(open, close) {
  return (text) => (supportsColor ? `${ESC}[${open}m${text}${ESC}[${close}m` : String(text));
}

export const color = {
  enabled: supportsColor,
  bold: wrap(1, 22),
  dim: wrap(2, 22),
  red: wrap(31, 39),
  green: wrap(32, 39),
  yellow: wrap(33, 39),
  blue: wrap(34, 39),
  cyan: wrap(36, 39),
  gray: wrap(90, 39),
};

/** Pass/fail marker. Falls back to ASCII when there is no TTY. */
export function mark(pass) {
  if (!supportsColor) return pass ? '[OK]  ' : '[FAIL]';
  return pass ? color.green('✅') : color.red('❌');
}

/** A horizontal rule sized for a terminal, capped so it never wraps. */
export function rule(char = '─') {
  const width = Math.min(process.stdout.columns || 72, 72);
  return color.gray(char.repeat(width));
}

/** Print a section heading. */
export function heading(text) {
  console.log('');
  console.log(color.bold(text));
  console.log(rule());
}
