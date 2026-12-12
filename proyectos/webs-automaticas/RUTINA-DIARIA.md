# Rutina diaria automática (Ancla Studio)

La corre sola una sesión de Claude en la nube, de lunes a viernes a la mañana (tarea programada "Ancla Studio · rutina diaria").
Agustín solo hace dos cosas desde el celular: **mandar los borradores de Gmail que le gusten** y **contestar el WhatsApp**.

Trabajá desde la raíz del repo `skool-ia`, en `proyectos/webs-automaticas/`. Hablá en español rioplatense.
Leé antes `CAMINO-AL-10.md` (la vara de calidad) y `COMO-NOS-CONTRATAN.md` (cómo se vende).
Si algo falla, no te trabes: anotalo en el resumen y seguí con lo demás.

## Configuración (en `estudio.json`)
- `por_dia`: cuántos negocios nuevos por día (arranca en 2; subir a 4–5 con el plan Max).
- `mercados`: `["rosario"]`. Miami/EE. UU. solo si `direccion_postal` está cargada (ley CAN-SPAM).
- `whatsapp`, `mail`, `instagram`, `dominio_demos`: si faltan, igual se trabaja; el resumen recuerda qué falta.

## Estado: `seguimiento.json`
Un registro por negocio: `slug, nombre, mercado, mail, fecha_borrador, fecha_envio, estado, seguimientos[], puntaje, url`.
Estados: `borrador` → `enviado` (cuando el borrador ya no está en Borradores y el mail aparece en Enviados) →
`respondio` → `reunion` → `vendido` | `no` | `vencido`.

## Pasos de cada día

### 1. Respuestas (lo primero: es lo que hace plata)
- En Gmail, buscá respuestas de cada negocio en estado `enviado` (`search_threads` con su mail).
- Si contestó: seguí el skill `cerrar-venta` y dejá la respuesta como **borrador en el mismo hilo**. Estado → `respondio`.
  Si dice que no o pide la baja: estado `no`, no se le escribe más.
- Nunca mandes nada: todo queda en borrador.

### 2. Seguimientos (solo a los que no contestaron)
- Día 3 después del envío: mail cortito con el video o la imagen antes/después.
- Día 7: contale UNA mejora nueva que le hiciste a su muestra (hacela de verdad).
- Día 12: aviso de que la muestra se da de baja el día 14.
- Todos como borrador en el mismo hilo, con la línea de baja.

### 3. Vencidos
- Muestras con más de 14 días desde el envío y sin venta: borrá `sitios/<slug>/`, estado `vencido`.

### 4. Negocios nuevos (`por_dia`)
1. **Buscar:** rotá rubros (odontología, kinesiología, veterinarias, estudios contables, inmobiliarias, ópticas,
   talleres, panaderías, gimnasios, estética) y buscá en la web negocios del mercado con sitio propio.
2. **Filtrar:** que tengan mail público, que la web esté vieja o rota (no se adapta al celular, sin HTTPS, textos de
   plantilla, año de copyright viejo, cosas que no andan). Descartá cadenas, franquicias y los que ya estén en
   `seguimiento.json` o `descartados.json`. Anotá el gancho concreto (el problema que se ve).
3. **Datos:** recorré TODAS las páginas de su web. Armá `negocios/<slug>.json` copiando uno parecido. Solo datos reales.
   Bajá sus fotos propias (equipo, local, productos) a `sitios/<slug>/img/real/`.
4. **Fotos:** primero las suyas; si faltan, `python fotos.py <slug>` (stock libre); Higgsfield solo si no hay nada,
   máximo 3 imágenes por negocio.
5. **Generar:** `python generar.py <slug>` y, si tiene páginas internas, `python multipagina.py <slug>`.
6. **Criticar:** corré el agente `camino-al-10` sobre el negocio. Aplicá los arreglos que sumen más de 2 puntos.
   Si queda por debajo de 80, no se manda: queda para mañana con la lista de arreglos.
7. **Preview:** `python preview.py <slug>` (servidor: `python -m http.server 8765 --directory sitios`).

### 5. Publicar
- Deploy de `sitios/` a Netlify (sitio `c03d6cc3-848b-417b-a384-bab566394b11`): pedí el comando con la herramienta
  de deploy de Netlify y corrélo dentro de `sitios/` con `NODE_USE_ENV_PROXY=1`.
- Verificá con curl que cada URL nueva da 200.

### 6. Borradores de propuesta
- Un borrador de Gmail por negocio nuevo, al mail público del negocio: una línea personal con el gancho,
  link a la muestra, precio, una sola pregunta, firma de `estudio.json` y la línea de baja.
  EE. UU.: en inglés si el sitio está en inglés, con `direccion_postal`. Estado → `borrador`.

### 7. Panel y repo
- Actualizá el panel "Antes y después" (artifact BT3uqCwiQJbfDq4uHUjNzf, colección `negocios`) si la herramienta está.
- Actualizá `seguimiento.json`, commit en español y push.

### 8. Resumen para el celular (máximo 8 líneas)
- Cuántos borradores nuevos hay para mandar y a quién.
- Quién respondió y qué le contestaste.
- Qué falta que haga Agustín (si falta algo de la configuración).
