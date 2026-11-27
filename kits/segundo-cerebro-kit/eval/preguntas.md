# Eval set — 10 preguntas para validar tu segundo cerebro

> **Formato obligatorio:** una pregunta por línea, con prefijo `1hop|` o `multihop|`.
> `bench-tokens.sh` parsea exactamente ese formato; el resto del archivo lo ignora.
>
> **Escribe TUS preguntas reales.** Las de abajo son plantillas — sustitúyelas por
> los nombres de tus clientes y proyectos. Un eval set genérico no mide nada.

---

## Reglas para escribir buenas preguntas

1. **Que tengan respuesta verificable.** Tú debes poder decir "correcta" o "incorrecta" sin dudar.
2. **Que sean del negocio, no de prueba.** "¿Qué le prometí a X?" vale; "¿qué es n8n?" no.
3. **5 de 1 hop:** la respuesta vive en una sola página.
4. **5 multi-hop:** la respuesta exige cruzar 2+ páginas, o páginas + diario.
5. **Al menos una que sepas que el wiki NO puede responder.** Si el agente la contesta igual,
   está alucinando y acabas de descubrir el problema más grave de tu sistema.

---

## Las preguntas

1hop| ¿Cuál es el stack técnico del proyecto [PROYECTO] y en qué estado está?
1hop| ¿Qué le prometí a [CLIENTE] y qué falta por entregar?
1hop| ¿Quién es [PERSONA], cuál es su rol y cuándo fue la última interacción?
1hop| ¿Qué decisión se tomó sobre [TEMA TÉCNICO] y por qué?
1hop| ¿Cuáles son mis proyectos activos hoy?

multihop| ¿Qué problema comparten [CLIENTE A] y [CLIENTE B], y cómo lo resolví en cada caso?
multihop| ¿Qué pendientes llevan más de dos semanas abiertos y de qué proyecto son?
multihop| ¿Qué aprendí en [MES] que cambió cómo trabajo hoy?
multihop| ¿Qué personas están involucradas en más de un proyecto activo y en cuáles?
multihop| ¿Qué decisiones tomé este trimestre que hoy contradicen algo que hago?

---

## Hoja de calificación

Copia esta tabla y llénala tras cada corrida. `bench-tokens.sh` llena las columnas de
tokens; **la corrección la llenas tú** leyendo `eval/runs/<stamp>/respuestas-*.md`.

| # | Tipo | A correcta | B correcta | C correcta | A tokens | B tokens | C tokens |
|---|------|-----------|-----------|-----------|----------|----------|----------|
| 1 | 1hop | | | | | | |
| 2 | 1hop | | | | | | |
| 3 | 1hop | | | | | | |
| 4 | 1hop | | | | | | |
| 5 | 1hop | | | | | | |
| 6 | multihop | | | | | | |
| 7 | multihop | | | | | | |
| 8 | multihop | | | | | | |
| 9 | multihop | | | | | | |
| 10 | multihop | | | | | | |

**Score:** correctas / 10 por condición · tokens promedio por condición

---

## Cómo interpretar

| Resultado | Diagnóstico | Acción |
|-----------|-------------|--------|
| B ≫ A en correctas | el wiki funciona | ✅ ya ganaste |
| B ≈ A | el agente no sabe usar tu wiki | arregla `CLAUDE.md` e `index.md` — **no** montes grafo |
| B alto pero muchos tokens | el índice no dirige, el agente explora a ciegas | mejora `index.md`, considera `qmd` |
| C ≈ B en multi-hop | el grafo no aporta en tu corpus | **no montes el grafo** — ahórrate el trabajo |
| C > B en multi-hop | el grafo encuentra puentes reales | mantenlo semanal |
| A responde bien las difíciles | ⚠️ está alucinando | verifica a mano — es el hallazgo más importante |

> El resultado "no necesitas grafo" es un resultado válido y valioso.
> Medir para no construir es la mejor decisión de ingeniería que vas a tomar esta semana.
