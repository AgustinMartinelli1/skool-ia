# Plantilla · descripción de uso para App Review

> En inglés, concreta: quién manda, a quién, qué plantilla, qué pasa después y cómo se da de baja.
> Cambia todo lo que está entre [corchetes]. Escribe todas las respuestas en este archivo **antes** de abrir el formulario: una vez enviado, Meta no deja editar ni cancelar.

## Permisos (acceso avanzado)

| Permiso | Para qué |
|---|---|
| `whatsapp_business_messaging` | Mandar plantillas y leer respuestas |
| `whatsapp_business_management` | Leer y crear plantillas, ver el estado del número y sus límites |
| `public_profile` | Lo usa Facebook Login for Business durante Embedded Signup para identificar al admin que conecta. No se guarda nada |

Cada permiso pide: **descripción de uso** (en inglés), **video** del uso real y, para `whatsapp_business_management`, **una llamada de prueba a la API** con la app.

## Descripción de uso

```text
[Cliente] [qué hace]. [Portal] is [Cliente]'s own system: about N days before [evento], it sends a pre-approved utility template from [Cliente]'s WhatsApp Business number to the [destinatario] who opted in. The message links to a private form where [destinatario] [acción]. Later utility templates remind them if the form is still pending, acknowledge receipt, and escalate to a supervisor when there is no response. Recipients can reply "BAJA" to stop the messages. The app only messages contacts who gave consent, and it only uses [Cliente]'s own WhatsApp Business Account.
```

## Para `whatsapp_business_management`

Deja claro que no administras cuentas de otros negocios:

```text
…so the app is onboarded through Embedded Signup as a Tech Provider; it does not manage accounts owned by other businesses.
```

## Lo que nos ahorró tiempo

- **La llamada de prueba, el día 1.** En Graph API Explorer, con la app seleccionada: `GET /<WABA_ID_de_prueba>/message_templates`. Meta tarda hasta 24 h en marcarla completa.
- **Videos reproducibles.** Grabados con Playwright, narración con `say` (macOS) y el token desenfocado.
  - Video 1: mensaje enviado con la Cloud API desde API Setup, más un clip del celular recibiéndolo.
  - Video 2: plantilla Utility creada en WhatsApp Manager.
- **Data handling:** tus procesadores reales (base de datos, hosting, servidor, gestor de contraseñas, la agencia), el responsable de los datos (el cliente, con su país), si hubo solicitudes de autoridades de seguridad nacional y la política aplicable.
- **Instrucciones para el revisor:** paso a paso de qué ver y dónde.
- **Tiempo:** Meta no publica un plazo en su documentación; la nuestra tardó ~18 días. Al aprobarse, **publica la app**.

## Las fuentes no coinciden

- **Audio del video:** un curso dice que los revisores no escuchan y graba sin audio, con rótulos en inglés; nosotros mandamos narración y se aprobó. Rótulos + narración cubre las dos.
- **`public_profile`:** nosotros lo mandamos junto con los demás y se aprobó; otro curso lo manda aparte, el día de la aprobación.
