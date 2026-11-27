# Prompt: GRAPH-HARVEST — cosechar el grafo hacia el wiki

> Uso: después de correr `graphify ./raw --update`. Semanal, no diario.
> El grafo es un scout: su trabajo es decirte **qué vale la pena curar**.

---

Lee `graphify-out/GRAPH_REPORT.md` completo. También ten a mano `index.md` y `entidades.md`.

---

## 1. God nodes

El reporte lista los nodos de mayor grado (los conceptos por los que pasa todo).

Para cada uno, en orden de importancia:

- ¿Tiene página propia en `wiki/`?
  - **Sí** → ¿está actualizada? ¿refleja que es un concepto central de mi operación?
  - **No** → es candidato fuerte a página nueva. Propónmela con un borrador de 5 líneas.
- ¿Está en `entidades.md`? Si es una persona, proyecto, cliente o empresa y no está, agrégala.

> Un god node sin página en el wiki es un punto ciego de tu segundo cerebro. Ese es el hallazgo.

## 2. Conexiones sorprendentes

Para cada conexión que reporta el grafo:

1. **Verifícala en las fuentes.** Ve a `raw/` y busca la evidencia real. El grafo puede haberla inferido.
2. Clasifícala:
   - ✅ **Real y no documentada** → escribe/actualiza la página del wiki que la capture
   - 📄 **Real y ya documentada** → verifica que exista el wikilink entre ambas páginas; si no, créalo
   - ❌ **Ruido** — coincidencia léxica, artefacto de la extracción → descártala y **dime por qué**
3. Si la arista está marcada `INFERRED` o `AMBIGUOUS`, **exige evidencia antes de escribir nada al wiki**.
   Nunca escribas al wiki una relación que solo existe en la inferencia del grafo.

## 3. Preguntas sugeridas

El reporte propone 4-5 preguntas que el grafo está en posición única de responder.

Para cada una:
1. ¿El wiki ya la responde? Si sí, ignórala.
2. Si no y es relevante para mi negocio, **respóndela** usando `raw/` + el grafo,
   y archiva la respuesta como página nueva (protocolo de `prompts/query.md`, paso 5).
3. Si no es relevante, descártala y dilo.

## 4. Contradicciones grafo vs wiki

Si el grafo sugiere una relación que **contradice** lo que dice el wiki, aplica el bloque de
contradicción de `CLAUDE.md §6` sobre la página afectada. No sobrescribas.

---

## Reglas duras

- ❌ **No copies el reporte al wiki.** El reporte es desechable; las páginas son el activo.
- ❌ No crees páginas para nodos que son ruido de extracción (nombres de archivo, palabras vacías).
- ❌ No escribas al wiki una relación `INFERRED` sin haberla verificado contra `raw/`.
- ✅ Sí crea wikilinks faltantes entre páginas existentes — es la mejora más barata y de mayor impacto.

---

## Reporte final

En el chat:

1. God nodes revisados: N · sin página: M (cuáles)
2. Conexiones: ✅ reales nuevas / 📄 ya documentadas / ❌ ruido descartado
3. Páginas nuevas creadas: N
4. Wikilinks nuevos creados entre páginas existentes: N
5. Contradicciones marcadas: N
6. **Tu veredicto: ¿el grafo aportó algo que el wiki no tenía? Sé honesto.
   Si la respuesta es "casi nada", dilo — es información valiosa sobre si vale la pena mantenerlo.**

Y añade a `log.md`:

```markdown
## [<FECHA>] graph-harvest | N conexiones revisadas, M páginas tocadas
- God nodes sin página: [lista]
- Conexiones reales nuevas: [1-3 bullets]
- Ruido descartado: N
- Veredicto: [aportó / no aportó]
```
