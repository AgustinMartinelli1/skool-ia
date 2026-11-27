# 06 · Auditar con Forge (la capa empaquetada)

> Verificado contra la instalación real: **Forge v5.3.1**, `~/.forge → ~/Developer/software/templates/forge`.

Las rutas 1–3 (`01-setup-codex-claude-code.md`) te enseñan a poner el segundo cerebro
a mano. **Forge** empaqueta ese mismo patrón en comandos con score y reporte. No es una
herramienta que compita con Codex: **corre sobre Codex**.

- `/adversarial-review` **requiere** `codex` CLI + `OPENAI_API_KEY`.
- `/review-loop` lanza a Codex con 4 agentes en paralelo vía Stop hook.
- `/temple --deep` añade `/adversarial-review` por dentro.

Primero apréndelo a mano (para tener criterio); luego, si quieres, córrelo empaquetado.

---

## Instalar Forge (una sola vez por máquina)

```bash
# macOS / Linux
git clone https://github.com/getforja/forge-pro.git ~/.forge
cd ~/.forge/tools/forge-cli && npm install && npm run build && npm link
forge doctor
```

```powershell
# Windows · PowerShell (nativo, sin WSL)
git clone https://github.com/getforja/forge-pro.git $HOME\.forge
cd $HOME\.forge\tools\forge-cli ; npm install ; npm run build ; npm link
forge doctor
```

⚠️ **Nunca** crees un alias `forge` en `~/.zshrc` ni en `$PROFILE`: tapa el binario y
rompe todo (es la causa #1 de soporte). Los tres pasos (`install → build → link`) van
siempre juntos.

---

## Los comandos de auditoría, por dimensión

| Dimensión | Comando | Qué hace |
|---|---|---|
| 🔐 Seguridad | `/temple security` | Solo la dimensión de seguridad: ripgrep sobre `src/` + threat-db (77) + `security-scan.sh`. **La más agnóstica al stack.** |
| 🔐 Seguridad | `/temple` | Full-project: 4 dimensiones (Seguridad 30% · Datos/RLS 25% · Caché/Rendimiento 25% · Calidad Web 20%) → Audit Score 0-100 + `AUDIT-<fecha>.md` + regla 🛑 **BLOQUEA DEPLOY** ante cualquier crítico. |
| 🔐 Seguridad | `/temple compare` | Compara contra el último snapshot en `.context/audits/`. La **tendencia** de la deuda dice más que el número absoluto. |
| 🔐 Seguridad | `/adversarial-review` | 4 agentes atacantes + Codex: **El Intruso** (OWASP/IDOR/secrets), **El Caos** (race conditions), **El Destructor** (boundaries), **El Saboteador** (UX rota) → Resilience Score. **Requiere codex + OPENAI_API_KEY.** |
| 🔐 Seguridad | `/inspeccionar` | Review del `git diff` vs main (11 categorías). Más rápido: solo lo que cambiaste. |
| 🎨 UI | `/critique` | UX/UI en 10 dimensiones, con **AI Slop Detection** como check #1. Lee la skill `impeccable` y tu `DESIGN.md` si existe. |
| 🎨 UI | `/web-audit` | 150+ checks Lighthouse: Performance, Core Web Vitals, **WCAG 2.1 (accesibilidad)**, SEO, Best Practices. Agnóstico: solo pide una URL corriendo. |
| 🎨 UI | `/redesign` | Audita el diseño existente → issues → fixes por impacto (UI heredada). |
| 🎨 UI | `/normalize` · `/polish` | Alinear al design system (tokens/spacing/colores/tipografía) · pase final de micro-refinamientos. |
| 🧭 UX | `/critique` | (las 10 dimensiones son UX/UI). |
| 🧭 UX | `/fragua-review` | Review con mentalidad de founder: "¿es bueno de verdad, o solo funciona?" — lo más cercano a un asesor externo. |

---

## Cómo se invocan según el agente

Los comandos son los mismos; solo cambia la sintaxis de invocación:

| Agente | Sintaxis | Ejemplo |
|---|---|---|
| Claude Code · OpenCode · Cursor | slash nativo | `/temple security` |
| Gemini CLI | namespace | `/forge:temple security` |
| Codex CLI | lenguaje natural (usa `COMMAND_INDEX.md` del proyecto) | *"Ejecuta el flujo temple de Forge, dimensión seguridad"* |

---

## Flujo recomendado: auditar la app de un voluntario (Escenario C)

Es el caso de la clase: proyecto ajeno, casi siempre en otro stack. Forge instala
**solo el cerebro** (comandos + skills + agentes), de forma aditiva; **nunca toca**
`src/`, `package.json` ni tus configs.

```bash
cd proyecto-del-voluntario
git commit -am "wip: antes de instalar Forge"   # commit limpio primero
forge init                                        # detecta el código → instala solo el cerebro
```

Luego, dentro del agente:

```
/avivar            # que el agente entienda el proyecto (documenta en zona FORGE:PRESERVE)
/temple security   # seguridad — la dimensión agnóstica
/web-audit         # UI/accesibilidad/performance — agnóstico, solo pide URL
/critique          # UX/UI + AI slop
/plan              # planifica las mejoras (aunque el proyecto no sea Forge)
```

---

## ⚠️ Advertencia crítica para la clase: no todo aplica a cualquier stack

La propia guía de Forge lo dice (§6.2). Para auditar apps de terceros, esto importa:

| Estado | Comandos | Nota |
|---|---|---|
| ✅ Agnóstico | `/temple security` · `/web-audit` · `/critique` · `/redesign` · `/fragua-review` · `/plan` · `/avivar` | Funcionan en cualquier stack. Empieza por aquí. |
| 🟡 Parcial | `/temple` (completo) · `/inspeccionar` · `/adversarial-review` | `/temple` completo: Datos/RLS asume Supabase y queda vacía en otros stacks. `/adversarial-review` auto-detecta el stack; si no lo reconoce, cae a vectores OWASP genéricos (sigue siendo útil). |
| ❌ No aplica | `/build` · `/add-*` · `/add-ui-kit` · `/landing` | Generan o modifican código asumiendo el Golden Path (Next.js+Supabase). |

**Regla práctica:** para un repo ajeno, confía en `/temple security` + `/web-audit` +
`/critique`. El resto interpрétalo como parcial.

---

## Discrepancia detectada en la guía PDF (v5.3.1)

La guía dice "threat-db de **~200 amenazas**" (págs. 12 y 20). El comando real
(`core/commands/temple.md`) y el archivo real
(`core/skills/la-herreria/references/threat-db.yaml`) tienen exactamente **77**.
Corrígelo en tu guía antes de repartirla.

---

## Forge vs. hacerlo a mano — cuándo usar cuál

| Quieres… | Usa |
|---|---|
| Entender el patrón, control total, o auditar sin instalar nada | Rutas 1–3 (plugin de Codex / extensión VS Code / opencode) |
| Un score, un reporte versionable y el flujo completo empaquetado | Forge (`/temple`, `/adversarial-review`, `/critique`, `/web-audit`) |

Los dos usan el mismo motor (Codex). La diferencia es cuánto está automatizado.
El humano sigue decidiendo QUÉ; el segundo cerebro ATACA; el humano FIRMA. 👑
