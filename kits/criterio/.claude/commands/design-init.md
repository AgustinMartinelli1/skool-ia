---
description: Crea el contrato de diseño del proyecto — entrevista de 8 preguntas y escribe brand.json, voice.json, motion.json, brand.css y COMPONENT_RULES.md
argument-hint: "[preset opcional: tech-utility | editorial-monocle | warm-soft | craft-tool | loud-statement]"
allowed-tools: Bash(node:*), Read, Write, Edit, Glob
---

# /design-init — crear el contrato de diseño

Argumento recibido (puede venir vacío): `$ARGUMENTS`

Tu trabajo es dejar al usuario con un contrato de diseño escrito en disco, y que
entienda qué acaba de generar. No es solo correr un script: es acompañar la
entrevista y traducir el resultado.

---

## Paso 1 — Ubica el script

Busca `scripts/init.mjs`. Rutas probables, en orden:

- `.criterio/scripts/init.mjs` (instalación normal, vía `npx degit`)
- `scripts/init.mjs` (si están trabajando dentro del propio repo de criterio)

Si no lo encuentras en ninguna, detente y dile al usuario:

> No encuentro `scripts/init.mjs`. Trae criterio a este proyecto con:
> `npx degit Carlos-Dominguez-faber/criterio .criterio`

## Paso 2 — Revisa si ya hay contrato

Busca un `brand.json` existente en la raíz del proyecto.

Si ya existe, **no lo sobrescribas sin preguntar**. Dile al usuario qué encontró
(nombre del producto y el preset o los seis ejes, en una línea) y pregunta si
quiere:

- **actualizarlo** — corren la entrevista de nuevo y se reemplaza
- **auditarlo** — mejor usar `/design-check`
- **cancelar**

## Paso 3 — Corre la entrevista

```bash
node <ruta>/scripts/init.mjs
```

Si el usuario pasó un preset en `$ARGUMENTS`, menciónalo antes de correr: la
entrevista lo va a proponer como punto de partida y el usuario puede ajustar los
ejes desde ahí.

Son 8 preguntas. **No las contestes tú.** Estas decisiones son del usuario — ese es
el punto entero de la herramienta. Si el script pide input y el usuario duda,
ayúdalo a decidir explicándole qué consecuencia tiene cada opción, pero deja que él
elija.

Requisito: Node 18+. Si el script falla por versión, dilo con el número exacto que
tiene instalado.

## Paso 4 — Traduce lo que se generó

Aquí está el valor de este comando. Después de que el script termine, **no digas
"listo"**. Lee los archivos generados y explica en una tabla corta:

| Archivo | Qué contiene | Quién lo lee |
|---|---|---|
| `design.md` | El contrato en prosa | Tú, tu cliente, cualquier agente |
| `brand.json` | Tokens, `component_rules`, `anti_slop`, `validation` | Claude Code y el gate |
| `voice.json` | Dialecto, ejes de tono, `avoid_words[]` | El agente cuando escribe copy |
| `motion.json` | Duraciones, easings, `safe_props` / `unsafe_props` | El agente cuando anima |
| `brand.css` | Tokens en 3 niveles: primitivos → semánticos → componente | El navegador |
| `COMPONENT_RULES.md` | Las reglas que el agente relee antes de cada componente | El agente, cada sesión |

Y luego di, en tres o cuatro líneas máximo, **qué decidió el usuario sin darse
cuenta**: los seis ejes que eligió, el color primario con su nombre descriptivo, y
una consecuencia concreta de esas decisiones. Ejemplo del tono que buscas:

> Elegiste `density: 4` y `editoriality: 1`. Eso significa que a partir de ahora,
> si te propongo un hero con mucho aire y un titular de 60px, el contrato me
> contradice — y hace bien.

## Paso 5 — Verifica y cierra

Corre el gate de inmediato para que vean que el contrato es ejecutable, no
decorativo:

```bash
node <ruta>/scripts/gate.mjs
```

Reporta el resultado en una línea. Si falla, no lo arregles por tu cuenta: dile al
usuario que corra `/design-check`, que es el comando que traduce los fallos.

Cierra siempre con esto, literal:

> Ahora, en cualquier sesión nueva, empieza diciéndome:
> **"Lee `brand.json` y `COMPONENT_RULES.md` antes de escribir cualquier componente."**
> Eso es todo. No hay paso 4.

---

## Reglas

- **No inventes valores.** Si el usuario no contestó una pregunta, el campo se queda
  vacío o el script pone su default. Rellenar huecos con la mediana es exactamente
  el problema que criterio existe para resolver.
- **No sobrescribas un `brand.json` existente** sin confirmación explícita.
- **No instales nada.** Cero dependencias, cero build, cero API keys. Solo Node.
- **Español de México con tuteo** en todo lo que le digas al usuario. Los nombres de
  archivo, las claves de JSON y el código van en inglés.
