#!/usr/bin/env node
// criterio · self-test
// Verifica que el repo cumple lo que promete. Cero dependencias.
//   node scripts/test.mjs
// Exit 0 si todo pasa, exit 1 si algo se rompió.

import { execFileSync } from 'node:child_process'
import { mkdtempSync, rmSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..')
const INIT = join(ROOT, 'scripts', 'init.mjs')
const GATE = join(ROOT, 'scripts', 'gate.mjs')

let pass = 0
let fail = 0

function check(name, fn) {
  try {
    fn()
    console.log(`  ok   ${name}`)
    pass++
  } catch (error) {
    console.log(`  FAIL ${name}\n       ${error.message.split('\n')[0]}`)
    fail++
  }
}

function run(cmd, args, cwd) {
  return execFileSync(cmd, args, { cwd, encoding: 'utf8', stdio: 'pipe' })
}

function exitCode(cmd, args, cwd) {
  try {
    execFileSync(cmd, args, { cwd, encoding: 'utf8', stdio: 'pipe' })
    return 0
  } catch (error) {
    return error.status ?? 1
  }
}

function tmp() {
  return mkdtempSync(join(tmpdir(), 'criterio-test-'))
}

console.log('\ncriterio · self-test\n')

// --- Los JSON que se distribuyen tienen que parsear -------------------------
console.log('plantillas')
for (const file of [
  'templates/brand.json',
  'templates/voice.json',
  'templates/motion.json',
  'presets/presets.json',
]) {
  check(`${file} es JSON válido`, () => {
    JSON.parse(readFileSync(join(ROOT, file), 'utf8'))
  })
}

// --- La fórmula de contraste, contra valores de referencia conocidos --------
console.log('\ncontraste WCAG')
const { contrastRatio } = await import(join(ROOT, 'scripts/lib/color.js'))
const REFERENCIA = [
  ['#000000', '#FFFFFF', 21],
  ['#FFFFFF', '#FFFFFF', 1],
  ['#777777', '#FFFFFF', 4.48],
]
for (const [a, b, esperado] of REFERENCIA) {
  check(`${a} sobre ${b} = ${esperado}:1`, () => {
    const real = contrastRatio(a, b)
    if (Math.abs(real - esperado) > 0.01) {
      throw new Error(`esperaba ${esperado}, obtuve ${real.toFixed(2)}`)
    }
  })
}

// --- init genera un contrato que pasa su propio gate ------------------------
console.log('\ninit + gate')
check('init --yes escribe los 5 archivos y el gate pasa', () => {
  const dir = tmp()
  try {
    run('node', [INIT, '--yes'], dir)
    for (const f of ['brand.json', 'voice.json', 'motion.json', 'brand.css', 'COMPONENT_RULES.md']) {
      readFileSync(join(dir, f), 'utf8')
    }
    const code = exitCode('node', [GATE], dir)
    if (code !== 0) throw new Error(`el gate salió con ${code}, esperaba 0`)
  } finally {
    rmSync(dir, { recursive: true, force: true })
  }
})

// --- Los 5 presets tienen que pasar su propio gate --------------------------
const PRESETS = JSON.parse(readFileSync(join(ROOT, 'presets/presets.json'), 'utf8'))
const ids = (PRESETS.presets ?? []).map((p) => p.id)
for (const id of ids) {
  check(`preset ${id} genera un contrato que pasa`, () => {
    const dir = tmp()
    try {
      run('node', [INIT, '--yes', '--preset', id], dir)
      const code = exitCode('node', [GATE], dir)
      if (code !== 0) throw new Error(`el gate salió con ${code}`)
    } finally {
      rmSync(dir, { recursive: true, force: true })
    }
  })
}

// --- El gate tiene que FALLAR cuando debe. Es lo más importante. ------------
console.log('\nel gate falla cuando debe')
check('detecta el indigo de IA y el hue restringido', () => {
  const dir = tmp()
  try {
    run('node', [INIT, '--yes'], dir)
    const brand = JSON.parse(readFileSync(join(dir, 'brand.json'), 'utf8'))
    const actual = brand.tokens.colors.primary
    brand.tokens.colors.primary =
      typeof actual === 'string' ? '#8B5CF6' : { ...actual, hex: '#8B5CF6' }
    writeFileSync(join(dir, 'brand.json'), JSON.stringify(brand, null, 2))
    if (exitCode('node', [GATE], dir) === 0) throw new Error('pasó, y debía fallar')
  } finally {
    rmSync(dir, { recursive: true, force: true })
  }
})

check('detecta transiciones sobre props de layout (incluido "all")', () => {
  const dir = tmp()
  try {
    run('node', [INIT, '--yes'], dir)
    mkdirSync(join(dir, 'src'), { recursive: true })
    writeFileSync(join(dir, 'src/ugly.css'), '.a{transition: all .3s ease}\n')
    if (exitCode('node', [GATE], dir) === 0) throw new Error('pasó, y debía fallar')
  } finally {
    rmSync(dir, { recursive: true, force: true })
  }
})

check('no da falso positivo con max-width ni background-color', () => {
  const dir = tmp()
  try {
    run('node', [INIT, '--yes'], dir)
    mkdirSync(join(dir, 'src'), { recursive: true })
    writeFileSync(
      join(dir, 'src/fine.css'),
      '.a{max-width:100%; transition-property: opacity, background-color}\n',
    )
    if (exitCode('node', [GATE], dir) !== 0) throw new Error('falló, y debía pasar')
  } finally {
    rmSync(dir, { recursive: true, force: true })
  }
})

check('sin contrato, avisa y sale con 1', () => {
  const dir = tmp()
  try {
    if (exitCode('node', [GATE], dir) !== 1) throw new Error('esperaba exit 1')
  } finally {
    rmSync(dir, { recursive: true, force: true })
  }
})

console.log(`\n${fail === 0 ? 'PASS' : 'FAIL'} — ${pass} ok, ${fail} fallando\n`)
process.exit(fail === 0 ? 0 : 1)
