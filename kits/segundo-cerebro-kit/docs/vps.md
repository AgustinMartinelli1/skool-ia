# El segundo cerebro en un VPS — guía operativa

> Asume: VPS Ubuntu 22.04/24.04 con acceso root y Claude Code ya funcionando.
> Todo comando está listo para copiar. Reemplaza `TU-VPS`, `tu-usuario` y las rutas donde diga.

---

## 0. La decisión de arquitectura (léela antes de teclear)

**Lo interactivo es local. Lo periódico es remoto.**

| Se queda en tu Mac | Se va al VPS |
|--------------------|--------------|
| Sesiones de Claude Code donde tú piensas | Ingesta nocturna |
| Transcripción de Zoom con `mlx_whisper` (gratis, privado, Apple Silicon) | Lint semanal |
| Curación manual, exploración en Obsidian | Reconstrucción del grafo |
| Decisiones | Backups, doctor, alertas |

No muevas todo al VPS por moda: la transcripción local es gratis y no manda audio de clientes a ningún API. El VPS existe para que las cosas pasen **mientras duermes**.

---

## 1. Usuario, layout y permisos

```bash
# como root, una sola vez
adduser --disabled-password --gecos "" brain
usermod -aG docker brain          # solo si vas a correr Hermes en Docker
loginctl enable-linger brain      # ← CRÍTICO: permite systemd --user sin sesión abierta
install -d -o brain -g brain /opt/brain
```

```bash
su - brain
mkdir -p /opt/brain/{vault,bin,logs,backups}
```

Layout final:

```
/opt/brain/
├── vault/                    ← repo git del cerebro
│   ├── CLAUDE.md             ← el schema (la pieza clave)
│   ├── index.md
│   ├── log.md
│   ├── entidades.md
│   ├── wiki/                 ← lo curado (proyectos, personas, clientes, tecnico)
│   ├── raw/                  ← inmutable (daily/, articles/, transcripts/)
│   ├── prompts/              ← ingest.md, query.md, lint.md
│   └── .gitignore            ← graphify-out/, *.m4a, .DS_Store
├── bin/                      ← scripts del kit
├── logs/
└── backups/
```

**Regla de permisos:** `brain` **no tiene sudo**. Si un agente se descarrila, el radio de daño es `/opt/brain`.

```bash
sudo -u brain sudo -v   # debe fallar. Si no falla, arréglalo antes de seguir.
```

---

## 2. El vault como repo git

```bash
su - brain
cd /opt/brain/vault
git init && git branch -M main
git remote add origin git@github.com:tu-usuario/mi-cerebro.git   # repo PRIVADO
```

`.gitignore` mínimo:

```gitignore
graphify-out/
graft/
.graft/
*.m4a
*.mp4
.DS_Store
.obsidian/workspace*
logs/
```

> Los artefactos de grafo **no se versionan**: son caché regenerable. Igual que `node_modules`.

Clave SSH para el deploy (sin passphrase, con acceso de escritura):

```bash
ssh-keygen -t ed25519 -C "brain@vps" -f ~/.ssh/id_ed25519 -N ""
cat ~/.ssh/id_ed25519.pub    # súbela como deploy key con write access
```

---

## 3. Cómo le das acceso a Claude Code

### Patrón B — batch programado (recomendado para el 90%)

Cada tarea es un proceso que nace, hace su trabajo y muere. Determinista, auditable, sin estado colgado.

**`/opt/brain/bin/ingest.sh`**

```bash
#!/usr/bin/env bash
set -euo pipefail
VAULT=/opt/brain/vault
LOG=/opt/brain/logs/ingest-$(date +%Y-%m-%d).log

cd "$VAULT"
git pull --rebase --autostash origin main >>"$LOG" 2>&1

claude -p "$(cat prompts/ingest.md)" \
  --permission-mode acceptEdits \
  --add-dir "$VAULT" \
  >>"$LOG" 2>&1

git add -A
git diff --cached --quiet || git commit -m "chore(brain): ingesta $(date +%F)"
git push origin main >>"$LOG" 2>&1
```

**Unit + timer de systemd (modo `--user`):**

`~/.config/systemd/user/brain-ingest.service`
```ini
[Unit]
Description=Ingesta diaria del segundo cerebro

[Service]
Type=oneshot
ExecStart=/opt/brain/bin/ingest.sh
TimeoutStartSec=1800
```

`~/.config/systemd/user/brain-ingest.timer`
```ini
[Unit]
Description=Ingesta diaria a las 23:30

[Timer]
OnCalendar=*-*-* 23:30:00
Persistent=true            # si el VPS estaba apagado, corre al arrancar

[Install]
WantedBy=timers.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now brain-ingest.timer
systemctl --user list-timers | grep brain
```

Mismo patrón para `brain-lint.timer` (semanal, domingo 09:00) y `brain-graph.timer` (semanal, sábado 04:00).

### Patrón A — sesión viva 24/7

Solo si quieres un bot conversacional (Telegram/WhatsApp → cerebro). Una sesión interactiva de Claude Code dentro de `tmux`, a la que un proceso le escribe prompts.

```bash
tmux new-session -d -s brain -c /opt/brain/vault 'claude'
tmux send-keys -t brain "Procesa raw/daily/$(date +%F)/ según prompts/ingest.md" Enter
tmux capture-pane -pt brain -S -200      # leer la respuesta
```

En el service, usa `KillMode=process` para que reiniciar el wrapper **no** mate la sesión de Claude:

```ini
[Service]
KillMode=process
Restart=always
```

**Costos:** el patrón A mantiene una sesión interactiva sobre tu suscripción (costo plano); el patrón B con `claude -p` también corre bajo suscripción. Lo que dispara costo es llamar la API con key propia por mensaje.

**Trampas del patrón A:** la sesión se llena de contexto y se degrada. Necesitas:
- un **watchdog** que reinicie si no responde en N segundos,
- un `/clear` programado (diario),
- un **lock entre procesos** para que dos mensajes no escriban a la vez.

Por eso, para ingesta, **B gana**.

### ⚠️ Seguridad — el párrafo que no te puedes saltar

Vas a ver tutoriales con `--dangerously-skip-permissions`. En un VPS con tu git, tus claves y tu vault, ese flag es cómo se pierde un negocio.

Si de plano lo necesitas para que el cron no se atore:

1. Usuario **sin sudo** (ya lo hiciste).
2. Vault como **único directorio escribible** relevante.
3. Sin claves de producción en ese `.env`. Nunca.
4. Mejor: usa `--permission-mode acceptEdits` + `settings.json` con allowlist:

```json
{
  "permissions": {
    "allow": [
      "Read(/opt/brain/vault/**)",
      "Edit(/opt/brain/vault/wiki/**)",
      "Write(/opt/brain/vault/wiki/**)",
      "Bash(git add:*)",
      "Bash(git commit:*)",
      "Bash(rg:*)",
      "Bash(ls:*)"
    ],
    "deny": [
      "Write(/opt/brain/vault/raw/**)",
      "Read(**/.env)",
      "Bash(curl:*)",
      "Bash(rm -rf:*)"
    ]
  }
}
```

> `Write(raw/**)` en **deny** implementa el contrato de Karpathy a nivel de herramienta: las fuentes son inmutables por diseño, no por buena voluntad del modelo.

---

## 4. Cómo le das acceso a Hermes

Hermes (Nous Research) corre como CLI + gateway con API compatible con OpenAI, y se conecta a Telegram/Discord/WhatsApp/Signal/email. Un contenedor por perfil.

```yaml
# /opt/brain/hermes/docker-compose.yml
services:
  hermes:
    image: ghcr.io/nousresearch/hermes-agent:latest
    container_name: hermes-brain
    restart: unless-stopped
    ports:
      - "127.0.0.1:8642:8642"        # ← loopback, NUNCA 0.0.0.0
    volumes:
      - ./config:/root/.hermes
      - /opt/brain/vault:/vault      # el mismo cerebro que lee Claude Code
    environment:
      - HERMES_PROFILE=brain
    env_file:
      - .env
```

```bash
cd /opt/brain/hermes && docker compose up -d
curl -s localhost:8642/health
```

### Los 3 puntos que importan

**1. Bind a loopback + túnel.** El dashboard público sin autenticación fue el punto de entrada de la campaña de persistencia vía config MCP de junio 2026. Hoy la puerta de auth es obligatoria en binds no-loopback — igual, no lo expongas.

```bash
# desde tu Mac
ssh -L 9119:127.0.0.1:9119 brain@TU-VPS
# o mejor:
tailscale up          # y accedes por la IP de la tailnet, sin abrir un solo puerto
```

**2. Hermes lee el mismo cerebro.** Monta el vault y apunta su memoria de proyecto al `CLAUDE.md` del wiki. Un solo contrato para todos los agentes.

**3. Hermes escribe crudo, no curado.**

```
/vault/raw/daily/<fecha>/hermes.md      ← ✅ aquí
/vault/wiki/...                          ← ❌ jamás
```

> **Regla de oro multi-agente: todos escriben en `raw/`, uno solo escribe en `wiki/`.**
> Si Claude Code, Hermes y OpenClaw editan el wiki al mismo tiempo, en una semana tienes tres versiones de la verdad y ningún merge limpio.

### Observabilidad (aprendida a golpes)

Un gateway con reinicios silenciosos parece que funciona hasta que un día no. Deja esto corriendo:

```bash
# alerta si el gateway reinicia más de 2 veces en 30 min
grep -c "gateway start" ~/.hermes/logs/gateway.log
grep -E "ReadTimeout|ReadError" ~/.hermes/logs/gateway.error.log | tail -20
```

Los `httpx.ReadTimeout` de Telegram disparan el snap mechanism (`bootout` → `bootstrap`). Son auto-recuperativos, pero si se repiten, sube los timeouts en `config.yaml`. **Sin logs no tienes sistema, tienes suerte.**

---

## 5. Sync con tu Mac y tu teléfono

```
        VPS  (escribe la ingesta — fuente de verdad de lo generado)
         ↕  git
   Mac / iPhone  (lees, exploras, curas)
```

**En Obsidian (Mac y móvil):** plugin **Obsidian Git** → pull cada 10 min, auto-commit cada 30 min, push al cerrar.

**Reglas anti-conflicto:**

1. El VPS **solo** escribe en `wiki/` durante la ingesta nocturna; tú duermes.
2. Tú escribes en `raw/` (clips, notas) y editas poco el wiki a mano.
3. Si hay conflicto: `git checkout --theirs` sobre `wiki/` (el agente lo puede regenerar), `--ours` sobre `raw/` (tus fuentes mandan).

**Alternativa sin git:** Syncthing entre Mac y VPS. Más simple de arrancar, **peor** cuando algo sale mal — sin historial no puedes revertir una mala pasada del agente. Recomiendo git.

---

## 6. Backups

```bash
# /opt/brain/bin/backup.sh
#!/usr/bin/env bash
set -euo pipefail
STAMP=$(date +%Y-%m-%d)
tar --exclude='graphify-out' --exclude='.git' \
    -czf /opt/brain/backups/vault-$STAMP.tar.gz -C /opt/brain vault
find /opt/brain/backups -name 'vault-*.tar.gz' -mtime +30 -delete
```

Timer diario a las 03:00. Y una copia fuera del VPS (rclone a R2/S3/Drive) — el repo git ya es tu segunda copia, pero un repo comprometido y un tar viejo no fallan al mismo tiempo.

**Qué se respalda y qué no:**

| Se respalda | No se respalda |
|-------------|----------------|
| `wiki/` — irreemplazable | `graphify-out/` — se regenera en minutos |
| `raw/` — tus fuentes | `.git/` — está en el remoto |
| `CLAUDE.md`, `prompts/` — el contrato | logs |

---

## 7. Doctor — cómo sabes que sigue vivo

`/opt/brain/bin/doctor.sh` (versión completa en `kit/scripts/brain-doctor.sh`):

```bash
#!/usr/bin/env bash
VAULT=/opt/brain/vault
echo "== Cerebro =="
echo "Notas:        $(find $VAULT/wiki -name '*.md' | wc -l)"
echo "Wikilinks:    $(grep -roh '\[\[[^]]*\]\]' $VAULT/wiki --include='*.md' | wc -l)"
echo "Última ingesta: $(ls -t $VAULT/wiki/diario/ 2>/dev/null | head -1)"
echo "Días sin ingesta: $(( ( $(date +%s) - $(date -r $VAULT/wiki/diario/$(ls -t $VAULT/wiki/diario | head -1) +%s) ) / 86400 ))"
echo "== Servicios =="
systemctl --user is-active brain-ingest.timer
docker inspect -f '{{.State.Health.Status}}' hermes-brain 2>/dev/null || echo "hermes: n/a"
echo "== Git =="
cd $VAULT && git log --oneline -3
echo "== Disco =="
du -sh $VAULT/wiki $VAULT/raw
```

Súmale una alerta: si pasan **2 días sin entrada de diario**, manda un mensaje a tu Telegram. Un cerebro que dejó de comer no avisa solo.

---

## 8. Checklist de puesta en marcha

```
[ ] usuario brain sin sudo, con linger habilitado
[ ] /opt/brain/vault es repo git con remoto privado
[ ] CLAUDE.md del kit adaptado a tu negocio
[ ] settings.json con allowlist y deny sobre raw/
[ ] brain-ingest.timer activo y probado a mano
[ ] primera ingesta corrida con 5 fuentes reales
[ ] Obsidian Git sincronizando en Mac
[ ] Hermes en loopback + Tailscale o túnel SSH
[ ] backup diario + copia fuera del VPS
[ ] doctor.sh corriendo y alertando a Telegram
[ ] .gitignore con graphify-out/ y binarios
```
