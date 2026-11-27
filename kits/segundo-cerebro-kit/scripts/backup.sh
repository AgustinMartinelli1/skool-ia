#!/usr/bin/env bash
# backup.sh — respalda lo irreemplazable
# Se respalda: wiki/ (curado), raw/ (fuentes), CLAUDE.md y prompts/ (el contrato)
# NO se respalda: graphify-out/ y graft/ (caché regenerable), .git (está en el remoto)
set -euo pipefail

BRAIN_DIR="${BRAIN_DIR:-/opt/brain/vault}"
BACKUP_DIR="${BACKUP_DIR:-/opt/brain/backups}"
RETENTION_DAYS="${RETENTION_DAYS:-30}"
STAMP=$(date +%Y-%m-%d)
OUT="$BACKUP_DIR/vault-$STAMP.tar.gz"

mkdir -p "$BACKUP_DIR"

tar --exclude='graphify-out' --exclude='graft' --exclude='.graft' \
    --exclude='.git' --exclude='logs' --exclude='node_modules' \
    -czf "$OUT" -C "$(dirname "$BRAIN_DIR")" "$(basename "$BRAIN_DIR")"

SIZE=$(du -h "$OUT" | cut -f1)
echo "✓ $OUT ($SIZE)"

# Retención local
find "$BACKUP_DIR" -name 'vault-*.tar.gz' -mtime +"$RETENTION_DAYS" -delete
echo "· respaldos locales: $(find "$BACKUP_DIR" -name 'vault-*.tar.gz' | wc -l | tr -d ' ')"

# Copia fuera del VPS — descomenta y configura rclone
# rclone copy "$OUT" remoto:cerebro-backups/ && echo "✓ copia remota"

# Verificación: un backup que no se puede abrir no es un backup
if tar -tzf "$OUT" >/dev/null 2>&1; then
  echo "✓ integridad verificada"
else
  echo "✗ TAR CORRUPTO — $OUT" >&2
  exit 1
fi
