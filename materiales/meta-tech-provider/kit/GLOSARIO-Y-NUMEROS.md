# Glosario y números de referencia

## Glosario mínimo

| Término | Qué es |
|---|---|
| **Portafolio comercial** (Business Manager) | La "empresa" dentro de Meta. Dueña de apps, cuentas de WhatsApp, usuarios y método de pago. |
| **Verificación del negocio** | Meta valida documentos legales del portafolio. Sin ella: 250 conversaciones iniciadas por el negocio cada 24 h. |
| **WABA** (WhatsApp Business Account) | La cuenta de WhatsApp dentro del portafolio. Tiene números y plantillas. |
| **Cloud API** | La API de WhatsApp alojada por Meta. Es lo que usa tu código para mandar plantillas. |
| **App de Meta** | Lo que creas en developers.facebook.com. Pide permisos, recibe webhooks y lanza Embedded Signup. |
| **Usuario de sistema** | Un "empleado robot" del portafolio. Su token no expira. Es el único token apto para producción. |
| **Embedded Signup** | Ventana de Meta que tu sitio abre para que el dueño del número conecte su WABA a tu app. |
| **Coexistencia** | El mismo número funciona a la vez en la app del celular y en la Cloud API. |
| **Tech Provider** | Una app que puede dar de alta clientes con Embedded Signup. Se declara en el panel y pasa App Review. Gratis. |
| **Solution Partner / BSP** | Un tercero que ya es partner y te presta su Embedded Signup. Cuesta dinero y suma un subencargado de datos. |

## Números de referencia (México, finales de 2026)

> ⚠️ Verifícalos en la documentación de Meta el día que los uses: cambian seguido.

- **Costo por plantilla Utility:** 0.0085 USD (~17 centavos MXN; tarifa de lista desde el 1-oct-2026, antes de descuentos por volumen). Meta factura en México. Con ~200 destinatarios y recordatorios, del orden de ~90 MXN al mes.
- **Límites de mensajería** (conversaciones iniciadas por el negocio cada 24 h): portafolio nuevo, 250; al verificar el negocio (o con 2,000 envíos de calidad en 30 días), 2,000; después sube solo a 10K, 100K y sin límite según calidad y uso, en menos de 6 h por nivel. El límite es por portafolio, no por número: todos los números lo comparten.
- **Verificación de negocio:** 2 a 10 días hábiles. Lo dice el propio panel de Meta (paso «Business verification» del caso de uso de WhatsApp), aunque no aparece en su documentación pública.
- **Revisión de plantillas:** hasta 24 h según Meta; la apelación, otras 24 h.
- **App Review:** Meta no publica un plazo; en el caso real, ~18 días.
- **Embedded Signup:** v2/v3 deprecados el 15-oct-2026 (se sirven como v4); la versión actual es v5, desde el 20-oct-2026.

## Fuentes oficiales

- Embedded Signup para usuarios de la app de WhatsApp Business: developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/onboarding-business-app-users/
- Primeros pasos para Tech Providers: developers.facebook.com/documentation/business-messaging/whatsapp/solution-providers/get-started-for-tech-providers
- Messaging limits: developers.facebook.com/docs/whatsapp/messaging-limits/
- Access tokens: developers.facebook.com/documentation/business-messaging/whatsapp/access-tokens/
