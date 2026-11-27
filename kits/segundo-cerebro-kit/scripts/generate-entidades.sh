#!/usr/bin/env bash
# generate-entidades.sh — regenera entidades.md escaneando el wiki
# PRESERVA los aliases que ya escribiste a mano. Esa es la parte importante.
# Uso: bash scripts/generate-entidades.sh
set -euo pipefail

BRAIN_DIR="${BRAIN_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
WIKI="$BRAIN_DIR/wiki"
OUT="$BRAIN_DIR/entidades.md"

[[ -d "$WIKI" ]] || { echo "No existe $WIKI" >&2; exit 1; }

python3 - "$WIKI" "$OUT" <<'PY'
import os, re, sys, datetime

wiki, out = sys.argv[1], sys.argv[2]
today = datetime.date.today().isoformat()

# ── 1. Leer aliases ya existentes para NO perderlos ───────────────────────────
existing = {}   # slug -> lista de aliases
if os.path.exists(out):
    cur = None
    for line in open(out, encoding='utf-8'):
        m = re.match(r'^-\s+\*\*(.+?)\*\*\s*\|\s*`([^`]+)`', line)
        if m:
            cur = m.group(2).strip()
            continue
        a = re.match(r'^\s+-\s+aliases:\s*(.+)$', line)
        if a and cur:
            existing[cur] = [x.strip().strip('"') for x in a.group(1).split(',') if x.strip()]
            cur = None

# ── 2. Escanear el wiki ───────────────────────────────────────────────────────
SECTIONS = [
    ("Personas",            ["personas"]),
    ("Proyectos",           ["proyectos"]),
    ("Clientes y empresas", ["clientes", "negocio"]),
]

def read_meta(path):
    body = open(path, encoding='utf-8', errors='ignore').read()
    def g(field):
        m = re.search(rf'^{field}:\s*(.+)$', body, re.M)
        return m.group(1).strip() if m else ""
    title = g('title')
    if not title:
        h = re.search(r'^#\s+(.+)$', body, re.M)
        title = h.group(1).strip() if h else os.path.basename(path)[:-3]
    return title, g('status') or g('type'), g('tags')

lines = [
    "---", "type: indice-entidades", f"updated: {today}", "---", "",
    "# Índice de Entidades", "",
    "> Diccionario del wiki. El agente lo lee ANTES de procesar cualquier fuente,",
    "> para conectar información nueva con páginas existentes en vez de crear duplicados.",
    ">",
    "> Los aliases se PRESERVAN al regenerar. Agrégalos a mano cuando descubras",
    "> una variante nueva (cómo lo nombra Zoom, cómo lo escribe un cliente, apodos).",
    "",
]

total = 0
for section, folders in SECTIONS:
    lines += ["---", "", f"## {section}", ""]
    found = False
    for folder in folders:
        d = os.path.join(wiki, folder)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith('.md'):
                continue
            found = True; total += 1
            slug = f"{folder}/{fn[:-3]}"
            title, meta, tags = read_meta(os.path.join(d, fn))

            aliases = existing.get(slug)
            if not aliases:                       # generar los obvios la primera vez
                parts = title.split()
                aliases = list(dict.fromkeys(
                    [title] + ([parts[0]] if parts else []) +
                    ([parts[-1]] if len(parts) > 1 else []) + [fn[:-3]]
                ))
            extra = f" | {meta}" if meta else ""
            lines.append(f"- **{title}** | `{slug}`{extra}")
            lines.append("  - aliases: " + ", ".join(f'"{a}"' for a in aliases))
            lines.append("")
    if not found:
        lines += ["_(vacío)_", ""]

lines += [
    "---", "",
    "## Cómo se mantiene", "",
    "Cada vez que el agente crea una página de persona, proyecto, cliente o empresa:",
    "1. La agrega aquí con sus aliases",
    "2. Los aliases deben cubrir cómo aparece el nombre en: carpetas de Zoom, notas sueltas,",
    "   markdowns de proyecto, mensajes de clientes, sesiones de agentes",
    "",
    "Regenerar con `bash scripts/generate-entidades.sh` — los aliases escritos a mano se conservan.",
    "",
]

open(out, 'w', encoding='utf-8').write("\n".join(lines))
print(f"✓ {out}")
print(f"  entidades: {total}")
print(f"  aliases preservados: {len(existing)}")
if total and not existing:
    print("\n  ⚠️  Primera corrida: los aliases son autogenerados.")
    print("     Ábrelo y agrega a mano las variantes reales (\"Ana O\", \"Zoom de Ana\").")
    print("     Ese trabajo manual de 10 minutos es lo que evita duplicados por meses.")
PY
