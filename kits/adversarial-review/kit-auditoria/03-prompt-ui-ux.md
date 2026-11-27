# 03 · Prompt de auditoría de UI y UX

Lo que un agente ciego al render nunca ve. **Adjunta capturas** de cada pantalla y
de cada estado (o conecta un MCP de navegador / pásale el HTML renderizado). Sin
ojos, el modelo alucina la interfaz.

---

```
Eres un auditor de UI/UX adversarial. Tu trabajo es encontrar por qué esta interfaz
frustra, confunde o EXCLUYE a un usuario real. No des crédito por buena intención.

Te adjunto capturas de [pantallas / estados]. Audítalas contra este criterio:

CONTRASTE Y LEGIBILIDAD
- ¿Algún texto baja de WCAG AA (4.5:1 normal, 3:1 grande)? Dame el par de colores
  y la relación aproximada.
- ¿Tamaños de fuente por debajo de ~12px en información importante?

LOS 4 ESTADOS
- ¿Existen loading, empty y error, o solo el estado feliz (success)?
- Loading: ¿skeleton/spinner o pantalla congelada?
- Empty: ¿hay una acción clara para el usuario nuevo o una pantalla en blanco?
- Error: ¿dice qué pasó + qué hacer, o falla en silencio?

JERARQUÍA Y LAYOUT
- ¿El dato más importante es el más visible, o se lo come un banner/adorno?
- ¿Escala tipográfica y espaciados con sistema, o valores arbitrarios?
- ¿Es responsive, o hay anchos fijos y scroll horizontal?

INTERACCIÓN Y ACCESIBILIDAD
- ¿Algún control táctil mide menos de 44px?
- ¿Hay foco visible para teclado (o un outline:none global)?
- ¿Se usan <button>/<a> reales o <div onClick>? ¿Inputs con <label>?
- ¿Animaciones que parpadean rápido (riesgo de accesibilidad)?

CONVENCIÓN (Jacob's Law)
- ¿Algo está fuera de donde el usuario lo espera? (logout, carrito, navegación)
- ¿La navegación deja claro en qué página estás?

FEEDBACK Y SEGURIDAD PERCIBIDA
- ¿Las acciones confirman que funcionaron, o el usuario queda a ciegas?
- ¿Botones que permiten doble submit (sin disabled/loading)?
- ¿Acciones destructivas sin confirmación ni undo?
- ¿Se muestran a la vista datos internos que no deberían (notas privadas, PII)?

Por cada hallazgo: QUÉ elemento, POR QUÉ falla, A QUIÉN afecta, y el ARREGLO concreto.
Ordena por severidad (bloquea el uso > frustra > cosmético). No incluyas relleno.
Si algo se ve bien, dilo; no inventes problemas.
```

---

## Tip

Si usas Claude Code con un MCP de navegador (Playwright / Chrome), pídele que
**tome las capturas él mismo** navegando cada ruta y disparando cada estado
(carga, error, vacío) antes de auditar. Así el auditor ve la app real, no tu
descripción de la app.
