# Los prompts del taller «Mi primer cliente»

Sirven igual en **Codex** (app de ChatGPT → Codex → Projects) y en **Claude Code** (app de Claude → pestaña Code): el texto es el mismo. Cópialos y pégalos en tu agente, con esta carpeta abierta, **en orden**, y espera a que termine uno antes de pegar el siguiente.

Donde dice **@Chrome**: en Codex, si al pegar no se vuelve una etiqueta, bórralo, escribe `@` y elige **Chrome** de la lista. En Claude Code no hace falta hacer nada.

Lo que va entre `< >` lo cambias tú. Todo lo demás, tal cual.

| # | Prompt | Qué obtienes | Tiempo |
|---|---|---|---|
| 0 | Prepara tu taller | El kit instalado y Chrome conectado | 2 min |
| 1 | La entrevista | `mi-perfil.md` | 3 min |
| 2 | Busca 15 negocios | `prospectos/<fecha>-<nicho>.csv` | 5-8 min |
| 3 | Revisa sus páginas con PageSpeed | La columna «situación» | 5-10 min |
| 4 | Saca tu Top 5 | `top5.md` y `tablero.html` | 2 min |
| 5 | Construye la landing | La carpeta `landings/<negocio>/` | 5-8 min |
| 5B | Otra versión, desde un template (opcional) | La carpeta `landings/<negocio>-template/` | 6-10 min |
| 6 | Publícala en Vercel y mide | Un link .vercel.app y la comparación | 5 min |
| 7 | Escribe el script de venta | `ventas/<negocio>.md` | 2 min |
| 8 | Cierra la venta | La respuesta exacta para cada mensaje | cada vez que te contesten |

---

## Prompt 0 · Prepara tu taller

Una sola vez. Abre en tu agente la carpeta `mi-primer-cliente` que sale al descomprimir el kit (en Codex, agrégala como proyecto y revisa abajo del cuadro de texto que el modo sea «Ask for approval»; en Claude Code, ábrela en la pestaña Code) y pega esto. Si no descargaste el kit, crea una carpeta vacía con ese nombre y ábrela: tu agente lo descarga solo.

```text
Vamos a preparar mi taller de prospección. Haz esto en orden y avísame al terminar cada paso:

1. Si en esta carpeta todavía no está el archivo AGENTS.md, descarga el kit de la clase desde https://clase-mi-primer-cliente.carlos-dominguez.workers.dev/descargas/kit-mi-primer-cliente.zip y descomprímelo aquí mismo, de forma que AGENTS.md quede en esta carpeta y no dentro de una subcarpeta. Después borra el .zip.
2. Lee AGENTS.md completo: son las reglas del taller y las sigues desde ahora.
3. Confirma que existen PROMPTS.md y los tres skills (landing-negocio, script-venta y cerrar-venta): en Codex están en .agents/skills y en Claude Code en .claude/skills.
4. Revisa que puedes usar mi Chrome con la extensión de tu app (en Codex, la extensión de ChatGPT: @Chrome; en Claude Code, Claude in Chrome): abre una pestaña nueva en https://www.google.com/maps y dime qué ves. No uses Playwright, el navegador integrado ni ningún otro navegador.
5. Si algo falla, explícame en palabras simples cómo arreglarlo. Si todo salió bien, dime: «Taller listo. Sigue con el Prompt 1».
```

---

## Prompt 1 · La entrevista

```text
Entrevístame para armar mi perfil de prospección. Hazme UNA pregunta a la vez, con opciones cuando se pueda, y espera mi respuesta antes de la siguiente:

1. ¿Cómo te llamas y cómo quieres presentarte con los negocios? (ejemplo: «Ana, hago páginas web para negocios locales»)
2. ¿Qué nicho quieres atacar? Sugiéreme 6 que suelen tener buenas reseñas y poca página web (dentistas, veterinarias, barberías, talleres mecánicos, estéticas, fisioterapeutas…).
3. ¿En qué ciudad y desde qué punto buscamos? (una dirección, una colonia o un lugar conocido)
4. ¿Cuántos kilómetros a la redonda? (sugiere 2, 3, 5 o 10)
5. ¿Cuánto piensas cobrar por una landing? Si no sé, sugiéreme un rango para mi país y explícame por qué.
6. ¿Cómo prefieres hablarles: de tú o de usted?

Con mis respuestas crea mi-perfil.md. Busca en Google Maps, con mi Chrome (en Codex: @Chrome), las coordenadas del punto de partida (vienen en la dirección de la página después de la @) y guárdalas también. Al final muéstrame el resumen y dime: «Sigue con el Prompt 2».
```

---

## Prompt 2 · Busca 15 negocios en Google Maps

```text
Con mi Chrome (en Codex: @Chrome), busca en Google Maps 15 negocios del nicho de mi-perfil.md alrededor de mi punto de partida y dentro de los kilómetros que elegí. Sigue las reglas de «Leer Google Maps» de AGENTS.md:

- Abre https://www.google.com/maps/search/<nicho>/@<lat>,<lng>,14z?hl=es con mi nicho y mis coordenadas.
- Lee la lista de resultados y haz scroll dentro de ella para cargar más.
- Si la lista no muestra el teléfono o la página de cada negocio, entra a su ficha (clic en el nombre), léelos ahí y regresa con el botón «Atrás».
- Salta los «Patrocinado» y los que tengan menos de 4.0 estrellas.
- Calcula la distancia de cada uno a mi punto con las coordenadas de su ficha (!3d y !4d) y quédate solo con los que estén dentro de mi radio.
- Si su «sitio web» es Facebook, Instagram, wa.me o Linktree, anótalo como «sin web propia».
- Si no llegas a 15, aleja el mapa un nivel o prueba un sinónimo del nicho, sin salirte del radio.

Guarda los 15 en prospectos/<fecha>-<nicho>.csv con las columnas: nombre, categoria, calificacion, resenas, telefono, sitio_web, direccion, distancia_km, link_maps.
Muéstrame una tabla y dime cuántos tienen web propia. No inventes nada: si un dato no aparece, déjalo vacío.
```

---

## Prompt 3 · Revisa sus páginas con PageSpeed

```text
Revisa la página de cada negocio de mi CSV que tenga web propia. Usa mi Chrome (en Codex: @Chrome) y las reglas de «Medir con PageSpeed» de AGENTS.md:

1. Abre https://pagespeed.web.dev/analysis?url=<su página>&form_factor=mobile y espera a que salgan los círculos (tarda de 30 a 60 segundos).
2. Anota Rendimiento, Accesibilidad, Prácticas recomendadas, SEO y cuánto tarda en cargar en celular (Largest Contentful Paint). Lee solo los círculos y esa métrica, no el texto completo de la página.
3. Si PageSpeed no puede abrir la página, está caída: anótalo.
4. Abre la página en otra pestaña y revisa a ojo: ¿tiene candado (HTTPS)? ¿botón de WhatsApp? ¿se ven el teléfono y la dirección? ¿está hecha con Wix, Canva o algo parecido?

Agrega al CSV la columna «situacion» con uno de estos valores:
- sin_web: no tiene web propia
- web_mala: caída, sin HTTPS, Rendimiento menor a 50, SEO menor a 80 o tarda más de 4 segundos en celular
- web_ok: todo lo demás

Agrega también las calificaciones y una columna «problemas» en lenguaje sencillo. Al final explícame qué significa cada número como si yo fuera el dueño del negocio.
```

---

## Prompt 4 · Saca tu Top 5

```text
Califica de 0 a 100 a cada negocio de mi CSV con la fórmula de «El score» de AGENTS.md:
- Reputación (hasta 40): (calificación − 4.0) × 40
- Reseñas (hasta 30): reseñas × 0.3, con tope en 100 reseñas
- Oportunidad (hasta 30): sin_web = 30, web_mala = 22, web_ok = queda fuera

Ordena de mayor a menor (en empate, gana el de más reseñas; los que no tienen teléfono van al final) y quédate con los 5 primeros. Luego:
1. Crea prospectos/top5.md con cada negocio: su score desglosado, por qué es buena oportunidad en una frase, el dato más fuerte para el primer mensaje y su teléfono.
2. Crea prospectos/tablero.html: una página bonita con una tarjeta por negocio (score grande, estrellas, reseñas, situación de su página, distancia y dos botones: «Ver en Maps» y «Abrir WhatsApp» con https://wa.me/<lada y número, sin espacios ni +>).
3. Ábrelo en mi navegador y dime a cuál le entrarías primero y por qué.
```

---

## Prompt 5 · Construye la landing

```text
Usa el skill landing-negocio para crear la landing del negocio #1 de mi top5.md.
```

Para otro negocio, cambia «#1» por «#2», «#3»…

Para pedir ajustes chicos, márcalos tocando la landing con el botón **📌 Notas** de la página de regalos (o escríbelos tú, un cambio por línea) y pega:

```text
Haz estos ajustes a la landing, solo esto y nada más. Mantén los datos, la velocidad y todo lo demás igual:

<pega aquí lo que copiaste con 📌 Notas, o tus cambios>
```

---

## Prompt 5B · Otra versión, desde un template (opcional)

Si tienes el prompt de un template (por ejemplo, uno de Motion Sites), tu agente lo adapta al mismo negocio: su diseño y su movimiento, con los datos, los textos y las fotos del negocio. Así le puedes enseñar dos opciones.

- **Elige un template que le quede al giro:** uno oscuro y dramático le va a una barbería, no a una pediatra.
- **Puedes correrlo al mismo tiempo que el Prompt 5,** en un chat nuevo de la misma carpeta. En Codex, otro chat en el mismo proyecto; en Claude Code, otra sesión en la misma carpeta. Cada uno guarda en su propia carpeta.
- Aunque el template pida React o Tailwind, sale una sola página como las demás, sin instalar nada.

```text
Usa el skill landing-negocio con el template que pego abajo para hacer otra versión de la landing del negocio #1 de mi top5.md, en su propia carpeta terminada en -template.

<pega aquí el prompt del template>
```

---

## Prompt 6 · Publícala en Vercel y mide el antes y después

Vercel es solo para tener un **link público de la muestra** y enseñársela al dueño. La entrega final (su dominio, las pruebas) viene después de que te compre. La primera vez, tu agente te abre el inicio de sesión de Vercel en Chrome: entra o crea tu cuenta gratis con Google o GitHub.

```text
Quiero mandarle al negocio un link a su landing. Publícala en Vercel:

1. Revisa con npx vercel whoami si ya tengo sesión. Si no, corre npx vercel login, ábreme en mi Chrome el link que te dé y espera a que yo lo apruebe.
2. Entra a la carpeta landings/<negocio> y publícala con npx vercel deploy --prod --yes. Dame el link que termina en .vercel.app.
3. Analiza ese link en PageSpeed de Google igual que en el Prompt 3, en celular y en escritorio.
4. Crea ventas/<negocio>-antes-despues.md: su página actual (o «hoy no tiene página») contra la nueva, con los números y una frase que entienda el dueño de cada diferencia. Ojo: el SEO de la muestra sale bajo a propósito por el noindex (para que Google no la muestre todavía); explícalo así y no lo cuentes en contra.
```

Para publicar la versión del template, cambia `landings/<negocio>` por `landings/<negocio>-template`.

Si el negocio dice que no, bórrala:

```text
Borra de Vercel el proyecto de la landing de <negocio> con npx vercel project delete <nombre del proyecto> y confírmame que el link ya no abre.
```

---

## Prompt 7 · Escribe el script de venta

```text
Usa el skill script-venta para el negocio #1 de mi top5.md. El link de su landing es: <pega aquí el link>
```

---

## Prompt 8 · Cierra la venta

Cada vez que el negocio te conteste, pega su mensaje (o una captura de pantalla):

```text
Usa el skill cerrar-venta. <Nombre del negocio> me contestó esto:

«<pega aquí su mensaje>»

Dime qué le respondo y cuál es el siguiente paso.
```

Cuando te digan que sí:

```text
Usa el skill cerrar-venta. <Nombre del negocio> me dijo que sí. Prepárame la propuesta en una página, el mensaje para mandarla y el mensaje para pedir el anticipo.
```

---

## Bonus · Los cinco de un jalón

Para cuando ya hiciste uno completo y entendiste cada paso:

```text
Para los negocios #2 al #5 de mi top5.md, uno por uno: usa el skill landing-negocio para crear su landing y después el skill script-venta para escribir sus mensajes (sin link todavía; deja el espacio marcado). Al final dame una tabla con negocio, carpeta de la landing, primer mensaje listo y qué dato falta confirmar.
```

---

## Si algo sale mal

| Pasa esto | Pega esto |
|---|---|
| Tu agente dice que no puede usar Chrome | `Revisa la conexión con la extensión de mi Chrome (en Codex, la extensión de ChatGPT, desde Settings → Computer Use; en Claude Code, Claude in Chrome) y explícame paso a paso cómo conectarla. No uses otro navegador.` |
| Encontró menos de 15 | `Amplía la búsqueda con dos sinónimos del nicho, sin salirte de mi radio, hasta llegar a 15.` |
| PageSpeed tarda mucho | `Si una página tarda más de 90 segundos en PageSpeed, márcala como «web_mala: no carga» y sigue con la siguiente.` |
| No te gusta el diseño | `Cambia el diseño de la landing: <lo que no te gusta>. Mantén los datos y la velocidad.` |
| Se parece a otra demo | `Esta landing se parece a la de <otro negocio>. Cambia la portada, la paleta y las fotos por otras que no hayas usado, sin bajar el nivel.` |
| El template pide instalar React o Vite | `Hazla como las demás demos: una sola página en HTML, sin instalar nada, como dice desde-template.md del skill landing-negocio.` |
| El efecto del template no se ve en el celular | `En el celular no hay mouse: haz que el efecto se mueva solo y que siga el dedo al tocar.` |
| Te perdiste | `¿En qué paso del taller voy y qué prompt sigue?` |
