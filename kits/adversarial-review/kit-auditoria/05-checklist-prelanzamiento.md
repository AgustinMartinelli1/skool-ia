# 05 · Checklist adversarial pre-lanzamiento

Córrelo con el **segundo** cerebro antes de dar cualquier build por terminado.
No es una lista de "revisé yo": es una lista de "otro criterio intentó romperlo".

## Proceso

- [ ] Corrí `/codex:adversarial-review` (o el equivalente), **no** solo `review` normal.
- [ ] Neutralicé el `AGENTS.md` / `CLAUDE.md` (`-c project_doc_max_bytes=0` + preámbulo de override).
- [ ] Reencuadré el prompt como "code review adversarial" si me bloqueó por "pentest".
- [ ] Le di **capturas** para auditar la UI, con un criterio escrito (no solo "mejóralo").
- [ ] Cada hallazgo trae impacto concreto y arreglo concreto (si no, es ruido).

## Seguridad

- [ ] Auth y permisos verificados **en el servidor**, no solo en el frontend (probado con `curl` sin sesión).
- [ ] Ningún dato de otro usuario/inquilino alcanzable por **IDOR** (el id no se confía del cliente).
- [ ] Sin **SQL injection** ni **XSS** (nada concatenado, nada de `dangerouslySetInnerHTML` sobre input).
- [ ] Secretos **fuera del bundle** del cliente (ningún `NEXT_PUBLIC_` en una llave server-only) y **fuera del repo** (`.env` en `.gitignore`).
- [ ] Los errores no vuelcan stack/SQL/mensajes crudos al cliente.
- [ ] Los POST/PUT **validan** tipos, rangos y pertenencia.
- [ ] Sin endpoints de debug ni CORS `*` en producción.

## UX

- [ ] Los **4 estados**: loading, empty, error, success — no solo el happy path.
- [ ] Feedback visible de cada acción (nada de `alert()`, nada de silent failure).
- [ ] Acciones destructivas con confirmación.
- [ ] Formularios con validación inline y requisitos visibles.
- [ ] Componentes donde el usuario los espera (Jacob's Law) y navegación con estado activo.

## UI / accesibilidad

- [ ] Contraste ≥ WCAG AA (4.5:1) en todo el texto importante.
- [ ] Controles táctiles ≥ 44px y **foco visible** para teclado (sin `outline:none` global).
- [ ] `<button>`/`<a>` reales (no `<div onClick>`); inputs con `<label>`.
- [ ] Sin animaciones que parpadeen rápido.
- [ ] Responsive: sin anchos fijos que provoquen scroll horizontal.

## El fix

- [ ] El arreglo lo aplicó el **constructor**, no el auditor.
- [ ] El arreglo lo **re-auditó un cerebro distinto** al que lo escribió (`04-prompt-verificacion-cruzada.md`).
- [ ] Existe un test negativo que falla **sin** el fix y pasa **con** él (para fixes de seguridad).

---

> El humano decide **QUÉ**; el segundo cerebro **ATACA**; el humano **FIRMA**. 👑
