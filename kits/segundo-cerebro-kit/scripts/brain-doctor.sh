#!/usr/bin/env bash
# brain-doctor.sh — ¿tu cerebro sigue vivo?
# Uso: bash scripts/brain-doctor.sh [--alert]
#   --alert : manda aviso a Telegram si hay algo en rojo (requiere TG_TOKEN y TG_CHAT)
set -euo pipefail

BRAIN_DIR="${BRAIN_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
ALERT=false
[[ "${1:-}" == "--alert" ]] && ALERT=true

PROBLEMS=()
ok()   { echo "  ✅ $1"; }
warn() { echo "  ⚠️  $1"; PROBLEMS+=("⚠️ $1"); }
bad()  { echo "  ❌ $1"; PROBLEMS+=("❌ $1"); }

echo "═══ Brain Doctor — $(date +%Y-%m-%d\ %H:%M) ═══"
echo "Vault: $BRAIN_DIR"
echo ""

# ── 1. Estructura ─────────────────────────────────────────────────────────────
echo "── Estructura ──"
for f in CLAUDE.md index.md log.md entidades.md; do
  [[ -f "$BRAIN_DIR/$f" ]] && ok "$f" || bad "falta $f"
done
for d in wiki raw prompts; do
  [[ -d "$BRAIN_DIR/$d" ]] && ok "$d/" || bad "falta $d/"
done

# ── 2. Volumen ────────────────────────────────────────────────────────────────
echo ""
echo "── Volumen ──"
PAGES=$(find "$BRAIN_DIR/wiki" -name '*.md' 2>/dev/null | wc -l | tr -d ' ')
LINKS=$(grep -roh '\[\[[^]]*\]\]' "$BRAIN_DIR/wiki" --include='*.md' 2>/dev/null | wc -l | tr -d ' ')
SOURCES=$(find "$BRAIN_DIR/raw" -type f 2>/dev/null | wc -l | tr -d ' ')
ENTS=$(grep -c '^- \*\*' "$BRAIN_DIR/entidades.md" 2>/dev/null || echo 0)
echo "  Páginas wiki:  $PAGES"
echo "  Wikilinks:     $LINKS"
echo "  Fuentes raw:   $SOURCES"
echo "  Entidades:     $ENTS"
if [[ "$PAGES" -gt 0 ]]; then
  DENSITY=$(( LINKS / PAGES ))
  [[ "$DENSITY" -ge 4 ]] && ok "densidad: $DENSITY links/página" || warn "densidad baja: $DENSITY links/página (meta: ≥4)"
fi

# ── 3. Frescura de la ingesta ─────────────────────────────────────────────────
echo ""
echo "── Ingesta ──"
DIARIO="$BRAIN_DIR/wiki/diario"
if [[ -d "$DIARIO" ]]; then
  LAST=$(ls -1 "$DIARIO" 2>/dev/null | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}\.md$' | sort | tail -1 || true)
  if [[ -n "$LAST" ]]; then
    LAST_DATE="${LAST%.md}"
    if command -v python3 >/dev/null 2>&1; then
      DAYS=$(python3 -c "import datetime,sys;print((datetime.date.today()-datetime.date.fromisoformat(sys.argv[1])).days)" "$LAST_DATE" 2>/dev/null || echo "?")
    else
      DAYS="?"
    fi
    echo "  Última entrada: $LAST_DATE (hace ${DAYS}d)"
    if [[ "$DAYS" == "?" ]]; then :
    elif [[ "$DAYS" -le 1 ]]; then ok "ingesta al día"
    elif [[ "$DAYS" -le 3 ]]; then warn "$DAYS días sin ingesta"
    else bad "$DAYS días sin ingesta — el cerebro dejó de comer"
    fi
  else
    bad "sin entradas de diario — nunca se ha corrido una ingesta"
  fi
fi

TODAY_RAW="$BRAIN_DIR/raw/daily/$(date +%Y-%m-%d)"
[[ -d "$TODAY_RAW" ]] && ok "cosecha de hoy existe" || warn "no hay cosecha de hoy (corre brain-harvest.sh)"

# ── 4. Servicios (si es VPS) ──────────────────────────────────────────────────
echo ""
echo "── Servicios ──"
if command -v systemctl >/dev/null 2>&1; then
  for t in brain-ingest.timer brain-lint.timer brain-graph.timer; do
    if systemctl --user list-unit-files 2>/dev/null | grep -q "$t"; then
      STATE=$(systemctl --user is-active "$t" 2>/dev/null || echo inactive)
      [[ "$STATE" == "active" ]] && ok "$t activo" || bad "$t $STATE"
    fi
  done
else
  echo "  · systemd no disponible (¿macOS? usa launchd o cron)"
fi

if command -v docker >/dev/null 2>&1 && docker ps --format '{{.Names}}' 2>/dev/null | grep -q hermes; then
  ST=$(docker inspect -f '{{.State.Status}}' hermes-brain 2>/dev/null || echo "?")
  [[ "$ST" == "running" ]] && ok "hermes: running" || warn "hermes: $ST"
fi

# ── 5. Git ────────────────────────────────────────────────────────────────────
echo ""
echo "── Git ──"
if [[ -d "$BRAIN_DIR/.git" ]]; then
  cd "$BRAIN_DIR"
  DIRTY=$(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')
  [[ "$DIRTY" -eq 0 ]] && ok "árbol limpio" || warn "$DIRTY archivo(s) sin commitear"
  if git remote get-url origin >/dev/null 2>&1; then
    AHEAD=$(git rev-list --count '@{u}..HEAD' 2>/dev/null || echo 0)
    [[ "$AHEAD" -eq 0 ]] && ok "sincronizado con origin" || warn "$AHEAD commit(s) sin pushear"
  else
    warn "sin remoto configurado — no tienes respaldo fuera de esta máquina"
  fi
  echo "  Últimos commits:"
  git log --oneline -3 2>/dev/null | sed 's/^/    /'
else
  bad "no es repo git — sin historial no puedes revertir un error del agente"
fi

# ── 6. Higiene ────────────────────────────────────────────────────────────────
echo ""
echo "── Higiene ──"
if [[ -f "$BRAIN_DIR/.gitignore" ]]; then
  grep -q 'graphify-out' "$BRAIN_DIR/.gitignore" && ok "graphify-out ignorado" || warn "graphify-out NO está en .gitignore"
else
  warn "sin .gitignore"
fi
LOGSIZE=$(wc -c < "$BRAIN_DIR/log.md" 2>/dev/null || echo 0)
if [[ "$LOGSIZE" -gt 200000 ]]; then
  warn "log.md pesa $((LOGSIZE/1024)) KB — rótalo por año (log-$(date +%Y).md)"
else
  ok "log.md: $((LOGSIZE/1024)) KB"
fi
if [[ -d "$BRAIN_DIR/graphify-out" ]]; then
  AGE=$(find "$BRAIN_DIR/graphify-out/GRAPH_REPORT.md" -mtime +14 2>/dev/null | wc -l | tr -d ' ')
  [[ "$AGE" -gt 0 ]] && warn "el grafo tiene más de 14 días — regenéralo o bórralo" || ok "grafo fresco"
fi

# ── Veredicto ─────────────────────────────────────────────────────────────────
echo ""
echo "═══ Veredicto ═══"
if [[ ${#PROBLEMS[@]} -eq 0 ]]; then
  echo "  Todo en orden."
else
  printf '%s\n' "${PROBLEMS[@]}" | sed 's/^/  /'
  if $ALERT && [[ -n "${TG_TOKEN:-}" && -n "${TG_CHAT:-}" ]]; then
    MSG="🧠 Brain Doctor$(printf '\n%s' "${PROBLEMS[@]}")"
    curl -s -X POST "https://api.telegram.org/bot${TG_TOKEN}/sendMessage" \
      -d chat_id="${TG_CHAT}" --data-urlencode text="$MSG" >/dev/null && echo "  (alerta enviada)"
  fi
fi
echo ""
