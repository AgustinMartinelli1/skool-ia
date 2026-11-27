#!/usr/bin/env node
/**
 * gate.mjs — the criterio anti-slop gate.
 *
 * Loads brand.json / voice.json / motion.json from ./brand/ or the project
 * root, runs the 8 binary checks, and prints what it actually found.
 *
 * Exit codes: 0 = PASS, 1 = FAIL. That is the whole contract with CI.
 *
 * Usage:
 *   node scripts/gate.mjs [ruta-del-proyecto]
 *   node scripts/gate.mjs --json
 */

import path from 'node:path';
import { runAllChecks } from './lib/checks.js';
import { loadContract } from './lib/contract.js';
import { color, mark, rule } from './lib/term.js';

const args = process.argv.slice(2);
const asJson = args.includes('--json');
const positional = args.filter((arg) => !arg.startsWith('-'));
const projectRoot = path.resolve(positional[0] || process.cwd());

/** Indent a multi-line string so wrapped output stays aligned. */
function indent(text, prefix = '     ') {
  return String(text)
    .split('\n')
    .map((line) => prefix + line)
    .join('\n');
}

/** Wrap prose to a readable width without breaking words. */
function wrapText(text, width = 66) {
  const words = String(text).split(/\s+/);
  const lines = [];
  let current = '';
  for (const word of words) {
    if (current.length === 0) current = word;
    else if (current.length + 1 + word.length <= width) current += ` ${word}`;
    else {
      lines.push(current);
      current = word;
    }
  }
  if (current) lines.push(current);
  return lines.join('\n');
}

function printNoContract(contract) {
  console.log('');
  console.log(color.bold('criterio · gate'));
  console.log(rule());
  console.log('');
  console.log(color.red('No encontre ningun contrato en este proyecto.'));
  console.log('');
  console.log('Busque brand.json, voice.json y motion.json en:');
  console.log(color.gray(`  ${path.join(projectRoot, 'brand')}/`));
  console.log(color.gray(`  ${projectRoot}/`));
  console.log('');
  console.log('Sin contrato no hay nada que verificar. Crealo con la entrevista:');
  console.log('');
  console.log(color.cyan('  npx criterio init'));
  console.log('');
  console.log(
    color.gray('Si ya lo tienes en otra carpeta, pasa la ruta: npx criterio gate ./mi-app')
  );
  if (contract.errors.length > 0) {
    console.log('');
    console.log(color.yellow('Ademas, estos archivos existen pero no son JSON valido:'));
    for (const { file, error } of contract.errors) {
      console.log(color.gray(`  ${path.relative(projectRoot, file) || file}: ${error}`));
    }
  }
  console.log('');
}

function main() {
  const contract = loadContract(projectRoot);

  if (!contract.found) {
    if (asJson) {
      console.log(JSON.stringify({ pass: false, reason: 'contract_not_found', projectRoot }, null, 2));
    } else {
      printNoContract(contract);
    }
    process.exit(1);
  }

  const results = runAllChecks(contract);
  const failed = results.filter((result) => !result.pass);

  if (asJson) {
    console.log(
      JSON.stringify(
        { pass: failed.length === 0, projectRoot, checks: results },
        null,
        2
      )
    );
    process.exit(failed.length === 0 ? 0 : 1);
  }

  console.log('');
  console.log(color.bold('criterio · gate'));
  console.log(rule());
  const loadedFrom = Object.entries(contract.paths)
    .filter(([, file]) => file)
    .map(([name, file]) => `${name}.json ${color.gray(`(${path.relative(projectRoot, file) || file})`)}`);
  console.log(color.gray('contrato: ') + loadedFrom.join(color.gray(' · ')));

  for (const { label, id, pass, actual, expected, fix } of results) {
    console.log('');
    console.log(`${mark(pass)} ${color.bold(label)} ${color.gray(id)}`);
    console.log(indent(`${color.gray('real:')}     ${actual}`));
    if (!pass) {
      console.log(indent(`${color.gray('esperado:')} ${expected}`));
      console.log('');
      console.log(indent(color.yellow(wrapText(fix)), '     '));
    }
  }

  const passed = results.length - failed.length;
  console.log('');
  console.log(rule());
  if (failed.length === 0) {
    console.log(
      `${color.green(color.bold('PASS'))} — ${passed}/${results.length} checks. El contrato esta limpio.`
    );
    console.log('');
    console.log(
      color.gray('Siguiente paso: dile a tu agente "lee brand.json y COMPONENT_RULES.md antes de escribir cualquier componente".')
    );
    console.log('');
    process.exit(0);
  }

  console.log(
    `${color.red(color.bold('FAIL'))} — ${passed}/${results.length} checks. Falla: ${failed
      .map((result) => result.id)
      .join(', ')}.`
  );
  console.log('');
  console.log(color.gray('Arregla el contrato y vuelve a correr el gate. Exit 1.'));
  console.log('');
  process.exit(1);
}

main();
