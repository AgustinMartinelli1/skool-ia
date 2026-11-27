#!/usr/bin/env bash
# wiki-lint.sh — métricas mecánicas de salud del wiki
# Uso: bash scripts/wiki-lint.sh [--json] [--dir ruta-del-wiki]
#
# Lo mecánico lo hace este script (huérfanas, links rotos, stale, densidad).
# Lo semántico (contradicciones, duplicados, huecos) lo hace prompts/lint.md con el LLM.
set -euo pipefail

BRAIN_DIR="${BRAIN_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
WIKI_DIR="$BRAIN_DIR/wiki"
FORMAT="text"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --json) FORMAT="json"; shift ;;
    --dir)  WIKI_DIR="$2"; shift 2 ;;
    *) shift ;;
  esac
done

[[ -d "$WIKI_DIR" ]] || { echo "No existe: $WIKI_DIR" >&2; exit 1; }

python3 - "$WIKI_DIR" "$FORMAT" <<'PY'
import os, re, sys, json, datetime, collections

wiki_dir, fmt = sys.argv[1], sys.argv[2]
today = datetime.date.today()

LINK_RE  = re.compile(r'\[\[([^\]\|#]+)')
UPD_RE   = re.compile(r'^(?:updated|date):\s*(\d{4}-\d{2}-\d{2})', re.M)
EXCLUDE  = {'raw', 'assets', 'attachments', 'graphify-out', 'templates', 'node_modules'}
STAT_RE  = re.compile(r'^status:\s*(\w+)', re.M)

pages, by_base, links_out, no_frontmatter = {}, collections.defaultdict(list), {}, []

for root, dirs, files in os.walk(wiki_dir):
    # raw/ es inmutable y no forma parte del wiki curado — no se lintea
    dirs[:] = [d for d in dirs if not d.startswith('.') and d not in EXCLUDE]
    for fn in files:
        if not fn.endswith('.md'):
            continue
        full = os.path.join(root, fn)
        rel  = os.path.relpath(full, wiki_dir)
        try:
            body = open(full, encoding='utf-8', errors='ignore').read()
        except OSError:
            continue
        base = fn[:-3]
        upd  = UPD_RE.search(body)
        st   = STAT_RE.search(body)
        pages[rel] = {
            'base': base,
            'rel_noext': rel[:-3],
            'updated': upd.group(1) if upd else None,
            'status': st.group(1) if st else None,
            'size': len(body),
        }
        by_base[base].append(rel)
        # limpia escapes de markdown: [[proyectos/x\]] → proyectos/x
        links_out[rel] = [l.strip().rstrip('\\').strip() for l in LINK_RE.findall(body)]
        if not body.lstrip().startswith('---'):
            no_frontmatter.append(rel)

# resolver links: por ruta relativa sin extensión, o por basename
def resolve(target):
    t = target.strip().rstrip('/')
    t_noext = t[:-3] if t.endswith('.md') else t
    for rel, p in pages.items():
        if p['rel_noext'] == t_noext or p['rel_noext'].endswith('/' + t_noext):
            return rel
    base = os.path.basename(t_noext)
    if base in by_base:
        return by_base[base][0]
    return None

inbound = collections.Counter()
broken  = []
total_links = 0
for src, targets in links_out.items():
    for t in targets:
        total_links += 1
        dst = resolve(t)
        if dst is None:
            broken.append((src, t))
        elif dst != src:
            inbound[dst] += 1

orphans = sorted(r for r in pages if inbound[r] == 0)

def days_old(rel):
    u = pages[rel]['updated']
    if u:
        try:
            return (today - datetime.date.fromisoformat(u)).days
        except ValueError:
            pass
    try:
        mt = os.path.getmtime(os.path.join(wiki_dir, rel))
        return (today - datetime.date.fromtimestamp(mt)).days
    except OSError:
        return 0

stale       = sorted((r for r in pages if days_old(r) > 90 and pages[r]['status'] in (None, 'activo')), key=days_old, reverse=True)
thin        = sorted(r for r in pages if len(links_out[r]) < 3)
no_updated  = sorted(r for r in pages if pages[r]['updated'] is None)
stubs       = sorted(r for r in pages if pages[r]['size'] < 400)

n = len(pages) or 1
metrics = {
    'paginas': len(pages),
    'wikilinks_totales': total_links,
    'wikilinks_por_pagina': round(total_links / n, 1),
    'huerfanas': len(orphans),
    'huerfanas_pct': round(100 * len(orphans) / n, 1),
    'links_rotos': len(broken),
    'stale_90d_activas': len(stale),
    'stale_pct': round(100 * len(stale) / n, 1),
    'sin_frontmatter': len(no_frontmatter),
    'sin_updated': len(no_updated),
    'baja_densidad_<3_links': len(thin),
    'stubs_<400_chars': len(stubs),
}

if fmt == 'json':
    print(json.dumps({
        'metrics': metrics,
        'orphans': orphans[:50],
        'broken': [{'src': s, 'target': t} for s, t in broken[:50]],
        'stale': [{'page': r, 'days': days_old(r)} for r in stale[:50]],
        'thin': thin[:50],
        'no_frontmatter': no_frontmatter[:50],
    }, ensure_ascii=False, indent=2))
    sys.exit(0)

def verdict(key, val):
    rules = {
        'huerfanas_pct':          (10, 20),
        'links_rotos':            (0, 5),
        'stale_pct':              (20, 40),
        'sin_frontmatter':        (0, 5),
    }
    if key == 'wikilinks_por_pagina':
        return '✅' if val >= 4 else ('⚠️' if val >= 2 else '❌')
    if key not in rules:
        return ''
    ok, warn = rules[key]
    return '✅' if val <= ok else ('⚠️' if val <= warn else '❌')

print(f"\n═══ Wiki Lint — {today} ═══")
print(f"Directorio: {wiki_dir}\n")
w = max(len(k) for k in metrics)
for k, v in metrics.items():
    print(f"  {k.replace('_',' '):<{w}}  {str(v):>8}  {verdict(k, v)}")

def section(title, items, fmt_fn, limit=15):
    if not items:
        return
    print(f"\n── {title} ({len(items)}) ──")
    for it in items[:limit]:
        print("  " + fmt_fn(it))
    if len(items) > limit:
        print(f"  … y {len(items)-limit} más")

section("Links rotos", broken, lambda b: f"{b[0]} → [[{b[1]}]]")
section("Huérfanas (sin links entrantes)", orphans, lambda r: r)
section("Sin actualizar >90 días y con status activo", stale, lambda r: f"{r}  ({days_old(r)}d)")
section("Baja densidad (<3 wikilinks)", thin, lambda r: r)
section("Sin frontmatter", no_frontmatter, lambda r: r)
section("Stubs (<400 caracteres)", stubs, lambda r: r)

print("""
── Siguiente paso ──
  Lo mecánico ya lo viste. Para contradicciones, duplicados de entidad y huecos
  de conocimiento, corre el lint semántico:

    claude -p "$(cat prompts/lint.md)"
""")
PY
