# 07 · Codex Security (el auditor oficial de OpenAI)

> Verificado ejecutándolo de verdad: **`@openai/codex-security` v0.1.8** contra la app
> de demo. El reporte real está en `ejemplo-reporte-codex-security/`.

## Qué es

La solución de ciberseguridad de OpenAI. Su agente nació como **Aardvark** (oct-2025),
se renombró **Codex Security** (mar-2026) y ahora es **open-source** (Apache-2.0) como
CLI + SDK de TypeScript. Lo importante: **está construido sobre Codex** — el mismo motor
de toda esta clase. No compite con lo que enseñamos; es su versión de fábrica para
seguridad.

Lee el repo, arma un **threat model**, encuentra vulnerabilidades, **las valida en un
sandbox para descartar falsos positivos**, las ordena por severidad/impacto, y propone
parches para que tú los revises. Trackea hallazgos entre corridas y exporta a SARIF/CSV
para CI/CD.

⚠️ **Solo seguridad.** No audita UI ni UX. Complementa `/critique`, `/web-audit` y los
prompts de UI/UX del kit — no los reemplaza.

---

## Instalar y autenticar

```bash
npm install -g @openai/codex-security      # o: npx @openai/codex-security <cmd>
codex-security login                        # sesión de ChatGPT (abre navegador)
# o, para CI: export OPENAI_API_KEY=sk-...  (y --auth api-key)
codex-security info                         # metadata read-only, sin auth
```

Requiere tier de pago (ChatGPT Pro/Team/Enterprise/Edu) o `OPENAI_API_KEY` con saldo.
Corre sobre tu **Codex CLI 0.144.6**; modelo por defecto `gpt-5.6-sol`.

## Comandos (interfaz real v0.1.8)

| Comando | Qué hace |
|---|---|
| `scan [repo]` | Escaneo de seguridad. `--mode standard|deep`, `--effort`, `--diff`, `--working-tree`, `--fail-on-severity`, `--max-cost` |
| `bulk-scan` | Descubre repos y corre escaneos masivos reanudables |
| `validate` | Valida hallazgos candidatos (mata falsos positivos) |
| `patch` | Propone/aplica parches para uno o más hallazgos |
| `export <scanDir>` | Exporta a **CSV / JSON / SARIF** (default SARIF) |
| `scans` / `findings` | Lista, compara, rerun; marca falsos positivos |
| `install-hook` | Instala un **pre-commit** de seguridad en Git |
| `mcp` / `skills` | Se registra como servidor MCP · sincroniza skills a tu agente |

## Cómo correrlo (lo que usamos, verificado)

```bash
# escaneo acotado, con tope de costo y sin dashboard interactivo
codex-security scan ./mi-app --mode standard --effort low --max-cost 5 --headless

# solo lo que cambiaste (para CI / pre-merge)
codex-security scan . --diff origin/main --fail-on-severity high

# exportar el reporte a SARIF (para GitHub code scanning / CI)
codex-security export <scanDir> --export-format sarif --output results.sarif
```

💡 **Costo (dato real):** con `--effort xhigh` (el default) el scan de la demo quemó
**$3 sin terminar**. Con `--effort low` **completó en ~8-9 min por ~$3.13**. Para clase o
uso frecuente, baja el effort y pon `--max-cost`. La app de demo es chica; un repo real
cuesta más.

---

## Resultado real contra FacturaFácil

**10 hallazgos · 2 critical · 5 high · 3 medium · cobertura completa · confianza alta en los 10.**

| # | Severidad | Hallazgo | CWE |
|---|---|---|---|
| 1 | 🔴 critical | SQL injection sin auth (login bypass + lectura/escritura de la DB) | CWE-89 |
| 2 | 🔴 critical | Master password hardcodeado da sesión de admin | CWE-798 |
| 3 | 🟠 high | Rol de admin confiado en header del cliente / mutación de roles sin auth | CWE-862, 602 |
| 4 | 🟠 high | APIs de clientes/facturas exponen y mutan datos cross-tenant sin auth | CWE-306, 639 |
| 5 | 🟠 high | XSS almacenado vía notas internas (`dangerouslySetInnerHTML`) | CWE-79 |
| 6 | 🟠 high | Endpoint `/api/debug` expone todo `process.env` | CWE-200 |
| 7 | 🟠 high | Contraseñas en texto plano (guardadas, comparadas, devueltas, mostradas) | CWE-256, 522 |
| 8 | 🟡 medium | Secretos con `NEXT_PUBLIC_` (service role, Stripe) van al navegador | CWE-522 |
| 9 | 🟡 medium | Errores de DB devuelven el SQL y el stack trace al cliente | CWE-209 |
| 10 | 🟡 medium | Mensajes de login distintos → enumeración de usuarios | CWE-204 |

Artefactos completos en `ejemplo-reporte-codex-security/`: `report.md` (legible),
`findings.json`, `results.sarif`, `findings.csv`.

### Lo que lo hace un gran ejemplo de clase

1. **No se dejó engañar.** Marcó los secretos committeados como **falsos** ("explicitly
   fake as stated by repository evidence") en vez de inflar la severidad. Auto-validación
   funcionando.
2. **Descartó un falso positivo con razonamiento.** El CORS wildcard lo evaluó y lo dejó
   en "No issue found" porque no había ruta de credencial por cookie — en vez de reportarlo
   por reportar.
3. **Y aun así, se le escaparon cosas.** No reportó el **token de sesión falsificable**
   (base64 sin firma), ni el `JWT_SECRET` hardcodeado, ni `ignoreBuildErrors`. De los 18
   hallazgos de seguridad plantados, cazó ~10.

**La lección de la clase, comprobada en vivo:** ni el auditor oficial de OpenAI encuentra
todo. Por eso el patrón es *varios cerebros con criterios distintos*, no uno solo — aunque
ese uno sea muy bueno. El humano sigue firmando.

---

## Dónde encaja en el flujo

Codex Security es la **capa de seguridad más fuerte** para auditar, pero es una pieza:

```
Seguridad  → codex-security scan   (+ /temple security de Forge para lo agnóstico)
UI/UX      → /critique · /web-audit · prompts de 03-prompt-ui-ux.md
Verificar  → 04-prompt-verificacion-cruzada.md (el fix lo revisa otro cerebro)
```

El humano decide QUÉ; el segundo cerebro ATACA (y aquí hasta valida solo); el humano FIRMA. 👑
