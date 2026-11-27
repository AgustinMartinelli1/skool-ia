#!/usr/bin/env bash
# graph-sync.sh — reconstruye el grafo sobre raw/ y deja el reporte listo para cosechar
# Uso: bash scripts/graph-sync.sh [--full] [--target ./raw]
#   por defecto incremental (--update); --full reprocesa todo
#
# Correr SEMANAL, no diario. El grafo es un scout, no un archivo.
set -euo pipefail

BRAIN_DIR="${BRAIN_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
TARGET="./raw"
MODE="--update"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --full)   MODE=""; shift ;;
    --target) TARGET="$2"; shift 2 ;;
    *) shift ;;
  esac
done

cd "$BRAIN_DIR"

command -v graphify >/dev/null 2>&1 || {
  cat >&2 <<'EOF'
Falta graphify. Instálalo:
    pip install graphifyy && graphify install
    # macOS con entorno gestionado:
    pipx install graphifyy && graphify install
EOF
  exit 1
}

STAMP=$(date +%Y-%m-%d)
LOG="$BRAIN_DIR/logs/graph-$STAMP.log"
mkdir -p "$BRAIN_DIR/logs"

echo "═══ Graph sync — $STAMP ═══"
echo "Target: $TARGET  ·  Modo: ${MODE:---full}"

# tamaño del corpus: si es chico, el grafo no vale la pena y hay que decirlo
FILES=$(find "$TARGET" -type f \( -name '*.md' -o -name '*.txt' -o -name '*.pdf' -o -name '*.png' -o -name '*.jpg' \) 2>/dev/null | wc -l | tr -d ' ')
echo "Archivos en el corpus: $FILES"
if [[ "$FILES" -lt 100 ]]; then
  echo ""
  echo "  ⚠️  Menos de 100 fuentes. A esta escala el grafo aporta claridad estructural,"
  echo "     NO ahorro de tokens — tu index.md probablemente ya responde todo."
  echo "     Corre el bench antes de invertir tiempo aquí."
  echo ""
fi

# shellcheck disable=SC2086
graphify "$TARGET" $MODE 2>&1 | tee -a "$LOG"

REPORT="$BRAIN_DIR/graphify-out/GRAPH_REPORT.md"
if [[ -f "$REPORT" ]]; then
  mkdir -p "$BRAIN_DIR/wiki/tecnico"
  cp "$REPORT" "$BRAIN_DIR/wiki/tecnico/graph-report.md"
  echo ""
  echo "✓ Reporte copiado a wiki/tecnico/graph-report.md"

  # procedencia de las aristas: la métrica de honestidad
  if [[ -f "$BRAIN_DIR/graphify-out/graph.json" ]]; then
    python3 - "$BRAIN_DIR/graphify-out/graph.json" <<'PY' || true
import json, sys, collections
try:
    g = json.load(open(sys.argv[1]))
except Exception:
    sys.exit(0)
edges = g.get('edges') or g.get('links') or []
c = collections.Counter((e.get('type') or e.get('provenance') or 'DESCONOCIDO') for e in edges)
tot = sum(c.values()) or 1
print("\nProcedencia de las aristas:")
for k, v in c.most_common():
    print(f"  {k:<12} {v:>6}  ({100*v/tot:.0f}%)")
inf = c.get('INFERRED', 0) + c.get('AMBIGUOUS', 0)
if 100*inf/tot > 50:
    print("\n  ⚠️  Más de la mitad de las aristas son inferidas o ambiguas.")
    print("     Esto NO es un grafo de tu conocimiento: son asociaciones del LLM sobre él.")
    print("     Útil para explorar, nunca para citar. Considera quitar --mode deep.")
PY
  fi

  echo ""
  echo "Siguiente paso — cosechar el grafo hacia el wiki:"
  echo "  cd $BRAIN_DIR && claude -p \"\$(cat prompts/graph-harvest.md)\""
else
  echo "✗ No se generó GRAPH_REPORT.md — revisa $LOG" >&2
  exit 1
fi
