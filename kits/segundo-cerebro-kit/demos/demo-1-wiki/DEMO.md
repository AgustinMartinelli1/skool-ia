# DEMO 1 — El agente que ya sabe

> **Bloque 3 de la clase (min 20-34).** Proyecto fantasma: **Nodo Sur**, un
> estudio de automatización en Mérida. Nada aquí es real: ni clientes, ni
> personas, ni montos. Por eso se puede mostrar en pantalla sin problema.
>
> **Qué demuestra:** que un agente con un wiki curado debajo responde con
> fechas, nombres y pendientes — sin buscar, sin adivinar, sin que le expliques
> nada.

---

## Antes de arrancar

```bash
cd demos/demo-1-wiki
claude
```

Deja abierto en otra ventana el `index.md` para ir señalando.

---

## Momento 1 — El contraste (2 min)

**Primero, en una carpeta vacía** (ten una terminal aparte ya abierta ahí):

```
¿Qué le prometí a El Faro y qué falta entregar?
```

→ No sabe nada. Enseña el contador de tokens y el "no tengo información".

**Ahora, en `demo-1-wiki/`, la misma pregunta:**

```
¿Qué le prometí a El Faro y qué falta entregar?
```

**Qué debe responder:** conciliación automática $58,000 + reporte de cartera
$18,000, ambos en curso, bloqueado por los accesos al portal bancario pedidos
el 2026-08-01. Con link a `clientes/el-faro.md`.

> **Qué decir:** "Mismo modelo, misma pregunta, medio segundo.
> La diferencia no es el prompt: es que hay un cerebro debajo.
> Y fíjense en algo — **leyó dos archivos, no cuarenta.**"

---

## Momento 2 — La pregunta que cruza fuentes (3 min)

```
¿Qué patrón se repite entre mis tres clientes y cuánto me está costando?
```

**Qué debe responder:** los tres se bloquearon entregando accesos o históricos.
18 días de retraso promedio. En dos casos empujó el cobro del 50% al mes
siguiente. Página: `negocio/patron-accesos.md`.

> **Qué decir:** "Esto no salió de ninguna reunión. Salió de cruzar tres
> proyectos distintos. **Un archivador no hace esto. Un cerebro sí.**"

---

## Momento 3 — La contradicción viva (2 min)

```
¿El alcance de Sonrisa Maya incluye los pagos?
```

**Qué debe responder:** que hay una contradicción sin resolver — en junio Aldo
los pidió, en agosto dijo que quedan fuera. Con las dos fechas y las dos fuentes.

> **Qué decir:** "Esto es lo más valioso de todo el sistema.
> El agente **no eligió una versión y la escribió como verdad.**
> Marcó la contradicción y me la devolvió a mí. Un wiki que resuelve solo las
> contradicciones es un wiki que te miente con confianza."

Abre `wiki/clientes/sonrisa-maya.md` y muestra el bloque `⚠️ Contradicción
detectada`.

---

## Momento 4 — La respuesta que se archiva (3 min)

```
¿A qué tipo de negocio le puedo vender el parser de conciliación que ya tengo?
Si la respuesta vale, archívala como wiki/negocio/mercado-parser.md y enlázala
desde index.md.
```

**Qué debe hacer:** razonar que el dolor no es del giro sino del modelo de
cobranza, proponer verticales, crear la página y enlazarla.

> **Qué decir:** "Esa página no salió de una fuente. Salió de una pregunta.
> **Sus exploraciones también componen — si las archivan.**
> Esto es lo que la gente no hace: la buena respuesta se queda en el chat y
> se pierde."

Muestra `git diff --stat` o el archivo nuevo en Obsidian.

---

## Momento 5 — La regla de entidades (2 min, opcional si va bien de tiempo)

```
Lee raw/daily/2026-08-14/transcripts.md y dime a qué páginas del wiki
pertenece cada persona mencionada. No crees nada todavía.
```

**Qué debe hacer:** resolver "Renata" contra `entidades.md` → `personas/renata-quintal`.

> **Qué decir:** "Fíjense que dije 'Renata' y él sabe que es Renata Quintal.
> Eso no es magia del modelo: está en `entidades.md`. Sin ese diccionario,
> en tres meses tienen tres páginas de la misma persona."

---

## Preguntas de reserva

| Pregunta | Sale de |
|---|---|
| ¿Cuál es mi cliente más grande y cuánto lleva facturado? | `clientes/kaan-ha.md` |
| ¿Por qué el proyecto de El Faro salió más rápido que el del hotel? | `negocio/patron-conciliacion.md` |
| ¿Qué decisiones técnicas tomé sobre el timbrado CFDI y por qué? | `clientes/kaan-ha.md` |
| ¿Quién es Mauro y en qué está? | `personas/mauro-cetina.md` |
| ¿Qué pasó la semana del 10 de agosto? | `wiki/diario/` |

## Si algo falla

- **Responde mal o inventa:** verifica que estás dentro de `demo-1-wiki/` y que
  `CLAUDE.md` está en la raíz. Es el 90% de los casos.
- **Tarda mucho:** pídele explícito "lee index.md primero".
- **No encuentra la página:** es la demo del lint. Aprovéchalo.

## Lo que NO tiene este proyecto (a propósito)

No hay grafo. Es el punto: **con 24 páginas y un índice bien hecho, el grafo
no aporta nada.** Ese contraste es la demo 2.
