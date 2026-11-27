# Checklist · Meta Tech Provider con coexistencia

> Del proyecto real que vimos en la clase (sep–nov 2026). Úsalo con cada cliente.
> Los tiempos y límites de Meta cambian seguido: verifícalos el día que los uses.

## Cliente

- [ ] Portafolio en cuenta de Facebook de la empresa, no personal
- [ ] Portafolio verificado (nombre y domicilio idénticos en todo)
- [ ] Decisión escrita: coexistencia o número dedicado
- [ ] Método de pago en la WABA
- [ ] Nos da acceso de administrador al portafolio
- [ ] Aviso de privacidad público (aunque sea provisional) con URL de eliminación de datos
- [ ] Desinstala integraciones viejas de WhatsApp
- [ ] WhatsApp Business ≥ 2.24.17 y enterado de las limitaciones (ver AVISO-AL-CLIENTE.md)

## Nosotros

- [ ] App propiedad del portafolio del cliente, caso de uso WhatsApp
- [ ] Usuario de sistema + token permanente en el gestor de contraseñas del cliente
- [ ] Plantillas probadas en la cuenta de prueba
- [ ] Inventario de apps y tokens viejos; revocación autorizada
- [ ] Declarar Tech Provider (con OK escrito: es irreversible)
- [ ] Basic settings: categoría, ícono, sitio, privacidad, eliminación de datos
- [ ] Llamada de prueba en Graph API Explorer (día 1)
- [ ] Videos de App Review (Playwright + narración)
- [ ] Respuestas de App Review revisadas antes de enviar
- [ ] App aprobada y publicada
- [ ] OAuth settings + dominios del SDK
- [ ] Configuración de Embedded Signup nueva (variante WhatsApp Embedded Signup)
- [ ] Pantalla de conexión con CSP/COOP abiertas solo ahí
- [ ] Webhook con los campos mínimos
- [ ] Ensayo con número propio (los 11 pasos de la guía, sección «Conectar»)
- [ ] Videollamada de 15 min con el cliente
- [ ] Plantillas reenviadas a revisión en la cuenta real

## Lo que no está resuelto todavía

Al 17-nov-2026, con la app ya Tech Provider, aprobada y publicada, ni la v4 ni la v5 de Embedded Signup ofrecieron «conectar tu app de WhatsApp Business existente». El trámite de Meta sí lo pasamos; la última milla la estamos peleando. Ensaya siempre con un número tuyo antes que con el del cliente.
