# Walkthrough 06 — Notificar al alumno (Pushover / Slack / email)

> Cómo configurar que el agente avise cuando termina. Por default usamos **Pushover** (lo más confiable para push a iPhone/Android). **Slack** es la mejor opción si el alumno ya usa Slack en su negocio (avisar a un canal de equipo). Email queda como tercera opción.

---

## ¿Cuál escoger?

Decirle al alumno:

```
¿Cómo quieres que tu agente te avise?

1. Push al celular (Pushover) — lo más inmediato. $4.99 una vez (no es
   suscripción). Recomendado si es algo personal tuyo.
2. Slack — gratis si ya usas Slack. Ideal para avisar a un canal de tu
   equipo/negocio.
3. Email — gratis, pero menos inmediato.

¿Con cuál vamos?
```

Si escoge Pushover → seguir abajo. Si escoge Slack → ver la sección "Opción Slack". Si escoge email → ver "Alternativas".

---

## Opción Slack (stack de Imperio)

Si el alumno ya usa Slack, es la opción más rápida y gratis:

```
1. Ve a https://api.slack.com/messaging/webhooks
2. Tap "Create your Slack app" → "From scratch"
3. Ponle nombre (ej. "Mi Agente") y elige tu workspace
4. En el menú izquierdo, tap "Incoming Webhooks" → actívalo (toggle "On")
5. Tap "Add New Webhook to Workspace"
6. Elige el canal donde quieres que llegue el aviso → "Allow"
7. Te da una URL que empieza con https://hooks.slack.com/services/...
8. Cópiala y pégamela en el chat
```

**Cuando el alumno pegue la URL**:
- NO imprimir el valor después
- Guardar como `SLACK_WEBHOOK_URL` en `.dev.vars`
- El código usa el fragment `blueprints/fragments/notify-slack.ts`
- Responder: *"Listo, ya lo guardé. Tu agente avisará en ese canal de Slack."*

Test manual (Claude lo corre):

```bash
curl -X POST -H 'Content-type: application/json' \
  --data '{"text":"Test desde tu agente"}' \
  "$SLACK_WEBHOOK_URL"
```

Si llega el mensaje al canal → listo.

---

## Opción Pushover

Para push al iPhone/Android, Pushover es lo más confiable. Si existe el skill `pushover-notifications`, puedes delegarle el setup completo.

Desde dentro de este walkthrough:

```
Para las notificaciones al celular vamos a usar Pushover, que es lo más
confiable para iOS y Android. Te voy a guiar paso a paso. Toma 5 minutos.
```

---

## Resumen rápido (qué va a hacer el alumno)

1. **Crear cuenta Pushover** en https://pushover.net/signup (gratis registrarse)
2. **Copiar su USER_KEY** del dashboard (uno por cuenta de por vida)
3. **Crear una nueva Application** en https://pushover.net/apps/build:
   - Name: "Mi Agente" (o como quiera llamarlo)
   - Type: Application
   - Description: 1 línea
4. **Copiar el APP_TOKEN** de esa Application
5. **Instalar app Pushover en iPhone**: https://apps.apple.com/app/pushover/id506088175
   - 30 días gratis trial
   - Después $4.99 USD una sola vez (NO suscripción)
6. **Login en la app** con cuenta de Pushover
7. **Mandar test push** con curl desde la terminal del alumno

---

## Env vars finales

Al terminar el alumno tiene:

```
PUSHOVER_USER_KEY=u8xxxxxxxxxxxxxxxxxxxx     # constante (la persona, no cambia)
PUSHOVER_APP_TOKEN=apkxxxxxxxxxxxxxxxxxxxx    # único de este agente
```

---

## Defaults probados (los que el code usa)

En el fragment `blueprints/fragments/notify-pushover.ts`:

```typescript
priority: 1      // high — bypass quiet hours, banner persistent
sound: "magic"   // distintivo, reliable en iOS
```

**Importante:** priority=0 (default genérico) a veces NO dispara push en iOS por Focus mode/DND. SIEMPRE usar priority=1 para agentes que avisan al alumno.

---

## Para Android

Pushover también funciona en Android — el setup es igual:

- App Play Store: https://play.google.com/store/apps/details?id=net.superblock.pushover
- Mismo $4.99 USD una sola vez

---

## Para alternativas (si el alumno no quiere pagar $5 Pushover)

| Alternativa | Pros | Contras |
|---|---|---|
| **Telegram bot** | Gratis, reliable | 5-10 min setup adicional en BotFather |
| **Email (Resend free)** | Gratis | Menos inmediato — depende de tu email app |
| **Slack DM** | Gratis si ya usas Slack | Push de Slack a veces falla en iOS |
| **ntfy.sh** | Gratis, open source | Push en iOS es poco reliable (no usa APNs) |

**Recomendación**: si el alumno NO quiere pagar $5, ofrecer Telegram bot. Más reliable que email.

---

## Reglas del walkthrough

1. **Para Pushover completo**, delegar al skill `pushover-notifications` que ya existe.
2. **Para alternativas (Telegram/email)**, ajustar el `notify-*.ts` fragment según el canal escogido.
3. **El alumno DEBE haber instalado y loggeado la app en su phone ANTES** de seguir adelante. Si no, los tests fallan silenciosamente.
4. **Mandar un test push antes de seguir.** Si el alumno no recibe el test, hay que arreglar antes de codear más.
