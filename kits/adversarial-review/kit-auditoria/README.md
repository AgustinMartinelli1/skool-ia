# 🎁 Kit de Auditoría Adversarial

> Regalo de la clase **Adversarial Review** — Imperio Agéntico · Carlos Domínguez

La idea de toda la clase cabe en una frase: **el que escribe el código no puede
ser el que lo aprueba.** Aquí tienes todo para poner a un segundo cerebro (Codex,
opencode, el que sea) a *romper* lo que construiste — antes de que lo haga un usuario.

## Qué hay aquí

| Archivo | Para qué |
|---|---|
| `01-setup-codex-claude-code.md` | Instalar y usar el plugin oficial de Codex en Claude Code, la extensión de VS Code y opencode |
| `02-prompt-seguridad.md` | Prompt de auditoría de **seguridad** (copia y pega) |
| `03-prompt-ui-ux.md` | Prompt de auditoría de **UI y UX** (con capturas) |
| `04-prompt-verificacion-cruzada.md` | Prompt para que un **tercer** cerebro verifique un arreglo (encontrar ≠ arreglar) |
| `05-checklist-prelanzamiento.md` | El checklist que corres antes de dar cualquier build por terminado |
| `06-forge-auditoria.md` | Auditar con **Forge** (la capa empaquetada sobre Codex): comandos de UI/UX/seguridad, verificados contra Forge v5.3.1 |
| `07-codex-security.md` | **Codex Security** (el auditor oficial de OpenAI, open-source): instalación, comandos y resultado real contra la demo |
| `ejemplo-reporte-codex-security/` | Reporte **real** de Codex Security vs FacturaFácil: `report.md`, `findings.json`, `results.sarif`, `findings.csv` |
| `../demo-facturafacil/` | La app de demo completa con **43 hallazgos plantados** y su hoja de respuestas para que practiques |

## Cómo usar el kit en 5 pasos

1. **Instala** el segundo cerebro → `01-setup-codex-claude-code.md`.
2. **Neutraliza las trampas** → apaga `AGENTS.md` (`-c project_doc_max_bytes=0`) y reencuadra el prompt si te bloquea.
3. **Ataca** → corre el prompt de seguridad y el de UI/UX (con capturas) sobre tu cambio.
4. **Decide** → tú filtras los hallazgos: ¿es real?, ¿qué severidad?, ¿lo arreglo ahora?
5. **Re-audita el arreglo** → `04-prompt-verificacion-cruzada.md`, idealmente con un cerebro distinto al que lo escribió.

¿Quieres esto empaquetado en comandos con score y reporte? Ve a `06-forge-auditoria.md` —
Forge corre el mismo patrón sobre Codex (`/temple`, `/adversarial-review`, `/critique`, `/web-audit`).

La regla que no se rompe: **el humano decide QUÉ; el segundo cerebro ATACA; el humano FIRMA.** 👑
