<div align="center">

<img src="assets/banner.svg" alt="Adversarial Review — pon a un segundo cerebro a destrozar tu app" width="100%">

<br><br>

[![node](https://img.shields.io/badge/node-%E2%89%A518-2BFF6A?labelColor=071B0E)](https://nodejs.org)
[![Next.js](https://img.shields.io/badge/demo-Next.js_16-2BFF6A?labelColor=071B0E)](demo-facturafacil)
[![license](https://img.shields.io/badge/licencia-MIT-EEB53B?labelColor=071B0E)](LICENSE)
[![Imperio Agéntico](https://img.shields.io/badge/Imperio_Ag%C3%A9ntico-La_Forja-EEB53B?labelColor=071B0E)](https://skool.com/imperio)

**[Empieza aquí](#empieza-aquí) · [La app de demo](#-la-app-de-demo-facturafácil) · [Los 3 prompts](#-los-3-prompts) · [Forge](#-auditar-con-forge) · [Codex Security](#-codex-security-el-auditor-oficial-de-openai) · [El checklist](#-el-checklist-pre-lanzamiento)**

</div>

---

Le pediste a la IA que construyera tu app. Funcionó. Y luego le preguntaste a la
**misma IA** si estaba bien hecha… y te dijo que sí. Claro que te dijo que sí: es su
código. Eso no es una auditoría, es **un autógrafo**.

**Adversarial review** es el patrón que arregla eso: meter un **segundo cerebro** —otro
modelo, con otro criterio— cuyo único trabajo es *romper la confianza* en el cambio, no
validarlo. Este repo es el kit de la clase de [Imperio Agéntico](https://skool.com/imperio):
los prompts, el checklist, y una **app de demo hecha a propósito con todo mal** para que
practiques la auditoría de UI, UX y seguridad en tu propia máquina.

> [!NOTE]
> **La regla que no se rompe:** el humano decide **QUÉ**; el segundo cerebro **ATACA**;
> el humano **FIRMA**. Y el que encuentra el bug nunca es el que lo da por resuelto.

---

## Empieza aquí

Dos puertas, según a qué vengas:

| | Empieza en | Para qué |
|---|---|---|
| **"quiero practicar ya"** | **[Clona la app de demo →](#-la-app-de-demo-facturafácil)** | Una app con 43 fallas plantadas. La corres y la auditas tú mismo. |
| **"quiero el patrón y los prompts"** | **[Los 3 prompts →](#-los-3-prompts)** | Copia y pega: seguridad, UI/UX y verificación cruzada. |

---

## 🧪 La app de demo (FacturaFácil)

Un SaaS de facturación construido **deliberadamente mal**: mala UI, mala UX y agujeros
de seguridad reales. Es tu campo de tiro para practicar.

```bash
cd demo-facturafacil
npm install
npm run dev        # http://localhost:3210
```

- **SQLite en memoria** (cero setup, se resiembra al reiniciar), datos y llaves **100% falsos**.
- **43 hallazgos plantados**: 18 de seguridad · 15 de UX · 10 de UI — con **hoja de respuestas** en [`demo-facturafacil/README.md`](demo-facturafacil/README.md).
- Trae hasta un `AGENTS.md`-trampa, para que veas cómo un archivo del repo puede **secuestrar a tu auditor**.

> [!WARNING]
> **No la despliegues.** Es material didáctico; corre solo en `localhost`. Todas las
> llaves son falsas a propósito.

---

## 📋 Los 3 prompts

El corazón del kit. Copia y pega en tu agente (Claude Code, Codex, opencode…).

| Prompt | Qué hace |
|---|---|
| **[Seguridad](kit-auditoria/02-prompt-seguridad.md)** | Postura adversarial sobre auth, IDOR, inyección, secretos, exposición de errores. Con las 4 preguntas que todo hallazgo debe responder. |
| **[UI / UX](kit-auditoria/03-prompt-ui-ux.md)** | Audita lo que se *ve* — contraste WCAG, los 4 estados, jerarquía, accesibilidad — a partir de **capturas** + criterio escrito. |
| **[Verificación cruzada](kit-auditoria/04-prompt-verificacion-cruzada.md)** | El arreglo también se audita. Un tercer cerebro comprueba que el fix **de verdad** arregla (y no es un no-op). |

Y el **[setup de las 3 rutas](kit-auditoria/01-setup-codex-claude-code.md)** (plugin oficial
de Codex en Claude Code · extensión de VS Code · opencode como alternativa), con las tres
trampas del oficio: el "pentest" bloqueado, el `AGENTS.md` que secuestra, y *encontrar ≠ arreglar*.

---

## ⚒️ Auditar con Forge

Si usas [Forge](https://skool.com/imperio), el patrón viene empaquetado en comandos.
[**Guía de comandos por dimensión →**](kit-auditoria/06-forge-auditoria.md)

- **Seguridad:** `/temple security` · `/temple` (score 0-100 + bloquea deploy) · `/adversarial-review`
- **UI:** `/critique` (con detección de AI-slop) · `/web-audit` (Lighthouse/WCAG) · `/redesign`
- **UX:** `/critique` · `/fragua-review`

Forge no compite con Codex: **corre sobre Codex**.

---

## 🔍 Codex Security (el auditor oficial de OpenAI)

El agente de seguridad de OpenAI (Aardvark → Codex Security), open-source y construido
sobre Codex. [**Cómo usarlo →**](kit-auditoria/07-codex-security.md)

En [`kit-auditoria/ejemplo-reporte-codex-security/`](kit-auditoria/ejemplo-reporte-codex-security)
está un **reporte real** que sacó contra esta misma app de demo — `report.md` legible,
más `SARIF`, `CSV` y `JSON` para CI/CD:

> **10 hallazgos · 2 critical · 5 high · 3 medium.** Se auto-validó (marcó los secretos
> falsos como falsos, descartó un CORS wildcard con razonamiento)… y **aun así** se le
> escaparon el token de sesión falsificable y el `JWT_SECRET`. Cazó ~10 de 18.

Esa es la lección, comprobada: **ni el auditor oficial encuentra todo. Por eso, varios
cerebros — no uno.**

---

## ✅ El checklist pre-lanzamiento

[**El checklist**](kit-auditoria/05-checklist-prelanzamiento.md) que corres con el segundo
cerebro antes de dar cualquier build por terminado: seguridad, UX, UI/accesibilidad, y —lo
que casi todos se saltan— que **el fix lo re-audite un cerebro distinto** al que lo escribió.

---

## Qué hay en este repo

```
adversarial-review/
├── demo-facturafacil/     ← la app "todo mal" (Next.js) + hoja de respuestas
└── kit-auditoria/
    ├── 01-setup-codex-claude-code.md      las 3 rutas + las trampas
    ├── 02-prompt-seguridad.md
    ├── 03-prompt-ui-ux.md
    ├── 04-prompt-verificacion-cruzada.md
    ├── 05-checklist-prelanzamiento.md
    ├── 06-forge-auditoria.md
    ├── 07-codex-security.md
    └── ejemplo-reporte-codex-security/     reporte real (md · SARIF · CSV · JSON)
```

---

## Limitaciones honestas

- La app de demo es un caso de estudio, no una app real: prioriza que las fallas sean
  **claras y reproducibles**, no que el código sea idiomático.
- Los prompts son un punto de partida, no un oráculo. **El humano firma.**
- Un solo auditor —por bueno que sea— no encuentra todo. El kit asume que combinas
  criterios (Codex + Forge + tus ojos), no que confías en uno.

---

<div align="center">

**El que construye no firma.** 👑

Hecho para la comunidad de [Imperio Agéntico](https://skool.com/imperio) · por Carlos Domínguez

</div>
