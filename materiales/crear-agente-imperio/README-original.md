# crear-agente-imperio

Un skill de Claude Code para construir **agentes de IA que corren solos en la nube** — el mismo método con el que armo automatizaciones para mis clientes y que enseño en **Imperio Agéntico**.

Le dices a Claude qué quieres automatizar, te hace un par de preguntas, y te deja el agente **funcionando en internet** (Cloudflare) por unos ~$5/mes. Sin que sepas programar.

```bash
curl -fsSL https://raw.githubusercontent.com/Carlos-Dominguez-faber/crear-agente-imperio/main/install.sh | bash
```
<sub>Windows (PowerShell): `irm https://raw.githubusercontent.com/Carlos-Dominguez-faber/crear-agente-imperio/main/install.ps1 | iex`</sub>

---

## Por qué lo hice

Llevo años armando automatizaciones. El dolor de siempre: las construyes, funcionan, las entregas… y a la semana el cliente te escribe que se rompieron. Y te toca meterte a mano a arreglarlas.

Este skill le da la vuelta a eso: **Claude Code construye el agente y también lo mantiene** — cuando algo falla, le pegas el error y lo arregla hablándole. El agente vive en **Cloudflare** (barato y confiable), y el "cerebro" es cualquier modelo barato por API vía **OpenRouter** (no la API cara de agentes administrados). Ese es todo el truco.

## Cómo se usa

1. Instálalo (comando de arriba) y abre Claude Code.
2. Escribe `/crear-agente` — o directo: *"quiero un agente que me avise cuando alguien hable de mi marca"*.
3. Contesta las preguntas. Al final tienes tu agente vivo, corriendo solo.

La primera vez toma ~45 min (creas tus cuentas en el camino). El segundo agente, ~15.

## Qué puedes construir

- Vigilar menciones de tu marca y avisarte solo lo negativo o importante
- Un resumen de tu industria cada mañana en tu celular
- Clasificar y responder los leads que entran por tu formulario
- Alertarte si tu sitio se cae o cambia un precio
- Ideas de contenido diarias para tu nicho

…o lo que se te ocurra: le describes tu "empleado ideal" y Claude diseña la arquitectura.

## Qué necesitas

- **Claude Code** ([claude.com/code](https://claude.com/code)) y **git**.
- Una cuenta de **Cloudflare** y una key de **OpenRouter** — el skill te lleva de la mano a sacarlas.

## Lo que aprendes de fondo (La Forja)

Esto no es solo "instala y usa". Es parte de **La Forja**, mi metodología para construir con Claude Code: cuando entiendes cómo está hecho este skill, dejas de *usar* skills y empiezas a *crear los tuyos*. Ahí pasas de operador a dueño de tus sistemas.

Todo el material y las clases en vivo están en la comunidad: **[skool.com/imperio](https://skool.com/imperio)**.

---

<sub>Método basado en el enfoque Claude Code + Cloudflare Agents SDK, adaptado con OpenRouter y mi flujo de trabajo. Licencia MIT — úsalo y modifícalo libremente. Hecho por Carlos Domínguez.</sub>
