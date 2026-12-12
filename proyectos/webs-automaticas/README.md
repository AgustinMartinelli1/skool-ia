# Webs automáticas (Ancla Studio)

Encuentra negocios con web vieja o fea, les arma una **muestra de su nueva web**, la publica y deja
el **mail de propuesta** listo. Si pagan, la muestra pasa a ser su web oficial.

## Flujo

| Paso | Cómo | Estado |
|---|---|---|
| 1. Encontrar negocios | Búsqueda web + revisión de su sitio (mail público, HTTPS, celular, errores visibles) | Manual con Claude en la prueba; después Places API |
| 2. Datos reales | Solo lo que publica el negocio en su propio sitio → `negocios/<slug>.json` | ✅ |
| 3. Fotos | `fotos.py`: Openverse con licencia comercial y crédito. Sin foto buena → ilustración SVG del giro | ✅ (desde la nube Openverse limita; en la PC anda) |
| 4. Muestra | `generar.py`: usa `plantilla/referencia.html` (skill `landing-negocio`) con la paleta, letra y variantes de cada negocio | ✅ |
| 5. Preview para el mail | `preview.py`: "Hoy" vs "Propuesta" en dos celulares → `sitios/<slug>/preview.jpg` | ✅ |
| 6. Publicar | Netlify, proyecto `ancla-studio-demos`, una carpeta por negocio, `noindex` | Pendiente de aprobar |
| 7. Mail | Borrador en Gmail: dato concreto de su web + link + precio + una pregunta + baja | ✅ (6 borradores) |
| 8. Cobro y publicación final | Mercado Pago / Payoneer → se saca el aviso de muestra y se conecta su dominio | Por armar |

## Prueba del 12-dic-2026

| Negocio | Mercado | Gancho del mail | Precio |
|---|---|---|---|
| Centro Odontológico Privado | Rosario | Textos de prueba publicados ("Servicio 3 · dddddddd") | USD 250 |
| GyJ Odontología | Rosario | El cartel de bienvenida tapa la pantalla en el celular | USD 250 |
| Ortodoncia Rosario | Rosario | Buenos servicios poco visibles, sitio de 2021 | USD 250 |
| Holiday Bakery | Hialeah (en español) | Atienden empresas pero no hay forma rápida de pedir bandejas | USD 600 |
| Sunset Bakery & Cafe | Miami (en inglés) | El título dice "Luch" en vez de "Lunch" en Google | USD 600 |
| 1 Auto Center Corp | Hialeah (en inglés) | Campos de plantilla visibles ("[Location Name 3]") | USD 600 |

## Uso

```
python generar.py --todos
python -m http.server 8765 --directory sitios     (en otra ventana)
python preview.py --todos
```

Cada negocio nuevo: un JSON en `negocios/` (copiá uno parecido), `python fotos.py <slug>`, `python generar.py <slug>`.

## Reglas

- Nada inventado: textos, horarios, reseñas y cifras salen del sitio del negocio. Las reseñas solo si están en su sitio.
- La muestra dice "propuesta de diseño, no es el sitio oficial", tiene `noindex` y se borra a los 14 días si no la compran.
- Sin su logo ni sus fotos hasta que acepten. Fotos solo con licencia de uso comercial, con crédito.
- Mails: uno por negocio, con opción de baja. En EE.UU. (CAN-SPAM) agregar dirección postal real. No escribir a Australia,
  Nueva Zelanda ni España sin consentimiento previo.
- El estudio se llama "Ancla Studio" en `estudio.json` (se cambia ahí y se regeneran las muestras).
