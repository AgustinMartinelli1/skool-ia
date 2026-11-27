# VPS — units, timers y compose

Archivos listos para copiar. Asumen el layout de `02-vps-segundo-cerebro.md`:
vault en `/opt/brain/vault`, scripts en `/opt/brain/bin`, usuario `brain` sin sudo.

## Instalación

```bash
# como usuario brain
mkdir -p ~/.config/systemd/user
cp systemd/*.service systemd/*.timer ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now brain-ingest.timer brain-lint.timer brain-graph.timer brain-backup.timer
systemctl --user list-timers | grep brain
```

⚠️ Requisito previo, si no, los timers no corren cuando cierras la sesión SSH:

```bash
sudo loginctl enable-linger brain
```

## Probar antes de confiar

```bash
systemctl --user start brain-ingest.service
journalctl --user -u brain-ingest -n 50 --no-pager
tail -50 /opt/brain/logs/ingest-$(date +%F).log
```

## Horarios

| Unit | Cuándo | Qué hace |
|------|--------|----------|
| `brain-ingest` | diario 23:30 | cosecha + ingesta + commit + push |
| `brain-lint` | domingo 09:00 | lint mecánico + reporte |
| `brain-graph` | sábado 04:00 | reconstruye el grafo sobre `raw/` |
| `brain-backup` | diario 03:00 | tar del vault, retención 30 días |
| `brain-doctor` | diario 08:00 | health check + alerta a Telegram |

## Hermes

```bash
cp hermes/docker-compose.yml /opt/brain/hermes/
cd /opt/brain/hermes
cp .env.example .env    # y llénalo
docker compose up -d
curl -s localhost:8642/health
```

**Nunca** cambies `127.0.0.1:8642` por `0.0.0.0:8642`. Para llegar desde tu Mac usa Tailscale
o un túnel SSH (`ssh -L 9119:127.0.0.1:9119 brain@TU-VPS`).
