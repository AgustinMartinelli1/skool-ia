#!/usr/bin/env bash
# bench-tokens.sh — mide si tu segundo cerebro sirve, con números
#
# Corre tu eval set en 3 condiciones y compara tokens, tool calls y costo:
#   A = agente SIN wiki (carpeta vacía)
#   B = agente CON wiki (CLAUDE.md + index.md)
#   C = agente CON wiki + GRAPH_REPORT.md del grafo
#
# La corrección la juzgas TÚ: el script deja las respuestas en un archivo para calificarlas.
#
# Uso: bash scripts/bench-tokens.sh [--conditions ABC] [--questions eval/preguntas.md]
set -euo pipefail

BRAIN_DIR="${BRAIN_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
QUESTIONS="$BRAIN_DIR/eval/preguntas.md"
CONDITIONS="ABC"
STAMP=$(date +%Y-%m-%d_%H%M)
OUTDIR="$BRAIN_DIR/eval/runs/$STAMP"
GRAPH_REPORT="$BRAIN_DIR/graphify-out/GRAPH_REPORT.md"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --conditions) CONDITIONS="$2"; shift 2 ;;
    --questions)  QUESTIONS="$2";  shift 2 ;;
    *) shift ;;
  esac
done

command -v claude >/dev/null 2>&1 || { echo "Falta el CLI \`claude\`" >&2; exit 1; }
command -v jq     >/dev/null 2>&1 || { echo "Falta \`jq\` (brew install jq / apt install jq)" >&2; exit 1; }
[[ -f "$QUESTIONS" ]] || { echo "No existe $QUESTIONS — escribe tus 10 preguntas primero" >&2; exit 1; }

mkdir -p "$OUTDIR"
EMPTY_DIR=$(mktemp -d)
trap 'rm -rf "$EMPTY_DIR"' EXIT

CSV="$OUTDIR/resultados.csv"
echo "condicion,pregunta_n,tipo,tokens_in,tokens_out,turns,duracion_ms,costo_usd" > "$CSV"

# Preguntas: líneas "1hop| ..." o "multihop| ..."
mapfile -t QLINES < <(grep -E '^(1hop|multihop)\s*\|' "$QUESTIONS" || true)
[[ ${#QLINES[@]} -gt 0 ]] || { echo "No encontré preguntas con formato '1hop| ...' o 'multihop| ...' en $QUESTIONS" >&2; exit 1; }

echo "═══ Bench — $STAMP ═══"
echo "Preguntas: ${#QLINES[@]}  ·  Condiciones: $CONDITIONS"
echo "Salida: $OUTDIR"
echo ""

run_one() {
  local cond="$1" workdir="$2" n="$3" tipo="$4" prompt="$5"
  local raw="$OUTDIR/${cond}-${n}.json"

  ( cd "$workdir" && claude -p "$prompt" --output-format json ) > "$raw" 2>"$OUTDIR/${cond}-${n}.err" || true

  local tin tout turns dur cost ans
  tin=$(jq -r   '(.usage.input_tokens // 0) + (.usage.cache_read_input_tokens // 0) + (.usage.cache_creation_input_tokens // 0)' "$raw" 2>/dev/null || echo 0)
  tout=$(jq -r  '.usage.output_tokens // 0'  "$raw" 2>/dev/null || echo 0)
  turns=$(jq -r '.num_turns // 0'            "$raw" 2>/dev/null || echo 0)
  dur=$(jq -r   '.duration_ms // 0'          "$raw" 2>/dev/null || echo 0)
  cost=$(jq -r  '.total_cost_usd // 0'       "$raw" 2>/dev/null || echo 0)
  ans=$(jq -r   '.result // "(sin respuesta)"' "$raw" 2>/dev/null || echo "(error)")

  echo "$cond,$n,$tipo,$tin,$tout,$turns,$dur,$cost" >> "$CSV"

  {
    echo "### [$cond] Pregunta $n ($tipo)"
    echo ""
    echo "**Pregunta:** $(printf '%s' "$prompt" | head -c 400)"
    echo ""
    echo "**Respuesta:**"
    echo ""
    printf '%s\n' "$ans"
    echo ""
    echo "**Correcta:** [ ] sí  [ ] no  [ ] parcial     ← CALIFICA TÚ"
    echo ""
    echo "tokens_in=$tin · tokens_out=$tout · turns=$turns · ${dur}ms · \$$cost"
    echo ""
    echo "---"
    echo ""
  } >> "$OUTDIR/respuestas-$cond.md"

  printf "  %s.%-2s %-9s in:%-8s turns:%-3s %6sms\n" "$cond" "$n" "$tipo" "$tin" "$turns" "$dur"
}

N=0
for line in "${QLINES[@]}"; do
  N=$((N+1))
  TIPO="${line%%|*}"; TIPO="${TIPO// /}"
  Q="${line#*|}"; Q="${Q# }"
  echo "[$N/${#QLINES[@]}] $Q"

  if [[ "$CONDITIONS" == *A* ]]; then
    run_one A "$EMPTY_DIR" "$N" "$TIPO" "$Q"
  fi

  if [[ "$CONDITIONS" == *B* ]]; then
    run_one B "$BRAIN_DIR" "$N" "$TIPO" \
      "Responde usando el wiki de este directorio. Lee index.md primero. $Q"
  fi

  if [[ "$CONDITIONS" == *C* ]]; then
    if [[ -f "$GRAPH_REPORT" ]]; then
      run_one C "$BRAIN_DIR" "$N" "$TIPO" \
        "Responde usando el wiki de este directorio Y el reporte del grafo en graphify-out/GRAPH_REPORT.md. Lee index.md y el reporte primero. $Q"
    else
      echo "  C.$N  saltada (no existe $GRAPH_REPORT)"
    fi
  fi
done

# ── Resumen ───────────────────────────────────────────────────────────────────
SUMMARY="$OUTDIR/resumen.md"
python3 - "$CSV" "$SUMMARY" <<'PY'
import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1])))
agg = collections.defaultdict(lambda: {'tin':0,'tout':0,'turns':0,'ms':0,'cost':0.0,'n':0})
for r in rows:
    k = (r['condicion'], r['tipo'])
    a = agg[k]
    a['tin']   += int(float(r['tokens_in']))
    a['tout']  += int(float(r['tokens_out']))
    a['turns'] += int(float(r['turns']))
    a['ms']    += int(float(r['duracion_ms']))
    a['cost']  += float(r['costo_usd'])
    a['n']     += 1

out = ["# Resumen del bench", "",
       "| Condición | Tipo | Preguntas | Tokens in (prom) | Turns (prom) | Latencia (prom) | Costo total |",
       "|---|---|---|---|---|---|---|"]
for (c, t), a in sorted(agg.items()):
    n = a['n'] or 1
    out.append(f"| {c} | {t} | {a['n']} | {a['tin']//n:,} | {a['turns']/n:.1f} | {a['ms']//n:,} ms | ${a['cost']:.4f} |")

out += ["", "## Cómo leerlo", "",
        "| Observas | Significa | Haz |",
        "|---|---|---|",
        "| B ≫ A en todo | el wiki funciona | ya ganaste |",
        "| B ≈ A | tu CLAUDE.md o index.md no dirigen al agente | arregla el schema ANTES de pensar en grafos |",
        "| C ≈ B en multihop | el grafo no aporta en tu corpus | **no montes el grafo** |",
        "| C > B en multihop | el grafo encuentra puentes que el wiki no tiene | mantenlo semanal |",
        "| C < B en 1hop | overhead esperado | no metas el reporte al contexto por defecto |",
        "",
        "⚠️ Los tokens son solo la mitad. **Califica la corrección a mano** en `respuestas-*.md`:",
        "un sistema barato que responde mal no sirve de nada.", ""]
open(sys.argv[2], 'w').write("\n".join(out))
print("\n".join(out))
PY

echo ""
echo "═══ Listo ═══"
echo "  CSV:      $CSV"
echo "  Resumen:  $SUMMARY"
echo "  Califica: $OUTDIR/respuestas-*.md   ← este paso NO lo puede hacer la máquina"
