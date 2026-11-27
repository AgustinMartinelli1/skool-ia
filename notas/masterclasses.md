# Masterclasses de los miércoles (Carlos Domínguez y Joaco)

Recaps completos en `materiales/masterclasses/` (los de abril y julio traen la transcripción y el chat).

---

## 2026-04-29 · Claude Code + n8n: el n8n-automation-kit

**Resumen en 5 líneas**
1. Claude Code puede crear, depurar y documentar flujos de n8n, si tiene los MCP (n8n, Playwright, Coolify) y las skills correctas.
2. El kit (`kits/n8n-automation-kit/`) trae plantilla de MCP, skills, 2 subagentes, un `CLAUDE.md` tipo cuestionario y un `MEMORY.md` que acumula errores y arreglos.
3. Validación doble: por MCP y viendo el flujo con Playwright en tu Chrome con sesión iniciada. La documentación de los MCP a veces está desactualizada (n8n 1.x) y arma nodos rotos.
4. Sirve muy bien para flujos deterministas; para nodos de AI Agent, vos los configurás y Claude te ayuda a planear.
5. Demo: convirtió un flujo de Make (ebooks personalizados) a n8n de forma autónoma. Caso real: fábrica de reels a ~1,50 USD por video.

**Para aplicar**
- n8n en un VPS con **Coolify** (no limita servicios y tiene MCP). El token de Coolify es root: cuidado.
- Credenciales en `.env.local`, nunca en el chat. API key de n8n con vencimiento corto.
- Modelo para seguir instrucciones: Sonnet (Opus gasta demasiado).
- Ahorrar tokens: Esc Esc (rewind) para volver atrás después de un error, `/btw` para preguntas al costado.
- No instalar cientos de skills a nivel usuario: se cargan en todos los proyectos y comen contexto.
- Vender: en tu infraestructura con mensualidad (lo simple) o en la del cliente con mantenimiento mensual (lo grande). Un front simple encima de n8n ayuda a venderlo.

---

## 2026-07-01 · El agente de 5 USD: Cloudflare Workers + OpenRouter

**Resumen en 5 líneas**
1. "Un chatbot responde; un agente decide qué hacer y lo hace" (cerebro = LLM, manos = herramientas, bucle).
2. Claude Code es el ingeniero (construye, despliega, lee logs y repara), Cloudflare Workers la casa (5 USD/mes) y OpenRouter el cerebro (cambiás de modelo sin tocar código).
3. Dos tipos: **webhook** (reactivo, p. ej. triaje de leads) y **cron** (proactivo, p. ej. vigilante de menciones). Arquitectura en 3 cajas: entrada → procesamiento → salida.
4. Todo está empaquetado en el skill `crear-agente-imperio` (ya instalado en este repo).
5. Se vende como servicio: hospedado en **tu** Cloudflare, con mensualidad según cuánto le duele el problema al cliente, no según lo que te cuesta.

**Para aplicar**
- Comandos: `npx wrangler dev` (local en :8787) → `npx wrangler login` → `npx wrangler deploy` → `npx wrangler secret put CLAVE`.
- Costo típico de un agente diario: 5–7 USD/mes (LLM barato, NewsAPI gratis).
- **Seguridad**: limitar el contexto al negocio, rate limit por IP (Upstash), tope de gasto en la API, prompt caching. Ejemplo: "levanta muertos" da 3 usos/día sin cuenta, 20 con registro.
- No sirve para cómputo pesado (video 4K): para eso Modal o un VPS.
- n8n y Cloudflare se combinan: n8n delega por webhook un proceso largo a un Worker.
- Baneo de Meta en escalera: número → portafolio → cuenta de Facebook. Para prospección en frío, usar un número separado.

---

## 2026-09-16 · WhatsApp: el cambio de cobro del 1 de octubre

**Resumen en 5 líneas**
1. Desde el 1-oct-2026, dentro de la ventana de 24 h también se cobra cada respuesta ("mensaje de servicio"), con **1.000 gratis por número al mes**. Se cobra por mensaje **entregado**.
2. El precio depende del país donde está registrada la cuenta, no del cliente. **Argentina es de los más caros: ~0,026 USD por mensaje** (Colombia 0,008, México 0,0085, Chile y España 0,020, EE. UU. 0,0034).
3. Coexistencia = mismo número en el celular y en la API (lo que respondés a mano desde el celular no se cobra). Cloud API = número dedicado: el número ya no vuelve a servir en la app.
4. "El bot no es el producto": el valor está en lo que pasa después (CRM, seguimiento, derivación a humano, control de costos, reactivación).
5. Para no quemar números: portafolio verificado, mail con dominio propio, y que nombre, sitio web, verificación y política de privacidad cuenten la misma historia.

**Para aplicar**
- Ponerle **candados** al agente: máximo de mensajes antes de derivar a humano, respuestas cortas (no "biblias").
- Fuera de la ventana de 24 h, solo plantillas aprobadas (marketing, utilidad, autenticación). Nunca disfrazar marketing de utilidad: strike.
- Anuncios de clic a WhatsApp: **72 h** de conversación gratis. Usarlas para calificar.
- Tarjeta de pago en **tu** WABA (no la del cliente) y contratos que digan quién paga los mensajes.
- Agentes nativos de Meta: caros (~4–5 centavos por respuesta), sin herramientas, sin derivación a humano, excluidos en salud y finanzas. No sirven para la mayoría.
- GoHighLevel: su Conversation AI no tiene tool-calling, el webhook espera solo 1 minuto y cobra la IA aparte.
- Modelos: Sonnet si el agente llama muchas herramientas; Haiku si es conversacional.
- Problemas nuevos: los **@usuario** de WhatsApp llegan sin número de teléfono (rompen flujos que usan el teléfono como ID); un WABA sin saldo no entrega mensajes pero el CRM puede marcarlos como enviados.
- Calentar un número importa en coexistencia; con Cloud API + portafolio verificado + buenas prácticas, no hace falta.
- Herramientas que mostró: calculadora de costos, skill "WhatsApp Doctor" (diagnóstico del WABA; **no está en el material recibido**) y el MCP oficial de Meta para WhatsApp (rollout gradual).
- El recap dice "Perú 0,300 USD", seguramente un error de transcripción (probablemente ~0,03). Verificar en la tabla oficial de Meta antes de cotizar.
