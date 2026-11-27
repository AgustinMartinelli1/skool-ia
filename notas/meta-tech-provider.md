# Meta Tech Provider (WhatsApp Cloud API + coexistencia)

**Resumen en 5 líneas**
1. Ser Tech Provider = que **tu app de Meta** pueda conectar el WhatsApp de otros negocios con *Embedded Signup*, sin BSP intermediario. Es gratis; Meta le cobra los mensajes directo al cliente.
2. **Coexistencia**: el cliente sigue usando su número en la app de WhatsApp Business del celular mientras tu bot/IA trabaja sobre el mismo número. Es lo que más vende.
3. Dos modos: **agencia** (cada cliente en su infraestructura, n8n, override de webhook por cliente) y **SaaS** (un producto multi-cliente, un webhook que rutea por `phone_number_id`).
4. El cuello de botella es **App Review** (~18 días): videos sin audio con rótulos en inglés, textos de uso, data handling. Se escribe todo antes de enviar porque no se puede editar.
5. Al 17-nov-2026 el trámite está resuelto, pero conectar un número existente en coexistencia con Embedded Signup v5 todavía falla a veces: siempre ensayar con un número propio.

## Reglas que no se negocian
- Lo que se vuelve Tech Provider es **la app**, no la empresa.
- Nunca pongas los números de tus clientes en **tu** portafolio: cada cliente tiene su portafolio, su WABA y su método de pago.
- Los tokens nunca van al repo ni al chat con una IA: van a un gestor de contraseñas.

## Datos clave (nov-2026, verificar antes de usar)
| Tema | Dato |
|---|---|
| Embedded Signup | v5 desde el 20-oct-2026 (`extras: { version: "v5" }`); en v5 la coexistencia viene activa |
| Graph API | v27.0 |
| Límites | 250 conversaciones/24 h con portafolio nuevo → 2,000 al verificar → 10K → 100K → sin límite. Es **por portafolio** |
| Precio utility (MX) | 0.0085 USD por plantilla; servicio gratis hasta 1,000/número/mes |
| Verificación del negocio | 2 a 10 días hábiles |
| Popup no abre | FedCM: `FB.init({ ..., fedCM: false })` |
| Error #2655111 | Acceso estándar: usar número de prueba + token de usuario de sistema hasta la aprobación |
| "Dice success y no llega nada" | Casi siempre la app sigue en Development: **publicala** |

## Orden del proceso
Verificar portafolio → crear app (solo caso de uso WhatsApp) → «Hazte socio» / declarar Tech Provider → llamada de prueba en Graph API Explorer el día 1 → videos + textos → App Review → publicar → config de Embedded Signup + OAuth + webhooks → ensayo con número propio → videollamada de 15 min con el cliente.

## Archivos
- `materiales/meta-tech-provider/kit/`: checklist, aviso al cliente, plantilla de App Review, glosario y troubleshooting.
- `materiales/meta-tech-provider/guia-tech-provider-agencia.pdf` (69 págs.) y `guia-tech-provider-saas.pdf` (54 págs.), más sus versiones `.txt` para buscar rápido.

## Pendiente
Las guías nombran skills que no están en el material recibido: `whatsapp-meta-app-review`, `whatsapp-saas-meta-infra`, `whatsapp-app-review-video` (zip `whatsapp-saas-meta-skills-v1.2.zip`) y `meta-business-verification.zip`. Pedirlas en el curso.
