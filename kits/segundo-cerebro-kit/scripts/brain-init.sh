#!/usr/bin/env bash
# brain-init.sh — crea la estructura del segundo cerebro desde cero
# Uso: bash scripts/brain-init.sh [ruta-destino]
# Idempotente: se puede correr sobre un vault existente sin romper nada.
set -euo pipefail

BRAIN_DIR="${1:-$(pwd)}"
KIT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "Inicializando segundo cerebro en: $BRAIN_DIR"
echo ""

# ── 1. Estructura ─────────────────────────────────────────────────────────────
mkdir -p "$BRAIN_DIR"/wiki/{diario,proyectos,personas,clientes,negocio,tecnico,ideas}
mkdir -p "$BRAIN_DIR"/raw/{daily,articles,transcripts,assets}
mkdir -p "$BRAIN_DIR"/{prompts,scripts,logs}
echo "  ✓ estructura de carpetas"

# ── 2. Contrato y prompts ─────────────────────────────────────────────────────
copy_if_absent() {
  local src="$1" dst="$2"
  if [[ -f "$dst" ]]; then
    echo "  · $(basename "$dst") ya existe, no se toca"
  else
    cp "$src" "$dst"
    echo "  ✓ $(basename "$dst")"
  fi
}

[[ -f "$KIT_DIR/CLAUDE.md" ]] && copy_if_absent "$KIT_DIR/CLAUDE.md" "$BRAIN_DIR/CLAUDE.md"

for p in ingest query lint graph-harvest; do
  [[ -f "$KIT_DIR/prompts/$p.md" ]] && copy_if_absent "$KIT_DIR/prompts/$p.md" "$BRAIN_DIR/prompts/$p.md"
done

for s in brain-harvest generate-entidades wiki-lint graph-sync bench-tokens brain-doctor; do
  if [[ -f "$KIT_DIR/scripts/$s.sh" && "$KIT_DIR" != "$BRAIN_DIR" ]]; then
    copy_if_absent "$KIT_DIR/scripts/$s.sh" "$BRAIN_DIR/scripts/$s.sh"
    chmod +x "$BRAIN_DIR/scripts/$s.sh"
  fi
done

# ── 2b. Skills de Claude Code ─────────────────────────────────────────────────
if [[ -d "$KIT_DIR/skills" && "$KIT_DIR" != "$BRAIN_DIR" ]]; then
  for skill in "$KIT_DIR"/skills/*/; do
    NAME=$(basename "$skill")
    mkdir -p "$BRAIN_DIR/.claude/skills/$NAME"
    copy_if_absent "$skill/SKILL.md" "$BRAIN_DIR/.claude/skills/$NAME/SKILL.md"
  done
  echo "  ℹ  para tenerlas en TODAS tus sesiones: cp -r $KIT_DIR/skills/* ~/.claude/skills/"
fi

# ── 3. Archivos raíz ──────────────────────────────────────────────────────────
TODAY=$(date +%Y-%m-%d)

if [[ ! -f "$BRAIN_DIR/index.md" ]]; then
  cat > "$BRAIN_DIR/index.md" <<EOF
---
title: Índice del cerebro
type: indice
updated: $TODAY
---

# Índice

> Mapa del wiki. El agente lo lee ANTES de cualquier tarea.
> Cada página listada con su link y una línea de qué es.

## Proyectos activos
_(vacío — se llena con la primera ingesta)_

## Clientes
_(vacío)_

## Personas
_(vacío)_

## Negocio
_(vacío)_

## Técnico
_(vacío)_

## Diario reciente
_(vacío)_
EOF
  echo "  ✓ index.md"
fi

if [[ ! -f "$BRAIN_DIR/log.md" ]]; then
  cat > "$BRAIN_DIR/log.md" <<EOF
# Log

> Append-only. Lo más reciente ABAJO.
> Formato: \`## [YYYY-MM-DD] tipo | resumen\`
> Tipos: ingest · query · lint · graph-harvest · decision
> API: \`grep "^## \\[" log.md | tail -5\`

## [$TODAY] decision | Cerebro inicializado con el kit
EOF
  echo "  ✓ log.md"
fi

if [[ ! -f "$BRAIN_DIR/entidades.md" ]]; then
  cat > "$BRAIN_DIR/entidades.md" <<EOF
---
type: indice-entidades
updated: $TODAY
---

# Índice de Entidades

> Diccionario del wiki. El agente lo lee ANTES de procesar cualquier fuente,
> para conectar información nueva con páginas existentes en vez de crear duplicados.
>
> Formato:
> \`- **Nombre Canónico** | \\\`carpeta/slug\\\` | tipo | contexto\`
> \`  - aliases: "Nombre", "Apodo", "Variante en Zoom"\`

## Personas
_(vacío)_

## Proyectos
_(vacío)_

## Clientes y empresas
_(vacío)_
EOF
  echo "  ✓ entidades.md"
fi

# ── 4. .gitignore ─────────────────────────────────────────────────────────────
if [[ ! -f "$BRAIN_DIR/.gitignore" ]]; then
  cat > "$BRAIN_DIR/.gitignore" <<'EOF'
# artefactos de grafo — caché regenerable, NO se versiona
graphify-out/
graft/
.graft/

# binarios pesados
*.m4a
*.mp4
*.mov
*.zip

# ruido
.DS_Store
logs/
.obsidian/workspace*
raw/.indexed-files.txt
EOF
  echo "  ✓ .gitignore"
fi

# ── 5. Git ────────────────────────────────────────────────────────────────────
if [[ ! -d "$BRAIN_DIR/.git" ]]; then
  git -C "$BRAIN_DIR" init -q
  git -C "$BRAIN_DIR" branch -M main 2>/dev/null || true
  echo "  ✓ repo git inicializado"
else
  echo "  · repo git ya existe"
fi

# ── 6. Siguiente paso ─────────────────────────────────────────────────────────
cat <<EOF

════════════════════════════════════════════════
Cerebro listo en: $BRAIN_DIR
════════════════════════════════════════════════

Siguientes pasos, en orden:

  1. Edita CLAUDE.md — las secciones marcadas [PERSONALIZA]
     Sin esto el agente no sabe de qué negocio hablas.

  2. Mete 5 fuentes REALES en raw/ (no de prueba):
       raw/articles/     artículos clipeados
       raw/transcripts/  transcripciones de reuniones
       raw/daily/$TODAY/notas.md

  3. Primera ingesta:
       cd $BRAIN_DIR && claude
       > Procesa raw/daily/$TODAY/ según prompts/ingest.md

  4. Cosecha diaria a partir de mañana:
       bash scripts/brain-harvest.sh

  5. NO montes el grafo todavía. Primero acumula 7 días.

EOF
