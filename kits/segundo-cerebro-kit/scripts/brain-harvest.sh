#!/usr/bin/env bash
# brain-harvest.sh — recolecta las fuentes del día en raw/daily/<fecha>/
# Uso: bash scripts/brain-harvest.sh [--date YYYY-MM-DD] [--auto]
#   --auto : al terminar, dispara la ingesta con `claude -p prompts/ingest.md`
#
# Portable macOS + Linux. Requiere: bash 4+, find, grep. Opcional: jq, whisper.
set -euo pipefail

# ── CONFIG (edítala) ──────────────────────────────────────────────────────────
BRAIN_DIR="${BRAIN_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
CLAUDE_PROJECTS_DIR="${CLAUDE_PROJECTS_DIR:-$HOME/.claude/projects}"
TRANSCRIPTS_SRC="${TRANSCRIPTS_SRC:-$HOME/Documents/Zoom}"   # carpetas YYYY-MM-DD*
PROJECTS_SRC="${PROJECTS_SRC:-$HOME/Developer}"              # dónde buscar markdowns nuevos
WHISPER_BIN="${WHISPER_BIN:-$HOME/.local/bin/mlx_whisper}"   # vacío = no transcribir
WHISPER_LANG="${WHISPER_LANG:-Spanish}"
WHISPER_MODEL="${WHISPER_MODEL:-mlx-community/whisper-small-mlx}"

# ── ARGS ──────────────────────────────────────────────────────────────────────
DATE=""; AUTO=false
while [[ $# -gt 0 ]]; do
  case "$1" in
    --date) DATE="$2"; shift 2 ;;
    --auto) AUTO=true; shift ;;
    -h|--help) sed -n '2,8p' "$0"; exit 0 ;;
    *) echo "Argumento desconocido: $1" >&2; shift ;;
  esac
done
[[ -z "$DATE" ]] && DATE=$(date +%Y-%m-%d)

OUT="$BRAIN_DIR/raw/daily/$DATE"
mkdir -p "$OUT"

# ── HELPERS PORTABLES ─────────────────────────────────────────────────────────
file_hash() { if command -v md5sum >/dev/null 2>&1; then md5sum "$1" | cut -d' ' -f1; else md5 -q "$1"; fi; }
file_date() { if stat -f "%Sm" -t "%Y-%m-%d" "$1" >/dev/null 2>&1; then stat -f "%Sm" -t "%Y-%m-%d" "$1"; else date -r "$(stat -c %Y "$1")" +%Y-%m-%d; fi; }
fm() { printf -- '---\ndate: %s\nsource: %s\ntype: daily-raw\n---\n\n# %s — %s\n\n' "$DATE" "$1" "$2" "$DATE"; }

echo "════ Brain Harvest — $DATE ════"
echo "Destino: $OUT"
echo ""

# ── 1. SESIONES DE CLAUDE CODE ────────────────────────────────────────────────
echo "[1/5] Sesiones de Claude Code..."
CC="$OUT/claude-code.md"; fm "claude-code" "Sesiones de Claude Code" > "$CC"
CC_N=0

if [[ -d "$CLAUDE_PROJECTS_DIR" ]]; then
  while IFS= read -r f; do
    [[ "$(file_date "$f")" != "$DATE" ]] && continue
    CC_N=$((CC_N+1))
    PROJ=$(printf '%s' "$f" | sed "s|$CLAUDE_PROJECTS_DIR/||" | cut -d'/' -f1 | sed 's/^-Users-[^-]*-//;s/^-home-[^-]*-//' | tr '-' ' ')
    { echo ""; echo "## Proyecto: $PROJ"; echo ""; } >> "$CC"
    if command -v jq >/dev/null 2>&1; then
      {
        echo "**Prompts del usuario:**"
        # un prompt = una línea (saltos colapsados, truncado a 220 chars) para que sea legible
        jq -r 'select(.type=="user") | (.message.content // .content)
               | if type=="array" then ([.[]?.text // ""] | join(" ")) else (.|tostring) end
               | gsub("\\s+"; " ") | .[0:220]' "$f" 2>/dev/null \
          | grep -v '^\s*$' | grep -v '^<' | grep -v '^\[' | head -15 | sed 's/^/- /' || true
        echo ""
        echo "**Herramientas usadas:**"
        jq -r 'select(.type=="assistant") | .message.content[]? | select(.type=="tool_use") | .name' "$f" 2>/dev/null \
          | sort | uniq -c | sort -rn | head -10 | sed 's/^/- /' || true
        echo ""
        echo "**Archivos tocados:**"
        jq -r 'select(.type=="assistant") | .message.content[]? | select(.type=="tool_use") | .input.file_path // .input.path // empty' "$f" 2>/dev/null \
          | sort -u | head -40 | sed 's/^/- /' || true
        echo ""; echo "---"
      } >> "$CC"
    else
      echo "_jq no instalado — instala jq para extraer estas sesiones_" >> "$CC"
    fi
  done < <(find "$CLAUDE_PROJECTS_DIR" -name "*.jsonl" 2>/dev/null)
fi
echo "   $CC_N sesión(es)"

# ── 2. TRANSCRIPCIONES ────────────────────────────────────────────────────────
echo "[2/5] Transcripciones..."
TR="$OUT/transcripts.md"; fm "transcripts" "Transcripciones" > "$TR"
TR_N=0

if [[ -d "$TRANSCRIPTS_SRC" ]]; then
  shopt -s nullglob
  for dir in "$TRANSCRIPTS_SRC"/${DATE}*/; do
    [[ -d "$dir" ]] || continue
    TR_N=$((TR_N+1))
    NAME=$(basename "$dir" | sed "s/^$DATE[ _]*[0-9.]*[ _]*//")
    { echo ""; echo "## Reunión: $NAME"; echo ""; } >> "$TR"

    TXT=$(find "$dir" -maxdepth 1 -name "*.txt" -not -name "chat.txt" 2>/dev/null | head -1)
    if [[ -n "$TXT" ]]; then
      echo "   ✓ transcript existente: $(basename "$TXT")"
      { echo "### Transcripción"; echo ""; cat "$TXT"; echo ""; echo "---"; } >> "$TR"
    else
      AUDIO=$(find "$dir" -maxdepth 1 \( -name "*.m4a" -o -name "*.mp3" -o -name "*.wav" \) 2>/dev/null | head -1)
      if [[ -n "$AUDIO" && -x "$WHISPER_BIN" ]]; then
        echo "   ⏳ transcribiendo $(basename "$AUDIO") (local, puede tardar)..."
        BASE=$(basename "${AUDIO%.*}")
        if "$WHISPER_BIN" "$AUDIO" --language "$WHISPER_LANG" --model "$WHISPER_MODEL" \
             --condition-on-previous-text False --output-format txt --output-dir "$dir" >/dev/null 2>&1; then
          [[ -f "$dir/$BASE.txt" ]] && { echo "### Transcripción (whisper local)"; echo ""; cat "$dir/$BASE.txt"; echo ""; echo "---"; } >> "$TR"
          echo "   ✓ transcrito"
        else
          echo "_Error al transcribir_" >> "$TR"; echo "   ✗ whisper falló"
        fi
      elif [[ -n "$AUDIO" ]]; then
        echo "_Audio disponible, whisper no configurado (WHISPER_BIN=$WHISPER_BIN)_" >> "$TR"
        echo "   · audio sin transcribir"
      else
        echo "_Sin audio ni transcripción_" >> "$TR"
      fi
    fi

    CHAT="$dir/chat.txt"
    [[ -f "$CHAT" ]] && { echo ""; echo "### Chat de la reunión"; echo ""; cat "$CHAT"; } >> "$TR"
  done
  shopt -u nullglob
fi
[[ $TR_N -eq 0 ]] && echo "_Sin reuniones para esta fecha_" >> "$TR"
echo "   $TR_N reunión(es)"

# ── 3. NOTAS Y AGENTES (placeholders protegidos) ──────────────────────────────
echo "[3/5] Notas y agentes..."
for pair in "notas:Notas del día:[ESCRIBE AQUÍ tu brain dump del día]" \
            "agentes:Memoria de agentes:[PEGA AQUÍ el export de Hermes / OpenClaw / bots]" \
            "clips:Clips y artículos:[PEGA AQUÍ enlaces o artículos guardados hoy]"; do
  KEY="${pair%%:*}"; REST="${pair#*:}"; TITLE="${REST%%:*}"; PLACEHOLDER="${REST#*:}"
  F="$OUT/$KEY.md"
  if [[ -f "$F" ]] && ! grep -q "ESCRIBE AQUÍ\|PEGA AQUÍ" "$F" 2>/dev/null && [[ $(wc -l < "$F") -gt 6 ]]; then
    echo "   · $KEY.md tiene contenido real — no se toca"
  elif [[ -f "$F" ]]; then
    echo "   · $KEY.md ya tiene placeholder"
  else
    { fm "$KEY" "$TITLE"; echo "$PLACEHOLDER"; echo ""; } > "$F"
    echo "   ✓ $KEY.md (placeholder)"
  fi
done

# ── 4. MARKDOWNS NUEVOS EN PROYECTOS ──────────────────────────────────────────
echo "[4/5] Markdowns nuevos en proyectos..."
REG="$BRAIN_DIR/raw/.indexed-files.txt"; touch "$REG"
MD="$OUT/new-markdowns.md"; fm "project-markdowns" "Markdowns nuevos o modificados" > "$MD"
MD_N=0

while IFS= read -r f; do
  H=$(file_hash "$f" 2>/dev/null) || continue
  KEY="$f:$H"
  grep -qF "$KEY" "$REG" 2>/dev/null && continue
  MD_N=$((MD_N+1))
  PROJ=$(printf '%s' "$f" | sed "s|$PROJECTS_SRC/||" | cut -d'/' -f1)
  { echo ""; echo "## [$(basename "$f")] — Proyecto: $PROJ"; echo "**Path:** \`$f\`"; echo ""
    head -200 "$f" 2>/dev/null; echo ""; echo "---"; } >> "$MD"
  echo "$KEY" >> "$REG"
done < <(find "$PROJECTS_SRC" -name "*.md" \
           -not -path "*/node_modules/*" -not -path "*/.git/*" -not -path "*/.next/*" \
           -not -path "*/dist/*" -not -path "*/.claude/*" -not -path "$BRAIN_DIR/*" \
           -mtime -2 2>/dev/null)

echo "   $MD_N markdown(s) nuevos"

# ── 5. DIGEST ─────────────────────────────────────────────────────────────────
echo "[5/5] Digest..."
cat > "$OUT/00-digest.md" <<EOF
---
date: $DATE
type: daily-digest
---

# Digest — $DATE

| Fuente | Archivo | Items |
|--------|---------|-------|
| Claude Code | claude-code.md | $CC_N sesiones |
| Transcripciones | transcripts.md | $TR_N reuniones |
| Notas | notas.md | manual |
| Agentes | agentes.md | manual |
| Clips | clips.md | manual |
| Markdowns | new-markdowns.md | $MD_N archivos |

## Instrucción

Procesa esta carpeta siguiendo \`prompts/ingest.md\`.
EOF

echo ""
echo "════ Listo — $OUT ════"
ls -1 "$OUT"
echo ""

if [[ "$AUTO" == true ]]; then
  if command -v claude >/dev/null 2>&1 && [[ -f "$BRAIN_DIR/prompts/ingest.md" ]]; then
    echo "Ingesta automática..."
    cd "$BRAIN_DIR"
    claude -p "$(cat prompts/ingest.md)" --permission-mode acceptEdits \
      | tee -a "$BRAIN_DIR/logs/ingest-$DATE.log"
  else
    echo "WARN: falta el CLI \`claude\` o prompts/ingest.md" >&2
  fi
else
  echo "Siguiente paso:"
  echo "  cd $BRAIN_DIR && claude"
  echo "  > Procesa raw/daily/$DATE/ según prompts/ingest.md"
fi
