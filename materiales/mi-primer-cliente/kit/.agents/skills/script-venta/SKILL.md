---
name: script-venta
description: Escribe el guion de venta completo para ofrecerle su landing a un negocio local por WhatsApp — primer mensaje, nota de voz, mensaje con el link, seguimientos, respuestas a objeciones y guion de llamada — con los datos reales de su ficha de Google. Úsalo cuando el usuario pida «el script de venta», «el mensaje para tal negocio» o pegue el Prompt 7 del taller.
---

# Script de venta por WhatsApp

**La idea:** el dueño recibe spam de «páginas web y marketing» cada semana. Tu mensaje se distingue porque habla de **su** negocio con datos reales, ya trae trabajo hecho (la landing) y se contesta en dos segundos.

**Vendes la idea, no un diagnóstico.** Lo que se ofrece es la demo de **su** página, lista para que le guste. El dato de la oportunidad va en una sola frase, sin regaños ni tecnicismos; nunca una lista de lo que tiene mal.

## Paso 1 · Lee el contexto

- `mi-perfil.md`: nombre del vendedor, cómo se presenta, trato (tú o usted) y precio.
- `prospectos/top5.md` y el CSV: calificación, reseñas, situación de su página y problemas.
- `landings/<slug>/datos.md`: servicios, nombres del equipo y frases de reseñas.
- `ventas/<slug>-antes-despues.md`, si existe: los números de PageSpeed.
- El link de la landing, si el usuario lo pasó. Si no, deja `<LINK>` marcado.
- La hora real (comando `date`) para el saludo: buenos días antes de las 12, buenas tardes hasta las 19 y buenas noches después.

## Paso 2 · Las reglas de todos los mensajes

1. **Primera persona del singular.** «Yo hago», «te preparé». Nunca «nosotros» ni voz de agencia: quien escribe es una persona.
2. **Prohibido abrir con «Estaba navegando y vi…»** ni variantes. Es el cliché número uno del spam.
3. **Un dato real como argumento, no como halago.** «4.9 con 112 reseñas» vale más que «¡qué buen negocio!».
4. **La oportunidad perdida en una frase:** reputación fuerte + sin página (quien busca fuera de Maps no lo encuentra) o reputación fuerte + página con problemas (dicho en lenguaje sencillo: «tarda 15 segundos en abrir en el celular», no «LCP de 14.8 s»).
5. **Vocabulario del giro:** clínica → «pacientes y citas»; taller → «clientes y presupuestos»; restaurante → «reservaciones y pedidos».
6. **Trato:** si el nombre del negocio es de una persona («Dra. Ana Sánchez»), háblale a ella por su nombre. Si es institucional, al negocio («ustedes»). Respeta el tú o usted de `mi-perfil.md`.
7. **Cierre con una sola acción cerrada:** una pregunta de sí o no, o un horario concreto («¿el jueves a las 10:30?»). Nunca «¿te parece si platicamos?».
8. **Corto.** De 3 a 5 frases el primero. Seguimientos más cortos.
9. **Cero inventos y cero presión falsa.** Ni clientes, ni premios, ni «solo hoy» si no es verdad.
10. **Sin links en el primer mensaje.** Un link de un número desconocido parece fraude y aumenta el riesgo de bloqueo. El link va cuando contesten.

## Paso 3 · Escribe `ventas/<slug>.md` con estas secciones

### 1. Ficha rápida
Tres líneas: quién es, por qué es buena oportunidad y el dato gancho.

### 2. Primer mensaje (WhatsApp, sin link)
Dos versiones para elegir:
- **A · Pide permiso** (la recomendada): presenta el dato real y la oportunidad, cuenta que ya preparaste una muestra y pregunta «¿te la mando?».
- **B · Propone llamada:** igual, pero cierra con un horario concreto de 10 minutos.

Ejemplo del tono (no lo copies tal cual):
> «Laura, buenas tardes. Estudio Dental Arena tiene 4.9 en Google con 37 reseñas, y varias hablan de lo bien que tratas a tus pacientes. Pero quien busca un dentista en tu zona fuera de Maps no encuentra una página tuya. Yo hago páginas para consultorios y ya te preparé una muestra de cómo se vería la de Arena. ¿Te la mando por aquí?» *(Negocio ficticio.)*

### 3. Nota de voz (guion de 25 a 30 segundos)
Para quien prefiera mandar audio: el mismo argumento, hablado, con pausas marcadas. Termina con la misma pregunta.

### 4. Cuando contesten «sí, mándala»
El link, la captura (`landings/<slug>/captura-celular.png` si existe) y tres viñetas de lo que incluye: botón de WhatsApp, mapa y horario, y sus reseñas. Habla de ella como **su** página («así se vería la página de <negocio>»), no de lo que le falta. El antes y después de PageSpeed se guarda para la objeción «ya tengo página». Cierra con «¿Qué le cambiarías? Con dos o tres ajustes te la dejo funcionando con tu dominio».

### 5. Seguimientos (si no contestan)
- **Día 3:** recordatorio amable, sin disculparte por «molestar». Un elemento nuevo.
- **Día 7:** más directo, con otro ángulo (un dato de su giro o su zona, sin inventar números).
- **Día 14:** el de despedida: «¿lo dejamos aquí o te la mando más adelante?». Después de este, no se insiste.

Cada seguimiento con un argumento distinto: nunca repitas el mismo mensaje.

### 6. Respuestas a objeciones
Una respuesta corta (2 a 3 frases), en su voz, para cada una:
1. «Ya tengo Facebook o Instagram.» → La página no compite con su red: atrapa a quien busca en Google y no lo sigue todavía.
2. «Ahorita no tengo dinero» o «está caro». → Pregunta cuánto vale para su negocio un cliente nuevo al mes; ofrece pago en dos partes.
3. «Ya tengo página.» → Con respeto, el dato concreto de su página (velocidad, celular, sin WhatsApp) y la muestra como comparación.
4. «Mi sobrino me la hace.» → Sin pelear: ofrece la muestra para que la use de referencia y queda la puerta abierta.
5. «Mándame información.» → En vez de un PDF, la muestra misma y una pregunta concreta.
6. «¿Quién eres?» o «¿cómo conseguiste mi número?». → Honestidad: su número está público en su ficha de Google; quién eres y qué haces en una línea.
7. «Déjame pensarlo.» → Pregunta qué le falta para decidir y propone una fecha para retomar.
8. «No me interesa.» → Agradece, no insistas y despídete bien. Ese «no» se respeta.

### 7. Guion de llamada (10 minutos)
- **Minuto 0-1:** saludo y para qué es la llamada.
- **Minuto 1-4:** tres preguntas: cómo les llegan hoy los clientes nuevos, qué servicio quieren vender más y quién contesta el WhatsApp.
- **Minuto 4-7:** muestra la landing en su celular y conecta cada sección con lo que contestó.
- **Minuto 7-9:** precio y qué incluye (de `mi-perfil.md`), con el pago en dos partes.
- **Minuto 9-10:** cierre: «¿La arrancamos esta semana?» y siguiente paso concreto.

### 8. La oferta
Tres opciones con el precio de `mi-perfil.md` como opción del medio:
- **Básica:** la landing publicada con su dominio.
- **Recomendada:** lo anterior + ficha de Google actualizada con el link + botón de WhatsApp con mensaje listo + 2 rondas de cambios.
- **Con mantenimiento:** lo anterior + cambios mensuales y hosting por una cuota fija al mes.

## Paso 4 · Entrega

Muéstrale al usuario el **primer mensaje versión A** listo para copiar y dile:
- que lo mande **él, a mano, desde su WhatsApp** (nunca con bots), máximo 10 negocios nuevos al día;
- que si el número es fijo y no tiene WhatsApp, llame en horario de oficina con el guion de llamada;
- y que cuando le contesten use el **Prompt 8**.
