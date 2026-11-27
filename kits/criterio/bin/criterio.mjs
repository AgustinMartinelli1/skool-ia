#!/usr/bin/env node
/**
 * criterio — un solo comando delante de los scripts.
 *
 * Existe por una razón concreta: `node scripts/init.mjs` obliga a saber dónde
 * está el repo. `npx criterio init` no. Es la diferencia entre que alguien que
 * no programa complete el quickstart o lo abandone en el paso 2.
 *
 * No hace nada más que delegar. Cada subcomando es el script que ya existía,
 * con sus mismos argumentos y su mismo código de salida — el gate sigue
 * saliendo 0/1 y CI no se entera de que este archivo existe.
 */

import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const SCRIPTS = path.resolve(HERE, '..', 'scripts');

const COMMANDS = {
  init: { file: 'init.mjs', help: 'Entrevista de 8 preguntas → escribe el contrato en esta carpeta.' },
  gate: { file: 'gate.mjs', help: 'Verifica el contrato. Exit 0 = pasa · exit 1 = falla.' },
  tokens: { file: 'tokens.mjs', help: 'Recompila brand.css desde brand.json.' },
  test: { file: 'test.mjs', help: 'Corre las pruebas del propio repo.' },
};

function printHelp() {
  console.log(`
criterio — deja de pedirle algo bonito a tu agente. Dale un contrato.

  npx criterio <comando> [opciones]

Comandos:
${Object.entries(COMMANDS)
  .map(([name, { help }]) => `  ${name.padEnd(8)} ${help}`)
  .join('\n')}

El orden normal es dos comandos:

  npx criterio init      responde 8 preguntas
  npx criterio gate      lee lo que quedó y te dice qué arreglar

Opciones útiles:
  npx criterio init --yes            sin preguntas, todo por defecto
  npx criterio init --dir brand      escribe el contrato en ./brand/
  npx criterio gate ./mi-app         verifica el contrato de otra carpeta
  npx criterio gate --json           salida para CI o para tu agente

Si algo no queda claro: https://github.com/Carlos-Dominguez-faber/criterio
`);
}

const [command, ...rest] = process.argv.slice(2);

if (!command || command === 'help' || command === '--help' || command === '-h') {
  printHelp();
  process.exit(0);
}

const entry = COMMANDS[command];

if (!entry) {
  console.error(`\ncriterio: no conozco el comando "${command}".`);
  console.error(`Los que existen: ${Object.keys(COMMANDS).join(', ')}.\n`);
  process.exit(1);
}

const result = spawnSync(process.execPath, [path.join(SCRIPTS, entry.file), ...rest], {
  stdio: 'inherit',
});

if (result.error) {
  console.error(`\ncriterio: no pude ejecutar ${entry.file}: ${result.error.message}\n`);
  process.exit(1);
}

process.exit(result.status === null ? 1 : result.status);
