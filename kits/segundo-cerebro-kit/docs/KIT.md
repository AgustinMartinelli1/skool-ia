# Kit — Segundo cerebro operado por agentes

Lo que se llevan de la clase. Corre en tu Mac y en tu VPS.

---

## Arranque en 5 minutos

```bash
git clone <este-repo> mi-cerebro && cd mi-cerebro
bash scripts/brain-init.sh .
```

Después, en orden:

1. **Edita `CLAUDE.md`** — las secciones `[PERSONALIZA]`. Sin esto el agente no sabe de qué negocio hablas. Es el paso que la gente se salta y es el que decide si el sistema funciona.
2. **Mete 5 fuentes reales** en `raw/` — no de prueba. Un artículo que sí leíste, una transcripción de verdad, tus notas de la semana.
3. **Primera ingesta:**
   ```bash
   claude
   > Procesa raw/daily/<hoy>/ según prompts/ingest.md
   ```
4. **Instala las skills** (opcional, para todas tus sesiones):
   ```bash
   cp -r skills/* ~/.claude/skills/
   ```

---

## Qué hay aquí

```
CLAUDE.md              el contrato — la pieza más importante del kit
prompts/
  ingest.md            procesar la cosecha del día
  query.md             preguntar al cerebro (y archivar la respuesta)
  lint.md              health check semántico
  graph-harvest.md     cosechar el grafo hacia el wiki
scripts/
  brain-init.sh        crea la estructura desde cero (idempotente)
  brain-harvest.sh     recolecta las fuentes del día → raw/daily/<fecha>/
  ingest.sh            pipeline desatendido para el VPS (pull→cosecha→ingesta→push)
  generate-entidades.sh regenera el diccionario PRESERVANDO tus aliases
  wiki-lint.sh         métricas mecánicas: huérfanas, links rotos, stale, densidad
  graph-sync.sh        reconstruye el grafo + reporta procedencia de aristas
  bench-tokens.sh      mide si el cerebro sirve: 10 preguntas × 3 condiciones
  brain-doctor.sh      ¿sigue vivo? estructura, frescura, servicios, git, higiene
  backup.sh            respalda lo irreemplazable, verifica integridad
skills/
  segundo-cerebro/     ingest · query · lint · doctor
  graph-scout/         construir y cosechar el grafo, y decidir si vale la pena
eval/
  preguntas.md         el eval set y la hoja de calificación
vps/
  systemd/             units y timers listos
  hermes/              docker-compose con el gateway en loopback
```

---

## El ciclo semanal

| Cuándo | Comando | Para qué |
|--------|---------|----------|
| Diario | `bash scripts/brain-harvest.sh` | recolectar fuentes |
| Diario | `claude` → `prompts/ingest.md` | curar al wiki |
| Cuando preguntes | `prompts/query.md` | interrogar (y archivar la respuesta) |
| Semanal | `bash scripts/wiki-lint.sh` + `prompts/lint.md` | higiene |
| Semanal | `bash scripts/generate-entidades.sh` | diccionario al día |
| Mensual | `bash scripts/bench-tokens.sh` | ¿esto sirve? |
| Solo si hace falta | `bash scripts/graph-sync.sh` | el grafo, cuando el wiki ya no alcanza |

---

## Requisitos

| | |
|---|---|
| Obligatorio | `bash`, `python3`, `git`, Claude Code |
| Recomendado | `jq` (sesiones de Claude Code), `rg` |
| Opcional | `mlx_whisper` (transcripción local en Apple Silicon), `graphifyy` (grafo), `qmd` (búsqueda a escala) |

```bash
brew install jq ripgrep          # macOS
sudo apt install -y jq ripgrep   # Ubuntu
```

---

## Las 3 reglas que sostienen todo

1. **`raw/` es inmutable.** El agente lee, nunca escribe. Es tu auditoría contra alucinaciones.
2. **Consulta `entidades.md` antes de crear cualquier página de entidad.** Sin esto, duplicados en 3 meses.
3. **Todos los agentes escriben en `raw/`; solo la ingesta escribe en `wiki/`.** Si no, tres versiones de la verdad.

---

## Errores comunes

| Síntoma | Causa | Arreglo |
|---------|-------|---------|
| El agente no encuentra nada | `index.md` vacío o desactualizado | corre una ingesta; el índice se llena solo |
| Páginas duplicadas de la misma persona | `entidades.md` sin aliases reales | agrégalos a mano; los autogenerados no bastan |
| El wiki crece pero no sirve | nunca corriste lint | `wiki-lint.sh` + `prompts/lint.md` |
| La ingesta copia texto crudo | el agente no leyó `CLAUDE.md` | verifica que exista en la raíz del vault |
| El grafo no aporta | corpus chico o ya curado | apágalo, no pasa nada |
| Conflictos de git a diario | editas el wiki a mano mientras el VPS ingiere | tú escribe en `raw/`, deja `wiki/` al agente |

---

## Tarea de 7 días

- **Día 1** — kit + `CLAUDE.md` + 5 fuentes reales
- **Días 2-6** — un harvest diario. Nada más. **No montes el grafo.**
- **Día 7** — escribe tus 10 preguntas, corre `bench-tokens.sh` y `wiki-lint.sh`. **Ahí** decides si necesitas grafo.

Si al día 7 tu `index.md` responde todo: felicidades, te ahorraste el grafo.
