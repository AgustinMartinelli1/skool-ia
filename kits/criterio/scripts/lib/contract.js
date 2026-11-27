/**
 * contract.js — locating and loading the criterio contract.
 *
 * The contract is three JSON files. They may live in `./brand/` (tidy) or in
 * the project root (quick start). Both are valid; the loader tries `brand/`
 * first so a project that adopted the folder never picks up a stale root copy.
 */

import fs from 'node:fs';
import path from 'node:path';

/** Directories, relative to the project root, where a contract may live. */
export const CONTRACT_DIRS = ['brand', '.'];

/** The three files that make up the contract. */
export const CONTRACT_FILES = ['brand.json', 'voice.json', 'motion.json'];

/**
 * Read and parse a JSON file.
 * @param {string} file absolute path
 * @returns {{ok:true,data:object}|{ok:false,error:string}}
 */
export function readJson(file) {
  try {
    const raw = fs.readFileSync(file, 'utf8');
    return { ok: true, data: JSON.parse(raw) };
  } catch (error) {
    return { ok: false, error: error.message };
  }
}

/**
 * Find one contract file by name, searching `brand/` then the root.
 * @param {string} root project root
 * @param {string} name e.g. "brand.json"
 * @returns {string|null} absolute path, or null
 */
export function findContractFile(root, name) {
  for (const dir of CONTRACT_DIRS) {
    const candidate = path.resolve(root, dir, name);
    if (fs.existsSync(candidate) && fs.statSync(candidate).isFile()) return candidate;
  }
  return null;
}

/**
 * Load the whole contract.
 * Missing files are not an error here — the checks report them, in Spanish,
 * with the fix. A loader that throws teaches nothing.
 *
 * @param {string} [root=process.cwd()]
 * @returns {{
 *   projectRoot:string,
 *   brand:object|null, voice:object|null, motion:object|null,
 *   paths:Record<string,string|null>,
 *   errors:Array<{file:string,error:string}>,
 *   found:boolean
 * }}
 */
export function loadContract(root = process.cwd()) {
  const projectRoot = path.resolve(root);
  const loaded = { projectRoot, brand: null, voice: null, motion: null, paths: {}, errors: [], found: false };

  for (const name of CONTRACT_FILES) {
    const key = path.basename(name, '.json');
    const file = findContractFile(projectRoot, name);
    loaded.paths[key] = file;
    if (!file) continue;
    const parsed = readJson(file);
    if (parsed.ok) {
      loaded[key] = parsed.data;
      loaded.found = true;
    } else {
      loaded.errors.push({ file, error: parsed.error });
    }
  }

  return loaded;
}
