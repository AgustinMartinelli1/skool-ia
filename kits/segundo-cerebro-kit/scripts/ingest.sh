#!/usr/bin/env bash
# ingest.sh — pipeline completo desatendido: pull → cosecha → ingesta → commit → push
# Pensado para el timer del VPS. En local, usa brain-harvest.sh y una sesión interactiva.
set -euo pipefail

BRAIN_DIR="${BRAIN_DIR:-/opt/brain/vault}"
SCRIPTS="${SCRIPTS:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)}"
DATE=$(date +%Y-%m-%d)
LOGDIR="${LOGDIR:-$BRAIN_DIR/logs}"
LOG="$LOGDIR/ingest-$DATE.log"
mkdir -p "$LOGDIR"

exec >>"$LOG" 2>&1
echo ""
echo "════════ ingest $DATE $(date +%H:%M:%S) ════════"

cd "$BRAIN_DIR"

# ── 1. Traer lo que el humano escribió desde su Mac ───────────────────────────
if git remote get-url origin >/dev/null 2>&1; then
  git pull --rebase --autostash origin main || {
    echo "✗ pull falló — conflicto pendiente. Se aborta para no empeorarlo."
    exit 1
  }
fi

# ── 2. Cosechar fuentes ───────────────────────────────────────────────────────
bash "$SCRIPTS/brain-harvest.sh" --date "$DATE"

# ── 3. Ingerir con el agente ──────────────────────────────────────────────────
if ! command -v claude >/dev/null 2>&1; then
  echo "✗ falta el CLI \`claude\`"; exit 1
fi

claude -p "$(cat "$BRAIN_DIR/prompts/ingest.md")" \
  --permission-mode acceptEdits \
  --add-dir "$BRAIN_DIR"

# ── 4. Versionar ──────────────────────────────────────────────────────────────
git add -A
if git diff --cached --quiet; then
  echo "· sin cambios que commitear"
else
  git commit -m "chore(brain): ingesta $DATE"
  git remote get-url origin >/dev/null 2>&1 && git push origin main || true
  echo "✓ commit y push"
fi

# ── 5. Verificar que el cerebro comió ─────────────────────────────────────────
if [[ -f "$BRAIN_DIR/wiki/diario/$DATE.md" ]]; then
  echo "✓ diario/$DATE.md creado"
else
  echo "⚠️  no se creó diario/$DATE.md — la ingesta no completó. Revisa este log."
  exit 2
fi

echo "════════ fin $(date +%H:%M:%S) ════════"
