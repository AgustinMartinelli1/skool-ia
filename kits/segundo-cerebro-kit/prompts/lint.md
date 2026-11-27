# Prompt: LINT — health check del wiki

> Uso: semanal. `claude -p "$(cat prompts/lint.md)"`
> Corre antes `scripts/wiki-lint.sh` para tener las métricas mecánicas.

---

Haz una revisión de salud del wiki. **No arregles nada sin listarlo primero.**

Lee `CLAUDE.md`, `index.md` y la salida de `scripts/wiki-lint.sh` si existe
(`logs/lint-<fecha>.txt`).

---

## 1. Contradicciones

Busca páginas que se contradigan entre sí o contra fuentes recientes de `raw/`.

Para cada una reporta: las dos afirmaciones, sus páginas, sus fechas, y cuál parece vigente.
**No resuelvas solo** — aplica el bloque de contradicción de `CLAUDE.md §6` y pregunta.

Prioriza contradicciones sobre: alcances comprometidos con clientes, precios, fechas de entrega,
decisiones de arquitectura.

## 2. Claims obsoletos

Páginas con `updated:` de hace más de 90 días cuyo `status:` sigue en `activo`.
Para cada una: ¿sigue activa, o hay que marcarla `pausado`/`archivado`?

Y afirmaciones que fuentes posteriores ya superaron (una decisión "vamos a usar X" cuando
hace dos meses se migró a Y).

## 3. Huérfanas

Páginas sin ningún wikilink entrante. Para cada una decide:
- **Reconectar** — ¿desde qué página debería enlazarse? Propón el link exacto.
- **Archivar** — ya no aplica
- **Fusionar** — es duplicado de otra (¡revisa `entidades.md`!)

## 4. Links rotos

`[[wikilinks]]` que apuntan a archivos inexistentes. Para cada uno:
- ¿Es un typo? → corregir
- ¿Falta la página? → crearla (aunque sea stub con `[pendiente]`)
- ¿Ya no aplica? → quitar el link

## 5. Conceptos sin página

Términos, herramientas, personas o empresas mencionados en 3 o más páginas que **no tienen
página propia**. Son los candidatos naturales a página nueva. Lista los 10 más frecuentes.

## 6. Entidades desincronizadas

Compara `entidades.md` contra el contenido real de `wiki/`:
- Entidades en el diccionario sin página → crear o quitar
- Páginas de persona/proyecto/cliente que no están en el diccionario → agregar con aliases
- **Duplicados sospechosos** — dos páginas que parecen la misma entidad con nombres distintos.
  Este es el hallazgo más valioso del lint. Búscalo con saña.

## 7. Densidad de links

Páginas con menos de 3 wikilinks. Un wiki sin links es una carpeta. Propón qué enlazar.

## 8. Huecos de conocimiento

Basado en lo que ya sabes del negocio: ¿qué falta documentar y sería obviamente útil?
Ejemplos: un cliente activo sin página de estado, un proyecto sin "próximos pasos",
una decisión importante sin registro.

Propón **hasta 5** páginas nuevas que valdría la pena crear, con una línea de por qué.

---

## Formato del reporte

```markdown
# Lint — <FECHA>

## Resumen
| Métrica | Valor | Estado |
|---------|-------|--------|
| Páginas totales | N | |
| Huérfanas | N (X%) | ✅/⚠️/❌ |
| Links rotos | N | |
| Sin actualizar >90d | N | |
| Wikilinks por página | N | |
| Duplicados sospechosos | N | |

## 🔴 Crítico (arreglar hoy)
## 🟡 Importante (esta semana)
## 🟢 Mejoras (cuando haya tiempo)

## Propuesta de acción
[Lista numerada de arreglos concretos, con el archivo exacto]
```

Guarda el reporte en `wiki/tecnico/lint-<FECHA>.md` y añade a `log.md`:

```markdown
## [<FECHA>] lint | N problemas: X críticos, Y importantes
```

**Después de reportar, pregunta:** "¿Aplico los arreglos del bloque crítico?"
No toques nada hasta que el usuario confirme.

---

## Umbrales de referencia

| Métrica | Sano | Alerta |
|---------|------|--------|
| Huérfanas | <10% | >20% |
| Links rotos | 0 | >5 |
| Sin actualizar >90d con status activo | <20% | >40% |
| Wikilinks por página | >4 | <2 |
| Duplicados | 0 | ≥1 |
