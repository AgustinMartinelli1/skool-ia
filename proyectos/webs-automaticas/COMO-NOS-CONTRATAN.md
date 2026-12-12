# Cómo hacer que nos quieran contratar

Una web linda no vende sola. El dueño compra cuando siente tres cosas: **"es mía"**, **"me resuelve un problema que ya
tengo"** y **"no puedo salir perdiendo"**. Todo el envío se arma para eso.

## 1. "Es mía" (que se reconozca en 5 segundos)
- Portada con SUS caras y SU lugar (directores, equipo, local), su logo y su color. Nada de gente genérica arriba.
- Sus datos exactos: horarios, prepagas, especialistas, matrículas. Si encuentra un error, se cae la venta.
- Todas sus pestañas rediseñadas: que pueda recorrer "su" sitio completo, no solo una portada.

## 2. "Me resuelve algo" (mostrar el problema con números, sin humillar)
- Imagen **antes / después en celular** (`preview.py`): su web de hoy al lado de la nueva.
- 3 problemas concretos de su web actual, medidos: no se adapta al celular, tarda X segundos, las prepagas no se encuentran,
  el formulario de turnos no anda, etc. (los saca el agente `camino-al-10` al recorrer la web vieja).
- Lo que gana el paciente/cliente: "pide turno en 2 toques por WhatsApp", "encuentra su prepaga escribiendo el nombre".

## 3. "No puedo salir perdiendo" (sacar el riesgo)
- La muestra ya está hecha y es gratis. **Si no le gusta, no paga nada.**
- Pago 50 % al aprobar y 50 % al publicar. Se publica en su dominio actual: no pierde el mail ni Google.
- Cambios de textos y fotos incluidos durante 30 días. Primer mes de mantenimiento sin cargo.
- Plazo concreto: "en 7 días está online".

## 4. El envío (en este orden)
1. **Mail corto** (ya lo tenemos en borrador en Gmail) con: una línea personal ("vi que en su web las prepagas…"),
   la imagen antes/después, el link a la muestra privada y una sola pregunta: "¿Le parece si se la muestro en 10 minutos?".
2. **Video de 30 s** recorriendo la muestra en un celular (se graba automático con Playwright, sin voz o con voz IA).
   Es lo que más se mira: el dueño no abre links, pero ve un video.
3. **WhatsApp al día 2–3** con el video y el link (skill `script-venta`).
4. **Seguimiento día 7** con UNA mejora nueva hecha para él ("le sumé la página de su equipo con fotos").
5. **Último aviso día 12:** "la muestra se da de baja el día 14". Es verdad (la borramos), así que no es presión falsa.
6. Si contesta: skill `cerrar-venta` (lee la respuesta, dice en qué etapa está y escribe la respuesta exacta).

## 5. Precio en escalones (que elija, no que decida sí/no)
- **Web nueva** (lo que vio): USD 250 Argentina / USD 600 exterior.
- **Web + mantenimiento** (cambios mensuales, copias, dominio): + USD 15–25/mes AR, USD 40–60/mes exterior.
- **Web + rebranding** (logo redibujado, paleta, fotos profesionales): se cotiza aparte.
El del medio es el que conviene que elijan: es el que deja ingreso todos los meses.

## 6. Objeciones típicas y respuesta
- "Ya tengo web" → "Sí, por eso la hice sobre la suya: mismos datos, pero que se use bien en el celular, que es donde la ven sus pacientes".
- "No tengo tiempo" → "No le pido nada: ya está hecha. Solo me dice qué cambiar".
- "Es caro" → mostrar el escalón más bajo y el pago en dos partes; comparar con lo que cuesta un paciente perdido.
- "Lo hace mi sobrino" → "Perfecto, se la dejo igual de regalo como idea; si quiere que la publique yo, estoy".

## Reglas que no se rompen
- Los mails salen como BORRADOR; los manda Agustín. Opt-out en todos. EE. UU.: dirección postal (CAN-SPAM).
- La muestra es privada (noindex) y se borra a los 14 días si no compran.
