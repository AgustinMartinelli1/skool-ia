# Troubleshooting · Tech Provider y coexistencia

> De la experiencia de la comunidad y del caso real de la clase. Verificado contra la documentación de Meta el 17-nov-2026.

## «Dice success y no llega nada» (revisa en este orden)

1. **La app está en Development.** Enviar con el token funciona; recibir webhooks de números reales, no. Publícala.
2. Falta el campo `messages`, o la suscripción a nivel de app al objeto de WhatsApp.
3. La WABA no está suscrita: `GET /{WABA_ID}/subscribed_apps`.
4. Un **override** apunta a otra URL.
5. En n8n estás viendo la **Test URL**: Meta siempre manda a la de producción, con el workflow publicado.
6. Escribes desde el propio número: eso es `smb_message_echoes`, no `messages`.
7. En pruebas, el número que escribe no es destinatario permitido.

## El flujo y la coexistencia

| Síntoma | Causa probable | Arreglo |
|---|---|---|
| Solo ofrece números nuevos | Configuración *General* o tipo Cloud API; extras de v4 sin `version` | Configuración nueva, variante WhatsApp Embedded Signup, y v5 |
| «Conectado» pero no llega nada | Se usó «Vincula una cuenta de WhatsApp Business»: solo reclama el número | Revisa Dispositivos vinculados en el celular; rehaz con Embedded Signup |
| Tu portafolio sale deshabilitado: «owns the app» | Por diseño: el portafolio dueño de la app no puede ser cliente de su propio flujo | Tu número: API Setup. Para probar: otro portafolio |
| «Función no disponible» | Perfil sin rol en la app, o falta `public_profile` en acceso avanzado | Perfil admin; segundo envío de App Review |
| `#2655111` | Acceso estándar | Rol en la app del perfil del popup, «Hazte socio», verificación del negocio, versión del SDK, salud de la WABA |
| Diálogo de Chrome en vez del popup | FedCM descarta el `config_id` | `FB.init({ …, fedCM: false })` |
| `3441047` | Coexistencia con una cuenta que usa Marketing Messages | Otra cuenta, o sin Marketing Messages |
| `2655093` | El número ya está en coexistencia con otro partner | Desconectarlo primero desde la app |

## El override del webhook

```text
POST /{WABA_ID}/subscribed_apps        (o /{PHONE_NUMBER_ID}/subscribed_apps)
Authorization: Bearer <token del cliente>

{ "override_callback_uri": "https://n8n-del-cliente/webhook/xyz",
  "verify_token": "<uno que tú inventas>" }
```

- El handshake en la instancia destino es obligatorio (`hub.challenge` con 200).
- `{"success": true}` no lo prueba: confirma con `GET /{WABA_ID}/subscribed_apps`.
- Por WABA si comparten automatización; por número si van a instancias distintas.
- Solo aplica a algunos campos de webhook: revisa la lista de Meta.

## Cuando nada funciona

1. metastatus.com.
2. Pregúntale a la API: `GET /{business-id}?fields=verification_status`, `GET /{waba-id}` (`account_review_status`), `GET /{waba-id}/subscribed_apps`.
3. Ticket en developers.facebook.com/support, en inglés, con App ID, WABA ID, phone number ID, la hora exacta y qué esperabas. Nunca el token.
